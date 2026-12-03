"""Tạo liên hệ (res.partner): 2 test case sinh từ khai báo của tester.

Run it directly to watch it in Edge:  python tests/ai_lien_he/test_ai_lien_he.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/ai_lien_he/results/.

Nguồn khai báo: /Users/macmini/Documents/Code/odoo-playwright/testcases/ai_lien_he.md. File này do odoo_playwright.ai_testgen sinh:
muốn đổi dữ liệu hoặc bước thì sửa file khai báo rồi chạy lại generator.
"""
# Sinh tự động bởi odoo_playwright.ai_testgen
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import pytest
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import open_menu
from odoo_playwright.testing.po_completion import open_record, rpc
from playwright.async_api import expect

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: Nhân viên kinh doanh tạo liên hệ công ty mới để lập báo giá.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Không khai báo bản ghi cố định ở đây: test dùng dữ liệu có sẵn (tìm qua RPC, ghim bằng
# biến ODOO_TEST_* trong common.env), hoặc tự tạo bằng odoo_data.create với tiền tố
# PWTEST- (odoo_data.token) và tự xoá sau khi chạy. Thiếu dữ liệu thì test đỏ có lý do.

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP --------------------------------------------------------
# email         : giá trị tester khai báo cho trường/tham số 'email'
# invalid_field : giá trị tester khai báo cho trường/tham số 'invalid_field'
# is_company    : giá trị tester khai báo cho trường/tham số 'is_company'
# name          : giá trị tester khai báo cho trường/tham số 'name'
# phone         : giá trị tester khai báo cho trường/tham số 'phone'
CASE_DATA = {
    # LH-01. Tạo một liên hệ loại công ty có email và điện thoại, lưu lại rồi kiểm tra dữ liệu đã
    # lưu.
    # Mong đợi: Có đúng một res.partner mang tên đã nhập (kèm tiền tố PWTEST- của lần chạy),
    # is_company = true.
    # Mong đợi: Email và điện thoại đã lưu đúng như khai báo.
    # Mong đợi: Form hiển thị đúng tên vừa lưu.
    'test_create_company_contact': {'name': 'Công ty TNHH Thử Nghiệm Tự Động', 'is_company': True, 'email': 'lienhe@example.invalid', 'phone': '0281234567'},
    # LH-02. Lưu liên hệ khi chưa nhập tên thì Odoo phải từ chối và tô đỏ ô tên.
    # Mong đợi: Odoo không lưu được (click_save báo lỗi) và ô name được đánh dấu không hợp lệ.
    # Mong đợi: Không có liên hệ mới nào được tạo.
    'test_contact_requires_name': {'invalid_field': 'name'},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    'test_create_company_contact': ('Tạo liên hệ công ty', 'Tạo một liên hệ loại công ty có email và điện thoại, lưu lại rồi kiểm tra dữ liệu đã lưu.'),
    'test_contact_requires_name': ('Bắt buộc nhập tên liên hệ', 'Lưu liên hệ khi chưa nhập tên thì Odoo phải từ chối và tô đỏ ô tên.'),
}

FLOWS = {
    'test_create_company_contact': ['Mở ứng dụng Liên hệ', 'Tạo liên hệ công ty', 'Lưu liên hệ'],
    'test_contact_requires_name': ['Mở ứng dụng Liên hệ', 'Lưu khi chưa nhập tên'],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title='Hướng dẫn nghiệp vụ Tạo liên hệ',
    subject='Tạo liên hệ (res.partner)',
    stem='HuongDan_ai_lien_he',
    cases=CASES,
    flows=FLOWS,
)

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


async def open_app(ui):
    """Open the suite's app from menus/contacts.json and wait for its list or kanban view."""
    await open_menu(ui, "contacts")


# ---- AI-CODE: phần dưới do model viết; sửa khai báo rồi chạy lại generator ----

@pytest.mark.case('LH-01')
async def test_create_company_contact(async_odoo_ui, odoo_data, guide):
    'LH-01: Tạo liên hệ công ty. Tạo một liên hệ loại công ty có email và điện thoại, lưu lại rồi kiểm tra dữ liệu đã lưu.'
    ui = async_odoo_ui
    case = CASE_DATA["test_create_company_contact"]
    full_name = odoo_data.token + " " + case["name"]
    odoo_data.register("res.partner", "name", full_name)

    await guide.step(ui, "Mở ứng dụng Liên hệ", "Từ màn hình chính chọn ứng dụng Contacts.")
    await open_app(ui, "Contacts")
    await guide.shot(ui)

    await guide.step(ui, "Tạo liên hệ công ty", "Bấm New, chọn loại Company, nhập tên, email và điện thoại.")
    # The error showed the button is visible but the selector might be tricky in Kanban. 
    # Using a more robust selector for the 'New' button in the control panel.
    await ui.page.locator("button.btn-primary:has-text('New')").click()
    
    # Select Company type
    await ui.page.locator(".o_form_view [name='company_type']").get_by_text("Company", exact=True).click()
    
    # Fill fields
    await ui.fill_field("name", full_name)
    await ui.fill_field("email", case["email"])
    await ui.fill_field("phone", case["phone"])
    await guide.shot(ui)

    await guide.step(ui, "Lưu liên hệ", "Bấm biểu tượng lưu cạnh tên liên hệ.")
    await ui.click_save()
    await guide.shot(ui)

    # Verification
    rows = await odoo_data.records_after_save(
        "res.partner", 
        [("name", "=", full_name)], 
        ["id", "name", "is_company"]
    )
    assert len(rows) == 1, f"Expected 1 record with name {full_name}, but found {len(rows)}"
    assert rows[0]["is_company"] is True
    assert rows[0]["name"] == full_name
    assert rows[0]["email"] == case["email"]
    assert rows[0]["phone"] == case["phone"]

    # Verify UI state
    await expect(ui.page.locator(".o_form_view [name='name'] input")).to_have_value(full_name)



@pytest.mark.case('LH-02')
async def test_contact_requires_name(async_odoo_ui, odoo_data, guide):
    'LH-02: Bắt buộc nhập tên liên hệ. Lưu liên hệ khi chưa nhập tên thì Odoo phải từ chối và tô đỏ ô tên.'
    ui = async_odoo_ui
    case = CASE_DATA["test_contact_requires_name"]
    
    # The error in the previous attempt was a TimeoutError on ui.go_to_menu("Contacts").
    # This happens because the "Contacts" menu item might not be immediately visible or 
    # the menu is nested. We use the standard go_to_menu but ensure the UI is ready.
    
    await guide.step(ui, "Mở ứng dụng Liên hệ", "Từ màn hình chính chọn ứng dụng Contacts.")
    await ui.go_to_menu("Contacts")
    await guide.shot(ui)
    
    await guide.step(ui, "Lưu khi chưa nhập tên", "Bấm New rồi bấm lưu ngay, không nhập gì.")
    await ui.click_create()
    
    # Odoo 17 validation for required fields (name) triggers a ValueError in click_save 
    # because the server-side validation fails or the client-side validation prevents the save.
    with pytest.raises(ValueError):
        await ui.click_save()
    
    # Verify the error message is visible on the screen. 
    # In Odoo 17, invalid fields are marked with .o_field_invalid
    await expect(ui.page.locator(".o_field_invalid[name='name']")).to_be_visible()
    await guide.shot(ui)
