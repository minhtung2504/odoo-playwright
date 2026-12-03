"""Bind reusable authenticated browser state to one Odoo target and account."""
from __future__ import annotations

import json
from pathlib import Path

from odoo_playwright.configuration import Settings


def state_path():
    return Path(Settings.load().storage_state).resolve()


def identity(config):
    return {"url": config.base_url.rstrip("/"), "database": config.database,
            "username": config.username}


def save_identity(config, path):
    Path(str(path) + ".meta.json").write_text(json.dumps(identity(config)), encoding="utf-8")


def configured_storage_state(config):
    path = state_path()
    if not path.exists():
        return None
    metadata = Path(str(path) + ".meta.json")
    if not metadata.exists() or json.loads(metadata.read_text(encoding="utf-8")) != identity(config):
        raise ValueError("Saved session belongs to another target/account. Run scripts/auth_setup.py again.")
    return str(path)


def verify_identity(session, config):
    if not session.get("uid"):
        raise ValueError("Saved Odoo session expired or requires OTP. Run scripts/auth_setup.py.")
    if session.get("db") != config.database:
        raise ValueError("Authenticated session database differs from ODOO_DB")
    if session.get("username") and session["username"] != config.username:
        raise ValueError("Authenticated session user differs from ODOO_USER")

def active_browser_endpoint(config):
    """Use only the managed local browser that belongs to this test identity."""
    metadata = Path(".auth/browser-session.json")
    if not metadata.exists():
        return None
    service = json.loads(metadata.read_text(encoding="utf-8"))
    if service.get("identity") != identity(config):
        raise ValueError("The open test browser belongs to another target/account")
    if not service.get("authenticated"):
        raise ValueError("Complete OTP in the open test browser before running live tests")
    endpoint = service.get("endpoint")
    expected = Settings.load().cdp_endpoint
    if endpoint != expected:
        raise ValueError(f"Unexpected test browser endpoint {endpoint!r}; ODOO_CDP_ENDPOINT is {expected!r}")
    return endpoint
