"""Biên lai mua hàng (account.move, in_receipt): lập, vào sổ, hủy, ô bắt buộc và nút điều chỉnh.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_receipt/test_account_move_receipt.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_receipt/results/.

Chạy ở công ty 1. RC-01 và RC-03 vào sổ nên mỗi case để lại một biên lai Đã hủy.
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

import pytest

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán lập biên lai mua hàng rồi vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="in_receipt",
    menu="account_move_receipt",
    journal="BILL",
    account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"},
)

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_receipt_post_and_cancel": {},
    "test_required_fields_block_save": {
        "invalid_on_empty": ["description"],
        "invalid_with_tax": ["serial_no", "ref", "tax_description"],
    },
    "test_no_credit_or_debit_note_button": {
        "buttons": {"visible": ["action_register_payment"],
                    "hidden": ["action_reverse", "action_debit_note"]},
    },
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_receipt_post_and_cancel": ("Lập, vào sổ, hủy biên lai", "Luồng chính."),
    "test_required_fields_block_save": ("Ô bắt buộc", "Thiếu ô bắt buộc thì không lưu được."),
    "test_no_credit_or_debit_note_button": ("Không có nút điều chỉnh", "Biên lai không điều chỉnh tăng/giảm."),
}
FLOWS = {
    "test_receipt_post_and_cancel": ["Lập biên lai", "Xác nhận vào sổ", "Đặt lại nháp và hủy"],
    "test_required_fields_block_save": ["Lưu form trống", "Lưu khi dòng có thuế"],
    "test_no_credit_or_debit_note_button": ["Mở biên lai đã vào sổ"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: biên lai mua hàng",
    subject="biên lai mua hàng (account.move)",
    stem="HuongDan_KeToan_bien_lai",
    cases=CASES,
    flows=FLOWS,
    notes=("Chứng từ đã có số không xóa được nên được để ở trạng thái Đã hủy.",),
)


async def test_receipt_post_and_cancel(ui, data, master, guide):
    await guide.step(ui, "Lập biên lai", "Chọn nhà cung cấp, một dòng có phân bổ.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True)
    move = await am.save_draft(ui, data)
    await am.assert_amounts(ui, data, DOC, master, move["id"], state="draft")
    await guide.shot(ui)

    await guide.step(ui, "Xác nhận vào sổ", "Biên lai được cấp số.")
    await am.press(ui, "action_post")
    await am.wait_state(data, move["id"], "posted")
    posted = await am.assert_amounts(ui, data, DOC, master, move["id"], state="posted")
    assert posted["name"] not in ("/", False), posted
    await guide.shot(ui)

    await guide.step(ui, "Đặt lại nháp và hủy", "Số chứng từ được giữ.")
    await am.press(ui, "button_draft")
    again = await am.wait_state(data, move["id"], "draft")
    assert again["name"] == posted["name"], again
    await am.press(ui, "button_cancel")
    cancelled = await am.wait_state(data, move["id"], "cancel")
    assert cancelled["name"] == posted["name"], cancelled
    await guide.shot(ui)


async def test_required_fields_block_save(ui, data, master, guide):
    case = CASE_DATA["test_required_fields_block_save"]
    await guide.step(ui, "Lưu form trống", "Bấm Lưu khi chưa nhập gì.")
    await am.open_new(ui, DOC)
    await am.click_save(ui)
    await am.expect_invalid(ui, case["invalid_on_empty"])
    await guide.shot(ui)

    await guide.step(ui, "Lưu khi dòng có thuế", "Nhập diễn giải và một dòng có thuế rồi Lưu.")
    await am.type_in(ui, "description", am.text_of(data, "thieu o"))
    await am.add_line(ui, data, DOC, master, product=False)
    await am.click_save(ui)
    await am.expect_invalid(ui, case["invalid_with_tax"])
    await guide.shot(ui)
    assert not await am.moves_of(data), "Biên lai thiếu ô bắt buộc vẫn được lưu"


async def test_no_credit_or_debit_note_button(ui, data, master, guide):
    posted = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Mở biên lai đã vào sổ", "Xem các nút trên đầu form.")
    await am.open_record(ui, DOC, posted["id"])
    await am.expect_buttons(ui, CASE_DATA["test_no_credit_or_debit_note_button"]["buttons"])
    await guide.shot(ui)
