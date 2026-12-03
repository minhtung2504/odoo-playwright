"""Small live suite with persisted assertions and isolated test data."""
import pytest
from playwright.async_api import expect

from odoo_playwright.testing.support import open_contacts, saved_partner, show_step

pytestmark = [pytest.mark.integration, pytest.mark.smoke]


async def test_login_and_contacts(async_odoo_ui):
    ui = async_odoo_ui
    await expect(ui.page.locator(".o_web_client")).to_be_visible()
    await expect(ui.page.locator("#login")).to_have_count(0)
    await open_contacts(ui)
    assert await ui.get_current_model() == "res.partner"


async def test_contact_create_edit_search_delete(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-contact"
    data.register("res.partner", "name", name)
    await open_contacts(ui)
    await show_step(ui, "Tạo liên hệ test")
    await ui.click_create()
    await ui.fill_field("name", name)
    await ui.fill_field("email", "initial@example.invalid")
    await ui.click_save()
    record = await saved_partner(data, name)
    assert record["email"] == "initial@example.invalid"

    await show_step(ui, "Sửa email của liên hệ test")
    await ui.fill_field("email", "edited@example.invalid")
    await ui.click_save()
    record = await saved_partner(data, name)
    assert record["email"] == "edited@example.invalid"

    await open_contacts(ui)
    if await ui.get_current_view_type() != "list":
        await ui.switch_view("list")
    await show_step(ui, "Tìm đúng liên hệ vừa tạo")
    await ui.search(name)
    row = ui.page.locator(".o_data_row").filter(has_text=name)
    await expect(row).to_have_count(1)
    await row.click()
    await show_step(ui, "Xóa liên hệ test")
    await ui.click_delete()
    assert await data.call("res.partner", "search_count", [[("name", "=", name)]]) == 0
    await show_step(ui, "Hoàn tất: đã kiểm tra tạo, sửa, tìm và xóa")


async def test_logout(async_odoo_ui, odoo_config):
    from odoo_playwright.authentication import configured_storage_state
    if configured_storage_state(odoo_config):
        pytest.skip("Logout would invalidate the shared OTP session; use a separate password-only test account")
    await async_odoo_ui.logout()
    await expect(async_odoo_ui.page.locator("#login")).to_be_visible()
