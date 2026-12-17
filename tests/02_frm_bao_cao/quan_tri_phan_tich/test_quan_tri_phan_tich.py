"""Nhóm 10 "Quản trị & Phân tích": mỗi báo cáo một case, xem và in theo từng kỳ, đo thời gian.

Kịch bản: quan_tri_phan_tich.md cùng thư mục. Danh sách báo cáo: tests/02_frm_bao_cao/README.md.
File này tự chứa toàn bộ phần chạy (như bao_cao_tai_chinh/test_bao_cao_tai_chinh.py): đăng
nhập, đo giờ, ảnh khoanh đỏ, ghi lỗi, và các bước của từng báo cáo. Mỗi hàm test_* ở cuối
file là các bước của đúng một báo cáo: báo cáo nào khác đi thì sửa hàm đó.

Quy tắc: một lần bấm "Xem báo cáo" hoặc "In" quá 2 phút là không đạt. Nút hỏng thì ghi kỳ,
nút, thông báo, ảnh rồi làm tiếp nút khác; với kỳ lũy kế, không bấm lại nút đó ở kỳ dài hơn.
Riêng file tải về sai tên: ghi lỗi nhưng vẫn đo tiếp các kỳ sau.
Case đỏ nếu có ghi lỗi. Test chỉ xem và xuất file, không tạo/sửa/xoá bản ghi.

Công ty test là CC1 (company_id = 1, cookie `cids` đặt trong fixture `session_ui`).

Chạy trực tiếp:  python tests/02_frm_bao_cao/quan_tri_phan_tich/test_quan_tri_phan_tich.py  (thêm -k <tên> để
chạy riêng một báo cáo). Ảnh và tài liệu Word ở tests/02_frm_bao_cao/quan_tri_phan_tich/results/.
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
    close_error,
    revive_page,
)
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán quản trị xem và xuất báo cáo so sánh ngân sách với thực hiện.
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
NO_PERIOD = [("hiện tại", None, None)]

REPORTS = {
    "ngan_sach": dict(title="So sánh ngân sách và thực hiện", menu="Quản trị & Phân tích",
        action=2288, periods="none", file_stub="budget.report"),
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----------------------------------------------------------
# report : khoá trong REPORTS ở trên
CASE_DATA = {
    "test_ngan_sach": {"report": "ngan_sach"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ---
CASES = {
    "test_ngan_sach": (
        '"So sánh ngân sách và thực hiện": xem, in Excel',
        'Báo cáo "So sánh ngân sách và thực hiện": xem báo cáo, in excel cho từng kỳ (hiện tại). '
        'Mỗi thao tác quá 2 phút thì tính "không đạt".'),
}


def steps(periods, *buttons):
    """Tên các bước của một case: mỗi kỳ làm lần lượt các nút."""
    return [f"{button} ({name})" for name, _, _ in periods for button in buttons]


FLOWS = {
    "test_ngan_sach": steps(NO_PERIOD, "Xem báo cáo", "In Excel"),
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
    title="Hướng dẫn nghiệp vụ Báo cáo Quản trị & Phân tích",
    subject="kế toán quản trị xem và xuất báo cáo so sánh ngân sách với thực hiện",
    stem="HuongDan_BaoCao_quan_tri_phan_tich",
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

    async def download(self, action, button, mark, start):
        """Bấm nút in có tính giờ; phải ra đúng loại file của đúng báo cáo."""
        async def check(file):
            await check_file(file, action)
            await self.check_file_name(file.suggested_filename, button, mark)

        return await self.press(action, button, mark, start, check=check)


# -------------------------------------------------------------------------------------
#  Các báo cáo: mỗi hàm là các bước của đúng một báo cáo
# -------------------------------------------------------------------------------------
async def test_ngan_sach(ui, guide):
    """So sánh ngân sách và thực hiện — bảng pivot, không có kỳ: mở rồi tải Excel."""
    report = REPORTS[CASE_DATA["test_ngan_sach"]["report"]]
    run = Run(ui, guide, report)
    await revive_page(ui)
    ready = ui.page.locator(".o_pivot table").first

    # 1. Xem báo cáo
    await guide.step(ui, "Xem báo cáo (hiện tại)",
                     f'B1: Vào Kế toán > Báo cáo > {report["menu"]} > "{report["title"]}".\n'
                     "B2: Đợi số liệu hiện ra (1).")
    guide.at("hiện tại", "Mở báo cáo")

    async def show():
        await ui.page.goto("about:blank")
        await ui.navigate(f"/web#action={report['action']}")
        await ready.wait_for(timeout=TIMEOUT_MS)

    if not await run.press("view", "Mở báo cáo", ui.page.locator(".o_loading_indicator"), show):
        run.finish()
    await shot(ui, guide, [ready])

    # 2. Xuất Excel
    await guide.step(ui, "In Excel (hiện tại)",
                     "B1: Bấm biểu tượng tải xuống trên bảng (1).")
    guide.at("hiện tại", "Xuất Excel")
    item = ui.page.locator(".o_pivot_download").first
    await shot(ui, guide, [item])

    async def export():
        async with ui.page.expect_download(timeout=TIMEOUT_MS) as info:
            await item.click()
        return await info.value

    await run.download("excel", "Xuất Excel", item, export)
    run.finish()
