"""Every setting the project reads from the environment, in one place.

Values come from the selected `.env` file (see `.env.example`), then from `common.env` (menus
folder and test data shared by everyone); a variable exported in the shell wins over both. No other module reads `os.environ`: they take a
`Settings` (or `OdooConfig`) instead. Menus are not here: they live in `menus/*.json`
(see `odoo_playwright.menus`).
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

HEADLESS_VIEWPORT = {"width": 1440, "height": 1000}
# Only this flag. Adding --window-position or --window-size beside it makes Chromium honour
# the explicit geometry and open at its default size instead (measured: 1050x732 rather than
# the full 1280x752 work area).
MAXIMIZE_ARGS = ["--start-maximized"]

TRUE_WORDS = ("1", "true", "yes", "on")


COMMON_ENV_FILE = "common.env"


def load_test_env(path: str | Path | None = None) -> Path:
    """Load the selected .env, then `common.env` beside it; neither overrides what is set.

    So the order is: exported variable > .env > common.env (shared menus and test data,
    committed with the project) > the defaults in `Settings`.
    """
    selected = Path(path or os.getenv("ODOO_ENV_FILE", ".env")).resolve()
    load_dotenv(selected, override=False)
    load_dotenv(selected.parent / COMMON_ENV_FILE, override=False)
    return selected


def load_project_env(root: str | Path) -> Path:
    """Load `ODOO_ENV_FILE` (default `.env`) relative to the project root."""
    return load_test_env(Path(root) / os.getenv("ODOO_ENV_FILE", ".env"))


def _text(key: str, default: str = "") -> str:
    return os.getenv(key, default).strip()


def _flag(key: str, default: bool) -> bool:
    raw = _text(key)
    return raw.lower() in TRUE_WORDS if raw else default


def _number(key: str, default: int) -> int:
    raw = _text(key)
    try:
        return int(raw) if raw else default
    except ValueError as exc:
        raise ValueError(key + " phải là số nguyên, không phải " + repr(raw)) from exc


@dataclass(frozen=True)
class Settings:
    """A snapshot of the environment. Call `Settings.load()` again to see later changes."""

    # Connection
    odoo_url: str = "http://localhost:8069"
    odoo_user: str = "admin"
    odoo_password: str = "admin"
    odoo_db: str = "test"
    odoo_version: int = 17
    # Browser
    headless: bool = True
    slow_mo: int = 0
    # SLOW_MO left empty on a headed run: space actions out like a person (click, type, pick).
    headed_slow_mo: int = 700
    viewport: str = ""
    playwright_channel: str = ""
    timeout_ms: int = 30000
    locale: str = "en-US"
    timezone: str = "Asia/Ho_Chi_Minh"
    # Shared, already signed-in browser
    storage_state: str = ".auth/odoo-state.json"
    cdp_endpoint: str = "http://127.0.0.1:9223"
    shared_slow_mo: int = 500
    # Menus (the definitions themselves are JSON files in this folder)
    menus_dir: str = "menus"
    # Folder holding the Odoo export the live tests pick their master data from
    # (see odoo_playwright.testing.live_data); relative paths start at the project root.
    data_export_dir: str = "data-export"
    # Test data
    # Company the tests work in, as its database id (FRM: tests/01_frm_ke_toan). Empty keeps
    # whatever company the saved session was last left in.
    test_company: str = ""
    test_product: str = ""
    test_customer: str = ""
    test_sale_product: str = ""
    test_vendor: str = ""
    test_project: str = ""
    test_journal: str = ""
    test_purchase_journal: str = ""
    # Analytic accounts FRM test documents are booked on, one per plan CC1 makes mandatory.
    test_analytic_ma_vu_viec: str = ""
    test_analytic_department: str = ""
    test_analytic_cost_item: str = ""
    readonly_user: str = ""
    readonly_password: str = ""
    allow_temp_user: bool = False
    decimal_point: str = ""
    vendor_invoice_path: str = ""
    # AR - AP reconciliation (tests/ar_ap_reconciliation): account opened in Receivable/Payable mode
    test_ar_account: str = "131101001"
    test_ap_account: str = "331101001"
    # Nhóm test ghi của màn hình đối soát: chỉ chạy khi tên DB khớp ODOO_TEST_AR_AP_WRITE_DB (DB QA đã duyệt)
    test_ar_ap_write_db: str = ""
    test_ar_ap_qa_partner: str = ""
    test_ar_ap_qa_journal: str = ""
    test_ar_ap_qa_counter_account: str = ""
    # Payment dossier dashboard (tests/payment_dossier_dashboard): pinned records, empty = auto
    test_dossier_department: str = ""
    test_dossier_partner: str = ""
    test_dossier_hold: str = ""
    test_dossier_closed: str = ""
    test_dossier_foreign: str = ""
    # Runner
    test_venv: str = ""
    step_panel: str = "on"
    # Headed runs are paced for a person to follow; headless runs never wait.
    step_pause_ms: int = 3000          # minimum time the step panel stays up
    reading_ms_per_char: int = 45      # the panel stays longer for a longer instruction
    after_step_pause_ms: int = 2500    # hold the screen an action produced before moving on
    result_pause_ms: int = 4000        # how long the Đạt/Lỗi verdict stays up

    @classmethod
    def load(cls, env_file: str | Path | None = None) -> Settings:
        load_test_env(env_file)
        default = cls()
        headless = _flag("HEADLESS", default.headless)
        return cls(
            odoo_url=_text("ODOO_URL", default.odoo_url),
            odoo_user=_text("ODOO_USER", default.odoo_user),
            odoo_password=os.getenv("ODOO_PASSWORD", default.odoo_password),
            odoo_db=_text("ODOO_DB", default.odoo_db),
            odoo_version=_number("ODOO_VERSION", default.odoo_version),
            headless=headless,
            slow_mo=_number("SLOW_MO", default.slow_mo if headless else default.headed_slow_mo),
            viewport=_text("ODOO_VIEWPORT").lower(),
            playwright_channel=_text("PLAYWRIGHT_CHANNEL"),
            timeout_ms=_number("ODOO_TIMEOUT_MS", default.timeout_ms),
            locale=_text("ODOO_LOCALE", default.locale),
            timezone=_text("ODOO_TIMEZONE", default.timezone),
            storage_state=_text("ODOO_STORAGE_STATE", default.storage_state),
            cdp_endpoint=_text("ODOO_CDP_ENDPOINT", default.cdp_endpoint),
            shared_slow_mo=_number("SLOW_MO", default.shared_slow_mo),
            menus_dir=_text("ODOO_MENUS_DIR", default.menus_dir),
            data_export_dir=_text("ODOO_DATA_EXPORT_DIR", default.data_export_dir),
            test_company=_text("ODOO_TEST_COMPANY"),
            test_product=_text("ODOO_TEST_PRODUCT"),
            test_customer=_text("ODOO_TEST_CUSTOMER"),
            test_sale_product=_text("ODOO_TEST_SALE_PRODUCT"),
            test_vendor=_text("ODOO_TEST_VENDOR"),
            test_project=_text("ODOO_TEST_PROJECT"),
            test_journal=_text("ODOO_TEST_JOURNAL"),
            test_purchase_journal=_text("ODOO_TEST_PURCHASE_JOURNAL"),
            test_analytic_ma_vu_viec=_text("ODOO_TEST_ANALYTIC_MA_VU_VIEC"),
            test_analytic_department=_text("ODOO_TEST_ANALYTIC_DEPARTMENT"),
            test_analytic_cost_item=_text("ODOO_TEST_ANALYTIC_COST_ITEM"),
            readonly_user=_text("ODOO_READONLY_USER"),
            readonly_password=os.getenv("ODOO_READONLY_PASSWORD", ""),
            allow_temp_user=_flag("ODOO_ALLOW_TEMP_USER", default.allow_temp_user),
            decimal_point=_text("ODOO_DECIMAL_POINT"),
            vendor_invoice_path=_text("VENDOR_INVOICE_PATH"),
            test_ar_account=_text("ODOO_TEST_AR_ACCOUNT", default.test_ar_account),
            test_ap_account=_text("ODOO_TEST_AP_ACCOUNT", default.test_ap_account),
            test_ar_ap_write_db=_text("ODOO_TEST_AR_AP_WRITE_DB", default.test_ar_ap_write_db),
            test_ar_ap_qa_partner=_text("ODOO_TEST_AR_AP_QA_PARTNER", default.test_ar_ap_qa_partner),
            test_ar_ap_qa_journal=_text("ODOO_TEST_AR_AP_QA_JOURNAL", default.test_ar_ap_qa_journal),
            test_ar_ap_qa_counter_account=_text("ODOO_TEST_AR_AP_QA_COUNTER_ACCOUNT",
                                                default.test_ar_ap_qa_counter_account),
            test_dossier_department=_text("ODOO_TEST_DOSSIER_DEPARTMENT"),
            test_dossier_partner=_text("ODOO_TEST_DOSSIER_PARTNER"),
            test_dossier_hold=_text("ODOO_TEST_DOSSIER_HOLD"),
            test_dossier_closed=_text("ODOO_TEST_DOSSIER_CLOSED"),
            test_dossier_foreign=_text("ODOO_TEST_DOSSIER_USD"),
            test_venv=_text("ODOO_TEST_VENV"),
            step_panel=_text("TEST_STEP_PANEL", default.step_panel).lower(),
            step_pause_ms=_number("TEST_STEP_PAUSE_MS", default.step_pause_ms),
            reading_ms_per_char=_number("TEST_READING_MS_PER_CHAR", default.reading_ms_per_char),
            after_step_pause_ms=_number("TEST_AFTER_STEP_PAUSE_MS", default.after_step_pause_ms),
            result_pause_ms=_number("TEST_RESULT_PAUSE_MS", default.result_pause_ms),
        )

    def browser_viewport(self, headed: bool | None = None) -> dict[str, int] | None:
        """The browser window size: a fixed viewport, or None to fill the screen.

        A headed run is watched on a real desktop whose size we cannot know here, and
        Chromium sizes the *window* to fit whatever viewport it is given: ask for 1440x1000
        on a 1280x800 desktop and most of the window ends up off-screen. So a headed run
        fills the screen instead, while a headless run keeps a fixed viewport so screenshots
        stay the same everywhere. `ODOO_VIEWPORT` overrides both, as `screen` or `WIDTHxHEIGHT`.

        Pass `headed=True` from a script that always opens a visible window.
        """
        wanted = self.viewport
        if not wanted:
            if headed is None:
                headed = not self.headless
            wanted = "screen" if headed else "fixed"
        if wanted == "screen":
            return None
        if wanted == "fixed":
            return dict(HEADLESS_VIEWPORT)
        match = re.fullmatch(r"(\d{3,5})\s*[x×*]\s*(\d{3,5})", wanted)
        if not match:
            raise ValueError("ODOO_VIEWPORT phải là 'screen' hoặc RỘNGxCAO, không phải " + wanted)
        return {"width": int(match.group(1)), "height": int(match.group(2))}


def browser_viewport(headed: bool | None = None) -> dict[str, int] | None:
    """Kept for callers of the old function; see `Settings.browser_viewport`."""
    return Settings.load().browser_viewport(headed)


class OdooConfig:
    """The Odoo server and account a test talks to; unset values come from `Settings`."""

    def __init__(self, base_url=None, username=None, password=None, database=None, version=None):
        settings = Settings.load()
        self.base_url = base_url or settings.odoo_url
        self.username = username or settings.odoo_user
        self.password = password or settings.odoo_password
        self.database = database or settings.odoo_db
        self.version = int(version or settings.odoo_version)

    @classmethod
    def from_env(cls):
        return cls()

    @classmethod
    def require_live(cls):
        load_test_env()
        missing = [key for key in ("ODOO_URL", "ODOO_USER", "ODOO_PASSWORD", "ODOO_DB")
                   if not os.getenv(key, "").strip()]
        if missing:
            raise ValueError("Missing live Odoo configuration: " + ", ".join(missing))
        config = cls()
        parsed = urlparse(config.base_url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("ODOO_URL must be an absolute HTTP(S) URL")
        return config
