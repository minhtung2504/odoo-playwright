"""Nhóm 9 "Báo cáo thuế": mỗi báo cáo một case, xem và in theo từng kỳ, đo thời gian.

Kịch bản: bao_cao_thue.md cùng thư mục. Danh sách báo cáo: tests/02_frm_bao_cao/README.md.
File này tự chứa toàn bộ phần chạy (như bao_cao_tai_chinh/test_bao_cao_tai_chinh.py): đăng
nhập, đo giờ, ảnh khoanh đỏ, ghi lỗi, và các bước của từng báo cáo. Mỗi hàm test_* ở cuối
file là các bước của đúng một báo cáo: báo cáo nào khác đi thì sửa hàm đó.

Quy tắc: một lần bấm "Xem báo cáo" hoặc "In" quá 2 phút là không đạt. Nút hỏng thì ghi kỳ,
nút, thông báo, ảnh rồi làm tiếp nút khác; với kỳ lũy kế, không bấm lại nút đó ở kỳ dài hơn.
Riêng file tải về sai tên: ghi lỗi nhưng vẫn đo tiếp các kỳ sau.
Case đỏ nếu có ghi lỗi. Test chỉ xem và xuất file, không tạo/sửa/xoá bản ghi.

LỖI ĐANG MỞ: xem mục 4 của bao_cao_thue.md (theo lần chạy gần nhất).
ĐỪNG SỬA TEST ĐỂ NÓ XANH.

Công ty test là CC1 (company_id = 1, cookie `cids` đặt trong fixture `session_ui`).

Chạy trực tiếp:  python tests/02_frm_bao_cao/bao_cao_thue/test_bao_cao_thue.py  (thêm -k <tên> để
chạy riêng một báo cáo). Ảnh và tài liệu Word ở tests/02_frm_bao_cao/bao_cao_thue/results/.
"""
# ruff: noqa: E402  (khối launcher dưới đây phải chạy trước phần import chỉ dùng cho test)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # chạy như script thì package chưa có trên sys.path
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import re
import time
import unicodedata
from datetime import date
from io import BytesIO

import openpyxl
import pytest
import pytest_asyncio
from playwright.async_api import Error as PlaywrightError
from playwright.async_api import TimeoutError as PlaywrightTimeoutError
from playwright.async_api import async_playwright

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import OdooConfig
from odoo_playwright.testing.account_reports import visible
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.report_wizards import (
    ERROR_DIALOG,
    LateFileError,
    ReportError,
    choose_option,
    choose_radio,
    close_error,
    open_wizard,
    press_button,
    revive_page,
    widget,
)
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán thuế xem và in bảng kê hóa đơn mua vào, bán ra theo từng quý.
#
# --- 1. MASTER DATA (không tạo dữ liệu nền) ----------------------------------------------
# Không tạo bản ghi nào.
# action là id đã xác minh trên integration ngày 12/12/2026. *_button là tên kỹ thuật
# của nút trên hộp thoại. screen_title, file_stub, check_label lấy từ lần khảo sát màn
# hình 13/12/2026: tiêu đề phải thấy, chuỗi phải có trong tên file, dòng số liệu đem so
# giữa kỳ đầu và kỳ cuối (không khai check_label thì so toàn bộ số tiền).
# Năm đem thử: từ tháng 5 là năm nay (Quý 1 đã qua và đã có phát sinh sau Quý 1); trước đó là
# năm trước — đầu năm, kỳ Quý 1 và cả năm ra cùng số liệu, và chưa có phát sinh để chọn dữ liệu.
TODAY = date.today()
YEAR = TODAY.year if TODAY.month >= 5 else TODAY.year - 1
QUARTER_PERIODS = [("Quý 1", f"01/01/{YEAR}", f"31/03/{YEAR}"),
                   ("Quý 2", f"01/04/{YEAR}", f"30/06/{YEAR}"),
                   ("Quý 3", f"01/07/{YEAR}", f"30/09/{YEAR}"),
                   ("Quý 4", f"01/10/{YEAR}", f"31/12/{YEAR}")]
QUARTER_NUMBERS = {"Quý 1": "I", "Quý 2": "II", "Quý 3": "III", "Quý 4": "IV"}

REPORTS = {
    "mua_vao_01_2": dict(title="Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT)",
        menu="Báo cáo thuế", action=2344, periods="quarter", view_button="action_open_report",
        pdf_button="print_purchase_pdf", excel_button="print_purchase",
        screen_title="Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)",
        file_stub="Bảng kê hóa đơn mua vào",
        check_label="Tổng số thuế GTGT của hàng hóa, dịch vụ mua vào"),
    "ban_ra_01_1": dict(title="Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT)", menu="Báo cáo thuế",
        action=2343, periods="quarter", view_button="action_open_report",
        pdf_button="print_sale_pdf", excel_button="print_sale",
        screen_title="Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)",
        file_stub="Bảng kê hóa đơn bán ra",
        check_label="Tổng số thuế GTGT của hàng hóa, dịch vụ bán ra"),
    "mua_vao_tt89": dict(title="Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)",
        menu="Báo cáo thuế", action=4265, periods="quarter", excel_button="print_purchase",
        file_stub="mua vào 01_GTGT-TT89"),
    "ban_ra_tt89": dict(title="Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)",
        menu="Báo cáo thuế", action=4469, periods="quarter", excel_button="print_sale",
        file_stub="bán ra 01_GTGT-TT89"),
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----------------------------------------------------------
# report : khoá trong REPORTS ở trên
CASE_DATA = {
    "test_mua_vao_01_2": {"report": "mua_vao_01_2"},
    "test_ban_ra_01_1": {"report": "ban_ra_01_1"},
    "test_mua_vao_tt89": {"report": "mua_vao_tt89"},
    "test_ban_ra_tt89": {"report": "ban_ra_tt89"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ---
CASES = {
    "test_mua_vao_01_2": (
        '"Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT)": xem, in PDF, in Excel theo từng quý',
        'Báo cáo "Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT)": xem báo cáo, in pdf, in excel '
        'cho từng kỳ (Quý 1, Quý 2, Quý 3, Quý 4). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_ban_ra_01_1": (
        '"Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT)": xem, in PDF, in Excel theo từng quý',
        'Báo cáo "Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT)": xem báo cáo, in pdf, in excel '
        'cho từng kỳ (Quý 1, Quý 2, Quý 3, Quý 4). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_mua_vao_tt89": (
        '"Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)": in Excel theo từng quý',
        'Báo cáo "Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)": in excel cho từng kỳ '
        '(Quý 1, Quý 2, Quý 3, Quý 4). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_ban_ra_tt89": (
        '"Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)": in Excel theo từng quý',
        'Báo cáo "Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)": in excel cho từng kỳ '
        '(Quý 1, Quý 2, Quý 3, Quý 4). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
}


def steps(periods, *buttons):
    """Tên các bước của một case: mỗi kỳ làm lần lượt các nút."""
    return [f"{button} ({name})" for name, _, _ in periods for button in buttons]


FLOWS = {
    "test_mua_vao_01_2": steps(QUARTER_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_ban_ra_01_1": steps(QUARTER_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_mua_vao_tt89": steps(QUARTER_PERIODS, "In Excel"),
    "test_ban_ra_tt89": steps(QUARTER_PERIODS, "In Excel"),
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Một báo cáo nhiều kỳ, mỗi thao tác tối đa 2 phút, nên một case có thể chạy lâu.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(3600),
              pytest.mark.asyncio(loop_scope="module")]

PERFORMANCE_LIMIT_S = 120  # quá 2 phút cho một lần "Xem báo cáo" hoặc "In" là không đạt
TIMEOUT_MS = PERFORMANCE_LIMIT_S * 1000
ACTION_NAMES = {"view": "Xem báo cáo", "pdf": "In PDF", "excel": "In Excel"}
# Đuôi file và mấy byte đầu của file thật: trang lỗi HTML lưu thành file sẽ không khớp.
FILE_HEADS = {"pdf": ((".pdf",), (b"%PDF",)),
              "excel": ((".xlsx", ".xls"), (b"PK", b"\xd0\xcf"))}
AMOUNT_RE = re.compile(r"-?\d{1,3}(?:[.,]\d{3})+")  # số tiền có dấu ngăn nghìn
# Wizard được mở khi đang đứng ở màn hình này; tên nó còn trên đường dẫn nên giấu đi khi chụp ảnh.
BASE_TITLE = "Sổ theo dõi công cụ dụng cụ"
HIDE_BASE_CRUMB = """title => document.querySelectorAll('.o_control_panel a, .o_control_panel li')
    .forEach(node => { if (node.textContent.trim() === title) node.style.display = 'none'; })"""

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Báo cáo thuế",
    subject="kế toán thuế xem và in bảng kê hóa đơn mua vào, bán ra theo từng quý",
    stem="HuongDan_BaoCao_bao_cao_thue",
    cases=CASES,
    flows=FLOWS,
    keep_previous=True,  # chạy lại riêng case lỗi (-k) thì Word vẫn giữ các báo cáo khác
    notes=("Ảnh chụp dùng dữ liệu kế toán thật trên hệ thống; test chỉ xem và xuất file.",),
)


# -------------------------------------------------------------------------------------
#  Phiên đăng nhập và tài liệu hướng dẫn
# -------------------------------------------------------------------------------------
@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(browser_type_launch_args, browser_context_args, odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file, ở đúng công ty CC1 (cookie `cids`)."""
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
    """Phiên đăng nhập chung cho cả file; ảnh lỗi ghi vào results/<test>/."""
    session_ui.results_dir = artifact_dir(request, create=False)
    yield session_ui
    page = session_ui.page
    if not page.is_closed() and failed(request):
        await page.screenshot(path=str(artifact_dir(request) / "page-0.png"),
                              mask=[page.locator("input[type=password]")])


@pytest_asyncio.fixture(loop_scope="module")
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


# -------------------------------------------------------------------------------------
#  Đo giờ, kiểm file tải về, ảnh chụp
# -------------------------------------------------------------------------------------
async def timed(what, action):
    """Bấm một nút và tính giờ; quá 2 phút là không đạt, dù kết thúc kiểu gì."""
    started = time.monotonic()
    timed_out = False
    try:
        result = await action
    except LateFileError as error:
        print(f"[PERF] {what}: {time.monotonic() - started:.2f}s (file về muộn)", flush=True)
        raise error
    except ReportError as error:  # hệ thống báo lỗi: giữ nguyên thông báo, kể cả khi quá 2 phút
        elapsed = time.monotonic() - started
        print(f"[PERF] {what}: {elapsed:.2f}s (hệ thống báo lỗi)", flush=True)
        if elapsed >= PERFORMANCE_LIMIT_S:
            raise ReportError(f"{error} (sau {elapsed:.0f}s, quá 2 phút — không đạt)") from error
        raise
    except (PlaywrightTimeoutError, AssertionError):
        if time.monotonic() - started < PERFORMANCE_LIMIT_S - 1:
            raise
        result, timed_out = None, True
    elapsed = time.monotonic() - started
    print(f"[PERF] {what}: {elapsed:.2f}s{' (quá hạn)' if timed_out else ''}", flush=True)
    assert not timed_out, "Chờ quá 2 phút vẫn chưa có kết quả — không đạt"
    assert elapsed < PERFORMANCE_LIMIT_S, f"Mất {elapsed:.1f}s, quá 2 phút — không đạt"
    return result


def short(error):
    if "crashed" in str(error):
        return "Tab trình duyệt bị sập khi đang xử lý báo cáo (dữ liệu quá lớn) — không đạt"
    return " ".join(str(error).split("Call log:")[0].split())[:300]


def plain(text):
    return " ".join(unicodedata.normalize("NFC", text).lower().split())


async def check_file(download, kind):
    """File tải về phải là PDF / Excel thật của đúng báo cáo, không rỗng, không phải trang lỗi."""
    suffixes, heads = FILE_HEADS[kind]
    name = download.suggested_filename
    assert name.lower().endswith(suffixes), f'File tải về "{name}" phải có đuôi {suffixes[0]}'
    content = Path(await download.path()).read_bytes()
    assert content.startswith(heads), f'File "{name}" rỗng hoặc không đúng định dạng'
    print(f"[FILE] {name}: {len(content)} byte", flush=True)
    return content


async def shot(ui, guide, marks, caption=""):
    """Ảnh khoanh đỏ cho Word; ảnh hỏng không được làm mất lỗi đang ghi."""
    try:
        if ui.page.url and "4884" not in ui.page.url:
            await ui.page.evaluate(HIDE_BASE_CRUMB, BASE_TITLE)
        await guide.shot(ui, marks=marks, caption=caption)
    except PlaywrightError as error:
        print(f"[STEP] không chụp được màn hình: {str(error)[:120]}", flush=True)


def figure_after(text, label, occurrence=1):
    """Số tiền thứ `occurrence` sau dòng `label` (-1 = cột cuối của dòng đó); không có thì None."""
    text = unicodedata.normalize("NFC", text)
    if hasattr(label, "search"):
        match = label.search(text)
        start = match.end() if match else -1
    else:
        found = text.find(label)
        start = found + len(label) if found >= 0 else -1
    if start < 0:
        return None
    if occurrence < 0:
        figures = AMOUNT_RE.findall(text[start:].split("\n", 1)[0])
        return figures[occurrence] if len(figures) >= -occurrence else None
    figures = AMOUNT_RE.findall(text[start:start + 600])
    return figures[occurrence - 1] if len(figures) >= occurrence else None


def excel_figures(content):
    """Mọi số khác 0 trong file .xlsx, để so các kỳ với nhau khi báo cáo không có màn hình."""
    book = openpyxl.load_workbook(BytesIO(content), read_only=True, data_only=True)
    return [value for sheet in book for row in sheet.iter_rows(values_only=True) for value in row
            if isinstance(value, int | float) and not isinstance(value, bool) and value]


def period_text(name, from_date, to_date):
    return f"{name} (Từ {from_date} đến {to_date})" if from_date else f"{name} (Tính đến {to_date})"


# -------------------------------------------------------------------------------------
#  Một báo cáo đang chạy qua các kỳ: ghi lỗi, bỏ qua nút đã hỏng, giữ số liệu từng kỳ
# -------------------------------------------------------------------------------------
class Run:
    def __init__(self, ui, guide, report):
        self.ui, self.guide, self.report = ui, guide, report
        self.dead = {}  # nút -> kỳ đầu tiên nó hỏng
        self.amounts = {}  # kỳ -> số liệu của kỳ đó
        self.lost_screen = False  # tab đã thay: màn hình báo cáo đang đứng không còn

    async def press(self, action, button, mark, operation, check=None):
        """Một lần bấm có tính giờ; hỏng thì ghi kỳ, nút, thông báo, ảnh. True khi đạt."""
        what = f'Nút "{button}"'
        try:
            result = await timed(what, operation())
            if check:
                await check(result)
            return True
        except (PlaywrightError, AssertionError) as error:
            self.guide.add_error(short(error))
            print(f"[LỖI] {self.guide.where[0]} — {what}: {short(error)}", flush=True)
            self.dead.setdefault(action, self.guide.where[0])
            if await revive_page(self.ui):  # tab treo: không còn gì để chụp
                self.lost_screen = True
                return False
            dialog = self.ui.page.locator(ERROR_DIALOG)
            if await dialog.count():  # hộp thoại lỗi che nút: khoanh chính hộp thoại
                mark = dialog
            await shot(self.ui, self.guide, [mark],
                       f"MÀN HÌNH LÚC LỖI — kỳ {self.guide.where[0]}, nút \"{button}\".")
            try:
                await close_error(self.ui.page)
            except PlaywrightError:
                pass  # tab đã sập: revive_page mở tab khác ở bước sau
            return False

    def skip(self, action):
        """Kỳ lũy kế: nút đã hỏng ở kỳ ngắn hơn thì không bấm lại ở kỳ dài hơn."""
        if action in self.dead and self.report["periods"] == "range":
            print(f"[BỎ QUA] {ACTION_NAMES[action]}: đã lỗi từ kỳ {self.dead[action]}", flush=True)
            return True
        return False

    def finish(self):
        """Case đỏ nếu có bất kỳ lỗi nào đã ghi."""
        if self.guide.errors:
            lines = [f"{item['period']} — nút \"{item['button']}\": {item['error']}"
                     for item in self.guide.errors]
            raise AssertionError(
                f"{len(lines)} lỗi ở \"{self.report['title']}\": " + " || ".join(lines))

    async def check_file_name(self, name, button, mark):
        """Tên file phải cho biết đúng báo cáo. Sai thì ghi lỗi, nhưng vẫn đo tiếp các kỳ sau."""
        stub = self.report.get("file_stub", "")
        # "l10n_..." là tên kỹ thuật của module: người dùng không biết đó là báo cáo nào.
        if not name.startswith("l10n_") and plain(stub) in plain(name):
            return
        problem = f'Tên file "{name}" không cho biết đúng báo cáo'
        if stub:
            problem += f' (cần chứa "{stub}")'
        self.guide.add_error(problem)
        print(f'[LỖI] {self.guide.where[0]} — Nút "{button}": {problem}', flush=True)
        await shot(self.ui, self.guide, [mark],
                   f'MÀN HÌNH LÚC LỖI — kỳ {self.guide.where[0]}, nút "{button}": {problem}.')

    async def download(self, action, button, mark, start, figures_of=""):
        """Bấm nút in có tính giờ; phải ra đúng loại file của đúng báo cáo.

        `figures_of` là tên kỳ: báo cáo không có màn hình số liệu thì so kỳ qua file Excel.
        """
        async def check(file):
            content = await check_file(file, action)
            await self.check_file_name(file.suggested_filename, button, mark)
            if figures_of and content.startswith(b"PK"):
                self.amounts[figures_of] = excel_figures(content)
                assert self.amounts[figures_of], "File Excel không có số liệu nào — báo cáo trống"

        return await self.press(action, button, mark, start, check=check)

    async def compare_periods(self, toggle=None):
        """Kỳ đầu và kỳ cuối không được ra số giống hệt nhau (bộ lọc kỳ phải có tác dụng)."""
        if len(self.amounts) < 2 or self.report.get("static_amounts"):
            return
        items = list(self.amounts.items())
        (first, before), (last, after) = items[0], items[-1]
        if before and before == after:
            self.guide.at(f"{first} so với {last}", "Bộ lọc kỳ")
            self.guide.add_error(f"Số tiền trên báo cáo của {first} và {last} giống hệt nhau — "
                                 "bộ lọc kỳ có thể không có tác dụng")
            print(f"[LỖI] {first} so với {last} — Bộ lọc kỳ: số liệu giống hệt nhau", flush=True)
            await shot(self.ui, self.guide, [toggle] if toggle else [],
                       "MÀN HÌNH LÚC LỖI: số liệu không đổi theo kỳ.")

    async def read_screen(self, name, when):
        """Màn hình đúng báo cáo và có số liệu; giữ số liệu để so giữa các kỳ."""
        report, guide = self.report, self.guide
        text = await self.ui.page.locator(".o_action_manager").inner_text()
        title, label = report.get("screen_title"), report.get("check_label")
        problems = []
        if title and plain(title) not in plain(text):
            problems.append(f'Màn hình không ghi tiêu đề "{title}"')
        if label:
            shown = report.get("check_name", getattr(label, "pattern", label))
            figure = figure_after(text, label, report.get("check_occurrence", 1))
            if figure is None:
                problems.append(f'Không có số liệu ở dòng "{shown}" — báo cáo trống/thiếu dòng')
            else:
                self.amounts[name] = [figure]
                print(f"[SỐ] {name}: {shown} = {figure}", flush=True)
        else:
            self.amounts[name] = AMOUNT_RE.findall(text)
            if not self.amounts[name]:
                problems.append("Báo cáo không có số liệu nào")
        for problem in problems:
            guide.at(when, "Kiểm tra số liệu")
            guide.add_error(problem)
            print(f"[LỖI] {when} — Kiểm tra số liệu: {problem}", flush=True)
            await shot(self.ui, guide, [], f"MÀN HÌNH LÚC LỖI — {problem}.")

    def data_marks(self):
        """Dòng đối chiếu được khoanh trong ảnh kết quả."""
        mark = self.report.get("check_mark", self.report.get("check_label"))
        return [self.ui.page.get_by_text(mark).first] if mark else []

    def data_caption(self):
        label = self.report.get("check_label")
        if not label:
            return ""
        shown = self.report.get("check_name", getattr(label, "pattern", label))
        return f', dòng đối chiếu "{shown}" (2)'

    async def wizard_step(self, action, name, when, conditions):
        """Mở hộp thoại, nhập điều kiện, chụp ảnh. Trả về (nút, tên nút) hoặc None nếu lỗi."""
        ui, guide, report = self.ui, self.guide, self.report
        await revive_page(ui)
        await guide.step(ui, f"{ACTION_NAMES[action]} ({name})", "Mở wizard và nhập điều kiện.")
        guide.at(when, "Mở wizard / nhập điều kiện")
        try:
            wizard, marks, said = await conditions()
            button = wizard.locator(f"button[name='{report[action + '_button']}']").first
            label = " ".join((await button.inner_text()).split())
        except (PlaywrightError, AssertionError) as error:
            guide.add_error(f"Không mở hoặc không nhập được điều kiện: {short(error)}")
            print(f"[LỖI] {when} — nhập điều kiện: {short(error)}", flush=True)
            await shot(ui, guide, [], "MÀN HÌNH LÚC LỖI khi nhập điều kiện.")
            self.dead.setdefault(action, when)
            return None
        how = [f'B1: Vào Kế toán > Báo cáo > {report["menu"]} > "{report["title"]}".']
        how += [f"B{n}: {text}" for n, text in enumerate(said, 2)]
        how.append(f'B{len(said) + 2}: Bấm "{label}" ({len(marks) + 1}).')
        guide.set_how("\n".join(how))
        guide.at(when, label)
        await shot(ui, guide, [*marks, button])
        return button, label

    async def wizard_view(self, name, when, from_date, to_date, conditions):
        """Bấm nút xem trên hộp thoại (tính giờ) rồi kiểm báo cáo mở ra đúng kỳ."""
        ui, guide = self.ui, self.guide
        ready = await self.wizard_step("view", name, when, conditions)
        if ready is None:
            return False
        self.lost_screen = False  # open_wizard vừa dựng màn hình mới: in được lại sau khi xem
        button, label = ready
        passed = await self.press(
            "view", label, ui.page.locator(".o_notification"),
            lambda: press_button(ui, button, expect_download=False, timeout=TIMEOUT_MS))
        if passed:
            period = f"Từ {from_date} đến {to_date}"
            try:
                await visible(ui.page.get_by_text(period), timeout=10_000)
                await shot(ui, guide, [ui.page.get_by_text(period), *self.data_marks()],
                           f'Kết quả: báo cáo kỳ "{period}" (1){self.data_caption()}.')
            except (PlaywrightError, AssertionError):
                guide.add_error(f'Báo cáo mở ra nhưng không ghi kỳ "{period}"')
                await shot(ui, guide, [], "MÀN HÌNH LÚC LỖI: báo cáo không đúng kỳ.")
        return passed

    async def wizard_print(self, action, name, when, conditions):
        """Bấm nút in trên hộp thoại, tính giờ tới khi trình duyệt tải file."""
        ready = await self.wizard_step(action, name, when, conditions)
        if ready is None:
            return
        button, label = ready
        await self.download(
            action, label, button,
            lambda: press_button(self.ui, button, expect_download=True, timeout=TIMEOUT_MS,
                                 suffixes=FILE_HEADS[action][0]),
            figures_of=name if action == "excel" and "view_button" not in self.report
            else "")


# -------------------------------------------------------------------------------------
#  Các báo cáo: mỗi hàm là các bước của đúng một báo cáo
# -------------------------------------------------------------------------------------
async def test_mua_vao_01_2(ui, guide):
    """Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) — hộp thoại điều kiện có đủ nút xem và nút
    in.
    """
    report = REPORTS[CASE_DATA["test_mua_vao_01_2"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in QUARTER_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(name=name):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await choose_radio(wizard, "type", "quarter")
            await choose_option(wizard, "quarter", QUARTER_NUMBERS[name])
            await ui.page.wait_for_timeout(800)  # onchange đặt lại "Từ ngày"/"Đến ngày"
            marks = [widget(wizard, "type"), widget(wizard, "quarter")]
            said = [f'Chọn loại "Quý" (1), "Quý {QUARTER_NUMBERS[name]}" (2).']
            return wizard, marks, said

        # 1. Xem báo cáo
        if not run.skip("view") and await run.wizard_view(
                name, when, from_date, to_date, conditions):
            await run.read_screen(name, when)
        # 2. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)
        # 3. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_ban_ra_01_1(ui, guide):
    """Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) — hộp thoại điều kiện có đủ nút xem và nút
    in.
    """
    report = REPORTS[CASE_DATA["test_ban_ra_01_1"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in QUARTER_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(name=name):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await choose_radio(wizard, "type", "quarter")
            await choose_option(wizard, "quarter", QUARTER_NUMBERS[name])
            await ui.page.wait_for_timeout(800)  # onchange đặt lại "Từ ngày"/"Đến ngày"
            marks = [widget(wizard, "type"), widget(wizard, "quarter")]
            said = [f'Chọn loại "Quý" (1), "Quý {QUARTER_NUMBERS[name]}" (2).']
            return wizard, marks, said

        # 1. Xem báo cáo
        if not run.skip("view") and await run.wizard_view(
                name, when, from_date, to_date, conditions):
            await run.read_screen(name, when)
        # 2. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)
        # 3. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_mua_vao_tt89(ui, guide):
    """Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) — hộp thoại chỉ có nút in, không có
    màn hình xem.
    """
    report = REPORTS[CASE_DATA["test_mua_vao_tt89"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in QUARTER_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(name=name):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await choose_radio(wizard, "type", "quarter")
            await choose_option(wizard, "quarter", QUARTER_NUMBERS[name])
            await ui.page.wait_for_timeout(800)  # onchange đặt lại "Từ ngày"/"Đến ngày"
            marks = [widget(wizard, "type"), widget(wizard, "quarter")]
            said = [f'Chọn loại "Quý" (1), "Quý {QUARTER_NUMBERS[name]}" (2).']
            return wizard, marks, said

        # 1. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_ban_ra_tt89(ui, guide):
    """Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) — hộp thoại chỉ có nút in, không có
    màn hình xem.
    """
    report = REPORTS[CASE_DATA["test_ban_ra_tt89"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in QUARTER_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(name=name):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await choose_radio(wizard, "type", "quarter")
            await choose_option(wizard, "quarter", QUARTER_NUMBERS[name])
            await ui.page.wait_for_timeout(800)  # onchange đặt lại "Từ ngày"/"Đến ngày"
            marks = [widget(wizard, "type"), widget(wizard, "quarter")]
            said = [f'Chọn loại "Quý" (1), "Quý {QUARTER_NUMBERS[name]}" (2).']
            return wizard, marks, said

        # 1. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()
