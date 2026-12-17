"""Nhóm 2 "Kế toán tổng hợp": mỗi báo cáo một case, xem và in theo từng kỳ, đo thời gian.

Kịch bản: ke_toan_tong_hop.md cùng thư mục. Danh sách báo cáo: tests/02_frm_bao_cao/README.md.
File này tự chứa toàn bộ phần chạy (như bao_cao_tai_chinh/test_bao_cao_tai_chinh.py): đăng
nhập, đo giờ, ảnh khoanh đỏ, ghi lỗi, và các bước của từng báo cáo. Mỗi hàm test_* ở cuối
file là các bước của đúng một báo cáo: báo cáo nào khác đi thì sửa hàm đó.

Quy tắc: một lần bấm "Xem báo cáo" hoặc "In" quá 2 phút là không đạt. Nút hỏng thì ghi kỳ,
nút, thông báo, ảnh rồi làm tiếp nút khác; với kỳ lũy kế, không bấm lại nút đó ở kỳ dài hơn.
Riêng file tải về sai tên: ghi lỗi nhưng vẫn đo tiếp các kỳ sau.
Case đỏ nếu có ghi lỗi. Test chỉ xem và xuất file, không tạo/sửa/xoá bản ghi.

LỖI ĐANG MỞ: xem mục 4 của ke_toan_tong_hop.md (theo lần chạy gần nhất).
ĐỪNG SỬA TEST ĐỂ NÓ XANH.

Công ty test là CC1 (company_id = 1, cookie `cids` đặt trong fixture `session_ui`).

Chạy trực tiếp:  python tests/02_frm_bao_cao/ke_toan_tong_hop/test_ke_toan_tong_hop.py  (thêm -k <tên> để
chạy riêng một báo cáo). Ảnh và tài liệu Word ở tests/02_frm_bao_cao/ke_toan_tong_hop/results/.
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
    visible,
)
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.report_wizards import (
    ERROR_DIALOG,
    LateFileError,
    ReportError,
    busiest_account,
    choose_radio_label,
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
# Nghiệp vụ: kế toán tổng hợp xem và in các sổ kế toán tổng hợp, sổ chi tiết.
#
# --- 1. MASTER DATA (không tạo dữ liệu nền) ----------------------------------------------
# Không tạo bản ghi nào.
#   account  đầu số tài khoản: lúc chạy chọn tài khoản nhiều phát sinh nhất trong năm ở CC1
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
    "s03adn": dict(title="Sổ nhật ký chung (S03a-DN)", menu="Kế toán tổng hợp", action=2339,
        periods="range", view_button="action_open_report", pdf_button="check_report",
        excel_button="check_report_excel", file_stub="S03a"),
    "s03bdn": dict(title="Sổ cái tài khoản (S03b-DN)", menu="Kế toán tổng hợp", action=2340,
        periods="range", account="111", view_button="action_open_report",
        pdf_button="check_report", excel_button="check_report_excel",
        screen_title="Sổ cái (S03b-DN)", file_stub="S03b-DN",
        check_label="Số dư cuối kỳ"),
    "so_cai": dict(title="Sổ cái", menu="Kế toán tổng hợp", action=2327, periods="range",
        screen_title="Sổ cái", file_stub="sổ_cái."),
    "s38dn": dict(title="Sổ chi tiết tài khoản (S38-DN)", menu="Kế toán tổng hợp", action=2338,
        periods="range", account="131", view_button="action_open_report",
        pdf_button="check_report", excel_button="check_report_excel",
        screen_title="Sổ chi tiết tài khoản (S38-DN)", file_stub="Sổ chi tiết tài khoản",
        check_label="Số dư cuối kỳ"),
    "s38dn_cc1": dict(title="Sổ Chi Tiết Tài Khoản (S38-DN) - CC1", menu="Kế toán tổng hợp",
        action=3513, periods="range", account="111", view_button="action_open_report",
        screen_title="Sổ Chi Tiết Tài Khoản (S38-DN) - CC1",
        file_stub="sổ_chi_tiết_tài_khoản_(s38-dn)_-_cc1", check_label="Số dư nợ cuối kỳ"),
    "bang_ke_chung_tu": dict(title="Bảng kê chứng từ (S42a-DN)", menu="Kế toán tổng hợp",
        action=3618, periods="range", account="111", screen_title="Bảng kê chứng từ"),
    "bang_ke_doi_ung": dict(title="Bảng kê chứng từ theo tài khoản đối ứng",
        menu="Kế toán tổng hợp", action=3629, periods="range", account="111",
        view_button="action_view_report", screen_title="Bảng kê chứng từ theo tài khoản đối ứng",
        file_stub="bảng_kê_chứng_từ_theo_tài_khoản_đối_ứng", check_label="TỔNG CỘNG"),
    "so_chu_t": dict(title="Sổ tổng hợp chữ T của một tài khoản", menu="Kế toán tổng hợp",
        action=3616, periods="range", account="131", view_button="action_view_report",
        screen_title="Sổ tổng hợp chữ T của một tài khoản", file_stub="sổ_tổng_hợp_chữ_t",
        check_label="TỔNG PHÁT SINH NỢ:"),
    "bang_ke_hop_dong": dict(title="Bảng kê chứng từ theo hợp đồng", menu="Kế toán tổng hợp",
        action=3627, periods="range"),
    "chung_tu_ghi_so": dict(title="Chứng từ ghi sổ (S02a-DN)", menu="Kế toán tổng hợp",
        action=3167, periods="range", screen_title="Chứng từ ghi sổ (S02a-DN)",
        file_stub="chứng_từ_ghi_sổ"),
    "s05dn": dict(title="Nhật ký – Chứng từ, Bảng kê (S05-DN)", menu="Kế toán tổng hợp",
        action=3171, periods="range", account="111", view_button="check_report",
        screen_title="Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)",
        file_stub="(s05-dn)", check_label="Cộng số phát sinh Nợ", check_occurrence=-1),
}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----------------------------------------------------------
# report : khoá trong REPORTS ở trên
CASE_DATA = {
    "test_s03adn": {"report": "s03adn"},
    "test_s03bdn": {"report": "s03bdn"},
    "test_so_cai": {"report": "so_cai"},
    "test_s38dn": {"report": "s38dn"},
    "test_s38dn_cc1": {"report": "s38dn_cc1"},
    "test_bang_ke_chung_tu": {"report": "bang_ke_chung_tu"},
    "test_bang_ke_doi_ung": {"report": "bang_ke_doi_ung"},
    "test_so_chu_t": {"report": "so_chu_t"},
    "test_bang_ke_hop_dong": {"report": "bang_ke_hop_dong"},
    "test_chung_tu_ghi_so": {"report": "chung_tu_ghi_so"},
    "test_s05dn": {"report": "s05dn"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ---
CASES = {
    "test_s03adn": (
        '"Sổ nhật ký chung (S03a-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ nhật ký chung (S03a-DN)": xem báo cáo, in pdf, in excel cho từng kỳ (Quý 1, '
        'lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_s03bdn": (
        '"Sổ cái tài khoản (S03b-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ cái tài khoản (S03b-DN)": xem báo cáo, in pdf, in excel cho từng kỳ (Quý 1, '
        'lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_so_cai": (
        '"Sổ cái": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ cái": xem báo cáo, in pdf, in excel cho từng kỳ (Quý 1, lũy kế 2 quý, lũy '
        'kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_s38dn": (
        '"Sổ chi tiết tài khoản (S38-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ chi tiết tài khoản (S38-DN)": xem báo cáo, in pdf, in excel cho từng kỳ '
        '(Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không '
        'đạt".'),
    "test_s38dn_cc1": (
        '"Sổ Chi Tiết Tài Khoản (S38-DN) - CC1": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ Chi Tiết Tài Khoản (S38-DN) - CC1": xem báo cáo, in pdf, in excel cho từng '
        'kỳ (Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không '
        'đạt".'),
    "test_bang_ke_chung_tu": (
        '"Bảng kê chứng từ (S42a-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê chứng từ (S42a-DN)": xem báo cáo, in pdf, in excel cho từng kỳ (Quý 1, '
        'lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_bang_ke_doi_ung": (
        '"Bảng kê chứng từ theo tài khoản đối ứng": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê chứng từ theo tài khoản đối ứng": xem báo cáo, in pdf, in excel cho '
        "từng kỳ (Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "
        '"không đạt".'),
    "test_so_chu_t": (
        '"Sổ tổng hợp chữ T của một tài khoản": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Sổ tổng hợp chữ T của một tài khoản": xem báo cáo, in pdf, in excel cho từng '
        'kỳ (Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không '
        'đạt".'),
    "test_bang_ke_hop_dong": (
        '"Bảng kê chứng từ theo hợp đồng": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Bảng kê chứng từ theo hợp đồng": xem báo cáo, in pdf, in excel cho từng kỳ '
        '(Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không '
        'đạt".'),
    "test_chung_tu_ghi_so": (
        '"Chứng từ ghi sổ (S02a-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Chứng từ ghi sổ (S02a-DN)": xem báo cáo, in pdf, in excel cho từng kỳ (Quý 1, '
        'lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không đạt".'),
    "test_s05dn": (
        '"Nhật ký – Chứng từ, Bảng kê (S05-DN)": xem, in PDF, in Excel theo quý/năm',
        'Báo cáo "Nhật ký – Chứng từ, Bảng kê (S05-DN)": xem báo cáo, in pdf, in excel cho từng '
        'kỳ (Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm). Mỗi thao tác quá 2 phút thì tính "không '
        'đạt".'),
}


def steps(periods, *buttons):
    """Tên các bước của một case: mỗi kỳ làm lần lượt các nút."""
    return [f"{button} ({name})" for name, _, _ in periods for button in buttons]


FLOWS = {
    "test_s03adn": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_s03bdn": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_so_cai": ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_s38dn": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_s38dn_cc1": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_bang_ke_chung_tu":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_bang_ke_doi_ung": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_so_chu_t": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
    "test_bang_ke_hop_dong":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_chung_tu_ghi_so":
        ["Mở báo cáo", *steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel")],
    "test_s05dn": steps(RANGE_PERIODS, "Xem báo cáo", "In PDF", "In Excel"),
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
    title="Hướng dẫn nghiệp vụ Báo cáo Kế toán tổng hợp",
    subject="kế toán tổng hợp xem và in các sổ kế toán tổng hợp, sổ chi tiết",
    stem="HuongDan_BaoCao_ke_toan_tong_hop",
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


async def pick_toolbar_account(ui, code):
    """Chọn tài khoản `code` ở bộ lọc "Tài khoản" trên thanh công cụ, nếu chưa chọn."""
    page = ui.page
    await page.locator(".o_control_panel button", has_text="Tài khoản").first.click()
    menu = page.locator(".o-dropdown--menu, .dropdown-menu").last
    await menu.wait_for()
    if code not in await menu.inner_text():
        box = menu.locator("input").first
        await box.click()
        await box.press_sequentially(code, delay=80)
        options = page.locator(".o-autocomplete--dropdown-item, .ui-menu-item")
        await options.filter(has_text=code).first.click()
        await page.wait_for_timeout(800)
    await page.keyboard.press("Escape")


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

    async def view_then_apply(self, name, when, from_date, to_date, account=None):
        """Báo cáo chỉ tính số khi bấm thêm "Áp dụng" trên thanh công cụ: tính giờ lần bấm đó."""
        ui, guide = self.ui, self.guide
        typed = await self.type_period(name, when, from_date, to_date)
        if typed is None:
            return False
        label = f"Từ {from_date} đến {to_date}" if from_date else f"Tính đến {to_date}"
        await ui.page.locator(".dropdown-menu").get_by_text("Áp dụng", exact=True).last.click()
        await ui.page.keyboard.press("Escape")
        apply = await visible(ui.page.get_by_text("Áp dụng", exact=True))
        how = (f'B1: Bấm nút chọn kỳ (1).\nB2: Chọn "Tùy chỉnh" (2).\nB3: Nhập {typed}'
               '\nB5: Bấm "Áp dụng" trên thanh công cụ để tải số liệu (ảnh dưới).')
        if account:
            how += f'\nTrước khi bấm, chọn tài khoản {account} ở bộ lọc "Tài khoản".'
            guide.at(when, "Tài khoản")
            try:
                await pick_toolbar_account(ui, account)
            except (PlaywrightError, AssertionError) as error:
                guide.add_error(f"Không chọn được tài khoản {account}: {short(error)}")
                await shot(ui, guide, [], "MÀN HÌNH LÚC LỖI khi chọn tài khoản.")
                return False
            guide.at(when, "Áp dụng")
        guide.set_how(how)
        await shot(ui, guide, [apply], 'Sau khi chọn kỳ, bấm "Áp dụng" trên thanh công cụ (1).')

        async def load():
            await apply.click()
            await visible(ui.page.get_by_text(label), timeout=TIMEOUT_MS)

        viewed = await self.press("view", "Áp dụng (thanh công cụ)", apply, load)
        if viewed:
            await self.result_shot(label)
        return viewed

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
                                 suffixes=FILE_HEADS[action][0]))


# -------------------------------------------------------------------------------------
#  Các báo cáo: mỗi hàm là các bước của đúng một báo cáo
# -------------------------------------------------------------------------------------
async def test_s03adn(ui, guide):
    """Sổ nhật ký chung (S03a-DN) — hộp thoại điều kiện có đủ nút xem và nút in."""
    report = REPORTS[CASE_DATA["test_s03adn"]["report"]]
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


async def test_s03bdn(ui, guide):
    """Sổ cái tài khoản (S03b-DN) — hộp thoại điều kiện có đủ nút xem và nút in. Chọn từ dữ liệu
    thật: tài khoản 111*.
    """
    report = REPORTS[CASE_DATA["test_s03bdn"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_ids = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "account_ids", account)
            marks.append(widget(wizard, "account_ids"))
            said.append(f'Chọn "{account}" (3).')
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


async def test_so_cai(ui, guide):
    """Sổ cái — báo cáo trên thanh công cụ. Mỗi kỳ: chọn kỳ, bấm "Áp dụng", in PDF, in Excel."""
    report = REPORTS[CASE_DATA["test_so_cai"]["report"]]
    run = Run(ui, guide, report)
    if not await run.open_report_screen():
        run.finish()
    excel = await run.excel_label()

    for name, from_date, to_date in RANGE_PERIODS:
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


async def test_s38dn(ui, guide):
    """Sổ chi tiết tài khoản (S38-DN) — hộp thoại điều kiện có đủ nút xem và nút in. Chọn từ dữ
    liệu thật: tài khoản 131*.
    """
    report = REPORTS[CASE_DATA["test_s38dn"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_ids = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await choose_radio_label(wizard, "Tài khoản")
            marks.append(wizard.locator(".o_radio_item").filter(has_text="Tài khoản"))
            said.append('Chọn "Tài khoản" (3).')
            await pick_record(ui, wizard, "account_ids", account)
            marks.append(widget(wizard, "account_ids"))
            said.append(f'Chọn "{account}" (4).')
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


async def test_s38dn_cc1(ui, guide):
    """Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 — hộp thoại điều kiện; xem rồi in bằng PDF/XLSX trên
    màn hình báo cáo. Chọn từ dữ liệu thật: tài khoản 111*.
    """
    report = REPORTS[CASE_DATA["test_s38dn_cc1"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_id = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "account_id", account)
            marks.append(widget(wizard, "account_id"))
            said.append(f'Chọn "{account}" (3).')
            return wizard, marks, said

        # 1. Xem báo cáo
        if run.skip("view") or not await run.wizard_view(
                name, when, from_date, to_date, conditions):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, await run.excel_label())

    await run.compare_periods()
    run.finish()


async def test_bang_ke_chung_tu(ui, guide):
    """Bảng kê chứng từ (S42a-DN) — báo cáo trên thanh công cụ. Mỗi kỳ: chọn kỳ, bấm thêm "Áp
    dụng" trên thanh công cụ, in PDF, in Excel. Phải chọn bộ lọc "Tài khoản" trước: không
    chọn gì thì quá 4 phút không ra (khảo sát 13/12/2026).
    """
    report = REPORTS[CASE_DATA["test_bang_ke_chung_tu"]["report"]]
    run = Run(ui, guide, report)
    if not await run.open_report_screen():
        run.finish()
    excel = await run.excel_label()
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] bộ lọc Tài khoản = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)
        if run.skip("view"):
            continue
        await run.reopen_if_lost()
        # 1. Xem báo cáo (nút hỏng thì màn hình còn là kỳ cũ: không in)
        if not await run.view_then_apply(name, when, from_date, to_date, account):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, excel)

    await run.compare_periods(ui.page.locator(DATE_FILTER_TOGGLE))
    run.finish()


async def test_bang_ke_doi_ung(ui, guide):
    """Bảng kê chứng từ theo tài khoản đối ứng — hộp thoại điều kiện; xem rồi in bằng PDF/XLSX
    trên màn hình báo cáo. Chọn từ dữ liệu thật: tài khoản 111*.
    """
    report = REPORTS[CASE_DATA["test_bang_ke_doi_ung"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_ids = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "account_ids", account)
            marks.append(widget(wizard, "account_ids"))
            said.append(f'Chọn "{account}" (3).')
            return wizard, marks, said

        # 1. Xem báo cáo
        if run.skip("view") or not await run.wizard_view(
                name, when, from_date, to_date, conditions):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, await run.excel_label())

    await run.compare_periods()
    run.finish()


async def test_so_chu_t(ui, guide):
    """Sổ tổng hợp chữ T của một tài khoản — hộp thoại điều kiện; xem rồi in bằng PDF/XLSX trên
    màn hình báo cáo. Chọn từ dữ liệu thật: tài khoản 131*.
    """
    report = REPORTS[CASE_DATA["test_so_chu_t"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_id = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "account_id", account)
            marks.append(widget(wizard, "account_id"))
            said.append(f'Chọn "{account}" (3).')
            return wizard, marks, said

        # 1. Xem báo cáo
        if run.skip("view") or not await run.wizard_view(
                name, when, from_date, to_date, conditions):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, await run.excel_label())

    await run.compare_periods()
    run.finish()


async def test_bang_ke_hop_dong(ui, guide):
    """Bảng kê chứng từ theo hợp đồng — báo cáo trên thanh công cụ. Mỗi kỳ: chọn kỳ, bấm "Áp
    dụng", in PDF, in Excel.
    """
    report = REPORTS[CASE_DATA["test_bang_ke_hop_dong"]["report"]]
    run = Run(ui, guide, report)
    if not await run.open_report_screen():
        run.finish()
    excel = await run.excel_label()

    for name, from_date, to_date in RANGE_PERIODS:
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


async def test_chung_tu_ghi_so(ui, guide):
    """Chứng từ ghi sổ (S02a-DN) — báo cáo trên thanh công cụ. Mỗi kỳ: chọn kỳ, bấm "Áp dụng",
    in PDF, in Excel.
    """
    report = REPORTS[CASE_DATA["test_chung_tu_ghi_so"]["report"]]
    run = Run(ui, guide, report)
    if not await run.open_report_screen():
        run.finish()
    excel = await run.excel_label()

    for name, from_date, to_date in RANGE_PERIODS:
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


async def test_s05dn(ui, guide):
    """Nhật ký – Chứng từ, Bảng kê (S05-DN) — hộp thoại điều kiện; xem rồi in bằng PDF/XLSX trên
    màn hình báo cáo. Chọn từ dữ liệu thật: tài khoản 111*.
    """
    report = REPORTS[CASE_DATA["test_s05dn"]["report"]]
    run = Run(ui, guide, report)
    account = await busiest_account(ui, report["account"], YEAR)
    print(f"[DATA] account_ids = {account}", flush=True)

    for name, from_date, to_date in RANGE_PERIODS:
        when = period_text(name, from_date, to_date)

        async def conditions(from_date=from_date, to_date=to_date):
            """Mở hộp thoại và nhập điều kiện của kỳ này."""
            wizard = await open_wizard(ui, report["action"])
            await type_value(wizard, "date_from", from_date)
            await type_value(wizard, "date_to", to_date)
            marks = [widget(wizard, "date_from"), widget(wizard, "date_to")]
            said = [f"Nhập từ ngày {from_date} (1), đến ngày {to_date} (2)."]
            await pick_record(ui, wizard, "account_ids", account)
            marks.append(widget(wizard, "account_ids"))
            said.append(f'Chọn "{account}" (3).')
            return wizard, marks, said

        # 1. Xem báo cáo
        if run.skip("view") or not await run.wizard_view(
                name, when, from_date, to_date, conditions):
            continue
        await run.read_screen(name, when)
        # 2. In PDF
        await run.print_from_screen("pdf", name, when, "PDF")
        # 3. In Excel
        await run.print_from_screen("excel", name, when, await run.excel_label())

    await run.compare_periods()
    run.finish()
