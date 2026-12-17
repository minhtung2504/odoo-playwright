"""In, gửi và xem trước chứng từ (account.move).

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_send_print/test_account_move_send_print.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_send_print/results/.

KHÔNG gửi email: nút Gửi & in chỉ được kiểm tra hiện hay ẩn. Các case vào sổ để lại chứng từ Đã hủy.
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

import io
import re
import zipfile
from decimal import Decimal

import pytest
import pytest_asyncio
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán in phiếu kế toán tổng hợp, gửi và xem trước hóa đơn bán.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
PURCHASE = am.Doc(
    move_type="in_invoice", menu="account_move", journal="BILL", account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"})
ENTRY = am.Doc(move_type="entry", menu="account_move_journal_entry", journal="KTH")
PRINT_NAME = "Phiếu kế toán tổng hợp (.pdf)"
PRINT_NAME_ANY = "Phiếu kế toán tổng hợp"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_print_general_voucher": {
        "debit": [("156101", Decimal("100000"))], "credit": [("711801", Decimal("100000"))]},
    # Nhiều Nợ nhiều Có (QC 8455 TC05).
    "test_voucher_lists_all_lines": {
        "debit": [("156101", Decimal("100000")), ("156101", Decimal("50000"))],
        "credit": [("711801", Decimal("120000")), ("711801", Decimal("30000"))]},
    "test_send_button_visibility": {"button": "action_invoice_sent"},
    "test_preview_opens_portal": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_print_general_voucher": ("In Phiếu kế toán tổng hợp", "Tải được bản in (QC 8455 TC01)."),
    "test_voucher_lists_all_lines": ("Đủ dòng Nợ/Có", "Bản in có đủ mọi dòng (QC 8455 TC05)."),
    "test_send_button_visibility": ("Nút Gửi & in", "Chỉ hóa đơn bán đã vào sổ có nút. Không bấm."),
    "test_preview_opens_portal": ("Xem trước", "Mở trang portal đúng hóa đơn."),
}
FLOWS = {
    "test_print_general_voucher": ["Lập và vào sổ bút toán", "In phiếu"],
    "test_voucher_lists_all_lines": ["Lập và vào sổ bút toán", "In phiếu"],
    "test_send_button_visibility": ["So nút trên hóa đơn nháp", "Hóa đơn bán đã vào sổ", "Hóa đơn mua đã vào sổ"],
    "test_preview_opens_portal": ["Bấm Xem trước"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: in, gửi và xem trước chứng từ",
    subject="in và xem trước chứng từ kế toán",
    stem="HuongDan_KeToan_in_gui",
    cases=CASES,
    flows=FLOWS,
    notes=("Không gửi email trong bộ test này.",),
)


@pytest_asyncio.fixture(loop_scope="module")
async def entry_master(data):
    return await am.resolve_master(data, ENTRY)


@pytest_asyncio.fixture(loop_scope="module")
async def purchase_master(data):
    return await am.resolve_master(data, PURCHASE)


async def posted_entry(ui, data, master, case, guide):
    await guide.step(ui, "Lập và vào sổ bút toán", "Các dòng Nợ và Có cân nhau.")
    await am.new_entry(ui, data, ENTRY, master)
    for side in ("debit", "credit"):
        for account, amount in case[side]:
            await am.entry_line(ui, data, ENTRY, account, side, amount)
    await am.click_save(ui)
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    move = await am.only_move(data)
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, move["id"], "posted")
    await guide.shot(ui)
    return posted


async def print_file(ui, label):
    """Chọn một mẫu trong menu In và trả về (tên mẫu, nội dung file server trả về)."""
    menu = await ui.open_action_menu()
    item = menu.get_by_text(label, exact=True)
    if not await item.count():
        toggle = menu.get_by_text(re.compile(r"^\s*(In|Print)\s*$")).first
        await toggle.click()
        item = ui.page.locator(".o-dropdown--menu").get_by_text(label, exact=True)
    async with ui.page.expect_response(lambda r: "/report/download" in r.url, timeout=90000) as info:
        await item.first.click()
    response = await info.value
    content = await response.body()
    if "text/html" in (response.headers.get("content-type") or ""):
        # Server trả trang lỗi thay vì file.
        reason = re.search(r"[A-Za-z_.]*(Error|BadZipFile|Exception)[^\<]{0,200}", content.decode("utf-8", "ignore")
                           .replace("Odoo Server Error", ""))
        raise AssertionError(f"Server không in được '{label}': {reason.group(0) if reason else content[:300]}")
    return label, content


def printed_text(content):
    """Chữ trong bản in PDF, Excel hoặc Word."""
    if content.startswith(b"%PDF"):
        import pdfplumber

        with pdfplumber.open(io.BytesIO(content)) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)
    assert content.startswith(b"PK"), f"File tải về không phải PDF, Excel hay Word: {content[:200]!r}"
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        parts = [name for name in archive.namelist() if name.endswith(".xml")]
        return re.sub(r"<[^>]+>", " ", " ".join(archive.read(name).decode("utf-8", "ignore")
                                                for name in parts))


async def test_print_general_voucher(ui, data, entry_master, guide):
    """QC 8455 TC01 (Chưa đạt). ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): server báo zipfile.BadZipFile trong
    xboss/report/xb_report_office (py3o không đọc được file mẫu in). Giữ nguyên assert cho tới khi sửa."""
    case = CASE_DATA["test_print_general_voucher"]
    posted = await posted_entry(ui, data, entry_master, case, guide)
    await guide.step(ui, "In phiếu", "Menu bánh răng, mục In, chọn Phiếu kế toán tổng hợp.")
    name, content = await print_file(ui, PRINT_NAME_ANY)
    print(f"  File in: {name} ({len(content)} byte)")
    await guide.shot(ui)
    assert posted["name"] in printed_text(content), f"Bản in {name} không có số chứng từ {posted['name']}"


async def test_voucher_lists_all_lines(ui, data, entry_master, guide):
    """QC 8455 TC05. ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): server báo zipfile.BadZipFile trong
    xboss/report/xb_report_office (py3o không đọc được file mẫu in). Giữ nguyên assert cho tới khi sửa."""
    case = CASE_DATA["test_voucher_lists_all_lines"]
    await posted_entry(ui, data, entry_master, case, guide)
    await guide.step(ui, "In phiếu", "In bản PDF rồi đối chiếu từng dòng.")
    name, content = await print_file(ui, PRINT_NAME)
    await guide.shot(ui)
    text = printed_text(content)
    for index in range(1, len(case["debit"]) + len(case["credit"]) + 1):
        assert f"dong {index}" in " ".join(text.split()), f"Bản in {name} thiếu dòng {index}:\n{text[:1500]}"
    for account, amount in case["debit"] + case["credit"]:
        shown = f"{int(amount):,}"
        assert account in text, f"Bản in thiếu tài khoản {account}"
        assert shown in text or shown.replace(",", ".") in text, f"Bản in thiếu số tiền {shown}:\n{text[:1500]}"


async def test_send_button_visibility(ui, data, master, purchase_master, guide):
    button = CASE_DATA["test_send_button_visibility"]["button"]
    await guide.step(ui, "So nút trên hóa đơn nháp", "Hóa đơn nháp chưa có nút Gửi & in.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True)
    sale = await am.save_draft(ui, data)
    await expect(am.status_button(ui, "action_post").first).to_be_visible()
    await expect(am.status_button(ui, button)).to_have_count(0)
    await guide.shot(ui)

    await guide.step(ui, "Hóa đơn bán đã vào sổ", "Nút Gửi & in hiện ra, không bấm.")
    await am.press(ui, "action_post")
    await am.wait_state(data, sale["id"], "posted")
    await expect(am.status_button(ui, button).first).to_be_visible()
    await guide.shot(ui)

    await guide.step(ui, "Hóa đơn mua đã vào sổ", "Không có nút Gửi & in.")
    await am.create_posted_invoice(ui, data, PURCHASE, purchase_master, known=[sale["id"]])
    await expect(am.status_button(ui, "button_draft").first).to_be_visible()
    await expect(am.status_button(ui, button)).to_have_count(0)
    await guide.shot(ui)


async def test_preview_opens_portal(ui, data, master, guide):
    posted = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Bấm Xem trước", "Trang portal hiện đúng số hóa đơn.")
    await am.press(ui, "preview_invoice")
    await expect(ui.page).to_have_url(re.compile(rf"/my/invoices/{posted['id']}\b"), timeout=60000)
    await expect(ui.page.locator("body")).to_contain_text(posted["name"], timeout=60000)
    await guide.shot(ui)
    await ui.page.goto("about:blank")
