"""Hóa đơn trả trước (account.move, cờ `is_advance`).

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_down_payment/test_account_move_down_payment.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_down_payment/results/.

Hai menu "Hoá đơn trả trước" không có nút Mới và cờ `is_advance` không hiện trên form, nên đường duy
nhất qua giao diện là tạo khoản trả trước từ đơn bán (DP-01). DP-02, DP-03, DP-04 không thao tác
được trên giao diện: case kiểm tra điều đó rồi bỏ qua kèm lý do. DP-01 chạy ở công ty 8 (đơn không
qua quy trình duyệt), vào sổ nên để lại hóa đơn Đã hủy.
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
import pytest_asyncio
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am
import am_orders as orders

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: thu, trả trước một phần giá trị đơn hàng bằng hóa đơn trả trước.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
# Đơn bán lập ở công ty 8, nơi đơn không qua quy trình duyệt.
SALE_ORDER = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", company=orders.ORDER_COMPANY,
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]))
CUSTOMER_MENU_ACTION = 2173   # Kế toán/Khách hàng/Hoá đơn trả trước
VENDOR_MENU_ACTION = 2174     # Kế toán/Nhà cung cấp/Hoá đơn trả trước

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_customer_down_payment_post": {"percent": 30},
    "test_vendor_down_payment_post": {},
    "test_flag_without_down_payment_line": {},
    "test_down_payment_line_without_flag": {},
    "test_payment_term_hidden": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_customer_down_payment_post": ("Trả trước của khách hàng", "Lập từ đơn bán, vào sổ."),
    "test_vendor_down_payment_post": ("Trả trước cho nhà cung cấp", "Menu không cho tạo mới."),
    "test_flag_without_down_payment_line": ("Có cờ, thiếu dòng trả trước", "Form không cho đặt cờ."),
    "test_down_payment_line_without_flag": ("Có dòng, thiếu cờ", "Không tự thêm được dòng trả trước."),
    "test_payment_term_hidden": ("Ẩn Điều khoản thanh toán", "Hóa đơn trả trước không có ô này."),
}
FLOWS = {
    "test_customer_down_payment_post": ["Tạo khoản trả trước từ đơn bán", "Vào sổ hóa đơn trả trước"],
    "test_vendor_down_payment_post": ["Mở menu trả trước phía mua"],
    "test_flag_without_down_payment_line": ["Mở hóa đơn bán mới"],
    "test_down_payment_line_without_flag": ["Mở menu trả trước phía bán"],
    "test_payment_term_hidden": ["Mở một hóa đơn trả trước"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(900),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: hóa đơn trả trước",
    subject="hóa đơn trả trước",
    stem="HuongDan_KeToan_tra_truoc",
    cases=CASES,
    flows=FLOWS,
    notes=("Hóa đơn đã vào sổ không xóa được nên được để ở trạng thái Đã hủy.",),
)


@pytest_asyncio.fixture(loop_scope="module")
async def sale_ctx(data):
    async with orders.order_company(data):
        master = await am.resolve_master(data, SALE_ORDER, current=orders.ORDER_COMPANY)
        yield {**await orders.sale_context(data, master), "master": master}
        await am.close_dialogs(data.ui)
        await data.ui.discard_changes()
        await orders.clean_sale_orders(data)


async def open_down_payment_menu(ui, action):
    await ui.page.goto("about:blank")
    await ui.navigate(f"/web#action={action}&model=account.move&view_type=list")
    await expect(ui.page.locator(".o_list_view, .o_view_nocontent").first).to_be_visible(timeout=60000)
    await expect(ui.page.locator(".o_list_button_add:visible")).to_have_count(0)


async def test_customer_down_payment_post(ui, data, sale_ctx, guide):
    """ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): đơn bán không lập được hóa đơn trả trước.

    Không công ty nào cấu hình sản phẩm trả trước (res.company.sale_down_payment_product_id trống), nên
    Odoo tự tạo sản phẩm "Khoản trả trước"; ràng buộc nhóm sản phẩm không có nhóm con của Xboss từ chối.
    Cần BA/quản trị quyết định: cấu hình sản phẩm trả trước hay sửa phần tự tạo.
    """
    percent = CASE_DATA["test_customer_down_payment_post"]["percent"]
    await guide.step(ui, "Tạo khoản trả trước từ đơn bán", f"Trả trước {percent}% giá trị đơn.")
    order = await orders.confirmed_sale_order(ui, data, sale_ctx)
    invoice_id = await orders.invoice_from_sale_order(ui, data, order["id"], method="percentage",
                                                      amount=percent)
    await guide.shot(ui)
    draft = await am.read_move(data, invoice_id, ["journal_id", "amount_untaxed"])
    if draft["journal_id"][0] != sale_ctx["master"]["journal"]["id"]:
        pytest.skip(f"Hóa đơn trả trước nằm ở sổ {draft['journal_id'][1]}: không vào sổ ngoài sổ INV "
                    "để tránh phát hành hóa đơn điện tử")
    assert draft["amount_untaxed"] == float(orders.PRICE * percent / 100), draft

    await guide.step(ui, "Vào sổ hóa đơn trả trước", "Điền diễn giải, số hóa đơn rồi Xác Nhận.")
    await am.open_record(ui, DOC, invoice_id)
    await am.type_in(ui, "serial_no", DOC.serial_no)
    await am.type_in(ui, "ref", am.new_number())
    await am.type_in(ui, "description", am.text_of(data, "tra truoc test"))
    await am.type_in(ui, "tax_description", am.text_of(data, "hang hoa test"))
    await am.click_save(ui)
    await am.press(ui, "action_post")
    await am.wait_state(data, invoice_id, "posted")
    await guide.shot(ui)
    lines = await data.records("account.move.line",
                               [("move_id", "=", invoice_id), ("display_type", "=", "product")],
                               ["is_downpayment", "account_id"])
    print(f"  Dòng trả trước: {lines}")
    assert lines and all(line["is_downpayment"] for line in lines), lines
    flag = (await am.read_move(data, invoice_id, ["is_advance"]))["is_advance"]
    assert flag is True, ("Hóa đơn trả trước lập từ đơn bán không được đánh dấu is_advance, nên không "
                          "xuất hiện ở menu Hoá đơn trả trước")


async def test_vendor_down_payment_post(ui, data, guide):
    await guide.step(ui, "Mở menu trả trước phía mua", "Danh sách không có nút Mới.")
    await open_down_payment_menu(ui, VENDOR_MENU_ACTION)
    await guide.shot(ui)
    pytest.skip("Không có đường lập hóa đơn trả trước cho nhà cung cấp trên giao diện: menu không cho "
                "tạo, đơn mua chỉ có 'Đề nghị thanh toán tạm ứng'. Cần BA xác nhận quy trình")


async def test_flag_without_down_payment_line(ui, data, master, guide):
    await guide.step(ui, "Mở hóa đơn bán mới", "Form không có ô đặt cờ trả trước.")
    await am.open_new(ui, DOC)
    await expect(ui.page.locator(".o_form_view .o_field_widget[name='is_advance']:visible")).to_have_count(0)
    await guide.shot(ui)
    pytest.skip("Người dùng không đặt được cờ is_advance trên giao diện nên không tạo được tình huống "
                "'có cờ, thiếu dòng trả trước'")


async def test_down_payment_line_without_flag(ui, data, guide):
    await guide.step(ui, "Mở menu trả trước phía bán", "Dòng trả trước chỉ do đơn bán sinh ra.")
    await open_down_payment_menu(ui, CUSTOMER_MENU_ACTION)
    await guide.shot(ui)
    pytest.skip("Cờ is_downpayment của dòng không nhập được trên giao diện nên không tạo được tình huống "
                "'có dòng trả trước, thiếu cờ'")


async def test_payment_term_hidden(ui, data, master, guide):
    rows = await data.call("account.move", "search",
                           [[("is_advance", "=", True), ("company_id", "=", master["company"])]],
                           limit=1, order="id desc")
    if not rows:
        pytest.skip("Chưa có hóa đơn nào mang cờ is_advance để mở xem")
    term = ui.page.locator(".o_form_view .o_field_widget[name='invoice_payment_term_id']")
    # Đối chứng: hóa đơn thường có ô này.
    await am.open_new(ui, DOC)
    await expect(term).to_have_count(1)
    await guide.step(ui, "Mở một hóa đơn trả trước", "Không có ô Điều khoản thanh toán.")
    await am.open_record(ui, DOC, rows[0])
    await expect(term).to_have_count(0)
    await guide.shot(ui)
