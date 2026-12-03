"""The two stages of the workflow.

draft:  tester's brief -> Ollama -> testcases/<suite>.md, every case "nháp" (draft).
        The tester reviews, edits, and marks the cases to keep "duyệt" (approved).
build:  approved cases -> Ollama writes the code -> static gate -> pytest --odoo-live ->
        failures go back to Ollama -> ... until every approved case passes or the attempt
        budget runs out. Every round is logged under ai_runs/<suite>/<time>/.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime
from pathlib import Path
from typing import Callable

from . import checks, context, knowledge, probe, prompts, render, runner, snapshot
from .ollama import OllamaClient, OllamaError, extract_code, extract_json
from .spec import Case, SpecError, Suite, build_suite, load_suite, to_markdown


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _stamp() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


# ----------------------------------------------------------------------------- draft

def draft(repo: Path, brief_file: Path, *, suite_name: str, client: OllamaClient,
          model: str = "", menu: str = "", out: Path | None = None, force: bool = False,
          knowledge_dir: str = "", log: Callable[[str], None] = print,
          step: Callable[[str], None] = lambda _: None) -> Path:
    step("context")
    brief = brief_file.read_text(encoding="utf-8")
    target = out or repo / "testcases" / f"{suite_name}.md"
    if target.exists() and not force:
        raise SpecError(f"{target} đã có; tester có thể đang duyệt file này. Dùng --force để ghi đè "
                        "hoặc --out để ghi ra file khác.")
    run_dir = repo / "ai_runs" / suite_name / f"draft-{_stamp()}"
    root = knowledge.find_root(repo, knowledge_dir)
    background = knowledge.load(root, model)
    if background.found and root is not None:
        log(background.source_line(root))
    elif model:
        log(f"Không thấy tài liệu XB-KNOWLEDGE cho {model}"
            + ("" if root else " (không tìm thấy thư mục XB-KNOWLEDGE; dùng --knowledge)"))
    prompt = prompts.draft_prompt(brief, suite=suite_name, model=model, menu=menu,
                                  menus=context.menus(repo), background=background.for_draft())
    _write(run_dir / "prompt.md", prompts.DRAFT_SYSTEM + "\n\n---\n\n" + prompt)
    log(f"Gửi brief cho {client.model} để viết nháp scenario và test case...")
    step("write")
    reply = client.chat(prompts.DRAFT_SYSTEM, prompt, json_mode=True)
    _write(run_dir / "reply.json", reply)
    raw = extract_json(reply)
    notes = [str(n) for n in raw.pop("review_notes", []) or [] if str(n).strip()]
    raw["suite"] = suite_name
    raw.setdefault("model", model)
    raw.setdefault("menu", menu)
    if model:
        raw["model"] = model
    if menu:
        raw["menu"] = menu
    raw["status"] = "draft"
    for case in raw.get("cases") or []:
        if isinstance(case, dict):
            case["status"] = "draft"  # the model never approves its own cases
    if background.found and root is not None:
        source = background.source_line(root) + ". Bản tài liệu do máy sinh, có thể sai: đối chiếu màn hình thật."
        raw["notes"] = (str(raw.get("notes") or "") + " " + source).strip()
    suite = build_suite(raw, str(brief_file))
    step("save")
    _write(target, to_markdown(suite, notes))
    log(f"Đã ghi nháp {len(suite.cases)} test case vào {target}")
    log("Tester duyệt: sửa nội dung nếu cần, đổi 'trạng thái: nháp' thành 'trạng thái: duyệt', "
        "rồi chạy lệnh build.")
    return target


# ----------------------------------------------------------------------------- build

@dataclass
class Round:
    number: int
    kind: str  # static | pytest
    passed: list[str] = field(default_factory=list)
    failed: dict[str, str] = field(default_factory=dict)
    static_errors: list[str] = field(default_factory=list)
    seconds: float = 0.0
    case: str = ""


@dataclass
class BuildReport:
    suite: str
    declaration: str
    approved_hash: str
    model: str
    test_file: str
    run_dir: str
    approved: list[str]
    not_approved: list[str]
    rounds: list[Round] = field(default_factory=list)
    final: dict[str, str] = field(default_factory=dict)  # func -> outcome of the kept version
    kept_round: int = 0
    stopped_because: str = ""
    plans: dict = field(default_factory=dict)

    @property
    def success(self) -> bool:
        return bool(self.final) and all(v == "passed" for v in self.final.values())


def approved_view(suite: Suite) -> tuple[Suite, list]:
    approved = suite.approved_cases
    skipped = [case for case in suite.cases if not case.approved]
    return replace(suite, cases=approved), skipped


def approval_hash(suite: Suite) -> str:
    payload = json.dumps([asdict(c) for c in suite.cases], ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def guard_target(file: Path) -> None:
    if file.exists() and render.GENERATED_MARK not in file.read_text(encoding="utf-8"):
        raise SpecError(f"{file} đã có và không phải file do generator sinh; không ghi đè. Đổi "
                        "'bộ test' trong khai báo sang tên khác.")


def build(repo: Path, declaration: Path, *, client: OllamaClient, max_attempts: int = 4,
          run: bool = True, python: str = "", pytest_args: list[str] | None = None,
          timeout: int = 1800, allow_helpers: tuple[str, ...] = (), knowledge_dir: str = "",
          example: str = "", notes: str = "", probe_screen: bool = True,
          log: Callable[[str], None] = print, step: Callable[[str], None] = lambda _: None) -> BuildReport:
    """Plan every approved case against the real screen, then write and fix one case at a time.

    A case that passes is locked: later cases are written next to it and may reuse its helpers,
    but it is not sent back to the model. A failing case gets the traceback and the DOM of the
    page at the moment it failed. At the end the whole file runs once; that run is the result.
    """
    step("read")
    full = load_suite(declaration)
    suite, skipped = approved_view(full)
    if not suite.cases:
        raise SpecError(f"{declaration}: chưa có case nào 'trạng thái: duyệt'. Tester duyệt trước "
                        "rồi mới build.")
    test_file = repo / suite.test_file
    guard_target(test_file)
    python = runner.resolve_test_python(repo, python)
    discouraged = {k: v for k, v in context.DISCOURAGED_HELPERS.items() if k not in allow_helpers}
    run_dir = repo / "ai_runs" / suite.suite / _stamp()
    report = BuildReport(
        suite=suite.suite, declaration=str(declaration), approved_hash=approval_hash(suite),
        model=client.model, test_file=suite.test_file, run_dir=str(run_dir),
        approved=[c.func for c in suite.cases], not_approved=[c.id for c in skipped])
    log(f"{len(suite.cases)} case đã duyệt, {len(skipped)} case còn nháp (bỏ qua). Log: {run_dir}")
    if not (test_file.parent / "__init__.py").exists():
        _write(test_file.parent / "__init__.py", "")
    _write(test_file.parent / "scenarios.md", render.render_scenarios(suite, skipped))
    conftest = test_file.parent / "conftest.py"
    if not conftest.exists() or snapshot.CONFTEST_MARK in conftest.read_text(encoding="utf-8"):
        _write(conftest, snapshot.CONFTEST)

    root = knowledge.find_root(repo, knowledge_dir)
    background = knowledge.load(root, suite.model)
    if background.tech and root is not None:
        log(background.source_line(root))

    # 1. look at the real screen
    screen: dict = {}
    if run and probe_screen and suite.menu:
        step("probe")
        log(f"Mở trình duyệt, vào menu '{suite.menu}', mở form mới để đọc trường và nút thật (không lưu)...")
        screen = probe.probe_screen(repo, suite.suite, suite.menu, python=python)
        if screen.get("error"):
            log("Không khảo sát được màn hình: " + str(screen["error"])[:300])
        else:
            seen_fields, seen_buttons = probe.form_names(screen)
            log(f"Màn hình thật: {len(seen_fields)} trường, {len(seen_buttons)} nút có name=")
    screen_text = probe.describe_screen(screen)
    seen_fields, seen_buttons = probe.form_names(screen) if screen and not screen.get("error") else (set(), set())

    # 2. plan each case, checked against the screen and the source's buttons
    step("plan")
    plans: dict[str, dict] = {}
    for case in suite.cases:
        plans[case.func] = make_plan(client, case, suite.model, screen_text, background,
                                     seen_fields, seen_buttons, run_dir / "plans", log)
    report.plans = plans
    _write(run_dir / "plans.json", json.dumps(plans, ensure_ascii=False, indent=2))

    system = prompts.CODE_SYSTEM.replace(
        "{discouraged}", ", ".join(f"{k}() -> {v}" for k, v in discouraged.items()) or "none")
    api, menus = context.api_sheet(repo), context.menus(repo)
    reference = context.example_code(repo, model=suite.model, menu=suite.menu, explicit=example)
    by_id = {case.id: case for case in suite.cases}

    def needs(case: Case) -> list[Case]:
        found: list[Case] = []
        for dep in case.depends:
            if dep in by_id:
                for item in [*needs(by_id[dep]), by_id[dep]]:
                    if item not in found:
                        found.append(item)
        return found

    accepted, kept = "", []
    for case in suite.cases:
        sub = replace(suite, cases=[*kept, case])
        _, declaration_block = render.render_header(sub)
        base = prompts.code_prompt(replace(sub, cases=[case]), header=declaration_block, api=api,
                                   menus=menus, example=reference, background=background.for_code())
        if notes.strip():
            base += ("\n\n# Notes from the tester (follow them; they come from reviewing an earlier "
                     "attempt)\n" + notes.strip())
        prompt = prompts.case_code_prompt(base, case, plan=plan_text(plans.get(case.func)), existing=accepted)
        history: list[str] = []
        code, clean, outcome = "", None, "static_rejected"
        slug = re.sub(r"[^A-Za-z0-9_-]+", "_", case.id)
        for attempt in range(1, max_attempts + 1):
            round_dir = run_dir / f"{slug}_round_{attempt:02d}"
            _write(round_dir / "prompt.md", system + "\n\n---\n\n" + prompt)
            log(f"[{case.id} vòng {attempt}/{max_attempts}] {client.model} {'viết' if attempt == 1 else 'sửa'} {case.func}...")
            step("write" if attempt == 1 else "fix")
            try:
                reply = client.chat(system, prompt)
            except OllamaError as exc:
                report.stopped_because = f"Ollama lỗi ở {case.id}: {exc}"
                log(report.stopped_because)
                break
            _write(round_dir / "reply.md", reply)
            code = extract_code(reply)
            _write(round_dir / "code.py", code)
            source = render.assemble(sub, (accepted + "\n\n\n" + code).strip())
            _write(round_dir / test_file.name, source)
            step("static")
            static = checks.check_source(source, sub, discouraged=discouraged)
            _write(test_file, source)
            if static.ok:
                lint_errors, lint_warnings = checks.run_ruff(python, test_file, repo)
                static.errors += [f"ruff: {line}" for line in lint_errors]
                static.warnings += [f"ruff: {line}" for line in lint_warnings]
                static.errors += [f"header: {line}" for line in checks.run_header_check(python, test_file, repo)]
                static.errors += checks.check_imports(source, repo)
            _write(round_dir / "checks.json", json.dumps(static.as_dict(), ensure_ascii=False, indent=2))
            if not static.ok:
                log(f"[{case.id} vòng {attempt}] bị chặn ở kiểm tra tĩnh: {len(static.errors)} lỗi")
                for error in static.errors[:6]:
                    log("   - " + error)
                report.rounds.append(Round(attempt, "static", static_errors=static.errors, case=case.id))
                history.append("rejected by static checks: " + "; ".join(static.errors[:3]))
                prompt = prompts.fix_prompt(code, "Static checks rejected the code:\n- "
                                            + "\n- ".join(static.errors), attempt, history)
                continue
            clean = code
            if not run:
                outcome = "not_run"
                report.rounds.append(Round(attempt, "static", case=case.id))
                break
            step("pytest")
            chain = needs(case)
            names = [c.func for c in [*chain, case]]
            log(f"[{case.id} vòng {attempt}] chạy pytest {' + '.join(names)} ...")
            result = runner.run_pytest(repo, test_file, names, round_dir, python=python, timeout=timeout,
                                       extra_args=["-k", " or ".join(names), *(pytest_args or [])])
            _write(round_dir / "result.json", json.dumps(
                {name: asdict(o) for name, o in result.outcomes.items()}, ensure_ascii=False, indent=2))
            mine = result.outcomes.get(case.func)
            outcome = mine.outcome if mine else "missing"
            report.rounds.append(Round(attempt, "pytest", passed=[n for n, o in result.outcomes.items() if o.passed],
                                       failed={o.func: o.outcome + ": " + o.message[:200] for o in result.failing()},
                                       seconds=round(result.seconds, 1), case=case.id))
            log(f"[{case.id} vòng {attempt}] {'ĐẠT' if outcome == 'passed' else outcome} ({result.seconds:.0f}s)")
            if outcome == "passed":
                break
            history.append(f"pytest: {case.func} {outcome}: {' '.join((mine.message if mine else '').split())[:120]}")
            prompt = prompts.fix_prompt(code, "pytest results (only real passes count; the page state is "
                                        "the DOM when it failed):\n" + runner.failure_digest(result), attempt, history)
        if clean is not None:
            accepted = (accepted + "\n\n\n" + clean).strip()
            kept.append(case)
        report.final[case.func] = outcome
        report.kept_round += 1

    # 3. the whole file, once, is the result
    final_suite = replace(suite, cases=kept)
    if kept:
        _write(test_file, render.assemble(final_suite, accepted))
    if run and kept:
        step("final")
        log("Chạy lại toàn bộ file để xác nhận các case đạt cùng nhau...")
        result = runner.run_pytest(repo, test_file, [c.func for c in kept], run_dir / "final",
                                   python=python, timeout=timeout, extra_args=pytest_args)
        for name, item in result.outcomes.items():
            report.final[name] = item.outcome
        log(f"Toàn bộ: đạt {sum(1 for o in result.outcomes.values() if o.passed)}/{len(result.outcomes)}")
    step("report")
    if not report.stopped_because:
        good = sum(1 for v in report.final.values() if v == "passed")
        report.stopped_because = (f"Tất cả {good} case đạt khi chạy cả file." if report.success
                                  else f"{good}/{len(report.final)} case đạt.")
    _write(run_dir / "report.json", json.dumps(asdict(report), ensure_ascii=False, indent=2))
    _write(run_dir / "report.md", report_markdown(report, full))
    shutil.copyfile(declaration, run_dir / ("declaration" + declaration.suffix))
    return report


def _button_name(target: str) -> str:
    return re.sub(r"^button\[name=['\"]?([^'\"\]]+)['\"]?\]$", r"\1", target.strip())


def action_code(action: dict) -> str:
    """The framework call a planned action maps to: the model copies it instead of inventing one."""
    do, target, value = action.get("do", ""), str(action.get("target", "")).strip(), action.get("value")
    shown = repr(value) if value not in (None, "") else "<value>"
    return {
        "open_app": "await open_app(ui)",
        "create": "await ui.click_create()",
        "save": "await ui.click_save()",
        "discard": "await ui.click_discard()",
        "fill": f"await ui.fill_field({target!r}, {shown})",
        "fill_many2one": f"await ui.fill_many2one({target!r}, {shown})",
        "choose_radio": f"await ui.page.locator(\".o_form_view [name='{target}']\").get_by_text({shown}, exact=True).click()",
        "check": f"await ui.page.locator(\".o_form_view [name='{target}'] input\").check()",
        "click": f"await ui.page.locator(\"button[name='{_button_name(target)}']:visible\").first.click()",
        "confirm_dialog": "await ui.page.locator(\".modal-dialog:visible .modal-footer .btn-primary\").first.click()",
        "expect_value": f"await expect(ui.page.locator(\".o_form_view [name='{target}'] input\").first).to_have_value({shown})",
        "expect_state": "assert (await odoo_data.records_after_save(<model>, <domain>, ['state']))[0]['state'] == "
                        + shown,
        "expect_invalid": f"await expect(ui.page.locator(\".o_field_invalid[name='{target}']\")).to_be_visible()",
        "expect_error": "with pytest.raises(ValueError): await ui.click_save()   # or read the dialog text",
        "rpc_check": f"rows = await odoo_data.records_after_save({target!r}, <domain>, <fields>); assert ...",
    }.get(do, "")


def plan_text(plan: dict | None) -> str:
    if not plan:
        return ""
    lines = []
    for item in plan.get("steps", []):
        lines.append(f"- {item.get('title', '')}")
        for action in item.get("actions", []):
            code = action_code(action)
            lines.append(f"    {action.get('do', '')} {action.get('target', '')}"
                         + (f" = {action.get('value')!r}" if action.get("value") not in (None, "") else "")
                         + (f"   -> {code}" if code else "")
                         + (f"   # {action.get('why')}" if action.get("why") else ""))
    for doubt in plan.get("doubts", []):
        lines.append(f"! doubt: {doubt}")
    for issue in plan.get("issues", []):
        lines.append(f"! unverified: {issue}")
    return "\n".join(lines)


STANDARD_BUTTONS = [("create", re.compile(r"\b(new|create|tạo|mới)\b|_new\b|create$", re.IGNORECASE)),
                    ("save", re.compile(r"\b(save|lưu)\b|_save\b", re.IGNORECASE)),
                    ("discard", re.compile(r"\b(discard|huỷ bỏ|bỏ qua)\b|_discard\b", re.IGNORECASE))]


def normalize_plan(plan: dict, buttons: set, known_buttons: set) -> dict:
    """A click on an unknown 'New'/'Save'/'Discard' button becomes the framework's own action."""
    for item in plan.get("steps", []):
        for action in item.get("actions", []):
            if action.get("do") != "click":
                continue
            name = _button_name(str(action.get("target", "")))
            if name in buttons or name in known_buttons:
                continue
            for do, pattern in STANDARD_BUTTONS:
                if pattern.search(name):
                    action["do"], action["target"] = do, ""
                    break
    return plan


def check_plan(plan: dict, case: Case, fields: set, buttons: set, known_fields: set, known_buttons: set) -> list[str]:
    """Names the plan uses that neither the real screen nor the source code knows."""
    issues = []
    titles = [s.title for s in case.steps]
    planned = [s.get("title") for s in plan.get("steps", [])]
    missing = [t for t in titles if t not in planned]
    if missing:
        issues.append(f"steps missing from the plan (copy titles exactly): {missing}")
    for item in plan.get("steps", []):
        for action in item.get("actions", []):
            do, target = str(action.get("do", "")), str(action.get("target", "")).strip()
            if do not in prompts.PLAN_ACTIONS:
                issues.append(f"unknown action {do!r}; use one of {sorted(prompts.PLAN_ACTIONS)}")
            elif do in ("fill", "fill_many2one", "choose_radio", "check", "expect_value", "expect_invalid"):
                if target and target not in fields and target not in known_fields:
                    issues.append(f"field {target!r} is neither on the screen nor in the model")
                elif target and fields and target not in fields:
                    issues.append(f"field {target!r} exists in the model but is not visible on the new form")
            elif do == "click" and target:
                name = _button_name(target)
                if name not in buttons and name not in known_buttons:
                    issues.append(f"button {target!r} is neither on the screen nor in the source code; "
                                  "click buttons by their name= from the lists")
    return issues


def make_plan(client: OllamaClient, case: Case, model: str, screen: str, background, fields: set,
              buttons: set, folder: Path, log: Callable[[str], None]) -> dict:
    known_buttons = {b["name"] for b in background.buttons}
    known_fields = set(background.fields)
    buttons_text = knowledge.describe_buttons(background.buttons)
    issues: list[str] = []
    plan: dict = {}
    for attempt in (1, 2):
        prompt = prompts.plan_prompt(case, model=model, screen=screen, buttons=buttons_text,
                                     issues="\n".join(f"- {i}" for i in issues))
        _write(folder / f"{case.func}_{attempt}.prompt.md", prompts.PLAN_SYSTEM + "\n\n---\n\n" + prompt)
        try:
            reply = client.chat(prompts.PLAN_SYSTEM, prompt, json_mode=True)
            plan = extract_json(reply)
        except OllamaError as exc:
            log(f"[{case.id}] không lập được kế hoạch: {exc}")
            return {"steps": [], "doubts": [f"Không lập được kế hoạch: {exc}"], "issues": []}
        plan = normalize_plan(plan, buttons, known_buttons)
        _write(folder / f"{case.func}_{attempt}.json", json.dumps(plan, ensure_ascii=False, indent=2))
        issues = check_plan(plan, case, fields, buttons, known_fields, known_buttons)
        if not issues:
            break
        log(f"[{case.id}] kế hoạch còn {len(issues)} chỗ chưa khớp màn hình/Knowledge" +
            (", lập lại" if attempt == 1 else ""))
    plan["issues"] = issues
    actions = sum(len(s.get("actions", [])) for s in plan.get("steps", []))
    log(f"[{case.id}] kế hoạch: {len(plan.get('steps', []))} bước, {actions} thao tác"
        + (f", {len(issues)} chỗ chưa kiểm chứng" if issues else ", đã khớp màn hình thật"))
    return plan


OUTCOME_VI = {"passed": "Đạt", "failed": "Không đạt", "error": "Lỗi", "skipped": "Bị bỏ qua",
              "missing": "Không chạy", "static_rejected": "Code bị chặn (kiểm tra tĩnh)",
              "not_run": "Chưa chạy (--no-run)", "not_generated": "Chưa sinh được code"}


def report_markdown(report: BuildReport, full: Suite) -> str:
    by_func = {case.func: case for case in full.cases}
    if report.success:
        verdict = "ĐẠT toàn bộ"
    elif report.final and all(v == "not_run" for v in report.final.values()):
        verdict = "QUA KIỂM TRA TĨNH (chưa chạy trên Odoo)"
    else:
        verdict = "CHƯA ĐẠT"
    out = [f"# Báo cáo sinh test: {full.title}", "",
           f"- Khai báo: `{report.declaration}` (mã duyệt {report.approved_hash})",
           f"- Model Ollama: `{report.model}`",
           f"- File test: `{report.test_file}`",
           f"- Kết quả: {verdict} — {report.stopped_because}",
           "", "| Mã | Hàm | Kết quả |", "|---|---|---|"]
    for func in report.approved:
        case = by_func.get(func)
        out.append(f"| {case.id if case else '?'} | `{func}` | "
                   f"{OUTCOME_VI.get(report.final.get(func, ''), report.final.get(func, ''))} |")
    if report.not_approved:
        out += ["", "Case còn nháp, không sinh code: " + ", ".join(report.not_approved)]
    out += ["", "## Các vòng", ""]
    for r in report.rounds:
        if r.kind == "static":
            text = "kiểm tra tĩnh: " + ("đạt" if not r.static_errors else f"{len(r.static_errors)} lỗi")
        else:
            text = f"pytest {len(r.passed)}/{len(r.passed) + len(r.failed)} đạt, {r.seconds}s"
        out.append(f"- {r.case + ' ' if r.case else ''}vòng {r.number}: {text}")
        out += [f"  - {e}" for e in r.static_errors[:10]]
        out += [f"  - {f}: {m}" for f, m in r.failed.items()]
    if report.plans:
        out += ["", "## Kế hoạch từng case (đã đối chiếu màn hình thật và Knowledge)", ""]
        for func, plan in report.plans.items():
            out += [f"### `{func}`", "", "```", plan_text(plan) or "(không có)", "```", ""]
    out += ["", "Chi tiết từng vòng (prompt, trả lời của model, code, log pytest, junit.xml) nằm trong "
            "các thư mục round_NN/ cạnh file này."]
    return "\n".join(out) + "\n"
