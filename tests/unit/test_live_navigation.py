import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from odoo_playwright.authentication import active_browser_endpoint, identity
from odoo_playwright.configuration import OdooConfig
from odoo_playwright.ui_async import AsyncOdooUI


@pytest.mark.parametrize("model,accepted", [("res.partner", True), ("res.partner.type", False)])
async def test_action_navigation_rejects_wrong_model(model, accepted):
    response = SimpleNamespace(ok=True, json=AsyncMock(return_value={
        "result": {"id": 660, "res_model": model, "view_mode": "kanban,list,form"}}))
    page = SimpleNamespace(request=SimpleNamespace(post=AsyncMock(return_value=response)))
    ui = AsyncOdooUI(page)
    ui.navigate = AsyncMock()
    if accepted:
        await ui.open_action("contacts.action_contacts", "res.partner")
        ui.navigate.assert_awaited_once_with("/web#action=660&model=res.partner&view_type=kanban")
    else:
        with pytest.raises(ValueError, match="expected model"):
            await ui.open_action("contacts.action_contacts", "res.partner")
        ui.navigate.assert_not_awaited()


def test_persistent_browser_requires_matching_authenticated_identity(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    directory = tmp_path / ".auth"
    directory.mkdir()
    path = directory / "browser-session.json"
    config = OdooConfig(username="test", database="test")
    data = {"identity": identity(config), "endpoint": "http://127.0.0.1:9223", "authenticated": False}
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="OTP"):
        active_browser_endpoint(config)
    data["authenticated"] = True
    path.write_text(json.dumps(data))
    assert active_browser_endpoint(config) == "http://127.0.0.1:9223"
    data["endpoint"] = "https://external.invalid"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Unexpected"):
        active_browser_endpoint(config)
