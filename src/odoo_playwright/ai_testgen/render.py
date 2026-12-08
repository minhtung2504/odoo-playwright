"""Build the test file: a fixed header from the declaration, then the code the model wrote.

The header (docstring, launcher, KHAI BÁO DỮ LIỆU TEST block with CASE_DATA / CASES / FLOWS,
GuideSpec and the guide fixtures) is rendered here, never by the model, so it always follows
.claude/skills/odoo-test-case-writer/references/header-rules.md and always matches the
tester's declaration. The model only writes the helpers and the `test_*` functions.
"""
from __future__ import annotations

import ast
import re

from .spec import Suite

GENERATED_MARK = "# Sinh tự động bởi odoo_playwright.ai_testgen"
CODE_MARK = "# ---- AI-CODE: phần dưới do model viết; sửa khai báo rồi chạy lại generator ----"

RULE = "# " + "=" * 85
OPEN = "#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này"
CLOSE = "#                          HẾT PHẦN KHAI BÁO — bên dưới là code"

# Imports offered to the model's code; only the names the code really uses are kept.
OPTIONAL_IMPORTS = [
    ("re", "import re"),
    ("Decimal", "from decimal import Decimal"),
    ("expect", "from playwright.async_api import expect"),
    ("Settings", "from odoo_playwright.configuration import Settings"),
    ("AsyncOdooUI", "from odoo_playwright.ui_async import AsyncOdooUI"),
]
SUPPORT_NAMES = ["OdooData", "OdooRPCError", "add_order_line", "displayed_amounts",
                 "mandatory_analytic_accounts", "open_menu", "parse_amount", "unambiguous_record"]

LAUNCHER = '''# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)
'''

GUIDE_FIXTURES = '''

@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest.fixture
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()
'''


CHAIN = '''

# Chuỗi: case sau dùng tiếp chứng từ case trước tạo (khai báo "phụ thuộc"). Case trước chưa đạt
# thì case sau bỏ qua có lý do, để báo cáo chỉ đúng chỗ hỏng đầu tiên.
DEPENDS = __DEPENDS__

# Dữ liệu chuyền giữa các case của chuỗi (id chứng từ, số tiền...): case trước ghi, case sau đọc.
FLOW: dict = {}
PASSED: set = set()


@pytest.fixture(autouse=True)
def _ai_chain(request):
    name = request.node.originalname
    missing = [d for d in DEPENDS.get(name, ()) if d not in PASSED]
    if missing:
        pytest.skip("Phụ thuộc chưa đạt hoặc chưa chạy: " + ", ".join(missing))
    yield
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.passed:
        PASSED.add(name)
'''

ASSUMPTION = '''

def assumption(code, text):
    """In giả định ra log để người đọc báo cáo biết kết quả này dựa trên mục nào."""
    print(f"  [Giả định {code}] {text}")
'''

OPEN_APP = '''

async def open_app(ui):
    """Open the suite's app from menus/__MENU__.json and wait for its list or kanban view."""
    await open_menu(ui, "__MENU__")
'''


def _comment(text: str, width: int = 95) -> list[str]:
    words, lines, line = text.split(), [], "#"
    for word in words:
        if len(line) + 1 + len(word) > width and line != "#":
            lines.append(line)
            line = "#"
        line += " " + word
    if line != "#":
        lines.append(line)
    return lines


def _section(title: str) -> str:
    head = f"# --- {title} "
    return head + "-" * max(4, 89 - len(head))


SCAFFOLD_DEFS = {"open_app", "assumption", "guide", "guide_book"}
SCAFFOLD_NAMES = {"CASE_DATA", "CASES", "FLOWS", "GUIDE", "GUIDE_DIR", "ROOT", "FLOW", "PASSED",
                  "DEPENDS", "pytestmark"}


def _redefines_scaffold(node: ast.stmt, defs: set) -> bool:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return node.name in defs or node.name.startswith("_ai_")
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        return any(isinstance(t, ast.Name) and t.id in SCAFFOLD_NAMES for t in targets)
    return False


def split_imports(code: str, scaffold: set = frozenset(SCAFFOLD_DEFS)) -> tuple[list[str], str]:
    """Top-level imports of the model's code, and the code without them."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return [], code
    lines = code.splitlines()
    imports, drop = [], set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if any((a.asname or a.name) in scaffold for a in node.names):
                drop.update(range(node.lineno - 1, node.end_lineno or node.lineno))
                continue  # an import that would shadow a helper the header defines
            if isinstance(node, ast.ImportFrom) and node.module == "__future__":
                drop.update(range(node.lineno - 1, node.end_lineno or node.lineno))
                continue
            imports.append("\n".join(lines[node.lineno - 1:node.end_lineno]))
            drop.update(range(node.lineno - 1, node.end_lineno or node.lineno))
        elif _redefines_scaffold(node, scaffold):
            # The header already defines it; a model copy would shadow the real one.
            start = min([d.lineno for d in getattr(node, "decorator_list", [])] + [node.lineno])
            drop.update(range(start - 1, node.end_lineno or node.lineno))
    body ="\n".join(line for i, line in enumerate(lines) if i not in drop)
    return imports, body.strip("\n")


def _uses(code: str, name: str) -> bool:
    return re.search(r"(?<![\w.])" + re.escape(name) + r"\b", code) is not None


def render_header(suite: Suite) -> tuple[str, str]:
    """(docstring + launcher, declaration block + scaffold). Imports go between the two."""
    title = (suite.title + (f" ({suite.model})" if suite.model else "")).replace('"', "'")
    # Paths go into a non-raw docstring: on Windows a backslash such as "\U" in "C:\Users"
    # starts an escape sequence and the generated file no longer parses.
    test_file = str(suite.test_file).replace("\\", "/")
    source = (suite.source or "(không rõ)").replace("\\", "/")
    doc = [f'"""{title}: {len(suite.cases)} test case sinh từ khai báo của tester.', "",
           f"Run it directly to watch it in Edge:  python {test_file}",
           "Each step shows a progress panel in the browser; screenshots and the Word guide go to",
           f"tests/{suite.suite}/results/.", "",
           f"Nguồn khai báo: {source}. File này do odoo_playwright.ai_testgen sinh:",
           "muốn đổi dữ liệu hoặc bước thì sửa file khai báo rồi chạy lại generator.",
           '"""', GENERATED_MARK]
    top = "\n".join(doc) + "\n" + LAUNCHER

    out = ["", RULE, OPEN, RULE]
    out.append(f"# Nghiệp vụ: {(suite.business or suite.title).rstrip('.')}.")
    out.append("#")
    out.append(_section("1. MASTER DATA"))
    out += [
        "# Không khai báo bản ghi cố định ở đây: test dùng dữ liệu có sẵn (tìm qua RPC, ghim bằng",
        "# biến ODOO_TEST_* trong common.env), hoặc tự tạo bằng odoo_data.create với tiền tố",
        "# PWTEST- (odoo_data.token) và tự xoá sau khi chạy. Thiếu dữ liệu thì test đỏ có lý do.",
    ]
    if suite.notes:
        out += _comment("Ghi chú của tester: " + suite.notes)
    out.append("")
    out.append(_section("2. DỮ LIỆU TỪNG TRƯỜNG HỢP"))
    keys = sorted({key for case in suite.cases for key in case.data})
    width = max((len(k) for k in keys), default=0)
    for key in keys:
        out.append(f"# {key.ljust(width)} : giá trị tester khai báo cho trường/tham số '{key}'")
    out.append("CASE_DATA = {")
    for case in suite.cases:
        out += ["    " + line for line in _comment(f"{case.id}. {case.description or case.title}")]
        for expected in case.expected:
            out += ["    " + line for line in _comment("Mong đợi: " + expected)]
        out.append(f"    {case.func!r}: {case.data!r},")
    out.append("}")
    out.append("")
    out.append(_section("3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn)"))
    out.append("CASES = {")
    for case in suite.cases:
        description = case.description or "; ".join(case.expected)
        out.append(f"    {case.func!r}: ({case.title!r}, {description!r}),")
    out.append("}")
    out.append("")
    out.append("FLOWS = {")
    for case in suite.cases:
        out.append(f"    {case.func!r}: {[s.title for s in case.steps]!r},")
    out.append("}")
    out.append("")
    out += [RULE, CLOSE, RULE, ""]
    out.append("# Headed runs pause on every step, so the default 120 s per test is too short.")
    out.append("pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]")
    out.append("")
    subject = f"{suite.title} ({suite.model})" if suite.model else suite.title
    out.append("GUIDE = GuideSpec(")
    out.append("    folder=GUIDE_DIR,")
    out.append(f"    title={('Hướng dẫn nghiệp vụ ' + suite.title)!r},")
    out.append(f"    subject={subject!r},")
    out.append(f"    stem={('HuongDan_' + suite.suite)!r},")
    out.append("    cases=CASES,")
    out.append("    flows=FLOWS,")
    out.append(")")
    fixtures = GUIDE_FIXTURES
    by_id = {case.id: case.func for case in suite.cases}
    depends = {case.func: [by_id[d] for d in case.depends if d in by_id]
               for case in suite.cases if case.depends}
    if depends:
        fixtures += CHAIN.replace("__DEPENDS__", repr(depends))
    if any(case.assumptions for case in suite.cases):
        fixtures += ASSUMPTION
    if suite.menu:
        fixtures += OPEN_APP.replace("__MENU__", suite.menu)
    return top, "\n".join(out) + fixtures


def assemble(suite: Suite, model_code: str) -> str:
    """The whole test file for `model_code` (helpers and test functions from the model)."""
    provided = {"guide", "guide_book"} | ({"open_app"} if suite.menu else set()) | (
        {"assumption"} if any(case.assumptions for case in suite.cases) else set())
    extra_imports, body = split_imports(model_code, provided)
    top, declaration = render_header(suite)
    imports = ["import pytest"]
    for name, line in OPTIONAL_IMPORTS:
        if _uses(body, name) and not any(_uses(i, name) for i in extra_imports):
            imports.append(line)
    used_in = body + ("\nopen_menu" if suite.menu else "")
    support = [n for n in SUPPORT_NAMES
               if _uses(used_in, n) and not any(_uses(i, n) for i in extra_imports)]
    imports.append("from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of")
    if support:
        imports.append("from odoo_playwright.testing.support import " + ", ".join(support))
    for line in extra_imports:
        if line not in imports and line.strip() != "import pytest":
            imports.append(line)
    return (top + "\n" + "\n".join(imports) + "\n" + declaration + "\n\n" + CODE_MARK + "\n\n"
            + add_markers(suite, body.strip()) + "\n")


def add_docstrings(suite: Suite, code: str) -> str:
    """Give each test a docstring from the approved case (id, title, scenario) if it has none."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return code
    lines = code.splitlines()
    cases = {case.func: case for case in suite.cases}
    tests = [n for n in tree.body if isinstance(n, ast.AsyncFunctionDef) and n.name in cases]
    for node in sorted(tests, key=lambda n: -n.lineno):
        if ast.get_docstring(node) is not None or not node.body:
            continue
        case = cases[node.name]
        text = f"{case.id}: {case.title}." + (f" {case.description}" if case.description else "")
        first = node.body[0]
        lines.insert(first.lineno - 1, " " * first.col_offset + repr(text))
    return "\n".join(lines)


def add_markers(suite: Suite, code: str) -> str:
    """Put @pytest.mark.case / assumption on each test, from the declaration, not the model."""
    code = add_docstrings(suite, code)
    for case in suite.cases:
        marks = [f"@pytest.mark.case({case.id!r})"]
        marks += [f"@pytest.mark.assumption({code!r})" for code, _ in case.assumptions if code]
        pattern = re.compile(r"^((?:@pytest\.mark\.(?:case|assumption)\(.*\)\n)*)(async def "
                             + re.escape(case.func) + r"\()", re.MULTILINE)
        code = pattern.sub(lambda m: "\n".join(marks) + "\n" + m.group(2), code, count=1)
    return code


def model_part(source: str) -> str:
    """The model-written part of a generated file (everything below CODE_MARK)."""
    _, sep, code = source.partition(CODE_MARK)
    return code.strip("\n") if sep else source


def render_scenarios(suite: Suite, skipped: list | None = None) -> str:
    """tests/<suite>/scenarios.md in the layout of the odoo-test-case-writer skill."""
    out = [f"# Scenario kiểm thử: {suite.title}" + (f" ({suite.model})" if suite.model else ""), "",
           f"- Khai báo nguồn: {suite.source}",
           f"- File test: {suite.test_file}",
           "- Trạng thái: Đã duyệt bởi tester (chỉ các case có 'trạng thái: duyệt' trong khai báo)",
           "- Sinh bởi: odoo_playwright.ai_testgen", "",
           "## 3. Danh sách test case", "",
           "| Mã | Hàm test | Tiêu đề | Loại |", "|---|---|---|---|"]
    for case in suite.cases:
        kind = "Âm" if case.kind == "negative" else "Luồng chính"
        out.append(f"| {case.id} | `{case.func}` | {case.title} | {kind} |")
    out += ["", "## 4. Chi tiết từng test case"]
    for case in suite.cases:
        out += ["", f"### {case.id} — {case.title} (`{case.func}`)", ""]
        if case.description:
            out.append(f"- Kịch bản: {case.description}")
        out.append(f"- Tiền điều kiện: {case.preconditions or '-'}")
        data = ", ".join(f"{k}={v!r}" for k, v in case.data.items()) or "-"
        out.append(f"- Dữ liệu: {data}")
        out.append("- Các bước (trùng tiêu đề trong FLOWS):")
        out += [f"  {i}. {s.title}" + (f" — {s.how}" if s.how else "")
                for i, s in enumerate(case.steps, 1)]
        out.append("- Kết quả mong đợi:")
        out += [f"  - {e}" for e in case.expected]
    if skipped:
        out += ["", "## Chưa duyệt (không sinh code)", ""]
        out += [f"- {case.id} — {case.title}" for case in skipped]
    return "\n".join(out) + "\n"
