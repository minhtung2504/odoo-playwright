"""Convert a manual Excel test case sheet (Xboss/CC1 template) into an ai_testgen declaration.

Usage (run from the repo root, with the project venv that has openpyxl):
    python .claude/skills/excel-testcase-to-playwright/scripts/excel_to_spec.py --inspect FILE.xlsx
    python .claude/skills/excel-testcase-to-playwright/scripts/excel_to_spec.py FILE.xlsx \
        --suite pms_progress_report --menu xay_lap --model project.progress.report \
        [--sheet "Test case"] [--approve TC01,TC02 | --approve-all] [--out testcases/x.md]

Columns are found by their header text (row whose column A is "STT"), not by letter, so files
that add or drop a column still parse. Output is written with ai_testgen.spec.to_markdown, so the
result is read back by load_suite() before it is saved. Every case starts as "nháp" (draft)
unless --approve / --approve-all says otherwise; the tester or Claude reviews it first.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "src"))

import openpyxl  # noqa: E402

from odoo_playwright.ai_testgen.spec import Case, Step, Suite, ascii_slug, load_suite, to_markdown  # noqa: E402

# header text (normalised, lower case, no line breaks) -> logical field
HEADER_FIELDS = {
    "stt": "id",
    "chức năng": "function",
    "bộ phận/ người thực hiện": "who",
    "mô tả tình huống kiểm thử": "description",
    "điều kiện kiểm thử": "preconditions",
    "kết quả mong đợi": "expected",
    "ghi chú": "notes",
}
RESULT_PREFIX = "kết quả"  # "Kết quả thực tế ...", "Kết quả kiểm thử ...": not used for the spec
STEP_RE = re.compile(r"^\s*bước\s*(\d+)\s*[:.)-]\s*(.*)$", re.IGNORECASE)
CASE_ID_RE = re.compile(r"^[A-Za-z]{1,6}\s*-?\s*\d+[A-Za-z]?$")
NEGATIVE_RE = re.compile(r"^(hệ thống )?(báo lỗi|không cho|không thể|không được|không lưu|bị chặn|hiển thị lỗi)",
                         re.IGNORECASE)


def norm(value) -> str:
    if isinstance(value, float) and value.is_integer():  # Excel stores 1 as 1.0
        value = int(value)
    return re.sub(r"\s+", " ", str(value or "")).strip()


def lines_of(value) -> list[str]:
    """Non-empty lines of a cell, with leading bullet markers removed."""
    out = []
    for raw in str(value or "").replace("\r", "").split("\n"):
        text = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s+", "", raw).strip()
        if text:
            out.append(text)
    return out


def clip(text: str, limit: int = 90) -> str:
    text = norm(text).rstrip(" .;,:")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def find_header(ws) -> tuple[int, dict[str, int]]:
    for row in ws.iter_rows(min_row=1, max_row=60):
        if norm(row[0].value).lower() == "stt":
            columns = {}
            for cell in row:
                key = norm(cell.value).lower()
                if key in HEADER_FIELDS:
                    columns[HEADER_FIELDS[key]] = cell.column - 1
                elif key.startswith(RESULT_PREFIX):
                    columns.setdefault("result", cell.column - 1)
            if "description" not in columns or "expected" not in columns:
                raise SystemExit("Header không có cột 'Mô tả tình huống kiểm thử' / 'Kết quả mong đợi'")
            return cell.row, columns
    raise SystemExit("Không tìm thấy dòng header (ô A = 'STT')")


def read_rows(ws, header_row: int, columns: dict[str, int]) -> list[dict]:
    """Rows of the sheet, each as {'kind': 'case'|'group', 'id', 'group', fields...}."""
    rows, group = [], ""
    for row in ws.iter_rows(min_row=header_row + 1, values_only=True):
        cells = list(row)
        get = lambda field: cells[columns[field]] if field in columns and columns[field] < len(cells) else None  # noqa: E731
        stt = norm(cells[0]) if cells else ""
        first_text = norm(cells[1]) if len(cells) > 1 else ""
        if not stt and not any(norm(c) for c in cells):
            continue
        if not stt:
            # a section row: label in column B, nothing in the case columns
            if first_text and not any(norm(get(f)) for f in ("description", "expected")):
                group = first_text
            continue
        if not any(norm(get(f)) for f in ("description", "expected", "preconditions")):
            continue
        rows.append({**{field: get(field) for field in columns},
                     "id": stt, "group": group or first_text, "function": norm(first_text)})
    return rows


def case_from_row(row: dict, duplicated_titles: set[str]) -> Case:
    description = str(row.get("description") or "")
    expected_text = str(row.get("expected") or "")
    step_lines = [(int(m.group(1)), m.group(2).strip()) for line in lines_of(description)
                  if (m := STEP_RE.match(line))]
    if step_lines:
        steps = [Step(title=clip(text, 70), how=text) for _, text in step_lines]
        summary = ""
    else:
        summary = " ".join(lines_of(description))
        steps = [Step(title=clip("Thực hiện: " + summary, 70), how=summary)]

    case_id = row["id"].upper().replace(" ", "")
    title = row.get("function") or ""
    if not title or title in duplicated_titles:
        basis = summary or (step_lines[0][1] if step_lines else "") or " ".join(lines_of(expected_text))
        title = clip(basis, 80) if basis else case_id
    # the function name carries the case id so that two cases with the same title never collide
    func = "test_" + ascii_slug(case_id) + "_" + (ascii_slug(title)[:60].strip("_") or "case")

    expected = lines_of(expected_text) or ["<xác minh kết quả mong đợi>"]
    kind = "negative" if expected and NEGATIVE_RE.match(expected[0]) else "positive"
    return Case(
        id=case_id,
        title=title,
        func=func,
        description=(f"Nhóm: {row['group']}. " if row.get("group") else "") + (summary if step_lines else ""),
        preconditions="; ".join(lines_of(row.get("preconditions"))),
        kind=kind,
        steps=steps,
        expected=expected,
        status="draft",
    )


def inspect(path: Path) -> None:
    wb = openpyxl.load_workbook(path, data_only=True)
    print(f"File: {path.name}")
    for ws in wb.worksheets:
        print(f"  sheet {ws.title!r}: {ws.max_row} dòng")
    for ws in wb.worksheets:
        if not ws.title.lower().startswith("test case"):
            continue
        header_row, columns = find_header(ws)
        rows = read_rows(ws, header_row, columns)
        with_steps = sum(1 for r in rows if STEP_RE.search(str(r.get("description") or "").split("\n")[0] or "")
                         or any(STEP_RE.match(l) for l in lines_of(r.get("description"))))
        groups = sorted({r["group"] for r in rows if r["group"]})
        print(f"\n  [{ws.title}] header dòng {header_row}, cột: {sorted(columns)}")
        print(f"    case: {len(rows)} | có 'Bước N:' trong mô tả: {with_steps} | nhóm: {len(groups)}")
        for g in groups[:8]:
            print(f"      - {clip(g, 100)}")
        if len(groups) > 8:
            print(f"      ... {len(groups) - 8} nhóm nữa")


def convert(path: Path, args) -> Path:
    wb = openpyxl.load_workbook(path, data_only=True)
    sheet_name = args.sheet or next((n for n in wb.sheetnames if n.strip().lower() == "test case"), None)
    if sheet_name is None:
        raise SystemExit(f"Không có sheet 'Test case' (có: {wb.sheetnames}); dùng --sheet")
    ws = wb[sheet_name]
    header_row, columns = find_header(ws)
    rows = read_rows(ws, header_row, columns)
    if not rows:
        raise SystemExit("Sheet không có dòng case nào")

    title_cell = norm(ws.cell(row=1, column=4).value) or norm(ws.cell(row=1, column=1).value)
    task_title = re.sub(r"^\[[^\]]*\]\s*", "", title_cell) or path.stem
    seen_titles: dict[str, int] = {}
    for row in rows:
        seen_titles[row["function"]] = seen_titles.get(row["function"], 0) + 1
    duplicated = {t for t, n in seen_titles.items() if t and n > 1}

    cases = [case_from_row(row, duplicated) for row in rows]
    # a repeated STT (copy-pasted row) would clash in the generator: suffix it and say so
    counts: dict[str, int] = {}
    for case in cases:
        counts[case.id] = counts.get(case.id, 0) + 1
        if counts[case.id] > 1:
            old = case.id
            case.id = f"{old}-{counts[old]}"
            case.func = case.func + f"_{counts[old]}"
            print(f"Cảnh báo: mã {old} trùng trong Excel, đổi thành {case.id}")
    ids = [c.id for c in cases]

    notes = [f"Nguồn: {path.name} (sheet {sheet_name}), {len(cases)} case."]
    extra = sorted({norm(r.get('notes')) for r in rows if norm(r.get('notes')).startswith("http")})
    if extra:
        notes.append("Link tham chiếu trong Excel: " + "; ".join(extra[:3]))

    suite = Suite(suite=args.suite, title=task_title, cases=cases, model=args.model, menu=args.menu,
                  business=task_title, notes=" ".join(notes), status="draft")
    approved = set(ids) if args.approve_all else {x.strip().upper() for x in args.approve.split(",") if x.strip()}
    for case in cases:
        if case.id in approved:
            case.status = "approved"
    unknown = approved - set(ids)
    if unknown:
        raise SystemExit(f"--approve có mã không tồn tại: {sorted(unknown)}")

    text = to_markdown(suite)
    out = Path(args.out) if args.out else REPO / "testcases" / f"{args.suite}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # read it back with the real parser: a file the generator cannot read is worse than none
    check = load_suite(out)
    print(f"Ghi {out} : {len(check.cases)} case, duyệt {len(check.approved_cases)}, nháp {len(check.cases) - len(check.approved_cases)}")
    for c in check.cases:
        print(f"  {c.id:6} {c.func:48} {len(c.steps)} bước | {c.status}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path)
    parser.add_argument("--inspect", action="store_true", help="chỉ in cấu trúc, không ghi file")
    parser.add_argument("--suite", default="", help="tên bộ test, ví dụ pms_progress_report")
    parser.add_argument("--sheet", default="", help="tên sheet (mặc định 'Test case')")
    parser.add_argument("--model", default="", help="model Odoo chính (nếu biết)")
    parser.add_argument("--menu", default="", help="khóa trong menus/*.json")
    parser.add_argument("--out", default="", help="file ra (mặc định testcases/<suite>.md)")
    parser.add_argument("--approve", default="", help="mã case duyệt luôn, ví dụ TC01,TC02")
    parser.add_argument("--approve-all", action="store_true", help="duyệt mọi case")
    args = parser.parse_args()

    if args.inspect:
        inspect(args.file)
        return 0
    if not args.suite:
        parser.error("cần --suite")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", args.suite):
        parser.error("--suite chỉ gồm chữ thường, số và gạch dưới (ví dụ pms_progress_report)")
    convert(args.file, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
