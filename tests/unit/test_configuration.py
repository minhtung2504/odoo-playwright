import pytest

from odoo_playwright.configuration import OdooConfig, Settings, load_test_env


def test_dotenv_does_not_override_exported_values(tmp_path, monkeypatch):
    path = tmp_path / ".env"
    path.write_text("ODOO_USER=from-file\nODOO_DB=isolated\n")
    monkeypatch.setenv("ODOO_USER", "exported")
    monkeypatch.delenv("ODOO_DB", raising=False)
    load_test_env(path)
    assert OdooConfig().username == "exported"
    assert OdooConfig().database == "isolated"


def test_live_requires_explicit_config(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("ODOO_ENV_FILE", str(tmp_path / "missing.env"))
    for key in ("ODOO_URL", "ODOO_USER", "ODOO_PASSWORD", "ODOO_DB"):
        monkeypatch.delenv(key, raising=False)
    with pytest.raises(ValueError, match="ODOO_URL"):
        OdooConfig.require_live()


@pytest.mark.parametrize("url", ["file:///tmp/test", "localhost:8069", "https://"])
def test_live_rejects_invalid_url(tmp_path, monkeypatch, url):
    monkeypatch.chdir(tmp_path)
    for key, value in dict(ODOO_URL=url, ODOO_USER="user", ODOO_PASSWORD="secret", ODOO_DB="test").items():
        monkeypatch.setenv(key, value)
    with pytest.raises(ValueError, match="HTTP"):
        OdooConfig.require_live()


def test_common_env_fills_what_dotenv_leaves_unset(tmp_path, monkeypatch):
    (tmp_path / ".env").write_text("ODOO_TEST_VENDOR=from-dotenv\n")
    (tmp_path / "common.env").write_text("ODOO_TEST_VENDOR=from-common\nODOO_TEST_PRODUCT=common-product\n")
    for key in ("ODOO_TEST_VENDOR", "ODOO_TEST_PRODUCT"):
        monkeypatch.delenv(key, raising=False)
    settings = Settings.load(tmp_path / ".env")
    assert settings.test_vendor == "from-dotenv"
    assert settings.test_product == "common-product"
