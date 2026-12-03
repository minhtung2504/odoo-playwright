"""Check a generated Odoo test file against the real odoo_playwright API before running it live.

Catches, without touching Odoo, the mistakes that otherwise surface one pytest run at a time:
missing fixtures, unknown helper methods, wrong arguments, a coroutine that is never awaited (or a
plain method that is), a field list passed where `records_after_save` wants a domain, menus that
do not exist, and CASE_DATA / CASES / FLOWS / guide.step titles that drifted apart.

    python scripts/check_test.py tests/<flow>/test_<flow>.py     # exit 1 when an ERROR is found
    python scripts/check_test.py --api                           # print the API reference

Run it with the test venv's python (the one that has odoo_playwright installed).
"""
from __future__ import annotations

import argparse
import ast
import importlib
import inspect
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pytest  # noqa: E402
from playwright.async_api import Page  # noqa: E402
from playwright.sync_api import Page as SyncPage  # noqa: E402

from odoo_playwright.testing import guide as guide_module  # noqa: E402
from odoo_playwright.testing import support  # noqa: E402
from odoo_playwright.ui import OdooUI  # noqa: E402
from odoo_playwright.ui_async import AsyncOdooUI  # noqa: E402
from odoo_playwright.wait import AsyncWaitHelper, WaitHelper  # noqa: E402

# Variable names a test file uses for each library object. A parameter annotated with the class
# is recognised too.
RECEIVERS = {
    "ui": AsyncOdooUI, "async_odoo_ui": AsyncOdooUI, "session_ui": AsyncOdooUI,
    "data": support.OdooData, "odoo_data": support.OdooData, "readonly_data": support.OdooData,
    "guide": guide_module.GuideCase,
}
ANNOTATIONS = {"AsyncOdooUI": AsyncOdooUI, "OdooData": support.OdooData, "OdooUI": OdooUI}
# In a plain `def` the UI is the synchronous one (fixture `odoo_ui`).
SYNC_RECEIVERS = {"ui": OdooUI, "odoo_ui": OdooUI, "odoo_page": OdooUI}
UI_PARTS = {AsyncOdooUI: (AsyncWaitHelper, Page), OdooUI: (WaitHelper, SyncPage)}
# Helpers that misbehave on Odoo 17 Xboss; see SKILL.md "Bẫy đã gặp".
DISCOURAGED = {
    "click_delete": "xoá qua RPC trong fixture dọn dữ liệu thay vì bấm menu Action",
    "close_modal": "bấm nút trong .modal-dialog:visible bằng locator",
    "go_to_tab": "ui.page.locator('.o_notebook .nav-link', has_text='<nhãn>').click()",
}
SPAWNERS = {"gather", "create_task", "ensure_future", "wait_for", "shield", "run"}
FIXTURE_BUILTINS = {"request"}


class Report:
    def __init__(self, path: Path):
        self.path = path
        self.items: list[tuple[str, int, str]] = []

    def error(self, line: int, text: str) -> None:
        self.items.append(("ERROR", line, text))

    def warn(self, line: int, text: str) -> None:
        self.items.append(("WARN", line, text))

    def print(self) -> int:
        rel = os.path.relpath(self.path, ROOT)
        for level, line, text in sorted(self.items, key=lambda item: (item[1], item[0])):
            print(f"{level:5} {rel}:{line}: {text}")
        errors = sum(1 for item in self.items if item[0] == "ERROR")
        warns = len(self.items) - errors
        print(f"\n{errors} lỗi, {warns} cảnh báo" + ("" if errors else " — có thể chạy pytest --odoo-live"))
        return 1 if errors else 0


# ---------------------------------------------------------------- collection (real pytest)
class _Collector:
    """pytest plugin: record unresolved fixtures and the module's declarations, before the
    odoo_playwright plugin deselects live tests."""

    def __init__(self):
        self.missing: dict[str, list[str]] = {}
        self.module = None
        self.errors: list[str] = []

    @pytest.hookimpl(tryfirst=True)
    def pytest_collection_modifyitems(self, items):
        for item in items:
            info = getattr(item, "_fixtureinfo", None)
            if info is None:
                continue
            gone = [name for name in info.names_closure
                    if name not in info.name2fixturedefs and name not in FIXTURE_BUILTINS]
            if gone:
                self.missing[item.originalname or item.name] = gone
            self.module = self.module or getattr(item, "module", None)

    def pytest_collectreport(self, report):
        if report.failed:
            self.errors.append(str(report.longrepr)[-1500:])


def collect(path: Path) -> _Collector:
    plugin = _Collector()
    cwd = os.getcwd()
    os.chdir(ROOT)
    try:
        with open(os.devnull, "w") as sink:
            stdout, sys.stdout = sys.stdout, sink
            try:
                pytest.main([str(path), "--collect-only", "-q", "-p", "no:cacheprovider"],
                            plugins=[plugin])
            finally:
                sys.stdout = stdout
    finally:
        os.chdir(cwd)
    return plugin


# ---------------------------------------------------------------- static analysis helpers
def parents(tree: ast.AST) -> dict[ast.AST, ast.AST]:
    links = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            links[child] = node
    return links


def literal(node):
    try:
        return ast.literal_eval(node)
    except Exception:
        return None


def receiver_class(node: ast.AST, scope_types: dict[str, type]):
    """The library class an expression like `ui`, `ui.wait`, `ui.page` refers to."""
    if isinstance(node, ast.Name):
        return scope_types.get(node.id)
    if isinstance(node, ast.Attribute):
        owner = receiver_class(node.value, scope_types)
        if owner in UI_PARTS and node.attr in ("wait", "page"):
            return UI_PARTS[owner][0 if node.attr == "wait" else 1]
    return None


def bind(func, call: ast.Call, drop_self: bool) -> str | None:
    """Why `call` cannot bind to `func`'s signature, or None when it can."""
    if any(isinstance(a, ast.Starred) for a in call.args) or any(k.arg is None for k in call.keywords):
        return None
    try:
        signature = inspect.signature(func)
    except (TypeError, ValueError):
        return None
    args = [object()] * (len(call.args) + (1 if drop_self else 0))
    try:
        signature.bind(*args, **{k.arg: object() for k in call.keywords})
    except TypeError as exc:
        shown = str(signature).replace("(self, ", "(").replace("(self)", "()")
        return f"{exc} — chữ ký thật: {shown}"
    return None


def is_async(func) -> bool:
    return inspect.iscoroutinefunction(func) or inspect.isasyncgenfunction(func)


class FileChecker:
    def __init__(self, path: Path, report: Report, declared: dict):
        self.path = path
        self.report = report
        self.source = path.read_text(encoding="utf-8")
        self.tree = ast.parse(self.source, str(path))
        self.parent = parents(self.tree)
        self.declared = declared
        self.functions = {n.name: n for n in self.tree.body
                          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
        self.imports: dict[str, object] = {}
        for node in self.tree.body:
            if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("odoo_playwright"):
                try:
                    module = importlib.import_module(node.module)
                except Exception as exc:
                    report.error(node.lineno, f"không import được {node.module}: {exc}")
                    continue
                for alias in node.names:
                    if not hasattr(module, alias.name):
                        report.error(node.lineno, f"{node.module} không có '{alias.name}'")
                    else:
                        self.imports[alias.asname or alias.name] = getattr(module, alias.name)
        self.menus = self._menus()

    # ---- helpers
    def _menus(self) -> dict:
        folder = ROOT / "menus"
        result = {}
        for file in folder.glob("*.json"):
            try:
                result[file.stem] = json.loads(file.read_text(encoding="utf-8"))
            except Exception:
                pass
        return result

    def is_fixture(self, func) -> bool:
        for deco in func.decorator_list:
            text = ast.unparse(deco)
            if "fixture" in text:
                return True
        return False

    def tests(self):
        return [f for name, f in self.functions.items() if name.startswith("test_")]

    def scope_types(self, func) -> dict[str, type]:
        types = dict(RECEIVERS if isinstance(func, ast.AsyncFunctionDef) else SYNC_RECEIVERS)
        for arg in func.args.args + func.args.kwonlyargs:
            if arg.annotation is not None:
                cls = ANNOTATIONS.get(ast.unparse(arg.annotation))
                if cls:
                    types[arg.arg] = cls
        # `ui, data = async_odoo_ui, odoo_data` and `ui = async_odoo_ui`
        for node in ast.walk(func):
            if isinstance(node, ast.Assign) and len(node.targets) == 1:
                target, value = node.targets[0], node.value
                pairs = []
                if isinstance(target, ast.Tuple) and isinstance(value, ast.Tuple):
                    pairs = list(zip(target.elts, value.elts))
                elif isinstance(target, ast.Name):
                    pairs = [(target, value)]
                for t, v in pairs:
                    if isinstance(t, ast.Name) and isinstance(v, ast.Name):
                        cls = types.get(v.id)
                        if cls:
                            types[t.id] = cls
                    if isinstance(t, ast.Name) and isinstance(v, ast.Call) and ast.unparse(v.func) in ANNOTATIONS:
                        types[t.id] = ANNOTATIONS[ast.unparse(v.func)]
        return types

    def awaited(self, call: ast.Call) -> bool:
        parent = self.parent.get(call)
        if isinstance(parent, ast.Await):
            return True
        # Handed to asyncio.gather / create_task / ...: awaited there.
        while parent is not None and not isinstance(parent, ast.stmt):
            if isinstance(parent, ast.Call):
                name = parent.func.attr if isinstance(parent.func, ast.Attribute) else getattr(parent.func, "id", "")
                if name in SPAWNERS:
                    return True
            parent = self.parent.get(parent)
        return False

    def is_awaited_target(self, call: ast.Call) -> bool:
        return isinstance(self.parent.get(call), ast.Await)

    # ---- checks
    def check_calls(self) -> None:
        for func in [n for n in ast.walk(self.tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]:
            types = self.scope_types(func)
            for node in ast.walk(func):
                if isinstance(node, ast.Call):
                    self.check_call(node, types)

    def check_call(self, call: ast.Call, types) -> None:
        target, drop_self, label = None, False, ast.unparse(call.func)
        if isinstance(call.func, ast.Attribute):
            owner = receiver_class(call.func.value, types)
            if owner is not None:
                if not hasattr(owner, call.func.attr):
                    hint = self.suggest(owner, call.func.attr)
                    self.report.error(call.lineno, f"{label}: {owner.__name__} không có method "
                                                   f"'{call.func.attr}'" + hint)
                    return
                target, drop_self = getattr(owner, call.func.attr), True
                if call.func.attr in DISCOURAGED and owner is AsyncOdooUI:
                    self.report.warn(call.lineno, f"{label}: không ổn định trên Odoo 17 Xboss; "
                                                  f"dùng {DISCOURAGED[call.func.attr]}")
                if owner in (Page, SyncPage) and call.func.attr == "wait_for_timeout":
                    self.report.warn(call.lineno, "wait_for_timeout: chờ cố định dễ chập chờn; dùng expect(...), "
                                                  "records_after_save hoặc wait_for_function")
        elif isinstance(call.func, ast.Name):
            if call.func.id in self.imports:
                target = self.imports[call.func.id]
                if inspect.isclass(target):
                    target = target.__init__
                    drop_self = True
            elif call.func.id in self.functions:
                local = self.functions[call.func.id]
                if self.is_fixture(local):
                    self.report.error(call.lineno, f"gọi trực tiếp fixture '{call.func.id}'; "
                                                   "khai báo nó làm tham số của test")
                    return
                is_coro = isinstance(local, ast.AsyncFunctionDef)
                self.await_rule(call, label, is_coro)
                return
        if target is None or not callable(target):
            return
        problem = bind(target, call, drop_self)
        if problem:
            self.report.error(call.lineno, f"{label}(...): {problem}")
        self.await_rule(call, label, is_async(target))
        self.domain_rule(call, target)

    def suggest(self, owner, name) -> str:
        import difflib

        options = [n for n in dir(owner) if not n.startswith("_")]
        close = difflib.get_close_matches(name, options, n=3)
        return f" (gần giống: {', '.join(close)})" if close else ""

    def await_rule(self, call: ast.Call, label: str, coroutine: bool) -> None:
        if coroutine and not self.awaited(call):
            self.report.error(call.lineno, f"{label}(...) là async nhưng không có await: lệnh không chạy")
        if not coroutine and self.is_awaited_target(call):
            self.report.error(call.lineno, f"await {label}(...): hàm này không phải async, bỏ await")

    def domain_rule(self, call: ast.Call, target) -> None:
        name = getattr(target, "__name__", "")
        if name not in ("records_after_save", "records"):
            return
        args = list(call.args)
        domain = args[1] if len(args) > 1 else next((k.value for k in call.keywords if k.arg == "domain"), None)
        if isinstance(domain, ast.List) and domain.elts and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str) for e in domain.elts):
            self.report.error(call.lineno, f"{name}: đối số thứ 2 là domain (list tuple), không phải danh sách "
                                           "field. Dạng đúng: (model, [(\"id\", \"=\", order_id)], [\"field\", ...])")

    def check_menus(self) -> None:
        for call in ast.walk(self.tree):
            if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "open_menu"):
                continue
            name = literal(call.args[1]) if len(call.args) > 1 else None
            sub = literal(call.args[2]) if len(call.args) > 2 else literal(
                next((k.value for k in call.keywords if k.arg == "submenu"), None))
            if isinstance(name, str) and name not in self.menus:
                self.report.error(call.lineno, f"open_menu: không có menus/{name}.json "
                                               f"(có: {', '.join(sorted(self.menus))})")
            elif isinstance(name, str) and isinstance(sub, str):
                subs = self.menus[name].get("submenus", {})
                if sub not in subs:
                    self.report.error(call.lineno, f"open_menu: menus/{name}.json không có submenu '{sub}' "
                                                   f"(có: {', '.join(subs) or 'không có'})")
            if name == "sales" and sub == "quotations":
                self.report.warn(call.lineno, "open_menu(ui, 'sales', 'quotations') treo trên Xboss; dùng open_sales(ui)")

    def inline_body(self, func, depth=0, seen=None):
        """Statements of `func` with same-file helper calls expanded, in execution order."""
        seen = seen or set()
        for node in ast.walk(func):
            yield node
            if depth < 3 and isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                helper = self.functions.get(node.func.id)
                if helper is not None and helper.name not in seen and not self.is_fixture(helper):
                    yield from self.inline_body(helper, depth + 1, seen | {helper.name})

    def step_titles(self, func, depth=0, seen=None):
        """guide.step titles in source order, following same-file helpers."""
        seen = seen or set()
        calls = sorted((n for n in ast.walk(func) if isinstance(n, ast.Call)),
                       key=lambda n: (n.lineno, n.col_offset))
        for call in calls:
            text = ast.unparse(call.func)
            if text.endswith("guide.step") and len(call.args) >= 2:
                yield call.lineno, literal(call.args[1])
            elif isinstance(call.func, ast.Name) and depth < 3:
                helper = self.functions.get(call.func.id)
                if helper is not None and helper.name not in seen and not self.is_fixture(helper):
                    yield from self.step_titles(helper, depth + 1, seen | {helper.name})

    def check_tests(self) -> None:
        tests = self.tests()
        names = {t.name for t in tests}
        guided = "GuideSpec(" in self.source
        for table in ("CASE_DATA", "CASES", "FLOWS") if guided else ():
            value = self.declared.get(table)
            if value is None:
                self.report.error(1, f"thiếu {table} trong khối KHAI BÁO")
                continue
            extra, missing = set(value) - names, names - set(value)
            if extra:
                self.report.error(1, f"{table} có khoá không ứng với hàm test nào: {sorted(extra)}")
            if missing:
                self.report.error(1, f"{table} thiếu khoá cho hàm test: {sorted(missing)}")
        case_data = self.declared.get("CASE_DATA") or {}
        flows = self.declared.get("FLOWS") or {}
        for node in ast.walk(self.tree):
            if (isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name)
                    and node.value.id in ("CASE_DATA", "CASES", "FLOWS")):
                key = literal(node.slice)
                table = self.declared.get(node.value.id) or {}
                if isinstance(key, str) and table and key not in table:
                    self.report.error(node.lineno, f"{node.value.id}['{key}'] không tồn tại (KeyError khi chạy)")
        for test in tests:
            params = [a.arg for a in test.args.args]
            body = list(self.inline_body(test))
            if not any(isinstance(n, ast.Assert) for n in body) and not any(
                    isinstance(n, ast.Call) and ast.unparse(n.func).split(".")[-1] in ("expect", "raises")
                    or (isinstance(n, ast.Call) and ast.unparse(n.func).startswith("expect("))
                    for n in body):
                self.report.error(test.lineno, f"{test.name}: không có assert / expect / pytest.raises")
            if "guide" in params:
                if params[-1] != "guide":
                    self.report.warn(test.lineno, f"{test.name}: đặt 'guide' là tham số cuối để kết quả "
                                                  "hiện lên trình duyệt trước khi đóng")
                documented = any(
                    isinstance(n, ast.Call) and ast.unparse(n.func).endswith("guide.step")
                    and not any(k.arg == "document" and literal(k.value) is False for k in n.keywords)
                    for n in body)
                if documented and not any(isinstance(n, ast.Call) and ast.unparse(n.func).endswith("guide.shot")
                                          for n in body):
                    self.report.error(test.lineno, f"{test.name}: có guide.step nhưng không gọi guide.shot(ui) "
                                                   "lần nào (file Word không có ảnh)")
                self.check_flow(test, flows.get(test.name))
            for node in ast.walk(test):
                if isinstance(node, ast.Call) and ast.unparse(node.func) == "pytest.xfail":
                    self.report.error(node.lineno, f"{test.name}: pytest.xfail trong test che mất lỗi thật")
                if isinstance(node, ast.Call) and ast.unparse(node.func) == "pytest.skip":
                    self.report.warn(node.lineno, f"{test.name}: pytest.skip chỉ dùng khi môi trường thiếu cấu "
                                                  "hình, không dùng để né kết quả nghiệp vụ sai")
                if isinstance(node, ast.Assert) and isinstance(node.test, ast.Constant) and node.test.value:
                    self.report.error(node.lineno, f"{test.name}: assert True không kiểm tra gì")
            if test.name in case_data and "CASE_DATA" not in ast.unparse(test):
                self.report.warn(test.lineno, f"{test.name}: không đọc CASE_DATA['{test.name}'] — dữ liệu có thể đang ghi cứng")
        self.check_swallowed()
        self.check_url_after_save()

    def check_flow(self, test, plan) -> None:
        if plan is None:
            return
        position = -1
        for line, title in self.step_titles(test):
            if not isinstance(title, str):
                continue
            if title not in plan:
                self.report.error(line, f"{test.name}: guide.step '{title}' không có trong FLOWS['{test.name}']")
                continue
            index = plan.index(title, position + 1) if title in plan[position + 1:] else plan.index(title)
            if index <= position:
                self.report.error(line, f"{test.name}: guide.step '{title}' sai thứ tự so với FLOWS")
            position = max(position, index)

    def check_swallowed(self) -> None:
        for node in ast.walk(self.tree):
            if not isinstance(node, ast.ExceptHandler):
                continue
            broad = node.type is None or ast.unparse(node.type) in ("Exception", "BaseException")
            reraises = any(isinstance(n, ast.Raise) for n in ast.walk(node))
            only_pass = all(isinstance(s, ast.Pass) for s in node.body)
            if (broad and not reraises) or only_pass:
                func = self.enclosing(node)
                level = self.report.error if func and func.name.startswith("test_") else self.report.warn
                level(node.lineno, "except nuốt lỗi: test sẽ xanh dù nghiệp vụ hỏng; raise lại hoặc bắt lỗi cụ thể")
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Call) and ast.unparse(node.func).endswith("suppress"):
                self.report.error(node.lineno, "contextlib.suppress nuốt lỗi")

    def check_url_after_save(self) -> None:
        for func in self.functions.values():
            calls = sorted((n for n in ast.walk(func) if isinstance(n, ast.Call)), key=lambda n: n.lineno)
            saved = False
            for call in calls:
                text = ast.unparse(call.func)
                if text.endswith(".click_save"):
                    saved = True
                elif any(text.endswith(w) for w in ("wait_for_function", "wait_for_url", "wait_until_saved",
                                                    "records_after_save", "to_have_count", "to_have_url")) \
                        or text.startswith("expect"):
                    saved = False
                elif text.endswith("get_url_fragments") and saved:
                    self.report.warn(call.lineno, "đọc id từ URL ngay sau click_save: lưu có thể còn 'Loading'. Chờ "
                                                  "trước: await ui.page.wait_for_function(\"/[#&?]id=\\\\d+/.test(location.href)\")")
                    saved = False

    def enclosing(self, node):
        while node is not None:
            node = self.parent.get(node)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return node
        return None

    def check_layout(self) -> None:
        text = self.source
        if "GuideSpec(" not in text:
            return  # unit / example tests: not the generated business-flow layout
        if "pytest.mark.integration" not in text:
            self.report.warn(1, "thiếu pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]")
        if 'if __name__ == "__main__":' not in text:
            self.report.warn(1, "thiếu khối launcher (chạy trực tiếp bằng python)")
        if not (self.path.parent / "__init__.py").exists():
            self.report.error(1, f"thiếu {os.path.relpath(self.path.parent / '__init__.py', ROOT)} (file rỗng)")


def declared_from_ast(tree: ast.Module) -> dict:
    """Best effort when the module could not be imported: literal top-level tables."""
    names = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            names[node.targets[0].id] = node.value
    result = {}
    for table in ("CASE_DATA", "CASES", "FLOWS"):
        node = names.get(table)
        if isinstance(node, ast.Dict):
            result[table] = {literal(k): literal(v) for k, v in zip(node.keys, node.values)
                             if isinstance(literal(k), str)}
    return result


def check(path: Path) -> int:
    report = Report(path)
    try:
        ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as exc:
        report.error(exc.lineno or 1, f"lỗi cú pháp: {exc.msg}")
        return report.print()
    collector = collect(path)
    for text in collector.errors:
        report.error(1, "pytest không thu thập được file:\n" + text)
    for test, names in collector.missing.items():
        report.error(1, f"{test}: fixture không tồn tại: {', '.join(names)} — định nghĩa trong file "
                        "(@pytest.fixture) hoặc bỏ khỏi tham số")
    if collector.module is not None:
        declared = {t: getattr(collector.module, t, None) for t in ("CASE_DATA", "CASES", "FLOWS")}
    else:
        declared = declared_from_ast(ast.parse(path.read_text(encoding="utf-8")))
    checker = FileChecker(path, report, declared)
    checker.check_layout()
    checker.check_calls()
    checker.check_menus()
    checker.check_tests()
    return report.print()


# ---------------------------------------------------------------- API reference
def api_reference() -> str:
    from odoo_playwright.testing import plugin

    def sig(func):
        try:
            text = str(inspect.signature(func))
        except (TypeError, ValueError):
            return "(...)"
        return text.replace("(self, ", "(").replace("(self)", "()").replace(
            "playwright.async_api._generated.", "").replace("typing.", "")

    def members(cls, title):
        lines = [f"### {title}", "", "| | Method | Mô tả |", "|---|---|---|"]
        for name, func in inspect.getmembers(cls, callable):
            if name.startswith("_"):
                continue
            doc = (inspect.getdoc(func) or "").split("\n")[0].replace("|", "\\|")
            mark = "await" if is_async(func) else "sync"
            lines.append(f"| {mark} | `{name}{sig(func)}` | {doc} |")
        return "\n".join(lines)

    out = ["# odoo_playwright: API thật (sinh bởi scripts/check_test.py --api)", "",
           "Cột đầu: `await` = coroutine, phải `await`; `sync` = gọi thường, KHÔNG `await`.", ""]
    out.append(members(AsyncOdooUI, "AsyncOdooUI — fixture `async_odoo_ui` (đặt tên `ui`)"))
    out += ["", members(AsyncWaitHelper, "AsyncWaitHelper — `ui.wait`")]
    out += ["", members(support.OdooData, "OdooData — fixture `odoo_data` (đặt tên `data`)")]
    out += ["", members(guide_module.GuideCase, "GuideCase — fixture `guide` (tự định nghĩa trong file)")]
    out += ["", "### Hàm trong odoo_playwright.testing.support", "", "| | Hàm | Mô tả |", "|---|---|---|"]
    for name, func in inspect.getmembers(support, inspect.isfunction):
        if func.__module__ == support.__name__ and not name.startswith("_"):
            doc = (inspect.getdoc(func) or "").split("\n")[0].replace("|", "\\|")
            out.append(f"| {'await' if is_async(func) else 'sync'} | `{name}{sig(func)}` | {doc} |")
    out += ["", "### Fixture do plugin cung cấp (pytest11 `odoo_playwright`)", ""]
    for name, obj in vars(plugin).items():
        if hasattr(obj, "_fixture_function_marker") or type(obj).__name__ == "FixtureFunctionDefinition":
            func = getattr(obj, "_get_wrapped_function", lambda: obj)()
            doc = (inspect.getdoc(func) or "").split("\n")[0]
            out.append(f"- `{name}`" + (f": {doc}" if doc else ""))
    out += ["", "Không có sẵn (phải tự định nghĩa trong file test nếu dùng): `master`, `created_order(s)`, "
                "`guide`, `guide_book`, `wait_until_saved`.", "", "### Menu (menus/*.json)", ""]
    for file in sorted((ROOT / "menus").glob("*.json")):
        data = json.loads(file.read_text(encoding="utf-8"))
        subs = ", ".join(f"`{k}`" for k in data.get("submenus", {})) or "không có"
        out.append(f"- `open_menu(ui, \"{file.stem}\")` → app \"{data.get('app')}\"; submenu: {subs}")
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--api", action="store_true", help="in bảng API thật của thư viện")
    args = parser.parse_args()
    if args.api:
        sys.stdout.write(api_reference())
        return 0
    if not args.files:
        parser.error("cần đường dẫn file test hoặc --api")
    status = 0
    for file in args.files:
        status |= check(file.resolve())
    return status


if __name__ == "__main__":
    sys.exit(main())
