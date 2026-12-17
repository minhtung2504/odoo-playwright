"""Nhóm 6 "Hàng tồn kho": mỗi báo cáo một case, xem và in theo từng kỳ, đo thời gian.

Kịch bản: hang_ton_kho.md cùng thư mục. Danh sách báo cáo: tests/02_frm_bao_cao/README.md.
File này tự chứa toàn bộ phần chạy (như bao_cao_tai_chinh/test_bao_cao_tai_chinh.py): đăng
nhập, đo giờ, ảnh khoanh đỏ, ghi lỗi, và các bước của từng báo cáo. Mỗi hàm test_* ở cuối
file là các bước của đúng một báo cáo: báo cáo nào khác đi thì sửa hàm đó.

Quy tắc: một lần bấm "Xem báo cáo" hoặc "In" quá 2 phút là không đạt. Nút hỏng thì ghi kỳ,
nút, thông báo, ảnh rồi làm tiếp nút khác; với kỳ lũy kế, không bấm lại nút đó ở kỳ dài hơn.
Riêng file tải về sai tên: ghi lỗi nhưng vẫn đo tiếp các kỳ sau.
Case đỏ nếu có ghi lỗi. Test chỉ xem và xuất file, không tạo/sửa/xoá bản ghi.

LỖI ĐANG MỞ: xem mục 4 của hang_ton_kho.md (theo lần chạy gần nhất).
ĐỪNG SỬA TEST ĐỂ NÓ XANH.

Công ty test là CC1 (company_id = 1, cookie `cids` đặt trong fixture `session_ui`).

Chạy trực tiếp:  python tests/02_frm_bao_cao/hang_ton_kho/test_hang_ton_kho.py  (thêm -k <tên> để
chạy riêng một báo cáo). Ảnh và tài liệu Word ở tests/02_frm_bao_cao/hang_ton_kho/results/.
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
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.report_wizards import (
    ERROR_DIALOG,
    LateFileError,
    ReportError,
    busiest_product,
    close_error,
    open_wizard,
    pick_record,
    press_button,
    revive_page,
    type_value,
    widget,
)
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán kho in thẻ kho, sổ vật tư và các bảng kê nhập, xuất, tồn.
#
# --- 1. MASTER DATA (không tạo dữ liệu nền) ----------------------------------------------
# Không tạo bản ghi nào.
#   sản phẩm chọn sản phẩm tồn kho nhiều dòng nhập kho nhất trong năm
# action là id đã xác minh trên integration ngày 12/12/2026. *_button là tên kỹ thuật
# của nút trên hộp thoại. screen_title, file_stub, check_label lấy từ lần khảo sát màn
# hình 13/12/2026: tiêu đề phải thấy, chuỗi phải có trong tên file, dòng số liệu đem so
# giữa kỳ đầu và kỳ cuối (không khai check_label thì so toàn bộ số tiền).
# Năm đem thử: từ tháng 5 là năm nay (Quý 1 đã qua và đã có phát sinh sau Quý 1); trước đó là
# năm trước — đầu năm, kỳ Quý 1 và cả năm ra cùng số liệu, và chưa có phát sinh để chọn dữ liệu.
TODAY = date.today()
YEAR = TODAY.year if TODAY.month >= 5 else TODAY.year - 1
RANGE_PERIODS = [("Quý 1", f"01/01/{YEAR}", f"31/03/{YEAR}"),
                 ("lũy kế 2 quý", f"01/01/{YEAR}", f"30/06/{YEAR}"),
                 ("lũy kế 3 quý", f"01/01/{YEAR}", f"30/09/{YEAR}"),
                 ("cả năm", f"01/01/{YEAR}", f"31/12/{YEAR}")]

REPORTS = {
    "the_kho": dict(title="Thẻ Kho (S12-DN)", menu="Hàng tồn kho", action=2353, periods="range",
        pdf_button="check_report"),
    "so_vat_lieu": dict(title="Sổ chi tiết vật liệu, dụng cụ (S10-DN)", menu="Hàng tồn kho",
        action=2351, periods="range", pdf_button="check_report"),
    "nhap_xuat_ton": dict(title="Bảng kê Xuất-Nhập-Tồn (S11-DN)", menu="Hàng tồn kho", action=2352,
        periods="range", pdf_button="check_report", excel_button="action_export_xlsx_report"),
    "phieu_nhap": dict(title="Bảng kê phiếu nhập", menu="Hàng tồn kho", action=4634,
        periods="range", pdf_button="action_export_pdf", excel_button="action_export_xlsx",
        file_stub="Stock_Receipt_Register"),
    "phieu_xuat": dict(title="Bảng kê phiếu xuất", menu="Hàng tồn kho", action=4635,
        periods="range", pdf_button="action_export_pdf", excel_button="action_export_xlsx",
        file_stub="Stock_Delivery_Register"),
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----------------------------------------------------------
# report : khoá trong REPORTS ở trên
CASE_DATA = {
    "test_the_kho": {"report": "the_kho"},
    "test_so_vat_lieu": {"report": "so_vat_lieu"},
    "test_nhap_xuat_ton": {"report": "nhap_xuat_ton"},
    "test_phieu_nhap": {"report": "phieu_nhap"},
    "test_phieu_xuat": {"report": "phieu_xuat"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ---
CASES = {
    "test_the_kho": (
        '"Thẻ Kho (S12-DN)": in PDF theo quý/năm',
        'Báo cáo "Thẻ Kho (S12-DN)": in pdf cho từng kỳ (Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả '
        'năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_so_vat_lieu": (
        '"Sổ chi tiết vật liệu, dụng cụ (S10-DN)": in PDF theo quý/năm',
        'Báo cáo "Sổ chi tiết vật liệu, dụng cụ (S10-DN)": in pdf cho từng kỳ (Quý 1, lũy kế 2 '
        'quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_nhap_xuat_ton": (
        '"Bảng kê Xuất-Nhập-Tồn (S11-DN)": in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê Xuất-Nhập-Tồn (S11-DN)": in pdf, in excel cho từng kỳ (Quý 1, lũy kế 2 '
        'quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_phieu_nhap": (
        '"Bảng kê phiếu nhập": in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê phiếu nhập": in pdf, in excel cho từng kỳ (Quý 1, lũy kế 2 quý, lũy kế '
        '3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_phieu_xuat": (
        '"Bảng kê phiếu xuất": in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê phiếu xuất": in pdf, in excel cho từng kỳ (Quý 1, lũy kế 2 quý, lũy kế '
        '3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
}


def steps(periods, *buttons):
    """Tên các bước của một case: mỗi kỳ làm lần lượt các nút."""
    return [f"{button} ({name})" for name, _, _ in periods for button in buttons]


FLOWS = {
    "test_the_kho": steps(RANGE_PERIODS, "In PDF"),
    "test_so_vat_lieu": steps(RANGE_PERIODS, "In PDF"),
    "test_nhap_xuat_ton": steps(RANGE_PERIODS, "In PDF", "In Excel"),
    "test_phieu_nhap": steps(RANGE_PERIODS, "In PDF", "In Excel"),
    "test_phieu_xuat": steps(RANGE_PERIODS, "In PDF", "In Excel"),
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
    title="Hướng dẫn nghiệp vụ Báo cáo Hàng tồn kho",
    subject="kế toán kho in thẻ kho, sổ vật tư và các bảng kê nhập, xuất, tồn",
    stem="HuongDan_BaoCao_hang_ton_kho",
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
async def test_the_kho(ui, guide):
    """Thẻ Kho (S12-DN) — hộp thoại chỉ có nút in, không có màn hình xem. Chọn từ dữ liệu thật:
    sản phẩm.
    """
    report = REPORTS[CASE_DATA["test_the_kho"]["report"]]
    run = Run(ui, guide, report)
    product = await busiest_product(ui, YEAR)
    print(f"[DATA] product_id = {product}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date + " 00:00:00")
            await type_value(wizard, "date_to", to_date + " 23:59:59")
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "product_id", product)
            marks.append(widget(wizard, "product_id"))
            said.append(f'Chọn "{product}" (3).')
            return wizard, marks, said

        # 1. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_so_vat_lieu(ui, guide):
    """Sổ chi tiết vật liệu, dụng cụ (S10-DN) — hộp thoại chỉ có nút in, không có màn hình xem.
    Chọn từ dữ liệu thật: sản phẩm.
    """
    report = REPORTS[CASE_DATA["test_so_vat_lieu"]["report"]]
    run = Run(ui, guide, report)
    product = await busiest_product(ui, YEAR)
    print(f"[DATA] product_id = {product}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date + " 00:00:00")
            await type_value(wizard, "date_to", to_date + " 23:59:59")
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "product_id", product)
            marks.append(widget(wizard, "product_id"))
            said.append(f'Chọn "{product}" (3).')
            return wizard, marks, said

        # 1. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_nhap_xuat_ton(ui, guide):
    """Bảng kê Xuất-Nhập-Tồn (S11-DN) — hộp thoại chỉ có nút in, không có màn hình xem."""
    report = REPORTS[CASE_DATA["test_nhap_xuat_ton"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date + " 00:00:00")
            await type_value(wizard, "date_to", to_date + " 23:59:59")
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            return wizard, marks, said

        # 1. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)
        # 2. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_phieu_nhap(ui, guide):
    """Bảng kê phiếu nhập — hộp thoại chỉ có nút in, không có màn hình xem."""
    report = REPORTS[CASE_DATA["test_phieu_nhap"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            return wizard, marks, said

        # 1. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)
        # 2. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()


async def test_phieu_xuat(ui, guide):
    """Bảng kê phiếu xuất — hộp thoại chỉ có nút in, không có màn hình xem."""
    report = REPORTS[CASE_DATA["test_phieu_xuat"]["report"]]
    run = Run(ui, guide, report)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            return wizard, marks, said

        # 1. In PDF
        if not run.skip("pdf"):
            await run.wizard_print("pdf", name, when, conditions)
        # 2. In Excel
        if not run.skip("excel"):
            await run.wizard_print("excel", name, when, conditions)

    await run.compare_periods()
    run.finish()
