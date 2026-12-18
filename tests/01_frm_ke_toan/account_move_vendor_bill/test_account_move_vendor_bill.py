"""Hóa đơn mua hàng (account.move, in_invoice): lập, vào sổ, hủy và các trường hợp bị chặn.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_vendor_bill/test_account_move_vendor_bill.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_vendor_bill/results/.

Mỗi lần chạy `test_vendor_bill_post_and_cancel` để lại MỘT hóa đơn "Đã hủy" và dùng mất một số
của nhật ký mua hàng: Odoo này không cho xóa bút toán đã phát sinh số. Chỉ case đó vào sổ; chứng
từ của các case khác chưa từng vào sổ và được xóa.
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
from datetime import datetime, timedelta
from decimal import Decimal
from uuid import uuid4

import pytest
import pytest_asyncio
from playwright.async_api import async_playwright, expect

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import OdooConfig, Settings
from odoo_playwright.testing import live_data
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import OdooData, displayed_amounts, open_menu
from odoo_playwright.ui_async import CONFIRM_DELETE_LABEL, DELETE_LABEL, AsyncOdooUI

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán công nợ lập hóa đơn mua hàng của nhà cung cấp rồi vào sổ.

# --- 1. MASTER DATA ------------------------------------------------------------------
# Test không tạo dữ liệu nền. Ứng viên lấy từ data-export/master/00_TEST_READY.xlsx rồi được hỏi
# lại Odoo trước khi dùng (odoo_playwright.testing.live_data); không còn ứng viên thì test bỏ qua
# kèm lý do. Case này lấy cả nhà cung cấp, sản phẩm, nhật ký và nhóm phân tích từ bản xuất master,
# không ghim biến ODOO_TEST_* nào. Tài khoản chi phí không có trong bản xuất master: 156101 là tài
# khoản được dùng nhiều nhất trong data-export/samples/model_account_move_*.
SOURCE = {
    "partner_id": ("vendors", "Nhà cung cấp"),
    "product_id": ("products_mua", "Sản phẩm"),
    "journal_id": ("journals", "Sổ nhật ký"),
}
# Nhóm phân tích bắt buộc trên hóa đơn mua ở công ty 1: ID nhóm -> sheet cấp ứng viên.
# Nhận theo ID vì tên nhóm đổi giữa các bản database (1 "Mã vụ việc" nay là "Business Plans",
# 6 "Loại hình" nay là "Business Units"); tên sheet giữ theo bản xuất master.
ANALYTIC = {
    1: "analytic_1_Mã vụ việc",
    3: "analytic_3_Departments",
    5: "analytic_5_Cost Items",
    6: "analytic_6_Loại hình",
}
JOURNAL = {"code": "BILL", "type": "purchase"}      # Hoá đơn mua hàng
ACCOUNT = {"code": "156101"}                        # tài khoản con; mặc định của nhật ký là tài khoản cha
# Tham số hóa đơn do test lập
SERIAL_NO = "1C26TPW"                               # Ký hiệu hóa đơn
REF_PREFIX = "99"                                   # Số hóa đơn chỉ nhận chữ số: tiền tố + số ngẫu nhiên
REF_DIGITS = 8                                      # số chữ số ngẫu nhiên theo sau tiền tố
QUANTITY = Decimal("2")
PRICE_UNIT = Decimal("100000")
# Chữ ghi vào hóa đơn; mã PWTEST- của lần chạy (data.token) được code ghép phía trước
TEXT = {
    "description": "test tu dong, khong dung",      # Diễn giải công nợ
    "tax_description": "hang hoa test",             # Diễn giải hàng hóa/dịch vụ
    "line_name": "dong 1",                          # Nhãn của dòng không chọn sản phẩm
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
# state_after_*      : trạng thái kỹ thuật sau từng hành động
# payment_state_*    : trạng thái thanh toán sau khi vào sổ
# locked_after_post  : ô chỉ đọc sau khi vào sổ
# buttons_after_*    : nút (tên method) phải hiện / phải không có trên header
# expected_error     : đoạn thông báo Odoo phải hiện
# invalid_on_empty   : ô bị đánh dấu lỗi khi lưu form trống
# invalid_with_tax   : ô bị đánh dấu lỗi khi dòng đã có thuế
# bad_number         : giá trị Số hóa đơn sai
# days_before_lock   : ngày hóa đơn lùi bao nhiêu ngày trước ngày khóa sổ
CASE_DATA = {
    # Kế toán đi hết luồng: lập, vào sổ, đặt lại nháp, thử xóa, hủy.
    # Lúc lưu: 2 x 100.000 = 200.000 đ trước thuế; thuế theo thuế của sản phẩm trên dòng; tổng =
    # trước thuế + thuế. Sau khi vào sổ còn nợ đúng bằng tổng.
    "test_vendor_bill_post_and_cancel": {
        "state_after_save": "draft",
        "state_after_post": "posted",
        "state_after_reset": "draft",
        "state_after_cancel": "cancel",
        "payment_state_after_post": "not_paid",
        "locked_after_post": ["partner_id", "journal_id", "ref", "serial_no", "invoice_date", "date",
                              "partner_bank_id", "invoice_line_ids"],
        "buttons_after_post": {"visible": ["action_register_payment"], "hidden": ["button_cancel"]},
        "buttons_after_cancel": {"visible": ["button_draft"], "hidden": ["action_post"]},
        "expected_error": r"không được xóa bút toán khi đã phát sinh số",
    },
    # Kế toán bấm Lưu khi chưa nhập đủ ô bắt buộc.
    "test_required_fields_block_save": {
        "invalid_on_empty": ["description"],
        "invalid_with_tax": ["serial_no", "ref", "tax_description"],
    },
    # Kế toán gõ chữ vào Số hóa đơn.
    "test_invoice_number_must_be_numeric": {
        "bad_number": "ABC123",
        "expected_error": r"Số hóa đơn phải là số",
    },
    # Vào sổ khi quên Ngày hóa đơn.
    "test_post_without_invoice_date": {
        "expected_error": r"Phải có ngày hóa đơn",
    },
    # Giữ nguyên tài khoản mặc định của nhật ký, là tài khoản cha.
    "test_post_to_parent_account": {
        "expected_error": r"không thể hạch toán bút toán vào tài khoản cha",
    },
    # Quên phân bổ phân tích.
    "test_post_without_analytic": {
        "expected_error": r"phân phối phân tích 100%",
    },
    # Nhập hóa đơn của kỳ đã khóa sổ: Ngày hạch toán phải bị đẩy ra sau ngày khóa.
    "test_date_before_lock_date": {
        "days_before_lock": 16,
    },
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_vendor_bill_post_and_cancel": (
        "Lập, vào sổ và hủy hóa đơn mua", "Đi hết luồng chính và kiểm tra khóa ô, số chứng từ."),
    "test_required_fields_block_save": (
        "Ô bắt buộc", "Thiếu ô bắt buộc thì không lưu được."),
    "test_invoice_number_must_be_numeric": (
        "Số hóa đơn phải là số", "Số hóa đơn có chữ bị chặn."),
    "test_post_without_invoice_date": (
        "Thiếu Ngày hóa đơn", "Không vào sổ được khi thiếu Ngày hóa đơn."),
    "test_post_to_parent_account": (
        "Tài khoản cha", "Không vào sổ được vào tài khoản cha."),
    "test_post_without_analytic": (
        "Thiếu phân tích", "Không vào sổ được khi chưa phân bổ đủ 100%."),
    "test_date_before_lock_date": (
        "Ngày trước khóa sổ", "Ngày hạch toán tự chuyển ra sau ngày khóa sổ."),
}

# Ba case âm cùng lập nháp rồi bấm Xác Nhận và đọc lý do bị chặn (bước "Xác nhận và đọc thông báo").
FLOWS = {
    "test_vendor_bill_post_and_cancel": [
        "Lập hóa đơn mua", "Xác nhận vào sổ", "Đặt lại thành nháp", "Thử xóa", "Hủy hóa đơn"],
    "test_required_fields_block_save": ["Lưu form trống", "Lưu khi dòng có thuế"],
    "test_invoice_number_must_be_numeric": ["Nhập Số hóa đơn có chữ"],
    "test_post_without_invoice_date": ["Lưu nháp thiếu ngày", "Xác nhận và đọc thông báo"],
    "test_post_to_parent_account": ["Lưu nháp tài khoản cha", "Xác nhận và đọc thông báo"],
    "test_post_without_analytic": ["Lưu nháp thiếu phân tích", "Xác nhận và đọc thông báo"],
    "test_date_before_lock_date": ["Lưu nháp", "Nhập ngày thuộc kỳ đã khóa"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

MENU = "account_move"
DATE_FORMAT = "%d/%m/%Y"                  # how the vi_VN interface shows and reads a date
CENT = Decimal("0.01")
MESSAGES = ".o_notification:visible, .modal-body:visible"
LINES = ".o_field_widget[name='invoice_line_ids']"

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: hóa đơn mua hàng",
    subject="hóa đơn mua hàng (account.move)",
    stem="HuongDan_KeToan_account_move",
    cases=CASES,
    flows=FLOWS,
    notes=("Dữ liệu dùng để chụp là bản ghi có thật trên server test. Case luồng chính để lại "
           "một hóa đơn Đã hủy vì hệ thống không cho xóa bút toán đã có số.",),
)


# --------------------------------------------------------------------------
# Khung tài liệu và phiên đăng nhập
# --------------------------------------------------------------------------
@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file, ở đúng công ty ODOO_TEST_COMPANY.

    Tự dựng tham số trình duyệt từ ``odoo_settings`` thay vì dùng ``browser_type_launch_args`` /
    ``browser_context_args``: pytest-playwright ghi đè hai fixture đó và kéo theo ``playwright``
    đồng bộ, làm event loop module không khởi động được (RuntimeError "Runner.run() cannot be
    called from a running event loop" ở setup, như tests/ar_ap_reconciliation và
    tests/payment_dossier_dashboard đã né trước đó).
    """
    browser_type_launch_args: dict = {"headless": odoo_settings.headless, "slow_mo": odoo_settings.slow_mo}
    browser_context_args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        browser_type_launch_args["args"] = ["--start-maximized"]
        browser_context_args["no_viewport"] = True
    else:
        browser_context_args["viewport"] = viewport
    if odoo_settings.playwright_channel:
        browser_type_launch_args["channel"] = odoo_settings.playwright_channel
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
        if odoo_settings.test_company:
            await context.add_cookies([{"name": "cids", "value": odoo_settings.test_company,
                                        "url": config.base_url.rstrip("/")}])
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
    """Phiên đăng nhập chung; ảnh lỗi ghi vào results/<test>/."""
    session_ui.results_dir = artifact_dir(request, create=False)
    yield session_ui
    page = session_ui.page
    if page.is_closed():
        return
    if failed(request):
        await page.screenshot(path=str(artifact_dir(request) / "page-0.png"),
                              mask=[page.locator("input[type=password]")])


@pytest_asyncio.fixture(loop_scope="module")
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


# --------------------------------------------------------------------------
# Tầng dữ liệu: master data, mã nhận dạng, dọn dẹp
# --------------------------------------------------------------------------
@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def master(session_ui):
    """Bản ghi có sẵn mà các case dùng, hỏi lại Odoo một lần cho cả file."""
    data = OdooData(session_ui)
    settings = Settings.load()
    await session_ui.navigate("/web")
    await data.initialize_context()
    company = int(settings.test_company)

    async def pick(model, sheet, label, **options):
        return await live_data.choose_from_sheet(data, model, sheet, label=label, **options)

    sheet, label = SOURCE["partner_id"]
    vendor = await pick("res.partner", sheet, label,
                        where=lambda row: row.get("company_type") == "company",
                        domain=[("supplier_rank", ">", 0), ("active", "=", True)])
    sheet, label = SOURCE["product_id"]
    product = await pick("product.product", sheet, label, where=live_data.applied_tax,
                         domain=[("purchase_ok", "=", True), ("active", "=", True)])
    sheet, label = SOURCE["journal_id"]
    journal = await pick("account.journal", sheet, label, unique=False,
                         where=lambda row: row.get("code") == JOURNAL["code"],
                         domain=[("type", "=", JOURNAL["type"])], fields=["code"])
    analytic = {}
    for plan, sheet in ANALYTIC.items():
        chosen = await pick("account.analytic.account", sheet, f"Nhóm phân tích {plan}",
                            domain=[("plan_id", "=", plan)],
                            pool_domain=[("plan_id", "=", plan)], fields=["plan_id"])
        analytic[f"x_plan{plan}_id"] = chosen.name
    accounts = await data.call("account.account", "search_read",
                               [[("code", "=", ACCOUNT["code"]), ("company_id", "=", company),
                                 ("deprecated", "=", False)]], fields=["code"])
    if len(accounts) != 1:
        pytest.skip(f"Cần đúng một tài khoản {ACCOUNT['code']} ở công ty {company}, "
                    f"tìm thấy {len(accounts)}")
    lock = (await data.call("res.company", "read", [[company], ["fiscalyear_lock_date"]]))[0]
    print(f"  Dữ liệu: {vendor.name} | {product.name} | {journal.name} | {analytic}")
    return {"vendor": vendor.name, "product": product.name,
            "journal": {"id": journal.id, "code": journal.values["code"]},
            "account": accounts[0]["code"], "analytic": analytic,
            "lock_date": lock["fiscalyear_lock_date"]}


@pytest_asyncio.fixture(loop_scope="module")
async def data(ui, master):
    """Mã PWTEST- riêng cho từng case; sau case thì bỏ form dở và dọn chứng từ của mã đó."""
    test_data = OdooData(ui)
    await ui.navigate("/web")
    await test_data.initialize_context()
    yield test_data
    await close_dialogs(ui)
    await ui.discard_changes()
    await clean_test_bills(test_data)


async def bills_of(data):
    """Chứng từ mang mã của case này (mã nằm ở Diễn giải công nợ)."""
    return await data.records("account.move", [("description", "like", data.token)],
                              ["id", "name", "state", "payment_state", "amount_untaxed",
                               "amount_tax", "amount_total", "amount_residual", "date",
                               "invoice_date", "journal_id"])


async def only_bill(data):
    rows = await bills_of(data)
    assert len(rows) == 1, f"Mong đúng một hóa đơn mang mã {data.token}, có {rows}"
    return rows[0]


async def clean_test_bills(data):
    """Chưa từng vào sổ (số '/') thì xóa; đã có số thì chỉ hủy được."""
    for bill in await bills_of(data):
        if bill["state"] == "posted":
            await data._call_tolerate_empty_result("account.move", "button_draft", [[bill["id"]]])
        if bill["name"] in ("/", False):
            await data.call("account.move", "unlink", [[bill["id"]]])
        elif bill["state"] != "cancel":
            await data._call_tolerate_empty_result("account.move", "button_cancel", [[bill["id"]]])
            print(f"  Còn lại trên server (đã hủy, không xóa được): {bill['name']} id={bill['id']}")


def text_of(data, key):
    """Chữ ghi vào hóa đơn, mang mã của lần chạy."""
    return f"{data.token} {TEXT[key]}"


# --------------------------------------------------------------------------
# Tầng thao tác giao diện
# --------------------------------------------------------------------------
def widget(ui, name):
    return ui.page.locator(f".o_form_view .o_field_widget[name='{name}']:visible").first


async def type_in(ui, name, value):
    control = widget(ui, name).locator("input, textarea").first
    await control.fill(value)
    await control.press("Tab")
    await ui.wait.for_all()


async def field_text(ui, name):
    box = widget(ui, name)
    control = box.locator("input")
    if await control.count():
        return (await control.first.input_value()).strip()
    return (await box.inner_text()).strip()


async def open_new_bill(ui):
    # Tải mới trang trước khi mở menu: đổi hash trong cùng trang đôi khi không mở được danh sách.
    await ui.page.goto("about:blank")
    await open_menu(ui, MENU)
    await ui.click_create()
    await expect(widget(ui, "description")).to_be_visible()


async def add_line(ui, data, master, *, account=True, analytic=False):
    """Thêm một dòng. `account=True`: chọn sản phẩm rồi đặt tài khoản con. `account=False`: không
    chọn sản phẩm, để dòng giữ tài khoản mặc định của nhật ký."""
    await ui.page.locator(f"{LINES} .o_field_x2many_list_row_add a").first.click()
    row = ui.page.locator(f"{LINES} .o_selected_row").first
    await row.wait_for()
    if account:
        await ui.fill_many2one("product_id", master["product"], within=row)
        # Khớp đúng mã, gõ lại nếu dòng bị vẽ lại (xem am_common.pick_account).
        await am.pick_account(ui, row, master["account"])
    else:
        await row.locator("[name='name'] textarea, [name='name'] input").first.fill(
            text_of(data, "line_name"))
    for name, value in (("quantity", QUANTITY), ("price_unit", PRICE_UNIT)):
        control = row.locator(f"[name='{name}'] input")
        await control.fill(str(value))
        await control.press("Tab")
        await ui.wait.for_all()
    if analytic:
        row = ui.page.locator(f"{LINES} .o_selected_row").first
        if not await row.count():
            await ui.page.locator(f"{LINES} .o_data_row td[name='analytic_distribution']").first.click()
        await ui.fill_analytic_distribution("analytic_distribution", master["analytic"], within=row)


async def fill_bill(ui, data, master, *, invoice_date=True, account=True, analytic=False, number=None):
    """Điền một hóa đơn mua đủ ô bắt buộc; các cờ cho phép bỏ đúng thứ case muốn thiếu."""
    await ui.fill_many2one("partner_id", master["vendor"])
    await type_in(ui, "serial_no", SERIAL_NO)
    await type_in(ui, "ref", number or REF_PREFIX + str(uuid4().int)[:REF_DIGITS])
    await type_in(ui, "description", text_of(data, "description"))
    if invoice_date:
        # The accounting date of a new bill is the server's today.
        await type_in(ui, "invoice_date", await field_text(ui, "date"))
    await add_line(ui, data, master, account=account, analytic=analytic)
    await type_in(ui, "tax_description", text_of(data, "tax_description"))


async def click_save(ui):
    await ui.page.locator(".o_form_button_save:visible").first.click()
    await ui.wait.for_all()


async def save_draft(ui, data):
    await click_save(ui)
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    bill = await only_bill(data)
    assert bill["state"] == "draft" and bill["name"] == "/", bill
    return bill


def status_button(ui, method):
    return ui.page.locator(f".o_statusbar_buttons button[name='{method}']:visible")


async def press(ui, method):
    await status_button(ui, method).first.click()
    await ui.wait.for_all()


async def post_bill(ui):
    await am.guard_post(ui)
    await press(ui, "action_post")


async def reset_to_draft(ui):
    await press(ui, "button_draft")


async def cancel_bill(ui):
    await press(ui, "button_cancel")


async def expect_buttons(ui, buttons):
    """`buttons` = {"visible": [...], "hidden": [...]} theo tên method."""
    for method in buttons.get("visible", []):
        await expect(status_button(ui, method).first).to_be_visible()
    for method in buttons.get("hidden", []):
        await expect(status_button(ui, method)).to_have_count(0)


async def expect_locked(ui, names):
    for name in names:
        await expect(widget(ui, name)).to_have_class(re.compile(r"\bo_readonly_modifier\b"))


async def expect_invalid(ui, names):
    for name in names:
        await expect(widget(ui, name)).to_have_class(re.compile(r"\bo_field_invalid\b"))


async def expect_message(ui, pattern):
    message = ui.page.locator(MESSAGES).filter(has_text=re.compile(pattern, re.IGNORECASE))
    await expect(message.first).to_be_visible(timeout=30000)


async def close_dialogs(ui):
    for _ in range(3):
        if not await ui.page.locator(".modal-dialog:visible").count():
            return
        await ui.page.keyboard.press("Escape")
        await ui.page.wait_for_timeout(500)


async def attempt_delete(ui, pattern):
    """Bấm Xóa trong menu Hành động, xác nhận, và đợi đúng thông báo từ chối."""
    menu = await ui.open_action_menu()
    await menu.get_by_text(DELETE_LABEL, exact=True).first.click()
    await ui.page.locator(".modal-dialog:visible").last.get_by_role(
        "button", name=CONFIRM_DELETE_LABEL).click()
    await expect_message(ui, pattern)


async def wait_state(data, state):
    for _ in range(40):
        bill = await only_bill(data)
        if bill["state"] == state:
            return bill
        await data.ui.page.wait_for_timeout(500)
    raise AssertionError(f"Hóa đơn không sang trạng thái {state}: {bill}")


async def blocked_post(ui, data, guide, pattern):
    """Bấm Xác Nhận, đợi đúng thông báo chặn, và hóa đơn phải còn nháp chưa có số."""
    await guide.step(ui, "Xác nhận và đọc thông báo", "Bấm Xác Nhận, đọc lý do bị chặn.")
    await post_bill(ui)
    await expect_message(ui, pattern)
    await guide.shot(ui)
    bill = await only_bill(data)
    assert bill["state"] == "draft" and bill["name"] == "/", bill


# --------------------------------------------------------------------------
# Tầng đối chiếu
# --------------------------------------------------------------------------
async def expected_amounts(data, bill):
    """Tiền tính tay từ số lượng, đơn giá và thuế mà form đã gán cho dòng của hóa đơn."""
    lines = await data.records("account.move.line",
                               [("move_id", "=", bill["id"]), ("display_type", "=", "product")],
                               ["tax_ids"])
    assert len(lines) == 1, f"Hóa đơn test phải có đúng 1 dòng sản phẩm, có {len(lines)}"
    taxes = await data.call("account.tax", "read", [lines[0]["tax_ids"], ["amount", "price_include"]])
    if any(tax["price_include"] for tax in taxes):
        pytest.skip("Thuế của sản phẩm đã gồm trong giá: phép tính tay của case này không áp dụng")
    untaxed = QUANTITY * PRICE_UNIT
    tax = sum((untaxed * Decimal(str(t["amount"])) / 100 for t in taxes), Decimal(0))
    return {"amount_untaxed": untaxed.quantize(CENT), "amount_tax": tax.quantize(CENT),
            "amount_total": (untaxed + tax).quantize(CENT)}


async def assert_bill(ui, data, master, *, state):
    """Hóa đơn test ở đúng trạng thái, đúng nhật ký, và tiền khớp ở cả database lẫn trên form."""
    bill = await only_bill(data)
    assert bill["state"] == state, f"Hóa đơn đang ở trạng thái {bill['state']}, cần {state}"
    assert bill["journal_id"][0] == master["journal"]["id"], bill["journal_id"]
    expected = await expected_amounts(data, bill)
    displayed = await displayed_amounts(ui)
    for field, value in expected.items():
        stored = Decimal(str(bill[field])).quantize(CENT)
        assert stored == value, f"Hóa đơn đã lưu có {field} = {bill[field]}, cần {value}"
        assert field in displayed, f"Form hóa đơn không hiển thị {field}"
        assert displayed[field] == value, f"Form hiển thị {displayed[field]} cho {field}, cần {value}"
    return bill


# --------------------------------------------------------------------------
# Test case
# --------------------------------------------------------------------------
async def test_vendor_bill_post_and_cancel(ui, data, master, guide):
    case = CASE_DATA["test_vendor_bill_post_and_cancel"]

    await guide.step(ui, "Lập hóa đơn mua", "Chọn nhà cung cấp, nhập số hóa đơn, một dòng có phân bổ.")
    await open_new_bill(ui)
    await fill_bill(ui, data, master, analytic=True)
    await save_draft(ui, data)
    await assert_bill(ui, data, master, state=case["state_after_save"])
    await guide.shot(ui)

    await guide.step(ui, "Xác nhận vào sổ", "Bấm Xác Nhận: hóa đơn được cấp số và khóa các ô.")
    await post_bill(ui)
    await wait_state(data, case["state_after_post"])
    bill = await assert_bill(ui, data, master, state=case["state_after_post"])
    number = bill["name"]
    assert master["journal"]["code"] in number, number
    assert bill["payment_state"] == case["payment_state_after_post"], bill
    assert Decimal(str(bill["amount_residual"])) == Decimal(str(bill["amount_total"])), bill
    await expect_buttons(ui, case["buttons_after_post"])
    await expect_locked(ui, case["locked_after_post"])
    await guide.shot(ui)

    await guide.step(ui, "Đặt lại thành nháp", "Hóa đơn về nháp nhưng vẫn giữ số.")
    await reset_to_draft(ui)
    bill = await wait_state(data, case["state_after_reset"])
    assert bill["name"] == number, f"Số đổi từ {number} thành {bill['name']}"
    await guide.shot(ui)

    await guide.step(ui, "Thử xóa", "Hóa đơn đã có số thì không xóa được.")
    await attempt_delete(ui, case["expected_error"])
    await guide.shot(ui)
    await close_dialogs(ui)
    await only_bill(data)

    await guide.step(ui, "Hủy hóa đơn", "Bấm Hủy: đây là cách dọn duy nhất.")
    await cancel_bill(ui)
    bill = await wait_state(data, case["state_after_cancel"])
    assert bill["name"] == number, bill
    await expect_buttons(ui, case["buttons_after_cancel"])
    await guide.shot(ui)
    print(f"  Còn lại trên server (đã hủy): {number} id={bill['id']}")


async def test_required_fields_block_save(ui, data, master, guide):
    case = CASE_DATA["test_required_fields_block_save"]

    await guide.step(ui, "Lưu form trống", "Bấm Lưu khi chưa nhập gì.")
    await open_new_bill(ui)
    await click_save(ui)
    await expect_invalid(ui, case["invalid_on_empty"])
    await guide.shot(ui)

    await guide.step(ui, "Lưu khi dòng có thuế", "Nhập diễn giải và một dòng có thuế rồi Lưu.")
    await type_in(ui, "description", text_of(data, "description"))
    await add_line(ui, data, master, account=False)
    await click_save(ui)
    await expect_invalid(ui, case["invalid_with_tax"])
    await guide.shot(ui)
    assert not await bills_of(data), "Hóa đơn thiếu ô bắt buộc vẫn được lưu"


async def test_invoice_number_must_be_numeric(ui, data, master, guide):
    case = CASE_DATA["test_invoice_number_must_be_numeric"]

    await guide.step(ui, "Nhập Số hóa đơn có chữ", "Gõ chữ vào Số hóa đơn rồi Lưu.")
    await open_new_bill(ui)
    await fill_bill(ui, data, master, number=case["bad_number"])
    await click_save(ui)
    await expect_message(ui, case["expected_error"])
    await guide.shot(ui)
    assert not await bills_of(data), "Số hóa đơn có chữ vẫn được lưu"


async def test_post_without_invoice_date(ui, data, master, guide):
    case = CASE_DATA["test_post_without_invoice_date"]

    await guide.step(ui, "Lưu nháp thiếu ngày", "Nhập đủ ô, để trống Ngày hóa đơn, Lưu.")
    await open_new_bill(ui)
    await fill_bill(ui, data, master, invoice_date=False)
    await save_draft(ui, data)
    await guide.shot(ui)
    await blocked_post(ui, data, guide, case["expected_error"])


async def test_post_to_parent_account(ui, data, master, guide):
    case = CASE_DATA["test_post_to_parent_account"]

    await guide.step(ui, "Lưu nháp tài khoản cha", "Giữ tài khoản mặc định của nhật ký.")
    await open_new_bill(ui)
    # Chỉ sai đúng một quy tắc: có ngày, có phân bổ, chỉ tài khoản là tài khoản cha.
    await fill_bill(ui, data, master, account=False, analytic=True)
    await save_draft(ui, data)
    await guide.shot(ui)
    await blocked_post(ui, data, guide, case["expected_error"])


async def test_post_without_analytic(ui, data, master, guide):
    case = CASE_DATA["test_post_without_analytic"]

    await guide.step(ui, "Lưu nháp thiếu phân tích", "Nhập đủ ô nhưng không phân bổ phân tích.")
    await open_new_bill(ui)
    await fill_bill(ui, data, master)
    await save_draft(ui, data)
    await guide.shot(ui)
    await blocked_post(ui, data, guide, case["expected_error"])


async def test_date_before_lock_date(ui, data, master, guide):
    case = CASE_DATA["test_date_before_lock_date"]
    if not master["lock_date"]:
        pytest.skip("Công ty test chưa khóa sổ (fiscalyear_lock_date trống)")
    lock = datetime.strptime(master["lock_date"], "%Y-%m-%d")
    old = lock - timedelta(days=case["days_before_lock"])

    await guide.step(ui, "Lưu nháp", "Lập một hóa đơn nháp bình thường.")
    await open_new_bill(ui)
    await fill_bill(ui, data, master)
    await save_draft(ui, data)
    await guide.shot(ui)

    await guide.step(ui, "Nhập ngày thuộc kỳ đã khóa", "Đổi Ngày hóa đơn về trước ngày khóa sổ.")
    await type_in(ui, "invoice_date", old.strftime(DATE_FORMAT))
    accounting = datetime.strptime(await field_text(ui, "date"), DATE_FORMAT)
    assert accounting > lock, f"Ngày hạch toán {accounting:%d/%m/%Y} vẫn nằm trong kỳ đã khóa"
    await guide.shot(ui)
