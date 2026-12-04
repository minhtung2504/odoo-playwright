"""Smoke E2E Mua hàng -> Kho (Odoo 17): RFQ, xác nhận/duyệt, mở phiếu nhận, nhận đủ hàng.

Run it directly to watch it:  python tests/mua_hang_kho/test_mua_hang_kho.py
Kết quả, ảnh và mã chứng từ nằm ở tests/mua_hang_kho/results/.

Không lập hóa đơn, không thanh toán, không gửi email. Sau test, fixture ``run_ref`` trả lại hàng
hoặc hủy đơn. Đơn đã nhận hàng không xóa được nên vẫn còn trong database: chỉ chạy trên DB test.

Nguồn kết quả mong đợi (docs/xb-knowledge/sources/docs/, bản nháp chưa BA duyệt):
- quy_trinh/mua_hang_rfq_den_thanh_toan.md, mục 3 bước 1a, 1c, 1d, 2; mục 9 điểm M2, M10.
[CE]    chuẩn Community 17: RFQ -> đơn mua -> phiếu nhận -> Done; receipt_status = full.
[XBOSS] riêng module Xboss/CC1: Billing Journal, phân bổ phân tích bắt buộc trên dòng.
[CẤU HÌNH] "to approve" phụ thuộc duyệt hai bước; "done" (đã khóa) phụ thuộc po_lock của công ty.
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import json
import re
from decimal import Decimal
from uuid import uuid4

import pytest

from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.po_completion import (
    _accept_dialogs,
    _click_status_button,
    _dialog_texts,
    _wait_state,
    open_record,
    receive_part,
)
from odoo_playwright.testing.support import open_menu

from ..mua_hang_rfq_den_thanh_toan.test_mua_hang_rfq_den_thanh_toan import pick_vendor
from ..po_from_vendor_invoice.test_create_po_from_vendor_invoice import (
    _add_line,
    _close_dropdowns,
    _fill_required_defaults,
    _open_new_rfq_form,
    _save_rfq,
)
from ..purchase_order.test_purchase_order import clean_test_orders, purchase_ctx  # noqa: F401

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: phòng mua hàng đặt hàng lưu kho, thủ kho nhận đủ số lượng.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Không tạo master data. Nhà cung cấp và sản phẩm lưu kho đã có sẵn, khai báo ở common.env:
# ODOO_TEST_VENDOR, ODOO_TEST_PRODUCT.

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# qty / price_unit      : số lượng đặt và đơn giá chưa thuế (đ)
# states_after_confirm  : trạng thái được chấp nhận sau khi xác nhận và duyệt
CASE_DATA = {
    # 2 x 50.000 = 100.000 đ; nhận đủ 2.
    "test_mua_hang_nhap_kho": {
        "qty": Decimal("2"), "price_unit": Decimal("50000"),
        "states_after_confirm": ("purchase", "done")},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_mua_hang_nhap_kho": (
        "Mua hàng và nhận đủ hàng vào kho",
        "Lập yêu cầu báo giá, xác nhận thành đơn mua, mở phiếu nhận liên kết và nhận đủ hàng."),
}
FLOWS = {
    "test_mua_hang_nhap_kho": [
        "Mở ứng dụng Mua hàng", "Tạo yêu cầu báo giá", "Lưu yêu cầu báo giá",
        "Xác nhận đơn mua", "Duyệt đơn mua", "Mở phiếu nhận hàng", "Xác nhận nhận hàng"],
}
# =====================================================================================
#                               HẾT PHẦN KHAI BÁO
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(900)]

GUIDE = GuideSpec(
    folder=GUIDE_DIR, title="Hướng dẫn nghiệp vụ Mua hàng và Nhập kho",
    subject="đơn mua hàng (purchase.order) và phiếu nhận hàng (stock.picking)",
    stem="HuongDan_MuaHang_Kho", cases=CASES, flows=FLOWS,
    notes=("Mã tham chiếu bắt đầu bằng 8888 là dữ liệu test.",))


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest.fixture
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


@pytest.fixture
async def run_ref(odoo_data):
    """Vendor Reference riêng của lần chạy; chỉ chứng từ mang mã này mới bị dọn."""
    ref = "8888" + str(uuid4().int)[:8]  # chỉ chữ số: CC1 chép mã này sang Bill Number
    yield ref
    await clean_test_orders(odoo_data, ref)


async def test_mua_hang_nhap_kho(async_odoo_ui, odoo_data, purchase_ctx, run_ref,  # noqa: F811
                                 results_dir, guide):
    ui, data, case = async_odoo_ui, odoo_data, CASE_DATA["test_mua_hang_nhap_kho"]
    qty, price, wanted = case["qty"], case["price_unit"], case["states_after_confirm"]

    await guide.step(ui, "Mở ứng dụng Mua hàng", "Từ màn hình chính chọn Purchase.")
    await open_menu(ui, "purchase")
    await guide.shot(ui)

    await guide.step(ui, "Tạo yêu cầu báo giá",
                     "Bấm New, chọn Vendor, ghi Vendor Reference, thêm sản phẩm, số lượng, đơn giá "
                     "và phân bổ phân tích.")
    await _open_new_rfq_form(ui, Path("mua_hang_kho"))
    await pick_vendor(ui, purchase_ctx["vendor"])
    await ui.fill_field("partner_ref", run_ref)
    await _add_line(ui, 1, purchase_ctx["product"], float(qty), float(price), None)
    await _close_dropdowns(ui)
    await _fill_required_defaults(
        ui, ".o_form_sheet .o_group .o_field_widget.o_required_modifier:not(.o_field_x2many)")
    await guide.shot(ui)

    await guide.step(ui, "Lưu yêu cầu báo giá", "Bấm biểu tượng lưu. Đơn ở trạng thái RFQ.")
    await _save_rfq(ui)
    await guide.shot(ui)
    orders = await data.records_after_save(
        "purchase.order", [("partner_ref", "=", run_ref)],
        ["name", "state", "partner_id", "order_line", "amount_untaxed"])
    assert len(orders) == 1, f"Cần đúng 1 đơn có mã {run_ref}, có {len(orders)}"
    order = orders[0]
    po_id, line_id = order["id"], order["order_line"][0]
    print(f"  Mã tham chiếu {run_ref}; RFQ {order['name']} (id {po_id})")
    assert order["state"] == "draft"
    assert order["partner_id"][0] == purchase_ctx["vendor_id"]
    assert len(order["order_line"]) == 1
    assert Decimal(str(order["amount_untaxed"])) == qty * price

    await guide.step(ui, "Xác nhận đơn mua", "Bấm Confirm Order.")
    await open_record(ui, "purchase.order", po_id)
    await _click_status_button(ui, "button_confirm", "xác nhận đơn")
    state = await _wait_state(ui, "purchase.order", po_id, "state", (*wanted, "to approve"))
    if state not in (*wanted, "to approve"):
        await _accept_dialogs(ui, "xác nhận đơn", allowed=(r"khác ngày|different date|ngày.*khác",))
        state = await _wait_state(ui, "purchase.order", po_id, "state", (*wanted, "to approve"))
    if state == "to approve":
        await guide.step(ui, "Duyệt đơn mua", "Người có quyền bấm Approve Order.")
        await open_record(ui, "purchase.order", po_id)
        await _click_status_button(ui, "button_approve", "duyệt đơn")
        state = await _wait_state(ui, "purchase.order", po_id, "state", wanted)
    await guide.shot(ui)
    # Kiểm tra 1: trạng thái đơn mua sau khi xác nhận và duyệt.
    assert state in wanted, f"Đơn {order['name']} ở {state!r}; hộp thoại: {await _dialog_texts(ui)}"

    await guide.step(ui, "Mở phiếu nhận hàng", "Trên đơn mua bấm Receipt để mở phiếu nhận liên kết.")
    pickings = await data.records_after_save(
        "stock.picking", [("purchase_id", "=", po_id), ("picking_type_code", "=", "incoming")],
        ["name", "state", "origin", "move_ids"])
    # Kiểm tra 2: đúng 1 phiếu nhận, liên kết đúng đơn và đúng sản phẩm, số lượng đặt.
    assert len(pickings) == 1, f"Cần đúng 1 phiếu nhận, có {[p['name'] for p in pickings]}"
    picking = pickings[0]
    assert order["name"] in (picking["origin"] or ""), f"Nguồn phiếu nhận là {picking['origin']!r}"
    moves = await data.call("stock.move", "read", [picking["move_ids"]],
                            fields=["product_id", "product_uom_qty", "purchase_line_id"])
    assert [(m["product_id"][0], Decimal(str(m["product_uom_qty"])), m["purchase_line_id"][0])
            for m in moves] == [(purchase_ctx["product_id"], qty, line_id)]
    await open_record(ui, "purchase.order", po_id)
    await ui.page.locator("button[name=action_view_picking]:visible").first.click()
    await ui.wait.for_all()
    await ui.page.locator("button[name=button_validate]:visible").first.wait_for()
    assert re.search(rf"[#&?]id={picking['id']}(\D|$)", ui.page.url), (
        f"Nút Receipt mở {ui.page.url}, không phải phiếu {picking['name']}")
    await guide.shot(ui)

    await guide.step(ui, "Xác nhận nhận hàng", "Kiểm tra Quantity bằng số thực nhận rồi bấm Validate.")
    await receive_part(ui, po_id, {line_id: float(qty)})
    await guide.shot(ui)
    # Kiểm tra 3: phiếu Done, số thực nhận đúng ở phiếu và ở dòng đơn mua, đơn đã nhận đủ.
    done = (await data.call("stock.picking", "read", [[picking["id"]]], fields=["state", "move_ids"]))[0]
    assert done["state"] == "done"
    received = await data.call("stock.move", "read", [done["move_ids"]], fields=["quantity", "state"])
    assert [(Decimal(str(m["quantity"])), m["state"]) for m in received] == [(qty, "done")]
    line = (await data.call("purchase.order.line", "read", [[line_id]], fields=["qty_received"]))[0]
    assert Decimal(str(line["qty_received"])) == qty
    final = (await data.call("purchase.order", "read", [[po_id]], fields=["state", "receipt_status"]))[0]
    assert final["receipt_status"] == "full"

    (results_dir / "ma_chung_tu.json").write_text(json.dumps({
        "ma_tham_chieu": run_ref, "don_mua": order["name"], "trang_thai_don": final["state"],
        "phieu_nhan": picking["name"], "trang_thai_phieu": done["state"],
        "so_luong_dat": str(qty), "so_luong_thuc_nhan": str(line["qty_received"]),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  KẾT QUẢ: đơn {order['name']} ({final['state']}), phiếu {picking['name']} (done), "
          f"nhận {line['qty_received']:g}/{qty}")
