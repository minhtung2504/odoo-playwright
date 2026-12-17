"""Liên kết giữa hóa đơn và đơn bán, đơn mua (account.move).

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_links/test_account_move_links.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_links/results/.

LK-01 đến LK-03 chạy ở công ty 8 (đơn không qua quy trình duyệt). LK-01 tạo một đơn bán (hủy rồi xóa sau case). LK-02, LK-03 mỗi case tạo một ĐƠN MUA KHÔNG XÓA ĐƯỢC
trên bản cài này: đơn được để ở trạng thái Đã hủy và in số ra màn hình.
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
from datetime import date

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
# Nghiệp vụ: hóa đơn sinh từ đơn hàng giữ liên kết và thông tin của đơn.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]))
PURCHASE = am.Doc(
    move_type="in_invoice", menu="account_move", journal="BILL", company=orders.ORDER_COMPANY,
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]))
# Đơn bán lập ở công ty 8, nơi đơn không qua quy trình duyệt.
SALE_ORDER = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", company=orders.ORDER_COMPANY,
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]))
PO_JOURNAL = "MXL"   # Nhật ký hóa đơn chọn trên đơn mua (công ty 8); sổ mua mặc định ở đó là MDV
LINK_BUTTONS = ["action_view_source_sale_orders", "action_view_source_purchase_orders",
                "action_view_pickings", "action_view_landed_costs", "action_open_requisition",
                "action_view_purchase_bill_price_diff_report"]

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_invoice_from_sale_order_links_back": {},
    # Số tham chiếu dạng chữ và ký tự đặc biệt (QC 10588 TC4).
    "test_bill_from_po_copies_vendor_reference": {"suffix": "/HĐKT-A",
                                                  "forbidden_error": "Số hóa đơn phải là số"},
    "test_bill_from_po_uses_po_journal": {},
    "test_no_link_buttons_on_manual_invoice": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_invoice_from_sale_order_links_back": ("Hóa đơn từ đơn bán", "Có nút mở lại đúng đơn bán."),
    "test_bill_from_po_copies_vendor_reference": ("Tham chiếu NCC", "Số tham chiếu dạng chữ được đẩy sang."),
    "test_bill_from_po_uses_po_journal": ("Nhật ký theo đơn mua", "Hóa đơn nằm ở sổ chọn trên đơn."),
    "test_no_link_buttons_on_manual_invoice": ("Hóa đơn nhập tay", "Không có nút liên kết."),
}
FLOWS = {
    "test_invoice_from_sale_order_links_back": ["Tạo đơn bán và hóa đơn", "Mở lại đơn bán từ hóa đơn"],
    "test_bill_from_po_copies_vendor_reference": ["Tạo đơn mua có tham chiếu", "Tạo hóa đơn từ đơn mua"],
    "test_bill_from_po_uses_po_journal": ["Tạo đơn mua chọn nhật ký", "Tạo hóa đơn từ đơn mua"],
    "test_no_link_buttons_on_manual_invoice": ["Mở hóa đơn nhập tay"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(900),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: liên kết hóa đơn với đơn hàng",
    subject="hóa đơn sinh từ đơn bán, đơn mua",
    stem="HuongDan_KeToan_lien_ket",
    cases=CASES,
    flows=FLOWS,
    notes=("Đơn mua không xóa được nên được để ở trạng thái Đã hủy.",),
)


@pytest_asyncio.fixture(loop_scope="module")
async def sale_ctx(data):
    async with orders.order_company(data):
        master = await am.resolve_master(data, SALE_ORDER, current=orders.ORDER_COMPANY)
        yield {**await orders.sale_context(data, master), "master": master}
        await am.close_dialogs(data.ui)
        await data.ui.discard_changes()
        await orders.clean_sale_orders(data)


@pytest_asyncio.fixture(loop_scope="module")
async def po_ctx(data):
    async with orders.order_company(data):
        vendor = (await am.resolve_master(data, PURCHASE, current=orders.ORDER_COMPANY))["partner"]
        yield await orders.purchase_context(data, vendor, PO_JOURNAL, orders.ORDER_COMPANY)
        await am.close_dialogs(data.ui)
        await data.ui.discard_changes()
        await orders.clean_purchase_orders(data)


async def test_invoice_from_sale_order_links_back(ui, data, sale_ctx, guide):
    await guide.step(ui, "Tạo đơn bán và hóa đơn", "Xác nhận đơn rồi bấm Tạo hoá đơn.")
    order = await orders.confirmed_sale_order(ui, data, sale_ctx)
    invoice_id = await orders.invoice_from_sale_order(ui, data, order["id"])
    await guide.shot(ui)

    await guide.step(ui, "Mở lại đơn bán từ hóa đơn", "Nút Đơn bán hàng trên hóa đơn mở đúng đơn.")
    await am.open_record(ui, DOC, invoice_id)
    # Hóa đơn nháp sinh từ đơn bán còn trống Ngày hóa đơn (bắt buộc): chưa điền thì nút liên kết không chạy.
    await am.type_in(ui, "invoice_date", date.today().strftime(am.DATE_FORMAT))
    await am.click_save(ui)
    button = ui.page.locator("button[name='action_view_source_sale_orders']")
    if not await button.first.is_visible():
        await ui.page.locator(".o_button_more").first.click()
    await button.first.click()
    await expect(ui.page).to_have_url(re.compile(r"model=sale\.order"), timeout=60000)
    await expect(ui.page).to_have_url(re.compile(rf"[#&]id={order['id']}\b"), timeout=60000)
    await expect(ui.page.locator(".o_form_view").first).to_contain_text(order["name"], timeout=60000)
    await guide.shot(ui)


async def test_bill_from_po_copies_vendor_reference(ui, data, po_ctx, guide):
    case = CASE_DATA["test_bill_from_po_copies_vendor_reference"]
    reference = data.token + case["suffix"]
    await guide.step(ui, "Tạo đơn mua có tham chiếu", "Tham chiếu nhà cung cấp gồm chữ và ký tự đặc biệt.")
    order = await orders.confirmed_purchase_order(ui, data, po_ctx, reference)
    await guide.shot(ui)

    await guide.step(ui, "Tạo hóa đơn từ đơn mua", "Không báo lỗi; tham chiếu được đẩy sang.")
    bill_id = await orders.bill_from_purchase_order(ui, data, order["id"])
    await ui.wait.for_all()
    await guide.shot(ui)
    blocked = ui.page.locator(am.MESSAGES).filter(has_text=case["forbidden_error"])
    await expect(blocked).to_have_count(0)
    bill = await am.read_move(data, bill_id, ["ref", "payment_reference", "invoice_origin"])
    print(f"  Hóa đơn từ đơn mua: {bill}")
    # Quan sát 2026-12-08: đích của tham chiếu nhà cung cấp là Tham chiếu thanh toán, không phải Số hóa đơn.
    assert bill["payment_reference"] == reference, f"Tham chiếu '{reference}' không được đẩy sang: {bill}"


async def test_bill_from_po_uses_po_journal(ui, data, po_ctx, guide):
    """QC 8434 TC35 (Chưa đạt): Mong đợi nhật ký hóa đơn bằng Bill Journal trên đơn mua.

    ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): đơn chọn sổ MXL nhưng hóa đơn sinh ra vẫn nằm ở sổ mua mặc định MDV.
    """
    await guide.step(ui, "Tạo đơn mua chọn nhật ký", "Chọn nhật ký khác sổ mặc định.")
    order = await orders.confirmed_purchase_order(ui, data, po_ctx, data.token)
    await guide.shot(ui)

    await guide.step(ui, "Tạo hóa đơn từ đơn mua", "Nhật ký hóa đơn phải trùng nhật ký của đơn.")
    bill_id = await orders.bill_from_purchase_order(ui, data, order["id"])
    await ui.wait.for_all()
    await guide.shot(ui)
    bill = await am.read_move(data, bill_id, ["journal_id"])
    assert bill["journal_id"][0] == po_ctx["journal_id"], (
        f"Đơn mua chọn '{po_ctx['journal']}' nhưng hóa đơn nằm ở '{bill['journal_id'][1]}'")


async def test_no_link_buttons_on_manual_invoice(ui, data, master, guide):
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master)
    await guide.step(ui, "Mở hóa đơn nhập tay", "Không có nút nào dẫn tới đơn hàng, phiếu kho.")
    await am.save_draft(ui, data)
    await expect(am.status_button(ui, "action_post").first).to_be_visible()
    for name in LINK_BUTTONS:
        await expect(ui.page.locator(f".o_form_view button[name='{name}']")).to_have_count(0)
    await guide.shot(ui)
