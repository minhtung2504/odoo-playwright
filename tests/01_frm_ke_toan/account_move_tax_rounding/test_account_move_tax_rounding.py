"""Thuế và làm tròn (account.move): VAT 8%, thuế 0%/KCT, sửa tay tiền thuế, khóa khi đã vào sổ.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_tax_rounding/test_account_move_tax_rounding.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_tax_rounding/results/.

Chạy ở công ty 1, sổ INV. TX-02 và TX-05 vào sổ nên để lại hóa đơn Đã hủy.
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
from dataclasses import replace
from datetime import datetime, timedelta
from decimal import Decimal

import pytest
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec
from odoo_playwright.testing.support import displayed_amounts

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán lập hóa đơn bán, kiểm tra tiền thuế, làm tròn và chỉnh tay tiền thuế.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
TAX_8 = "8% - GTGT KDVT 8% - OUT"
TAX_0 = "0% - GTGT KDVT 0% - OUT"
TAX_KCT = "KCT - GTGT KDVT KCT - OUT"
TOTALS = ".o_form_view .o_field_widget[name='tax_totals']"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    # 1.981.481 x 8% = 158.518,48 -> làm tròn 158.518 (QC 10565 TC01).
    "test_vat_8_rounding": {"quantity": Decimal("1"), "price": Decimal("1981481"),
                            "tax": Decimal("158518"), "total": Decimal("2139999")},
    "test_zero_rate_creates_no_tax_line": {"taxes": [TAX_0, TAX_KCT]},
    "test_manual_tax_survives_date_change": {"manual_tax": Decimal("16001")},
    "test_totals_update_before_save": {"subtotal": Decimal("300000"), "tax": Decimal("24000"),
                                       "total": Decimal("324000")},
    "test_posted_tax_is_readonly": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_vat_8_rounding": ("Làm tròn VAT 8%", "Số lẻ được làm tròn trên tổng."),
    "test_zero_rate_creates_no_tax_line": ("Thuế 0% và KCT", "Vào sổ không sinh dòng thuế."),
    "test_manual_tax_survives_date_change": ("Thuế sửa tay được giữ", "Đổi ngày không tính lại thuế."),
    "test_totals_update_before_save": ("Tổng cập nhật ngay", "Sửa tiền trước thuế, chưa lưu."),
    "test_posted_tax_is_readonly": ("Đã vào sổ thì khóa thuế", "Không sửa được thuế."),
}
FLOWS = {
    "test_vat_8_rounding": ["Lập hóa đơn số lẻ"],
    "test_zero_rate_creates_no_tax_line": ["Vào sổ hóa đơn thuế 0% và KCT"],
    "test_manual_tax_survives_date_change": ["Sửa tay tiền thuế", "Đổi Ngày hóa đơn và lưu"],
    "test_totals_update_before_save": ["Sửa tiền trước thuế trên dòng"],
    "test_posted_tax_is_readonly": ["Mở hóa đơn đã vào sổ"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: thuế và làm tròn",
    subject="thuế trên hóa đơn (account.move)",
    stem="HuongDan_KeToan_thue_lam_tron",
    cases=CASES,
    flows=FLOWS,
    notes=("Hóa đơn đã vào sổ không xóa được nên được để ở trạng thái Đã hủy.",),
)


async def draft_invoice(ui, data, master, doc=DOC, taxes=(TAX_8,)):
    await am.open_new(ui, doc)
    await am.fill_invoice(ui, data, doc, master)
    await am.set_taxes(ui, doc, list(taxes))
    return await am.save_draft(ui, data)


def money(value):
    return Decimal(str(value)).quantize(am.CENT)


async def test_vat_8_rounding(ui, data, master, guide):
    case = CASE_DATA["test_vat_8_rounding"]
    doc = replace(DOC, quantity=case["quantity"], price=case["price"])
    await guide.step(ui, "Lập hóa đơn số lẻ", "Số lượng 1, đơn giá 1.981.481, VAT 8%.")
    move = await draft_invoice(ui, data, master, doc)
    await guide.shot(ui)
    assert money(move["amount_tax"]) == money(case["tax"]), move
    assert money(move["amount_total"]) == money(case["total"]), move
    shown = await displayed_amounts(ui)
    assert shown["amount_tax"] == money(case["tax"]), shown
    assert shown["amount_total"] == money(case["total"]), shown


async def test_zero_rate_creates_no_tax_line(ui, data, master, guide):
    case = CASE_DATA["test_zero_rate_creates_no_tax_line"]
    await guide.step(ui, "Vào sổ hóa đơn thuế 0% và KCT", "Hai dòng, một thuế 0%, một KCT.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, lines=2)
    for index, tax in enumerate(case["taxes"]):
        await am.set_taxes(ui, DOC, [tax], index)
    move = await am.save_draft(ui, data)
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, move["id"], "posted")
    await guide.shot(ui)
    assert money(posted["amount_tax"]) == money(0), posted
    assert money(posted["amount_total"]) == money(posted["amount_untaxed"]), posted
    tax_lines = await data.records("account.move.line",
                                   [("move_id", "=", move["id"]), ("display_type", "=", "tax")],
                                   ["name", "account_id", "balance"])
    assert not tax_lines, f"Thuế 0% và KCT vẫn sinh dòng thuế: {tax_lines}"


async def test_manual_tax_survives_date_change(ui, data, master, guide):
    manual = CASE_DATA["test_manual_tax_survives_date_change"]["manual_tax"]
    move = await draft_invoice(ui, data, master)
    assert money(move["amount_tax"]) == money("16000"), move

    await guide.step(ui, "Sửa tay tiền thuế", "Bấm bút chì ở dòng thuế, nhập 16.001.")
    totals = ui.page.locator(TOTALS)
    await totals.locator(".o_tax_group_edit").first.click()
    control = totals.locator("input").first
    await control.fill(str(manual))
    await control.press("Tab")
    await ui.wait.for_all()
    await guide.shot(ui)

    await guide.step(ui, "Đổi Ngày hóa đơn và lưu", "Lùi Ngày hóa đơn một ngày rồi Lưu.")
    current = datetime.strptime(await am.field_text(ui, "invoice_date"), am.DATE_FORMAT)
    earlier = current - timedelta(days=1)
    await am.type_in(ui, "invoice_date", earlier.strftime(am.DATE_FORMAT))
    await am.click_save(ui)
    saved = await am.read_move(data, move["id"])
    await guide.shot(ui)
    assert saved["invoice_date"] == earlier.date().isoformat(), saved
    assert money(saved["amount_tax"]) == money(manual), f"Thuế sửa tay bị tính lại: {saved}"
    assert (await displayed_amounts(ui))["amount_tax"] == money(manual)


async def test_totals_update_before_save(ui, data, master, guide):
    """QC 10803 TC01. ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): sửa cột trước thuế của dòng thì Số tiền trước thuế
    và Tổng cộng đổi ngay, nhưng dòng thuế giữ nguyên (200.000 -> 300.000, thuế vẫn 16.000 thay vì
    24.000; Lưu rồi vẫn vậy, và cột gồm thuế của dòng không đổi). Thử với thuế 10% mặc định cũng thế.
    Giữ nguyên assert cho tới khi hệ thống sửa."""
    case = CASE_DATA["test_totals_update_before_save"]
    move = await draft_invoice(ui, data, master)

    await guide.step(ui, "Sửa tiền trước thuế trên dòng", "Đổi cột trước thuế thành 300.000, chưa Lưu.")
    await am.set_cell(ui, DOC, "price_subtotal", case["subtotal"])
    await expect(ui.page.locator(TOTALS)).to_contain_text("300.000", timeout=15000)
    await guide.shot(ui)
    shown = await displayed_amounts(ui)
    assert shown["amount_untaxed"] == money(case["subtotal"]), shown
    assert shown["amount_tax"] == money(case["tax"]), shown
    assert shown["amount_total"] == money(case["total"]), shown
    stored = await am.read_move(data, move["id"])
    assert money(stored["amount_total"]) == money(move["amount_total"]), "Chưa Lưu mà database đã đổi"


async def test_posted_tax_is_readonly(ui, data, master, guide):
    posted = await am.create_posted_invoice(ui, data, DOC, master, taxes=[TAX_8])
    await guide.step(ui, "Mở hóa đơn đã vào sổ", "Không còn bút chì ở dòng thuế, dòng hàng bị khóa.")
    await am.open_record(ui, DOC, posted["id"])
    await expect(ui.page.locator(TOTALS)).to_be_visible()
    await expect(ui.page.locator(f"{TOTALS} .o_tax_group_edit")).to_have_count(0)
    row = ui.page.locator(f"{DOC.lines} .o_data_row").first
    await row.locator("td[name='price_unit']").click()
    await ui.wait.for_all()
    await expect(ui.page.locator(f"{DOC.lines} [name='tax_ids'] input")).to_have_count(0)
    await expect(row).to_contain_text(re.compile(re.escape(TAX_8)))
    await guide.shot(ui)
