"""Real Chromium tests using local HTML; no Odoo network or database."""
import pytest
from playwright.async_api import expect

from odoo_playwright.ui import OdooUI
from odoo_playwright.ui_async import AsyncOdooUI

HTML = """<div class="o_web_client"><div class="o_form_view">
<div class="o_field_widget" name="name"><input></div>
<div class="o_field_widget" name="note"><textarea></textarea></div>
<div class="o_field_widget" name="active"><input type="checkbox"></div>
<div class="o_field_widget" name="readonly">Saved value</div>
<div class="o_field_widget" name="country"><select><option>Vietnam</option><option>Japan</option></select></div>
<div class="o_field_widget o_field_many2one" name="partner_id"><div><input></div></div>
<!-- Odoo 17 renders autocomplete records as <li class="o-autocomplete--dropdown-item">; the
     "Create ..." entries carry o_m2o_dropdown_option so records can be told apart from them. -->
<ul class="o-autocomplete--dropdown-menu" style="display:none">
<li class="o-autocomplete--dropdown-item" onclick="document.querySelector('[name=partner_id] input').value=this.textContent;this.parentElement.style.display='none'">Exact Customer</li>
<li class="o-autocomplete--dropdown-item o_m2o_dropdown_option o_m2o_dropdown_option_create_edit">Create and edit...</li>
</ul>
<button class="o_form_button_save" onclick="document.querySelector('[name=name]').classList.add('o_field_invalid')">Save</button>
</div></div>
<script>
document.querySelector('[name=partner_id] input').oninput=()=>{
document.querySelector('.o-autocomplete--dropdown-menu').style.display='block';
};
</script>"""


@pytest.mark.parametrize("field,value", [("name", "Persist me"), ("note", "Long note"),
                                        ("country", "Japan"), ("active", True)])
async def test_async_fill_and_read(async_page, field, value):
    await async_page.set_content(HTML)
    ui = AsyncOdooUI(async_page)
    await ui.fill_field(field, value)
    expected = "True" if value is True else value
    assert await ui.get_field_value(field) == expected


async def test_async_many2one_uses_input_once(async_page):
    await async_page.set_content(HTML)
    ui = AsyncOdooUI(async_page)
    await ui.fill_field("partner_id", "Exact Customer")
    await expect(async_page.locator("[name=partner_id] input")).to_have_value("Exact Customer")
    await expect(async_page.locator(".o-autocomplete--dropdown-menu")).to_be_hidden()


async def test_async_many2one_missing_match_fails_without_enter(async_page):
    await async_page.set_content(HTML)
    await async_page.evaluate("window.enters=0;document.addEventListener('keydown',e=>{if(e.key==='Enter')window.enters++})")
    ui = AsyncOdooUI(async_page)
    # The failure must propagate; an unmatched product must not be auto-created. The dropdown
    # does offer records here, so the mismatch is reported rather than timing out on an empty menu.
    with pytest.raises(ValueError, match="No existing partner_id matches"):
        await ui.fill_many2one("partner_id", "Missing Customer")
    assert await async_page.evaluate("window.enters") == 0


async def test_async_reads_readonly_widget(async_page):
    await async_page.set_content(HTML)
    assert await AsyncOdooUI(async_page).get_field_value("readonly") == "Saved value"


async def test_async_save_rejects_invalid_fields(async_page):
    await async_page.set_content(HTML)
    with pytest.raises(ValueError, match="invalid"):
        await AsyncOdooUI(async_page).click_save()


def test_sync_many2one_and_readonly(page):
    page.set_content(HTML)
    ui = OdooUI(page)
    ui.fill_many2one("partner_id", "Exact Customer")
    assert ui.get_field_value("partner_id") == "Exact Customer"
    assert ui.get_field_value("readonly") == "Saved value"


def test_sync_save_rejects_invalid_fields(page):
    page.set_content(HTML)
    with pytest.raises(ValueError, match="invalid"):
        OdooUI(page).click_save()


@pytest.mark.parametrize("attribute", ["name", "data-field"])
async def test_list_values_and_selection_are_scoped(async_page, attribute):
    await async_page.set_content(f"""<div class="o_web_client"><table class="o_list_view">
    <tr class="o_data_row"><td class="o_list_record_selector"><input type="checkbox"></td>
    <td class="o_data_cell" {attribute}="name"><span>Target</span></td></tr>
    <tr class="o_data_row"><td class="o_list_record_selector"><input type="checkbox"></td>
    <td class="o_data_cell" {attribute}="name"><span>Other</span></td></tr></table>
    <input id="outside" type="checkbox"></div>""")
    ui = AsyncOdooUI(async_page)
    assert await ui.get_list_values(["name"]) == [{"name": "Target"}, {"name": "Other"}]
    await ui.select_list_rows("name", "Target")
    await expect(async_page.locator(".o_data_row").first.locator("input")).to_be_checked()
    await expect(async_page.locator(".o_data_row").last.locator("input")).not_to_be_checked()
    await expect(async_page.locator("#outside")).not_to_be_checked()


async def test_modal_cancel_waits_until_closed(async_page):
    await async_page.set_content("""<div class="o_web_client">
    <div class="modal-dialog"><button onclick="this.parentElement.remove()">Cancel</button></div></div>""")
    ui = AsyncOdooUI(async_page)
    assert await ui.is_modal_open()
    await ui.close_modal()
    assert not await ui.is_modal_open()
