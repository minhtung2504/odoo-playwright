"""Hóa đơn điều chỉnh giảm khách hàng (out_refund): sinh từ hóa đơn bán bằng nút Điều Chỉnh Giảm.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_customer_credit_note/test_account_move_customer_credit_note.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_customer_credit_note/results/.

Chạy ở công ty 1, sổ INV (không gắn dịch vụ hóa đơn điện tử). Mỗi case vào sổ một hóa đơn gốc nên
để lại chứng từ Đã hủy và dùng mất số.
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
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán công nợ điều chỉnh giảm một hóa đơn bán đã vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
# Dữ liệu của hóa đơn gốc; phiếu điều chỉnh sinh ra từ nó.
DOC = am.Doc(
    move_type="out_invoice",
    menu="account_move_customer_invoice",
    journal="INV",
    account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"},
)
REFUND = replace(DOC, move_type="out_refund")
SECOND_PLAN = 4                       # nhóm phân tích khác nhau giữa hai dòng (CCN-04)

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_credit_note_from_invoice": {"reason": "ly do dieu chinh test"},
    "test_wizard_has_no_reverse_and_create": {"absent": "modify_moves", "present": "refund_moves"},
    "test_post_credit_note_reconciles_origin": {"origin_payment_state": "reversed"},
    "test_credit_note_keeps_analytic": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_credit_note_from_invoice": ("Tạo từ hóa đơn gốc", "Phiếu nháp, số tiền dương, có liên kết."),
    "test_wizard_has_no_reverse_and_create": (
        "Hộp thoại không có Đảo và tạo hóa đơn", "Chỉ còn nút đảo (QC 11297)."),
    "test_post_credit_note_reconciles_origin": (
        "Vào sổ và cấn trừ", "Hóa đơn gốc hết còn nợ."),
    "test_credit_note_keeps_analytic": ("Giữ phân tích từng dòng", "Phân bổ khớp dòng gốc (QC 13847)."),
}
FLOWS = {
    "test_credit_note_from_invoice": ["Vào sổ hóa đơn gốc", "Điều chỉnh giảm"],
    "test_wizard_has_no_reverse_and_create": ["Mở hộp thoại điều chỉnh"],
    "test_post_credit_note_reconciles_origin": ["Tạo phiếu điều chỉnh", "Vào sổ phiếu điều chỉnh"],
    "test_credit_note_keeps_analytic": ["Hóa đơn gốc hai dòng", "Điều chỉnh giảm"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: điều chỉnh giảm khách hàng",
    subject="điều chỉnh giảm khách hàng (account.move)",
    stem="HuongDan_KeToan_dieu_chinh_giam_ban",
    cases=CASES,
    flows=FLOWS,
    notes=("Chứng từ đã có số không xóa được nên được để ở trạng thái Đã hủy.",),
)


async def test_credit_note_from_invoice(ui, data, master, guide):
    await guide.step(ui, "Vào sổ hóa đơn gốc", "Lập và xác nhận một hóa đơn bán.")
    origin = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.shot(ui)

    await guide.step(ui, "Điều chỉnh giảm", "Bấm Điều Chỉnh Giảm, nhập lý do, xác nhận.")
    refund = await am.confirm_reverse(ui, data, origin, CASE_DATA["test_credit_note_from_invoice"]["reason"])
    assert refund["move_type"] == REFUND.move_type and refund["state"] == "draft", refund
    assert refund["partner_id"][0] == origin["partner_id"][0], refund
    assert refund["amount_total"] == origin["amount_total"] > 0, (refund, origin)
    assert refund["reversed_entry_id"][0] == origin["id"], refund
    await guide.shot(ui)


async def test_wizard_has_no_reverse_and_create(ui, data, master, guide):
    case = CASE_DATA["test_wizard_has_no_reverse_and_create"]
    await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Mở hộp thoại điều chỉnh", "Xem các nút trong hộp thoại rồi đóng.")
    modal = await am.open_reverse_wizard(ui)
    await guide.shot(ui)
    await expect(modal.locator(f"button[name='{case['present']}']")).to_be_visible()
    await expect(modal.locator(f"button[name='{case['absent']}']:visible")).to_have_count(0)


async def test_post_credit_note_reconciles_origin(ui, data, master, guide):
    case = CASE_DATA["test_post_credit_note_reconciles_origin"]
    origin = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Tạo phiếu điều chỉnh", "Điều chỉnh toàn bộ hóa đơn gốc.")
    refund = await am.confirm_reverse(ui, data, origin, "dieu chinh toan bo")
    await guide.shot(ui)

    await guide.step(ui, "Vào sổ phiếu điều chỉnh", "Xác nhận phiếu, kiểm tra hóa đơn gốc.")
    await am.open_record(ui, REFUND, refund["id"])
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, refund["id"], "posted")
    await guide.shot(ui)
    origin = await am.read_move(data, origin["id"])
    assert origin["payment_state"] == case["origin_payment_state"], origin
    assert origin["amount_residual"] == 0 == posted["amount_residual"], (origin, posted)


async def test_credit_note_keeps_analytic(ui, data, master, guide):
    """QC 13847 TC01. ĐỎ CÓ CHỦ ĐÍCH khi hệ thống còn lỗi: ngày 2026-12-08 trên integration, hóa đơn
    gốc có hai dòng phân bổ khác nhau nhưng phiếu điều chỉnh sinh ra mang cùng một phân bổ khác
    hẳn cho cả hai dòng. Không nới assert cho xanh."""
    others = await data.call("account.analytic.account", "search_read",
                             [[("plan_id", "=", SECOND_PLAN),
                               ("company_id", "in", [master["company"], False])]],
                             fields=["name"], limit=30)
    key = f"x_plan{SECOND_PLAN}_id"
    other = None
    for row in others:
        name = row["name"]
        if name == master["analytic"][key]:
            continue
        # Ô chọn tìm theo "chứa chuỗi" trên cả nhóm, nên tên phải là duy nhất trong cả nhóm.
        if await data.call("account.analytic.account", "search_count",
                           [[("plan_id", "=", SECOND_PLAN), ("name", "ilike", name)]]) == 1:
            other = name
            break
    if not other:
        pytest.skip("Không có tài khoản phân tích thứ hai để phân biệt hai dòng")

    await guide.step(ui, "Hóa đơn gốc hai dòng", "Hai dòng phân bổ khác nhau, vào sổ.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True)
    await am.add_line(ui, data, DOC, master, analytic=True,
                      analytic_values={**master["analytic"], key: other})
    move = await am.save_draft(ui, data)
    await am.press(ui, "action_post")
    origin = await am.wait_state(data, move["id"], "posted")
    await guide.shot(ui)

    async def distributions(move_id):
        rows = await data.records("account.move.line",
                                  [("move_id", "=", move_id), ("display_type", "=", "product")],
                                  ["analytic_distribution", "sequence"])
        return [row["analytic_distribution"] for row in sorted(rows, key=lambda r: (r["sequence"], r["id"]))]

    before = await distributions(origin["id"])
    assert len(before) == 2 and before[0] != before[1], before
    await guide.step(ui, "Điều chỉnh giảm", "So phân bổ từng dòng với hóa đơn gốc.")
    refund = await am.confirm_reverse(ui, data, origin, "giu phan tich")
    await am.open_record(ui, REFUND, refund["id"])
    await guide.shot(ui)
    after = await distributions(refund["id"])
    assert after == before, f"Phân bổ hóa đơn gốc {before} nhưng phiếu điều chỉnh {after}"
