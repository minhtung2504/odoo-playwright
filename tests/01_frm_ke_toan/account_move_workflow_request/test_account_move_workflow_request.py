"""Đề nghị thanh toán trên chứng từ kế toán (account.move).

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_workflow_request/test_account_move_workflow_request.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_workflow_request/results/.

KHÔNG lưu đề nghị thanh toán nào (đề nghị có quy trình duyệt, báo cho người thật). WR-03 chỉ mở xem
hóa đơn có sẵn. WR-01 và WR-02 vào sổ nên để lại hóa đơn Đã hủy.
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

import pytest
import pytest_asyncio
from playwright.async_api import expect

from odoo_playwright.testing import live_data
from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán tạo đề nghị thanh toán từ hóa đơn còn nợ.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="in_invoice", menu="account_move", journal="BILL", account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"})
SALES = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]))
REQUEST_BUTTON = "action_create_move_payment_request"
COUNT_BUTTON = "action_view_workflow_request"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_button_visibility_by_type": {},
    "test_mixed_partners_blocked": {
        "expected_error": "Bạn chỉ có thể yêu cầu thanh toán cho một đối tượng tại một thời điểm."},
    # Số hóa đơn bán mới nhất đem ra tìm hóa đơn đã được đề nghị.
    "test_smart_button_counts_requests": {"scan": 400},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_button_visibility_by_type": ("Nút theo loại chứng từ", "Chỉ hóa đơn mua còn nợ có nút."),
    "test_mixed_partners_blocked": ("Khác nhà cung cấp", "Không gộp được vào một đề nghị."),
    "test_smart_button_counts_requests": ("Nút đếm đề nghị", "Đúng số đề nghị tham chiếu hóa đơn."),
}
FLOWS = {
    "test_button_visibility_by_type": ["Hóa đơn mua đã vào sổ", "Hóa đơn bán", "Hóa đơn mua đã hủy"],
    "test_mixed_partners_blocked": ["Chọn hai hóa đơn khác nhà cung cấp", "Bấm Đề nghị thanh toán"],
    "test_smart_button_counts_requests": ["Mở hóa đơn đã có đề nghị", "Mở hóa đơn chưa có đề nghị"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: đề nghị thanh toán",
    subject="đề nghị thanh toán từ hóa đơn",
    stem="HuongDan_KeToan_de_nghi_thanh_toan",
    cases=CASES,
    flows=FLOWS,
    notes=("Không lưu đề nghị thanh toán trong bộ test này.",),
)


@pytest_asyncio.fixture(loop_scope="module")
async def sales_master(data):
    return await am.resolve_master(data, SALES)


async def test_button_visibility_by_type(ui, data, master, sales_master, guide):
    await guide.step(ui, "Hóa đơn mua đã vào sổ", "Có nút Đề nghị thanh toán.")
    bill = await am.create_posted_invoice(ui, data, DOC, master)
    await expect(am.status_button(ui, REQUEST_BUTTON).first).to_be_visible()
    await guide.shot(ui)

    await guide.step(ui, "Hóa đơn bán", "Không có nút.")
    await am.open_new(ui, SALES)
    await am.fill_invoice(ui, data, SALES, sales_master)
    await am.save_draft(ui, data, known=[bill["id"]])
    await expect(am.status_button(ui, "action_post").first).to_be_visible()
    await expect(am.status_button(ui, REQUEST_BUTTON)).to_have_count(0)
    await guide.shot(ui)

    await guide.step(ui, "Hóa đơn mua đã hủy", "Không còn nút.")
    await am.open_record(ui, DOC, bill["id"])
    await am.press(ui, "button_draft")
    await am.wait_state(data, bill["id"], "draft")
    await am.press(ui, "button_cancel")
    await am.wait_state(data, bill["id"], "cancel")
    await expect(am.status_button(ui, REQUEST_BUTTON)).to_have_count(0)
    await guide.shot(ui)


async def test_mixed_partners_blocked(ui, data, master, guide):
    sheet, domain = DOC.partner
    other = (await live_data.choose_from_sheet(
        data, "res.partner", sheet, label="Nhà cung cấp thứ hai", domain=domain,
        where=lambda row: row.get("company_type") == "company" and row.get("name") != master["partner"])).name
    first = await am.create_posted_invoice(ui, data, DOC, master)
    second = await am.create_posted_invoice(ui, data, DOC, {**master, "partner": other}, known=[first["id"]])
    assert first["partner_id"][0] != second["partner_id"][0], "Hai hóa đơn trùng nhà cung cấp"

    await guide.step(ui, "Chọn hai hóa đơn khác nhà cung cấp", "Tìm theo hai số rồi tick cả hai.")
    await am.open_list(ui, DOC)
    for bill in (first, second):
        await ui.search(bill["name"], clear_previous=False)
    rows = ui.page.locator(".o_list_view .o_data_row")
    await expect(rows).to_have_count(2)
    for bill in (first, second):
        await rows.filter(has_text=bill["name"]).locator(".o_list_record_selector input").click()
    await guide.shot(ui)

    await guide.step(ui, "Bấm Đề nghị thanh toán", "Bị chặn, đọc thông báo; không lưu gì.")
    await ui.page.locator(f"button[name='{REQUEST_BUTTON}']:visible").first.click()
    await ui.wait.for_all()
    errors = ui.page.locator(".o_notification:visible, .o_error_dialog:visible, .modal-body:visible")
    await errors.or_(ui.page.locator(".o_form_view")).first.wait_for(timeout=30000)
    await guide.shot(ui)
    assert await errors.count(), "Không bị chặn: hệ thống mở form đề nghị cho hai nhà cung cấp khác nhau"
    message = " ".join((await errors.first.inner_text()).split())
    print("  Thông báo:", message[:300])
    expected = CASE_DATA["test_mixed_partners_blocked"]["expected_error"]
    assert expected in message, f"Bị chặn nhưng không phải vì khác nhà cung cấp: {message[:300]}"


async def test_smart_button_counts_requests(ui, data, master, guide):
    case = CASE_DATA["test_smart_button_counts_requests"]
    ids = await data.call("account.move", "search",
                          [[("move_type", "=", "out_invoice"), ("state", "=", "posted"),
                            ("company_id", "=", master["company"])]], limit=case["scan"], order="id desc")
    rows = await data.call("account.move", "read", [ids, ["name", "workflow_request_count"]])
    with_request = next((row for row in rows if row["workflow_request_count"] == 1), None)
    without = next((row for row in rows if not row["workflow_request_count"]), None)
    if not with_request or not without:
        pytest.skip("Không có đủ hóa đơn bán có và không có đề nghị thanh toán để xem")

    button = ui.page.locator(f".o_form_view button[name='{COUNT_BUTTON}']")
    await guide.step(ui, "Mở hóa đơn đã có đề nghị", "Chỉ xem: nút hiện số 1.")
    await am.open_record(ui, SALES, with_request["id"])
    if not await button.is_visible():
        await ui.page.locator(".o-form-buttonbox button:has-text('Thêm'), .o_button_more").first.click()
        button = ui.page.locator(f"button[name='{COUNT_BUTTON}']")
    await expect(button.first).to_be_visible()
    await expect(button.first).to_contain_text(re.compile(r"\b1\b"))
    await guide.shot(ui)

    await guide.step(ui, "Mở hóa đơn chưa có đề nghị", "Nút bị ẩn.")
    await am.open_record(ui, SALES, without["id"])
    await expect(ui.page.locator(f"button[name='{COUNT_BUTTON}']")).to_have_count(0)
    await guide.shot(ui)
