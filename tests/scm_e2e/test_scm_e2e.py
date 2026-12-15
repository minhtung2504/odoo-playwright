"""SCM e2e (Thương Mại, công ty 1, môi trường theo ODOO_URL/ODOO_DB trong .env): BO -> SO -> PAKD -> YCMH -> PO -> nhập kho ->
hóa đơn mua -> duyệt PAKD/SO -> xuất kho -> hóa đơn bán.

Run it directly to watch it in Edge:  python tests/scm_e2e/test_scm_e2e.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/scm_e2e/results/.

Các test chạy theo thứ tự trong file và dùng chung một "Blanket Order" (biến FLOW). Test sau
bỏ qua (skip, có lý do) khi test trước nó chưa đạt, để báo cáo chỉ ra đúng chỗ hỏng đầu tiên.
Cả file dùng một trình duyệt và đăng nhập một lần (fixture ``ui`` cấp module).

Quy ước giả định: chỗ nào dựa vào các mục V01-V16 của tài liệu kế hoạch
(docs/scm/ke-hoach-automation-scm-e2e.md), hoặc chưa được chạy thật bằng Playwright trong
phiên viết file này (chỉ thao tác tay qua Claude in Chrome rồi chép lại), được ghi
``[Giả định Vx]`` trong chú thích, trong marker ``@pytest.mark.assumption("Vx")`` và in ra khi
chạy. Giả định sai thì test phải đỏ hoặc bỏ qua có lý do, không bao giờ im lặng.

**Phát hiện quan trọng đã xác nhận qua thao tác tay (mục 9.10-9.15 tài liệu kế hoạch), file
này là lần đầu VIẾT LẠI thành code Playwright, CHƯA chạy qua ``pytest --odoo-live`` lần nào:**
- `sale.order`, `job.costing`, `material.purchase.requisition`, `purchase.order` dùng
  WorkFollow (nút chung `workflow_buttons_action`/`workflow_button_action`, phân biệt bằng
  nhãn). YCMH bắt buộc có ≥1 file đính kèm trước khi Trình Duyệt (V16).
- PAKD có 4 cấp duyệt; SO có 3 cấp; cấp cuối mỗi loại cần vai trò riêng, đổi qua widget
  `o_switch_profile_menu` ở góc trên bên phải (xem `switch_role`).
- SO và dòng xuất kho đòi phân bổ phân tích 100% trên nhiều plan bắt buộc khác nhau (SO: 4
  plan; stock.picking: 4 plan, có Cost Items thay vì Revenue Items) — mã chuẩn cho luồng SCM
  Thương Mại (mua hàng rồi bán ra), theo xác nhận trực tiếp của người dùng: Business Units=
  `KD01`, Business Plans=`KDVT0000`, Departments=`100331310` (PHÒNG CUNG ỨNG & KDVT),
  Revenue Items=`DT201` (trên SO), Cost Items=`XL001` (trên phiếu kho).
- PO sinh từ YCMH phải tự đặt `picking_type_id` = "KDVT0000 - Nhập kho hàng hóa" (xác nhận của
  người dùng) — mặc định của wizard "Tạo PO" trỏ sai sang kho CCDC theo dự án.
- Xuất kho cần gõ tay Quantity (không tự reserve) và chọn Lot/Serial Number có sẵn từ lô đã
  nhập kho.
- Bước cuối "Tạo Hóa Đơn (Xuất Kho)" (hóa đơn bán nháp) và đối soát tồn kho CHƯA từng thao tác
  thật qua giao diện — đánh dấu rõ là giả định, không chắc tên nút/field.

Mỗi lần chạy để lại trong database một Blanket Order, một Sale Order, một Job Cost Sheet
(PAKD), một Material Purchase Requisition (YCMH), một Purchase Order, một phiếu nhập kho, một
hóa đơn mua nháp, một phiếu xuất kho và một hóa đơn bán nháp, gắn với khách hàng CC1-Holdings
có sẵn. Chỉ chạy trên database test, không chạy trên production.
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

import re
import tempfile
from datetime import date, datetime, timedelta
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
from odoo_playwright.testing.po_completion import DIALOG, _dialog_texts, _settle, _wait_state, rpc
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: phòng kinh doanh/cung ứng công ty 1 (Trading) lập Blanket Order, sinh Sale
# Order, lập Dự toán chi phí (PAKD), Yêu cầu mua hàng (YCMH), mua vật tư về rồi bán ra, cho
# một khách hàng cũ.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Dùng bản ghi có sẵn, công ty 1 (đã xác minh tên hiển thị đúng 1 bản ghi bằng RPC
# search_read/fields_get khi thăm dò trên Chrome ngày 2026-12-01 và 2026-12-08, trên
# hotfix.cc1.vn), không tự tạo mới, không tự xoá master data.
# 2026-12-10: .env đổi sang integration.cc1.vn/integration_cc1_261207 — người dùng báo suite
# chạy đạt trên môi trường này, nhưng các tên hiển thị trên CHƯA được tôi tự xác minh lại bằng
# RPC trên integration.cc1.vn; nếu case nào báo "No existing ... matches" hoặc tương tự, xác
# minh lại tên hiển thị đúng 1 bản ghi trên môi trường hiện tại trước khi coi là lỗi test.

CUSTOMER = "CÔNG TY CỔ PHẦN CC1 - HOLDINGS"  # res.partner
PRODUCT = "Thép thanh vằn D10 CB300-V"  # product.product [THEP000340]
PROJECT = "KINH DOANH VẬT TƯ - CÁC DA NGOÀI"  # project.project — xác nhận với người dùng
# 2026-12-09: với luồng Thương Mại (business_type=trading), "Customer Contract Project" phải là
# dự án NÀY (id 1673), vì đây là project.project DUY NHẤT được gắn (project_ids) vào
# stock.picking.type "KDVT0000 - Nhập kho hàng hóa" (PO_DELIVER_TO) — dùng dự án công trình
# (vd "CT Cao tốc Cần Thơ...") khiến domain của "Deliver To" trên PO loại hẳn KDVT0000 ra khỏi
# danh sách chọn được, kéo theo nhập kho/xuất kho đi sai kho mỗi lần.
JOURNAL = "KDVT - Hóa đơn bán hàng"  # account.journal, ô "Invoicing Journal" (journal_id) của SO
CONTRACT_TYPE = "Hợp đồng mua bán vật liệu xây dựng"  # sale.order.type, ô "Type" (contract_type_id)
PO_BILLING_JOURNAL = "Hóa đơn mua hàng - KDVT"  # account.journal trên PO, nếu trống phải tự điền
PO_DELIVER_TO = "KDVT0000 - Nhập kho hàng hóa"  # stock.picking.type đúng cho nhập kho Trading

# Vai trò WorkFollow, đổi qua widget o_switch_profile_menu (góc trên bên phải, cạnh tên công ty).
ROLE_DEFAULT = "XBOSS HELPDESK"  # vai trò gốc mặc định (xác nhận qua DOM thật của dropdown, không
# phải "[Special] Quản trị viên" như đoán ban đầu — vai trò đó thiếu role cần cho Trình Duyệt
# cấp đầu của PAKD, xem mục 9.x tài liệu kế hoạch).
ROLE_GIAM_DOC_CU = "[XL] Giám đốc CƯ"  # duyệt cấp cuối của PAKD
ROLE_CV_KINH_DOANH = "[TM] CV Kinh Doanh"  # mở khoá Trình Duyệt của SO

# Phân bổ phân tích (Analytic Distribution) chuẩn cho luồng SCM Thương Mại (mua hàng rồi bán
# ra), theo xác nhận trực tiếp của người dùng — áp cho cả dòng SO và dòng xuất kho.
ANALYTIC_BUSINESS_UNIT = "Kinh doanh: Vật tư xây dựng"  # [KD01]
ANALYTIC_BUSINESS_PLAN = "Kinh doanh vật tư -Các DA ngoài"  # [KDVT0000]
ANALYTIC_DEPARTMENT = "PHÒNG CUNG ỨNG & KDVT"  # [100331310]
ANALYTIC_REVENUE_ITEM = "Doanh thu bán Thép"  # [DT201], dùng trên dòng SO (Revenue Items)
ANALYTIC_COST_ITEM = "Vật liệu, vật tư lẽ"  # [XL001], dùng trên dòng xuất kho (Cost Items)

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# qty                 : số lượng dòng Blanket Order (đơn vị của sản phẩm)
# price_unit          : đơn giá dòng Blanket Order, chưa gồm thuế (đ)
# state_after_confirm : trạng thái kỹ thuật mong đợi của BO sau khi Confirm
# state_after_create  : trạng thái kỹ thuật mong đợi của SO mới sinh (vẫn nháp, theo V02)
# expected_business_type : giá trị kỹ thuật của field business_type trên PAKD/YCMH
CASE_DATA = {
    # Lập Blanket Order 1 dòng thép, Confirm để có thể sinh Sale Order từ đó.
    "test_bo_01_tao_va_xac_nhan_bo": {
        "qty": Decimal("10"), "price_unit": Decimal("1500000"), "state_after_confirm": "open",
    },
    # "Create Sale Order" trên BO đã Confirm sinh 1 Sale Order mới, còn nháp.
    "test_bo_02_tao_so_tu_bo": {"state_after_create": "draft"},
    # Điền 3 ô bắt buộc của SO rồi bấm "Tạo PAKD": sinh 1 job.costing, business_type Trading.
    "test_so_01_dien_yeu_cau_va_tao_pakd": {"expected_business_type": "trading"},
    # "Tạo YCMH" trên PAKD mở wizard Material Purchase Requisition; chọn "Create a new
    # Requisition", thêm đúng 1 Job Cost Line (dòng vật tư PAKD tự kéo từ SO) rồi tạo.
    "test_pakd_01_tao_ycmh": {"expected_business_type": "trading"},
    # Điền Responsible + Requisition Deadline, đính kèm 1 file (V16) rồi Trình Duyệt: YCMH
    # chuyển thẳng sang stage "CV Cung Ứng" (không cần duyệt thêm, nhánh Thương Mại 1 cấp).
    "test_ycmh_01_dinh_kem_va_trinh_duyet": {"expected_stage": "CV Cung Ứng"},
    # "Tạo PO" trên YCMH (wizard Request MPR Lines) sinh 1 purchase.order mới, còn ở stage
    # WorkFollow "Lập YCBG".
    "test_ycmh_02_tao_po": {},
    # Trình Duyệt (wizard Assign Responsible) rồi Duyệt: PO tự Confirm + Lock (state "done"),
    # tự sinh 1 phiếu nhập kho.
    "test_po_01_duyet": {"expected_state": "done"},
    # Validate phiếu nhập: chuyển Ready/Waiting -> Done.
    "test_po_02_nhap_kho": {"expected_state": "done"},
    # "Ghi Nhận Hóa Đơn (Nhập Kho)": sinh 1 account.move nháp, KHÔNG post.
    "test_po_03_hoa_don_mua": {"expected_state": "draft"},
    # Duyệt hết 4 cấp PAKD (cấp cuối cần đổi vai trò "[XL] Giám đốc CƯ").
    "test_pakd_02_duyet": {"expected_stage": "Đã Hiệu Lực"},
    # Điền đủ phân bổ phân tích rồi Trình Duyệt + Duyệt SO (cần đổi vai trò "[TM] CV Kinh
    # Doanh"): SO tự Confirm + Lock, tự sinh 1 phiếu xuất kho.
    "test_so_02_duyet": {"expected_state": "sale"},
    # Gõ tay Quantity, điền phân bổ phân tích, chọn Lot/Serial có sẵn rồi Validate xuất kho.
    "test_so_03_xuat_kho": {"expected_state": "done"},
    # "Tạo Hóa Đơn (Xuất Kho)" — CHƯA xác minh thật, đánh dấu assumption.
    "test_so_04_hoa_don_ban": {"expected_state": "draft"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
_BO = CASE_DATA["test_bo_01_tao_va_xac_nhan_bo"]
CASES = {
    "test_bo_01_tao_va_xac_nhan_bo": (
        "Lập và Confirm Blanket Order",
        f"Lập Blanket Order 1 dòng {PRODUCT} số lượng {_BO['qty']:,.0f}, đơn giá "
        f"{_BO['price_unit']:,.0f} đ cho khách hàng CC1-Holdings, điền đủ Validity/Start/Signed "
        "Date rồi Confirm."),
    "test_bo_02_tao_so_tu_bo": (
        "Tạo Sale Order từ Blanket Order",
        "Từ BO đã Confirm, bấm \"Create Sale Order\" rồi \"Create and View Order\" để sinh một "
        "Sale Order mới, giữ nguyên ở trạng thái nháp."),
    "test_so_01_dien_yeu_cau_va_tao_pakd": (
        "Điền yêu cầu và tạo PAKD từ Sale Order",
        "Điền Invoicing Journal, Type và Customer Contract Project trên Sale Order rồi bấm "
        "\"Tạo PAKD\" để sinh Dự toán chi phí (Job Cost Sheet)."),
    "test_pakd_01_tao_ycmh": (
        "Tạo YCMH từ PAKD",
        "Trên PAKD, bấm \"Tạo YCMH\", chọn \"Create a new Requisition\", thêm dòng vật tư PAKD "
        "đã kéo sẵn rồi \"Create Requisition\" để sinh Yêu cầu mua hàng (YCMH)."),
    "test_ycmh_01_dinh_kem_va_trinh_duyet": (
        "Đính kèm file và trình duyệt YCMH",
        "Điền Responsible và Requisition Deadline, đính kèm 1 file qua chatter rồi bấm \"Trình "
        "Duyệt\"; YCMH chuyển sang stage CV Cung Ứng."),
    "test_ycmh_02_tao_po": (
        "Tạo PO từ YCMH",
        "Bấm \"Tạo PO\", chọn nhà cung cấp mặc định của sản phẩm, chọn dòng vật tư rồi "
        "\"Request\" để sinh Purchase Order."),
    "test_po_01_duyet": (
        "Trình duyệt và duyệt PO",
        "Điền Billing Journal và Deliver To đúng kho hàng hóa nếu còn thiếu, Trình Duyệt rồi "
        "Duyệt; PO tự Confirm và khoá."),
    "test_po_02_nhap_kho": ("Nhập kho", "Validate phiếu nhập kho tự sinh từ PO."),
    "test_po_03_hoa_don_mua": (
        "Ghi nhận hóa đơn mua",
        "Bấm \"Ghi Nhận Hóa Đơn (Nhập Kho)\", chọn phiếu nhập vừa Validate, tạo hóa đơn mua "
        "nháp, không vào sổ."),
    "test_pakd_02_duyet": (
        "Duyệt hết PAKD",
        "Trình Duyệt rồi Duyệt PAKD qua các cấp; đổi vai trò \"[XL] Giám đốc CƯ\" ở cấp cuối."),
    "test_so_02_duyet": (
        "Duyệt Sale Order",
        "Điền đủ phân bổ phân tích, đổi vai trò \"[TM] CV Kinh Doanh\", Trình Duyệt rồi Duyệt; "
        "SO tự Confirm, khoá và sinh phiếu xuất kho."),
    "test_so_03_xuat_kho": (
        "Xuất kho",
        "Gõ tay số lượng, điền phân bổ phân tích, chọn Lot/Serial có sẵn rồi Validate."),
    "test_so_04_hoa_don_ban": (
        "Tạo hóa đơn bán",
        "Bấm \"Tạo Hóa Đơn (Xuất Kho)\" trên SO để sinh hóa đơn bán nháp, không vào sổ."),
}

CREATE_BO_STEPS = ["Mở danh sách Blanket Orders", "Tạo Blanket Order mới", "Điền thông tin BO",
                   "Thêm dòng sản phẩm", "Lưu BO"]

FLOWS = {
    "test_bo_01_tao_va_xac_nhan_bo": [*CREATE_BO_STEPS, "Confirm Blanket Order"],
    "test_bo_02_tao_so_tu_bo": ["Bấm Create Sale Order", "Create and View Order"],
    "test_so_01_dien_yeu_cau_va_tao_pakd": ["Điền 3 ô bắt buộc của Sale Order", "Bấm Tạo PAKD"],
    "test_pakd_01_tao_ycmh": [
        "Mở wizard Material Purchase Requisition", "Chọn Operation Type",
        "Thêm Job Cost Line", "Bấm Create Requisition"],
    "test_ycmh_01_dinh_kem_va_trinh_duyet": [
        "Điền Responsible và Requisition Deadline", "Đính kèm file", "Bấm Trình Duyệt"],
    "test_ycmh_02_tao_po": ["Bấm Tạo PO", "Chọn Vendor", "Thêm dòng MPR", "Bấm Request"],
    "test_po_01_duyet": [
        "Điền Billing Journal và Deliver To nếu thiếu", "Trình Duyệt (Assign Responsible)",
        "Duyệt"],
    "test_po_02_nhap_kho": ["Validate phiếu nhập kho"],
    "test_po_03_hoa_don_mua": ["Bấm Ghi Nhận Hóa Đơn (Nhập Kho)", "Chọn Transfers", "Create Invoices"],
    "test_pakd_02_duyet": ["Trình Duyệt PAKD", "Duyệt cấp 1", "Đổi vai trò", "Duyệt cấp cuối"],
    "test_so_02_duyet": [
        "Điền phân bổ phân tích SO", "Đổi vai trò", "Trình Duyệt SO", "Duyệt SO"],
    "test_so_03_xuat_kho": [
        "Gõ tay Quantity", "Điền phân bổ phân tích xuất kho", "Chọn Lot/Serial Number",
        "Validate"],
    "test_so_04_hoa_don_ban": ["Bấm Tạo Hóa Đơn (Xuất Kho)", "Chọn Transfers", "Create Invoices"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]
# Mọi test và fixture async của file chạy trên cùng một event loop, để dùng chung một trình
# duyệt (Playwright gắn với loop đã mở nó).
pytestmark.append(pytest.mark.asyncio(loop_scope="module"))

TODAY = date.today()
VALIDITY_DATE = TODAY + timedelta(days=30)

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ SCM: Blanket Order đến hóa đơn bán",
    subject="sale.blanket.order, sale.order, job.costing, material.purchase.requisition, "
            "purchase.order, stock.picking, account.move",
    stem="HuongDan_SCM_BO_den_HoaDonBan",
    cases=CASES,
    flows=FLOWS,
    notes=(
        "Dữ liệu dùng để chụp là khách hàng, sản phẩm, dự án, sổ nhật ký, loại đơn hàng và các "
        "mã phân tích (analytic) có sẵn trong database test (không tự tạo). Mỗi lần chạy để "
        "lại 1 BO, 1 SO, 1 PAKD, 1 YCMH, 1 PO, 1 phiếu nhập, 1 hóa đơn mua nháp, 1 phiếu xuất "
        "và 1 hóa đơn bán nháp thật trong database, không tự xoá (xem ghi chú dọn dữ liệu ở "
        "cuối file).",
    ),
)

# Dữ liệu dùng chung giữa các test của chuỗi (bo_id, so_id, pakd_id, ycmh_id, po_id, ...).
FLOW: dict[str, Any] = {}


def need(case: str, *keys: str) -> None:
    """Bỏ qua (có lý do) nếu test phụ thuộc chưa đạt."""
    missing = [k for k in keys if k not in FLOW]
    if missing:
        pytest.skip(f"Phụ thuộc {case} chưa đạt hoặc chưa chạy (thiếu {missing})")


def assumption(code: str, text: str) -> None:
    """In giả định ra log để người đọc báo cáo biết kết quả này dựa trên mục V nào."""
    print(f"  [Giả định {code}] {text}")


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


# Ghi đè fixture cùng tên của plugin pytest-playwright (cũng cài trong venv): bản của nó xung
# đột với Runner của pytest-asyncio khi một fixture async scope="module" phụ thuộc vào nó,
# ném RuntimeError "Runner.run() cannot be called from a running event loop" ngay ở bước setup
# — xác nhận bằng cách bisect qua các file chẩn đoán riêng trước khi sửa file này. Nội dung
# dict chép lại nguyên văn từ browser_context_args của odoo_playwright.testing.plugin.
@pytest.fixture(scope="session")
def browser_context_args(odoo_settings):
    args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        args["no_viewport"] = True
    else:
        args["viewport"] = viewport
    return args


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(browser_type_launch_args, browser_context_args, odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file (có TOTP, xem CLAUDE.md)."""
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
            # Trình duyệt được dùng lại qua CDP giữa các lần chạy (connect_over_cdp), nên vai
            # trò WorkFollow đổi ở lần chạy trước (switch_role) vẫn còn lưu trên cùng cửa sổ.
            # Đặt lại về mặc định (Admin) ngay đầu mỗi lần chạy để không phụ thuộc trạng thái
            # để lại từ lần chạy trước.
            if endpoint:
                await page.goto(ui.url("/web"))
                await _settle(ui)
                await switch_role(ui, ROLE_DEFAULT)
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
async def open_blanket_orders(ui: AsyncOdooUI) -> None:
    """Mở menu Sales > Orders > Blanket Orders.

    `open_menu(ui, "sales", "blanket_orders")` (go_to_menu) không dùng được trên instance này:
    cú click vào "Orders" khớp hàng trăm phần tử ẩn thuộc mega-menu của MỌI app (đã xác nhận
    khi thăm dò tay qua Claude in Chrome, xem mục 9.x tài liệu kế hoạch) nên luôn timeout vì
    "element is not visible". Dùng command palette (Ctrl+K, gõ có dấu "/") sidesteps DOM đó —
    cách đã xác nhận hoạt động thật.
    """
    await ui.page.keyboard.press("ControlOrMeta+k")
    palette = ui.page.locator(".o_command_palette input")
    await palette.wait_for(state="visible", timeout=10000)
    await palette.fill("/Blanket Orders")
    await ui.page.wait_for_timeout(1000)
    await ui.page.keyboard.press("Enter")
    await _settle(ui)


async def open_record(ui: AsyncOdooUI, model: str, record_id: int) -> None:
    """Mở form của một bản ghi bằng một lần tải trang thật (giống po_completion.open_record)."""
    await ui.page.goto("about:blank")
    await ui.page.goto(f"{ui.base_url}/web#model={model}&id={record_id}&view_type=form")
    await ui.page.locator(".o_action_manager .o_form_view .o_form_sheet").first.wait_for(
        state="visible", timeout=30000)
    await _settle(ui)


async def _wait_records(ui: AsyncOdooUI, model: str, domain: list, fields: list[str],
                        timeout_s: int = 30) -> list:
    """Chờ search_read trả về ít nhất 1 dòng (WorkFollow có thể sinh bản ghi liên quan sau
    một khoảng trễ ngắn, giống _wait_state nhưng cho tìm bản ghi thay vì đọc 1 field)."""
    rows: list = []
    for _ in range(timeout_s):
        rows = await rpc(ui, model, "search_read", [domain], fields=fields,
                         order="id desc", limit=1)
        if rows:
            return rows
        await ui.page.wait_for_timeout(1000)
    return rows


async def wait_for_saved_id(ui: AsyncOdooUI, timeout: int = 60000) -> int:
    """CC1 lưu chậm vài giây: chờ URL thật sự có id trước khi đọc nó."""
    await ui.page.wait_for_function(
        "() => /[#&?]id=\\d+/.test(location.href)", timeout=timeout)
    return int(re.search(r"[#&?]id=(\d+)", ui.page.url).group(1))


async def add_bo_line(ui: AsyncOdooUI):
    """Thêm một dòng vào sale.blanket.order.line (field line_ids, không phải order_line)."""
    await ui.page.locator(
        "[name=line_ids] .o_field_x2many_list_row_add a, [name=line_ids] .o_list_record_add a"
    ).first.click()
    row = ui.page.locator("[name=line_ids] .o_data_row").last
    await row.locator(
        ".o_field_widget[name=product_id] input, .o_field_widget[name=product_template_id] input"
    ).first.wait_for(state="visible", timeout=30000)
    return row


async def read_bo(ui: AsyncOdooUI, bo_id: int) -> dict:
    return (await rpc(ui, "sale.blanket.order", "read", [[bo_id]],
                      fields=["name", "number", "state", "partner_id", "line_ids"]))[0]


async def get_stage(ui: AsyncOdooUI) -> str:
    """Nhãn stage WorkFollow đang chọn trên statusbar (ví dụ 'Đã Duyệt')."""
    current = ui.page.locator(
        ".o_statusbar_status button.o_arrow_button_current, "
        ".o_statusbar_status .o_arrow_button_current"
    ).first
    return (await current.inner_text()).strip()


async def wait_for_stage(ui: AsyncOdooUI, expected: str, timeout_s: int = 20) -> str:
    """Poll get_stage() cho tới khi khớp `expected` hoặc hết timeout.

    Xác nhận qua thực nghiệm (2026-12-09): 1 lần chuyển stage WorkFollow tạo thêm 3 planned
    activity (thông báo cho người duyệt tiếp theo) — nghiệp vụ phía server đã xong và chatter
    đã ghi đúng dòng chuyển stage, nhưng statusbar phía client đôi khi cập nhật CHẬM hơn 500ms
    (_settle() đang chờ cố định). Đọc 1 lần ngay sau _settle() có thể bắt phải stage CŨ dù
    nghiệp vụ đã thật sự thành công — poll thêm vài giây thay vì tin ngay kết quả đầu tiên.
    """
    stage = await get_stage(ui)
    for _ in range(timeout_s):
        if stage == expected:
            return stage
        await ui.page.wait_for_timeout(1000)
        stage = await get_stage(ui)
    return stage


# Widget đổi vai trò o_switch_profile_menu ở góc trên bên phải, cạnh tên công ty "CC1" — đã
# chạy thật và xác nhận hoạt động đúng (ngày 08/12/2026).
async def switch_role(ui: AsyncOdooUI, role_label: str) -> None:
    """Đổi vai trò WorkFollow đang hoạt động, cần cho các cấp duyệt chỉ định riêng vai trò."""
    toggle = ui.page.locator(".o_switch_profile_menu, [class*='switch_profile']").first
    await toggle.click(timeout=10000)
    # Chữ của role_label có thể trùng với 1 mục khác hẳn ngoài dropdown (vd. mục sidebar
    # "Recents"/breadcrumb nào đó tình cờ cùng chữ) — get_by_text(exact=True).first trên cả
    # trang có thể bấm nhầm mục đó thay vì dòng dropdown thật. Giới hạn đúng trong dropdown
    # ([role=menu][data-menu=profile]) để chắc chắn bấm đúng dòng.
    dropdown = ui.page.locator("[role='menu'][data-menu='profile'], .o-dropdown--menu").last
    await dropdown.wait_for(state="visible", timeout=10000)
    await dropdown.get_by_text(role_label, exact=True).first.click(timeout=10000)
    # Không dùng wait_for_load_state("networkidle"): Odoo giữ long-polling nền liên tục (bus
    # service), nên "networkidle" không bao giờ đạt được — dùng _settle (đã quen quirk này).
    await _settle(ui)
    # get_by_text(exact=True) có thể khớp nhầm 1 chữ "XBOSS HELPDESK"/"[TM] CV Kinh Doanh"
    # khác ở nơi nào đó trên trang (không phải dòng chọn thật trong dropdown đổi vai trò),
    # khiến click "thành công" nhưng KHÔNG đổi vai trò thật — xác nhận lại bằng cách đọc
    # chữ hiển thị trên chính nút toggle sau khi đổi.
    current = " ".join((await toggle.inner_text()).split())
    assert role_label in current, (
        f"Đổi vai trò không thành công: bấm {role_label!r} nhưng widget vẫn hiển thị "
        f"{current!r} — có thể get_by_text khớp nhầm phần tử khác, không phải dòng dropdown thật.")


async def click_button_force(ui: AsyncOdooUI, label: str) -> None:
    """Như ui.click_button() nhưng bấm "force": panel tiến trình của chính guide (hiển thị đè
    lên góc màn hình, dài hơn khi 1 case có nhiều bước) có thể che đúng vị trí nút trạng thái,
    khiến Playwright báo "intercepts pointer events" dù nút thật sự tồn tại và nhận được click
    qua CDP bình thường — xác nhận bằng cách kiểm tra độc lập (count=1, visible=True) khi test
    thật bị timeout ở bước này."""
    await ui.page.get_by_role("button", name=label, exact=True).click(force=True, timeout=30000)
    await ui.wait.for_all()


async def attach_dummy_file(ui: AsyncOdooUI) -> None:
    """Đính kèm 1 file PDF giả qua chatter — Odoo chỉ kiểm tra có ir.attachment, không kiểm
    tra nội dung (xác nhận qua mục 9.11/9.15 tài liệu kế hoạch: EPR04417 qua được Trình Duyệt
    sau khi có đúng 1 file đính kèm bất kỳ)."""
    file_path = Path(tempfile.gettempdir()) / "ycmh_de_nghi_test.pdf"
    if not file_path.exists():
        file_path.write_bytes(b"%PDF-1.4\n% file test tu dong, khong co noi dung thuc\n%%EOF\n")
    file_input = ui.page.locator(".o-mail-Chatter input[type=file], .o_Chatter input[type=file]").first
    await file_input.set_input_files(str(file_path))
    await _settle(ui)


async def wait_for_manual_attachment(
    ui: AsyncOdooUI, model: str, res_id: int, timeout_s: int = 600,
) -> int:
    """Chờ NGƯỜI DÙNG tự đính kèm 1 file thật qua đúng hộp thoại "Attach files" của Odoo
    (biểu tượng kẹp giấy trên Chatter), thay vì để script tự nhét 1 file giả qua
    set_input_files (xem attach_dummy_file ở trên).

    Lý do không tự bấm hộ: cửa sổ Brave đang CDP-connect đã bật chặn hộp thoại chọn file của
    hệ điều hành cho MỌI click Playwright gửi tới trang này — nếu script tự bấm nút kẹp giấy,
    hộp thoại chọn file thật sẽ KHÔNG hiện ra cho người dùng thấy (Playwright nuốt mất sự kiện
    đó), người dùng sẽ không chọn được gì. Do cửa sổ này là trình duyệt thật của người dùng
    (không headless), họ tự bấm bằng chuột thật của mình thì hộp thoại chọn file của hệ điều
    hành hiện bình thường, không bị Playwright can thiệp. Script ở đây chỉ polling qua RPC để
    biết khi nào người dùng đã đính xong, không tự động hoá bước chọn file.
    """
    baseline = (await rpc(ui, "ir.attachment", "search_count",
                          [[["res_model", "=", model], ["res_id", "=", res_id]]]))
    print(f"  >> Vui lòng tự đính kèm 1 file qua Chatter (biểu tượng kẹp giấy) trên cửa sổ "
          f"trình duyệt đang mở — script sẽ tự phát hiện trong tối đa {timeout_s}s.")
    for i in range(timeout_s):
        count = (await rpc(ui, "ir.attachment", "search_count",
                           [[["res_model", "=", model], ["res_id", "=", res_id]]]))
        if count > baseline:
            print(f"  >> Đã phát hiện {count - baseline} file mới đính kèm, tiếp tục.")
            return count
        if i and i % 30 == 0:
            print(f"  >> Vẫn đang chờ bạn đính kèm file... ({i}/{timeout_s}s)")
        await ui.page.wait_for_timeout(1000)
    raise AssertionError(
        f"Hết {timeout_s}s mà không phát hiện file đính kèm mới trên {model} id={res_id}.")


# Tên field kỹ thuật thật trong popup "Analytic" (xác nhận qua DOM thật ngày 08/12/2026):
# x_plan<N>_id với N = id của account.analytic.plan. Dùng thẳng ui.fill_analytic_distribution()
# có sẵn trong thư viện (nhận field cột -> tên hiển thị) thay vì tự viết lại.
PLAN_BUSINESS_UNIT = "x_plan6_id"
PLAN_BUSINESS_PLAN = "x_plan1_id"
PLAN_DEPARTMENT = "x_plan3_id"
PLAN_REVENUE_ITEM = "x_plan4_id"  # chỉ có trên dòng sale.order.line
PLAN_COST_ITEM = "x_plan5_id"  # chỉ có trên dòng stock.move.line


async def default_vendor_for_product(ui: AsyncOdooUI, product_display_name: str) -> str:
    """Tên NCC mặc định của sản phẩm, lấy từ product.supplierinfo (xem mục 9.12 tài liệu)."""
    code = re.search(r"\[(\S+)\]", product_display_name)
    domain = [["default_code", "=", code.group(1)]] if code else [["name", "=", product_display_name]]
    products = await rpc(ui, "product.product", "search_read", [domain], fields=["seller_ids"])
    assert products, f"Không tìm thấy sản phẩm {product_display_name!r} để lấy NCC mặc định"
    sellers = await rpc(ui, "product.supplierinfo", "read", [products[0]["seller_ids"]],
                        fields=["partner_id"])
    assert sellers, f"Sản phẩm {product_display_name!r} chưa có NCC mặc định (product.supplierinfo)"
    return sellers[0]["partner_id"][1]


@pytest.mark.case("BO-01")
async def test_bo_01_tao_va_xac_nhan_bo(ui, guide) -> None:
    case = CASE_DATA["test_bo_01_tao_va_xac_nhan_bo"]
    bo_number = "PWTEST-" + datetime.now().strftime("%y%m%d%H%M%S") + "-BO"

    await guide.step(ui, "Mở danh sách Blanket Orders",
                     "Từ ứng dụng \"Sales\" mở menu Orders > Blanket Orders.")
    await open_blanket_orders(ui)
    await guide.shot(ui)

    await guide.step(ui, "Tạo Blanket Order mới", "Bấm \"New\".")
    await ui.click_create()
    await guide.shot(ui)

    await guide.step(ui, "Điền thông tin BO",
                     "Chọn khách hàng ở ô \"Customer\"; điền \"Validity Date\", \"Start Date\", "
                     "\"Signed Date\" (bắt buộc dù không có dấu * trong fields_get) và \"Number\".")
    await ui.fill_many2one("partner_id", CUSTOMER)
    date_str = TODAY.strftime("%d/%m/%Y")
    await ui.fill_field("validity_date", VALIDITY_DATE.strftime("%d/%m/%Y"))
    await ui.fill_field("start_date", date_str)
    await ui.fill_field("signed_date", date_str)
    await ui.fill_field("number", bo_number)
    await guide.shot(ui)

    await guide.step(ui, "Thêm dòng sản phẩm",
                     f"Ở \"Order lines\" bấm \"Add a line\", chọn {PRODUCT}, nhập số lượng "
                     f"{case['qty']:,.0f} và đơn giá {case['price_unit']:,.0f}.")
    row = await add_bo_line(ui)
    await ui.fill_many2one("product_id", PRODUCT, within=row)
    await ui.fill_field("original_uom_qty", str(case["qty"]), within=row)
    await ui.fill_field("price_unit", str(case["price_unit"]), within=row)
    await guide.shot(ui)

    await guide.step(ui, "Lưu BO", "Bấm biểu tượng lưu.")
    await ui.click_save()
    bo_id = await wait_for_saved_id(ui)
    await guide.shot(ui)

    await guide.step(ui, "Confirm Blanket Order",
                     "Bấm \"Confirm\" để BO chuyển sang trạng thái \"Open\".")
    await ui.click_button("Confirm")
    bo = await read_bo(ui, bo_id)
    await guide.shot(ui)
    assert bo["state"] == case["state_after_confirm"], (
        f"Sau Confirm, BO ở trạng thái {bo['state']!r}, mong đợi {case['state_after_confirm']!r}")
    assert bo["number"] == bo_number
    FLOW.update(bo_id=bo_id, bo_number=bo_number)
    print(f"  BO-01: {bo['name']} (id {bo_id}, number {bo_number}) -> {bo['state']!r}")


@pytest.mark.case("BO-02")
async def test_bo_02_tao_so_tu_bo(ui, guide) -> None:
    case = CASE_DATA["test_bo_02_tao_so_tu_bo"]
    need("BO-01", "bo_id")
    bo_id = FLOW["bo_id"]

    await guide.step(ui, "Bấm Create Sale Order",
                     "Mở lại BO đã Confirm, bấm \"Create Sale Order\". Odoo mở wizard xác nhận "
                     "số lượng cho từng dòng.")
    await open_record(ui, "sale.blanket.order", bo_id)
    await ui.click_button("Create Sale Order")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=30000)
    await guide.shot(ui)

    await guide.step(ui, "Create and View Order",
                     "Bấm \"Create and View Order\" trong wizard để sinh 1 Sale Order mới.")
    await ui.click_button("Create and View Order")
    # Không đợi modal ẩn (wizard.wait_for(hidden)): sau khi tạo, Odoo có thể để lại một modal
    # khác (ví dụ thông báo) khớp cùng selector DIALOG, khiến chờ ẩn bị treo dù SO đã tạo xong
    # thật (xác nhận qua RPC: hành động vẫn thành công). Tín hiệu đáng tin hơn là URL đổi sang
    # sale.order — nhưng wizard luôn dừng ở list view (không có id= trong URL) trước khi vào
    # form, nên chỉ chờ model đổi, rồi bấm vào dòng duy nhất, rồi mới chờ id= xuất hiện.
    await ui.page.wait_for_function(
        "() => /model=sale\\.order/.test(location.href)", timeout=30000)
    await _settle(ui)
    # Wizard thường để lại modal cũ che màn hình (vẫn trong DOM dù URL đã đổi), chặn click vào
    # list view phía sau — đóng nó trước khi bấm vào dòng SO.
    if await ui.page.locator(DIALOG).count():
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    row = ui.page.locator(".o_data_row").first
    if await ui.page.locator(".o_list_view").count() and await row.count():
        await row.click()
        await _settle(ui)
    await ui.page.wait_for_function(
        "() => /[#&?]id=\\d+/.test(location.href)", timeout=15000)
    so_id = int(re.search(r"[#&?]id=(\d+)", ui.page.url).group(1))
    so = (await rpc(ui, "sale.order", "read", [[so_id]],
                    fields=["name", "state", "blanket_order_id"]))[0]
    await guide.shot(ui)
    assert so["state"] == case["state_after_create"], (
        f"Sale Order mới ở {so['state']!r}, mong đợi {case['state_after_create']!r}")
    assert so["blanket_order_id"] and so["blanket_order_id"][0] == bo_id
    FLOW.update(so_id=so_id, so_name=so["name"])
    print(f"  BO-02: {so['name']} (id {so_id}) sinh từ BO id={bo_id}, trạng thái {so['state']!r}")


@pytest.mark.case("SO-01")
async def test_so_01_dien_yeu_cau_va_tao_pakd(ui, guide) -> None:
    case = CASE_DATA["test_so_01_dien_yeu_cau_va_tao_pakd"]
    need("BO-02", "so_id")
    so_id = FLOW["so_id"]

    await guide.step(ui, "Điền 3 ô bắt buộc của Sale Order",
                     "Mở SO vừa sinh. Điền \"Invoicing Journal\" (journal_id), \"Type\" "
                     "(contract_type_id) và \"Customer Contract Project\" (contract_project_id) "
                     "— Odoo từ chối \"Tạo PAKD\" nếu thiếu 1 trong 3 ô này.")
    await open_record(ui, "sale.order", so_id)
    await ui.fill_many2one("journal_id", JOURNAL)
    await ui.fill_many2one("contract_type_id", CONTRACT_TYPE)
    await ui.fill_many2one("contract_project_id", PROJECT)
    await guide.shot(ui)

    await guide.step(ui, "Bấm Tạo PAKD",
                     "Bấm nút \"Tạo PAKD\" trên thanh trạng thái (nút WorkFollow chung "
                     "workflow_buttons_action, chỉ phân biệt được bằng nhãn hiển thị).")
    await ui.click_button("Tạo PAKD")
    await _settle(ui)
    row = ui.page.locator(".o_data_row").first
    if await ui.page.locator(".o_list_view").count() and await row.count():
        await row.click()
        await _settle(ui)
    pakd_id = int(re.search(r"[#&?]id=(\d+)", ui.page.url).group(1))
    pakd = (await rpc(ui, "job.costing", "read", [[pakd_id]],
                      fields=["name", "business_type", "sale_order_id"]))[0]
    await guide.shot(ui)
    assert pakd["sale_order_id"] and pakd["sale_order_id"][0] == so_id
    assert pakd["business_type"] == case["expected_business_type"], (
        f"PAKD business_type={pakd['business_type']!r}, mong đợi {case['expected_business_type']!r}")
    FLOW.update(pakd_id=pakd_id, pakd_name=pakd["name"])
    print(f"  SO-01: PAKD {pakd['name']} (id {pakd_id}), business_type={pakd['business_type']!r}")


@pytest.mark.case("PAKD-01")
async def test_pakd_01_tao_ycmh(ui, guide) -> None:
    case = CASE_DATA["test_pakd_01_tao_ycmh"]
    need("SO-01", "pakd_id")
    pakd_id = FLOW["pakd_id"]

    await guide.step(ui, "Mở wizard Material Purchase Requisition",
                     "Mở PAKD vừa sinh, bấm nút \"Tạo YCMH\" trên thanh trạng thái.")
    await open_record(ui, "job.costing", pakd_id)
    await ui.click_button("Tạo YCMH")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=30000)
    await guide.shot(ui)

    await guide.step(ui, "Chọn Operation Type",
                     "Ô \"Operation Type\" (bắt buộc) chọn \"Create a new Requisition\".")
    await ui.fill_field("operation_type", "Create a new Requisition", within=wizard)
    await guide.shot(ui)

    await guide.step(ui, "Thêm Job Cost Line",
                     "Ở bảng \"Job Cost Lines\" bấm \"Add a line\", chọn dòng vật tư PAKD đã kéo "
                     "sẵn từ Sale Order rồi bấm \"Select\".")
    await wizard.get_by_text("Add a line", exact=False).first.click()
    select_dialog = ui.page.locator(DIALOG).last
    await select_dialog.wait_for(state="visible", timeout=15000)
    checkbox = select_dialog.locator(".o_data_row .o_list_record_selector input").first
    await checkbox.check()
    await select_dialog.get_by_role("button", name="Select", exact=True).click()
    # Không đợi dialog con ẩn hẳn (wait_for(hidden)): nó có thể vẫn còn trong DOM dù đã xong
    # việc (cùng hiện tượng với wizard "Create Sale Order", xem mục 9.x) — kiểm tra kết quả
    # (đã có dòng trong bảng Job Cost Lines của wizard) thay vì chờ ẩn.
    await _settle(ui)
    await wizard.locator(".o_data_row").first.wait_for(state="visible", timeout=10000)
    await guide.shot(ui)

    await guide.step(ui, "Bấm Create Requisition",
                     "Bấm \"Create Requisition\" để sinh Yêu cầu mua hàng (YCMH).")
    if await ui.page.locator(DIALOG).count() > 1:
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    await wizard.get_by_role("button", name="Create Requisition", exact=True).click()
    await ui.page.wait_for_function(
        "() => /model=material\\.purchase\\.requisition/.test(location.href)", timeout=30000)
    if await ui.page.locator(DIALOG).count():
        await ui.page.keyboard.press("Escape")
    await _settle(ui)
    row = ui.page.locator(".o_data_row").first
    if await ui.page.locator(".o_list_view").count() and await row.count():
        await row.click()
        await _settle(ui)
    ycmh_id = int(re.search(r"[#&?]id=(\d+)", ui.page.url).group(1))
    ycmh = (await rpc(ui, "material.purchase.requisition", "read", [[ycmh_id]],
                      fields=["name", "business_type", "job_cost_sheet"]))[0]
    await guide.shot(ui)
    assert ycmh["job_cost_sheet"] and ycmh["job_cost_sheet"][0] == pakd_id
    assert ycmh["business_type"] == case["expected_business_type"], (
        f"YCMH business_type={ycmh['business_type']!r}, mong đợi {case['expected_business_type']!r}")
    FLOW.update(ycmh_id=ycmh_id, ycmh_name=ycmh["name"])
    print(f"  PAKD-01: YCMH {ycmh['name']} (id {ycmh_id}), business_type={ycmh['business_type']!r}")


@pytest.mark.case("YCMH-01")
@pytest.mark.assumption("V16")
async def test_ycmh_01_dinh_kem_va_trinh_duyet(ui, guide) -> None:
    case = CASE_DATA["test_ycmh_01_dinh_kem_va_trinh_duyet"]
    need("PAKD-01", "ycmh_id")
    ycmh_id = FLOW["ycmh_id"]
    assumption("V16", "YCMH bắt buộc có ≥1 file đính kèm trước khi Trình Duyệt; người dùng tự "
               "đính kèm file thật qua Chatter, script chỉ dò (poll) qua RPC để biết khi nào "
               "xong, không tự bấm hộ nút kẹp giấy.")

    await guide.step(ui, "Điền Responsible và Requisition Deadline",
                     "Mở YCMH vừa sinh. Điền \"Responsible\" (responsible_ids, field m2m thật "
                     "trên form — khác requisiton_responsible_id tìm thấy qua fields_get) và "
                     "\"Requisition Deadline\" (date_end).")
    await open_record(ui, "material.purchase.requisition", ycmh_id)
    await ui.fill_many2one("responsible_ids", "Lê Đức Minh Tùng")
    deadline = (TODAY + timedelta(days=7)).strftime("%d/%m/%Y")
    await ui.fill_field("date_end", deadline)
    await ui.click_save()
    await guide.shot(ui)

    await guide.step(ui, "Đính kèm file",
                     "Tự đính kèm 1 file thật qua Chatter (biểu tượng kẹp giấy) trên cửa sổ "
                     "trình duyệt đang mở — script không tự bấm hộ, chỉ dò qua RPC khi nào có "
                     "file mới [Giả định V16].")
    # Không dùng attach_dummy_file() (set_input_files thẳng vào input ẩn): người dùng yêu cầu
    # được tự chọn file thật qua đúng hộp thoại "Attach files" của Odoo. Nếu để Playwright tự
    # bấm nút kẹp giấy, hộp thoại chọn file của hệ điều hành sẽ bị chính Playwright chặn mất
    # (CDP can thiệp file chooser cho mọi click nó gửi), người dùng sẽ không thấy gì để chọn —
    # nên ở đây để NGƯỜI DÙNG tự bấm bằng chuột thật của họ trên cửa sổ Brave thật đang mở.
    await wait_for_manual_attachment(ui, "material.purchase.requisition", ycmh_id)
    await guide.shot(ui)

    await guide.step(ui, "Bấm Trình Duyệt",
                     "Bấm nút \"Trình Duyệt\" trên thanh trạng thái. YCMH chuyển sang stage "
                     "\"CV Cung Ứng\" (nhánh Thương Mại, 1 cấp duyệt).")
    await ui.click_button("Trình Duyệt")
    await _settle(ui)
    # Xác nhận thực nghiệm 2026-12-09: Trình Duyệt tạo thêm 3 planned activity cho người duyệt
    # tiếp theo, có thể khiến statusbar cập nhật chậm hơn 500ms của _settle() — poll thay vì
    # đọc 1 lần (xem wait_for_stage()).
    stage = await wait_for_stage(ui, case["expected_stage"])
    await guide.shot(ui)
    assert stage == case["expected_stage"], (
        f"Sau Trình Duyệt, YCMH ở stage {stage!r}, mong đợi {case['expected_stage']!r} "
        f"(hộp thoại nếu có: {await _dialog_texts(ui)})")
    FLOW["ycmh_stage"] = stage
    print(f"  YCMH-01: YCMH id={ycmh_id} -> stage {stage!r}")


@pytest.mark.case("YCMH-02")
async def test_ycmh_02_tao_po(ui, guide) -> None:
    case = CASE_DATA["test_ycmh_02_tao_po"]
    assert case == {}, "test_ycmh_02_tao_po không cần dữ liệu khai báo riêng"
    need("YCMH-01", "ycmh_stage")
    ycmh_id = FLOW["ycmh_id"]
    vendor = await default_vendor_for_product(ui, PRODUCT)

    await guide.step(ui, "Bấm Tạo PO",
                     "Mở YCMH (đang ở stage CV Cung Ứng), bấm nút \"Tạo PO\" trên thanh trạng "
                     "thái để mở wizard \"Request MPR Lines\".")
    await open_record(ui, "material.purchase.requisition", ycmh_id)
    await ui.click_button("Tạo PO")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=30000)
    await guide.shot(ui)

    await guide.step(ui, "Chọn Vendor",
                     f"Chọn nhà cung cấp mặc định của sản phẩm ({vendor}) ở ô \"Vendors\".")
    await ui.fill_many2one("partner_ids", vendor, within=wizard)
    await guide.shot(ui)

    await guide.step(ui, "Thêm dòng MPR",
                     "Bấm \"Add a line\", chọn dòng vật tư duy nhất rồi bấm \"Select\".")
    await wizard.get_by_text("Add a line", exact=False).first.click()
    select_dialog = ui.page.locator(DIALOG).last
    await select_dialog.wait_for(state="visible", timeout=15000)
    checkbox = select_dialog.locator(".o_data_row .o_list_record_selector input").first
    await checkbox.check()
    await select_dialog.get_by_role("button", name="Select", exact=True).click()
    # Không đợi dialog con ẩn hẳn: có thể vẫn còn trong DOM dù đã xong việc (cùng hiện tượng
    # với wizard YCMH ở test_pakd_01_tao_ycmh) — kiểm tra kết quả (đã có dòng trong wizard)
    # thay vì chờ ẩn.
    await _settle(ui)
    await wizard.locator(".o_data_row").first.wait_for(state="visible", timeout=10000)
    # `wizard` là locator lười (re-resolve mỗi lần dùng): nếu dialog con "Select" còn sót lại
    # trong DOM (cùng hiện tượng dialog "ma"), `.last` có thể trỏ nhầm sang dialog đó thay vì
    # wizard chính "Request MPR Lines" — ép còn đúng 1 dialog trước khi bấm Request, thay vì
    # chỉ Escape 1 lần nếu thấy >1.
    for _ in range(5):
        if await ui.page.locator(DIALOG).count() <= 1:
            break
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    assert await ui.page.locator(DIALOG).count() == 1, (
        "Vẫn còn nhiều hơn 1 dialog sau khi chọn dòng MPR — không rõ dialog nào là wizard "
        "\"Request MPR Lines\" thật.")
    wizard = ui.page.locator(DIALOG).last
    await guide.shot(ui)

    await guide.step(ui, "Bấm Request",
                     "Bấm \"Request\"; nếu Odoo hỏi xác nhận về Blanket Order theo vendor, bấm "
                     "\"Ok\".")
    await wizard.get_by_role("button", name="Request", exact=True).click()
    await _settle(ui)
    confirm = ui.page.locator(DIALOG).last
    if await confirm.count() and await confirm.is_visible():
        await confirm.get_by_role("button", name="Ok", exact=True).click()
        await _settle(ui)
    # Bắt lỗi toast NGAY (Odoo báo validation bằng o_notification, tự biến mất sau vài giây —
    # đợi 30s ở _wait_records bên dưới rồi mới đọc sẽ luôn thấy rỗng dù lỗi thật đã xảy ra).
    error_toast = ui.page.locator(
        ".o_notification.bg-danger:visible, .o_notification.border-danger:visible, "
        ".o_error_dialog:visible")
    if await error_toast.count():
        toast_text = " ".join((await error_toast.first.inner_text()).split())
        raise AssertionError(f"Odoo báo lỗi ngay sau khi bấm Request: {toast_text}")
    # Không đợi wizard ẩn hẳn: cùng hiện tượng dialog "ma" còn trong DOM dù PO đã sinh xong
    # (xác nhận lại bằng RPC bên dưới thay vì chờ UI).
    ycmh = (await rpc(ui, "material.purchase.requisition", "read", [[ycmh_id]],
                      fields=["name"]))[0]
    pos = await _wait_records(ui, "purchase.order",
                              [["custom_requisition_id", "=", ycmh_id]],
                              fields=["id", "name", "state"], timeout_s=30)
    if await ui.page.locator(DIALOG).count():
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    await guide.shot(ui)

    assert pos, f"Không tìm thấy purchase.order nào sinh từ YCMH {ycmh['name']!r}"
    FLOW.update(po_id=pos[0]["id"], po_name=pos[0]["name"])
    print(f"  YCMH-02: PO {pos[0]['name']} (id {pos[0]['id']}) sinh từ YCMH {ycmh['name']!r}")


@pytest.mark.case("PO-01")
async def test_po_01_duyet(ui, guide) -> None:
    case = CASE_DATA["test_po_01_duyet"]
    need("YCMH-02", "po_id")
    po_id = FLOW["po_id"]

    await guide.step(ui, "Điền Billing Journal và Deliver To nếu thiếu",
                     f"Mở PO vừa sinh. Nếu \"Billing Journal\" trống, điền {PO_BILLING_JOURNAL!r}. "
                     "\"Deliver To\" chỉ cho chọn kho đã gắn đúng dự án (Subcontractor Contract "
                     "Project) của PO — tự dò qua RPC thay vì gõ tên cố định.")
    await open_record(ui, "purchase.order", po_id)
    journal_value = await ui.get_field_value("journal_id")
    if not journal_value.strip():
        await ui.fill_many2one("journal_id", PO_BILLING_JOURNAL)
    # "Deliver To" (picking_type_id) trên PO có business_type=trading nhưng gắn 1 dự án cụ thể
    # dùng domain động của chính view: project_ids chứa đúng contract_project_id của PO, code
    # incoming, cùng company — KHÔNG phải luôn luôn "KDVT0000 - Nhập kho hàng hóa" như giả định
    # ban đầu (xác nhận qua get_views: domain="[('project_ids','in',[contract_project_id]),
    # ('code','=','incoming'), ...]"). Gõ 1 tên cố định có lúc khớp (khi project đó được gắn
    # vào đúng kho KDVT0000) có lúc không (ValueError "No existing ... options: ['No records']").
    # Dò đúng bằng RPC theo domain thật, ưu tiên kho cùng warehouse với PO_DELIVER_TO cũ
    # (KDVT0000, warehouse "TỔNG CÔNG TY XÂY DỰNG SỐ 1") để khớp với vị trí tồn kho mà SO-03
    # (xuất kho) sẽ tìm lô hàng, thay vì 1 kho dự án riêng biệt khác (vd "GCTH.ITS - Nhập kho
    # NVL", warehouse khác hẳn) có thể không có lô hàng vừa nhập.
    po_fields = (await rpc(ui, "purchase.order", "read", [[po_id]],
                           fields=["contract_project_id", "company_id", "picking_type_id"]))[0]
    deliver_to_value = await ui.get_field_value("picking_type_id")
    project_id = po_fields["contract_project_id"] and po_fields["contract_project_id"][0]
    if project_id and PO_DELIVER_TO not in deliver_to_value:
        kdvt = (await rpc(ui, "stock.picking.type", "search_read",
                          [[["project_ids", "in", [project_id]], ["code", "=", "incoming"],
                            ["name", "=", PO_DELIVER_TO]]], fields=["id", "name"]))
        candidates = kdvt or await rpc(
            ui, "stock.picking.type", "search_read",
            [[["project_ids", "in", [project_id]], ["code", "=", "incoming"]]],
            fields=["id", "name"], order="id", limit=1)
        assert candidates, (
            f"Không tìm thấy stock.picking.type (Deliver To) hợp lệ nào gắn dự án id={project_id} "
            "với code='incoming' — PO không có kho nhập hợp lệ để chọn.")
        await ui.fill_many2one("picking_type_id", candidates[0]["name"])
    await ui.click_save()
    await guide.shot(ui)

    await guide.step(ui, "Trình Duyệt (Assign Responsible)",
                     "Bấm \"Trình Duyệt\"; wizard \"Assign Responsible\" mở ra, chọn chính "
                     "mình ở \"Assign To\" rồi bấm \"Confirm\".")
    await ui.click_button("Trình Duyệt")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=15000)
    await ui.fill_many2one("user_id", "Lê Đức Minh Tùng", within=wizard)
    await wizard.get_by_role("button", name="Confirm", exact=True).click()
    await wizard.wait_for(state="hidden", timeout=15000)
    await _settle(ui)
    await guide.shot(ui)

    await guide.step(ui, "Duyệt", "Bấm \"Duyệt\"; PO tự Confirm và khoá (state \"done\").")
    await ui.click_button("Duyệt")
    await _settle(ui)
    # WorkFollow tự gọi action_confirm/khoá sau một độ trễ nhỏ: chờ state ổn định.
    await _wait_state(ui, "purchase.order", po_id, "state", (case["expected_state"],), timeout_s=30)
    po = (await rpc(ui, "purchase.order", "read", [[po_id]],
                    fields=["name", "state", "picking_ids"]))[0]
    await guide.shot(ui)
    assert po["state"] == case["expected_state"], (
        f"Sau Duyệt, PO ở state {po['state']!r}, mong đợi {case['expected_state']!r} "
        f"(hộp thoại nếu có: {await _dialog_texts(ui)})")
    assert po["picking_ids"], "Mong đợi PO tự sinh ít nhất 1 phiếu nhập kho sau khi Duyệt"
    FLOW.update(receipt_id=po["picking_ids"][0])
    print(f"  PO-01: PO id={po_id} -> state {po['state']!r}, receipt id={po['picking_ids'][0]}")


@pytest.mark.case("PO-02")
async def test_po_02_nhap_kho(ui, guide) -> None:
    case = CASE_DATA["test_po_02_nhap_kho"]
    need("PO-01", "receipt_id")
    receipt_id = FLOW["receipt_id"]

    await guide.step(ui, "Validate phiếu nhập kho",
                     "Mở phiếu nhập tự sinh từ PO, bấm \"Validate\".")
    await open_record(ui, "stock.picking", receipt_id)
    await ui.click_button("Validate")
    await _settle(ui)
    picking = (await rpc(ui, "stock.picking", "read", [[receipt_id]], fields=["name", "state"]))[0]
    await guide.shot(ui)
    assert picking["state"] == case["expected_state"], (
        f"Sau Validate, phiếu nhập ở state {picking['state']!r}, mong đợi "
        f"{case['expected_state']!r} (hộp thoại nếu có: {await _dialog_texts(ui)})")
    FLOW.update(receipt_done=True, receipt_name=picking["name"])
    print(f"  PO-02: {picking['name']} -> {picking['state']!r}")


@pytest.mark.case("PO-03")
async def test_po_03_hoa_don_mua(ui, guide) -> None:
    case = CASE_DATA["test_po_03_hoa_don_mua"]
    need("PO-02", "receipt_done")
    po_id = FLOW["po_id"]

    await guide.step(ui, "Bấm Ghi Nhận Hóa Đơn (Nhập Kho)",
                     "Mở lại PO, bấm \"Ghi Nhận Hóa Đơn (Nhập Kho)\" để mở wizard "
                     "\"Create Invoices from Transfers\".")
    await open_record(ui, "purchase.order", po_id)
    await ui.click_button("Ghi Nhận Hóa Đơn (Nhập Kho)")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=15000)
    await guide.shot(ui)

    await guide.step(ui, "Chọn Transfers",
                     "Bắt buộc chọn phiếu nhập vừa Validate ở ô \"Transfers\".")
    # Tên field thật là "picking_ids" (many2many_tags, nhãn hiển thị "Transfers"), không phải
    # "transfer_ids" như suy đoán ban đầu — xác nhận qua DOM thật:
    # <div name="picking_ids" class="o_field_widget o_field_many2many_tags">. Giá trị phải là
    # tên phiếu nhập kho (vd "102/IN/260129844"), không phải tên YCMH.
    await ui.fill_many2one("picking_ids", FLOW["receipt_name"], within=wizard, search_more=True)
    await guide.shot(ui)

    await guide.step(ui, "Create Invoices",
                     "Bấm \"Create Invoices\"; sinh 1 hóa đơn mua nháp, không vào sổ.")
    await wizard.get_by_role("button", name="Create Invoices", exact=True).click()
    # Không chờ wizard ẩn hẳn: nghiệp vụ tạo hoá đơn thành công ngay cả khi 1 dialog KHÁC xuất
    # hiện sau đó ("Odoo Client Error", không liên quan tới nghiệp vụ — client-side, trang đã
    # điều hướng sang đúng Vendor Bill vừa tạo) — wizard.wait_for("hidden") lúc đó chờ nhầm
    # ngay dialog lỗi này (vì wizard = DIALOG.last, nay trỏ sang dialog lỗi) và không bao giờ
    # đạt, treo tới timeout dù hoá đơn đã tạo xong. Xác nhận bằng RPC, rồi dọn dialog còn sót.
    bills = await _wait_records(ui, "account.move",
                                [["invoice_origin", "=", FLOW["po_name"]], ["move_type", "=", "in_invoice"]],
                                fields=["id", "name", "state"], timeout_s=30)
    if await ui.page.locator(DIALOG).count():
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    assert bills, f"Không tìm thấy hóa đơn mua nào sinh từ PO {FLOW['po_name']!r}"
    await guide.shot(ui)
    assert bills[0]["state"] == case["expected_state"], (
        f"Hóa đơn mua ở state {bills[0]['state']!r}, mong đợi {case['expected_state']!r}")
    FLOW["bill_id"] = bills[0]["id"]
    print(f"  PO-03: hóa đơn mua id={bills[0]['id']} -> state {bills[0]['state']!r} (nháp, chưa post)")


@pytest.mark.case("PAKD-02")
@pytest.mark.assumption("M-role")
async def test_pakd_02_duyet(ui, guide) -> None:
    case = CASE_DATA["test_pakd_02_duyet"]
    need("SO-01", "pakd_id")
    pakd_id = FLOW["pakd_id"]
    assumption("M-role", "Vai trò mặc định của tài khoản test duyệt được 2 cấp đầu của PAKD; "
               "cấp cuối cần đổi sang vai trò " + ROLE_GIAM_DOC_CU + " qua widget đổi vai trò.")

    await guide.step(ui, "Trình Duyệt PAKD",
                     "Mở PAKD, bấm \"Trình Duyệt\"; wizard \"Assign Responsible\" mở ra, chọn "
                     "chính mình rồi \"Confirm\".")
    await open_record(ui, "job.costing", pakd_id)
    await click_button_force(ui, "Trình Duyệt")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=15000)
    await ui.fill_many2one("user_id", "Lê Đức Minh Tùng", within=wizard)
    await wizard.get_by_role("button", name="Confirm", exact=True).click()
    await wizard.wait_for(state="hidden", timeout=15000)
    await _settle(ui)
    await guide.shot(ui)

    await guide.step(ui, "Duyệt cấp 1", "Bấm \"Duyệt\".")
    await ui.click_button("Duyệt")
    await _settle(ui)
    await guide.shot(ui)

    # Poll ngắn (5s) thay vì đọc 1 lần: tránh nhầm "cần đổi vai trò" chỉ vì statusbar chưa kịp
    # render sau _settle() (xem wait_for_stage()); đây chỉ là nhánh rẽ, không phải assert cuối.
    stage = await wait_for_stage(ui, case["expected_stage"], timeout_s=5)
    if stage != case["expected_stage"]:
        await guide.step(ui, "Đổi vai trò", f"Đổi vai trò sang {ROLE_GIAM_DOC_CU!r} để duyệt cấp cuối.")
        await switch_role(ui, ROLE_GIAM_DOC_CU)
        await open_record(ui, "job.costing", pakd_id)
        await guide.shot(ui)

        await guide.step(ui, "Duyệt cấp cuối", "Bấm \"Duyệt\" lần nữa.")
        await ui.click_button("Duyệt")
        await _settle(ui)
        await guide.shot(ui)
        stage = await wait_for_stage(ui, case["expected_stage"])

    assert stage == case["expected_stage"], (
        f"Sau khi duyệt, PAKD ở stage {stage!r}, mong đợi {case['expected_stage']!r}")
    print(f"  PAKD-02: PAKD id={pakd_id} -> stage {stage!r}")


@pytest.mark.case("SO-02")
@pytest.mark.assumption("M-role")
async def test_so_02_duyet(ui, guide) -> None:
    case = CASE_DATA["test_so_02_duyet"]
    need("BO-02", "so_id")
    so_id = FLOW["so_id"]
    assumption("M-role", "SO không có nút Trình Duyệt ở vai trò mặc định; cần đổi sang vai trò "
               + ROLE_CV_KINH_DOANH + " trước.")

    await guide.step(ui, "Điền phân bổ phân tích SO",
                     "Mở dòng sản phẩm của SO, điền đủ 4 plan bắt buộc: Business Units, "
                     "Business Plans, Departments, Revenue Items (mã chuẩn SCM Thương Mại).")
    await open_record(ui, "sale.order", so_id)
    line = ui.page.locator("[name=order_line] .o_data_row").first
    await ui.fill_analytic_distribution("analytic_distribution", {
        PLAN_BUSINESS_UNIT: ANALYTIC_BUSINESS_UNIT,
        PLAN_BUSINESS_PLAN: ANALYTIC_BUSINESS_PLAN,
        PLAN_DEPARTMENT: ANALYTIC_DEPARTMENT,
        PLAN_REVENUE_ITEM: ANALYTIC_REVENUE_ITEM,
    }, within=line)
    await ui.click_save()
    await guide.shot(ui)

    await guide.step(ui, "Đổi vai trò", f"Đổi vai trò sang {ROLE_CV_KINH_DOANH!r}.")
    await switch_role(ui, ROLE_CV_KINH_DOANH)
    await open_record(ui, "sale.order", so_id)
    await guide.shot(ui)

    await guide.step(ui, "Trình Duyệt SO", "Bấm \"Trình Duyệt\".")
    await ui.click_button("Trình Duyệt")
    await _settle(ui)
    await guide.shot(ui)

    await guide.step(ui, "Duyệt SO",
                     "Bấm \"Duyệt\"; SO tự Confirm, khoá và sinh 1 phiếu xuất kho.")
    await ui.click_button("Duyệt")
    await _settle(ui)
    # WorkFollow tự gọi action_confirm sau một độ trễ nhỏ: đọc ngay có thể vẫn thấy "draft"
    # dù đã Confirm xong — chờ state ổn định thay vì đọc 1 lần.
    state = await _wait_state(ui, "sale.order", so_id, "state", (case["expected_state"],), timeout_s=30)
    so = (await rpc(ui, "sale.order", "read", [[so_id]],
                    fields=["name", "state", "picking_ids"]))[0]
    await guide.shot(ui)
    assert state == case["expected_state"], (
        f"Sau Duyệt, SO ở state {state!r}, mong đợi {case['expected_state']!r} "
        f"(hộp thoại nếu có: {await _dialog_texts(ui)})")
    assert so["picking_ids"], "Mong đợi SO tự sinh ít nhất 1 phiếu xuất kho sau khi Duyệt"
    FLOW.update(delivery_id=so["picking_ids"][0])
    print(f"  SO-02: SO id={so_id} -> state {so['state']!r}, delivery id={so['picking_ids'][0]}")


@pytest.mark.case("SO-03")
async def test_so_03_xuat_kho(ui, guide) -> None:
    case = CASE_DATA["test_so_03_xuat_kho"]
    need("SO-02", "delivery_id")
    delivery_id = FLOW["delivery_id"]
    bo_qty = CASE_DATA["test_bo_01_tao_va_xac_nhan_bo"]["qty"]

    await guide.step(ui, "Gõ tay Quantity",
                     "Mở phiếu xuất kho, gõ tay cột \"Quantity\" bằng \"Demand\" (hàng chưa "
                     "được tự reserve).")
    await open_record(ui, "stock.picking", delivery_id)
    row = ui.page.locator("[name=move_ids_without_package] .o_data_row, .o_list_view .o_data_row").first
    qty_cell = row.locator("[name=quantity]").first
    await qty_cell.click()
    await ui.page.keyboard.press("Control+A")
    await ui.page.keyboard.type(str(bo_qty))
    await guide.shot(ui)

    await guide.step(ui, "Điền phân bổ phân tích xuất kho",
                     "Điền đủ 4 plan bắt buộc trên dòng: Business Units, Business Plans, "
                     "Departments, Cost Items (khác SO ở cột cuối).")
    await ui.fill_analytic_distribution("analytic_distribution", {
        PLAN_BUSINESS_UNIT: ANALYTIC_BUSINESS_UNIT,
        PLAN_BUSINESS_PLAN: ANALYTIC_BUSINESS_PLAN,
        PLAN_DEPARTMENT: ANALYTIC_DEPARTMENT,
        PLAN_COST_ITEM: ANALYTIC_COST_ITEM,
    }, within=row)
    await guide.shot(ui)

    await guide.step(ui, "Chọn Lot/Serial Number",
                     "Sản phẩm theo dõi theo lô: mở \"Detailed Operations\", chọn lô có sẵn đã "
                     "nhập kho ở bước PO-02 (bỏ qua nếu Odoo đã tự reserve sẵn 1 lô đủ số lượng).")
    move = (await rpc(ui, "stock.move", "search_read",
                      [[["picking_id", "=", delivery_id]]],
                      fields=["product_id", "product_uom_qty"], limit=1))[0]
    move_line = (await rpc(ui, "stock.move.line", "search_read",
                           [[["picking_id", "=", delivery_id]]],
                           fields=["location_id", "lot_id", "quantity"], limit=1))[0]
    # Nếu "Check Availability" của Odoo đã tự reserve sẵn move_line này vào đúng 1 lô đủ số
    # lượng (lot_id đã có, quantity khớp demand) thì KHÔNG cần mở "Detailed Operations" nữa —
    # xác nhận qua RPC thật: 1 lô mới nhập ở PO-02 cùng run có thể TỰ bị move_line của CHÍNH nó
    # giữ reserved_quantity bằng đúng quantity, khiến phép tính "khả dụng = quantity -
    # reserved_quantity" (dò lô thủ công bên dưới) ra 0 một cách SAI — đó là phần tự-reserve
    # của chính move_line này, không phải bị phiếu khác chiếm, nên không nên tính là "hết hàng".
    already_has_lot = bool(move_line["lot_id"]) and move_line["quantity"] >= move["product_uom_qty"]
    if not already_has_lot:
        # fill_analytic_distribution có thể để lại popover/overlay còn trong DOM dù nghiệp vụ đã
        # xong (cùng hiện tượng dialog "ma" đã gặp ở nơi khác) — overlay này có thể mang
        # aria-hidden trên phần còn lại của trang, khiến get_by_role (dựa trên accessibility
        # tree) không thấy nút dù nút vẫn hiển thị bằng mắt. Đóng hẳn trước khi tìm nút, và dùng
        # locator CSS thường (không qua role) để không phụ thuộc accessibility tree.
        if await ui.page.locator(
                ".analytic_distribution_popup, .o_popover, .modal.show, .modal.d-block").count():
            await ui.page.keyboard.press("Escape")
        await _settle(ui)
        detailed_ops = ui.page.locator("button:visible", has_text="Detailed Operations").first
        await detailed_ops.wait_for(state="visible", timeout=30000)
        await detailed_ops.click(force=True, timeout=30000)
        # "Detailed Operations" không mở dialog: nó điều hướng sang 1 view list riêng
        # (model=stock.move.line, breadcrumb con "Detailed Operations") — xác nhận qua DOM
        # thật, không phải .modal. Chờ đúng tín hiệu đó, không chờ dialog (sẽ không bao giờ có).
        await ui.page.wait_for_function(
            "() => /model=stock\\.move\\.line/.test(location.href)", timeout=15000)
        await _settle(ui)
        # Nhiều phiếu xuất kho cũ (từ các lần chạy/test trước) có thể vẫn đang giữ
        # reserved_quantity trên cùng lô hàng mà chưa Validate xong — lô bị gợi ý đầu tiên trong
        # dropdown có thể đã hết khả dụng (quantity - reserved_quantity < 0) dù vẫn hiện trong
        # danh sách chọn. Dò qua stock.quant để chọn đúng lô CÒN ĐỦ số lượng khả dụng, không
        # lấy đại lô đầu tiên gợi ý. Lấy ngưỡng từ product_uom_qty của chính move (đơn vị kho
        # thật, Kg) thay vì suy đoán hệ số quy đổi từ bo_qty (đơn vị khai báo ở BO có thể khác,
        # vd Tấn) — xác nhận qua RPC: move thật có product_uom_qty=10 (Kg), không phải 10.000
        # như suy đoán ban đầu.
        quants = await rpc(ui, "stock.quant", "search_read",
                           [[["product_id", "=", move["product_id"][0]],
                             ["location_id", "=", move_line["location_id"][0]],
                             ["lot_id", "!=", False]]],
                           fields=["lot_id", "quantity", "reserved_quantity"])
        usable = [q for q in quants
                  if (q["quantity"] - q["reserved_quantity"]) >= move["product_uom_qty"]]
        lot_name = usable[0]["lot_id"][1] if usable else None
        assert lot_name, (
            f"Không có lô nào của sản phẩm còn đủ số lượng khả dụng (cần >= "
            f"{move['product_uom_qty']} Kg) tại location id={move_line['location_id'][0]} — mọi "
            "lô hiện có đều đã bị giữ reservation hết bởi các phiếu xuất kho khác chưa Validate.")

        lot_cell = ui.page.locator(".o_data_row").first.locator("[name=lot_id], [name=lot_name]").first
        await lot_cell.click()
        # 1 click vào ô <td> chỉ chọn ô (aria-expanded vẫn "false"), KHÔNG mở dropdown — phải
        # click đúng <input> bên trong mới mở (xác nhận qua DOM thật). Dropdown thật nằm trong
        # chính widget của ô này (".o-autocomplete.dropdown"); tìm page-wide bằng
        # ".dropdown-item" từng khớp nhầm menu app ở sidebar (class trùng "dropdown-item"), có
        # lần khớp trúng "Discuss" và nhảy cả trang sang app đó — luôn giới hạn (scope) vào
        # đúng widget.
        lot_input = lot_cell.locator("input.o-autocomplete--input").first
        await lot_input.click()
        await lot_input.wait_for(state="visible", timeout=5000)
        widget = lot_cell.locator(".o-autocomplete.dropdown").first
        # Gõ đúng tên lô còn đủ số lượng để lọc dropdown về đúng 1 lựa chọn, thay vì lấy đại
        # lô đầu tiên gợi ý (có thể là lô cũ đã hết khả dụng).
        await lot_input.fill(lot_name)
        await _settle(ui)
        option = widget.locator(".o-autocomplete--dropdown-item:not(.o_m2o_dropdown_option)").first
        await option.wait_for(state="visible", timeout=10000)
        await option.click()
        await _settle(ui)
        # Quay lại form chính bằng breadcrumb (Odoo tự lưu dòng vừa sửa khi rời view qua
        # breadcrumb) — KHÔNG dùng Escape (từng khiến cả trang nhảy sang app Discuss) và KHÔNG
        # tải lại trang cứng (open_record làm page.goto, sẽ mất hẳn lựa chọn Lot chưa lưu).
        # Class container thật là "breadcrumb" (Bootstrap chuẩn), không phải "o_breadcrumb" —
        # xác nhận qua DOM thật: <ol class="breadcrumb ..."><li class="breadcrumb-item ...
        # o_back_button"><a ...>102/OUT/26014741</a></li></ol>. Chỉ cần quay lại nếu thực sự đã
        # mở "Detailed Operations" ở trên (already_has_lot=False) — nếu bỏ qua bước đó thì
        # trang vẫn đang ở đúng form chính, không có breadcrumb nào để bấm.
        breadcrumb_picking = ui.page.locator("li.o_back_button a, ol.breadcrumb a").first
        await breadcrumb_picking.click()
        await ui.page.wait_for_function(
            "() => /model=stock\\.picking/.test(location.href)", timeout=15000)
        await _settle(ui)
    await guide.shot(ui)

    await guide.step(ui, "Validate", "Bấm \"Validate\" để hoàn tất xuất kho.")
    for _ in range(5):
        if await ui.page.locator(DIALOG).count() == 0:
            break
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    validate_btn = ui.page.locator("button:visible", has_text="Validate").first
    await validate_btn.wait_for(state="visible", timeout=30000)
    await validate_btn.click(force=True, timeout=30000)
    await _settle(ui)
    picking = (await rpc(ui, "stock.picking", "read", [[delivery_id]], fields=["name", "state"]))[0]
    await guide.shot(ui)
    assert picking["state"] == case["expected_state"], (
        f"Sau Validate, phiếu xuất ở state {picking['state']!r}, mong đợi "
        f"{case['expected_state']!r} (hộp thoại nếu có: {await _dialog_texts(ui)})")
    FLOW.update(delivery_done=True, delivery_name=picking["name"])
    print(f"  SO-03: {picking['name']} -> {picking['state']!r}")


@pytest.mark.case("SO-04")
@pytest.mark.assumption("M-invoice")
async def test_so_04_hoa_don_ban(ui, guide) -> None:
    case = CASE_DATA["test_so_04_hoa_don_ban"]
    need("SO-03", "delivery_done")
    so_id = FLOW["so_id"]
    assumption("M-invoice", "Nút \"Tạo Hóa Đơn (Xuất Kho)\" và hành vi sau khi bấm CHƯA được "
               "thao tác thật qua giao diện trước khi viết test này — bước này có rủi ro cao "
               "nhất trong toàn bộ chuỗi, cần người dùng xác nhận lại khi chạy lần đầu.")

    await guide.step(ui, "Bấm Tạo Hóa Đơn (Xuất Kho)",
                     "Mở lại SO, bấm \"Tạo Hóa Đơn (Xuất Kho)\" để mở wizard "
                     "\"Create Invoices from Transfers\" (giống hệt wizard của PO-03).")
    await open_record(ui, "sale.order", so_id)
    await ui.click_button("Tạo Hóa Đơn (Xuất Kho)")
    wizard = ui.page.locator(DIALOG).last
    await wizard.wait_for(state="visible", timeout=15000)
    await guide.shot(ui)

    await guide.step(ui, "Chọn Transfers",
                     "Bắt buộc chọn phiếu xuất vừa Validate ở SO-03 ở ô \"Transfers\" "
                     "(field thật \"picking_ids\", giống PO-03).")
    # Xác nhận qua ảnh chụp lúc lỗi (2026-12-09): nút "Tạo Hóa Đơn (Xuất Kho)" KHÔNG tự sinh hóa
    # đơn ngay — nó mở ra cùng 1 wizard "Create Invoices from Transfers" như PO-03, ô "Transfers"
    # mặc định để trống và bắt buộc phải chọn phiếu xuất kho rồi bấm "Create Invoices" bên trong
    # wizard mới thực sự sinh hóa đơn bán.
    await ui.fill_many2one("picking_ids", FLOW["delivery_name"], within=wizard, search_more=True)
    await guide.shot(ui)

    await guide.step(ui, "Create Invoices",
                     "Bấm \"Create Invoices\"; sinh 1 hóa đơn bán nháp, không vào sổ.")
    await wizard.get_by_role("button", name="Create Invoices", exact=True).click()
    # Không chờ wizard ẩn hẳn — cùng kiểu "ghost dialog" đã gặp ở PO-03 (dialog lỗi không liên
    # quan xuất hiện sau khi nghiệp vụ đã thành công); xác nhận bằng RPC, dọn dialog còn sót.
    invoices = await _wait_records(ui, "account.move",
                                   [["invoice_origin", "=", FLOW["so_name"]], ["move_type", "=", "out_invoice"]],
                                   fields=["id", "name", "state"], timeout_s=30)
    if await ui.page.locator(DIALOG).count():
        await ui.page.keyboard.press("Escape")
        await _settle(ui)
    assert invoices, f"Không tìm thấy hóa đơn bán nào sinh từ SO {FLOW['so_name']!r}"
    await guide.shot(ui)
    assert invoices[0]["state"] == case["expected_state"], (
        f"Hóa đơn bán ở state {invoices[0]['state']!r}, mong đợi {case['expected_state']!r}")
    FLOW["invoice_id"] = invoices[0]["id"]
    print(f"  SO-04: hóa đơn bán id={invoices[0]['id']} -> state {invoices[0]['state']!r} "
          "(nháp, chưa post)")


# --------------------------------------------------------------------------
# Lệnh kiểm tra (chạy từ gốc repo, sau khi sửa file này):
#   python -m ruff check tests/scm_e2e
#   python scripts/check_test.py tests/scm_e2e/test_scm_e2e.py     # phải 0 ERROR
#   python .claude/skills/odoo-test-case-writer/scripts/check_header.py tests/scm_e2e/test_scm_e2e.py
#   python -m pytest tests/scm_e2e --odoo-live -vvs
#   python tests/scm_e2e/test_scm_e2e.py                           # xem trực tiếp trên trình duyệt
#
# File này viết lần đầu dựa trên thao tác tay đã xác minh qua Claude in Chrome (xem mục
# 9.10-9.15 của docs/scm/ke-hoach-automation-scm-e2e.md), CHƯA từng chạy qua chính Playwright.
# Những chỗ nhiều khả năng cần sửa khi chạy lần đầu, đã đánh dấu rõ trong code:
#   - switch_role(): class CSS thật của widget đổi vai trò (o_switch_profile_menu là tên quan
#     sát bằng mắt, chưa soi DOM).
#   - Phân bổ phân tích dùng thẳng ui.fill_analytic_distribution() có sẵn trong thư viện, điền
#     theo tên field x_plan<N>_id (N = id của account.analytic.plan, xác nhận qua DOM thật).
#   - test_ycmh_02_tao_po: tên field thật của wizard "Request MPR Lines" ("partner_ids"?) vẫn
#     là suy đoán theo quy ước đặt tên Odoo, CHƯA xác minh qua fields_get của model wizard này.
#   - test_po_03_hoa_don_mua: field "Transfers" trên wizard "Create Invoices from Transfers"
#     ĐÃ xác minh qua DOM thật (2026-12-09) là "picking_ids" (many2many_tags), không phải
#     "transfer_ids" như suy đoán ban đầu — chỗ cũ này từng gây timeout 30s khi fill.
#   - test_so_04_hoa_don_ban: ĐÃ xác minh qua ảnh chụp lúc lỗi thật (2026-12-09) — nút "Tạo Hóa
#     Đơn (Xuất Kho)" mở cùng 1 wizard "Create Invoices from Transfers" như PO-03 (ô "Transfers"
#     = "picking_ids", để trống mặc định), không tự sinh hóa đơn ngay như giả định ban đầu.
#
# Dọn dữ liệu: file này không tự xoá BO/SO/PAKD/YCMH/PO/phiếu kho/hóa đơn sau khi chạy (khác
# với mua_hang_rfq_*, vốn xoá qua register_purchase_orders/register_sale_orders cho khách/NCC
# do chính test tạo). CC1-Holdings là khách hàng có sẵn, không phải do test tạo, nên
# OdooData.register_sale_orders không dùng được ở đây.
