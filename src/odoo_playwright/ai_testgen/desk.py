"""Bàn điều phối Ollama: a local web page to queue work for Ollama and review it.

    python -m odoo_playwright.ai_testgen serve            # http://127.0.0.1:8790

One worker thread runs the queue one task at a time (a 12B model fills the machine): draft
test cases, build-and-fix a test from approved cases, or re-run a test suite. Tasks, their
steps and per-case results live in ai_runs/desk.sqlite, so the page survives a restart.
The server only listens on 127.0.0.1 and only reads/writes inside the repository.
Standard library only.
"""
from __future__ import annotations

import ast
import json
import re
import sqlite3
import threading
import time
import traceback
from collections import Counter
from datetime import datetime, timedelta
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from . import context, orchestrator, render, runner
from .ollama import OllamaClient, OllamaError
from .spec import SpecError, ascii_slug, load_suite, set_case_statuses

PAGE = Path(__file__).with_name("desk.html")

STEPS = {
    "draft": [("context", "Đọc brief và tài liệu XB-KNOWLEDGE"), ("write", "Ollama viết test case nháp"),
              ("save", "Ghi testcases/<bộ>.md"), ("review", "Chờ tester duyệt")],
    "build": [("read", "Đọc case đã duyệt"), ("probe", "Mở trình duyệt, đọc DOM màn hình thật"),
              ("plan", "Lập kế hoạch từng bước (đối chiếu DOM và Knowledge)"),
              ("write", "Ollama viết từng case"), ("static", "Kiểm tra chống pass giả"),
              ("pytest", "Chạy pytest case đang làm"), ("fix", "Ollama sửa theo lỗi và DOM lúc lỗi"),
              ("final", "Chạy lại cả file"), ("report", "Báo cáo")],
    "run": [("prepare", "Chuẩn bị bộ test"), ("pytest", "Chạy pytest --odoo-live"),
            ("read", "Đọc kết quả JUnit"), ("report", "Báo cáo")],
}
TYPE_LABEL = {"draft": "Viết nháp test case", "build": "Sinh script và chạy-sửa", "run": "Chạy lại bộ test"}
PRIORITY = {"Cao": 0, "Thường": 1, "Thấp": 2}
SKIP_DIRS = {"unit", "mcp_server", "local", "example", "__pycache__", "samples"}
AREAS = [("sale", "Bán hàng"), ("purchase", "Mua hàng"), ("stock", "Kho"), ("account", "Kế toán"),
         ("hr", "Nhân sự"), ("project", "Dự án"), ("job", "Dự án"), ("res.partner", "Dữ liệu gốc"),
         ("product", "Dữ liệu gốc")]
GATE_REASONS = [
    (r"Undefined name|F821", "Gọi tên chưa định nghĩa (thường là hàm của file mẫu)"),
    (r"cú pháp", "Lỗi cú pháp"), (r"F811|định nghĩa lại", "Định nghĩa lại hàm có sẵn"),
    (r"token", "Đặt tên bản ghi không có token dọn dữ liệu"), (r"open_app", "Tự đoán nhãn menu"),
    (r"await", "Thiếu await"), (r"không có khóa", "Đọc khóa CASE_DATA không khai báo"),
    (r"assumption", "Thiếu assumption() cho giả định"), (r"không có assert", "Test không có assert"),
    (r"cách làm", "guide.step sai chữ cách làm"), (r"guide.shot", "Thiếu guide.shot"),
    (r"guide.step", "Thiếu guide.step cho bước"), (r"bỏ qua|nuốt|except", "try/except nuốt lỗi"),
    (r"skip|xfail", "Dùng skip/xfail"), (r"click_delete|close_modal|go_to_tab", "Dùng helper đang hỏng"),
]


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def area_of(model: str) -> str:
    for prefix, label in AREAS:
        if model.startswith(prefix):
            return label
    return "Khác"


# ----------------------------------------------------------------------------- storage

class Store:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.RLock()
        with self.lock:
            self.db.executescript("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT, type TEXT, title TEXT, suite TEXT,
                status TEXT, priority TEXT, by_name TEXT, params TEXT, steps TEXT, log TEXT,
                result TEXT, created TEXT, started TEXT, ended TEXT, waits_for INTEGER,
                position REAL);
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT, task_id INTEGER, suite TEXT, func TEXT,
                outcome TEXT, at TEXT);
            """)
            # A task that was running when the server stopped will never finish: say so.
            self.db.execute("UPDATE tasks SET status='failed', ended=?, log=log || ? WHERE status='running'",
                            (now(), "\n[Máy chủ dừng khi việc đang chạy]"))
            self.db.commit()

    def add(self, type_: str, title: str, suite: str, params: dict, priority: str, by: str,
            waits_for: int | None = None) -> int:
        steps = [{"key": k, "label": label.replace("<bộ>", suite or "bộ"), "state": "todo", "text": ""}
                 for k, label in STEPS[type_]]
        with self.lock:
            position = (self.db.execute("SELECT COALESCE(MAX(position), 0) FROM tasks").fetchone()[0]) + 1
            cur = self.db.execute(
                "INSERT INTO tasks (type, title, suite, status, priority, by_name, params, steps, log, "
                "result, created, waits_for, position) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (type_, title, suite, "queued", priority, by, json.dumps(params, ensure_ascii=False),
                 json.dumps(steps, ensure_ascii=False), "", "{}", now(), waits_for, position))
            self.db.commit()
            return int(cur.lastrowid)

    def get(self, task_id: int) -> dict | None:
        with self.lock:
            row = self.db.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        return self._task(row) if row else None

    @staticmethod
    def _task(row: sqlite3.Row) -> dict:
        task = dict(row)
        for key in ("params", "steps", "result"):
            task[key] = json.loads(task[key] or ("[]" if key == "steps" else "{}"))
        task["type_label"] = TYPE_LABEL.get(task["type"], task["type"])
        return task

    def all(self, limit: int = 200) -> list[dict]:
        with self.lock:
            rows = self.db.execute("SELECT * FROM tasks ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [self._task(r) for r in rows]

    def update(self, task_id: int, **values: Any) -> None:
        for key in ("params", "steps", "result"):
            if key in values:
                values[key] = json.dumps(values[key], ensure_ascii=False)
        sets = ", ".join(f"{k}=?" for k in values)
        with self.lock:
            self.db.execute(f"UPDATE tasks SET {sets} WHERE id=?", (*values.values(), task_id))
            self.db.commit()

    def append_log(self, task_id: int, line: str) -> None:
        with self.lock:
            self.db.execute("UPDATE tasks SET log = COALESCE(log,'') || ? WHERE id=?",
                            (time.strftime("%H:%M:%S ") + line + "\n", task_id))
            self.db.commit()

    def next_task(self) -> dict | None:
        with self.lock:
            rows = self.db.execute("SELECT * FROM tasks WHERE status='queued'").fetchall()
            ready = []
            for row in rows:
                if row["waits_for"]:
                    dep = self.db.execute("SELECT status FROM tasks WHERE id=?", (row["waits_for"],)).fetchone()
                    if dep and dep["status"] != "done":
                        continue
                ready.append(row)
        ready.sort(key=lambda r: (PRIORITY.get(r["priority"], 1), r["position"]))
        return self._task(ready[0]) if ready else None

    def move(self, task_id: int, direction: str) -> None:
        with self.lock:
            queue = self.db.execute("SELECT id, position FROM tasks WHERE status='queued' ORDER BY position").fetchall()
            ids = [r["id"] for r in queue]
            if task_id not in ids:
                return
            i = ids.index(task_id)
            j = i - 1 if direction == "up" else i + 1
            if 0 <= j < len(ids):
                a, b = queue[i], queue[j]
                self.db.execute("UPDATE tasks SET position=? WHERE id=?", (b["position"], a["id"]))
                self.db.execute("UPDATE tasks SET position=? WHERE id=?", (a["position"], b["id"]))
                self.db.commit()

    def save_results(self, task_id: int, suite: str, outcomes: dict[str, str]) -> None:
        with self.lock:
            self.db.executemany("INSERT INTO results (task_id, suite, func, outcome, at) VALUES (?,?,?,?,?)",
                                [(task_id, suite, f, o, now()) for f, o in outcomes.items()])
            self.db.commit()

    def results(self, since: str) -> list[dict]:
        with self.lock:
            return [dict(r) for r in self.db.execute(
                "SELECT * FROM results WHERE at >= ? ORDER BY id", (since,)).fetchall()]


# ----------------------------------------------------------------------------- worker

class Worker(threading.Thread):
    def __init__(self, desk: Desk):
        super().__init__(daemon=True, name="ollama-desk-worker")
        self.desk = desk
        self.current: int | None = None
        self.wake = threading.Event()

    def run(self) -> None:
        while True:
            task = self.desk.store.next_task()
            if task is None:
                self.wake.wait(2)
                self.wake.clear()
                continue
            self.current = task["id"]
            try:
                self.desk.execute(task)
            except Exception as exc:  # report the failure on the task, keep serving the queue
                self.desk.store.append_log(task["id"], "Lỗi: " + "".join(
                    traceback.format_exception_only(type(exc), exc)).strip())
                self.desk.finish(task["id"], "failed", {"error": str(exc)[:500]})
            finally:
                self.current = None


class StepTracker:
    """Marks the task's steps as they happen; a step seen again (a new round) reopens it."""

    def __init__(self, store: Store, task_id: int):
        self.store, self.task_id = store, task_id
        self.steps = store.get(task_id)["steps"]

    def __call__(self, key: str, text: str = "") -> None:
        keys = [s["key"] for s in self.steps]
        if key not in keys:
            return
        index = keys.index(key)
        for i, step in enumerate(self.steps):
            if i < index and step["state"] in ("todo", "active"):
                step["state"] = "done"
            if i == index:
                step["state"] = "active"
                step["visits"] = step.get("visits", 0) + 1
                if text:
                    step["text"] = text
        self.store.update(self.task_id, steps=self.steps)

    def note(self, text: str) -> None:
        for step in self.steps:
            if step["state"] == "active":
                step["text"] = (step.get("text", "") + "\n" + text).strip()[-1200:]
        self.store.update(self.task_id, steps=self.steps)

    def close(self, final: str) -> None:
        for step in self.steps:
            if final == "review" and step["key"] == "review":
                step["state"] = "wait"
            elif step["state"] == "active":
                step["state"] = "done" if final != "failed" else "fail"
            elif final == "done" and step["state"] == "todo" and step["key"] != "fix":
                step["state"] = "done"
        self.store.update(self.task_id, steps=self.steps)


class Desk:
    def __init__(self, repo: Path, *, knowledge_dir: str = "", python: str = ""):
        self.repo = repo
        self.knowledge_dir = knowledge_dir
        self.python = runner.resolve_test_python(repo, python)
        self.store = Store(repo / "ai_runs" / "desk.sqlite")
        self.worker = Worker(self)
        self._models: tuple[float, list[str]] = (0.0, [])

    # -------------------------------------------------------------- task execution
    def finish(self, task_id: int, status: str, result: dict) -> None:
        StepTracker(self.store, task_id).close(status)
        self.store.update(task_id, status=status, result=result, ended=now())

    def client(self, task: dict) -> OllamaClient:
        client = OllamaClient()
        if task["params"].get("ollama_model"):
            client.model = task["params"]["ollama_model"]
        return client

    def execute(self, task: dict) -> None:
        self.store.update(task["id"], status="running", started=now())
        track = StepTracker(self.store, task["id"])

        def log(line: str) -> None:
            self.store.append_log(task["id"], line)
            track.note(line)

        handler = {"draft": self._draft, "build": self._build, "run": self._run}[task["type"]]
        handler(task, track, log)

    def _declaration(self, suite: str) -> Path:
        path = self.repo / "testcases" / f"{ascii_slug(suite)}.md"
        if not path.is_file():
            raise SpecError(f"Chưa có testcases/{ascii_slug(suite)}.md")
        return path

    def _draft(self, task: dict, track: StepTracker, log) -> None:
        p = task["params"]
        suite = ascii_slug(task["suite"])
        brief = self.repo / "ai_runs" / suite / f"brief-{task['id']}.md"
        brief.parent.mkdir(parents=True, exist_ok=True)
        brief.write_text(p.get("brief", ""), encoding="utf-8")
        target = orchestrator.draft(
            self.repo, brief, suite_name=suite, client=self.client(task), model=p.get("odoo_model", ""),
            menu=p.get("menu", ""), force=bool(p.get("force")), knowledge_dir=self.knowledge_dir,
            log=log, step=track)
        cases = len(load_suite(target).cases)
        track("review", f"{cases} case nháp trong {target.relative_to(self.repo)}")
        self.finish(task["id"], "review", {"file": str(target.relative_to(self.repo)), "cases": cases})

    def _build(self, task: dict, track: StepTracker, log) -> None:
        p = task["params"]
        suite = ascii_slug(task["suite"])
        report = orchestrator.build(
            self.repo, self._declaration(suite), client=self.client(task),
            max_attempts=int(p.get("max_attempts") or 4), python=self.python,
            knowledge_dir=self.knowledge_dir, notes=p.get("notes", ""), log=log, step=track)
        real = {f: o for f, o in report.final.items() if o in runner_outcomes()}
        if real:
            self.store.save_results(task["id"], suite, real)
        result = {"success": report.success, "final": report.final, "run_dir": report.run_dir,
                  "rounds": len(report.rounds), "stopped": report.stopped_because,
                  "test_file": report.test_file,
                  "plans": {f: {"text": orchestrator.plan_text(p), "issues": p.get("issues", []),
                                "doubts": p.get("doubts", [])} for f, p in report.plans.items()},
                  "per_case": [{"case": r.case, "round": r.number, "kind": r.kind,
                                "errors": r.static_errors[:3], "failed": r.failed} for r in report.rounds]}
        log(report.stopped_because)
        self.finish(task["id"], "done" if report.success else "review", result)

    def _run(self, task: dict, track: StepTracker, log) -> None:
        suite = task["suite"]
        folder = self.repo / "tests" / suite
        if not folder.is_dir() or folder.resolve().parent != (self.repo / "tests").resolve():
            raise SpecError(f"Không có bộ test tests/{suite}/")
        track("prepare")
        wanted = test_functions(folder)
        log(f"{len(wanted)} hàm test trong tests/{suite}/")
        track("pytest")
        run_dir = self.repo / "ai_runs" / suite / f"run-{task['id']}"
        result = runner.run_pytest(self.repo, folder, wanted, run_dir, python=self.python,
                                   timeout=int(task["params"].get("timeout") or 3600))
        track("read")
        outcomes = {name: o.outcome for name, o in result.outcomes.items()}
        self.store.save_results(task["id"], suite, outcomes)
        passed = sum(1 for o in outcomes.values() if o == "passed")
        log(f"Đạt {passed}/{len(outcomes)} ({result.seconds:.0f} giây). Log: {run_dir.relative_to(self.repo)}")
        track("report")
        self.finish(task["id"], "done" if result.all_passed else "failed",
                    {"final": outcomes, "run_dir": str(run_dir), "pass": passed, "total": len(outcomes)})

    # -------------------------------------------------------------- actions from the page
    def create(self, body: dict) -> int:
        type_ = body.get("type")
        if type_ not in STEPS:
            raise SpecError("Loại việc không hợp lệ")
        suite = ascii_slug(body.get("suite") or "")
        if not suite:
            raise SpecError("Cần tên bộ test")
        params = {k: body[k] for k in ("brief", "odoo_model", "menu", "ollama_model", "max_attempts",
                                       "notes", "force", "timeout") if k in body}
        if type_ == "draft" and not str(params.get("brief", "")).strip():
            raise SpecError("Cần brief cho Ollama")
        if type_ == "build":
            approved = [c for c in load_suite(self._declaration(suite)).cases if c.approved]
            if not approved:
                raise SpecError(f"testcases/{suite}.md chưa có case nào được duyệt")
        title = (body.get("title") or "").strip() or f"{TYPE_LABEL[type_]}: {suite}"
        waits = int(body["waits_for"]) if str(body.get("waits_for") or "").isdigit() else None
        task_id = self.store.add(type_, title, suite, params, body.get("priority") or "Thường",
                                 (body.get("by") or "").strip() or "Tester", waits)
        self.worker.wake.set()
        return task_id

    def act(self, task_id: int, action: str, body: dict) -> dict:
        task = self.store.get(task_id)
        if task is None:
            raise SpecError("Không có việc này")
        if action == "cancel":
            if task["status"] != "queued":
                raise SpecError("Chỉ huỷ được việc đang chờ")
            self.store.update(task_id, status="cancel", ended=now())
        elif action in ("up", "down"):
            self.store.move(task_id, action)
        elif action == "close":
            self.finish(task_id, "done", {**task["result"], "closed_by_tester": True})
        elif action == "approve":
            path = self._declaration(task["suite"])
            statuses = {k: v for k, v in (body.get("statuses") or {}).items()
                        if v in ("approved", "draft", "removed")}
            path.write_text(set_case_statuses(path.read_text(encoding="utf-8"), statuses), encoding="utf-8")
            approved = [c for c in load_suite(path).cases if c.approved]
            self.finish(task_id, "done", {**task["result"], "approved": len(approved)})
            if body.get("build") and approved:
                return {"created": self.create({"type": "build", "suite": task["suite"],
                                                "title": f"Sinh script: {task['suite']} ({len(approved)} case duyệt)",
                                                "by": body.get("by"), "notes": body.get("notes", ""),
                                                "ollama_model": task["params"].get("ollama_model")})}
        elif action == "redraft":
            current = self._declaration(task["suite"]).read_text(encoding="utf-8")
            brief = (task["params"].get("brief", "") + "\n\n## Góp ý của tester cho bản nháp trước\n"
                     + (body.get("feedback") or "") + "\n\n## Bản nháp trước\n" + current)
            self.finish(task_id, "done", {**task["result"], "redraft": True})
            return {"created": self.create({"type": "draft", "suite": task["suite"], "brief": brief,
                                            "title": task["title"] + " (viết lại theo góp ý)", "force": True,
                                            "odoo_model": task["params"].get("odoo_model", ""),
                                            "menu": task["params"].get("menu", ""), "by": body.get("by"),
                                            "ollama_model": task["params"].get("ollama_model")})}
        elif action == "rebuild":
            self.finish(task_id, "done", {**task["result"], "rebuilt": True})
            return {"created": self.create({"type": "build", "suite": task["suite"], "priority": "Cao",
                                            "title": task["title"].split(" (chạy lại")[0] + " (chạy lại theo góp ý)",
                                            "notes": body.get("notes", ""), "by": body.get("by"),
                                            "max_attempts": body.get("max_attempts") or 3,
                                            "ollama_model": task["params"].get("ollama_model")})}
        else:
            raise SpecError("Thao tác không hợp lệ")
        self.worker.wake.set()
        return {"ok": True}

    def save_declaration(self, suite: str, text: str) -> dict:
        path = self.repo / "testcases" / f"{ascii_slug(suite)}.md"
        backup = path.read_text(encoding="utf-8") if path.exists() else None
        path.write_text(text, encoding="utf-8")
        try:
            load_suite(path)
        except SpecError:
            if backup is not None:
                path.write_text(backup, encoding="utf-8")
            raise
        return {"ok": True}

    # -------------------------------------------------------------- reads for the page
    def models(self) -> list[str]:
        stamp, cached = self._models
        if time.time() - stamp > 60:
            try:
                cached = OllamaClient().models()
            except OllamaError:
                cached = []
            self._models = (time.time(), cached)
        return cached

    def state(self) -> dict:
        tasks = self.store.all()
        light = [{k: t[k] for k in ("id", "type", "type_label", "title", "suite", "status", "priority",
                                    "by_name", "created", "started", "ended", "waits_for", "position")}
                 | {"steps": [{"label": s["label"], "state": s["state"]} for s in t["steps"]],
                    "result": t["result"]} for t in tasks]
        return {"tasks": light, "current": self.worker.current, "models": self.models(),
                "default_model": OllamaClient().model, "suites": suite_names(self.repo),
                "menus": sorted(context.menus(self.repo))}

    def detail(self, task_id: int) -> dict:
        task = self.store.get(task_id)
        if task is None:
            raise SpecError("Không có việc này")
        task["log"] = (task.get("log") or "")[-8000:]
        if task["type"] == "draft" and task["status"] == "review":
            path = self.repo / "testcases" / f"{task['suite']}.md"
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                task["declaration"] = text
                try:
                    task["cases"] = [{"id": c.id, "title": c.title, "kind": c.kind, "status": c.status,
                                      "description": c.description, "steps": [[s.title, s.how] for s in c.steps],
                                      "expected": c.expected, "data": c.data, "depends": c.depends}
                                     for c in load_suite(path).cases]
                except SpecError as exc:
                    task["cases_error"] = str(exc)
                notes = re.search(r"<!-- Điểm model chưa chắc.*?:\n(.*?)-->", text, re.DOTALL)
                task["review_notes"] = [n.strip(" -") for n in notes.group(1).splitlines() if n.strip(" -")] if notes else []
        return task

    def dashboard(self) -> dict:
        return dashboard(self.repo, self.store)


def runner_outcomes() -> set[str]:
    return {"passed", "failed", "error", "skipped", "missing"}


def test_functions(folder: Path) -> list[str]:
    names = []
    for file in sorted(folder.glob("test_*.py")):
        try:
            tree = ast.parse(file.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        names += [n.name for n in tree.body
                  if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
    return names


def suite_names(repo: Path) -> list[str]:
    names = {f.stem for f in (repo / "testcases").glob("*.md")} if (repo / "testcases").is_dir() else set()
    tests = repo / "tests"
    if tests.is_dir():
        names |= {d.name for d in tests.iterdir() if d.is_dir() and d.name not in SKIP_DIRS
                  and any(d.glob("test_*.py"))}
    return sorted(names)


def dashboard(repo: Path, store: Store) -> dict:
    suites = []
    for name in suite_names(repo):
        declaration = repo / "testcases" / f"{name}.md"
        folder = repo / "tests" / name
        test_file = folder / f"test_{name}.py"
        funcs = test_functions(folder) if folder.is_dir() else []
        generated = test_file.is_file() and render.GENERATED_MARK in test_file.read_text(encoding="utf-8")
        item = {"key": name, "name": name, "model": "", "src": "ai" if declaration.is_file() else "tay",
                "cases": 0, "draft": 0, "approved": 0, "scripted": 0, "error": ""}
        if declaration.is_file():
            try:
                suite = load_suite(declaration)
                item.update(name=suite.title or name, model=suite.model, cases=len(suite.cases),
                            draft=sum(1 for c in suite.cases if not c.approved),
                            approved=sum(1 for c in suite.cases if c.approved),
                            scripted=sum(1 for c in suite.cases if c.approved and c.func in funcs and generated))
            except SpecError as exc:
                item["error"] = str(exc)[:300]
        else:
            item.update(cases=len(funcs), approved=len(funcs), scripted=len(funcs))
            source = "".join(f.read_text(encoding="utf-8") for f in folder.glob("test_*.py"))
            # The business model the suite is about: the most quoted one, master data last.
            quoted = Counter(re.findall(r"[\"']((?:sale|purchase|stock|account|hr|project|job|mrp)"
                                        r"\.[a-z_.]+)[\"']", source))
            item["model"] = quoted.most_common(1)[0][0] if quoted else (
                "res.partner" if "res.partner" in source else "")
        item["area"] = area_of(item["model"])
        suites.append(item)

    since = (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d 00:00:00")
    rows = store.results(since)
    days = [(datetime.now() - timedelta(days=6 - i)).strftime("%Y-%m-%d") for i in range(7)]
    by_suite: dict[str, dict] = {}
    for item in suites:
        mine = [r for r in rows if r["suite"] == item["key"]]
        last_task = max((r["task_id"] for r in mine), default=None)
        last = Counter(r["outcome"] for r in mine if r["task_id"] == last_task)
        trend = []
        for day in days:
            tasks_that_day = [r["task_id"] for r in mine if r["at"].startswith(day)]
            if not tasks_that_day:
                trend.append(None)
                continue
            final = max(tasks_that_day)
            trend.append(sum(1 for r in mine if r["task_id"] == final and r["outcome"] == "passed"))
        item.update(last={"pass": last.get("passed", 0), "fail": last.get("failed", 0) + last.get("error", 0),
                          "skip": last.get("skipped", 0), "notrun": last.get("missing", 0)},
                    ran=last_task is not None, runs=trend,
                    last_at=max((r["at"] for r in mine), default=""))
        by_suite[item["key"]] = item

    gate, rounds = Counter(), {}
    for report_file in sorted((repo / "ai_runs").glob("*/*/report.json")):
        try:
            report = json.loads(report_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for r in report.get("rounds", []):
            for error in r.get("static_errors", []):
                gate[next((label for pattern, label in GATE_REASONS if re.search(pattern, error, re.IGNORECASE)),
                          "Khác")] += 1
        if report.get("suite") and all(v == "passed" for v in report.get("final", {}).values()) and report.get("final"):
            rounds[report["suite"]] = report.get("kept_round")
    for key, value in rounds.items():
        if key in by_suite:
            by_suite[key]["rounds"] = value
    return {"suites": suites, "days": [f"{d[8:10]}/{d[5:7]}" for d in days],
            "gate": gate.most_common(), "generated_at": now()}


# ----------------------------------------------------------------------------- http

class Handler(BaseHTTPRequestHandler):
    desk: Desk

    def log_message(self, format: str, *args: Any) -> None:  # keep the terminal quiet
        return

    def _send(self, status: int, body: bytes, kind: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, data: Any, status: int = 200) -> None:
        self._send(status, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length") or 0)
        if length > 2_000_000:
            raise SpecError("Nội dung quá lớn")
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw.decode("utf-8") or "{}")

    def _guard(self) -> bool:
        # Only pages served from this server may call the API (no cross-site form posts).
        origin = self.headers.get("Origin")
        host = self.headers.get("Host", "")
        if origin and origin.split("//", 1)[-1] != host:
            self._json({"error": "Sai nguồn gọi"}, HTTPStatus.FORBIDDEN)
            return False
        return True

    def do_GET(self) -> None:
        try:
            path = self.path.split("?", 1)[0]
            if path in ("/", "/index.html"):
                self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
            elif path == "/api/state":
                self._json(self.desk.state())
            elif path == "/api/dashboard":
                self._json(self.desk.dashboard())
            elif m := re.fullmatch(r"/api/tasks/(\d+)", path):
                self._json(self.desk.detail(int(m.group(1))))
            elif m := re.fullmatch(r"/api/declarations/([a-z0-9_]+)", path):
                file = self.desk.repo / "testcases" / f"{m.group(1)}.md"
                self._json({"text": file.read_text(encoding="utf-8") if file.is_file() else ""})
            else:
                self._json({"error": "Không có"}, HTTPStatus.NOT_FOUND)
        except SpecError as exc:
            self._json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)

    def do_POST(self) -> None:
        if not self._guard():
            return
        try:
            path, body = self.path.split("?", 1)[0], self._body()
            if path == "/api/tasks":
                self._json({"id": self.desk.create(body)})
            elif m := re.fullmatch(r"/api/tasks/(\d+)/([a-z]+)", path):
                self._json(self.desk.act(int(m.group(1)), m.group(2), body))
            elif m := re.fullmatch(r"/api/declarations/([a-z0-9_]+)", path):
                self._json(self.desk.save_declaration(m.group(1), str(body.get("text", ""))))
            else:
                self._json({"error": "Không có"}, HTTPStatus.NOT_FOUND)
        except (SpecError, ValueError, KeyError) as exc:
            self._json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)


def serve(repo: Path, *, port: int = 8790, knowledge_dir: str = "", python: str = "") -> None:
    desk = Desk(repo, knowledge_dir=knowledge_dir, python=python)
    desk.worker.start()
    Handler.desk = desk
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Bàn điều phối Ollama: http://127.0.0.1:{port}  (Ctrl+C để dừng)")
    print(f"Repo: {repo} · dữ liệu: ai_runs/desk.sqlite · Ollama: {OllamaClient().model}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Đã dừng.")
    finally:
        server.server_close()
