import json

import pytest

from odoo_playwright.menus import MenuError, get_menu, load_menus


def write(folder, name, data):
    (folder / f"{name}.json").write_text(json.dumps(data) if not isinstance(data, str) else data,
                                         encoding="utf-8")


def test_menus_are_read_from_json_files(tmp_path):
    write(tmp_path, "sales", {"app": "Bán hàng", "path": "/odoo/sales",
                              "submenus": {"quotations": "Đơn hàng / Báo giá"}})
    write(tmp_path, "contacts", {"app": "Contacts"})
    menus = load_menus(tmp_path)
    assert set(menus) == {"sales", "contacts"}
    assert menus["sales"].path == "/odoo/sales"
    assert menus["sales"].submenu("quotations") == ("Đơn hàng", "Báo giá")
    assert menus["contacts"].path == "" and menus["contacts"].app == "Contacts"


def test_menu_folder_comes_from_env(tmp_path, monkeypatch):
    write(tmp_path, "inventory", {"app": "Inventory"})
    monkeypatch.setenv("ODOO_MENUS_DIR", str(tmp_path))
    assert get_menu("inventory").app == "Inventory"


@pytest.mark.parametrize("content", ["{not json", '["a"]', '{"app": ""}', '{"app": "X", "other": 1}',
                                     '{"app": "X", "submenus": {"a": ""}}'])
def test_invalid_menu_file_names_the_file(tmp_path, content):
    write(tmp_path, "broken", content)
    with pytest.raises(MenuError, match="broken.json"):
        load_menus(tmp_path)


def test_missing_menu_and_submenu_are_reported(tmp_path):
    write(tmp_path, "sales", {"app": "Sales"})
    with pytest.raises(MenuError, match="menus/purchase.json"):
        get_menu("purchase", tmp_path)
    with pytest.raises(MenuError, match="no submenu 'orders'"):
        get_menu("sales", tmp_path).submenu("orders")
