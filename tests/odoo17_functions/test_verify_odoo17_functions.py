"""Strict live regression checks; UI failures must propagate."""
import pytest
from playwright.async_api import expect

from odoo_playwright.testing.support import open_contacts, saved_partner

pytestmark = pytest.mark.integration

async def open_partner(ui, record_id):
    await ui.navigate("/web#model=res.partner&view_type=form&id=" + str(record_id))
    await expect(ui.page.locator(".o_form_view")).to_be_visible()

async def test_contacts_model_and_view(async_odoo_ui):
    await open_contacts(async_odoo_ui)
    assert await async_odoo_ui.get_current_model() == "res.partner"
    assert await async_odoo_ui.get_current_view_type() in ("list", "kanban")

@pytest.mark.parametrize("field,value", [
    ("email", "regression@example.invalid"), ("phone", "0900000011"), ("mobile", "0900000022")])
async def test_save_and_reload_fields(async_odoo_ui, odoo_data, field, value):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-fields"
    data.register("res.partner", "name", name)
    await open_contacts(ui)
    await ui.click_create()
    await ui.fill_field("name", name)
    await ui.fill_field(field, value)
    await ui.click_save()
    record = await saved_partner(data, name)
    actual = await data.call("res.partner", "read", [[record["id"]]], fields=[field])
    assert actual[0][field] == value
    await ui.page.reload()
    await ui.wait.for_all()
    assert await ui.get_field_value(field) == value

async def test_many2one_country_persists(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    countries = await data.records("res.country", [("code", "=", "VN")], ["id", "display_name"])
    assert len(countries) == 1
    name = data.token + "-country"
    data.register("res.partner", "name", name)
    await open_contacts(ui)
    await ui.click_create()
    await ui.fill_field("name", name)
    await ui.fill_many2one("country_id", countries[0]["display_name"])
    await ui.click_save()
    row = await saved_partner(data, name)
    actual = await data.call("res.partner", "read", [[row["id"]]], fields=["country_id"])
    assert actual[0]["country_id"][0] == countries[0]["id"]

async def test_clear_field_persists(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-clear"
    record_id = await data.create("res.partner", {"name": name, "email": "clear@example.invalid"})
    await open_partner(ui, record_id)
    await ui.clear_field("email")
    await ui.click_save()
    rows = await data.call("res.partner", "read", [[record_id]], fields=["email"])
    assert rows[0]["email"] is False

async def test_discard_does_not_save_changes(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    record_id = await data.create("res.partner", {"name": data.token + "-discard", "email": "old@example.invalid"})
    await open_partner(ui, record_id)
    await ui.fill_field("email", "unsaved@example.invalid")
    await ui.click_discard()
    rows = await data.call("res.partner", "read", [[record_id]], fields=["email"])
    assert rows[0]["email"] == "old@example.invalid"

async def test_search_list_values_and_open(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-search"
    record_id = await data.create("res.partner", {"name": name})
    await open_contacts(ui)
    if await ui.get_current_view_type() != "list":
        await ui.switch_view("list")
    await ui.search(name)
    await expect(ui.get_list_rows()).to_have_count(1)
    values = await ui.get_list_values(["name"])
    assert len(values) == 1 and values[0]["name"] == name
    await ui.click_list_row_by_value("name", name)
    assert (await ui.get_url_fragments())["id"] == str(record_id)

async def test_select_all_marks_visible_row(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-select"
    await data.create("res.partner", {"name": name})
    await open_contacts(ui)
    if await ui.get_current_view_type() != "list":
        await ui.switch_view("list")
    await ui.search(name)
    await expect(ui.get_list_rows()).to_have_count(1)
    await ui.select_all_rows()
    await expect(ui.get_list_rows().locator("input[type=checkbox]")).to_be_checked()

async def test_kanban_opens_expected_contact(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    name = data.token + "-kanban"
    record_id = await data.create("res.partner", {"name": name})
    await open_contacts(ui)
    if await ui.get_current_view_type() != "kanban":
        await ui.switch_view("kanban")
    await ui.search(name)
    cards = ui.get_kanban_cards()
    await expect(cards).to_have_count(1)
    await expect(cards.first).to_contain_text(name)
    await ui.open_kanban_card()
    assert (await ui.get_url_fragments())["id"] == str(record_id)

async def test_cancel_delete_keeps_record(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    record_id = await data.create("res.partner", {"name": data.token + "-cancel-delete"})
    await open_partner(ui, record_id)
    await ui.click_delete(confirm=False)
    assert await ui.is_modal_open()
    await ui.close_modal(save=False)
    assert not await ui.is_modal_open()
    assert await data.call("res.partner", "search_count", [[("id", "=", record_id)]]) == 1

async def test_notebook_activates_selected_tab(async_odoo_ui, odoo_data):
    ui, data = async_odoo_ui, odoo_data
    record_id = await data.create("res.partner", {"name": data.token + "-tab"})
    await open_partner(ui, record_id)
    tab = ui.page.locator(".o_notebook").get_by_role("tab").last
    await expect(tab).to_be_visible()
    await ui.go_to_tab((await tab.inner_text()).strip())
    await expect(tab).to_have_attribute("aria-selected", "true")

async def test_screenshot_and_javascript(async_odoo_ui, tmp_path):
    path = tmp_path / "odoo.png"
    await async_odoo_ui.take_screenshot(str(path))
    assert path.stat().st_size > 100
    assert await async_odoo_ui.execute_js("() => 1 + 1") == 2
