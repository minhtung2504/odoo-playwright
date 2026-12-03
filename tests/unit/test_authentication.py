import pytest

from odoo_playwright.authentication import configured_storage_state, save_identity, verify_identity
from odoo_playwright.configuration import OdooConfig


def test_state_is_bound_to_database_and_user(tmp_path, monkeypatch):
    path = tmp_path / "state.json"
    path.write_text("{}")
    monkeypatch.setenv("ODOO_STORAGE_STATE", str(path))
    config = OdooConfig(base_url="https://example.invalid", username="one", password="pw", database="test")
    with pytest.raises(ValueError, match="another"):
        configured_storage_state(config)
    save_identity(config, path)
    assert configured_storage_state(config) == str(path)
    config.database = "different"
    with pytest.raises(ValueError, match="another"):
        configured_storage_state(config)


@pytest.mark.parametrize("session", [{}, {"uid": 1, "db": "wrong"},
    {"uid": 1, "db": "test", "username": "wrong"}])
def test_session_identity_rejects_wrong_or_expired_session(session):
    config = OdooConfig(username="test-user", database="test")
    with pytest.raises(ValueError):
        verify_identity(session, config)
