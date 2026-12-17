"""Bút toán (account.move, entry): lập tay, vào sổ, hủy và các trường hợp bị chặn.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_journal_entry/test_account_move_journal_entry.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_journal_entry/results/.

Chạy ở công ty 1, sổ KTH. JE-01 và JE-03 vào sổ nên để lại bút toán Đã hủy.\nJE-04 theo Mong đợi của QC 11477 TC04 (checkbox Ngoại tệ), QC đang ghi Chưa đạt.
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import re
from decimal import Decimal

import pytest
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán lập bút toán tổng hợp thủ công rồi vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
# Sổ KTH "Tổng hợp - Hoạt động khác": tên sổ MISC trùng một phần với nhiều sổ khác.
DOC = am.Doc(move_type="entry", menu="account_move_journal_entry", journal="KTH")
DEBIT_ACCOUNT = "156101"
CREDIT_ACCOUNT = "711801"
AMOUNT = Decimal("100000")

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_entry_post_and_cancel": {},
    "test_unbalanced_entry_blocked": {"credit": Decimal("90000"), "expected_error": r"chưa được cân đối"},
    # Trên Xboss ô Số luôn chỉ đọc (readonly="1"): người dùng không gõ tay được số trùng.
    "test_duplicate_number_blocked": {},
    "test_manual_entry_foreign_currency_checkbox": {"label": "Ngoại tệ"},
    "test_tax_line_requires_serial_and_number": {"invalid": ["serial_no", "ref"]},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_entry_post_and_cancel": ("Lập, vào sổ, hủy bút toán", "Hai dòng Nợ/Có bằng nhau."),
    "test_unbalanced_entry_blocked": ("Lệch Nợ Có", "Bút toán không cân bị chặn."),
    "test_duplicate_number_blocked": ("Không sửa tay được Số", "Bút toán về nháp vẫn khóa ô Số (QC 13309)."),
    "test_manual_entry_foreign_currency_checkbox": ("Checkbox Ngoại tệ", "Form bút toán có checkbox (QC 11477)."),
    "test_tax_line_requires_serial_and_number": ("Dòng thuế", "Bắt buộc Ký hiệu và Số hóa đơn."),
}
FLOWS = {
    "test_entry_post_and_cancel": ["Lập bút toán", "Vào sổ", "Đặt lại nháp và hủy"],
    "test_unbalanced_entry_blocked": ["Lưu bút toán lệch"],
    "test_duplicate_number_blocked": ["Mở bút toán đã về nháp"],
    "test_manual_entry_foreign_currency_checkbox": ["Mở bút toán mới"],
    "test_tax_line_requires_serial_and_number": ["Chọn thuế trên dòng"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: bút toán",
    subject="bút toán (account.move)",
    stem="HuongDan_KeToan_but_toan",
    cases=CASES,
    flows=FLOWS,
    notes=("Chứng từ đã có số không xóa được nên được để ở trạng thái Đã hủy.",),
)


async def balanced_draft(ui, data, master, credit=AMOUNT):
    await am.new_entry(ui, data, DOC, master)
    await am.entry_line(ui, data, DOC, DEBIT_ACCOUNT, "debit", AMOUNT)
    await am.entry_line(ui, data, DOC, CREDIT_ACCOUNT, "credit", credit)


async def saved_entry(ui, data, master, known=()):
    await am.click_save(ui)
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    rows = [row for row in await am.moves_of(data) if row["id"] not in known]
    assert len(rows) == 1, rows
    assert rows[0]["journal_id"][0] == master["journal"]["id"], f"Bút toán nằm ở sổ {rows[0]['journal_id']}"
    return rows[0]


async def test_entry_post_and_cancel(ui, data, master, guide):
    await guide.step(ui, "Lập bút toán", "Một dòng Nợ và một dòng Có 100.000.")
    await balanced_draft(ui, data, master)
    move = await saved_entry(ui, data, master)
    assert move["state"] == "draft" and move["move_type"] == "entry", move
    assert Decimal(str(move["amount_total"])) == AMOUNT, move
    await guide.shot(ui)

    await guide.step(ui, "Vào sổ", "Bút toán được cấp số.")
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, move["id"], "posted")
    assert posted["name"] not in ("/", False) and DOC.journal in posted["name"], posted
    await guide.shot(ui)

    await guide.step(ui, "Đặt lại nháp và hủy", "Số chứng từ được giữ.")
    await am.press(ui, "button_draft")
    again = await am.wait_state(data, move["id"], "draft")
    assert again["name"] == posted["name"], again
    await am.press(ui, "button_cancel")
    await am.wait_state(data, move["id"], "cancel")
    await guide.shot(ui)


async def test_unbalanced_entry_blocked(ui, data, master, guide):
    case = CASE_DATA["test_unbalanced_entry_blocked"]
    await guide.step(ui, "Lưu bút toán lệch", "Nợ 100.000, Có 90.000, bấm Lưu.")
    await balanced_draft(ui, data, master, credit=case["credit"])
    await am.click_save(ui)
    await am.expect_message(ui, case["expected_error"])
    await guide.shot(ui)
    assert not await am.moves_of(data), "Bút toán lệch Nợ Có vẫn được lưu"


async def test_duplicate_number_blocked(ui, data, master, guide):
    """QC 13309 TC03 thử trùng số bằng cách sửa tay Số. Trên Xboss ô Số luôn chỉ đọc nên cách
    đó không làm được; case kiểm tra chính điều ấy trên một bút toán đã có số rồi về nháp."""
    await balanced_draft(ui, data, master)
    move = await saved_entry(ui, data, master)
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, move["id"], "posted")
    await am.press(ui, "button_draft")
    await am.wait_state(data, move["id"], "draft")

    await guide.step(ui, "Mở bút toán đã về nháp", "Ô Số vẫn chỉ đọc, giữ số đã cấp.")
    await am.open_record(ui, DOC, move["id"])
    title = ui.page.locator(".o_form_view .oe_title .o_field_widget[name='name'], "
                            ".o_form_view h1 .o_field_widget[name='name']").first
    await expect(title).to_contain_text(posted["name"])
    await expect(title).to_have_class(re.compile(r"\bo_readonly_modifier\b"))
    await expect(title.locator("input")).to_have_count(0)
    await guide.shot(ui)


async def test_manual_entry_foreign_currency_checkbox(ui, data, master, guide):
    """QC 11477 TC04 (Chưa đạt). ĐỎ CÓ CHỦ ĐÍCH: ngày 2026-12-08 form bút toán tổng hợp vẫn chưa có
    checkbox Ngoại tệ, đúng như QC ghi nhận. Giữ nguyên assert cho tới khi hệ thống bổ sung."""
    label = CASE_DATA["test_manual_entry_foreign_currency_checkbox"]["label"]
    await guide.step(ui, "Mở bút toán mới", "Tìm checkbox Ngoại tệ trên form.")
    await am.open_new(ui, DOC)
    await guide.shot(ui)
    await expect(ui.page.locator(".o_form_view label:visible").filter(
        has_text=re.compile(rf"^\s*{label}\s*\??\s*$")).first).to_be_visible(timeout=10000)


async def test_tax_line_requires_serial_and_number(ui, data, master, guide):
    case = CASE_DATA["test_tax_line_requires_serial_and_number"]
    taxes = await data.call("account.tax", "search_read",
                            [[("company_id", "=", master["company"]), ("type_tax_use", "=", "purchase"),
                              ("amount", "=", 10), ("price_include", "=", False)]],
                            fields=["name"], limit=1)
    if not taxes:
        pytest.skip("Không có thuế mua 10% ở công ty test")

    await guide.step(ui, "Chọn thuế trên dòng", "Bật cột Thuế, chọn thuế rồi Lưu.")
    await am.new_entry(ui, data, DOC, master)
    await ui.page.locator(f"{DOC.lines} .o_optional_columns_dropdown button").first.click()
    toggle = ui.page.locator(".o-dropdown--menu input[name='tax_ids']").first
    await toggle.wait_for(state="attached")
    if not await toggle.is_checked():
        await toggle.dispatch_event("click")
    await ui.page.keyboard.press("Escape")
    await am.entry_line(ui, data, DOC, DEBIT_ACCOUNT, "debit", AMOUNT)
    row = ui.page.locator(f"{DOC.lines} .o_data_row").first
    await row.locator("td[name='tax_ids']").click()
    row = ui.page.locator(f"{DOC.lines} .o_selected_row").first
    await row.locator("[name='tax_ids'] input").first.fill(taxes[0]["name"])
    await ui.page.locator(".o-autocomplete--dropdown-menu:visible li",
                          has_text=taxes[0]["name"]).first.click()
    await ui.wait.for_all()
    await am.click_save(ui)
    await guide.shot(ui)
    for name in case["invalid"]:
        await expect(ui.page.locator(f"{DOC.lines} .o_data_row [name='{name}'].o_invalid_cell, "
                                     f"{DOC.lines} .o_data_row [name='{name}'] .o_field_invalid, "
                                     f"{DOC.lines} .o_data_row [name='{name}'].o_field_invalid")
                     .first).to_be_attached(timeout=10000)
    assert not await am.moves_of(data), "Dòng thuế thiếu Ký hiệu, Số hóa đơn vẫn được lưu"
