"""What the model is told about the framework, read from the repository at run time.

Signatures come straight from the source with `ast`, so the prompt follows the code when the
framework changes instead of going stale like a hand-written list.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path

# (file under src/odoo_playwright, class name or None for module functions, names to skip)
API_SOURCES = [
    ("ui_async.py", "AsyncOdooUI", {"page", "view", "install_module", "logout", "login"}),
    ("testing/support.py", "OdooData", {"initialize_context", "register_sale_orders",
                                        "register_purchase_orders", "restore_orders_to_draft",
                                        "cancel_purchase_orders", "archive_or_unlink", "cleanup",
                                        "order_states"}),
    ("testing/support.py", None, {"open_contacts", "open_sales", "open_purchase", "saved_partner",
                                  "panel_placement", "step_pause_ms", "hide_step_panel",
                                  "show_step", "mandatory_analytic_accounts"}),
    ("testing/guide.py", "GuideCase", {"advance", "panel", "verdict_panel", "hold",
                                       "announce_result"}),
    # Purchase flow helpers and master-data lookups (present in newer checkouts).
    ("testing/po_completion.py", None, set()),
    ("testing/master_data.py", None, {"dropdown_safe", "recent_ids", "candidates"}),
]

# Helpers the framework notes call unreliable on Odoo 17 (CLAUDE.md, scripts/test_runner.py).
# The checks reject them; override with --allow-helper when one has been fixed.
DISCOURAGED_HELPERS = {
    "click_delete": "dùng RPC unlink qua odoo_data, hoặc menu Action > Delete rồi expect hộp thoại",
    "close_modal": "bấm nút trong '.modal-dialog:visible' bằng locator rồi expect modal biến mất",
    "go_to_tab": "ui.page.locator('.o_notebook .nav-link', has_text='<tên tab>').click()",
}

EXAMPLE_FILE = "tests/sale_order/test_sale_order.py"
# Reference files by business area: the first one that exists for the suite is used.
EXAMPLES = [
    (("purchase", "stock", "account.move"), "tests/mua_hang_rfq_den_thanh_toan/test_mua_hang_rfq_den_thanh_toan.py"),
    ((), EXAMPLE_FILE),
]
EXAMPLE_LIMIT = 12000
# Helpers the generated file already gets from the scaffold, so the model must not copy them.
SCAFFOLDED = {"need", "assumption", "guide_book", "guide"}


def example_file(repo: Path, model: str = "", menu: str = "", explicit: str = "") -> Path | None:
    if explicit:
        file = (repo / explicit) if not Path(explicit).is_absolute() else Path(explicit)
        return file if file.is_file() else None
    for prefixes, relative in EXAMPLES:
        matches = not prefixes or any(model.startswith(p) or menu == p for p in prefixes)
        if matches and (repo / relative).is_file():
            return repo / relative
    return None


def _signature(node: ast.AST, source: str) -> str:
    text = ast.get_source_segment(source, node) or ""
    head = text.split(":\n", 1)[0] if ":\n" in text else text.splitlines()[0]
    head = " ".join(head.split())
    doc = ast.get_docstring(node)  # type: ignore[arg-type]
    first = doc.strip().splitlines()[0] if doc else ""
    return head + (f"   # {first}" if first else "")


def api_sheet(repo: Path) -> str:
    """Public signatures of the classes and helpers a generated test may use."""
    out = []
    package = repo / "src" / "odoo_playwright"
    for relative, class_name, skip in API_SOURCES:
        file = package / relative
        if not file.is_file():
            continue
        source = file.read_text(encoding="utf-8")
        tree = ast.parse(source)
        module = "odoo_playwright." + relative[:-3].replace("/", ".")
        if class_name:
            nodes = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name]
            if not nodes:
                continue
            out.append(f"\n## {module}.{class_name}")
            body = nodes[0].body
        else:
            out.append(f"\n## {module} (module functions)")
            body = tree.body
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if node.name.startswith("_") or node.name in skip:
                    continue
                out.append(_signature(node, source))
    return "\n".join(out).strip()


def menus(repo: Path) -> dict[str, dict]:
    folder = repo / "menus"
    found = {}
    for file in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        try:
            found[file.stem] = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
    return found


def example_code(repo: Path, limit: int = EXAMPLE_LIMIT, *, model: str = "", menu: str = "",
                 explicit: str = "") -> str:
    """Helpers and tests of the reference file, below its HẾT PHẦN KHAI BÁO banner.

    Fixtures are left out: a reference may log in once per module (`ui`), while generated
    tests use the plugin's `async_odoo_ui`, and copying the fixture would only confuse.
    """
    file = example_file(repo, model, menu, explicit)
    if file is None:
        return ""
    source = file.read_text(encoding="utf-8")
    _, _, code = source.partition("HẾT PHẦN KHAI BÁO — bên dưới là code")
    code = code.split("\n", 2)[-1] if code else source
    try:
        tree = ast.parse(code)
    except SyntaxError:
        tree = None
    if tree is not None:
        lines = code.splitlines()
        kept = []
        for node in tree.body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if any("fixture" in ast.unparse(d) for d in node.decorator_list) or node.name in SCAFFOLDED:
                continue
            start = min([d.lineno for d in node.decorator_list] + [node.lineno]) - 1
            kept.append("\n".join(lines[start:node.end_lineno]))
        code = "\n\n\n".join(kept) or code
    if len(code) > limit:
        code = code[:code.rfind("\n\n", 0, limit)] + "\n# ... (cắt bớt)"
    shown = file.relative_to(repo) if file.is_relative_to(repo) else file.name
    return f"# from {shown}\n" + code.strip()
