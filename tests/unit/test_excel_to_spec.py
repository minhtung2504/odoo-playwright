"""Unit tests for the Excel -> ai_testgen declaration converter (no Odoo needed)."""
import importlib.util
import sys
from pathlib import Path

import openpyxl
import pytest

from odoo_playwright.ai_testgen.spec import load_suite

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / ".claude/skills/excel-testcase-to-playwright/scripts/excel_to_spec.py"


@pytest.fixture(scope="module")
def converter():
    spec = importlib.util.spec_from_file_location("excel_to_spec", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["excel_to_spec"] = module
    spec.loader.exec_module(module)
    return module


def _workbook(path: Path) -> Path:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Test case"
    ws["D1"] = "[HIGH][IMPROVE - 9999] PMS: Thử nghiệm chuyển đổi"
    header = ["STT", "Chức Năng", "Bộ phận/ Người thực hiện", "Mô tả tình huống kiểm thử",
              "Điều kiện kiểm thử", "Kết quả mong đợi", "Kết quả thực tế Integration",
              "Kết quả", "Kết quả kiểm thử của CC1", "Ngày kiểm", "Ghi chú", "Đính kèm"]
    for _ in range(9):  # row 1 holds D1, so appends start at row 2 and the header lands on row 11
        ws.append([])
    ws.append(header)
    ws.append([None, "Nhóm A: bộ lọc"])  # section row
    ws.append([1, "Bộ lọc mặc định", "Kế toán",
               "Bước 1: Vào menu Xây lắp\nBước 2: Quan sát danh sách",
               "- Có quyền xem", "- Danh sách nhóm theo tháng\n- Không lỗi"])
    ws.append([2, "Bộ lọc mặc định", "Kế toán",
               "Mở báo cáo trong nhóm", "", "- Mở được form"])
    ws.append([3, "Lưu báo cáo", "Kế toán", "Bước 1: Bỏ trống ngày bắt đầu, bấm lưu",
               "", "Hệ thống báo lỗi, ô Ngày bắt đầu được tô đỏ"])
    ws.append([3, "Lưu báo cáo", "Kế toán", "Dòng trùng mã STT", "", "- Ok"])
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return path


def test_inspect_finds_header_groups_and_cases(converter, tmp_path):
    wb = openpyxl.load_workbook(_workbook(tmp_path / "t.xlsx"), data_only=True)
    ws = wb["Test case"]
    header_row, columns = converter.find_header(ws)
    assert header_row == 11
    assert {"id", "function", "description", "expected", "preconditions"} <= set(columns)
    rows = converter.read_rows(ws, header_row, columns)
    assert [r["id"] for r in rows] == ["1", "2", "3", "3"]  # numeric STT read as text
    assert rows[0]["group"] == "Nhóm A: bộ lọc"


def test_convert_writes_a_declaration_the_parser_reads_back(converter, tmp_path):
    src = _workbook(tmp_path / "t.xlsx")
    target = tmp_path / "decl.md"

    class Args:
        suite = "thu_nghiem"
        menu = "xay_lap"
        model = "project.progress.report"
        sheet = ""
        out = str(target)
        approve = "1,2"
        approve_all = False

    converter.convert(src, Args)
    suite = load_suite(target)
    assert suite.suite == "thu_nghiem"
    assert suite.model == "project.progress.report"
    assert suite.menu == "xay_lap"
    by_id = {c.id: c for c in suite.cases}
    assert set(by_id) == {"1", "2", "3", "3-2"}  # duplicate STT renamed, not dropped
    assert [s.title for s in by_id["1"].steps] == ["Vào menu Xây lắp", "Quan sát danh sách"]
    assert len(by_id["2"].steps) == 1 and by_id["2"].steps[0].title.startswith("Thực hiện")
    assert by_id["1"].status == "approved" and by_id["2"].status == "approved"
    assert by_id["3"].status == "draft"
    assert by_id["3"].kind == "negative"
    assert by_id["1"].expected == ["Danh sách nhóm theo tháng", "Không lỗi"]
    assert len({c.func for c in suite.cases}) == len(suite.cases)


def test_unknown_approve_id_is_refused(converter, tmp_path):
    src = _workbook(tmp_path / "t.xlsx")

    class Args:
        suite = "thu_nghiem"
        menu = model = sheet = ""
        out = str(tmp_path / "x.md")
        approve = "TC99"
        approve_all = False

    with pytest.raises(SystemExit):
        converter.convert(src, Args)


def test_norm_and_clip_helpers(converter):
    assert converter.norm(1.0) == "1"
    assert converter.clip("a" * 200).endswith("…")
