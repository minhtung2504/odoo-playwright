"""Hóa đơn bán hàng (account.move, out_invoice): lập, vào sổ, hủy và các trường hợp bị chặn.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_customer_invoice/test_account_move_customer_invoice.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_customer_invoice/results/.

Chạy ở công ty 1. `test_customer_invoice_post_and_cancel` để lại MỘT hóa đơn "Đã hủy" và dùng mất
một số của sổ INV (sổ này không gắn dịch vụ hóa đơn điện tử). Chứng từ chưa vào sổ được xóa.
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

from decimal import Decimal

import pytest

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán công nợ lập hóa đơn bán hàng cho khách rồi vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
# Ứng viên lấy từ data-export/master/00_TEST_READY.xlsx rồi hỏi lại Odoo trước khi dùng.
# Sổ INV và tài khoản doanh thu con 511101 là của công ty 1.
DOC = am.Doc(
    move_type="out_invoice",
    menu="account_move_customer_invoice",
    journal="INV",
    account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    # Nhóm phân tích bắt buộc phía bán ở công ty 1: ID nhóm -> sheet
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"},
    quantity=Decimal("2"),
    price=Decimal("100000"),
)

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
# expected_error : đoạn thông báo Odoo phải hiện
CASE_DATA = {
    # 2 x 100.000 = 200.000 đ trước thuế; thuế theo sản phẩm; còn nợ = tổng sau khi vào sổ.
    "test_customer_invoice_post_and_cancel": {
        "locked_after_post": ["partner_id", "journal_id", "invoice_date", "invoice_line_ids"],
        "buttons_after_post": {"visible": ["action_register_payment", "action_reverse"],
                               "hidden": ["button_cancel"]},
        "buttons_after_cancel": {"visible": ["button_draft"], "hidden": ["action_post"]},
        "expected_error": r"không được xóa bút toán khi đã phát sinh số",
    },
    "test_invoice_date_required_to_save": {"invalid": ["invoice_date"]},
    "test_save_without_serial_and_number": {},
    "test_post_without_customer": {"expected_error": r"Trường 'Khách hàng' là bắt buộc"},
    "test_post_negative_total": {"price": Decimal("-100000"), "expected_error": r"không thể xác thực hóa đơn có tổng tiền âm"},
    "test_post_without_analytic": {"expected_error": r"phân phối phân tích 100%"},
    # Không chọn sản phẩm: dòng giữ tài khoản cha mặc định của sổ INV (ô Tài khoản không cho
    # chọn tay tài khoản cha).
    "test_post_to_parent_account": {"parent_account": "5111",
                                    "expected_error": r"không thể hạch toán bút toán vào tài khoản cha"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_customer_invoice_post_and_cancel": (
        "Lập, vào sổ và hủy hóa đơn bán", "Đi hết luồng chính, kiểm tra khóa ô và số chứng từ."),
    "test_invoice_date_required_to_save": ("Ngày hóa đơn bắt buộc", "Thiếu ngày thì không lưu được."),
    "test_save_without_serial_and_number": (
        "Trống Ký hiệu và Số hóa đơn", "Vẫn lưu được nháp (QC 10188)."),
    "test_post_without_customer": ("Thiếu Khách hàng", "Không vào sổ được khi thiếu Khách hàng."),
    "test_post_negative_total": ("Tổng tiền âm", "Không vào sổ được hóa đơn tổng âm."),
    "test_post_without_analytic": ("Thiếu phân tích", "Không vào sổ được khi chưa phân bổ đủ 100%."),
    "test_post_to_parent_account": ("Tài khoản cha", "Không vào sổ được vào tài khoản cha."),
}

FLOWS = {
    "test_customer_invoice_post_and_cancel": [
        "Lập hóa đơn bán", "Xác nhận vào sổ", "Đặt lại thành nháp", "Thử xóa", "Hủy hóa đơn"],
    "test_invoice_date_required_to_save": ["Lưu thiếu ngày"],
    "test_save_without_serial_and_number": ["Lưu thiếu ký hiệu và số"],
    "test_post_without_customer": ["Lập thiếu khách hàng", "Xác nhận và đọc thông báo"],
    "test_post_negative_total": ["Lưu nháp tổng âm", "Xác nhận và đọc thông báo"],
    "test_post_without_analytic": ["Lưu nháp thiếu phân tích", "Xác nhận và đọc thông báo"],
    "test_post_to_parent_account": ["Lưu nháp tài khoản cha", "Xác nhận và đọc thông báo"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: hóa đơn bán hàng",
    subject="hóa đơn bán hàng (account.move)",
    stem="HuongDan_KeToan_hoa_don_ban",
    cases=CASES,
    flows=FLOWS,
    notes=("Case luồng chính để lại một hóa đơn Đã hủy vì hệ thống không cho xóa bút toán đã có số.",),
)


async def test_customer_invoice_post_and_cancel(ui, data, master, guide):
    case = CASE_DATA["test_customer_invoice_post_and_cancel"]

    await guide.step(ui, "Lập hóa đơn bán", "Chọn khách hàng, một dòng có phân bổ phân tích.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True)
    move = await am.save_draft(ui, data)
    await am.assert_amounts(ui, data, DOC, master, move["id"], state="draft")
    await guide.shot(ui)

    await guide.step(ui, "Xác nhận vào sổ", "Hóa đơn được cấp số và khóa các ô.")
    await am.press(ui, "action_post")
    await am.wait_state(data, move["id"], "posted")
    posted = await am.assert_amounts(ui, data, DOC, master, move["id"], state="posted")
    number = posted["name"]
    assert DOC.journal in number, number
    assert posted["payment_state"] == "not_paid", posted
    assert posted["amount_residual"] == posted["amount_total"], posted
    await am.expect_buttons(ui, case["buttons_after_post"])
    await am.expect_locked(ui, case["locked_after_post"])
    await guide.shot(ui)

    await guide.step(ui, "Đặt lại thành nháp", "Hóa đơn về nháp nhưng vẫn giữ số.")
    await am.press(ui, "button_draft")
    again = await am.wait_state(data, move["id"], "draft")
    assert again["name"] == number, f"Số đổi từ {number} thành {again['name']}"
    await guide.shot(ui)

    await guide.step(ui, "Thử xóa", "Hóa đơn đã có số thì không xóa được.")
    await am.attempt_delete(ui, case["expected_error"])
    await guide.shot(ui)
    await am.close_dialogs(ui)
    await am.only_move(data)

    await guide.step(ui, "Hủy hóa đơn", "Bấm Hủy: đây là cách dọn duy nhất.")
    await am.press(ui, "button_cancel")
    cancelled = await am.wait_state(data, move["id"], "cancel")
    assert cancelled["name"] == number, cancelled
    await am.expect_buttons(ui, case["buttons_after_cancel"])
    await guide.shot(ui)


async def test_invoice_date_required_to_save(ui, data, master, guide):
    await guide.step(ui, "Lưu thiếu ngày", "Điền đủ trừ Ngày hóa đơn rồi Lưu.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, invoice_date=False)
    await am.click_save(ui)
    await am.expect_invalid(ui, CASE_DATA["test_invoice_date_required_to_save"]["invalid"])
    await guide.shot(ui)
    assert not await am.moves_of(data), "Hóa đơn thiếu Ngày hóa đơn vẫn được lưu"


async def test_save_without_serial_and_number(ui, data, master, guide):
    await guide.step(ui, "Lưu thiếu ký hiệu và số", "Để trống Ký hiệu HĐ, Số HĐ rồi Lưu.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, number=False)
    await am.save_draft(ui, data)
    await guide.shot(ui)


async def test_post_without_customer(ui, data, master, guide):
    pattern = CASE_DATA["test_post_without_customer"]["expected_error"]
    await guide.step(ui, "Lập thiếu khách hàng", "Điền đủ trừ Khách hàng rồi Lưu.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, partner=False, analytic=True)
    move = await am.save_draft(ui, data)
    assert not move["partner_id"], move
    await guide.shot(ui)
    await am.blocked_post(ui, data, guide, move["id"], pattern)


async def test_post_negative_total(ui, data, master, guide):
    case = CASE_DATA["test_post_negative_total"]
    await guide.step(ui, "Lưu nháp tổng âm", "Nhập đơn giá âm rồi Lưu.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, price=case["price"])
    move = await am.save_draft(ui, data)
    assert move["amount_total"] < 0, move
    await guide.shot(ui)
    await am.blocked_post(ui, data, guide, move["id"], case["expected_error"])


async def test_post_without_analytic(ui, data, master, guide):
    await guide.step(ui, "Lưu nháp thiếu phân tích", "Nhập đủ ô nhưng không phân bổ phân tích.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master)
    # Phía bán tự điền phân bổ theo mặc định của sản phẩm/khách hàng: xóa đi để thử quy tắc.
    await am.clear_analytic(ui, DOC)
    move = await am.save_draft(ui, data)
    lines = await data.records("account.move.line",
                               [("move_id", "=", move["id"]), ("display_type", "=", "product")],
                               ["analytic_distribution"])
    assert not lines[0]["analytic_distribution"], f"Chưa xóa được phân bổ tự điền: {lines}"
    await guide.shot(ui)
    await am.blocked_post(ui, data, guide, move["id"],
                          CASE_DATA["test_post_without_analytic"]["expected_error"])


async def test_post_to_parent_account(ui, data, master, guide):
    case = CASE_DATA["test_post_to_parent_account"]
    await guide.step(ui, "Lưu nháp tài khoản cha", "Dòng hạch toán vào tài khoản cha.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, product=False)
    move = await am.save_draft(ui, data)
    lines = await data.records("account.move.line",
                               [("move_id", "=", move["id"]), ("display_type", "=", "product")],
                               ["account_id"])
    assert lines[0]["account_id"][1].split()[0] == case["parent_account"], lines
    await guide.shot(ui)
    await am.blocked_post(ui, data, guide, move["id"], case["expected_error"])
