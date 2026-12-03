"""Static gate run on every generated file before (and instead of) trusting a green pytest.

Old tests in this repo passed whatever happened because of `try: ... except: pass`; a model
under pressure to make a test pass will happily write the same. These checks reject code that
could pass without really checking anything, so a pass in the report means a real assertion ran.
"""
from __future__ import annotations

import ast
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from .spec import Suite

BROAD = {"Exception", "BaseException", "AssertionError", "TimeoutError", "PlaywrightTimeoutError",
         "Error"}
LIVE_FIXTURES = {"async_odoo_ui", "odoo_ui"}
SKIP_CALLS = {"skip", "xfail", "importorskip"}
# Playwright/AsyncOdooUI actions that do nothing unless awaited.
ASYNC_ACTIONS = {"click", "dblclick", "fill", "type", "press", "check", "uncheck", "select_option",
                 "hover", "wait_for", "wait_for_selector", "wait_for_timeout", "goto", "reload",
                 "set_input_files", "to_be_visible", "to_have_value", "to_have_text", "to_contain_text",
                 "to_have_count", "click_create", "click_save", "fill_field", "fill_many2one",
                 "step", "shot", "records", "records_after_save", "call", "create"}


@dataclass
class CheckResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors

    def as_dict(self) -> dict:
        return {"errors": self.errors, "warnings": self.warnings}


def _name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Call):
        return _name(node.func)
    return ""


def _calls(node: ast.AST) -> set[str]:
    return {_name(n.func) for n in ast.walk(node) if isinstance(n, ast.Call)}


def _verifies_directly(node: ast.AST) -> bool:
    for sub in ast.walk(node):
        if isinstance(sub, ast.Assert) and not isinstance(sub.test, ast.Constant):
            return True
        if isinstance(sub, ast.Call) and _name(sub.func) in {"expect", "raises", "fail"}:
            return True
    return False


def _caught(handler: ast.ExceptHandler) -> set[str]:
    if handler.type is None:
        return {"<bare>"}
    if isinstance(handler.type, ast.Tuple):
        return {_name(e) for e in handler.type.elts}
    return {_name(handler.type)}


def _trivial(body: list[ast.stmt]) -> bool:
    """A handler body that does nothing useful: pass, ..., continue, a print or a log line."""
    for stmt in body:
        if isinstance(stmt, (ast.Pass, ast.Continue, ast.Break)):
            continue
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant):
            continue
        if isinstance(stmt, ast.Expr) and _name(stmt.value) in {"print", "debug", "info", "warning",
                                                                  "exception", "error", "log"}:
            continue
        if isinstance(stmt, ast.Return) and (stmt.value is None or isinstance(stmt.value, ast.Constant)):
            continue
        return False
    return True


def _reraises(body: list[ast.stmt]) -> bool:
    return any(isinstance(n, ast.Raise) or (isinstance(n, ast.Call) and _name(n.func) == "fail")
               for stmt in body for n in ast.walk(stmt))


def _step_titles(tree: ast.AST) -> list[str]:
    titles = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and _name(node.func) == "step" and len(node.args) >= 2:
            arg = node.args[1]
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                titles.append(arg.value)
    return titles


def check_source(source: str, suite: Suite, *, discouraged: dict[str, str] | None = None) -> CheckResult:
    result = CheckResult()
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        lines = source.splitlines()
        where = lines[exc.lineno - 1].strip() if exc.lineno and exc.lineno <= len(lines) else ""
        result.errors.append(f"Lỗi cú pháp dòng {exc.lineno}: {exc.msg}  ->  {where}")
        return result

    functions = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    wanted = [case.func for case in suite.approved_cases]

    # 1. exactly the approved cases, each a real async test using a live Odoo session
    tests = [name for name in functions if name.startswith("test_")]
    for name in wanted:
        if name not in functions:
            result.errors.append(f"Thiếu hàm {name} (mỗi case đã duyệt phải có đúng một hàm test)")
    for name in tests:
        if name not in wanted:
            result.errors.append(f"Hàm {name} không có trong khai báo: bỏ đi, không tự thêm test")
    duplicates = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for name in {d for d in duplicates if duplicates.count(d) > 1}:
        result.errors.append(f"Hàm {name} được định nghĩa nhiều lần")

    def reach(start: set[str]) -> set[str]:
        """`start` plus every module function that calls one of them, transitively."""
        found, changed = set(start), True
        while changed:
            changed = False
            for name, fn in functions.items():
                if name not in found and _calls(fn) & found:
                    found.add(name)
                    changed = True
        return found

    # 2. every test reaches a real assertion (directly or through module helpers)
    verifying = reach({name for name, fn in functions.items() if _verifies_directly(fn)})
    # Records named by the test (fill_field("name", ...)) need the cleanup token; flows that
    # save documents numbered by Odoo (a purchase order) on real master data do not.
    def names_record(fn: ast.AST) -> bool:
        return any(isinstance(n, ast.Call) and _name(n.func) == "fill_field" and n.args
                   and isinstance(n.args[0], ast.Constant) and n.args[0].value in ("name", "display_name")
                   for n in ast.walk(fn))
    saving = reach({name for name, fn in functions.items() if names_record(fn)})
    tokened = reach({name for name, fn in functions.items()
                     if any(isinstance(n, ast.Attribute) and n.attr == "token" for n in ast.walk(fn))})
    kinds = {case.func: case.kind for case in suite.approved_cases}
    for name in wanted:
        fn = functions.get(name)
        if fn is None:
            continue
        if not isinstance(fn, ast.AsyncFunctionDef):
            result.errors.append(f"{name} phải là 'async def' (bộ test dùng async_odoo_ui)")
        params = [a.arg for a in fn.args.args]
        if not LIVE_FIXTURES & set(params):
            result.errors.append(f"{name} phải nhận fixture async_odoo_ui (nếu không pytest sẽ bỏ "
                                 "qua test và không có gì được kiểm tra)")
        if "guide" not in params:
            result.errors.append(f"{name} phải nhận fixture guide (đặt cuối danh sách tham số)")
        elif params[-1] != "guide":
            result.errors.append(f"{name}: tham số guide phải đứng cuối")
        if kinds.get(name) == "positive" and name in saving and name not in tokened:
            result.errors.append(f"{name} đặt tên bản ghi qua giao diện nhưng không dùng odoo_data.token: "
                                 "đặt tên token + tên và odoo_data.register(...) để dọn sau khi chạy")
        if name not in verifying:
            result.errors.append(f"{name} không có assert/expect/pytest.raises nào: test như vậy "
                                 "luôn pass, không được chấp nhận")

    # Scaffold functions (named _ai_*) may skip on purpose, e.g. a dependency that failed.
    scaffold = {id(n) for fn in tree.body if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef))
                and fn.name.startswith("_ai_") for n in ast.walk(fn)}
    for name in [n for n in functions if n.startswith("_ai_")]:
        if [f.name for f in tree.body if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))].count(name) > 1:
            result.errors.append(f"Không định nghĩa lại {name}: hàm này thuộc khung cố định")

    # 3. nothing that turns a failure into a pass
    for node in ast.walk(tree):
        if id(node) in scaffold:
            continue
        if isinstance(node, ast.Try):
            protects_check = any(_verifies_directly(stmt) for stmt in node.body)
            for handler in node.handlers:
                caught = _caught(handler)
                broad = bool(caught & (BROAD | {"<bare>"}))
                where = f"dòng {handler.lineno}"
                if "<bare>" in caught:
                    result.errors.append(f"{where}: 'except:' trần bị cấm; bắt đúng loại lỗi và raise lại")
                elif _trivial(handler.body) and not _reraises(handler.body):
                    result.errors.append(f"{where}: except {', '.join(sorted(caught))} rồi bỏ qua "
                                         "(pass/print) sẽ che lỗi: bỏ try/except hoặc raise lại")
                elif broad and protects_check and not _reraises(handler.body):
                    result.errors.append(f"{where}: try bọc assert/expect mà except {', '.join(sorted(caught))} "
                                         "không raise lại: lỗi kiểm tra bị nuốt mất")
        if isinstance(node, ast.Call):
            called = _name(node.func)
            if called == "suppress":
                result.errors.append(f"dòng {node.lineno}: contextlib.suppress che lỗi, không dùng")
            if called in SKIP_CALLS and isinstance(node.func, ast.Attribute) \
                    and _name(node.func.value) in {"pytest", "mark"}:
                result.errors.append(f"dòng {node.lineno}: không dùng pytest.{called} trong test sinh "
                                     "tự động (case bị bỏ qua không tính là đạt)")
            if called in (discouraged or {}):
                result.errors.append(f"dòng {node.lineno}: helper {called}() đang hỏng trên Odoo 17; "
                                     f"thay bằng: {discouraged[called]}")
            if called == "wait_for_timeout" and node.args and isinstance(node.args[0], ast.Constant) \
                    and isinstance(node.args[0].value, (int, float)) and node.args[0].value > 5000:
                result.warnings.append(f"dòng {node.lineno}: chờ cứng {node.args[0].value} ms; nên "
                                       "chờ điều kiện bằng expect(...)")
        if isinstance(node, ast.Call) and _name(node.func) == "fill_field" and len(node.args) >= 2 \
                and isinstance(node.args[0], ast.Constant) and node.args[0].value == "name" \
                and isinstance(node.args[1], ast.Subscript) \
                and isinstance(node.args[1].slice, ast.Constant) and node.args[1].slice.value == "name":
            result.errors.append(f"dòng {node.lineno}: nhập tên không có token "
                                 "(fill_field(\"name\", case[\"name\"])): bản ghi sẽ không được dọn; "
                                 "nhập odoo_data.token + \" \" + case[\"name\"]")
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) \
                and isinstance(node.value.func, ast.Attribute) and node.value.func.attr in ASYNC_ACTIONS:
            result.errors.append(f"dòng {node.lineno}: thiếu await trước .{node.value.func.attr}(...): "
                                 "lệnh không chạy và lỗi bị bỏ qua")
        if isinstance(node, ast.Assert) and isinstance(node.test, ast.Constant):
            result.errors.append(f"dòng {node.lineno}: 'assert {node.test.value!r}' luôn đúng, không kiểm tra gì")
        if isinstance(node, ast.Attribute) and node.attr in {"skip", "skipif", "xfail"} \
                and _name(node.value) == "mark":
            result.errors.append(f"dòng {node.lineno}: không đánh dấu skip/xfail cho test sinh tự động")

    # 3b. a test reads only the CASE_DATA keys its case declares (else KeyError at run time)
    for case in suite.approved_cases:
        fn = functions.get(case.func)
        if fn is None:
            continue
        aliases = {t.id for n in ast.walk(fn) if isinstance(n, ast.Assign)
                   for t in n.targets if isinstance(t, ast.Name)
                   and isinstance(n.value, ast.Subscript) and _name(n.value.value) == "CASE_DATA"}
        for n in ast.walk(fn):
            if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Name) and n.value.id in aliases \
                    and isinstance(n.slice, ast.Constant) and n.slice.value not in case.data:
                known = ", ".join(case.data) or "(không có khóa nào)"
                result.errors.append(f"{case.func} dòng {n.lineno}: case không có khóa {n.slice.value!r} "
                                     f"trong CASE_DATA (chỉ có: {known})")

    # 3c. chained cases run in file order, so the functions must keep the declared order
    if any(case.depends for case in suite.approved_cases):
        declared = [case.func for case in suite.approved_cases]
        present = [n.name for n in tree.body if isinstance(n, ast.AsyncFunctionDef) and n.name in declared]
        if present != [f for f in declared if f in present]:
            result.errors.append("Các hàm test phải giữ đúng thứ tự khai báo (case sau dùng kết quả case "
                                 f"trước): {declared}")

    # 3d. every declared assumption is announced in the run log
    for case in suite.approved_cases:
        fn = functions.get(case.func)
        if fn is None or not case.assumptions:
            continue
        said = {n.args[0].value for stmt in fn.body for n in ast.walk(stmt)  # body only: not the marker
                if isinstance(n, ast.Call) and _name(n.func) == "assumption"
                and n.args and isinstance(n.args[0], ast.Constant)}
        missing = [code for code, _ in case.assumptions if code and code not in said]
        if missing:
            result.errors.append(f"{case.func}: gọi assumption(\"<mã>\", \"<nội dung>\") cho giả định {missing}")

    # 4. the app is opened the declared way, not by guessing menu labels
    if suite.menu:
        called = _calls(tree)
        if called & {"go_to_menu", "go_to_app", "get_by_text"} and "open_app" not in called:
            result.errors.append("Mở ứng dụng bằng `await open_app(ui)` (đã có sẵn ở phần đầu file, đọc "
                                 f"menus/{suite.menu}.json); không tự đoán nhãn menu bằng go_to_menu/"
                                 "go_to_app/get_by_text")
        if "open_app" in {n.name for n in tree.body if isinstance(n, ast.AsyncFunctionDef)} and \
                [n.name for n in tree.body if isinstance(n, ast.AsyncFunctionDef)].count("open_app") > 1:
            result.errors.append("Không định nghĩa lại open_app: dùng hàm có sẵn")

    # 5. the steps the tester approved are the steps the code announces, with the approved
    #    "cách làm" as their text: it is what the Word guide prints for that step
    titles = set(_step_titles(tree))
    hows = _step_hows(tree)
    shooting = reach({name for name, fn in functions.items() if "shot" in _calls(fn)})
    for case in suite.approved_cases:
        missing = [s.title for s in case.steps if s.title not in titles]
        if missing:
            result.errors.append(f"{case.func}: chưa gọi guide.step(ui, \"<tiêu đề>\", ...) cho các "
                                 f"bước {missing} (tiêu đề phải trùng khít FLOWS)")
        for step in case.steps:
            used = hows.get(step.title)
            if step.how and used is not None and step.how not in used:
                result.errors.append(f"{case.func}: guide.step \"{step.title}\" phải dùng đúng chữ cách làm "
                                     f"tester đã duyệt: \"{step.how}\" (đây là nội dung tài liệu Word)")
        if case.func in functions and case.func not in shooting:
            result.errors.append(f"{case.func}: chưa gọi await guide.shot(ui) sau thao tác: tài liệu "
                                 "hướng dẫn Word sẽ thiếu ảnh")
    return result


def _step_hows(tree: ast.AST) -> dict:
    """guide.step title -> the literal 'how' texts it is called with ('<computed>' otherwise)."""
    found: dict = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and _name(node.func) == "step" and len(node.args) >= 2 \
                and isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, str):
            how = node.args[2] if len(node.args) >= 3 else next(
                (k.value for k in node.keywords if k.arg == "how"), None)
            text = how.value if isinstance(how, ast.Constant) and isinstance(how.value, str) else "<computed>"
            found.setdefault(node.args[1].value, set()).add(text)
    return found


# Lint findings that never change what a test checks: fixed or reported, never a retry.
COSMETIC = ("F401", "F541", "F841")


def run_ruff(python: str, file: Path, cwd: Path) -> tuple[list[str], list[str]]:
    """(errors, warnings) of the pyflakes class if ruff is installed.

    Unused imports are removed first (an unused `from odoo.exceptions import ...` would also
    break the import of the test); undefined names, redefinitions and the like are errors.
    """
    base = [python, "-m", "ruff", "check", "--no-cache", "--output-format", "concise"]
    try:
        subprocess.run(base + ["--select", "F401", "--fix", str(file)], cwd=cwd,
                       capture_output=True, text=True, timeout=60)
        completed = subprocess.run(base + ["--select", "F", str(file)], cwd=cwd,
                                   capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return [], []
    if "No module named ruff" in completed.stderr:
        return [], []
    lines = [line for line in completed.stdout.splitlines()
             if line.strip() and ":" in line and not line.startswith(("Found", "[*]"))]
    source = file.read_text(encoding="utf-8").splitlines()

    def with_code(line: str) -> str:
        # The model never sees the assembled file's line numbers, so show the offending line.
        parts = line.split(":")
        number = parts[1] if len(parts) > 2 else ""
        if number.isdigit() and 0 < int(number) <= len(source):
            return line + "  ->  " + source[int(number) - 1].strip()
        return line

    lines = [with_code(line) for line in lines]
    errors = [line for line in lines if not any(code in line for code in COSMETIC)]
    return errors, [line for line in lines if line not in errors]


def run_header_check(python: str, file: Path, cwd: Path) -> list[str]:
    script = cwd / ".claude/skills/odoo-test-case-writer/scripts/check_header.py"
    if not script.is_file():
        return []
    completed = subprocess.run([python, str(script), str(file)], cwd=cwd, capture_output=True,
                               text=True, timeout=60)
    if completed.returncode == 0:
        return []
    lines = (completed.stdout + completed.stderr).splitlines()
    return [line.split(": error: ", 1)[-1] for line in lines if ": error: " in line] or lines[-5:]


def check_imports(source: str, repo: Path) -> list[str]:
    """`from odoo_playwright.x import y` must name something module x really defines."""
    if not (repo / "src" / "odoo_playwright").is_dir():
        return []  # framework source not in this repo: nothing to check against
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    errors = []
    for node in tree.body:
        if not (isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("odoo_playwright.")):
            continue
        file = repo / "src" / Path(*node.module.split(".")).with_suffix(".py")
        if not file.is_file():
            errors.append(f"import: module {node.module} không tồn tại")
            continue
        defined = set()
        for item in ast.parse(file.read_text(encoding="utf-8")).body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                defined.add(item.name)
            elif isinstance(item, ast.Assign):
                defined |= {t.id for t in item.targets if isinstance(t, ast.Name)}
            elif isinstance(item, (ast.Import, ast.ImportFrom)):
                defined |= {(a.asname or a.name).split(".")[0] for a in item.names}
        missing = [a.name for a in node.names if a.name not in defined and a.name != "*"]
        if missing:
            errors.append(f"import: {node.module} không có {missing} (đừng tự đặt tên hàm của framework; "
                          "dùng hàm có sẵn ở phần đầu file hoặc trong API)")
    return errors
