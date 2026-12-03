"""Mua hàng từ RFQ đến thanh toán (Odoo 17 Xboss): RFQ, gửi, xác nhận, nhận hai đợt, bill, thanh toán.

Run it directly to watch it in Edge:
    python tests/mua_hang_rfq_den_thanh_toan/test_mua_hang_rfq_den_thanh_toan.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/mua_hang_rfq_den_thanh_toan/results/.

Các test chạy theo thứ tự trong file và dùng chung một đơn mua (biến FLOW). Test sau bỏ qua
(skip, có lý do) khi test trước nó chưa đạt, để báo cáo chỉ ra đúng chỗ hỏng đầu tiên.

Cả file dùng một trình duyệt và đăng nhập một lần (fixture ``ui`` cấp module), không đăng nhập
lại ở từng test. Case nào cần user khác thì tự mở context riêng và đăng nhập user đó.

Quy ước giả định: chỗ nào dựa vào mục M1 đến M15 của tài liệu "Quy trình mua hàng từ RFQ đến
đề nghị thanh toán" (chưa xác nhận trên giao diện thật) được ghi ``[Giả định Mx]`` trong chú
thích, trong marker ``@pytest.mark.assumption("Mx")`` và in ra khi chạy. Giả định sai thì test
phải đỏ hoặc bỏ qua có lý do, không bao giờ im lặng.

Mỗi lần chạy để lại trong database một đơn mua đã nhận hàng, có bill đã vào sổ và có thể đã
thanh toán. Chỉ chạy trên database test, không chạy trên production.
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

import os
import re
from datetime import date, datetime
from decimal import Decimal
from typing import Any

import pytest
import pytest_asyncio
from playwright.async_api import async_playwright

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import OdooConfig
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.master_data import (
    MasterDataError,
    PurchaseMasterData,
    resolve_purchase_master_data,
)
from odoo_playwright.testing.po_completion import (
    DIALOG,
    BillData,
    StepError,
    _accept_dialogs,
    _click_status_button,
    _dialog_texts,
    _settle,
    _wait_state,
    bill,
    open_record,
    pay,
    po_info,
    receive,
    receive_part,
    rpc,
)
from odoo_playwright.testing.support import open_menu
from odoo_playwright.ui_async import AsyncOdooUI

from ..po_from_vendor_invoice.test_create_po_from_vendor_invoice import (
    AUTOCOMPLETE_ITEM,
    _add_line,
    _close_dropdowns,
    _fill_required_defaults,
    _open_new_rfq_form,
    _save_rfq,
    _wait_dropdown_loaded,
)

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: phòng mua hàng lập yêu cầu báo giá gửi nhà cung cấp vật tư, xác nhận đơn, nhận
# hàng hai đợt, nhận hóa đơn của nhà cung cấp rồi thanh toán.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Bộ test KHÔNG tạo master data và KHÔNG viết cứng tên. Trước khi chạy, nó kết nối XML-RPC
# (src/odoo_playwright/testing/master_data.py) và lấy bản ghi có thật trong database:
#   - Nhà cung cấp (res.partner): ODOO_TEST_VENDOR trong common.env/.env; để trống thì lấy
#     NCC hay được dùng nhất trong các đơn mua đã xác nhận gần đây.
#   - Sản phẩm (product.product): ODOO_TEST_PRODUCT; để trống thì lấy sản phẩm mua gần đây.
#     Phải là hàng lưu kho, không biến thể, nhóm sản phẩm không có nhóm con, có đúng một thuế
#     mua loại % chưa gồm trong giá.
#   - Thuế suất: lấy từ thuế mua của chính sản phẩm đó, không giả định 10%.
# Bản ghi không đủ điều kiện thì MD-00 đỏ và nêu điều kiện còn thiếu; các bước sau bỏ qua.

# Số hóa đơn NCC: toàn chữ số và duy nhất theo giây, tránh lỗi "Bill Number must be a number"
# và trùng Bill Reference trong năm tài chính [Giả định M14].
BILL_REF = datetime.now().strftime("%y%m%d%H%M%S")
BILL_DATE = date.today()

# Đề nghị thanh toán (hr.expense.sheet) tạo tay vì M6 chưa rõ cách đưa bill vào đề nghị:
# đặt biến môi trường PAYMENT_REQUEST_ID=<id> để chạy nhánh DN-01..TT-02.
PAYMENT_REQUEST_ID = os.getenv("PAYMENT_REQUEST_ID", "").strip()

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# qty                 : số lượng đặt trên RFQ (đơn vị của sản phẩm)
# price_unit          : đơn giá chào, chưa gồm thuế (đ)
# qty_received        : số lượng nhận ở đợt này
# invalid_field       : ô Odoo phải tô đỏ khi lưu thiếu
# expected_error      : biểu thức chính quy khớp thông báo Odoo khi thao tác bị chặn
# state_after_*       : trạng thái kỹ thuật mong đợi sau hành động
# expected_*          : trạng thái/giá trị khác mong đợi
CASE_DATA = {
    # Kiểm tra NCC, sản phẩm và thuế (dò từ DB) trước khi lập chứng từ.
    "test_md_00_master_data_san_sang": {"product_type": "product"},
    # Lưu RFQ khi chưa chọn nhà cung cấp: Odoo tô đỏ ô Vendor và không tạo bản ghi.
    "test_rfq_03_khong_luu_duoc_rfq_thieu_ncc": {"invalid_field": "partner_id"},
    # RFQ một dòng: 100 x 90.000 = 9.000.000 đ; thuế 10% = 900.000 đ; tổng 9.900.000 đ
    # (với thuế suất khác, code tính lại từ thuế mua của sản phẩm).
    "test_rfq_01_lap_rfq_mot_dong": {
        "qty": Decimal("100"), "price_unit": Decimal("90000"), "state_after_save": "draft"},
    # Gửi RFQ qua email: RFQ chuyển sang "RFQ Sent" [Giả định M1].
    "test_rfq_02_gui_rfq": {"state_after_send": "sent"},
    # Confirm Order: tới "to approve" hoặc thẳng "purchase"/"done" [Giả định M2].
    "test_xn_01_xac_nhan_don": {"state_after_confirm": ("to approve", "purchase", "done")},
    # Approve Order chỉ khi đơn đang chờ duyệt [Giả định M3].
    "test_xn_02_phe_duyet_don": {"state_after_approve": ("purchase", "done")},
    # Đơn đã xác nhận có đúng 1 phiếu nhập mở, nhu cầu bằng số lượng đặt [Giả định M10].
    "test_nh_01_duyet_don_sinh_phieu_nhap": {"expected_open_receipts": 1},
    # Nhận đợt 1: 60/100; phần còn lại 40 sinh phiếu chờ (backorder) [Giả định M7].
    "test_nh_02_nhan_dot_1": {"qty_received": Decimal("60"), "expected_receipt_status": "partial"},
    # Đơn đã nhận một phần không hủy được [Giả định M8].
    "test_loi_01_khong_huy_don_da_nhan_hang": {
        "expected_error": r"receptions have already been done|đã (được )?(nhận|hoàn tất)"},
    # Nhận nốt 40: đơn "đã nhận hết".
    "test_nh_03_nhan_dot_2": {"expected_receipt_status": "full"},
    # Bill từ phiếu nhập, vào sổ; số tiền bằng tổng đơn [Giả định M4, M14].
    "test_hd_01_tao_bill_tu_phieu_nhap_va_vao_so": {
        "state_after_post": "posted", "expected_payment_state": "not_paid"},
    # Đơn đã có bill đã vào sổ không hủy được [Giả định M8].
    "test_loi_02_khong_huy_don_da_co_bill": {
        "expected_error": r"must first cancel the related vendor bills|hủy.*(hóa đơn|bill)"},
    # Register Payment đủ số tiền trên bill [Giả định M12].
    "test_tt_01_thanh_toan_truc_tiep_tu_bill": {"expected_payment_state": ("paid", "in_payment")},
    # Đề nghị thanh toán (hr.expense.sheet): trình, duyệt, vào sổ, thanh toán [Giả định M6, M12].
    "test_dn_01_trinh_de_nghi": {"state_before": "draft", "state_after_submit": ("submit",)},
    "test_dn_02_duyet_de_nghi": {"state_after_approve": ("approve",)},
    "test_dn_03_vao_so_de_nghi": {"state_after_post": ("post",)},
    "test_tt_02_thanh_toan_tu_de_nghi": {"expected_payment_state": ("paid", "in_payment", "partial")},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
_RFQ = CASE_DATA["test_rfq_01_lap_rfq_mot_dong"]
_DOT1 = CASE_DATA["test_nh_02_nhan_dot_1"]["qty_received"]
CASES = {
    "test_md_00_master_data_san_sang": (
        "Kiểm tra master data",
        "Nhà cung cấp và sản phẩm dùng cho cả luồng có thật trong database, sản phẩm là hàng lưu "
        "kho và có đúng một thuế mua chưa gồm trong giá."),
    "test_rfq_03_khong_luu_duoc_rfq_thieu_ncc": (
        "Bắt buộc chọn nhà cung cấp",
        "Không lưu được yêu cầu báo giá khi chưa chọn nhà cung cấp."),
    "test_rfq_01_lap_rfq_mot_dong": (
        "Lập yêu cầu báo giá (RFQ)",
        f"Lập RFQ một dòng {_RFQ['qty']:,.0f} x {_RFQ['price_unit']:,.0f} đ cho nhà cung cấp. "
        "Thuế lấy mặc định từ sản phẩm; tiền hàng, tiền thuế và tổng tiền phải khớp."),
    "test_rfq_02_gui_rfq": (
        "Gửi RFQ cho nhà cung cấp",
        "Gửi RFQ qua email; RFQ chuyển sang trạng thái \"RFQ Sent\"."),
    "test_xn_01_xac_nhan_don": (
        "Xác nhận đơn mua",
        "Bấm \"Confirm Order\". Tùy cấu hình duyệt, đơn chờ duyệt hoặc thành đơn mua ngay."),
    "test_xn_02_phe_duyet_don": (
        "Duyệt đơn mua",
        "Người có quyền bấm \"Approve Order\" khi đơn đang chờ duyệt."),
    "test_nh_01_duyet_don_sinh_phieu_nhap": (
        "Phiếu nhập kho được sinh ra",
        "Đơn mua đã xác nhận sinh đúng một phiếu nhập kho với số lượng bằng số lượng đặt."),
    "test_nh_02_nhan_dot_1": (
        "Nhận hàng đợt 1",
        f"Nhận {_DOT1:,.0f}/{_RFQ['qty']:,.0f}; phần còn lại thành phiếu nhập chờ (backorder)."),
    "test_loi_01_khong_huy_don_da_nhan_hang": (
        "Không hủy được đơn đã nhận hàng",
        "Đơn đã nhận một phần thì bấm \"Cancel\" bị Odoo từ chối, đơn giữ nguyên trạng thái."),
    "test_nh_03_nhan_dot_2": (
        "Nhận hàng đợt 2",
        "Nhận nốt phần còn lại; đơn mua chuyển sang đã nhận đủ hàng."),
    "test_hd_01_tao_bill_tu_phieu_nhap_va_vao_so": (
        "Tạo và vào sổ hóa đơn nhà cung cấp",
        "Tạo bill từ phiếu nhập, điền số hóa đơn và ngày hóa đơn rồi vào sổ. Bill gắn với đơn mua "
        "và có số tiền bằng tổng đơn."),
    "test_loi_02_khong_huy_don_da_co_bill": (
        "Không hủy được đơn đã có hóa đơn",
        "Đơn mua đã có bill vào sổ thì không hủy được."),
    "test_tt_01_thanh_toan_truc_tiep_tu_bill": (
        "Thanh toán hóa đơn",
        "Bấm \"Register Payment\" trên bill, trả đủ số tiền; bill chuyển sang đã thanh toán."),
    "test_dn_01_trinh_de_nghi": (
        "Trình đề nghị thanh toán",
        "Đề nghị thanh toán cho bill được trình duyệt; số tiền bằng tổng bill."),
    "test_dn_02_duyet_de_nghi": (
        "Duyệt đề nghị thanh toán",
        "Người duyệt chấp thuận đề nghị thanh toán."),
    "test_dn_03_vao_so_de_nghi": (
        "Vào sổ đề nghị thanh toán",
        "Kế toán vào sổ đề nghị đã duyệt."),
    "test_tt_02_thanh_toan_tu_de_nghi": (
        "Thanh toán từ đề nghị",
        "Thanh toán đề nghị đã vào sổ; bill liên quan chuyển sang đã thanh toán."),
}

# The steps each test walks, in order, so the browser panel can show what runs next as well
# as what runs now. A step a run legitimately passes over is crossed out rather than missing,
# and a title that is not declared here still shows up, with a warning, instead of breaking
# the panel.
CREATE_STEPS = ["Mở ứng dụng Mua hàng", "Tạo yêu cầu báo giá", "Thêm sản phẩm vào RFQ", "Lưu RFQ"]

FLOWS = {
    "test_md_00_master_data_san_sang": ["Kiểm tra nhà cung cấp và sản phẩm"],
    "test_rfq_03_khong_luu_duoc_rfq_thieu_ncc": [
        "Mở ứng dụng Mua hàng", "Lưu khi chưa chọn nhà cung cấp"],
    "test_rfq_01_lap_rfq_mot_dong": [*CREATE_STEPS],
    "test_rfq_02_gui_rfq": ["Mở hộp soạn email gửi RFQ", "Gửi email"],
    "test_xn_01_xac_nhan_don": ["Xác nhận đơn mua"],
    "test_xn_02_phe_duyet_don": ["Duyệt đơn mua"],
    "test_nh_01_duyet_don_sinh_phieu_nhap": ["Mở phiếu nhập kho"],
    "test_nh_02_nhan_dot_1": ["Nhận hàng đợt 1"],
    "test_loi_01_khong_huy_don_da_nhan_hang": ["Thử hủy đơn đã nhận hàng"],
    "test_nh_03_nhan_dot_2": ["Nhận hàng đợt 2"],
    "test_hd_01_tao_bill_tu_phieu_nhap_va_vao_so": ["Tạo và vào sổ hóa đơn nhà cung cấp"],
    "test_loi_02_khong_huy_don_da_co_bill": ["Thử hủy đơn đã có hóa đơn"],
    "test_tt_01_thanh_toan_truc_tiep_tu_bill": ["Thanh toán hóa đơn"],
    "test_dn_01_trinh_de_nghi": ["Trình đề nghị thanh toán"],
    "test_dn_02_duyet_de_nghi": ["Duyệt đề nghị thanh toán"],
    "test_dn_03_vao_so_de_nghi": ["Vào sổ đề nghị thanh toán"],
    "test_tt_02_thanh_toan_tu_de_nghi": ["Thanh toán đề nghị"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]
# Mọi test và fixture async của file chạy trên cùng một event loop, để dùng chung một trình duyệt
# (Playwright gắn với loop đã mở nó).
pytestmark.append(pytest.mark.asyncio(loop_scope="module"))

QTY_ORDER = _RFQ["qty"]
UNIT_PRICE = _RFQ["price_unit"]
QTY_FIRST_RECEIPT = _DOT1
QTY_REST = QTY_ORDER - QTY_FIRST_RECEIPT
UNTAXED = QTY_ORDER * UNIT_PRICE

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Mua hàng: từ yêu cầu báo giá đến thanh toán",
    subject="đơn mua hàng (purchase.order), phiếu nhập kho (stock.picking) và hóa đơn nhà cung "
            "cấp (account.move)",
    stem="HuongDan_MuaHang_RFQ_den_thanh_toan",
    cases=CASES,
    flows=FLOWS,
    # Ghi chú về nhà cung cấp/sản phẩm thật được thêm khi fixture `master` dò xong.
    notes=(),
)

# Dữ liệu dùng chung giữa các test của chuỗi (po_id, line_id, bill_id, ...).
FLOW: dict[str, Any] = {}


def totals(tax_rate: float) -> tuple[Decimal, Decimal]:
    """(tiền thuế, tổng sau thuế) theo thuế suất của sản phẩm."""
    tax = (UNTAXED * Decimal(str(tax_rate)) / 100).quantize(Decimal("1"))
    return tax, UNTAXED + tax


@pytest.fixture(scope="session")
def master() -> PurchaseMasterData:
    """Nhà cung cấp và sản phẩm có thật trong DB test, dò qua XML-RPC một lần cho cả phiên."""
    try:
        found = resolve_purchase_master_data()
    except MasterDataError as exc:
        pytest.fail(f"Không chuẩn bị được master data: {exc}", pytrace=False)
    source = ("khai báo trong ODOO_TEST_VENDOR/ODOO_TEST_PRODUCT" if found.pinned
              else "bộ test tự chọn trong dữ liệu mua hàng gần đây")
    GUIDE.notes = (
        f"Dữ liệu dùng để chụp là bản ghi có thật trong database ({source}): nhà cung cấp "
        f"\"{found.vendor_name}\", sản phẩm \"{found.product_name}\" (thuế mua "
        f"{found.tax_rate:g}%). Bộ test không tạo master data; mỗi lần chạy để lại một đơn mua "
        "thật trong database test.",
    )
    return found


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(browser_type_launch_args, browser_context_args, odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file.

    Có trình duyệt dùng chung đã đăng nhập (scripts, .auth/browser-session.json) thì nối vào nó
    và không đăng nhập; không thì mở Chromium và đăng nhập bằng ODOO_USER một lần.
    """
    config = OdooConfig.require_live()
    endpoint = active_browser_endpoint(config)
    async with async_playwright() as playwright:
        if endpoint:
            browser = await playwright.chromium.connect_over_cdp(
                endpoint, slow_mo=odoo_settings.shared_slow_mo)
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else await context.new_page()
        else:
            browser = await playwright.chromium.launch(**browser_type_launch_args)
            args = dict(browser_context_args)
            state = configured_storage_state(config)
            if state:
                args["storage_state"] = state
            context = await browser.new_context(**args)
            page = await context.new_page()
        context.set_default_timeout(odoo_settings.timeout_ms)
        await page.bring_to_front()
        ui = AsyncOdooUI(page, base_url=config.base_url, version=config.version)
        try:
            if not endpoint:
                await ui.login(config.username, config.password, config.database)
            response = await page.request.post(
                ui.url("/web/session/get_session_info"),
                data={"jsonrpc": "2.0", "method": "call", "params": {}})
            verify_identity((await response.json()).get("result", {}), config)
            yield ui
        finally:
            if not endpoint:
                await browser.close()


@pytest_asyncio.fixture(loop_scope="module")
async def ui(session_ui, request):
    """Phiên đăng nhập chung; ảnh lỗi ghi vào results/<test>/ như fixture của plugin."""
    session_ui.results_dir = artifact_dir(request, create=False)
    yield session_ui
    page = session_ui.page
    if page.is_closed():
        return
    if failed(request):
        folder = artifact_dir(request)
        await page.screenshot(path=str(folder / "page-0.png"),
                              mask=[page.locator("input[type=password]")])
    # Test lỗi có thể để lại hộp thoại hoặc form đang sửa dở: dọn để test sau bắt đầu sạch.
    try:
        for _ in range(3):
            if not await page.locator(DIALOG).count():
                break
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(300)
        await session_ui.discard_changes()
    except Exception as error:
        print("  (không dọn được màn hình sau test: " + str(error)[:120] + ")")


@pytest_asyncio.fixture(loop_scope="module")
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


# --------------------------------------------------------------------------
# Hỗ trợ
# --------------------------------------------------------------------------
def need(case: str, *keys: str) -> None:
    """Bỏ qua (có lý do) nếu test phụ thuộc chưa đạt."""
    missing = [k for k in keys if k not in FLOW]
    if missing:
        pytest.skip(f"Phụ thuộc {case} chưa đạt hoặc chưa chạy (thiếu {missing})")


def assumption(code: str, text: str) -> None:
    """In giả định ra log để người đọc báo cáo biết kết quả này dựa trên mục M nào."""
    print(f"  [Giả định {code}] {text}")


def norm(text: str) -> str:
    """Chuẩn hóa tên NCC: bỏ hậu tố '‒ mã số thuế' mà dropdown Odoo hiển thị."""
    text = re.sub(r"\s+[‒–—-]\s*[\d-]+\s*$", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


async def read_po(ui: AsyncOdooUI, po_id: int) -> dict:
    return (
        await rpc(
            ui, "purchase.order", "read", [[po_id]],
            fields=["name", "state", "partner_id", "order_line", "picking_ids", "invoice_ids",
                    "receipt_status", "invoice_status", "amount_untaxed", "amount_tax",
                    "amount_total"],
        )
    )[0]


async def read_line(ui: AsyncOdooUI, line_id: int) -> dict:
    return (
        await rpc(ui, "purchase.order.line", "read", [[line_id]],
                  fields=["product_qty", "qty_received", "qty_invoiced", "price_unit"])
    )[0]


async def incoming_pickings(ui: AsyncOdooUI, po_id: int) -> list[dict]:
    info = await po_info(ui, po_id)
    if not info["picking_ids"]:
        return []
    rows = await rpc(ui, "stock.picking", "read", [info["picking_ids"]],
                     fields=["name", "state", "picking_type_code", "move_ids"])
    return [r for r in rows if r["picking_type_code"] == "incoming"]


async def demand_of(ui: AsyncOdooUI, picking: dict) -> float:
    moves = await rpc(ui, "stock.move", "read", [picking["move_ids"]], fields=["product_uom_qty"])
    return sum(m["product_uom_qty"] for m in moves)


async def pick_vendor(ui: AsyncOdooUI, name: str) -> None:
    """Chọn NCC có tên đúng từng chữ; không lấy 'kết quả đầu tiên'."""
    # get_field trả về widget (div); ô gõ được là thẻ input bên trong, như fill_many2one làm.
    vendor_input = ui.get_field("partner_id").locator("xpath=self::input | .//input").first
    await vendor_input.click()
    await vendor_input.fill(name)
    items = ui.page.locator(AUTOCOMPLETE_ITEM)
    await items.first.wait_for(state="visible", timeout=10000)
    await _wait_dropdown_loaded(ui.page)
    # Bấm vào ô thì Odoo hiện danh sách chưa lọc; chờ kết quả tìm theo tên đã gõ (tối đa 10 s).
    for _ in range(20):
        offered = [" ".join(t.split()) for t in await items.all_inner_texts()]
        exact = [i for i, t in enumerate(offered) if norm(t) == norm(name)]
        if exact:
            break
        await ui.page.wait_for_timeout(500)
    assert exact, f"NCC {name!r} không có trong Odoo (đúng tên). Dropdown gợi ý: {offered}"
    await items.nth(exact[0]).click()
    await ui.wait.for_all()


async def try_cancel_expect_block(ui: AsyncOdooUI, guide, po_id: int, pattern: str,
                                  case: str) -> None:
    """Bấm Cancel trên đơn và kiểm tra Odoo chặn bằng đúng thông báo; đơn không đổi trạng thái."""
    before = (await read_po(ui, po_id))["state"]
    await open_record(ui, "purchase.order", po_id)
    cancel = ui.page.locator(".o_statusbar_buttons button[name='button_cancel']").locator(
        "visible=true"
    )
    if await cancel.count() == 0:
        assumption("M8", "điều kiện hiện nút Cancel trong nguồn mâu thuẫn")
        pytest.skip(f"Chặn {case}: nút Cancel không hiện ở trạng thái {before!r} (M8). "
                    "Cập nhật case cho khớp màn hình thật rồi chạy lại.")
    await cancel.first.click()
    dialog = ui.page.locator(DIALOG).last
    await dialog.wait_for(state="visible", timeout=15000)
    await guide.shot(ui)
    text = " ".join((await dialog.inner_text()).split())
    print(f"  {case}: Odoo trả lời: {text[:300]}")
    assert re.search(pattern, text, re.IGNORECASE), (
        f"{case}: thông báo không giống nguồn. Mong đợi khớp {pattern!r}, thực tế: {text[:400]}"
    )
    # Đóng hộp thoại lỗi rồi kiểm tra đơn không đổi.
    await dialog.locator(".modal-footer button, .modal-header .btn-close").first.click()
    await _settle(ui)
    assert (await read_po(ui, po_id))["state"] == before, f"{case}: đơn đổi trạng thái dù bị chặn"


async def open_rfq_list(ui: AsyncOdooUI) -> None:
    """Ứng dụng Mua hàng mở sẵn danh sách yêu cầu báo giá (menus/purchase.json)."""
    await open_menu(ui, "purchase")


# --------------------------------------------------------------------------
# MD-00: master data sẵn sàng
# --------------------------------------------------------------------------
@pytest.mark.case("MD-00")
async def test_md_00_master_data_san_sang(ui, master, guide) -> None:
    case = CASE_DATA["test_md_00_master_data_san_sang"]
    await guide.step(ui, "Kiểm tra nhà cung cấp và sản phẩm",
                     "Nhà cung cấp, sản phẩm và thuế mua được lấy từ database trước khi lập chứng "
                     "từ.", document=False)
    print(f"  MD-00: NCC = {master.vendor_name!r} (id {master.vendor_id}), "
          f"SP = {master.product_name!r} (id {master.product_id}), thuế mua {master.tax_rate:g}%")
    thieu: list[str] = []
    vendors = await rpc(ui, "res.partner", "search_read",
                        [[["name", "=", master.vendor_name]]], fields=["id"])
    if len(vendors) != 1:
        thieu.append(f"NCC {master.vendor_name!r}: tìm thấy {len(vendors)} bản ghi, cần đúng 1")
    products = await rpc(ui, "product.product", "search_read",
                         [[["name", "=", master.product_name]]],
                         fields=["id", "type", "supplier_taxes_id"])
    if len(products) != 1:
        thieu.append(f"SP {master.product_name!r}: tìm thấy {len(products)} bản ghi, cần đúng 1")
    else:
        product = products[0]
        if product["type"] != case["product_type"]:
            thieu.append(f"SP phải là hàng lưu kho (type={case['product_type']!r}), "
                         f"hiện là {product['type']!r}")
        taxes = await rpc(ui, "account.tax", "read", [product["supplier_taxes_id"]],
                          fields=["amount", "price_include"]) if product["supplier_taxes_id"] else []
        if [(t["amount"], t["price_include"]) for t in taxes] != [(master.tax_rate, False)]:
            thieu.append(f"SP phải có đúng một thuế mua {master.tax_rate:g}% chưa gồm trong giá "
                         f"(qua phiên giao diện), hiện: {taxes}")
    assert not thieu, "Master data không đạt:\n  " + "\n  ".join(thieu)
    FLOW.update(master_ok=True, vendor_name=master.vendor_name,
                product_name=master.product_name, tax_rate=master.tax_rate)


# --------------------------------------------------------------------------
# RFQ: lập, lưu lỗi, gửi
# --------------------------------------------------------------------------
@pytest.mark.case("RFQ-03")
async def test_rfq_03_khong_luu_duoc_rfq_thieu_ncc(ui, guide) -> None:
    """RFQ-03: không cần master data."""
    case = CASE_DATA["test_rfq_03_khong_luu_duoc_rfq_thieu_ncc"]
    await guide.step(ui, "Mở ứng dụng Mua hàng",
                     "Từ màn hình chính chọn ứng dụng \"Purchase\". Danh sách mặc định là các yêu "
                     "cầu báo giá (Requests for Quotation).", document=False)
    await open_rfq_list(ui)
    await guide.step(ui, "Lưu khi chưa chọn nhà cung cấp",
                     "Bấm \"New\" rồi lưu ngay. Odoo tô đỏ ô \"Vendor\" và không tạo yêu cầu báo "
                     "giá.")
    await _open_new_rfq_form(ui, Path("rfq_03_thieu_ncc"))
    save = ui.page.locator(".o_form_button_save").locator("visible=true").first
    await save.wait_for(state="visible", timeout=10000)
    await save.click()
    await ui.wait.for_all()
    invalid = ui.page.locator(
        f".o_form_view .o_field_widget[name='{case['invalid_field']}'].o_field_invalid")
    assert await invalid.count() == 1, "Odoo không đánh dấu ô Vendor là không hợp lệ"
    assert not re.search(r"[#&?]id=\d+", ui.page.url), f"RFQ thiếu NCC vẫn được lưu: {ui.page.url}"
    await guide.shot(ui)


@pytest.mark.case("RFQ-01")
async def test_rfq_01_lap_rfq_mot_dong(ui, guide) -> None:
    case = CASE_DATA["test_rfq_01_lap_rfq_mot_dong"]
    need("MD-00", "master_ok")
    vendor_name = FLOW["vendor_name"]
    tong_thue, tong_sau_thue = totals(FLOW["tax_rate"])
    await guide.step(ui, "Mở ứng dụng Mua hàng",
                     "Từ màn hình chính chọn ứng dụng \"Purchase\". Danh sách mặc định là các yêu "
                     "cầu báo giá (Requests for Quotation).")
    await open_rfq_list(ui)
    await guide.shot(ui)
    await guide.step(ui, "Tạo yêu cầu báo giá",
                     "Bấm \"New\". Ở ô \"Vendor\" gõ tên rồi chọn đúng nhà cung cấp trong danh "
                     "sách gợi ý.")
    await _open_new_rfq_form(ui, Path("rfq_01"))
    await pick_vendor(ui, vendor_name)
    await guide.shot(ui)
    await guide.step(ui, "Thêm sản phẩm vào RFQ",
                     "Ở tab \"Products\" bấm \"Add a product\", chọn sản phẩm, nhập \"Quantity\" "
                     "và \"Unit Price\". Thuế mua mặc định của sản phẩm tự điền vào cột \"Taxes\".")
    await _add_line(ui, 1, FLOW["product_name"], float(case["qty"]), float(case["price_unit"]), None)
    await _close_dropdowns(ui)
    await _fill_required_defaults(
        ui, ".o_form_sheet .o_group .o_field_widget.o_required_modifier:not(.o_field_x2many)"
    )
    await guide.shot(ui)
    await guide.step(ui, "Lưu RFQ",
                     "Bấm biểu tượng lưu (đám mây) cạnh tên chứng từ. RFQ ở trạng thái \"RFQ\".")
    await _save_rfq(ui)
    await guide.shot(ui)

    po_id = int(re.search(r"[#&?]id=(\d+)", ui.page.url).group(1))
    po = await read_po(ui, po_id)
    assert po["state"] == case["state_after_save"], f"RFQ mới ở {po['state']!r}"
    assert po["partner_id"][1].strip().startswith(vendor_name), po["partner_id"]
    assert len(po["order_line"]) == 1
    line = await read_line(ui, po["order_line"][0])
    assert Decimal(str(line["product_qty"])) == case["qty"]
    assert Decimal(str(line["price_unit"])) == case["price_unit"]
    assert po["amount_untaxed"] == pytest.approx(float(UNTAXED), abs=1)
    assert po["amount_tax"] == pytest.approx(float(tong_thue), abs=1)
    assert po["amount_total"] == pytest.approx(float(tong_sau_thue), abs=1)
    FLOW.update(po_id=po_id, line_id=po["order_line"][0], po_name=po["name"])
    print(f"  RFQ-01: {po['name']} (id {po_id}), tổng {po['amount_total']:,.0f}")


@pytest.mark.case("RFQ-02")
@pytest.mark.assumption("M1")
async def test_rfq_02_gui_rfq(ui, guide) -> None:
    case = CASE_DATA["test_rfq_02_gui_rfq"]
    need("RFQ-01", "po_id")
    assumption("M1", "nút Send by Email (name=action_rfq_send) hiện ở trạng thái RFQ")
    po_id = FLOW["po_id"]
    await guide.step(ui, "Mở hộp soạn email gửi RFQ",
                     "Mở RFQ vừa lưu, bấm \"Send by Email\". Odoo mở hộp soạn thư kèm file RFQ.")
    await open_record(ui, "purchase.order", po_id)
    await _click_status_button(ui, "action_rfq_send", "gửi RFQ")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=30000)
    await guide.shot(ui)
    await guide.step(ui, "Gửi email",
                     "Kiểm tra người nhận rồi bấm \"Send\". RFQ chuyển sang \"RFQ Sent\".")
    send = wizard.locator("button[name='action_send_mail']")
    assert await send.count() > 0, (
        "Hộp thư soạn không có nút Send (action_send_mail). Nút có: "
        f"{await wizard.locator('button').all_inner_texts()}"
    )
    await send.first.click()
    # _wait_state dừng khi còn hộp thoại: chờ hộp soạn thư đóng hẳn trước khi đọc trạng thái.
    await wizard.wait_for(state="hidden", timeout=60000)
    wanted = case["state_after_send"]
    state = await _wait_state(ui, "purchase.order", po_id, "state", (wanted,), timeout_s=60)
    await guide.shot(ui)
    assert state == wanted, f"Sau Send by Email, trạng thái là {state!r}, mong đợi {wanted!r}"


# --------------------------------------------------------------------------
# XN: xác nhận và duyệt
# --------------------------------------------------------------------------
@pytest.mark.case("XN-01")
@pytest.mark.assumption("M2")
async def test_xn_01_xac_nhan_don(ui, guide) -> None:
    case = CASE_DATA["test_xn_01_xac_nhan_don"]
    need("RFQ-02", "po_id")
    assumption("M2", "nguồn mâu thuẫn: Confirm đi tới To Approve hay thẳng Đơn mua hàng")
    po_id = FLOW["po_id"]
    await guide.step(ui, "Xác nhận đơn mua",
                     "Bấm \"Confirm Order\". Nếu Odoo hỏi xác nhận ngày, bấm đồng ý. Đơn chuyển "
                     "sang \"To Approve\" hoặc \"Purchase Order\" tùy cấu hình duyệt.")
    await open_record(ui, "purchase.order", po_id)
    await _click_status_button(ui, "button_confirm", "xác nhận đơn")
    wanted = case["state_after_confirm"]
    state = await _wait_state(ui, "purchase.order", po_id, "state", wanted)
    if state not in wanted:  # có thể có hộp thoại cảnh báo ngày
        await _accept_dialogs(ui, "xác nhận đơn", allowed=(r"khác ngày|different date|ngày.*khác",))
        state = await _wait_state(ui, "purchase.order", po_id, "state", wanted)
    await guide.shot(ui)
    assert state in wanted, f"Sau Confirm Order trạng thái là {state!r} (dialog: {await _dialog_texts(ui)})"
    FLOW["state_after_confirm"] = state
    print(f"  XN-01: sau Confirm Order trạng thái = {state!r}  <-- ghi vào kết quả M2")


@pytest.mark.case("XN-02")
@pytest.mark.assumption("M3")
async def test_xn_02_phe_duyet_don(ui, guide) -> None:
    case = CASE_DATA["test_xn_02_phe_duyet_don"]
    need("XN-01", "state_after_confirm")
    po_id = FLOW["po_id"]
    if FLOW["state_after_confirm"] != "to approve":
        assumption("M2", "đơn đã bỏ qua bước duyệt")
        pytest.skip(f"Đơn ở {FLOW['state_after_confirm']!r} sau Confirm: không cần duyệt (M2)")
    assumption("M3", "tài khoản đăng nhập có quyền bấm Approve Order")
    await guide.step(ui, "Duyệt đơn mua",
                     "Người có quyền duyệt mở đơn đang \"To Approve\" và bấm \"Approve Order\".")
    await open_record(ui, "purchase.order", po_id)
    await _click_status_button(ui, "button_approve", "duyệt đơn")
    wanted = case["state_after_approve"]
    state = await _wait_state(ui, "purchase.order", po_id, "state", wanted)
    await guide.shot(ui)
    assert state in wanted, f"Sau Approve Order trạng thái là {state!r}"
    FLOW["state_after_confirm"] = state


# --------------------------------------------------------------------------
# NH: nhận hàng hai đợt
# --------------------------------------------------------------------------
@pytest.mark.case("NH-01")
@pytest.mark.assumption("M10")
async def test_nh_01_duyet_don_sinh_phieu_nhap(ui, guide) -> None:
    case = CASE_DATA["test_nh_01_duyet_don_sinh_phieu_nhap"]
    need("XN-01", "po_id")
    po_id = FLOW["po_id"]
    state = (await read_po(ui, po_id))["state"]
    assert state in ("purchase", "done"), f"Đơn chưa được xác nhận/duyệt, trạng thái {state!r}"
    assumption("M10", "trạng thái của phiếu nhập mới sinh (draft/confirmed/assigned)")
    pickings = [p for p in await incoming_pickings(ui, po_id) if p["state"] not in ("done", "cancel")]
    assert len(pickings) == case["expected_open_receipts"], (
        f"Mong đợi {case['expected_open_receipts']} phiếu nhập mở, "
        f"có {[(p['name'], p['state']) for p in pickings]}")
    await guide.step(ui, "Mở phiếu nhập kho",
                     "Trên đơn mua bấm nút \"Receipt\" ở góc phải để mở phiếu nhập kho. Cột "
                     "\"Demand\" bằng số lượng đặt.")
    await open_record(ui, "stock.picking", pickings[0]["id"])
    await guide.shot(ui)
    assert await demand_of(ui, pickings[0]) == float(QTY_ORDER)
    print(f"  NH-01: phiếu {pickings[0]['name']} trạng thái {pickings[0]['state']!r}")
    FLOW["picking_ready"] = True


@pytest.mark.case("NH-02")
@pytest.mark.assumption("M7")
async def test_nh_02_nhan_dot_1(ui, guide) -> None:
    case = CASE_DATA["test_nh_02_nhan_dot_1"]
    need("NH-01", "picking_ready")
    po_id, line_id = FLOW["po_id"], FLOW["line_id"]
    assumption("M7", "phần còn lại sinh phiếu mới (backorder) khi Validate")
    await guide.step(ui, "Nhận hàng đợt 1",
                     "Trên phiếu nhập, nhập số lượng thực nhận ở cột \"Quantity\" rồi bấm "
                     "\"Validate\". Odoo hỏi \"Create Backorder?\": bấm \"Create Backorder\" để "
                     "phần còn lại thành phiếu nhập chờ.")
    name = await receive_part(ui, po_id, {line_id: float(case["qty_received"])})
    await guide.shot(ui)
    po = await read_po(ui, po_id)
    line = await read_line(ui, line_id)
    assert Decimal(str(line["qty_received"])) == case["qty_received"], line
    assert po["receipt_status"] == case["expected_receipt_status"], (
        f"receipt_status {po['receipt_status']!r}, mong đợi {case['expected_receipt_status']!r}")
    rest = [p for p in await incoming_pickings(ui, po_id) if p["state"] not in ("done", "cancel")]
    assert len(rest) == 1, (
        f"M7: sau khi nhận thiếu, mong đợi 1 phiếu còn lại, có {[(p['name'], p['state']) for p in rest]}"
    )
    assert await demand_of(ui, rest[0]) == float(QTY_REST)
    FLOW["receipt_1"] = name
    FLOW["partial_done"] = True


@pytest.mark.case("LOI-01")
@pytest.mark.assumption("M8")
async def test_loi_01_khong_huy_don_da_nhan_hang(ui, guide) -> None:
    case = CASE_DATA["test_loi_01_khong_huy_don_da_nhan_hang"]
    need("NH-02", "partial_done")
    await guide.step(ui, "Thử hủy đơn đã nhận hàng",
                     "Mở đơn mua đã nhận một phần và bấm \"Cancel\". Odoo báo không hủy được vì "
                     "đã có phiếu nhập hoàn tất; đơn giữ nguyên trạng thái.")
    await try_cancel_expect_block(ui, guide, FLOW["po_id"], case["expected_error"], "LOI-01")


@pytest.mark.case("NH-03")
async def test_nh_03_nhan_dot_2(ui, guide) -> None:
    case = CASE_DATA["test_nh_03_nhan_dot_2"]
    need("NH-02", "partial_done")
    po_id, line_id = FLOW["po_id"], FLOW["line_id"]
    await guide.step(ui, "Nhận hàng đợt 2",
                     "Mở phiếu nhập chờ (backorder), kiểm tra số lượng còn lại rồi bấm "
                     "\"Validate\". Đơn mua chuyển sang đã nhận đủ hàng.")
    await receive(ui, po_id)
    await guide.shot(ui)
    po = await read_po(ui, po_id)
    line = await read_line(ui, line_id)
    assert Decimal(str(line["qty_received"])) == QTY_ORDER, line
    assert po["receipt_status"] == case["expected_receipt_status"], (
        f"receipt_status {po['receipt_status']!r}, mong đợi {case['expected_receipt_status']!r}")
    open_ones = [p for p in await incoming_pickings(ui, po_id) if p["state"] not in ("done", "cancel")]
    assert not open_ones, f"Còn phiếu nhập mở: {[(p['name'], p['state']) for p in open_ones]}"
    FLOW["received_all"] = True


# --------------------------------------------------------------------------
# HD: bill
# --------------------------------------------------------------------------
@pytest.mark.case("HD-01")
@pytest.mark.assumption("M4")
async def test_hd_01_tao_bill_tu_phieu_nhap_va_vao_so(ui, guide) -> None:
    case = CASE_DATA["test_hd_01_tao_bill_tu_phieu_nhap_va_vao_so"]
    need("NH-03", "received_all")
    assumption("M4", "hàng lưu kho lập bill bằng nút 'Create Bill from Receipts' (wizard từ phiếu nhập)")
    assumption("M14", f"số hóa đơn {BILL_REF!r} toàn chữ số để qua kiểm tra 'Bill Number must be a number'")
    po_id = FLOW["po_id"]
    await guide.step(ui, "Tạo và vào sổ hóa đơn nhà cung cấp",
                     "Trên đơn mua bấm \"Create Bill\" (từ phiếu nhập), điền \"Bill Reference\" "
                     "(số hóa đơn) và \"Bill Date\" rồi bấm \"Confirm\" để vào sổ.")
    bill_id = await bill(ui, po_id, BillData(ref=BILL_REF, invoice_date=BILL_DATE))
    await open_record(ui, "account.move", bill_id)
    await guide.shot(ui)
    move = (
        await rpc(ui, "account.move", "read", [[bill_id]],
                  fields=["name", "state", "move_type", "ref", "amount_untaxed", "amount_total",
                          "payment_state", "partner_id"])
    )[0]
    po = await read_po(ui, po_id)
    assert move["move_type"] == "in_invoice", move
    assert move["state"] == case["state_after_post"], f"Bill ở {move['state']!r}"
    assert move["ref"] == BILL_REF, move
    assert bill_id in po["invoice_ids"], "Bill không gắn vào đơn mua"
    assert move["amount_untaxed"] == pytest.approx(float(UNTAXED), abs=1)
    assert move["amount_total"] == pytest.approx(po["amount_total"], abs=1)
    assert move["amount_total"] == pytest.approx(float(totals(FLOW["tax_rate"])[1]), abs=1)
    assert move["partner_id"][1].strip().startswith(FLOW["vendor_name"])
    assert move["payment_state"] == case["expected_payment_state"], f"payment_state {move['payment_state']!r}"
    FLOW.update(bill_id=bill_id, bill_total=move["amount_total"])


@pytest.mark.case("LOI-02")
@pytest.mark.assumption("M8")
async def test_loi_02_khong_huy_don_da_co_bill(ui, guide) -> None:
    case = CASE_DATA["test_loi_02_khong_huy_don_da_co_bill"]
    need("HD-01", "bill_id")
    await guide.step(ui, "Thử hủy đơn đã có hóa đơn",
                     "Mở đơn mua đã có bill vào sổ và bấm \"Cancel\". Odoo yêu cầu hủy hóa đơn "
                     "nhà cung cấp trước; đơn giữ nguyên trạng thái.")
    await try_cancel_expect_block(ui, guide, FLOW["po_id"], case["expected_error"], "LOI-02")


# --------------------------------------------------------------------------
# TT-01: thanh toán trực tiếp từ bill (khi không đi qua đề nghị thanh toán)
# --------------------------------------------------------------------------
@pytest.mark.case("TT-01")
@pytest.mark.assumption("M12")
@pytest.mark.skipif(bool(PAYMENT_REQUEST_ID),
                    reason="Có PAYMENT_REQUEST_ID: thanh toán đi qua đề nghị (TT-02), không trả trực tiếp")
async def test_tt_01_thanh_toan_truc_tiep_tu_bill(ui, guide) -> None:
    case = CASE_DATA["test_tt_01_thanh_toan_truc_tiep_tu_bill"]
    need("HD-01", "bill_id")
    assumption("M12", "wizard thanh toán và sổ nhật ký mặc định lấy theo cấu hình CFG-04")
    bill_id = FLOW["bill_id"]
    await guide.step(ui, "Thanh toán hóa đơn",
                     "Trên bill bấm \"Register Payment\", giữ số tiền đề xuất (bằng số còn phải "
                     "trả) rồi bấm \"Create Payment\". Bill hiện nhãn \"Paid\" hoặc \"In Payment\".")
    await pay(ui, bill_id)
    await open_record(ui, "account.move", bill_id)
    await guide.shot(ui)
    move = (await rpc(ui, "account.move", "read", [[bill_id]],
                      fields=["payment_state", "amount_residual"]))[0]
    assert move["payment_state"] in case["expected_payment_state"], f"payment_state {move['payment_state']!r}"
    assert move["amount_residual"] == 0, f"Còn phải trả {move['amount_residual']}"


# --------------------------------------------------------------------------
# DN, TT-02: đề nghị thanh toán (hr.expense.sheet). Cần đề nghị tạo tay: PAYMENT_REQUEST_ID.
# Tên nút theo hr.expense.sheet chuẩn Odoo 17 [Giả định M6, M12]: Xboss có thể khác.
# --------------------------------------------------------------------------
needs_request = pytest.mark.skipif(
    not PAYMENT_REQUEST_ID,
    reason="Chưa có PAYMENT_REQUEST_ID: M6 chưa rõ cách đưa bill vào đề nghị, hãy tạo tay đề nghị "
           "Để Trình cho bill của chuỗi này rồi đặt biến môi trường.",
)


async def sheet_step(ui: AsyncOdooUI, guide, button: str, wanted: tuple[str, ...], what: str) -> str:
    sheet_id = int(PAYMENT_REQUEST_ID)
    await open_record(ui, "hr.expense.sheet", sheet_id)
    await _click_status_button(ui, button, what)
    state = await _wait_state(ui, "hr.expense.sheet", sheet_id, "state", wanted)
    if state not in wanted:
        await _accept_dialogs(ui, what, allowed=(r"khác ngày|different date",))
        state = await _wait_state(ui, "hr.expense.sheet", sheet_id, "state", wanted)
    await guide.shot(ui)
    assert state in wanted, f"{what}: đề nghị ở {state!r}, mong đợi {wanted} (dialog: {await _dialog_texts(ui)})"
    return state


@needs_request
@pytest.mark.case("DN-01")
@pytest.mark.assumption("M6")
async def test_dn_01_trinh_de_nghi(ui, guide) -> None:
    case = CASE_DATA["test_dn_01_trinh_de_nghi"]
    need("HD-01", "bill_id")
    assumption("M6", "đề nghị là hr.expense.sheet, nút action_submit_sheet, trường total_amount")
    sheet = (await rpc(ui, "hr.expense.sheet", "read", [[int(PAYMENT_REQUEST_ID)]],
                       fields=["state", "total_amount"]))[0]
    assert sheet["state"] == case["state_before"], (
        f"Đề nghị phải ở Để Trình ({case['state_before']}) trước khi trình, đang {sheet['state']!r}")
    assert sheet["total_amount"] == pytest.approx(FLOW["bill_total"], abs=1), (
        f"Số tiền đề nghị {sheet['total_amount']} khác tổng bill {FLOW['bill_total']}"
    )
    await guide.step(ui, "Trình đề nghị thanh toán",
                     "Mở đề nghị thanh toán của bill và bấm \"Submit to Manager\". Đề nghị chuyển "
                     "sang \"Submitted\".")
    await sheet_step(ui, guide, "action_submit_sheet", case["state_after_submit"], "trình đề nghị")
    FLOW["dn_submitted"] = True


@needs_request
@pytest.mark.case("DN-02")
@pytest.mark.assumption("M6")
async def test_dn_02_duyet_de_nghi(ui, guide) -> None:
    case = CASE_DATA["test_dn_02_duyet_de_nghi"]
    need("DN-01", "dn_submitted")
    await guide.step(ui, "Duyệt đề nghị thanh toán",
                     "Người duyệt mở đề nghị đã trình và bấm \"Approve\".")
    await sheet_step(ui, guide, "approve_expense_sheets", case["state_after_approve"], "duyệt đề nghị")
    FLOW["dn_approved"] = True


@needs_request
@pytest.mark.case("DN-03")
@pytest.mark.assumption("M12")
async def test_dn_03_vao_so_de_nghi(ui, guide) -> None:
    case = CASE_DATA["test_dn_03_vao_so_de_nghi"]
    need("DN-02", "dn_approved")
    assumption("M12", "sổ nhật ký mặc định có sẵn, không bị hỏi 'The journal must be set on posted expense'")
    await guide.step(ui, "Vào sổ đề nghị thanh toán",
                     "Kế toán mở đề nghị đã duyệt và bấm \"Post Journal Entries\".")
    await sheet_step(ui, guide, "action_sheet_move_create", case["state_after_post"], "vào sổ đề nghị")
    FLOW["dn_posted"] = True


@needs_request
@pytest.mark.case("TT-02")
@pytest.mark.assumption("M12")
async def test_tt_02_thanh_toan_tu_de_nghi(ui, guide) -> None:
    case = CASE_DATA["test_tt_02_thanh_toan_tu_de_nghi"]
    need("DN-03", "dn_posted")
    sheet_id = int(PAYMENT_REQUEST_ID)
    await guide.step(ui, "Thanh toán đề nghị",
                     "Trên đề nghị đã vào sổ bấm \"Register Payment\" rồi \"Create Payment\".")
    await open_record(ui, "hr.expense.sheet", sheet_id)
    await _click_status_button(ui, "action_register_payment", "thanh toán đề nghị")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=15000)
    create = wizard.locator("button[name='action_create_payments']")
    if await create.count() == 0:
        raise StepError(f"TT-02: wizard không có nút Create Payment, nút có: "
                        f"{await wizard.locator('button').all_inner_texts()}")
    await create.first.click()
    await _settle(ui)
    await guide.shot(ui)
    move = (await rpc(ui, "account.move", "read", [[FLOW["bill_id"]]], fields=["payment_state"]))[0]
    assert move["payment_state"] in case["expected_payment_state"], (
        f"Sau thanh toán đề nghị, payment_state của bill là {move['payment_state']!r}"
    )
    sheet = (await rpc(ui, "hr.expense.sheet", "read", [[sheet_id]], fields=["state"]))[0]
    assumption("M12", f"trạng thái cuối của đề nghị sau thanh toán: {sheet['state']!r} "
                      "(nguồn nói Hoàn tất, điều kiện chưa rõ)")
