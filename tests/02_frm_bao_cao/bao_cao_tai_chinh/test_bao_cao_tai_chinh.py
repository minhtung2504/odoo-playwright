"""5 báo cáo tài chính (account.report): xem theo từng kỳ, in PDF, in Excel, đo thời gian.

Theo kịch bản đã duyệt tại tests/02_frm_bao_cao/bao_cao_tai_chinh/account.report.md — đọc file
đó để biết số liệu đo được, các câu hỏi còn mở với BA và các lỗi QC đã biết (TC05 netoff của
Bảng cân đối phát sinh, không trong phạm vi test này).

Mỗi báo cáo là 1 test case: mở báo cáo một lần, rồi với từng kỳ (Quý 1, lũy kế 2 quý, lũy kế 3
quý, cả năm — hoặc 4 mốc cuối quý) thì xem báo cáo, in PDF, in Excel ngay trên màn hình đó, để
không phải chờ tải lại trang. Mở báo cáo, "Áp dụng" và mỗi lần in quá 2 phút là "không đạt".

Quy tắc khi có lỗi (chung cho cả 10 nhóm, xem tests/02_frm_bao_cao/README.md): ghi kỳ, nút,
thông báo, ảnh rồi làm tiếp nút khác; với kỳ lũy kế, không bấm lại nút đã hỏng ở kỳ dài hơn;
riêng tên file sai thì ghi lỗi nhưng vẫn đo tiếp. Case đỏ nếu có ghi lỗi.

LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH
    `test_cash_flow` đang thất bại
    ngay ở bước mở báo cáo, và đó là lỗi thật của hệ thống chứ không phải của test. Mở "Báo cáo
    lưu chuyển tiền tệ" (action 2324, report_id 7) bằng mọi cách đã thử — URL trực tiếp, đổi hash
    sau khi đã ở trong báo cáo khác, dưới cả 11 company test có quyền — đều quay lại màn hình
    trang chủ/lưới ứng dụng, không render báo cáo. Network cho thấy chuỗi RPC `init_report_data`
    → `init_filter_options` → `generate_report_data` đều trả 200 OK, không console error — server
    tính dữ liệu thành công nhưng giao diện tự quay về trang chủ sau đó. Chi tiết lỗi:
    tests/02_frm_bao_cao/bao_cao_tai_chinh/account.report.md mục 1 và mục 5. Khi hệ thống sửa
    xong, case này tự chuyển xanh.

Công ty test ghim cứng là CC1 (TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP, company_id = 1, qua cookie
`cids` đặt một lần khi mở phiên — fixture `session_ui` bên dưới), không dựa vào công ty mặc định
của session hiện tại — xem mục 2 "Master data" ở account.report.md.

Test này KHÔNG tạo/sửa/xóa bản ghi nào: chỉ mở báo cáo có sẵn, đổi bộ lọc kỳ và xuất file, nên
không cần `odoo_data`/dọn dữ liệu như các flow tạo chứng từ khác trong repo.

Cả file dùng chung một trình duyệt và đăng nhập một lần (fixture `session_ui` cấp module, như
`tests/01_frm_ke_toan/conftest.py`/`tests/05_scm/mua_hang_rfq_den_thanh_toan/test_mua_hang_rfq_den_thanh_toan.py`),
không dùng `async_odoo_ui` của plugin (mở trình duyệt mới và đăng nhập lại ở mỗi test).

Chạy trực tiếp để xem trên Edge:  python tests/02_frm_bao_cao/bao_cao_tai_chinh/test_bao_cao_tai_chinh.py
Mỗi bước hiện một panel tiến trình trên trình duyệt; ảnh chụp và tài liệu Word nằm ở
tests/02_frm_bao_cao/bao_cao_tai_chinh/results/.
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
from odoo_playwright.testing.account_reports import (
    DATE_FILTER_TOGGLE,
    confirm_custom_period,
    export_report_file,
    fill_custom_period,
    open_report,
)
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
# Nghiệp vụ: xem 5 báo cáo tài chính có sẵn trên hệ thống (Kế toán > Báo cáo > Báo cáo tài
# chính), lọc theo 1/2/3 quý và cả năm; mỗi kỳ xuất PDF và Excel ngay, đo thời gian từng hành
# động theo Quy tắc hiệu năng ở tests/02_frm_bao_cao/README.md.
#
# --- 1. MASTER DATA (không tạo dữ liệu nền) ----------------------------------------------
# Không có bản ghi nào được tạo. "Dữ liệu" của mỗi báo cáo là chính cấu hình của nó: action id
# đã xác minh sống trên integration.cc1.vn (xem tests/02_frm_bao_cao/README.md mục "Danh sách
# báo cáo thật"), tiêu đề phải thấy trên màn hình, kiểu kỳ ("asof" chỉ có 1 ngày "Đến ngày" —
# Bảng cân đối kế toán; "range" là kỳ lũy kế, có cả "Từ ngày"/"Đến ngày"), nhãn dòng dùng để
# đối chiếu số liệu đổi theo kỳ, và chuỗi phải có trong tên file tải về. Nút xuất Excel ghi
# "XLSX" hay "XLS" tùy báo cáo, lúc chạy tự nhận.
# file_stub là một đoạn con ổn định của tên file tải về thật (đã xác minh sống ngày 12/12/2026);
# không dùng cả tên báo cáo vì phần đầu ("Báo cáo"/"Bảng") và hậu tố mẫu số B0x-DN có/không có
# tùy báo cáo, không đoán theo tiêu đề menu được.
# Công ty CC1 (company_id = 1, TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP) được ghim một lần cho cả
# trình duyệt qua cookie `cids` khi mở phiên (fixture session_ui bên dưới) — không phải qua
# action_path: `&cids=` trong hash/query-string KHÔNG có tác dụng chuyển công ty trong Odoo, chỉ
# cookie mới có tác dụng (xem account.report.md mục 2 "Master data").
# Năm đem thử: từ tháng 5 là năm nay (Quý 1 đã qua và đã có phát sinh sau Quý 1); trước đó là
# năm trước — đầu năm, kỳ Quý 1 và cả năm ra cùng số liệu.
TODAY = date.today()
YEAR = TODAY.year if TODAY.month >= 5 else TODAY.year - 1
RANGE_PERIODS = [("Quý 1", f"01/01/{YEAR}", f"31/03/{YEAR}"),
                 ("lũy kế 2 quý", f"01/01/{YEAR}", f"30/06/{YEAR}"),
                 ("lũy kế 3 quý", f"01/01/{YEAR}", f"30/09/{YEAR}"),
                 ("cả năm", f"01/01/{YEAR}", f"31/12/{YEAR}")]
ASOF_PERIODS = [("cuối Quý 1", None, f"31/03/{YEAR}"),
                ("cuối Quý 2", None, f"30/06/{YEAR}"),
                ("cuối Quý 3", None, f"30/09/{YEAR}"),
                ("cuối năm", None, f"31/12/{YEAR}")]

REPORTS = {
    "balance_sheet": dict(
        action=2322, title="Bảng cân đối kế toán", menu="Báo cáo tài chính", periods="asof",
        screen_title="Bảng cân đối kế toán",
        check_label="TỔNG CỘNG TÀI SẢN", file_stub="cân_đối_kế_toán"),
    "pl": dict(
        action=4885, title="Báo cáo kết quả hoạt động kinh doanh (B02-DN)",
        menu="Báo cáo tài chính", periods="range",
        screen_title="Báo cáo kết quả hoạt động kinh doanh (B02-DN)",
        check_label="Chi phí quản lý doanh nghiệp", file_stub="kết_quả_hoạt_động_kinh_doanh"),
    "cc1_pl": dict(
        action=4170, title="Báo cáo kết quả hoạt động sản xuất kinh doanh CC1",
        menu="Báo cáo tài chính", periods="range",
        screen_title="Báo cáo kết quả hoạt động sản xuất kinh doanh CC1",
        check_label="Doanh thu bán hàng và cung cấp dịch vụ", check_occurrence=3,
        file_stub="kết_quả_hoạt_động_sản_xuất_kinh_doanh"),
    "cash_flow": dict(
        # ⚠️ báo cáo này mở quá chậm hoặc không mở được — lỗi hệ thống thật, xem docstring.
        action=2324, title="Báo cáo lưu chuyển tiền tệ", menu="Báo cáo tài chính",
        periods="range", screen_title="Báo cáo lưu chuyển tiền tệ",
        check_label="Lưu chuyển tiền từ hoạt động kinh doanh", file_stub="lưu_chuyển_tiền_tệ"),
    "trial_balance": dict(
        action=2328, title="Bảng cân đối phát sinh", menu="Báo cáo tài chính", periods="range",
        screen_title="Bảng cân đối phát sinh", check_occurrence=5,
        check_label=re.compile(r"(?<!\d)111(?!\d)"), check_name="111",
        file_stub="cân_đối_phát_sinh"),
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----------------------------------------------------------
# report : khoá trong REPORTS ở trên
CASE_DATA = {
    "test_balance_sheet": {"report": "balance_sheet"},
    "test_pl": {"report": "pl"},
    "test_cc1_pl": {"report": "cc1_pl"},
    "test_trial_balance": {"report": "trial_balance"},
    "test_cash_flow": {"report": "cash_flow"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) -------
CASES = {
    "test_balance_sheet": (
        '"Bảng cân đối kế toán": xem, in PDF, in Excel theo từng thời điểm',
        'Mở báo cáo; tại cuối Quý 1, Quý 2, Quý 3 và cuối năm: xem báo cáo, in PDF, in Excel. '
        'Mỗi hành động quá 2 phút thì tính "không đạt".'),
    "test_pl": (
        '"Báo cáo kết quả hoạt động kinh doanh (B02-DN)": xem, in PDF, in Excel theo quý/năm',
        'Mở báo cáo; với Quý 1, lũy kế 2 quý, lũy kế 3 quý và cả năm: xem báo cáo, in PDF, in '
        'Excel. Mỗi hành động quá 2 phút thì tính "không đạt".'),
    "test_cc1_pl": (
        '"Báo cáo kết quả hoạt động sản xuất kinh doanh CC1": xem, in PDF, in Excel theo quý/năm',
        'Mở báo cáo; với Quý 1, lũy kế 2 quý, lũy kế 3 quý và cả năm: xem báo cáo, in PDF, in '
        'Excel. Mỗi hành động quá 2 phút thì tính "không đạt".'),
    "test_trial_balance": (
        '"Bảng cân đối phát sinh": xem, in PDF, in Excel theo quý/năm',
        'Mở báo cáo; với Quý 1, lũy kế 2 quý, lũy kế 3 quý và cả năm: xem báo cáo, in PDF, in '
        'Excel. Mỗi hành động quá 2 phút thì tính "không đạt".'),
    "test_cash_flow": (
        '"Báo cáo lưu chuyển tiền tệ": xem, in PDF, in Excel theo quý/năm',
        'Mở báo cáo; với Quý 1, lũy kế 2 quý, lũy kế 3 quý và cả năm: xem báo cáo, in PDF, in '
        'Excel. Mỗi hành động quá 2 phút thì tính "không đạt".'),
}

def steps(periods, *buttons):
    """Tên các bước của một case: mỗi kỳ làm lần lượt các nút."""
    return [f"{button} ({name})" for name, _, _ in periods for button in buttons]


FLOWS = {
    "test_balance_sheet":
        ["Mở báo cáo", *steps(ASOF_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_pl":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_cc1_pl":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_trial_balance":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_cash_flow":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Một báo cáo nhiều kỳ, mỗi thao tác tối đa 2 phút, lỗi vẫn chạy tiếp nên một case có thể lâu.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(3600),
              pytest.mark.asyncio(loop_scope="module")]

PERFORMANCE_LIMIT_S = 120  # quá 2 phút cho một lần mở báo cáo, "Áp dụng" hoặc "In" là không đạt
TIMEOUT_MS = PERFORMANCE_LIMIT_S * 1000
ACTION_NAMES = {"view": "Xem báo cáo", "pdf": "In PDF", "excel": "In Excel"}
# Đuôi file và mấy byte đầu của file thật: trang lỗi HTML lưu thành file sẽ không khớp.
FILE_HEADS = {"pdf": ((".pdf",), (b"%PDF",)),
              "excel": ((".xlsx", ".xls"), (b"PK", b"\xd0\xcf"))}
# Số tiền trên báo cáo tài chính luôn kèm ₫, kể cả "0 ₫": bỏ ₫ thì đếm lệch cột.
AMOUNT_RE = re.compile(r"\(?-?[\d][\d.,]*\)?\s*₫")

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Báo cáo tài chính",
    subject="5 báo cáo tài chính (account.report): Bảng cân đối kế toán, Báo cáo kết quả hoạt "
            "động kinh doanh (B02-DN), Báo cáo kết quả hoạt động sản xuất kinh doanh CC1, Báo "
            "cáo lưu chuyển tiền tệ, Bảng cân đối phát sinh",
    stem="HuongDan_BaoCaoTaiChinh_account_report",
    cases=CASES,
    flows=FLOWS,
    keep_previous=True,  # chạy lại riêng case lỗi (-k) thì Word vẫn giữ các báo cáo còn lại
    notes=("Ảnh chụp dùng dữ liệu kế toán thật đang có trên hệ thống; test chỉ XEM báo cáo, "
           "không tạo/sửa/xóa bản ghi nào. Số liệu trong báo cáo thay đổi theo thời gian vì "
           "nghiệp vụ thật vẫn tiếp diễn, nên các test không so khớp một số tiền cố định — chỉ "
           "kiểm tra số liệu có đổi đúng theo bộ lọc kỳ hay không.",),
)


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(browser_type_launch_args, browser_context_args, odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file, ở đúng công ty CC1 (ODOO_TEST_COMPANY).

    Có trình duyệt dùng chung đã đăng nhập (scripts/auth_session.py, `.auth/`) thì nối vào nó và
    không đăng nhập lại; không thì mở Chromium và đăng nhập bằng ODOO_USER một lần. Test này chỉ
    xem báo cáo (không tạo/sửa chứng từ), nên không cần fixture `master`/`data` của các flow khác.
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
    """Phiên đăng nhập chung cho cả file; ảnh lỗi ghi vào results/<test>/ như fixture của plugin."""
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

    async def download(self, action, button, mark, start):
        """Bấm nút in có tính giờ; phải ra đúng loại file của đúng báo cáo."""
        async def check(file):
            await check_file(file, action)
            await self.check_file_name(file.suggested_filename, button, mark)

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

    async def excel_label(self):
        for label in ("XLSX", "XLS"):
            if await self.ui.page.get_by_text(label, exact=True).count():
                return label
        return "XLSX"

    async def print_from_screen(self, action, name, when, button):
        """In bằng nút PDF / XLSX trên màn hình báo cáo đang xem."""
        ui, guide = self.ui, self.guide
        if self.lost_screen or self.skip(action):
            return
        await guide.step(ui, f"{ACTION_NAMES[action]} ({name})",
                         f'B1: Bấm nút "{button}" (1) trên báo cáo đang xem.\n'
                         f"B2: Đợi file của kỳ {name} tải về.")
        guide.at(when, button)
        mark = ui.page.get_by_text(button, exact=True)
        if await self.download(action, button, mark,
                               lambda: export_report_file(ui, button, timeout=TIMEOUT_MS)):
            await shot(ui, guide, [mark])

    async def open_report_screen(self):
        """Mở báo cáo một lần; các kỳ làm ngay trên màn hình đó."""
        ui, guide, report = self.ui, self.guide, self.report
        await revive_page(ui)
        await guide.step(ui, "Mở báo cáo",
                         f'B1: Vào Kế toán > Báo cáo > {report["menu"]} > "{report["title"]}".\n'
                         'B2: Báo cáo mở ra, có nút chọn kỳ (1) và các nút xuất file (2)(3).')
        guide.at("Chưa tới kỳ nào", "Mở báo cáo")
        opened = await self.press(
            "open", "Mở báo cáo", ui.page.get_by_text("Loading"),
            lambda: open_report(ui, f"/web#action={report['action']}", timeout=TIMEOUT_MS))
        if opened:
            excel = await self.excel_label()
            await shot(ui, guide, [ui.page.locator(DATE_FILTER_TOGGLE),
                                   ui.page.get_by_text("PDF", exact=True),
                                   ui.page.get_by_text(excel, exact=True)])
        return opened

    async def reopen_if_lost(self):
        """Tab đã bị thay vì treo: mở lại báo cáo trên tab mới."""
        if self.lost_screen:
            await open_report(self.ui, f"/web#action={self.report['action']}", timeout=TIMEOUT_MS)
            self.lost_screen = False

    async def type_period(self, name, when, from_date, to_date):
        """Mở bộ lọc kỳ và nhập ngày. Trả về câu hướng dẫn đã nhập, hoặc None nếu lỗi."""
        ui, guide = self.ui, self.guide
        toggle = ui.page.locator(DATE_FILTER_TOGGLE)
        typed = (f'"Từ ngày" {from_date} (3), "Đến ngày" {to_date} (4).\nB4: Bấm "Áp dụng" (5).'
                 if from_date else f'ngày {to_date} (3).\nB4: Bấm "Áp dụng" (4).')
        await guide.step(ui, f"Xem báo cáo ({name})",
                         f'B1: Bấm nút chọn kỳ (1).\nB2: Chọn "Tùy chỉnh" (2).\nB3: Nhập {typed}')
        guide.at(when, "Áp dụng")
        for attempt in (1, 2):
            try:
                if attempt == 2:  # mở lại báo cáo trên trang sạch; bước này không tính giờ
                    await ui.page.goto("about:blank")
                    await open_report(ui, f"/web#action={self.report['action']}",
                                      timeout=TIMEOUT_MS)
                await fill_custom_period(ui, to_date=to_date, from_date=from_date)
                break
            except (PlaywrightError, AssertionError) as error:
                if attempt == 1:
                    print("[STEP] chưa mở được bộ lọc kỳ, mở lại báo cáo rồi thử lại", flush=True)
                    continue
                problem = f"Không nhập được kỳ: {short(error)}"
                guide.add_error(problem)
                print(f"[LỖI] {when} — {problem}", flush=True)
                await shot(ui, guide, [toggle], "MÀN HÌNH LÚC LỖI khi nhập kỳ.")
                return None
        inputs = ui.page.locator(".o_datetime_input")
        dates = [inputs.nth(0), inputs.nth(1)] if from_date else [inputs.nth(0)]
        await shot(ui, guide, [toggle, ui.page.get_by_text("Tùy chỉnh", exact=True), *dates,
                               ui.page.get_by_text("Áp dụng", exact=True)])
        return typed

    async def result_shot(self, label):
        await shot(self.ui, self.guide,
                   [self.ui.page.locator(DATE_FILTER_TOGGLE), *self.data_marks()],
                   f'Kết quả: báo cáo kỳ "{label}" (1){self.data_caption()}.')

    async def view_period(self, name, when, from_date, to_date):
        """Chọn kỳ rồi bấm "Áp dụng" trong bộ lọc: số liệu tải ngay. Tính giờ lần bấm này."""
        if await self.type_period(name, when, from_date, to_date) is None:
            return False
        label = f"Từ {from_date} đến {to_date}" if from_date else f"Tính đến {to_date}"
        viewed = await self.press(
            "view", "Áp dụng", self.ui.page.locator(DATE_FILTER_TOGGLE),
            lambda: confirm_custom_period(self.ui, expected_label=label, timeout=TIMEOUT_MS))
        if viewed:
            await self.result_shot(label)
        return viewed


# -------------------------------------------------------------------------------------
#  Các bước chung của 5 báo cáo (cả 5 đều xem và in ngay trên màn hình)
# -------------------------------------------------------------------------------------
async def run_report(ui, guide, case):
    """Mở báo cáo một lần; mỗi kỳ: chọn kỳ, "Áp dụng", in PDF, in Excel; cuối cùng so các kỳ."""
    report = REPORTS[CASE_DATA[case]["report"]]
    run = Run(ui, guide, report)
    if not await run.open_report_screen():
        run.finish()
    excel = await run.excel_label()

    for name, from_date, to_date in (RANGE_PERIODS if report["periods"] == "range"
                                     else ASOF_PERIODS):
        when = period_text(name, from_date, to_date)
        if run.skip("view"):
            continue
        await run.reopen_if_lost()
        # 1. Xem báo cáo (nút hỏng thì màn hình còn là kỳ cũ: không in)
        if not await run.view_period(name, when, from_date, to_date):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, excel)

    await run.compare_periods(ui.page.locator(DATE_FILTER_TOGGLE))
    run.finish()


# -------------------------------------------------------------------------------------
#  5 test case — mỗi báo cáo một case
# -------------------------------------------------------------------------------------
async def test_balance_sheet(ui, guide):
    await run_report(ui, guide, "test_balance_sheet")


async def test_pl(ui, guide):
    await run_report(ui, guide, "test_pl")


async def test_cc1_pl(ui, guide):
    await run_report(ui, guide, "test_cc1_pl")


async def test_trial_balance(ui, guide):
    await run_report(ui, guide, "test_trial_balance")


# Báo cáo lưu chuyển tiền tệ đang lỗi hệ thống (xem docstring đầu file) nên xếp sau cùng.
async def test_cash_flow(ui, guide):
    await run_report(ui, guide, "test_cash_flow")
