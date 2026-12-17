"""Hóa đơn liên công ty (account.move): vào sổ ở công ty này, công ty kia có chứng từ đối ứng.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_inter_company/test_account_move_inter_company.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_inter_company/results/.

KHÔNG tự bật cấu hình liên công ty: IC-01 bỏ qua khi chưa bật. IC-02 vào sổ nên để lại hóa đơn Đã hủy.
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import pytest

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: bán hàng giữa hai công ty trong tập đoàn thì sinh hóa đơn mua đối ứng.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_posting_creates_counterpart_bill": {},
    "test_external_partner_creates_nothing": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_posting_creates_counterpart_bill": ("Sinh hóa đơn đối ứng", "Công ty kia có hóa đơn mua cùng số tiền."),
    "test_external_partner_creates_nothing": ("Khách ngoài tập đoàn", "Không sinh chứng từ đối ứng."),
}
FLOWS = {
    "test_posting_creates_counterpart_bill": ["Vào sổ hóa đơn bán cho công ty trong tập đoàn"],
    "test_external_partner_creates_nothing": ["Vào sổ hóa đơn cho khách ngoài"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: hóa đơn liên công ty",
    subject="hóa đơn liên công ty",
    stem="HuongDan_KeToan_lien_cong_ty",
    cases=CASES,
    flows=FLOWS,
    notes=("Không tự bật cấu hình liên công ty.",),
)


async def bills_made_after(data, move_id):
    """Hóa đơn mua do chính tài khoản test sinh ra sau hóa đơn `move_id`, ở mọi công ty được xem."""
    me = (await data.call("res.users", "context_get", []))["uid"]
    companies = (await data.call("res.users", "read", [[me], ["company_ids"]]))[0]["company_ids"]
    context = {"allowed_company_ids": companies}
    return await data.call("account.move", "search_read",
                           [[("id", ">", move_id), ("create_uid", "=", me), ("move_type", "=", "in_invoice")]],
                           fields=["name", "company_id", "amount_total", "state"], context=context)


async def test_posting_creates_counterpart_bill(ui, data, master, guide):
    company = (await data.call("res.company", "read", [[master["company"]], ["inter_company_invoice"]]))[0]
    if not company["inter_company_invoice"]:
        pytest.skip("Công ty test chưa bật hóa đơn liên công ty (Inter-Company Invoice)")
    others = await data.call("res.company", "search_read", [[("id", "!=", master["company"])]],
                             fields=["name", "partner_id"], limit=1)
    if not others:
        pytest.skip("Không có công ty thứ hai trong tập đoàn")

    await guide.step(ui, "Vào sổ hóa đơn bán cho công ty trong tập đoàn", "Khách hàng là công ty khác.")
    posted = await am.create_posted_invoice(ui, data, DOC, {**master, "partner": others[0]["partner_id"][1]})
    await guide.shot(ui)
    bills = [row for row in await bills_made_after(data, posted["id"])
             if row["company_id"][0] == others[0]["id"]]
    assert len(bills) == 1, f"Công ty {others[0]['name']} không có đúng một hóa đơn đối ứng: {bills}"
    assert bills[0]["amount_total"] == posted["amount_total"], bills
    print(f"  Còn lại ở công ty kia, cần xử lý tay: {bills}")


async def test_external_partner_creates_nothing(ui, data, master, guide):
    await guide.step(ui, "Vào sổ hóa đơn cho khách ngoài", "Không công ty nào có hóa đơn mua mới.")
    posted = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.shot(ui)
    bills = await bills_made_after(data, posted["id"])
    assert not bills, f"Khách ngoài tập đoàn mà vẫn sinh hóa đơn đối ứng: {bills}"
