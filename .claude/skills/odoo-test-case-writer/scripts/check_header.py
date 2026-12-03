"""Check a flow test file against the header rules in references/header-rules.md.

Usage:  python .claude/skills/odoo-test-case-writer/scripts/check_header.py tests/<flow>/test_<flow>.py [...]
Exits 1 when a rule is broken. Reads the file only; nothing is imported or executed.
"""
import ast
import sys
from pathlib import Path

OPEN = "KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này"
CLOSE = "HẾT PHẦN KHAI BÁO — bên dưới là code"
SECTIONS = ("# --- 1. MASTER DATA", "# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP", "# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC")
LAUNCHER = "run_as_script(__file__, GUIDE_DIR)"


def line_of(lines, text, start=0):
    for number, line in enumerate(lines[start:], start + 1):
        if text in line:
            return number
    return None


def string_list(node, lists):
    """The strings a FLOWS value lists, expanding *NAME from module-level string lists."""
    titles = []
    for item in getattr(node, "elts", []):
        if isinstance(item, ast.Constant) and isinstance(item.value, str):
            titles.append(item.value)
        elif isinstance(item, ast.Starred) and isinstance(item.value, ast.Name):
            titles.extend(lists.get(item.value.id, []))
    return titles


def check(path):
    source = Path(path).read_text(encoding="utf-8")
    lines = source.splitlines()
    tree = ast.parse(source)
    errors, warnings = [], []

    if not ast.get_docstring(tree):
        errors.append("R1: missing module docstring")
    if LAUNCHER not in source:
        errors.append("R2: missing the script launcher (" + LAUNCHER + ")")

    opening, closing = line_of(lines, OPEN), line_of(lines, CLOSE)
    if not opening or not closing or closing < opening:
        errors.append("R3: opening/closing banners missing or out of order")
        return errors, warnings
    if not line_of(lines[:closing], "# Nghiệp vụ:", opening):
        errors.append("R3: no '# Nghiệp vụ: ...' line inside the declaration block")
    previous = opening
    for title in SECTIONS:
        found = line_of(lines[:closing], title, opening)
        if not found or found < previous:
            errors.append("R4-R6: section '" + title + "' missing or out of order")
        else:
            previous = found

    assigned, lists = {}, {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            assigned[name] = node
            if isinstance(node.value, ast.List):
                lists[name] = string_list(node.value, lists)
    tests = {node.name for node in tree.body
             if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_")}

    keys = {}
    for name in ("CASE_DATA", "CASES", "FLOWS"):
        node = assigned.get(name)
        if node is None or not isinstance(node.value, ast.Dict):
            errors.append("R5/R6: " + name + " is not declared as a dict")
            continue
        if not opening < node.lineno < closing:
            errors.append("R5/R6: " + name + " must sit between the two banners")
        keys[name] = {k.value for k in node.value.keys if isinstance(k, ast.Constant)}
        for missing in sorted(tests - keys[name]):
            errors.append("R7: " + name + " has no entry for " + missing)
        for extra in sorted(keys[name] - tests):
            errors.append("R7: " + name + " key '" + extra + "' is not a test function")

    declared = set()
    if "FLOWS" in keys:
        for value in assigned["FLOWS"].value.values:
            declared.update(string_list(value, lists))
    used = set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "step"
                and len(node.args) >= 2):
            title = node.args[1]
            if isinstance(title, ast.Constant) and isinstance(title.value, str):
                used.add(title.value)
            else:
                warnings.append("R6: guide.step at line " + str(node.lineno) + " has a computed title; not checked")
    for title in sorted(used - declared):
        errors.append("R6: guide.step title '" + title + "' is not listed in FLOWS")
    for title in sorted(declared - used):
        warnings.append("R6: FLOWS step '" + title + "' is never passed to guide.step")

    if "pytestmark" not in assigned or assigned["pytestmark"].lineno < closing:
        errors.append("R8: pytestmark must follow the closing banner")
    return errors, warnings


def main(paths):
    failed = False
    for path in paths:
        errors, warnings = check(path)
        for message in warnings:
            print(path + ": warning: " + message)
        for message in errors:
            print(path + ": error: " + message)
        if not errors:
            print(path + ": OK")
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
