"""Minimal sync example; full CRUD coverage lives in the regression/smoke suites."""
from playwright.sync_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.menus import get_menu


def test_sync_login_and_contacts(odoo_ui):
    expect(odoo_ui.page.locator(".o_web_client")).to_be_visible()
    menu = get_menu("contacts", Settings.load().menus_dir)
    if menu.path:
        odoo_ui.navigate(menu.path)
    else:
        odoo_ui.go_to_app(menu.app)
    assert odoo_ui.get_current_model() == "res.partner"
    assert odoo_ui.get_current_view_type() in ("list", "kanban")
