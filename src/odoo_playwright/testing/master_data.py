"""Master data có thật trong database test, lấy qua XML-RPC, để test không phải bịa tên.

Kết nối theo mẫu ``connect_odoo`` của odoo-replication (``replication/helpers.py``): đăng nhập qua
``/xmlrpc/2/common`` rồi gọi ORM qua ``/xmlrpc/2/object``. URL, DB, user, mật khẩu lấy từ
``Settings`` (``.env`` rồi ``common.env``), giống mọi test khác của dự án.

Kênh này chỉ đọc (``search_read``, ``search_count``, ``read``): không tạo hay sửa bản ghi qua đây.
Dữ liệu tạm cần tạo thì dùng ``OdooData.create`` (tiền tố ``PWTEST-``, tự dọn sau khi chạy).

Ghim một bản ghi cụ thể: đặt ``ODOO_TEST_VENDOR`` / ``ODOO_TEST_PRODUCT`` trong ``common.env``
hoặc ``.env``. Bản ghi ghim vẫn được kiểm tra có thật và đủ điều kiện; để trống thì tự dò.

Xem dữ liệu mà luồng mua hàng sẽ chọn:  ``python -m odoo_playwright.testing.master_data``

Thêm loại master data mới (khách hàng, sổ nhật ký, kho...): viết ``find_<loai>(rpc)`` theo mẫu
``find_vendor``: domain điều kiện nghiệp vụ, ưu tiên bản ghi đã dùng trong chứng từ thật, lọc tên
qua ``dropdown_safe``, và raise ``MasterDataError`` liệt kê điều kiện khi không tìm thấy.
"""
from __future__ import annotations

import xmlrpc.client
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, cast

from odoo_playwright.configuration import OdooConfig, Settings

# Autocomplete many2one của Odoo 17 hiện 8 dòng (dòng cuối có thể là "Search More...").
# Tên mà ``ilike`` trả về nhiều hơn số này thì bản ghi đúng có thể không hiện để chọn.
DROPDOWN_LIMIT = 7
# Số chứng từ gần nhất dùng để ưu tiên bản ghi "đang được dùng thật".
RECENT_DOCS = 200
# Số ứng viên tối đa kiểm tra khi dò (tránh quét hết bảng lớn).
MAX_CANDIDATES = 300


class MasterDataError(LookupError):
    """Không tìm được master data đủ điều kiện; thông báo nêu điều kiện đã lọc."""


class OdooRPC:
    """Client XML-RPC tối thiểu, chỉ đọc."""

    def __init__(self, cfg: OdooConfig | None = None) -> None:
        cfg = cfg or OdooConfig()
        self.url = cfg.base_url.rstrip("/")
        self.db = cfg.database
        self.password = cfg.password
        common = xmlrpc.client.ServerProxy(f"{self.url}/xmlrpc/2/common", allow_none=True)
        try:
            self.uid = common.authenticate(self.db, cfg.username, cfg.password, {})
        except (OSError, xmlrpc.client.Error) as exc:
            raise MasterDataError(f"Không kết nối được Odoo {self.url} (db={self.db}): {exc}") from exc
        if not self.uid:
            raise MasterDataError(
                f"Đăng nhập XML-RPC thất bại: {self.url} db={self.db} user={cfg.username}. "
                "Kiểm tra ODOO_URL/ODOO_DB/ODOO_USER/ODOO_PASSWORD trong .env"
            )
        self.models = xmlrpc.client.ServerProxy(f"{self.url}/xmlrpc/2/object", allow_none=True)

    def call(self, model: str, method: str, args: list, **kwargs: Any) -> Any:
        return self.models.execute_kw(self.db, self.uid, self.password, model, method, args, kwargs)

    def search_read(self, model: str, domain: list, fields: list[str], **kwargs: Any) -> list[dict]:
        return self.call(model, "search_read", [domain], fields=fields, **kwargs)

    def search_count(self, model: str, domain: list) -> int:
        return self.call(model, "search_count", [domain])

    def read(self, model: str, ids: list[int], fields: list[str]) -> list[dict]:
        return self.call(model, "read", [ids], fields=fields) if ids else []


# --------------------------------------------------------------------------
# Hỗ trợ chung
# --------------------------------------------------------------------------
def dropdown_safe(rpc: OdooRPC, model: str, name: str) -> bool:
    """Tên duy nhất và đủ hiếm để hiện trong dropdown khi gõ đúng tên đó."""
    if not name or not name.strip():
        return False
    if rpc.search_count(model, [["name", "=", name]]) != 1:
        return False
    return rpc.search_count(model, [["name", "ilike", name]]) <= DROPDOWN_LIMIT


def recent_ids(rpc: OdooRPC, model: str, domain: list, field: str) -> list[int]:
    """Id many2one ``field`` xuất hiện trong chứng từ gần nhất, nhiều lần nhất đứng trước."""
    rows = rpc.search_read(model, domain, [field], limit=RECENT_DOCS, order="id desc")
    counts = Counter(r[field][0] for r in rows if r.get(field))
    return [rid for rid, _ in counts.most_common()]


def candidates(rpc: OdooRPC, model: str, domain: list, fields: list[str],
               preferred: list[int]) -> list[dict]:
    """Bản ghi thỏa ``domain``: các id ưu tiên trước (giữ thứ tự), sau đó phần còn lại theo id."""
    first = rpc.search_read(model, domain + [["id", "in", preferred]], fields) if preferred else []
    order = {rid: i for i, rid in enumerate(preferred)}
    first.sort(key=lambda r: order[r["id"]])
    rest = rpc.search_read(model, domain + [["id", "not in", preferred]], fields,
                           limit=MAX_CANDIDATES, order="id asc")
    return first + rest


# --------------------------------------------------------------------------
# Nhà cung cấp
# --------------------------------------------------------------------------
VENDOR_DOMAIN = [["supplier_rank", ">", 0], ["active", "=", True], ["parent_id", "=", False]]


def find_vendor(rpc: OdooRPC, pinned: str = "") -> dict:
    """NCC có thật: đã là nhà cung cấp, là đối tác gốc, tên chọn được trong dropdown."""
    conditions = (f"res.partner {VENDOR_DOMAIN}, tên duy nhất, "
                  f"'ilike' tên <= {DROPDOWN_LIMIT} kết quả")
    if pinned:
        rows = rpc.search_read("res.partner", VENDOR_DOMAIN + [["name", "=", pinned]], ["name"])
        if len(rows) != 1 or not dropdown_safe(rpc, "res.partner", pinned):
            raise MasterDataError(f"ODOO_TEST_VENDOR={pinned!r} không thỏa: {conditions} "
                                  f"(tìm thấy {len(rows)} bản ghi khớp domain)")
        return {"id": rows[0]["id"], "name": rows[0]["name"]}

    preferred = recent_ids(rpc, "purchase.order", [["state", "in", ["purchase", "done"]]],
                           "partner_id")
    for row in candidates(rpc, "res.partner", VENDOR_DOMAIN, ["name"], preferred):
        if dropdown_safe(rpc, "res.partner", row["name"]):
            return {"id": row["id"], "name": row["name"]}
    raise MasterDataError(f"Không có NCC nào thỏa: {conditions}")


# --------------------------------------------------------------------------
# Sản phẩm mua, hàng lưu kho, đúng một thuế mua % chưa gồm trong giá
# --------------------------------------------------------------------------
PRODUCT_DOMAIN = [
    ["type", "=", "product"],
    ["purchase_ok", "=", True],
    ["active", "=", True],
    ["product_template_attribute_value_ids", "=", False],  # không biến thể: tên hiển thị = name
    ["categ_id.child_id", "=", False],  # CC1 không xác nhận đơn có sản phẩm thuộc nhóm còn nhóm con
    ["supplier_taxes_id", "!=", False],
]


def single_percent_tax(rpc: OdooRPC, tax_ids: list[int]) -> float | None:
    """Thuế suất khi có đúng một thuế loại % chưa gồm trong giá, không thì None."""
    if len(tax_ids) != 1:
        return None
    tax = rpc.read("account.tax", tax_ids, ["amount", "amount_type", "price_include"])[0]
    if tax["amount_type"] != "percent" or tax["price_include"]:
        return None
    return float(tax["amount"])


def find_product(rpc: OdooRPC, pinned: str = "") -> dict:
    """Sản phẩm lưu kho mua được, không biến thể, nhóm lá, đúng 1 thuế mua % chưa gồm giá."""
    conditions = (f"product.product {PRODUCT_DOMAIN}, đúng 1 thuế mua loại % chưa gồm trong giá, "
                  f"tên duy nhất, 'ilike' tên <= {DROPDOWN_LIMIT} kết quả")
    fields = ["name", "supplier_taxes_id"]
    if pinned:
        rows = rpc.search_read("product.product", PRODUCT_DOMAIN + [["name", "=", pinned]], fields)
        rate = single_percent_tax(rpc, rows[0]["supplier_taxes_id"]) if len(rows) == 1 else None
        if rate is None or not dropdown_safe(rpc, "product.product", pinned):
            raise MasterDataError(f"ODOO_TEST_PRODUCT={pinned!r} không thỏa: {conditions} "
                                  f"(tìm thấy {len(rows)} bản ghi khớp domain)")
        return {"id": rows[0]["id"], "name": rows[0]["name"], "tax_rate": rate}

    preferred = recent_ids(rpc, "purchase.order.line",
                           [["order_id.state", "in", ["purchase", "done"]]], "product_id")
    for row in candidates(rpc, "product.product", PRODUCT_DOMAIN, fields, preferred):
        rate = single_percent_tax(rpc, row["supplier_taxes_id"])
        if rate is not None and dropdown_safe(rpc, "product.product", row["name"]):
            return {"id": row["id"], "name": row["name"], "tax_rate": rate}
    raise MasterDataError(f"Không có sản phẩm nào thỏa: {conditions}")


# --------------------------------------------------------------------------
# Gói master data cho luồng mua hàng
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class PurchaseMasterData:
    vendor_id: int
    vendor_name: str
    product_id: int
    product_name: str
    tax_rate: float
    pinned: bool  # True khi tên lấy từ ODOO_TEST_VENDOR/ODOO_TEST_PRODUCT


@lru_cache(maxsize=1)
def resolve_purchase_master_data() -> PurchaseMasterData:
    """Dò một lần cho cả phiên pytest (kết quả được cache)."""
    settings = Settings.load()
    rpc = OdooRPC()
    vendor = find_vendor(rpc, settings.test_vendor)
    product = find_product(rpc, settings.test_product)
    return PurchaseMasterData(
        vendor_id=vendor["id"], vendor_name=vendor["name"],
        product_id=product["id"], product_name=product["name"], tax_rate=product["tax_rate"],
        pinned=bool(settings.test_vendor or settings.test_product),
    )


# --------------------------------------------------------------------------
# Đối soát công nợ phải thu / phải trả (task 14715)
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class ReconLine:
    """Một dòng bút toán còn mở: khóa nhận diện trên màn hình là (entry, residual)."""
    id: int
    entry: str
    residual: int   # có dấu; bên Nợ > 0, bên Có < 0 (VND, không có phần lẻ)


@dataclass(frozen=True)
class ReconPartner:
    name: str
    debits: tuple[ReconLine, ...]
    credits: tuple[ReconLine, ...]


@dataclass(frozen=True)
class ReconMode:
    """Dữ liệu một chế độ (Phải thu hoặc Phải trả): tài khoản và các đối tượng theo hình dạng."""
    code: str
    account_id: int
    company_id: int
    one_one: tuple[ReconPartner, ...]
    one_many: tuple[ReconPartner, ...]
    many_one: tuple[ReconPartner, ...]
    many_many: tuple[ReconPartner, ...]


@dataclass(frozen=True)
class ReconciliationData:
    receivable: ReconMode
    payable: ReconMode


def reconciliation_lines(rpc: OdooRPC, account_id: int, company_id: int) -> list[dict]:
    """Dòng bút toán đã vào sổ, chưa đối soát hết của một tài khoản (nguồn kỳ vọng độc lập)."""
    return rpc.search_read(
        "account.move.line",
        [["account_id", "=", account_id], ["parent_state", "=", "posted"],
         ["reconciled", "=", False], ["company_id", "=", company_id]],
        ["partner_id", "move_name", "amount_residual", "debit", "credit", "currency_id"])


def reconciliation_side(line: dict) -> str:
    """Bên của dòng theo màn hình: có số Nợ thì bên Nợ, ngược lại bên Có (đã đối chiếu với KPI)."""
    return "debit" if line["debit"] != 0 else "credit"


def find_reconciliation_mode(rpc: OdooRPC, code: str, per_shape: int = 12) -> ReconMode:
    company_id = rpc.read("res.users", [cast(int, rpc.uid)], ["company_id"])[0]["company_id"][0]
    accounts = rpc.search_read("account.account", [["code", "=", code], ["company_id", "=", company_id]],
                               ["id"])
    if len(accounts) != 1:
        raise MasterDataError(f"Không có đúng 1 tài khoản {code} ở công ty {company_id}")
    lines = reconciliation_lines(rpc, accounts[0]["id"], company_id)
    by_partner: dict[str, dict[str, list[dict]]] = {}
    for line in lines:
        if not line["partner_id"] or line["currency_id"][1] != "VND":
            continue
        side = reconciliation_side(line)
        by_partner.setdefault(line["partner_id"][1], {"debit": [], "credit": []})[side].append(line)

    def usable(name: str, sides: dict) -> bool:
        # Dòng "thường": Nợ có residual > 0, Có có residual < 0, số nguyên; khóa (entry, số) không trùng.
        debits, credits = sides["debit"], sides["credit"]
        if any(x["amount_residual"] <= 0 for x in debits) or any(x["amount_residual"] >= 0 for x in credits):
            return False
        if any(x["amount_residual"] != int(x["amount_residual"]) or abs(x["amount_residual"]) < 1000
               for x in debits + credits):
            return False   # số lẻ hoặc quá nhỏ: dễ trùng khi tìm dòng theo số tiền trên màn hình
        keys = [(x["move_name"], int(abs(x["amount_residual"]))) for x in debits]
        keys2 = [(x["move_name"], int(abs(x["amount_residual"]))) for x in credits]
        return len(set(keys)) == len(keys) and len(set(keys2)) == len(keys2)

    def partner(name: str, sides: dict) -> ReconPartner:
        make = lambda xs: tuple(ReconLine(x["id"], x["move_name"], int(x["amount_residual"])) for x in xs)  # noqa: E731
        return ReconPartner(name, make(sides["debit"]), make(sides["credit"]))

    shapes = {"one_one": (1, 1), "one_many": (1, 6), "many_one": (6, 1), "many_many": (2, 2)}
    picked: dict[str, list[ReconPartner]] = {key: [] for key in shapes}
    # Tên xếp theo bảng chữ cái: bộ lọc Đối tác của màn hình chỉ liệt kê 200 tên đầu (lỗi L01).
    for name in sorted(by_partner, key=str.casefold):
        sides = by_partner[name]
        nd, nc = len(sides["debit"]), len(sides["credit"])
        if not usable(name, sides) or rpc.search_count("res.partner", [["name", "ilike", name]]) > DROPDOWN_LIMIT:
            continue
        for key, (md, mc) in shapes.items():
            ok = ((nd == 1 and nc == 1) if key == "one_one" else
                  (nd == 1 and 2 <= nc <= mc) if key == "one_many" else
                  (2 <= nd <= md and nc == 1) if key == "many_one" else
                  (nd >= 2 and nc >= 2 and nd <= 4 and nc <= 4))
            if ok and len(picked[key]) < per_shape:
                picked[key].append(partner(name, sides))
    missing = [key for key, found in picked.items() if not found]
    if missing:
        raise MasterDataError(f"Tài khoản {code}: không có đối tượng cho dạng {', '.join(missing)} "
                              "(cần dòng VND, đã vào sổ, chưa đối soát, tên đủ duy nhất)")
    return ReconMode(code, accounts[0]["id"], company_id, **{k: tuple(v) for k, v in picked.items()})


@lru_cache(maxsize=1)
def resolve_reconciliation_data() -> ReconciliationData:
    """Dò một lần cho cả phiên pytest: đối tượng thật theo từng dạng cấn trừ ở hai chế độ."""
    settings = Settings.load()
    rpc = OdooRPC()
    return ReconciliationData(
        receivable=find_reconciliation_mode(rpc, settings.test_ar_account),
        payable=find_reconciliation_mode(rpc, settings.test_ap_account))


# --------------------------------------------------------------------------
# Dashboard hồ sơ thanh toán (approval.request.union)
# --------------------------------------------------------------------------
DOSSIER_MODEL = "approval.request.union"
STEP_GROUP_MODEL = "payment.dossier.step.group"
# Số hồ sơ đọc tối đa khi dò hồ sơ đã đóng (nhóm này có hàng nghìn hồ sơ).
CLOSED_SCAN = 500


@dataclass(frozen=True)
class DossierDashboardData:
    """Giá trị lọc có thật cho dashboard. Loại nào không dò được thì ``missing`` (tự dò không
    ra) hoặc ``invalid`` (bản ghi ghim không đủ điều kiện) nêu lý do; case cần nó tự xử lý."""

    company_id: int
    code_field: str
    department: tuple[int, str] | None
    partner: tuple[int, str] | None
    hold_code: str | None
    closed_code: str | None
    foreign_code: str | None
    missing: dict[str, str]
    invalid: dict[str, str]


def dossier_code_field(rpc: OdooRPC) -> str:
    """Trường mã hồ sơ của union: ``code`` nếu có, không thì ``name``."""
    fields = rpc.call(DOSSIER_MODEL, "fields_get", [], attributes=["type"])
    return "code" if "code" in fields else "name"


def dossier_default_domain(rpc: OdooRPC, company_id: int) -> list:
    """Tập mặc định của dashboard: hồ sơ active của công ty, ở nhóm bước chọn mặc định hoặc
    chưa có node (dashboard gửi thêm bước "none" khi dùng mặc định)."""
    groups = rpc.search_read(STEP_GROUP_MODEL, [], ["is_default_selected", "group_node_ids"])
    nodes = sorted({n for g in groups if g["is_default_selected"] for n in g["group_node_ids"]})
    if not nodes:
        raise MasterDataError(f"Không có nhóm bước nào ({STEP_GROUP_MODEL}) is_default_selected = True")
    return [["active", "=", True], ["company_id", "=", company_id],
            "|", ["group_node_id", "in", nodes], ["group_node_id", "=", False]]


def distinct_named_values(rows: list[dict], field: str, minimum: int = 2) -> list[tuple[int, str]]:
    """Giá trị many2one ``field`` có ít nhất ``minimum`` hồ sơ, nhiều hồ sơ nhất đứng trước.

    Bỏ tên là chuỗi con (không phân biệt hoa thường) của tên khác trong cùng dữ liệu: gõ tên đó
    vào ô tìm của bộ lọc sẽ ra nhiều dòng (ví dụ "PHÒNG CHỌN THẦU" và "PHÒNG CUNG ỨNG VÀ CHỌN THẦU"
    thì "CHỌN THẦU" không dùng được, còn "PHÒNG CHỌN THẦU" dùng được).
    """
    counts = Counter(tuple(r[field]) for r in rows if r.get(field))
    names = [name for _, name in counts]
    picked = []
    for (rid, name), number in counts.most_common():
        if number < minimum:
            break
        folded = name.casefold()
        if any(folded in other.casefold() for other in names if other != name):
            continue
        picked.append((rid, name))
    return picked


@lru_cache(maxsize=1)
def resolve_dossier_dashboard_data() -> DossierDashboardData:
    """Dò một lần cho cả phiên pytest. Ghim bằng ODOO_TEST_DOSSIER_* (common.env/.env)."""
    settings = Settings.load()
    rpc = OdooRPC()
    company_id = rpc.read("res.users", [cast(int, rpc.uid)], ["company_id"])[0]["company_id"][0]
    currency_id = rpc.read("res.company", [company_id], ["currency_id"])[0]["currency_id"][0]
    code = dossier_code_field(rpc)
    base = dossier_default_domain(rpc, company_id)
    rows = rpc.search_read(DOSSIER_MODEL, base, ["department_id", "partner_id"])
    missing: dict[str, str] = {}
    invalid: dict[str, str] = {}

    def named(key: str, field: str, pinned: str, label: str) -> tuple[int, str] | None:
        options = distinct_named_values(rows, field)
        if pinned:
            match = [o for o in options if o[1] == pinned]
            if not match:
                invalid[key] = (f"{label} ghim {pinned!r} không có ≥ 2 hồ sơ trong tập mặc định, hoặc "
                                "tên là chuỗi con của tên khác")
            return match[0] if match else None
        if not options:
            missing[key] = f"Không có {label} nào có ≥ 2 hồ sơ trong tập mặc định và tên không lẫn với tên khác"
        return options[0] if options else None

    def dossier(key: str, domain: list, pinned: str, label: str, keep=None) -> str | None:
        domain = domain + ([[code, "=", pinned]] if pinned else [])
        found = rpc.search_read(DOSSIER_MODEL, domain, [code, "approved_amount", "paid_amount"],
                                limit=CLOSED_SCAN, order="id desc")
        found = [r for r in found if keep is None or keep(r)]
        if found:
            return str(found[0][code])
        target = invalid if pinned else missing
        target[key] = (f"Hồ sơ ghim {pinned!r} không phải {label}" if pinned
                       else f"Không có {label}")
        return None

    groups = rpc.search_read(STEP_GROUP_MODEL, [], ["scope", "group_node_ids"])
    closed_nodes = sorted({n for g in groups if g["scope"] == "closed" for n in g["group_node_ids"]})
    return DossierDashboardData(
        company_id=company_id,
        code_field=code,
        department=named("department", "department_id", settings.test_dossier_department, "phòng ban"),
        partner=named("partner", "partner_id", settings.test_dossier_partner, "đối tượng thụ hưởng"),
        hold_code=dossier("hold", base + [["is_payment_hold", "=", True]], settings.test_dossier_hold,
                          "hồ sơ tạm hoãn (is_payment_hold = True) trong tập mặc định"),
        closed_code=dossier(
            "closed",
            [["active", "=", True], ["company_id", "=", company_id], ["group_node_id", "in", closed_nodes]],
            settings.test_dossier_closed, "hồ sơ ở nhóm bước scope closed có Đã TT < Duyệt",
            keep=lambda r: (r["paid_amount"] or 0) < (r["approved_amount"] or 0)),
        foreign_code=dossier("foreign", base + [["currency_id", "!=", currency_id]],
                             settings.test_dossier_foreign,
                             "hồ sơ ngoại tệ (khác tiền công ty) trong tập mặc định"),
        missing=missing,
        invalid=invalid,
    )


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["dossier"]:
        print(resolve_dossier_dashboard_data())
    else:
        print(resolve_purchase_master_data())
