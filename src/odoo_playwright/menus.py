"""Odoo menus declared as JSON files, one file per app, in the `menus/` folder.

`menus/sales.json`::

    {
      "app": "Bán hàng",
      "path": "/odoo/sales",
      "submenus": {"quotations": "Đơn hàng/Báo giá"}
    }

`app` is the app name on the home screen. `path` is optional: a direct URL path, used before
`app` when it is set. `submenus` is optional: a short name mapped to a menu path whose levels
are separated by `/`. The file name (without `.json`) is the menu's name in the code, so
adding an app is just adding a file.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


class MenuError(ValueError):
    """A menu file is missing or malformed."""


@dataclass(frozen=True)
class Menu:
    name: str
    app: str
    path: str = ""
    submenus: dict[str, tuple[str, ...]] = field(default_factory=dict)

    def submenu(self, key: str) -> tuple[str, ...]:
        if key not in self.submenus:
            known = ", ".join(sorted(self.submenus)) or "(none)"
            raise MenuError(f"Menu '{self.name}' has no submenu '{key}'. Declared: {known}")
        return self.submenus[key]


def _parse(file: Path) -> Menu:
    try:
        raw = json.loads(file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise MenuError(f"{file}: invalid JSON ({exc})") from exc
    if not isinstance(raw, dict):
        raise MenuError(f"{file}: expected a JSON object")
    unknown = set(raw) - {"app", "path", "submenus"}
    if unknown:
        raise MenuError(f"{file}: unknown keys {sorted(unknown)}; allowed: app, path, submenus")
    app = raw.get("app", "")
    path = raw.get("path", "")
    submenus = raw.get("submenus", {})
    if not isinstance(app, str) or not isinstance(path, str) or not (app.strip() or path.strip()):
        raise MenuError(f"{file}: needs a text 'app' or 'path'")
    if not isinstance(submenus, dict) or not all(
            isinstance(k, str) and isinstance(v, str) and v.strip() for k, v in submenus.items()):
        raise MenuError(f"{file}: 'submenus' must map names to menu paths like \"Orders/Quotations\"")
    return Menu(
        name=file.stem,
        app=app.strip(),
        path=path.strip(),
        submenus={k: tuple(part.strip() for part in v.split("/") if part.strip())
                  for k, v in submenus.items()},
    )


def load_menus(folder: str | Path | None = None) -> dict[str, Menu]:
    """Every `*.json` in `folder` (default: `ODOO_MENUS_DIR`, i.e. `menus/`), by file name."""
    if folder is None:
        from odoo_playwright.configuration import Settings
        folder = Settings.load().menus_dir
    directory = Path(folder)
    if not directory.is_dir():
        raise MenuError(f"Menu folder not found: {directory.resolve()} (set ODOO_MENUS_DIR)")
    return {file.stem: _parse(file) for file in sorted(directory.glob("*.json"))}


def get_menu(name: str, folder: str | Path | None = None) -> Menu:
    menus = load_menus(folder)
    if name not in menus:
        known = ", ".join(sorted(menus)) or "(none)"
        raise MenuError(f"No menus/{name}.json. Declared menus: {known}")
    return menus[name]
