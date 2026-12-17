"""Hóa đơn điều chỉnh giảm nhà cung cấp (in_refund): sinh từ hóa đơn mua và lập tay.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_vendor_credit_note/test_account_move_vendor_credit_note.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_vendor_credit_note/results/.

Chạy ở công ty 1. VCN-01, VCN-02 vào sổ một hóa đơn mua gốc nên để lại chứng từ Đã hủy.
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

from dataclasses import replace

import pytest

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán công nợ điều chỉnh giảm một hóa đơn mua đã vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="in_invoice",
    menu="account_move",
    journal="BILL",
    account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"},
)
REFUND = replace(DOC, move_type="in_refund", menu="account_move_vendor_credit_note")
BILL = replace(DOC, menu="account_move")

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_credit_note_from_bill": {},
    "test_reason_goes_to_log_note": {"reason": "LYDO-PWTEST sai don gia"},
    "test_required_fields_block_save": {"invalid": ["description"]},
    "test_negative_tax_not_reset": {"tax": "-1000"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_credit_note_from_bill": ("Tạo từ hóa đơn mua", "Phiếu nháp, số tiền dương, có liên kết."),
    "test_reason_goes_to_log_note": ("Lý do ghi vào lịch sử", "Không ghi vào Số hóa đơn (QC 10668)."),
    "test_required_fields_block_save": ("Ô bắt buộc", "Thiếu Diễn giải công nợ thì không lưu."),
    "test_negative_tax_not_reset": ("Sửa thuế âm", "Giá trị giữ nguyên sau khi lưu (QC 11037)."),
}
FLOWS = {
    "test_credit_note_from_bill": ["Vào sổ hóa đơn mua", "Điều chỉnh giảm"],
    "test_reason_goes_to_log_note": ["Điều chỉnh có lý do"],
    "test_required_fields_block_save": ["Lưu form trống"],
    "test_negative_tax_not_reset": ["Lập phiếu nháp", "Sửa tiền thuế"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: điều chỉnh giảm nhà cung cấp",
    subject="điều chỉnh giảm nhà cung cấp (account.move)",
    stem="HuongDan_KeToan_dieu_chinh_giam_mua",
    cases=CASES,
    flows=FLOWS,
    notes=("Chứng từ đã có số không xóa được nên được để ở trạng thái Đã hủy.",),
)


async def posted_bill(ui, data, master):
    return await am.create_posted_invoice(ui, data, BILL, master)


async def ensure_tax(ui, data, master):
    """Tài khoản đặt cho dòng có thể xóa thuế của sản phẩm: chọn lại thuế mua 10%."""
    row = ui.page.locator(f"{REFUND.lines} .o_data_row").first
    if await row.locator("[name='tax_ids'] .o_tag").count():
        return
    tax = await data.call("account.tax", "search_read",
                          [[("company_id", "=", master["company"]), ("type_tax_use", "=", "purchase"),
                            ("amount", "=", 10), ("price_include", "=", False)]], fields=["name"], limit=1)
    if not tax:
        pytest.skip("Không có thuế mua 10% (chưa gồm trong giá) ở công ty test")
    await row.locator("td[name='tax_ids']").click()
    row = ui.page.locator(f"{REFUND.lines} .o_selected_row").first
    await row.locator("[name='tax_ids'] input").first.fill(tax[0]["name"])
    await ui.page.locator(".o-autocomplete--dropdown-menu:visible li", has_text=tax[0]["name"]).first.click()
    await ui.wait.for_all()


async def test_credit_note_from_bill(ui, data, master, guide):
    await guide.step(ui, "Vào sổ hóa đơn mua", "Lập và xác nhận một hóa đơn mua.")
    origin = await posted_bill(ui, data, master)
    await guide.shot(ui)

    await guide.step(ui, "Điều chỉnh giảm", "Bấm Điều Chỉnh Giảm và xác nhận.")
    refund = await am.confirm_reverse(ui, data, origin, "dieu chinh test")
    assert refund["move_type"] == REFUND.move_type and refund["state"] == "draft", refund
    assert refund["partner_id"][0] == origin["partner_id"][0], refund
    assert refund["amount_total"] == origin["amount_total"] > 0, (refund, origin)
    assert refund["reversed_entry_id"][0] == origin["id"], refund
    await guide.shot(ui)


async def test_reason_goes_to_log_note(ui, data, master, guide):
    reason = CASE_DATA["test_reason_goes_to_log_note"]["reason"]
    origin = await posted_bill(ui, data, master)
    await guide.step(ui, "Điều chỉnh có lý do", "Nhập lý do trong hộp thoại.")
    refund = await am.confirm_reverse(ui, data, origin, reason)
    await am.open_record(ui, REFUND, refund["id"])
    await guide.shot(ui)
    assert reason not in (refund["ref"] or ""), f"Lý do bị ghi vào Số hóa đơn: {refund['ref']}"
    messages = await data.call("mail.message", "search_read",
                               [[("model", "=", "account.move"), ("res_id", "in", [refund["id"], origin["id"]]),
                                 ("body", "ilike", reason)]], fields=["res_id"])
    assert messages, "Không thấy lý do trong lịch sử trao đổi của phiếu điều chỉnh hay hóa đơn gốc"


async def test_required_fields_block_save(ui, data, master, guide):
    await guide.step(ui, "Lưu form trống", "Mở phiếu điều chỉnh mới từ menu rồi Lưu.")
    await am.open_new(ui, REFUND)
    await am.click_save(ui)
    await am.expect_invalid(ui, CASE_DATA["test_required_fields_block_save"]["invalid"])
    await guide.shot(ui)
    assert not await am.moves_of(data)


async def test_negative_tax_not_reset(ui, data, master, guide):
    wanted = CASE_DATA["test_negative_tax_not_reset"]["tax"]
    await guide.step(ui, "Lập phiếu nháp", "Lập tay một phiếu điều chỉnh có thuế.")
    await am.open_new(ui, REFUND)
    await am.fill_invoice(ui, data, REFUND, master)
    await ensure_tax(ui, data, master)
    move = await am.save_draft(ui, data)
    assert move["amount_tax"] > 0, f"Sản phẩm không sinh thuế, không thử được: {move}"
    await guide.shot(ui)

    await guide.step(ui, "Sửa tiền thuế", "Nhập tiền thuế âm rồi Lưu.")
    totals = ui.page.locator(".o_form_view [name='tax_totals']").first
    await totals.locator(".o_tax_group_edit, .o_tax_group_amount_value").first.click()
    control = totals.locator("input").first
    await control.fill(wanted)
    await control.press("Tab")
    await ui.wait.for_all()
    await am.click_save(ui)
    await am.open_record(ui, REFUND, move["id"])
    await guide.shot(ui)
    saved = await am.read_move(data, move["id"])
    assert saved["amount_tax"] == float(wanted), f"Tiền thuế sau khi lưu là {saved['amount_tax']}"
