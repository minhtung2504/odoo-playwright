"""Real master data for live tests: candidates come from `data-export/`, verdicts from Odoo.

`data-export/` is a snapshot of a living database, so it can never be the authority on what a
test may use. Between the export and the run somebody archives a partner, renames a product so
its name stops being unique in the autocomplete, moves a category under a parent, or the test
account's company changes and the record is no longer visible at all.

So this module splits the two jobs:

  the export decides *which records are worth trying*
      `master/00_TEST_READY.xlsx` is not a dump: `scripts/build_test_ready.py` already checked
      every row against the preconditions the live tests apply (leaf category, percent tax that
      is not price-included, supplier/customer rank, a name no other record's name contains) and
      dropped the rows that failed. Each sheet is therefore an ordered pool of vetted ids.

  Odoo decides *which of them still works today*
      `choose()` re-checks one candidate at a time, by id, through the test's own session - so
      record rules, the active company and the current field values all apply - and returns the
      first that still passes, carrying the name Odoo has for it *now*. That name, not the one
      in the spreadsheet, is what a test types into a form.

When no candidate passes, the test skips with the reasons rather than failing: a stale snapshot
is a data problem to fix with `scripts/build_test_ready.py`, not a defect in Odoo.

`samples/<group>/*.json` holds whole documents (header plus nested lines, values exactly as the
ORM returned them). Those are expected values for read-only checks - see `load_sample()`.
"""
from __future__ import annotations

import json
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from decimal import Decimal
from functools import cache
from pathlib import Path
from typing import Any, Callable

import pytest

from odoo_playwright.configuration import Settings

# .../auto-test/src/odoo_playwright/testing/live_data.py -> .../auto-test
PROJECT_ROOT = Path(__file__).resolve().parents[3]

TEST_READY_BOOK = "master/00_TEST_READY.xlsx"
# The same pools as JSON, written by the same run of build_test_ready.py. It is preferred
# because reading it needs no openpyxl and it diffs in git; the workbook stays the thing a
# person opens and filters.
TEST_READY_JSON = "master/00_TEST_READY.json"
# build_test_ready.py writes a title, a subtitle and a blank line before the header row.
HEADER_ROW = 4

# Columns the Vietnamese sheets carry, named here so no test has to spell them out.
WARNING_COLUMN = "cảnh báo"
# build_test_ready.py writes its hard verdict here; a run of the script may keep the rejected
# rows (they explain themselves) or drop them, so a pool must read this column rather than
# assume every row in the sheet passed.
VERDICT_COLUMN = "kết luận"
VERDICT_OK = "dùng được"
LEAF_CATEGORY_COLUMN = "nhóm lá"
APPLIED_TAX_COLUMN = "có thuế áp dụng"
PRICE_INCLUDED_COLUMN = "gồm trong giá"
DEFAULT_JOURNAL_COLUMN = "mặc định"


# --------------------------------------------------------------------------------------
#  Where the export lives
# --------------------------------------------------------------------------------------
def export_root(settings: Settings | None = None) -> Path:
    """The `data-export/` folder, from `ODOO_DATA_EXPORT_DIR` (relative to the project root)."""
    settings = settings or Settings.load()
    folder = Path(settings.data_export_dir or Settings().data_export_dir)
    if not folder.is_absolute():
        folder = PROJECT_ROOT / folder
    return Path(folder)


def export_path(*parts: str, settings: Settings | None = None) -> Path:
    return export_root(settings).joinpath(*parts)


def require(*parts: str) -> Path:
    """The path inside the export, or a skip naming it - a missing export is not a defect."""
    path = export_path(*parts)
    if not path.exists():
        pytest.skip("Thiếu dữ liệu xuất: " + str(path)
                    + " — chạy scripts/export_odoo_data.py / scripts/build_test_ready.py")
    return path


# --------------------------------------------------------------------------------------
#  The vetted master-data pool (00_TEST_READY.xlsx)
# --------------------------------------------------------------------------------------
@cache
def _json_rows(path: str, stamp: float, sheet: str) -> tuple:
    """Rows of one sheet from the JSON twin; an empty tuple when that sheet is not in it."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return tuple(data.get("sheets", {}).get(sheet, {}).get("rows", []))


@cache
def _rows(path: str, stamp: float, sheet: str) -> tuple:
    """Rows of one sheet as dicts. `stamp` is the file's mtime, so a rebuild invalidates this."""
    try:
        from openpyxl import load_workbook
    except ImportError:  # pragma: no cover - the venv installs it with [testing]
        pytest.skip("Cần openpyxl để đọc " + TEST_READY_BOOK + " (pip install openpyxl)")
    book = load_workbook(path, read_only=True, data_only=True)
    if sheet not in book.sheetnames:
        available = ", ".join(book.sheetnames)
        book.close()
        pytest.skip("Sheet '" + sheet + "' không có trong " + TEST_READY_BOOK + "; đang có: " + available)
    grid = list(book[sheet].iter_rows(values_only=True))
    book.close()
    if len(grid) < HEADER_ROW:
        pytest.skip("Sheet '" + sheet + "' trong " + TEST_READY_BOOK + " chưa có dòng dữ liệu")
    header = [str(cell).strip() if cell is not None else "" for cell in grid[HEADER_ROW - 1]]
    out = []
    for number, row in enumerate(grid[HEADER_ROW:], start=HEADER_ROW + 1):
        values = dict(zip(header, row))
        if values.get("id") in (None, ""):
            continue
        values["_row"] = number
        out.append(values)
    return tuple(out)


def sheet_rows(sheet: str) -> list[dict]:
    """Every row of a sheet, in the order the export vetted them.

    The JSON twin is read when it exists (no openpyxl needed); otherwise the workbook itself.
    """
    as_json = export_path(*TEST_READY_JSON.split("/"))
    if as_json.exists():
        rows = _json_rows(str(as_json), as_json.stat().st_mtime, sheet)
        if rows:
            return [dict(row) for row in rows]
    path = require(*TEST_READY_BOOK.split("/"))
    return [dict(row) for row in _rows(str(path), path.stat().st_mtime, sheet)]


@dataclass(frozen=True)
class Candidate:
    """One vetted row of the export: a record id worth trying, and where it came from."""

    id: int
    name: str
    sheet: str
    row: int
    values: dict = field(default_factory=dict)

    @property
    def source(self) -> str:
        return TEST_READY_BOOK + "#" + self.sheet + " dòng " + str(self.row)


def candidates(sheet: str, *, where: Callable[[dict], bool] | None = None,
               skip_warned: bool = True, limit: int = 0, must: bool = True) -> list[Candidate]:
    """The pool to try for one field.

    `skip_warned` drops the rows whose `cảnh báo` column says the record's name is contained in
    another record's name: usable in principle, but the autocomplete can land on the wrong row.
    `where` narrows the pool further, e.g. `leaf_category` or `tax_filter("sale")`.
    `must=False` returns an empty list instead of skipping, so a caller can try a narrow pool
    first (a product that really carries a tax) and fall back to a wider one.
    """
    out = []
    for row in sheet_rows(sheet):
        verdict = str(row.get(VERDICT_COLUMN) or VERDICT_OK).strip()
        if not verdict.startswith(VERDICT_OK):
            continue        # the export already judged this row unusable, and says why
        if skip_warned and str(row.get(WARNING_COLUMN) or "").strip():
            continue
        if where and not where(row):
            continue
        name = str(row.get("name") or "").strip()
        if not name:
            continue
        out.append(Candidate(id=int(row["id"]), name=name, sheet=sheet, row=int(row["_row"]),
                             values=row))
        if limit and len(out) >= limit:
            break
    if not out and must:
        pytest.skip("Không có dòng nào dùng được trong " + TEST_READY_BOOK + "#" + sheet
                    + " — chạy lại scripts/build_test_ready.py")
    return out


def leaf_category(row: dict) -> bool:
    """A product whose category has no child categories; CC1 refuses to confirm the others."""
    return bool(str(row.get(LEAF_CATEGORY_COLUMN) or "").strip())


def applied_tax(row: dict) -> bool:
    """A product that really carries a tax of the company under test.

    The column is what tells a taxed case from an untaxed one: a product whose taxes all belong
    to another company reaches the order line with no tax at all, so both cases would run the
    same flow and the tax arithmetic would never be exercised.
    """
    return bool(str(row.get(APPLIED_TAX_COLUMN) or "").strip())


def tax_filter(type_tax_use: str) -> Callable[[dict], bool]:
    """Percent taxes, not included in the price - the only kind the money asserts can predict."""
    def accepts(row: dict) -> bool:
        return (str(row.get("type_tax_use") or "") == type_tax_use
                and str(row.get("amount_type") or "") == "percent"
                and not str(row.get(PRICE_INCLUDED_COLUMN) or "").strip()
                and str(row.get("active") or "TRUE").upper() != "FALSE"
                and _decimal(row.get("amount")) > 0)
    return accepts


def journal_filter(journal_type: str, *, default_only: bool = False) -> Callable[[dict], bool]:
    def accepts(row: dict) -> bool:
        if str(row.get("type") or "") != journal_type:
            return False
        return not default_only or bool(str(row.get(DEFAULT_JOURNAL_COLUMN) or "").strip())
    return accepts


def _decimal(value: Any) -> Decimal:
    try:
        return Decimal(str(value))
    except Exception:
        return Decimal(0)


# --------------------------------------------------------------------------------------
#  Re-checking a candidate against the live database
# --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Chosen:
    """A record the server has just confirmed a test may use."""

    id: int
    name: str            # Odoo's current name, stripped: this is what a test types in a form
    display_name: str
    values: dict
    source: str

    def __str__(self) -> str:
        return self.name


def like_pattern(value: str) -> str:
    r"""Escape a value for `ilike`.

    Odoo wraps the value in `%...%` and hands it to SQL LIKE, where `%` and `_` are wildcards.
    Tax names on this database contain both ("VAT 10%_ĐR"), so an unescaped pattern would count
    records that have nothing to do with the one being checked.
    """
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


async def _company_scope(data) -> list:
    """Limit every check to the companies the UI is actually working in.

    `OdooData` builds its RPC context lazily, on the first call it makes. Reading
    `rpc_context` before that would silently check the candidate against the whole database,
    so the context is asked for here rather than assumed.
    """
    if data.rpc_context is None:
        await data.initialize_context()
    companies = (data.rpc_context or {}).get("allowed_company_ids") or []
    return [("company_id", "in", [*companies, False])] if companies else []


async def _still_valid(data, model, ids, domain, fields, scope):
    """The candidates the test's own session still accepts, by id.

    One search for the whole pool, not one per candidate: a form's domain can reject most of a
    sheet - `job.costing` filters customers by `partner_type_id.customer`, which only 23 of 93
    vetted customers carry - and checking one at a time would both cost 90 round trips and give
    up before reaching the first usable row.
    """
    rows = await data.call(model, "search_read", [[("id", "in", list(ids)), *scope, *domain]],
                           fields=["display_name", "name", *fields])
    return {row["id"]: row for row in rows}


async def choose(data, model: str, pool: Sequence[Candidate], *, label: str,
                 domain: Iterable = (), fields: Iterable[str] = (), wanted: str = "",
                 unique: bool = True, pool_domain: Iterable = (),
                 attempts: int = 25, must: bool = True):
    """The first candidate the live database still accepts, or a skip explaining why none does.

    `domain` is the precondition the test needs (e.g. `sale_ok`, `type = 'sale'`): it is applied
    as a search on the candidate's own id, so Odoo's record rules and the active company decide,
    not the spreadsheet. `unique` additionally requires that no other record's name contains this
    one's, because `fill_many2one()` picks from the autocomplete by name and cannot tell two
    look-alikes apart. `wanted` pins one record by name (from `common.env`) and is tried first,
    even when the export does not list it.
    """
    scope = await _company_scope(data)
    domain, fields, pool_domain = list(domain), list(fields), list(pool_domain)
    tried: list[str] = []
    wanted = (wanted or "").strip()
    if wanted:
        rows = await data.call(model, "search_read", [[("name", "=", wanted), *scope, *domain]],
                               fields=["id"], limit=2)
        if len(rows) == 1:
            pool = [Candidate(id=rows[0]["id"], name=wanted, sheet="common.env", row=0),
                    *[c for c in pool if c.id != rows[0]["id"]]]
        else:
            tried.append("tên ghim trong common.env (" + wanted + ") khớp " + str(len(rows))
                         + " bản ghi, cần đúng 1")

    pool = list(pool)
    valid = await _still_valid(data, model, [c.id for c in pool], domain, fields, scope)
    rejected = len(pool) - len(valid)
    if rejected:
        tried.append(str(rejected) + "/" + str(len(pool))
                     + " ứng viên không thỏa điều kiện của ô này hoặc không thuộc công ty đang chạy")
    checked = 0
    for candidate in pool:
        row = valid.get(candidate.id)
        if row is None:
            continue
        name = str(row.get("name") or row.get("display_name") or "").strip()
        if not name:
            tried.append(str(candidate.id) + ": không có tên để gõ vào ô tìm kiếm")
            continue
        if unique:
            if checked >= attempts:
                tried.append("dừng sau " + str(attempts) + " lần kiểm tra trùng tên")
                break
            checked += 1
            hits = await data.call(model, "search_count",
                                   [[("name", "ilike", like_pattern(name)), *scope, *pool_domain]])
            if hits != 1:
                tried.append(str(candidate.id) + " " + name + ": tên nằm trong " + str(hits)
                             + " bản ghi nên autocomplete không xác định")
                continue
        return Chosen(id=row["id"], name=name,
                      display_name=str(row.get("display_name") or name),
                      values=row, source=candidate.source)

    if not must:
        return None
    detail = "; ".join(tried[:4]) or "pool rỗng"
    pytest.skip("Không còn " + label + " nào dùng được (" + model + ") từ "
                + TEST_READY_BOOK + ": " + detail
                + " — chạy lại scripts/build_test_ready.py rồi thử lại")


async def choose_from_sheet(data, model: str, sheet: str, *, label: str,
                            where: Callable[[dict], bool] | None = None,
                            skip_warned: bool = True, must: bool = True, **kwargs):
    """`candidates()` then `choose()`: the whole path from the export to a usable record.

    `must=False` answers None instead of skipping, for a caller that has a second choice.
    """
    pool = candidates(sheet, where=where, skip_warned=skip_warned, must=must)
    if not pool and not must:
        return None
    return await choose(data, model, pool, label=label, must=must, **kwargs)


# --------------------------------------------------------------------------------------
#  Exported documents (samples/<group>/*.json)
# --------------------------------------------------------------------------------------
def sample_index(group: str):
    """`samples/<group>/_index.json`: one entry per exported document, with its file and state."""
    path = require("samples", group, "_index.json")
    return json.loads(path.read_text(encoding="utf-8")).get("documents", [])


def sample_fields(group: str, model: str = ""):
    """`samples/<group>/_fields.json`: type, label, relation and selection of every field.

    Without `model` this is the parent document's own fields; with it, the nested child model's
    (e.g. `sale.order.line`), as the export files them under `children`.
    """
    meta = json.loads(require("samples", group, "_fields.json").read_text(encoding="utf-8"))
    if not model or model == meta.get("model"):
        return meta.get("fields", {})
    children = meta.get("children", {})
    if model not in children:
        pytest.skip("Bản xuất " + group + " không có mô tả trường của " + model)
    return children[model].get("fields", {})


def selection_values(group: str, field: str, model: str = ""):
    """The keys a selection field may hold, as the export recorded them."""
    meta = sample_fields(group, model).get(field) or {}
    selection = meta.get("selection") or {}
    return list(selection.keys() if isinstance(selection, dict) else [key for key, _ in selection])


def load_sample(group: str, file_name: str):
    """One exported document: `{"_meta": ..., "record": {...}, "lines": {model: [...]}}`.

    Values are exactly what the ORM returned (`false`, `[id, "name"]`, full lists), so they can
    be compared with a fresh read without any parsing.
    """
    return json.loads(require("samples", group, file_name).read_text(encoding="utf-8"))


def sample_documents(group: str, *, states: Iterable[str] = (), limit: int = 0,
                     max_lines: int = 0):
    """Index entries filtered the way a test wants them.

    `max_lines` keeps the big contracts (500 lines, ~3 MB of JSON) out of a quick regression
    run; `states` picks the states the case is about.
    """
    states = set(states)
    out = []
    for entry in sample_index(group):
        if states and entry.get("state") not in states:
            continue
        if max_lines and sum((entry.get("lines") or {}).values()) > max_lines:
            continue
        out.append(entry)
        if limit and len(out) >= limit:
            break
    return out


def amounts_of(record: dict, keys: Sequence[str] = ("amount_untaxed", "amount_tax", "amount_total")) -> dict:
    """The monetary fields of a record as `Decimal`, rounded to 2 places."""
    return {key: _decimal(record.get(key)).quantize(Decimal(".01")) for key in keys
            if record.get(key) is not None}


def many2one_id(value: Any) -> int | None:
    """`[id, "name"]` -> id; `false` -> None. The shape every exported many2one has."""
    if isinstance(value, (list, tuple)) and value:
        return int(value[0])
    return None
