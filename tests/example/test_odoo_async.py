"""Minimal async example; CRUD assertions are in the regression/smoke suites."""
from playwright.async_api import expect

from odoo_playwright.testing.support import open_contacts


async def test_async_login_and_contacts(async_odoo_ui):
    await expect(async_odoo_ui.page.locator(".o_web_client")).to_be_visible()
    await open_contacts(async_odoo_ui)
    assert await async_odoo_ui.get_current_model() == "res.partner"
    assert await async_odoo_ui.get_current_view_type() in ("list", "kanban")
