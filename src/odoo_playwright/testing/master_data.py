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
from typing import Any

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


if __name__ == "__main__":
    print(resolve_purchase_master_data())
