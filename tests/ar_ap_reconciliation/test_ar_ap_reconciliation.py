"""Đối soát công nợ phải thu, phải trả (task 14715): bộ nền chỉ đọc cho màn hình AR - AP Reconciliation.

Run it directly to watch it in Edge:
    python tests/ar_ap_reconciliation/test_ar_ap_reconciliation.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/ar_ap_reconciliation/results/.

Kịch bản: tests/ar_ap_reconciliation/scenarios.md (AR-01 đến AR-44).

Nhóm AR-01..AR-36 chỉ đọc: KHÔNG bấm "Đối soát", không tạo, không sửa dữ liệu. Kỳ vọng tính lúc chạy từ
account.move.line qua XML-RPC (không dùng get_lines/get_kpis của chính màn hình làm kỳ vọng).
Nhóm case GHI (AR-37..AR-44: TC28-34) tạo bút toán QA14715 và bấm Đối soát, nên tắt mặc định: chỉ chạy
khi ODOO_TEST_AR_AP_WRITE_DB trùng DB đang dùng (DB QA đã duyệt).

Cả file dùng một trình duyệt và đăng nhập một lần (fixture ``session_ui`` cấp module).
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import re
import threading
import time
import xmlrpc.client
from datetime import date, datetime, timedelta
from decimal import Decimal
from functools import partial
from typing import Any

import pytest
import pytest_asyncio
from playwright.async_api import Error as PlaywrightError
from playwright.async_api import async_playwright

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import OdooConfig, Settings
from odoo_playwright.menus import get_menu
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.master_data import (
    MasterDataError,
    OdooRPC,
    ReconciliationData,
    ReconMode,
    ReconPartner,
    reconciliation_lines,
    reconciliation_side,
    resolve_reconciliation_data,
)
from odoo_playwright.testing.po_completion import DIALOG
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán công nợ đối soát khoản phải thu / phải trả của một đối tượng: chọn dòng Nợ
# và dòng Có cùng đối tượng, tài khoản, rồi cấn trừ một phần hoặc toàn bộ (1–1, 1–n, n–1).
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Bộ test KHÔNG tạo dữ liệu và KHÔNG viết cứng tên đối tượng. Trước khi chạy, nó đọc qua XML-RPC
# (resolve_reconciliation_data trong src/odoo_playwright/testing/master_data.py) các bản ghi thật:
#   - Tài khoản Phải thu / Phải trả: ODOO_TEST_AR_ACCOUNT / ODOO_TEST_AP_ACCOUNT (common.env),
#     mặc định 131101001 / 331101001, của công ty đang đăng nhập.
#   - Đối tượng (res.partner) theo dạng cấn trừ 1–1, 1–n, n–1, n–n: dòng đã vào sổ, chưa đối soát
#     hết, VND, số nguyên ≥ 1.000, khóa (số bút toán, số tiền) không trùng, tên có ``ilike`` ≤ 7 kết
#     quả. Ưu tiên tên đứng đầu bảng chữ cái vì bộ lọc Đối tác chỉ liệt kê 200 tên đầu (lỗi L01).
# Thiếu dạng nào thì test đỏ ngay ở bước dò và nêu điều kiện; đối tượng không có trong dropdown
# thì case bỏ qua và nêu L01.

# Menu mở màn hình: menus/accounting.json (Kế Toán > Đối Soát Công Nợ).
MENU = "accounting"
SUBMENU = "ar_ap_reconciliation"

# Nhãn trên màn hình (tiếng Việt, đã đối chiếu trên integration.cc1.vn ngày 11/12/2026).
TITLE = "Đối soát công nợ"
MODE_AR = "Phải thu"
MODE_AP = "Phải trả"
FILTERS = ["Đối tác", "Dự án", "Hợp đồng / đơn hàng", "Đợt nghiệm thu IPC", "Tài khoản"]
ALL_PARTNERS = "Tất cả đối tượng"
TAB_RECONCILE = "Đối soát"
TAB_SUMMARY = "Tổng hợp theo dõi công nợ"
TAB_HISTORY = "Lịch sử"
BTN_RECONCILE = "Đối soát"
BTN_CLEAR_SELECTION = "Bỏ chọn"
KPI_DEBIT = "Bên Nợ chưa đối soát"
KPI_CREDIT = "Bên Có chưa đối soát"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP --------------------------------------------------------
# Chú giải khóa:
# expected_mode    : chế độ đang chọn sau thao tác (nhãn nút)
# expected_filters : nhãn 5 bộ lọc theo thứ tự trên màn hình
# expected_tabs    : tiêu đề 3 tab (tab Lịch sử kèm số lượng nên so theo tiền tố)
# mode             : chế độ của case, "receivable" hoặc "payable"
# shape            : dạng cấn trừ của đối tượng, "one_one", "one_many", "many_one", "many_many"
# allocation       : tổng cấn trừ = min(tổng Nợ đã chọn, tổng Có đã chọn)
CASE_DATA = {
    # Kế toán mở màn hình từ menu Kế Toán và thấy đủ khung: chế độ, 5 bộ lọc, 3 tab.
    "test_open_from_menu": {
        "expected_modes": [MODE_AR, MODE_AP],
        "expected_filters": FILTERS,
        "expected_tabs": [TAB_RECONCILE, TAB_SUMMARY, TAB_HISTORY],
    },
    # Mặc định là Phải thu, 1 tài khoản, mọi đối tượng, chưa chọn dòng nào.
    "test_default_screen_receivable": {
        "mode": "receivable",
        "expected_mode": MODE_AR,
    },
    # Kế toán chuyển sang Phải trả: tài khoản đổi sang mã Phải trả, vùng chọn rỗng.
    "test_switch_to_payable": {
        "mode": "payable",
        "expected_mode": MODE_AP,
    },
    # KPI Phải thu: Nợ = Σ residual các dòng có debit ≠ 0; Có = −Σ residual các dòng còn lại;
    # Còn phải thu = Nợ − Có (đã đối chiếu tay: 560 dòng / 8.846.816.971.172 và 893 dòng / ...).
    "test_kpi_receivable_matches_aml": {"mode": "receivable"},
    # KPI Phải trả: cùng quy tắc trên tài khoản Phải trả.
    "test_kpi_payable_matches_aml": {"mode": "payable"},
    # Lọc một đối tượng 1–n: KPI và danh sách chỉ còn dòng của đối tượng đó.
    "test_filter_partner": {"mode": "receivable", "shape": "one_many"},
    # 1 Nợ – 1 Có: cấn trừ lần này = min(Nợ, Có).
    "test_select_one_debit_one_credit": {"mode": "receivable", "shape": "one_one"},
    # 1 Nợ – nhiều Có: Σ ô số tiền bên Có = Σ ô số tiền bên Nợ = min(Nợ, ΣCó).
    "test_select_one_debit_many_credits": {"mode": "receivable", "shape": "one_many"},
    # Nhiều Nợ – 1 Có trên Phải trả: Σ ô số tiền bên Nợ = Σ ô số tiền bên Có = min(ΣNợ, Có).
    "test_select_many_debits_one_credit": {"mode": "payable", "shape": "many_one"},
    # n–n bị chặn: không cho cấn trừ khi có ≥ 2 dòng Nợ và ≥ 2 dòng Có.
    "test_block_many_to_many": {"mode": "receivable", "shape": "many_many"},
    # Hai dòng khác đối tượng không cấn trừ được: cấn trừ lần này = 0, nút Đối soát tắt.
    "test_block_different_partners": {"mode": "receivable"},
    # Bỏ chọn đưa vùng cấn trừ về 0 dòng.
    "test_clear_selection": {"mode": "receivable", "shape": "one_one"},
    # TC06: đổi đối tượng thì Dự án / Hợp đồng / IPC về mặc định, dòng đang tick bị bỏ chọn.
    "test_filter_cascade": {"mode": "receivable"},
    # TC07: danh sách Hợp đồng / đơn hàng khác nhau theo chế độ; lọc một hợp đồng thì mọi dòng mang hợp đồng đó.
    "test_contract_by_mode": {"mode": "receivable", "tries": 8},
    # TC08: lọc một đợt nghiệm thu IPC thì mọi dòng mang đợt đó.
    "test_filter_ipc": {"mode": "receivable", "tries": 8},
    # TC09: đổi tài khoản thì KPI khớp sổ cái của tài khoản đó.
    "test_account_filter": {"mode": "receivable"},
    # TC10: tìm theo số bút toán chỉ còn dòng có số đó; xóa ô tìm thì trở lại như cũ.
    "test_search": {"mode": "receivable", "shape": "one_one"},
    # TC51: tìm hóa đơn không được làm mất các dòng công nợ đã tick trước đó.
    "test_search_keeps_selection": {"mode": "receivable", "shape": "one_one"},
    # TC11: bật "Hiện cả dòng đã đối soát hết" thì hiện thêm dòng còn lại 0, KPI không đổi.
    "test_show_fully_reconciled": {"mode": "receivable"},
    # TC12: "Xóa lọc" đưa đối tượng, dự án, hợp đồng, IPC, ô tìm về mặc định.
    "test_clear_filters": {"mode": "receivable"},
    # TC15: thẻ dòng khớp account.move.line (số bút toán, ngày, tài khoản, đối tượng, số còn lại).
    "test_line_card": {"mode": "receivable", "shape": "one_one"},
    # TC16: tập dòng hai bên của một đối tượng khớp tập account.move.line.
    "test_scope_matches_aml": {"mode": "receivable"},
    # TC17: Tải thêm đến hết thì số dòng bằng số dòng trên KPI.
    "test_load_more": {"mode": "receivable"},
    # TC24: sửa ô "số tiền cấn trừ": nhỏ hơn, vượt trần, 0, rỗng, âm, chữ, lẻ.
    "test_amount_input": {"mode": "receivable", "shape": "one_one"},
    # TC25: dòng Storno (Có âm) nằm ở đâu, số tiền hiển thị thế nào (chính sách chưa chốt, L09).
    "test_storno_observation": {"mode": "receivable"},
    # TC26: ô tick đầu khối chọn hết dòng còn lại của bên đó.
    "test_select_all": {"mode": "payable", "shape": "many_one"},
    # TC05: đối tượng ngoài 200 đối tượng đầu vẫn chọn được trong bộ lọc (lỗi L01).
    "test_partner_beyond_200": {"mode": "receivable"},
    # TC35: cấu trúc cây tab Tổng hợp.
    "test_summary_tree": {"mode": "receivable"},
    # TC36: dòng Tổng cộng của Tổng hợp khớp sổ cái.
    "test_summary_totals": {"mode": "receivable"},
    # TC37: bấm Đối soát ở dòng Tổng hợp thì sang tab Đối soát đúng bộ lọc.
    "test_summary_drilldown": {"mode": "receivable"},
    # TC38: tab Lịch sử khớp account.partial.reconcile.
    "test_history": {"mode": "receivable", "sample": 8},
    # TC42: chốt lại, màn hình chỉ có đúng một menu, nằm dưới Accounting.
    "test_menus": {"expected_roots": ["Accounting"], "expected_count": 1},
    # TC43: nhóm Project / Purchase / Sales User được đọc model và thấy menu.
    "test_roles": {"categories": ["Project", "Purchase", "Sales"]},
    # TC44: quyền không được mở cho mọi người dùng; ghi/xóa chỉ cho nhóm có thẩm quyền.
    "test_unauthorized": {},
    # TC48: Phải trả, mọi đối tượng: Tải thêm đến hết, số dòng khớp KPI, ghi thời gian tải.
    "test_volume": {"mode": "payable"},
    # TC52: KPI khớp sổ cái ở mọi tài khoản trong ô Tài khoản của cả hai chế độ (tối đa max_accounts mỗi chế độ).
    "test_every_account_kpi": {"max_accounts": 40},
    # TC53: số dòng chưa đối soát khớp menu Kế Toán > Bút toán (Journal Items) với bộ lọc Đã vào sổ + Chưa đối soát.
    "test_journal_items_cross_check": {"modes": ["receivable", "payable"]},
    # TC54: vài đối tượng mẫu mỗi chế độ: số dòng và số tiền khớp giữa màn hình, Journal Items và sổ cái.
    "test_journal_items_by_partner": {"modes": ["receivable", "payable"], "samples": 2},
    # TC55: dòng không có đối tác: Journal Items nhóm theo Đối tác khớp sổ cái, kể cả nhóm không đối tác.
    "test_partnerless_lines": {"modes": ["receivable", "payable"]},
    # TC50: bút toán quy đổi về tiền tệ công ty (VNĐ) nên dòng khác tiền tệ gốc vẫn cấn trừ theo số tiền Nợ/Có.
    "test_mixed_currency_by_amount": {"mode": "receivable"},
    # TC49: kỳ khóa sổ (chính sách chưa chốt): chỉ ghi nhận số liệu.
    "test_closed_period_observation": {},
    # TC28: 1–1 Phải thu: Nợ 1.000.000, Có 600.000, cấn trừ 600.000.
    "test_write_one_one": {"mode": "receivable", "debits": [1000000], "credits": [600000],
                           "left_debits": [400000], "left_credits": [0], "partials": 1},
    # TC29: một phần: Nợ 1.000.000, Có 800.000, sửa còn 300.000.
    "test_write_partial": {"mode": "receivable", "debits": [1000000], "credits": [800000], "apply": 300000,
                           "left_debits": [700000], "left_credits": [500000], "partials": 1},
    # TC30: 1–n Phải thu: Nợ 1.000.000, Có 400.000 + 800.000.
    "test_write_one_many": {"mode": "receivable", "debits": [1000000], "credits": [400000, 800000],
                            "left_debits": [0], "left_credits": [0, 200000], "partials": 2},
    # TC30: n–1 Phải thu: Nợ 300.000 + 800.000, Có 700.000 (lỗi L14: bản B chỉ ghi dòng đầu).
    "test_write_many_one": {"mode": "receivable", "debits": [300000, 800000], "credits": [700000],
                            "left_debits": [0, 400000], "left_credits": [0], "partials": 2},
    # TC31: cấn trừ nhiều lần trên một dòng Nợ 1.000.000 với Có 300.000, 200.000, 500.000.
    "test_write_repeat": {"mode": "receivable", "debits": [1000000], "credits": [300000, 200000, 500000]},
    # TC32: Phải trả: 1–1, 1–n, n–1.
    "test_write_payable": {"mode": "payable"},
    # TC33: server từ chối payload sai.
    "test_server_rules": {"mode": "receivable"},
    # TC34: hai phiên cấn trừ cùng một dòng.
    "test_concurrency": {"mode": "receivable"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_open_from_menu": (
        "Mở màn hình từ menu Kế Toán",
        "Vào Kế Toán > Đối Soát Công Nợ: có tiêu đề, 2 chế độ, 5 bộ lọc và 3 tab."),
    "test_default_screen_receivable": (
        "Màn hình mặc định là Phải thu",
        "Chế độ Phải thu, tài khoản Phải thu, mọi đối tượng, chưa chọn dòng nào, nút Đối soát tắt."),
    "test_switch_to_payable": (
        "Đổi sang Phải trả",
        "Bấm Phải trả: tài khoản đổi sang mã Phải trả, vùng chọn rỗng."),
    "test_kpi_receivable_matches_aml": (
        "KPI Phải thu khớp sổ cái",
        "Bên Nợ, bên Có và Còn phải thu khớp số tính từ account.move.line."),
    "test_kpi_payable_matches_aml": (
        "KPI Phải trả khớp sổ cái",
        "Bên Nợ, bên Có và Còn phải trả khớp số tính từ account.move.line."),
    "test_filter_partner": (
        "Lọc theo đối tượng",
        "Chọn một đối tượng: KPI và danh sách chỉ còn dòng của đối tượng đó."),
    "test_select_one_debit_one_credit": (
        "Chọn 1 Nợ – 1 Có",
        "Tick một dòng Nợ và một dòng Có cùng đối tượng; cấn trừ lần này = số nhỏ hơn. Không bấm Đối soát."),
    "test_select_one_debit_many_credits": (
        "Chọn 1 Nợ – nhiều Có",
        "Tick một dòng Nợ và các dòng Có; số tiền chia cho các dòng Có, tổng bằng cấn trừ lần này."),
    "test_select_many_debits_one_credit": (
        "Chọn nhiều Nợ – 1 Có (Phải trả)",
        "Tick các dòng Nợ và một dòng Có; số tiền chia cho các dòng Nợ, tổng bằng cấn trừ lần này."),
    "test_block_many_to_many": (
        "Chặn n–n",
        "Chọn 2 Nợ và 1 Có rồi thử thêm dòng Có thứ hai: không được cấn trừ n–n."),
    "test_block_different_partners": (
        "Chặn khác đối tượng",
        "Chọn dòng Nợ và dòng Có của hai đối tượng khác nhau: không cấn trừ được."),
    "test_clear_selection": (
        "Bỏ chọn",
        "Chọn 1 Nợ – 1 Có rồi bấm Bỏ chọn: vùng cấn trừ về 0 dòng."),
    "test_filter_cascade": (
        "Bộ lọc phụ thuộc",
        "Tick một dòng rồi đổi đối tượng: dòng bị bỏ chọn, Dự án / Hợp đồng / IPC về mặc định."),
    "test_contract_by_mode": (
        "Bộ lọc Hợp đồng / đơn hàng",
        "Danh sách khác nhau theo chế độ Phải thu / Phải trả; chọn một hợp đồng thì mọi dòng mang hợp đồng đó."),
    "test_filter_ipc": (
        "Bộ lọc Đợt nghiệm thu IPC",
        "Chọn một đợt IPC thì mọi dòng hiện ra mang đợt đó."),
    "test_account_filter": (
        "Đổi tài khoản",
        "Danh sách tài khoản có tài khoản mặc định; đổi tài khoản thì KPI khớp sổ cái của tài khoản đó."),
    "test_search": (
        "Tìm theo số bút toán",
        "Gõ số bút toán vào ô tìm: chỉ còn dòng có số đó; xóa ô tìm thì danh sách trở lại."),
    "test_search_keeps_selection": (
        "Tìm hóa đơn giữ lại các dòng đã chọn",
        "Tick dòng Nợ, tìm số bút toán của dòng Có rồi tick dòng Có: dòng Nợ đã tick vẫn được tính; "
        "xóa ô tìm thì cả hai dòng vẫn đang tick."),
    "test_show_fully_reconciled": (
        "Hiện cả dòng đã đối soát hết",
        "Bật ô này thì hiện thêm dòng còn lại 0; KPI không đổi; tắt thì trở lại."),
    "test_clear_filters": (
        "Xóa lọc",
        "Sau khi lọc đối tượng và gõ ô tìm, bấm Xóa lọc: mọi bộ lọc về mặc định, KPI như lúc đầu."),
    "test_line_card": (
        "Thẻ dòng khớp sổ cái",
        "Số bút toán, ngày, tài khoản, đối tượng, số còn lại trên thẻ dòng khớp account.move.line."),
    "test_scope_matches_aml": (
        "Tập dòng khớp sổ cái",
        "Lọc một đối tượng: tập (số bút toán, số tiền) hai bên khớp account.move.line."),
    "test_load_more": (
        "Tải thêm dòng",
        "Bấm Tải thêm đến hết ở cả hai bên: số dòng bằng số dòng trên KPI."),
    "test_amount_input": (
        "Sửa số tiền cấn trừ",
        "Nhập số nhỏ hơn, vượt trần, 0, rỗng, âm, chữ, số lẻ: số cấn trừ luôn trong [0, trần]; tổng 0 thì tắt Đối soát."),
    "test_storno_observation": (
        "Dòng Storno (ghi nhận)",
        "Dòng Có âm hiện ở bên nào, số tiền ra sao; chưa có chính sách nên chỉ ghi nhận (L09)."),
    "test_select_all": (
        "Ô tick đầu khối",
        "Tick đầu khối bên Nợ: mọi dòng còn lại của bên đó được chọn; bỏ tick thì về 0."),
    "test_partner_beyond_200": (
        "Đối tượng ngoài 200 đối tượng đầu",
        "Đối tượng có dòng chưa đối soát nhưng không nằm trong 200 tên đầu phải chọn được (lỗi L01)."),
    "test_summary_tree": (
        "Tổng hợp: cấu trúc cây",
        "Tiêu đề, cột, cấp bậc 0–4 và dòng Tổng cộng của tab Tổng hợp theo dõi công nợ."),
    "test_summary_totals": (
        "Tổng hợp: số liệu",
        "Dòng Tổng cộng khớp sổ cái; tổng các dòng cấp 0 bằng dòng Tổng cộng."),
    "test_summary_drilldown": (
        "Tổng hợp: Đối soát theo cấp",
        "Bấm Đối soát ở dòng Tổng hợp: sang tab Đối soát với đúng bộ lọc; KPI khớp sổ cái."),
    "test_history": (
        "Lịch sử đối soát",
        "Cột, dữ liệu và trạng thái của tab Lịch sử khớp account.partial.reconcile."),
    "test_menus": (
        "Menu của màn hình Đối soát công nợ",
        "Màn hình chỉ có đúng một menu, nằm dưới Accounting."),
    "test_roles": (
        "Quyền Project / Purchase / Sales User",
        "Các nhóm User phải được đọc model và thấy menu (GAP so với bản đã làm)."),
    "test_unauthorized": (
        "Quyền truy cập model",
        "Không có quyền ghi / xóa mở cho mọi người dùng; người ngoài nhóm không đối soát được."),
    "test_every_account_kpi": (
        "KPI khớp sổ cái ở mọi tài khoản",
        "Lần lượt chọn từng tài khoản trong ô Tài khoản (Phải thu và Phải trả): số dòng và số tiền Nợ, Có, Còn lại khớp account.move.line."),
    "test_journal_items_cross_check": (
        "Đối chiếu menu Journal Items",
        "Mở Kế Toán > Journal Items, lọc tài khoản + Đã vào sổ + Chưa đối soát: số dòng khớp sổ cái và khớp KPI của màn hình đối soát."),
    "test_journal_items_by_partner": (
        "Đối chiếu theo đối tượng mẫu",
        "Với vài đối tượng mẫu: số dòng và số tiền trên màn hình đối soát, Journal Items (lọc đối tác) và sổ cái khớp nhau."),
    "test_partnerless_lines": (
        "Dòng không có đối tác",
        "Journal Items nhóm theo Đối tác: từng nhóm khớp sổ cái; nhóm không đối tác khớp số dòng không đối tác; tổng các nhóm bằng KPI."),
    "test_volume": (
        "Dữ liệu lớn Phải trả",
        "Tải hết dòng Phải trả: số dòng khớp KPI, không dòng nào thiếu; ghi thời gian tải."),
    "test_mixed_currency_by_amount": (
        "Khác tiền tệ gốc: cấn trừ theo số tiền Nợ/Có",
        "Chọn dòng Nợ và dòng Có khác tiền tệ gốc của cùng đối tượng: số liệu đã quy đổi về VNĐ, "
        "vùng cấn trừ khớp số tiền ghi nhận Nợ/Có và nút Đối soát bật."),
    "test_closed_period_observation": (
        "Kỳ khóa sổ (ghi nhận)",
        "Đọc ngày khóa sổ của công ty; chưa có chính sách nên bỏ qua kèm số liệu."),
    "test_write_one_one": (
        "Đối soát 1–1 (ghi)",
        "Tạo Nợ 1.000.000 và Có 600.000 của đối tượng QA, đối soát; còn lại 400.000 / 0, 1 partial."),
    "test_write_partial": (
        "Đối soát một phần (ghi)",
        "Nợ 1.000.000, Có 800.000, sửa cấn trừ còn 300.000; còn lại 700.000 / 500.000."),
    "test_write_one_many": (
        "Đối soát 1–n (ghi)",
        "Nợ 1.000.000, Có 400.000 + 800.000; còn lại 0 / 0, 200.000; 2 partial."),
    "test_write_many_one": (
        "Đối soát n–1 (ghi)",
        "Nợ 300.000 + 800.000, Có 700.000; còn lại 0, 400.000 / 0; 2 partial (lỗi L14 nếu chỉ ghi dòng đầu)."),
    "test_write_repeat": (
        "Cấn trừ nhiều lần một dòng (ghi)",
        "Nợ 1.000.000 đối soát lần lượt với Có 300.000, 200.000, 500.000: còn lại 700.000, 500.000, 0."),
    "test_write_payable": (
        "Đối soát Phải trả (ghi)",
        "1–1, 1–n, n–1 ở chế độ Phải trả với số liệu như Phải thu."),
    "test_server_rules": (
        "Server từ chối payload sai (ghi)",
        "Gọi reconcile với payload sai: dòng không đổi, server từ chối."),
    "test_concurrency": (
        "Hai phiên cùng cấn trừ (ghi)",
        "Hai phiên cấn trừ cùng một dòng Nợ: tổng partial không vượt số dư."),
}

OPEN_STEP = "Mở màn hình Đối soát công nợ"
FILTER_STEP = "Lọc theo đối tượng"
SELECT_STEP = "Chọn dòng Nợ và dòng Có"
CHECK_STEP = "Đối chiếu vùng cấn trừ"
SWITCH_STEP = "Chuyển sang chế độ Phải trả"
SELECT_FLOW = [OPEN_STEP, FILTER_STEP, SELECT_STEP, CHECK_STEP]

FLOWS = {
    "test_open_from_menu": [OPEN_STEP, "Đọc tiêu đề, chế độ, bộ lọc và tab"],
    "test_default_screen_receivable": [OPEN_STEP, "Đọc chế độ, tài khoản và vùng chọn mặc định"],
    "test_switch_to_payable": [OPEN_STEP, SWITCH_STEP, "Đọc tài khoản và vùng chọn Phải trả"],
    "test_kpi_receivable_matches_aml": [OPEN_STEP, "Đọc KPI Phải thu và đối chiếu sổ cái"],
    "test_kpi_payable_matches_aml": [OPEN_STEP, SWITCH_STEP, "Đọc KPI Phải trả và đối chiếu sổ cái"],
    "test_filter_partner": [OPEN_STEP, FILTER_STEP, "Đọc KPI và danh sách của đối tượng"],
    "test_select_one_debit_one_credit": SELECT_FLOW,
    "test_select_one_debit_many_credits": SELECT_FLOW,
    "test_select_many_debits_one_credit": [OPEN_STEP, SWITCH_STEP, FILTER_STEP, SELECT_STEP, CHECK_STEP],
    "test_block_many_to_many": [OPEN_STEP, FILTER_STEP, "Chọn 2 dòng Nợ và 1 dòng Có",
                                "Thử chọn thêm dòng Có thứ hai"],
    "test_block_different_partners": [OPEN_STEP, "Chọn dòng Nợ và dòng Có của hai đối tượng khác nhau",
                                      CHECK_STEP],
    "test_clear_selection": [OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Bỏ chọn"],
    "test_filter_cascade": [OPEN_STEP, "Tick một dòng Nợ", FILTER_STEP, "Đọc bộ lọc và vùng chọn"],
    "test_contract_by_mode": [OPEN_STEP, "Đọc danh sách hợp đồng Phải thu", "Lọc một hợp đồng Phải thu",
                              SWITCH_STEP, "Đọc danh sách hợp đồng Phải trả"],
    "test_filter_ipc": [OPEN_STEP, "Lọc một đợt IPC"],
    "test_account_filter": [OPEN_STEP, "Đọc danh sách tài khoản", "Đổi sang tài khoản khác"],
    "test_search": [OPEN_STEP, "Gõ số bút toán vào ô tìm", "Xóa ô tìm"],
    "test_search_keeps_selection": [OPEN_STEP, FILTER_STEP, "Tick dòng Nợ", "Tìm số bút toán dòng Có",
                                    "Tick dòng Có", "Xóa ô tìm"],
    "test_show_fully_reconciled": [OPEN_STEP, "Bật Hiện cả dòng đã đối soát hết", "Tắt lại"],
    "test_clear_filters": [OPEN_STEP, FILTER_STEP, "Gõ ô tìm", "Bấm Xóa lọc"],
    "test_line_card": [OPEN_STEP, FILTER_STEP, "Đọc thẻ dòng và đối chiếu sổ cái"],
    "test_scope_matches_aml": [OPEN_STEP, FILTER_STEP, "Đọc các dòng và đối chiếu sổ cái"],
    "test_load_more": [OPEN_STEP, "Tải thêm bên Nợ đến hết", "Tải thêm bên Có đến hết"],
    "test_amount_input": [OPEN_STEP, FILTER_STEP, SELECT_STEP, "Sửa ô số tiền cấn trừ"],
    "test_storno_observation": [OPEN_STEP, "Tìm dòng Storno", "Đọc bên và số tiền"],
    "test_select_all": [OPEN_STEP, SWITCH_STEP, FILTER_STEP, "Tick đầu khối bên Nợ", "Bỏ tick đầu khối"],
    "test_partner_beyond_200": [OPEN_STEP, "Chọn đối tượng ngoài 200 đối tượng đầu"],
    "test_summary_tree": [OPEN_STEP, "Mở tab Tổng hợp", "Đọc cấu trúc cây"],
    "test_summary_totals": [OPEN_STEP, "Mở tab Tổng hợp", "Đối chiếu dòng Tổng cộng"],
    "test_summary_drilldown": [OPEN_STEP, "Mở tab Tổng hợp", "Bấm Đối soát ở dòng cấp 0", "Đọc KPI sau khi chuyển"],
    "test_history": [OPEN_STEP, "Mở tab Lịch sử", "Đối chiếu với account.partial.reconcile"],
    "test_menus": ["Đọc menu của client action từ database"],
    "test_roles": ["Đọc quyền của các nhóm User từ database"],
    "test_unauthorized": ["Đọc quyền truy cập model từ database"],
    "test_every_account_kpi": [OPEN_STEP, "Đọc danh sách tài khoản", "Chọn từng tài khoản và đối chiếu KPI"],
    "test_journal_items_cross_check": [OPEN_STEP, "Đọc KPI của tài khoản mặc định",
                                       "Mở Journal Items và lọc", "Đối chiếu số dòng"],
    "test_journal_items_by_partner": [OPEN_STEP, FILTER_STEP, "Đọc số liệu màn hình đối soát",
                                      "Mở Journal Items và lọc", "Đối chiếu số liệu"],
    "test_partnerless_lines": [OPEN_STEP, "Đọc KPI của tài khoản mặc định", "Mở Journal Items nhóm theo Đối tác",
                               "Đối chiếu từng nhóm"],
    "test_volume": [OPEN_STEP, SWITCH_STEP, "Tải thêm bên Nợ đến hết", "Tải thêm bên Có đến hết"],
    "test_mixed_currency_by_amount": [OPEN_STEP, FILTER_STEP, SELECT_STEP, CHECK_STEP],
    "test_closed_period_observation": ["Đọc ngày khóa sổ của công ty"],
    "test_write_one_one": ["Tạo dữ liệu QA", OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Đối soát và đối chiếu"],
    "test_write_partial": ["Tạo dữ liệu QA", OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Đối soát và đối chiếu"],
    "test_write_one_many": ["Tạo dữ liệu QA", OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Đối soát và đối chiếu"],
    "test_write_many_one": ["Tạo dữ liệu QA", OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Đối soát và đối chiếu"],
    "test_write_repeat": ["Tạo dữ liệu QA", OPEN_STEP, FILTER_STEP, SELECT_STEP, "Bấm Đối soát và đối chiếu"],
    "test_write_payable": ["Tạo dữ liệu QA", OPEN_STEP, SWITCH_STEP, FILTER_STEP, SELECT_STEP,
                           "Bấm Đối soát và đối chiếu"],
    "test_server_rules": ["Tạo dữ liệu QA", "Gọi reconcile với từng payload sai", "Đối chiếu số dòng"],
    "test_concurrency": ["Tạo dữ liệu QA", "Hai phiên cùng cấn trừ", "Đối chiếu số dư"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Màn hình tải 5–35 s; headed runs pause on every step.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(900)]
# Mọi test và fixture async của file chạy trên cùng một event loop, để dùng chung một trình duyệt.
pytestmark.append(pytest.mark.asyncio(loop_scope="module"))

LOAD_TIMEOUT_S = 90
ROOT_CSS = ".o_ar_ap_reco"
DEBIT_PANEL = ".card.h-100:has(> .o_ar_ap_pane_head_debit)"
CREDIT_PANEL = ".card.h-100:has(> .card-header):not(:has(> .o_ar_ap_pane_head_debit))"
MODE_BUTTONS = '.btn-group[aria-label="Reconciliation mode"] button'

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn kiểm tra màn hình Đối soát công nợ",
    subject="Đối soát công nợ phải thu, phải trả (account.ar.ap.reconciliation)",
    stem="HuongDan_KeToan_ar_ap_reconciliation",
    cases=CASES,
    flows=FLOWS,
    notes=("Bộ nền chỉ đọc: không bấm Đối soát. Số liệu trên ảnh là dữ liệu thật tại thời điểm chạy; "
           "kỳ vọng được tính lại từ account.move.line mỗi lần chạy.",),
)


# --------------------------------------------------------------------------
# Fixture: một trình duyệt, đăng nhập một lần
# --------------------------------------------------------------------------
@pytest.fixture(scope="session")
def master() -> ReconciliationData | MasterDataError:
    """Đối tượng thật theo từng dạng cấn trừ, dò qua XML-RPC một lần (lỗi trả về để case báo)."""
    try:
        return resolve_reconciliation_data()
    except MasterDataError as exc:
        return exc


@pytest.fixture(scope="session")
def rpc() -> OdooRPC:
    return OdooRPC()


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file (chép từ mua_hang_rfq_den_thanh_toan).

    Tự dựng tham số trình duyệt từ ``odoo_settings`` thay vì dùng ``browser_type_launch_args`` /
    ``browser_context_args``: pytest-playwright ghi đè hai fixture đó và kéo theo ``playwright`` đồng bộ,
    làm event loop module không khởi động được.
    """
    browser_type_launch_args: dict = {"headless": odoo_settings.headless, "slow_mo": odoo_settings.slow_mo}
    browser_context_args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        browser_type_launch_args["args"] = ["--start-maximized"]
        browser_context_args["no_viewport"] = True
    else:
        browser_context_args["viewport"] = viewport
    if odoo_settings.playwright_channel:
        browser_type_launch_args["channel"] = odoo_settings.playwright_channel
    config = OdooConfig.require_live()
    endpoint = active_browser_endpoint(config)
    async with async_playwright() as playwright:
        if endpoint:
            browser = await playwright.chromium.connect_over_cdp(
                endpoint, slow_mo=odoo_settings.shared_slow_mo)
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else await context.new_page()
        else:
            browser = await playwright.chromium.launch(**browser_type_launch_args)
            args = dict(browser_context_args)
            state = configured_storage_state(config)
            if state:
                args["storage_state"] = state
            context = await browser.new_context(**args)
            page = await context.new_page()
        context.set_default_timeout(odoo_settings.timeout_ms)
        await page.bring_to_front()
        ui = AsyncOdooUI(page, base_url=config.base_url, version=config.version)
        try:
            if not endpoint:
                await ui.login(config.username, config.password, config.database)
            response = await page.request.post(
                ui.url("/web/session/get_session_info"),
                data={"jsonrpc": "2.0", "method": "call", "params": {}})
            verify_identity((await response.json()).get("result", {}), config)
            yield ui
        finally:
            if not endpoint:
                await browser.close()


@pytest_asyncio.fixture(loop_scope="module")
async def ui(session_ui, request):
    """Phiên đăng nhập chung; ảnh lỗi ghi vào results/<test>/ như fixture của plugin."""
    session_ui.results_dir = artifact_dir(request, create=False)
    yield session_ui
    page = session_ui.page
    if page.is_closed():
        return
    if failed(request):
        folder = artifact_dir(request)
        await page.screenshot(path=str(folder / "page-0.png"),
                              mask=[page.locator("input[type=password]")])
    try:  # dropdown hoặc hộp thoại còn mở thì đóng, để test sau bắt đầu sạch
        for _ in range(3):
            await page.keyboard.press("Escape")
            if not await page.locator(DIALOG).count():
                break
            await page.wait_for_timeout(300)
    except PlaywrightError as error:
        print("  (không dọn được màn hình sau test: " + str(error)[:120] + ")")


@pytest_asyncio.fixture(loop_scope="module")
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


# --------------------------------------------------------------------------
# Ghi nhận sai lệch
# --------------------------------------------------------------------------
class Checks:
    """Ghi mọi sai lệch rồi fail một lần ở cuối, để một sai không che các phép so sau."""

    def __init__(self, case: str) -> None:
        self.case = case
        self.errors: list[str] = []

    def that(self, ok: Any, message: str) -> None:
        if not ok:
            self.errors.append(message)

    def equal(self, label: str, expected_value: Any, actual: Any) -> None:
        self.that(expected_value == actual, f"{label}: mong đợi {expected_value!r}, thực tế {actual!r}")

    def report(self) -> str:
        return f"{self.case}: {len(self.errors)} sai lệch\n  - " + "\n  - ".join(self.errors)


def note(message: str) -> None:
    """Ghi nhận: in ra kết quả, không làm case đỏ."""
    print(f"  [Ghi nhận] {message}")


# --------------------------------------------------------------------------
# Số tiền và đọc màn hình
# --------------------------------------------------------------------------
def number(text: str) -> Decimal:
    """'8.846.816.971.172,00' hoặc '6.257.247.435' hoặc '-1.234,50' thành Decimal."""
    cleaned = text.replace("−", "-").strip()
    cleaned = re.sub(r"[^\d,.\-]", "", cleaned)
    if "," in cleaned:
        cleaned = cleaned.replace(".", "").replace(",", ".")
    else:
        cleaned = cleaned.replace(".", "")
    return Decimal(cleaned)


def money_text(value: int) -> str:
    return f"{abs(value):,}".replace(",", ".") + ",00"


def root(ui: AsyncOdooUI):
    return ui.page.locator(ROOT_CSS).first


async def screen_text(ui: AsyncOdooUI) -> str:
    return await root(ui).inner_text()


async def is_loading(ui: AsyncOdooUI) -> bool:
    text = await screen_text(ui)
    return bool(re.search(r"Đang tải|Loading", text))


async def kpis(ui: AsyncOdooUI) -> dict[str, Decimal]:
    text = await screen_text(ui)
    out: dict[str, Decimal] = {}
    for key, label in (("debit", KPI_DEBIT), ("credit", KPI_CREDIT)):
        found = re.search(re.escape(label) + r"\s+([-\d.,]+)\s+(\d+) dòng", text)
        if found:
            out[key + "_amount"] = number(found.group(1))
            out[key + "_count"] = Decimal(found.group(2))
    found = re.search(r"Còn phải (?:thu|trả)\s+([-\d.,]+)", text)
    if found:
        out["balance"] = number(found.group(1))
    return out


async def settle(ui: AsyncOdooUI, timeout_s: int = LOAD_TIMEOUT_S) -> None:
    """Chờ màn hình tải xong: không còn chữ tải và KPI cùng số dòng không đổi qua 3 lần đọc."""
    last = None
    stable = 0
    for _ in range(timeout_s * 2):
        try:
            snapshot = (await kpis(ui), await root(ui).locator(".o_ar_ap_row").count())
            loading = await is_loading(ui)
        except PlaywrightError:
            snapshot, loading = None, True
        if snapshot and snapshot[0] and not loading and snapshot == last:
            stable += 1
            if stable >= 3:
                return
        else:
            stable = 0
        last = snapshot
        await ui.page.wait_for_timeout(500)
    raise AssertionError(f"Màn hình không ổn định sau {timeout_s} s (vẫn đang tải hoặc KPI còn đổi)")


async def wait_until(ui: AsyncOdooUI, read, accept, what: str, timeout_s: int = LOAD_TIMEOUT_S):
    """Chờ ``accept(read())`` đúng; hết giờ thì fail kèm giá trị cuối đọc được."""
    seen = None
    for _ in range(timeout_s * 2):
        try:
            seen = await read()
        except PlaywrightError:
            seen = None
        if seen is not None and accept(seen):
            return seen
        await ui.page.wait_for_timeout(500)
    raise AssertionError(f"{what}: không đạt sau {timeout_s} s, giá trị cuối {seen!r}")


async def open_screen(ui: AsyncOdooUI) -> None:
    """Mở client action ar_ap_reconciliation theo ``path`` của menus/accounting.json.

    Đi bằng đường dẫn vì ô tìm app (Ctrl+K) của database này không tìm ra app Kế Toán; mục menu
    "Đối Soát Công Nợ" vẫn được kiểm ở AR-01. Mở lại đường dẫn thì bộ lọc về mặc định."""
    menu = get_menu(MENU, Settings.load().menus_dir)
    assert menu.path, "menus/accounting.json cần khóa 'path' tới client action"
    await ui.navigate(menu.path)
    if await root(ui).count():  # cùng đường dẫn thì Odoo không tải lại: giữ chế độ và bộ lọc của case trước
        await ui.page.reload()
    await root(ui).wait_for(state="visible", timeout=60000)
    await settle(ui)


def filter_button(ui: AsyncOdooUI, index: int):
    """Ô lọc theo vị trí. Ô 0 (Đối tác) là widget many2one (input gõ-tìm), không phải nút
    chọn-trong-danh-sách như 4 ô còn lại (xác minh lại trên integration.cc1.vn ngày 16/12/2026:
    đã đổi widget, không còn dùng SelectMenu cho ô Đối tác)."""
    filt = root(ui).locator(".o_ar_ap_filter").nth(index)
    if index == 0:
        return filt.locator("input.o-autocomplete--input")
    return filt.locator("button.o_select_menu_toggler")


async def filter_text(ui: AsyncOdooUI, index: int) -> str:
    if index == 0:
        value = " ".join((await filter_button(ui, 0).input_value()).split())
        return value or ALL_PARTNERS
    return " ".join((await filter_button(ui, index).inner_text()).split())


async def active_mode(ui: AsyncOdooUI) -> str:
    return " ".join((await root(ui).locator(MODE_BUTTONS + ".btn-primary").first.inner_text()).split())


async def switch_mode(ui: AsyncOdooUI, label: str, account_code: str) -> None:
    await root(ui).locator(MODE_BUTTONS, has_text=label).first.click()
    await wait_until(ui, partial(filter_text, ui, 4), lambda text: text.startswith(account_code),
                     f"Tài khoản sau khi chọn {label}")
    await settle(ui)


async def choose_partner(ui: AsyncOdooUI, name: str, expected_rows: int | None = None) -> bool:
    """Chọn đối tượng trong bộ lọc Đối tác (ô many2one: gõ tên rồi chọn trong danh sách gợi ý);
    False nếu tên không có trong danh sách (lỗi L01)."""
    field = filter_button(ui, 0)
    await field.click()
    await field.fill(name)
    menu = ui.page.locator(".o-autocomplete--dropdown-menu").first
    await menu.wait_for(state="visible")
    await ui.page.wait_for_timeout(800)  # lọc dropdown chạy phía client, không có response để chờ
    items = menu.locator(".o-autocomplete--dropdown-item:not(.o_m2o_dropdown_option)")
    texts = [" ".join(t.split()) for t in await items.all_inner_texts()]
    wanted = " ".join(name.split())
    if wanted not in texts:
        await ui.page.keyboard.press("Escape")
        return False
    await items.nth(texts.index(wanted)).click()
    await wait_until(ui, partial(filter_text, ui, 0), lambda text: text == wanted, "Ô Đối tác")
    return True


async def pick_partner(ui: AsyncOdooUI, partners: tuple[ReconPartner, ...]) -> ReconPartner:
    """Chọn đối tượng đầu tiên có trong dropdown; không có cái nào thì bỏ qua và nêu L01."""
    for partner in partners:
        if await choose_partner(ui, partner.name):
            return partner
    pytest.skip("Không đối tượng nào dò được có trong bộ lọc Đối tác (chỉ liệt kê 200 đối tượng, "
                f"lỗi L01): {', '.join(p.name for p in partners)}")


def mode_data(master, key: str) -> ReconMode:
    if isinstance(master, MasterDataError):
        pytest.fail(f"Không dò được master data: {master}")
    return master.receivable if key == "receivable" else master.payable


def oracle(rpc: OdooRPC, mode: ReconMode, payable: bool, partner: str | None = None) -> dict[str, Decimal]:
    """KPI kỳ vọng: bên theo trường debit; Nợ = Σ residual, Có = −Σ residual (đã khớp màn hình)."""
    lines = reconciliation_lines(rpc, mode.account_id, mode.company_id)
    if partner is not None:
        lines = [x for x in lines if x["partner_id"] and x["partner_id"][1] == partner]
    lines = [x for x in lines if x["amount_residual"] != 0]  # dòng còn lại 0 không hiện trên màn hình
    debit = [x for x in lines if reconciliation_side(x) == "debit"]
    credit = [x for x in lines if reconciliation_side(x) == "credit"]
    debit_sum = Decimal(str(sum(x["amount_residual"] for x in debit))).quantize(Decimal("0.01"))
    credit_sum = Decimal(str(-sum(x["amount_residual"] for x in credit))).quantize(Decimal("0.01"))
    return {"debit_count": Decimal(len(debit)), "debit_amount": debit_sum,
            "credit_count": Decimal(len(credit)), "credit_amount": credit_sum,
            "balance": credit_sum - debit_sum if payable else debit_sum - credit_sum}


def compare_kpis(checks: Checks, where: str, expected: dict, shown: dict) -> None:
    for key in ("debit_count", "debit_amount", "credit_count", "credit_amount", "balance"):
        checks.equal(f"{where} - {key}", expected[key], shown.get(key))


# --------------------------------------------------------------------------
# Chọn dòng và đọc vùng cấn trừ
# --------------------------------------------------------------------------
def panel(ui: AsyncOdooUI, side: str):
    return root(ui).locator(DEBIT_PANEL if side == "debit" else CREDIT_PANEL).first


async def find_row(ui: AsyncOdooUI, side: str, entry: str, residual: int):
    """Dòng duy nhất có đúng (số bút toán, số tiền còn lại); mơ hồ thì dừng, không click."""
    rows = panel(ui, side).locator(".o_ar_ap_row")
    amount = money_text(residual)
    found = []
    for index in range(await rows.count()):
        row = rows.nth(index)
        entry_text = (await row.locator("strong").first.inner_text()).strip()
        amount_text = (await row.locator("div.text-end.flex-shrink-0 > strong").first.inner_text()).strip()
        if entry_text == entry and amount_text == amount:
            found.append(row)
    assert len(found) == 1, (f"BLOCKED_LOCATOR: bên {side}, bút toán {entry} số tiền {amount} có "
                             f"{len(found)} dòng trên màn hình (cần đúng 1)")
    return found[0]


async def selection(ui: AsyncOdooUI) -> dict[str, Decimal]:
    """Đọc vùng tóm tắt dòng đã chọn. Nhãn "Debit selected"/"Credit selected" (tiếng Anh) xác minh
    trên integration.cc1.vn ngày 16/12/2026: module chưa dịch 2 nhãn này sang tiếng Việt, khác với
    "Bên Nợ/Có đã chọn" ghi trong scenarios.md — vẫn nhận cả hai để không vỡ lại khi được dịch."""
    text = await screen_text(ui)
    out: dict[str, Decimal] = {}
    for key, vi_label, en_label in (("debit", "Bên Nợ đã chọn", "Debit selected"),
                                     ("credit", "Bên Có đã chọn", "Credit selected")):
        pattern = (rf"(?:{re.escape(vi_label)}\s*\((\d+)\s*dòng\)"
                   rf"|{re.escape(en_label)}:?\s*(\d+)\s*dòng)\s+([-\d.,]+)")
        found = re.search(pattern, text)
        if found:
            out[key + "_count"] = Decimal(found.group(1) or found.group(2))
            out[key + "_amount"] = number(found.group(3))
    found = re.search(r"Chênh lệch \(Nợ . Có\)\s+([-\d.,]+)", text)
    if found:
        out["difference"] = number(found.group(1))
    found = re.search(r"Cấn trừ lần này\s+([-\d.,]+)", text)
    if found:
        out["applied"] = number(found.group(1))
    return out


def reconcile_button(ui: AsyncOdooUI):
    return root(ui).locator("button.btn-primary.btn-sm", has_text=BTN_RECONCILE).last


async def tick(ui: AsyncOdooUI, side: str, entry: str, residual: int) -> None:
    """Tick một dòng và chờ vùng cấn trừ đếm thêm một dòng bên đó."""
    before = (await selection(ui)).get(side + "_count", Decimal(0))
    row = await find_row(ui, side, entry, residual)
    await row.locator("input[type=checkbox]").check()
    await wait_until(ui, partial(selection, ui), lambda s: s.get(side + "_count") == before + 1,
                     f"Số dòng {side} đã chọn")


async def line_amount(ui: AsyncOdooUI, side: str, line) -> Decimal:
    """Số trong ô nhập của một dòng đã tick (nhận dòng theo số bút toán và số tiền)."""
    row = await find_row(ui, side, line.entry, line.residual)
    return number(await row.locator("input.text-end").first.input_value())


def line_total(lines, sign: int = 1) -> Decimal:
    return Decimal(sum(sign * x.residual for x in lines))


async def tick_all(ui: AsyncOdooUI, partner: ReconPartner) -> None:
    for line in partner.debits:
        await tick(ui, "debit", line.entry, line.residual)
    for line in partner.credits:
        await tick(ui, "credit", line.entry, line.residual)


async def check_allocation(ui: AsyncOdooUI, checks: Checks, partner: ReconPartner) -> None:
    """Vùng cấn trừ sau khi tick hết dòng Nợ và Có của đối tượng (không bấm Đối soát)."""
    debit_total = line_total(partner.debits)
    credit_total = line_total(partner.credits, -1)
    applied = min(debit_total, credit_total)
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn", Decimal(len(partner.debits)), shown.get("debit_count"))
    checks.equal("Số dòng Có đã chọn", Decimal(len(partner.credits)), shown.get("credit_count"))
    checks.equal("Tổng Nợ đã chọn", debit_total, shown.get("debit_amount"))
    checks.equal("Tổng Có đã chọn", credit_total, shown.get("credit_amount"))
    checks.equal("Chênh lệch (Nợ − Có)", debit_total - credit_total, shown.get("difference"))
    checks.equal("Cấn trừ lần này", applied, shown.get("applied"))
    checks.that(await reconcile_button(ui).is_enabled(), "Nút Đối soát phải bật khi chọn đủ hai bên")
    debit_inputs = [await line_amount(ui, "debit", line) for line in partner.debits]
    credit_inputs = [await line_amount(ui, "credit", line) for line in partner.credits]
    checks.equal("Tổng ô số tiền bên Nợ", applied, sum(debit_inputs, Decimal(0)))
    checks.equal("Tổng ô số tiền bên Có", applied, sum(credit_inputs, Decimal(0)))
    for line, value in zip(partner.debits, debit_inputs):
        checks.that(value <= line.residual, f"Ô số tiền dòng Nợ {line.entry} = {value} vượt còn lại {line.residual}")
    for line, value in zip(partner.credits, credit_inputs):
        checks.that(value <= -line.residual, f"Ô số tiền dòng Có {line.entry} = {value} vượt còn lại {-line.residual}")


async def look(ui: AsyncOdooUI, guide) -> None:
    await guide.shot(ui)


# --------------------------------------------------------------------------
# AR-01 .. AR-03: khung màn hình
# --------------------------------------------------------------------------
@pytest.mark.case("AR-01")
async def test_open_from_menu(ui, guide) -> None:
    data = CASE_DATA["test_open_from_menu"]
    checks = Checks("AR-01")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await look(ui, guide)
    await guide.step(ui, "Đọc tiêu đề, chế độ, bộ lọc và tab",
                     "Không thao tác: đọc tiêu đề, 2 nút chế độ, 5 bộ lọc và 3 tab.")
    text = await screen_text(ui)
    checks.that(TITLE in text, f"thiếu tiêu đề {TITLE!r}")
    labels = [" ".join(t.split()) for t in await root(ui).locator(".o_ar_ap_filter label").all_inner_texts()]
    for label in data["expected_filters"]:
        checks.that(label in labels, f"thiếu bộ lọc {label!r}; màn hình có {labels}")
    tabs = [" ".join(t.split()) for t in await root(ui).locator("button.nav-link").all_inner_texts()]
    for tab in data["expected_tabs"]:
        checks.that(any(t.startswith(tab) for t in tabs), f"thiếu tab {tab!r}; màn hình có {tabs}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-02")
async def test_default_screen_receivable(ui, master, guide) -> None:
    data = CASE_DATA["test_default_screen_receivable"]
    mode = mode_data(master, data["mode"])
    checks = Checks("AR-02")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await look(ui, guide)
    await guide.step(ui, "Đọc chế độ, tài khoản và vùng chọn mặc định",
                     "Không thao tác: đọc nút chế độ đang chọn, ô Tài khoản, ô Đối tác và vùng chọn.")
    checks.equal("Chế độ đang chọn", data["expected_mode"], await active_mode(ui))
    account = await filter_text(ui, 4)
    checks.that(account.startswith(mode.code), f"Tài khoản mặc định {account!r} không bắt đầu bằng {mode.code}")
    checks.equal("Ô Đối tác", ALL_PARTNERS, await filter_text(ui, 0))
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn", Decimal(0), shown.get("debit_count"))
    checks.equal("Số dòng Có đã chọn", Decimal(0), shown.get("credit_count"))
    checks.that(not await reconcile_button(ui).is_enabled(), "Nút Đối soát phải tắt khi chưa chọn dòng")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-03")
async def test_switch_to_payable(ui, master, guide) -> None:
    data = CASE_DATA["test_switch_to_payable"]
    mode = mode_data(master, data["mode"])
    checks = Checks("AR-03")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
    await switch_mode(ui, MODE_AP, mode.code)
    await look(ui, guide)
    await guide.step(ui, "Đọc tài khoản và vùng chọn Phải trả",
                     "Không thao tác: đọc nút chế độ, ô Tài khoản và vùng chọn.")
    checks.equal("Chế độ đang chọn", data["expected_mode"], await active_mode(ui))
    account = await filter_text(ui, 4)
    checks.that(account.startswith(mode.code), f"Tài khoản {account!r} không bắt đầu bằng {mode.code}")
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn", Decimal(0), shown.get("debit_count"))
    checks.equal("Số dòng Có đã chọn", Decimal(0), shown.get("credit_count"))
    checks.that("Còn phải trả" in await screen_text(ui), "Thẻ KPI phải có 'Còn phải trả' ở chế độ Phải trả")
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-04 .. AR-06: KPI và bộ lọc
# --------------------------------------------------------------------------
@pytest.mark.case("AR-04")
async def test_kpi_receivable_matches_aml(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_kpi_receivable_matches_aml"]["mode"])
    checks = Checks("AR-04")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await guide.step(ui, "Đọc KPI Phải thu và đối chiếu sổ cái",
                     "Không thao tác: đọc bên Nợ, bên Có, Còn phải thu và số dòng; so với account.move.line.")
    expected = oracle(rpc, mode, False)
    shown = await kpis(ui)
    compare_kpis(checks, "KPI Phải thu", expected, shown)
    text = await screen_text(ui)
    checks.that(f"BÊN NỢ · {expected['debit_count']} dòng" in text.replace("\n", " ").replace("  ", " "),
                f"Tiêu đề panel Nợ không có số dòng {expected['debit_count']}")
    checks.that(f"BÊN CÓ · {expected['credit_count']} dòng" in text.replace("\n", " ").replace("  ", " "),
                f"Tiêu đề panel Có không có số dòng {expected['credit_count']}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-05")
async def test_kpi_payable_matches_aml(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_kpi_payable_matches_aml"]["mode"])
    checks = Checks("AR-05")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
    await switch_mode(ui, MODE_AP, mode.code)
    await guide.step(ui, "Đọc KPI Phải trả và đối chiếu sổ cái",
                     "Không thao tác: đọc bên Nợ, bên Có, Còn phải trả và số dòng; so với account.move.line.")
    expected = oracle(rpc, mode, True)
    compare_kpis(checks, "KPI Phải trả", expected, await kpis(ui))
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-06")
async def test_filter_partner(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_filter_partner"]
    mode = mode_data(master, data["mode"])
    checks = Checks("AR-06")
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await guide.step(ui, FILTER_STEP, "Mở ô Đối tác, gõ tên và chọn đối tượng; đợi KPI đổi theo.")
    partner = await pick_partner(ui, getattr(mode, data["shape"]))
    expected = oracle(rpc, mode, data["mode"] == "payable", partner.name)
    await wait_until(ui, partial(kpis, ui), lambda k: k.get("debit_count") == expected["debit_count"]
                     and k.get("credit_count") == expected["credit_count"],
                     "KPI sau khi lọc đối tượng")
    await settle(ui)
    await look(ui, guide)
    await guide.step(ui, "Đọc KPI và danh sách của đối tượng",
                     "Không thao tác: so KPI với sổ cái và kiểm từng dòng là của đối tượng đã chọn.")
    compare_kpis(checks, f"KPI của {partner.name}", expected, await kpis(ui))
    others = await root(ui).locator(".o_ar_ap_row").evaluate_all(
        "(rows, name) => rows.filter(r => !r.innerText.includes(name)).length", partner.name)
    checks.equal("Số dòng không thuộc đối tượng đã lọc", 0, others)
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-07 .. AR-12: chọn dòng
# --------------------------------------------------------------------------
async def filtered_selection(ui, master, guide, data: dict):
    """Mở màn hình, (đổi chế độ,) lọc đối tượng đúng dạng; trả về đối tượng đã chọn."""
    mode = mode_data(master, data["mode"])
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    if data["mode"] == "payable":
        await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
        await switch_mode(ui, MODE_AP, mode.code)
    await guide.step(ui, FILTER_STEP, "Mở ô Đối tác, gõ tên và chọn đối tượng; đợi danh sách đổi theo.")
    partner = await pick_partner(ui, getattr(mode, data["shape"]))
    await wait_until(ui, lambda: root(ui).locator(".o_ar_ap_row").count(),
                     lambda n: n >= len(partner.debits) + len(partner.credits), "Số dòng sau khi lọc")
    await settle(ui)
    return partner


@pytest.mark.case("AR-07")
async def test_select_one_debit_one_credit(ui, master, guide) -> None:
    checks = Checks("AR-07")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_select_one_debit_one_credit"])
    await guide.step(ui, SELECT_STEP, "Tick dòng Nợ rồi dòng Có (nhận dòng theo số bút toán và số tiền).")
    await tick_all(ui, partner)
    await look(ui, guide)
    await guide.step(ui, CHECK_STEP, "Không bấm Đối soát: đọc Nợ/Có đã chọn, Chênh lệch, Cấn trừ lần này, ô số tiền.")
    await check_allocation(ui, checks, partner)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-08")
async def test_select_one_debit_many_credits(ui, master, guide) -> None:
    checks = Checks("AR-08")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_select_one_debit_many_credits"])
    await guide.step(ui, SELECT_STEP, "Tick dòng Nợ rồi các dòng Có (nhận dòng theo số bút toán và số tiền).")
    await tick_all(ui, partner)
    await look(ui, guide)
    await guide.step(ui, CHECK_STEP, "Không bấm Đối soát: đọc Nợ/Có đã chọn, Chênh lệch, Cấn trừ lần này, ô số tiền.")
    await check_allocation(ui, checks, partner)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-09")
async def test_select_many_debits_one_credit(ui, master, guide) -> None:
    checks = Checks("AR-09")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_select_many_debits_one_credit"])
    await guide.step(ui, SELECT_STEP, "Tick các dòng Nợ rồi dòng Có (nhận dòng theo số bút toán và số tiền).")
    await tick_all(ui, partner)
    await look(ui, guide)
    await guide.step(ui, CHECK_STEP, "Không bấm Đối soát: đọc Nợ/Có đã chọn, Chênh lệch, Cấn trừ lần này, ô số tiền.")
    await check_allocation(ui, checks, partner)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-10")
async def test_block_many_to_many(ui, master, guide) -> None:
    checks = Checks("AR-10")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_block_many_to_many"])
    first_debit, second_debit = partner.debits[:2]
    first_credit, second_credit = partner.credits[:2]
    await guide.step(ui, "Chọn 2 dòng Nợ và 1 dòng Có", "Tick hai dòng Nợ rồi một dòng Có: n–1 hợp lệ.")
    await tick(ui, "debit", first_debit.entry, first_debit.residual)
    await tick(ui, "debit", second_debit.entry, second_debit.residual)
    await tick(ui, "credit", first_credit.entry, first_credit.residual)
    checks.that(await reconcile_button(ui).is_enabled(), "n–1 (2 Nợ, 1 Có) phải cho bấm Đối soát")
    await look(ui, guide)
    await guide.step(ui, "Thử chọn thêm dòng Có thứ hai",
                     "Thử tick dòng Có thứ hai: dòng bị khóa, hoặc nếu tick được thì nút Đối soát phải tắt.")
    row = await find_row(ui, "credit", second_credit.entry, second_credit.residual)
    box = row.locator("input[type=checkbox]")
    if await box.is_disabled():
        note("Dòng Có thứ hai bị khóa checkbox khi đã có 2 Nợ + 1 Có (chặn n–n ở mức dòng)")
    else:
        await box.check()
        await ui.page.wait_for_timeout(1500)
        shown = await selection(ui)
        note(f"Dòng Có thứ hai tick được; vùng chọn: {shown}; thông báo: "
             f"{(await root(ui).locator('.alert').first.inner_text()).strip()!r}")
        checks.that(not await reconcile_button(ui).is_enabled(),
                    "n–n (2 Nợ, 2 Có) phải tắt nút Đối soát")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-11")
async def test_block_different_partners(ui, master, guide) -> None:
    checks = Checks("AR-11")
    mode_data(master, CASE_DATA["test_block_different_partners"]["mode"])
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    await guide.step(ui, "Chọn dòng Nợ và dòng Có của hai đối tượng khác nhau",
                     "Tick dòng Nợ đầu tiên, rồi dòng Có đầu tiên của một đối tượng khác.")

    async def partner_of(row) -> str:
        return " ".join((await row.locator("div.flex-grow-1 > div.text-muted.small").first.inner_text()).split())

    debit_row = panel(ui, "debit").locator(".o_ar_ap_row").first
    debit_partner = await partner_of(debit_row)
    credit_rows = panel(ui, "credit").locator(".o_ar_ap_row")
    credit_row = None
    for index in range(await credit_rows.count()):
        if await partner_of(credit_rows.nth(index)) != debit_partner:
            credit_row = credit_rows.nth(index)
            break
    assert credit_row is not None, "BLOCKED_DATA: các dòng Có đang tải đều của cùng một đối tượng với dòng Nợ đầu"
    await debit_row.locator("input[type=checkbox]").check()
    await wait_until(ui, partial(selection, ui), lambda s: s.get("debit_count") == 1, "Số dòng Nợ đã chọn")
    box = credit_row.locator("input[type=checkbox]")
    if await box.is_disabled():
        note("Dòng Có của đối tượng khác bị khóa checkbox (chặn ở mức dòng)")
    else:
        await box.check()
        await ui.page.wait_for_timeout(1500)
    await look(ui, guide)
    await guide.step(ui, CHECK_STEP, "Không bấm Đối soát: đọc Cấn trừ lần này và trạng thái nút Đối soát.")
    shown = await selection(ui)
    checks.equal("Cấn trừ lần này khi khác đối tượng", Decimal(0), shown.get("applied"))
    checks.that(not await reconcile_button(ui).is_enabled(), "Nút Đối soát phải tắt khi khác đối tượng")
    alerts = await root(ui).locator(".alert").all_inner_texts()
    note(f"Thông báo hiện tại: {[a.strip() for a in alerts]}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-12")
async def test_clear_selection(ui, master, guide) -> None:
    checks = Checks("AR-12")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_clear_selection"])
    await guide.step(ui, SELECT_STEP, "Tick dòng Nợ rồi dòng Có (nhận dòng theo số bút toán và số tiền).")
    await tick_all(ui, partner)
    checks.that(await reconcile_button(ui).is_enabled(), "Sau khi chọn đủ hai bên nút Đối soát phải bật")
    await guide.step(ui, "Bấm Bỏ chọn", "Bấm nút Bỏ chọn; đợi vùng cấn trừ về 0 dòng.")
    await root(ui).locator("button", has_text=BTN_CLEAR_SELECTION).first.click()
    shown = await wait_until(ui, partial(selection, ui),
                             lambda s: s.get("debit_count") == 0 and s.get("credit_count") == 0,
                             "Vùng chọn sau Bỏ chọn")
    checks.equal("Cấn trừ lần này", Decimal(0), shown.get("applied"))
    checks.equal("Ô số tiền còn lại", 0, await root(ui).locator(".o_ar_ap_row input.text-end").count())
    checks.that(not await reconcile_button(ui).is_enabled(), "Nút Đối soát phải tắt sau Bỏ chọn")
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# Hỗ trợ cho AR-13 trở đi
# --------------------------------------------------------------------------
def all_partners(mode: ReconMode) -> tuple[ReconPartner, ...]:
    return mode.one_one + mode.one_many + mode.many_one + mode.many_many


def side_rows(ui: AsyncOdooUI, side: str):
    return panel(ui, side).locator(".o_ar_ap_row")


async def rows_info(ui: AsyncOdooUI, side: str) -> list[dict]:
    """Mọi dòng đang hiện của một bên: số bút toán, số tiền, chữ, đã tick, bị khóa."""
    return await side_rows(ui, side).evaluate_all("""rows => rows.map(r => {
        const box = r.querySelector('input[type=checkbox]');
        return {entry: r.querySelector('strong').innerText.trim(),
                amount: r.querySelector('div.text-end.flex-shrink-0 > strong').innerText.trim(),
                text: r.innerText, done: r.classList.contains('o_ar_ap_row_done'),
                checked: box.checked, disabled: box.disabled}})""")


async def row_total(ui: AsyncOdooUI) -> int:
    return await root(ui).locator(".o_ar_ap_row").count()


async def options_of(ui: AsyncOdooUI, index: int) -> list[str]:
    """Mọi lựa chọn đang có trong một bộ lọc (mở rồi đóng, không chọn)."""
    await filter_button(ui, index).click()
    menu = ui.page.locator(".o_select_menu_menu").first
    await menu.wait_for(state="visible")
    await ui.page.wait_for_timeout(500)
    labels = menu.locator(".o_select_menu_item .o_select_menu_item_label")
    texts = [" ".join(t.split()) for t in await labels.all_inner_texts()]
    await ui.page.keyboard.press("Escape")
    await ui.page.wait_for_timeout(300)
    return texts


async def choose_option(ui: AsyncOdooUI, index: int, label: str) -> bool:
    """Chọn đúng một lựa chọn của bộ lọc theo nhãn; False nếu dropdown không có."""
    await filter_button(ui, index).click()
    menu = ui.page.locator(".o_select_menu_menu").first
    await menu.wait_for(state="visible")
    await menu.locator("input").fill(label)
    await ui.page.wait_for_timeout(800)
    labels = menu.locator(".o_select_menu_item .o_select_menu_item_label")
    texts = [" ".join(t.split()) for t in await labels.all_inner_texts()]
    if label not in texts:
        await ui.page.keyboard.press("Escape")
        return False
    await labels.nth(texts.index(label)).click()
    await wait_until(ui, partial(filter_text, ui, index), lambda text: text == label, f"Ô lọc {index}")
    await ui.page.wait_for_timeout(1000)
    await settle(ui)
    return True


def search_box(ui: AsyncOdooUI):
    return root(ui).locator("#ar_ap_q")


async def type_search(ui: AsyncOdooUI, text: str) -> None:
    await search_box(ui).fill(text)
    await ui.page.wait_for_timeout(1500)  # ô tìm chờ 400 ms rồi mới gọi server
    await settle(ui)


def done_box(ui: AsyncOdooUI):
    return root(ui).locator(".o-checkbox", has_text="Hiện cả dòng đã đối soát hết").locator("input")


async def open_tab(ui: AsyncOdooUI, prefix: str) -> None:
    tab = root(ui).locator("ul.nav-tabs button", has_text=prefix).first
    await tab.click()
    await wait_until(ui, lambda: tab.get_attribute("class"), lambda c: "active" in (c or ""), f"Tab {prefix}")


def to_decimal(value: float) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"))


def kpi_oracle(rpc: OdooRPC, account_id: int, company_id: int, payable: bool) -> dict[str, Decimal]:
    lines = [x for x in reconciliation_lines(rpc, account_id, company_id) if x["amount_residual"] != 0]
    debit = [x for x in lines if reconciliation_side(x) == "debit"]
    credit = [x for x in lines if reconciliation_side(x) != "debit"]
    debit_sum = to_decimal(sum(x["amount_residual"] for x in debit))
    credit_sum = to_decimal(-sum(x["amount_residual"] for x in credit))
    return {"debit_count": Decimal(len(debit)), "debit_amount": debit_sum,
            "credit_count": Decimal(len(credit)), "credit_amount": credit_sum,
            "balance": credit_sum - debit_sum if payable else debit_sum - credit_sum}


def account_id_of(rpc: OdooRPC, code: str, company_id: int) -> int:
    found = rpc.search_read("account.account", [["code", "=", code], ["company_id", "=", company_id]], ["id"])
    assert len(found) == 1, f"Không có đúng 1 tài khoản {code}"
    return found[0]["id"]


async def start(ui, guide, mode_label: str | None = None, code: str = "") -> None:
    await guide.step(ui, OPEN_STEP, "Mở màn hình Kế Toán > Đối Soát Công Nợ; đợi hết tải.")
    await open_screen(ui)
    if mode_label:
        await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
        await switch_mode(ui, mode_label, code)


async def load_all(ui: AsyncOdooUI, side: str, expected: int) -> int:
    """Bấm Tải thêm dòng của một bên đến hết; trả về số dòng hiện ra."""
    more = panel(ui, side).locator("button", has_text="Tải thêm dòng")
    for _ in range(60):
        if not await more.count():
            break
        before = await side_rows(ui, side).count()
        await more.first.click(timeout=120000)
        await wait_until(ui, partial(side_rows(ui, side).count), lambda n, b=before: n > b,
                         f"Số dòng bên {side} sau khi Tải thêm")
    await settle(ui)
    return await side_rows(ui, side).count()


# --------------------------------------------------------------------------
# AR-13 .. AR-19: bộ lọc
# --------------------------------------------------------------------------
@pytest.mark.case("AR-13")
async def test_filter_cascade(ui, master, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_filter_cascade"]["mode"])
    checks = Checks("AR-13")
    await start(ui, guide)
    before = {index: await options_of(ui, index) for index in (1, 2, 3)}
    await guide.step(ui, "Tick một dòng Nợ", "Tick dòng Nợ đầu tiên; đợi vùng chọn đếm 1 dòng.")
    await side_rows(ui, "debit").first.locator("input[type=checkbox]").check()
    await wait_until(ui, partial(selection, ui), lambda s: s.get("debit_count") == 1, "Số dòng Nợ đã chọn")
    await guide.step(ui, FILTER_STEP, "Chọn một đối tượng; đợi danh sách tải lại.")
    await pick_partner(ui, all_partners(mode))
    await settle(ui)
    await guide.step(ui, "Đọc bộ lọc và vùng chọn", "Không thao tác: Dự án / Hợp đồng / IPC về mặc định, vùng chọn rỗng.")
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn sau khi đổi đối tượng", Decimal(0), shown.get("debit_count"))
    for index, name in ((1, "Tất cả dự án"), (2, "Tất cả hợp đồng / đơn hàng"), (3, "Tất cả đợt nghiệm thu")):
        checks.equal(f"Ô lọc {FILTERS[index]}", name, await filter_text(ui, index))
        after = await options_of(ui, index)
        extra = sorted(set(after) - set(before[index]))
        checks.that(not extra, f"{FILTERS[index]}: lựa chọn mới xuất hiện sau khi lọc đối tượng: {extra[:3]}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-14")
async def test_contract_by_mode(ui, master, guide) -> None:
    data = CASE_DATA["test_contract_by_mode"]
    mode = mode_data(master, "payable")
    checks = Checks("AR-14")
    await start(ui, guide)
    await guide.step(ui, "Đọc danh sách hợp đồng Phải thu", "Mở ô Hợp đồng / đơn hàng, đọc các lựa chọn.")
    ar_options = await options_of(ui, 2)
    start_kpis = await kpis(ui)
    await guide.step(ui, "Lọc một hợp đồng Phải thu", "Chọn lần lượt các hợp đồng đến khi có dòng; đọc thẻ dòng.")
    chosen = None
    for label in [o for o in ar_options if not o.startswith("Tất cả")][:data["tries"]]:
        assert await choose_option(ui, 2, label), f"Hợp đồng {label} có trong danh sách nhưng không chọn được"
        if await row_total(ui):
            chosen = label
            break
    if chosen is None:
        pytest.skip("BLOCKED_DATA: các hợp đồng thử đều không có dòng chưa đối soát")
    rows = await rows_info(ui, "debit") + await rows_info(ui, "credit")
    checks.equal("Số dòng không mang hợp đồng đã lọc", 0, len([r for r in rows if chosen not in r["text"]]))
    shown = await kpis(ui)
    checks.that(shown["debit_count"] <= start_kpis["debit_count"], "Lọc hợp đồng làm tăng số dòng Nợ")
    checks.that(shown["credit_count"] <= start_kpis["credit_count"], "Lọc hợp đồng làm tăng số dòng Có")
    await look(ui, guide)
    await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
    await switch_mode(ui, MODE_AP, mode.code)
    await guide.step(ui, "Đọc danh sách hợp đồng Phải trả", "Mở ô Hợp đồng / đơn hàng, đọc các lựa chọn.")
    ap_options = await options_of(ui, 2)
    checks.that(len(ar_options) > 1 and len(ap_options) > 1, "Danh sách hợp đồng rỗng ở một chế độ")
    checks.that(ar_options != ap_options, "Danh sách hợp đồng của Phải thu và Phải trả giống hệt nhau")
    note(f"Số hợp đồng / đơn hàng: Phải thu {len(ar_options) - 1}, Phải trả {len(ap_options) - 1}")
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-15")
async def test_filter_ipc(ui, master, guide) -> None:
    data = CASE_DATA["test_filter_ipc"]
    mode_data(master, data["mode"])
    checks = Checks("AR-15")
    await start(ui, guide)
    options = await options_of(ui, 3)
    await guide.step(ui, "Lọc một đợt IPC", "Chọn lần lượt các đợt IPC đến khi có dòng; đọc thẻ dòng.")
    chosen = None
    for label in [o for o in options if not o.startswith("Tất cả")][:data["tries"]]:
        assert await choose_option(ui, 3, label), f"Đợt IPC {label} có trong danh sách nhưng không chọn được"
        if await row_total(ui):
            chosen = label
            break
    if chosen is None:
        pytest.skip("BLOCKED_DATA: các đợt IPC thử đều không có dòng chưa đối soát")
    # Nhãn trong dropdown đầy đủ ("CUST/IPC/00012 - Khối lượng ...") nhưng thẻ dòng chỉ hiện mã
    # ("IPC CUST/IPC/00012", xác minh trên integration.cc1.vn ngày 17/12/2026) — so theo mã, không
    # theo cả nhãn, để không báo sai lệch khi dòng đúng nhưng hiển thị rút gọn.
    code = chosen.split()[0]
    rows = await rows_info(ui, "debit") + await rows_info(ui, "credit")
    checks.equal("Số dòng không mang đợt IPC đã lọc", 0, len([r for r in rows if code not in r["text"]]))
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-16")
async def test_account_filter(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_account_filter"]["mode"])
    checks = Checks("AR-16")
    await start(ui, guide)
    await guide.step(ui, "Đọc danh sách tài khoản", "Mở ô Tài khoản, đọc các lựa chọn.")
    options = await options_of(ui, 4)
    checks.that(any(o.startswith(mode.code) for o in options), f"Danh sách không có tài khoản mặc định {mode.code}")
    note(f"Danh sách tài khoản có {len(options)} mục (L10: gồm cả tài khoản không phải công nợ như 141...): "
         f"{[o.split(' ')[0] for o in options if not o.startswith(('13', '33'))][:6]}")
    other = next((o for o in options if "(VND)" in o and not o.startswith(mode.code)), None)
    if other is None:
        pytest.skip("BLOCKED_DATA: không có tài khoản VND thứ hai trong danh sách")
    code = other.split(" ")[0]
    await guide.step(ui, "Đổi sang tài khoản khác", f"Chọn tài khoản {code}; đợi KPI đổi theo.")
    assert await choose_option(ui, 4, other), f"Tài khoản {other} không chọn được"
    expected = kpi_oracle(rpc, account_id_of(rpc, code, mode.company_id), mode.company_id, False)
    await wait_until(ui, partial(kpis, ui), lambda k: k.get("debit_count") == expected["debit_count"]
                     and k.get("credit_count") == expected["credit_count"], f"KPI tài khoản {code}")
    compare_kpis(checks, f"KPI tài khoản {code}", expected, await kpis(ui))
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-17")
async def test_search(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_search"]
    mode = mode_data(master, data["mode"])
    checks = Checks("AR-17")
    entry = mode.one_one[0].debits[0].entry
    expected = [x for x in reconciliation_lines(rpc, mode.account_id, mode.company_id)
                if entry.lower() in (x["move_name"] or "").lower() and x["amount_residual"] != 0]
    await start(ui, guide)
    first = await kpis(ui)
    await guide.step(ui, "Gõ số bút toán vào ô tìm", f"Gõ {entry} vào ô Số hóa đơn / số bút toán / diễn giải.")
    await type_search(ui, entry)
    await load_all(ui, "debit", 0)
    await load_all(ui, "credit", 0)
    rows = await rows_info(ui, "debit") + await rows_info(ui, "credit")
    checks.that(len(rows) >= len(expected) > 0, f"Số dòng tìm được {len(rows)}, sổ cái có {len(expected)}")
    checks.equal("Số dòng không chứa từ khóa", 0, len([r for r in rows if entry.lower() not in r["text"].lower()]))
    wanted = {(entry, money_text(abs(int(x["amount_residual"])))) for x in expected}
    got = {(r["entry"], r["amount"]) for r in rows}
    checks.that(wanted <= got, f"Dòng sổ cái không hiện trên màn hình: {sorted(wanted - got)[:3]}")
    await look(ui, guide)
    await guide.step(ui, "Xóa ô tìm", "Xóa chữ trong ô tìm; đợi danh sách trở lại.")
    await type_search(ui, "")
    compare_kpis(checks, "KPI sau khi xóa ô tìm", first, await kpis(ui))
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-45")
async def test_search_keeps_selection(ui, master, guide) -> None:
    checks = Checks("AR-45")
    partner = await filtered_selection(ui, master, guide, CASE_DATA["test_search_keeps_selection"])
    debit, credit = partner.debits[0], partner.credits[0]
    if debit.entry.lower() in credit.entry.lower() or credit.entry.lower() in debit.entry.lower():
        pytest.skip("BLOCKED_DATA: số bút toán dòng Nợ và dòng Có chứa nhau, tìm sẽ không tách được hai dòng")
    await guide.step(ui, "Tick dòng Nợ", f"Tick dòng Nợ {debit.entry}; đợi vùng cấn trừ đếm 1 dòng Nợ.")
    await tick(ui, "debit", debit.entry, debit.residual)
    await guide.step(ui, "Tìm số bút toán dòng Có", f"Gõ {credit.entry} vào ô tìm; dòng Nợ đã tick phải vẫn được chọn.")
    await type_search(ui, credit.entry)
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn sau khi tìm", Decimal(1), shown.get("debit_count"))
    checks.equal("Tổng Nợ đã chọn sau khi tìm", Decimal(debit.residual), shown.get("debit_amount"))
    await guide.step(ui, "Tick dòng Có", f"Tick dòng Có {credit.entry} trong kết quả tìm.")
    await tick(ui, "credit", credit.entry, -credit.residual)
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn", Decimal(1), shown.get("debit_count"))
    checks.equal("Số dòng Có đã chọn", Decimal(1), shown.get("credit_count"))
    checks.that(await reconcile_button(ui).is_enabled(), "Nút Đối soát phải bật khi đã chọn dòng Nợ (trước khi tìm) và dòng Có")
    await look(ui, guide)
    await guide.step(ui, "Xóa ô tìm", "Xóa chữ trong ô tìm; hai dòng đã chọn vẫn đang tick.")
    await type_search(ui, "")
    await load_all(ui, "debit", 0)
    await load_all(ui, "credit", 0)
    for side, line in (("debit", debit), ("credit", credit)):
        rows = [r for r in await rows_info(ui, side) if r["entry"] == line.entry]
        checks.that(rows and all(r["checked"] for r in rows), f"Dòng {line.entry} bên {side} không còn tick sau khi xóa ô tìm")
    shown = await selection(ui)
    checks.equal("Số dòng Nợ đã chọn sau khi xóa ô tìm", Decimal(1), shown.get("debit_count"))
    checks.equal("Số dòng Có đã chọn sau khi xóa ô tìm", Decimal(1), shown.get("credit_count"))
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-18")
async def test_show_fully_reconciled(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_show_fully_reconciled"]["mode"])
    checks = Checks("AR-18")
    await start(ui, guide)
    first = await kpis(ui)
    rows_before = await row_total(ui)
    await guide.step(ui, "Bật Hiện cả dòng đã đối soát hết", "Tick ô Hiện cả dòng đã đối soát hết; đợi tải lại.")
    await done_box(ui).check()
    await ui.page.wait_for_timeout(1500)
    await settle(ui)
    after = await row_total(ui)
    done_rows = [r for side in ("debit", "credit") for r in await rows_info(ui, side) if r["done"]]
    reconciled = rpc.search_count("account.move.line", [["account_id", "=", mode.account_id],
                                                       ["parent_state", "=", "posted"], ["reconciled", "=", True],
                                                       ["company_id", "=", mode.company_id]])
    note(f"Dòng đã đối soát hết trong sổ cái: {reconciled}; hiện thêm {len(done_rows)} dòng; "
         f"số dòng {rows_before} → {after}")
    if reconciled:
        checks.that(after >= rows_before, "Bật ô này làm giảm số dòng")
        checks.that(done_rows or await panel(ui, "debit").locator("button", has_text="Tải thêm").count(),
                    "Sổ cái có dòng đã đối soát hết nhưng màn hình không hiện dòng nào")
    compare_kpis(checks, "KPI khi bật ô", first, await kpis(ui))
    await look(ui, guide)
    await guide.step(ui, "Tắt lại", "Bỏ tick ô; đợi danh sách trở lại.")
    await done_box(ui).uncheck()
    await ui.page.wait_for_timeout(1500)
    await settle(ui)
    checks.equal("Số dòng sau khi tắt", rows_before, await row_total(ui))
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-19")
async def test_clear_filters(ui, master, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_clear_filters"]["mode"])
    checks = Checks("AR-19")
    await start(ui, guide)
    first = await kpis(ui)
    await guide.step(ui, FILTER_STEP, "Chọn một đối tượng; đợi danh sách tải lại.")
    await pick_partner(ui, all_partners(mode))
    await settle(ui)
    await guide.step(ui, "Gõ ô tìm", "Gõ chữ 1 vào ô tìm; đợi danh sách tải lại.")
    await type_search(ui, "1")
    await guide.step(ui, "Bấm Xóa lọc", "Bấm nút Xóa lọc; đợi tải lại.")
    await root(ui).locator("button", has_text="Xóa lọc").first.click()
    await wait_until(ui, partial(filter_text, ui, 0), lambda t: t == ALL_PARTNERS, "Ô Đối tác sau Xóa lọc")
    await ui.page.wait_for_timeout(1000)
    await settle(ui)
    checks.equal("Ô tìm", "", await search_box(ui).input_value())
    for index, name in ((1, "Tất cả dự án"), (2, "Tất cả hợp đồng / đơn hàng"), (3, "Tất cả đợt nghiệm thu")):
        checks.equal(f"Ô lọc {FILTERS[index]}", name, await filter_text(ui, index))
    checks.that((await filter_text(ui, 4)).startswith(mode.code), "Ô Tài khoản không về tài khoản mặc định")
    compare_kpis(checks, "KPI sau Xóa lọc", first, await kpis(ui))
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-20 .. AR-26: dòng, tập dòng, tải thêm, ô số tiền, Storno, chọn hết, đối tượng ngoài 200
# --------------------------------------------------------------------------
@pytest.mark.case("AR-20")
async def test_line_card(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_line_card"]
    checks = Checks("AR-20")
    partner = await filtered_selection(ui, master, guide, data)
    await guide.step(ui, "Đọc thẻ dòng và đối chiếu sổ cái", "Không thao tác: đọc thẻ dòng Nợ và dòng Có.")
    mode = mode_data(master, data["mode"])
    for side, line in (("debit", partner.debits[0]), ("credit", partner.credits[0])):
        row = await find_row(ui, side, line.entry, line.residual)
        text = await row.inner_text()
        aml = rpc.read("account.move.line", [line.id], ["date", "name", "move_name", "partner_id", "amount_residual"])[0]
        shown_date = aml["date"][8:10] + "/" + aml["date"][5:7] + "/" + aml["date"][:4]
        checks.that(aml["move_name"] in text, f"{side}: thiếu số bút toán {aml['move_name']}")
        checks.that(shown_date in text, f"{side}: thiếu ngày {shown_date}")
        checks.that(f"TK {mode.code}" in text, f"{side}: thiếu 'TK {mode.code}'")
        checks.that(aml["partner_id"][1] in text, f"{side}: thiếu đối tượng {aml['partner_id'][1]}")
        label = (aml["name"] or "").strip()
        if label and label != "/":
            checks.that(label in text, f"{side}: thiếu diễn giải {label!r}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-21")
async def test_scope_matches_aml(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_scope_matches_aml"]["mode"])
    checks = Checks("AR-21")
    await start(ui, guide)
    await guide.step(ui, FILTER_STEP, "Chọn một đối tượng; đợi danh sách tải lại.")
    partner = await pick_partner(ui, all_partners(mode))
    await wait_until(ui, partial(row_total, ui), lambda n: n >= len(partner.debits) + len(partner.credits),
                     "Số dòng sau khi lọc")
    await settle(ui)
    await guide.step(ui, "Đọc các dòng và đối chiếu sổ cái", "Không thao tác: so tập (số bút toán, số tiền) hai bên.")
    for side, lines, sign in (("debit", partner.debits, 1), ("credit", partner.credits, -1)):
        expected = sorted((x.entry, money_text(sign * x.residual)) for x in lines)
        shown = sorted((r["entry"], r["amount"]) for r in await rows_info(ui, side))
        checks.equal(f"Tập dòng bên {side} của {partner.name}", expected, shown)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-22")
async def test_load_more(ui, master, guide) -> None:
    mode_data(master, CASE_DATA["test_load_more"]["mode"])
    checks = Checks("AR-22")
    await start(ui, guide)
    expected = await kpis(ui)
    for side, step in (("debit", "Tải thêm bên Nợ đến hết"), ("credit", "Tải thêm bên Có đến hết")):
        await guide.step(ui, step, "Bấm Tải thêm đến khi nút biến mất; đếm số dòng.")
        shown = await load_all(ui, side, int(expected[side + "_count"]))
        checks.equal(f"Số dòng bên {side} sau khi tải hết", int(expected[side + "_count"]), shown)
    compare_kpis(checks, "KPI sau khi tải hết", expected, await kpis(ui))
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-23")
async def test_amount_input(ui, master, guide) -> None:
    data = CASE_DATA["test_amount_input"]
    checks = Checks("AR-23")
    partner = await filtered_selection(ui, master, guide, data)
    debit, credit = partner.debits[0], partner.credits[0]
    ceiling = min(debit.residual, -credit.residual)

    async def reselect() -> None:
        await root(ui).locator("button", has_text=BTN_CLEAR_SELECTION).first.click()
        await wait_until(ui, partial(selection, ui), lambda s: s.get("debit_count") == 0, "Vùng chọn sau Bỏ chọn")
        await tick_all(ui, partner)

    await guide.step(ui, SELECT_STEP, "Tick dòng Nợ rồi dòng Có (nhận dòng theo số bút toán và số tiền).")
    await tick_all(ui, partner)
    await guide.step(ui, "Sửa ô số tiền cấn trừ", "Nhập từng giá trị vào ô số tiền của dòng Nợ rồi Tab; đọc Cấn trừ lần này.")
    cases = [("nhỏ hơn trần", str(ceiling // 2), Decimal(ceiling // 2)),
             ("vượt trần", str(ceiling + 1000000), Decimal(ceiling)),
             ("bằng 0", "0", Decimal(0)), ("để rỗng", "", Decimal(0)),
             ("số âm", "-5", Decimal(0)), ("chữ", "abc", Decimal(0)),
             ("số lẻ", f"{ceiling // 2}.4", None)]
    for name, typed, expected in cases:
        box = side_rows(ui, "debit").locator("input.text-end")
        if not await box.count():
            await reselect()
        await box.first.fill(typed)
        await box.first.press("Tab")
        await ui.page.wait_for_timeout(1000)
        applied = (await selection(ui)).get("applied")
        checks.that(applied is not None and 0 <= applied <= ceiling, f"{name}: Cấn trừ lần này {applied} ngoài [0, {ceiling}]")
        if expected is None:
            note(f"{name}: nhập {typed} thì Cấn trừ lần này = {applied} (làm tròn theo tiền tệ chưa có kỳ vọng được duyệt)")
        else:
            checks.equal(f"{name}: Cấn trừ lần này", expected, applied)
        if expected == 0:
            checks.that(not await reconcile_button(ui).is_enabled(), f"{name}: tổng bằng 0 mà nút Đối soát vẫn bật")
        await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-24")
async def test_storno_observation(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_storno_observation"]["mode"])
    storno = [x for x in reconciliation_lines(rpc, mode.account_id, mode.company_id)
              if x["debit"] == 0 and x["credit"] < 0 and x["amount_residual"] > 0]
    if not storno:
        pytest.skip("BLOCKED_DATA: tài khoản không có dòng Storno (Có âm) chưa đối soát")
    line = storno[0]
    checks = Checks("AR-24")
    await start(ui, guide)
    await guide.step(ui, "Tìm dòng Storno", f"Gõ {line['move_name']} vào ô tìm.")
    await type_search(ui, line["move_name"])
    await guide.step(ui, "Đọc bên và số tiền", "Không thao tác: đọc bên hiện dòng và số tiền.")
    debit_rows = [r for r in await rows_info(ui, "debit") if r["entry"] == line["move_name"]]
    credit_rows = [r for r in await rows_info(ui, "credit") if r["entry"] == line["move_name"]]
    checks.that(debit_rows or credit_rows, f"Dòng Storno {line['move_name']} không hiện ở bên nào")
    note(f"Storno {line['move_name']}: residual {line['amount_residual']}, credit {line['credit']}; "
         f"bên Nợ {[r['amount'] for r in debit_rows]}, bên Có {[r['amount'] for r in credit_rows]} (L09: chính sách chưa chốt)")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-25")
async def test_select_all(ui, master, guide) -> None:
    data = CASE_DATA["test_select_all"]
    checks = Checks("AR-25")
    partner = await filtered_selection(ui, master, guide, data)
    head = panel(ui, "debit").locator(".card-header input[type=checkbox]").first
    await guide.step(ui, "Tick đầu khối bên Nợ", "Tick ô đầu khối bên Nợ; đợi vùng chọn đếm đủ.")
    await head.check()
    shown = await wait_until(ui, partial(selection, ui), lambda s: s.get("debit_count") == len(partner.debits),
                             "Số dòng Nợ đã chọn")
    checks.equal("Tổng Nợ đã chọn", line_total(partner.debits), shown.get("debit_amount"))
    await look(ui, guide)
    await guide.step(ui, "Bỏ tick đầu khối", "Bỏ tick ô đầu khối; đợi vùng chọn về 0.")
    await head.uncheck()
    await wait_until(ui, partial(selection, ui), lambda s: s.get("debit_count") == 0, "Vùng chọn sau khi bỏ tick")
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-26")
async def test_partner_beyond_200(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_partner_beyond_200"]["mode"])
    checks = Checks("AR-26")
    listed = {p["label"] for p in rpc.call("account.ar.ap.reconciliation", "get_filter_options", [],
                                           mode="ar")["partners"]}
    names = {x["partner_id"][1] for x in reconciliation_lines(rpc, mode.account_id, mode.company_id)
             if x["partner_id"] and x["amount_residual"] != 0}
    outside = sorted(n for n in names - listed
                     if rpc.search_count("res.partner", [["name", "ilike", n]]) <= 7)
    if not outside:
        pytest.skip("BLOCKED_DATA: mọi đối tượng có dòng chưa đối soát đều nằm trong danh sách")
    note(f"{len(names)} đối tượng có dòng chưa đối soát, bộ lọc liệt kê {len(listed)}, thiếu {len(names - listed)}")
    await start(ui, guide)
    await guide.step(ui, "Chọn đối tượng ngoài 200 đối tượng đầu", f"Mở ô Đối tác, gõ {outside[0]}.")
    checks.that(await choose_partner(ui, outside[0]),
                f"Đối tượng {outside[0]} có dòng chưa đối soát nhưng không chọn được trong bộ lọc (L01)")
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-27 .. AR-30: Tổng hợp và Lịch sử
# --------------------------------------------------------------------------
SUMMARY_COLUMNS = ["Phát sinh phải thu", "Đã cấn trừ", "Còn lại chưa cấn trừ", "Tiền thu / ứng chưa cấn trừ",
                   "Còn phải thu", "% đã thu"]
SUMMARY_TITLE = "Đối tượng › Công trình › Hợp đồng / đơn hàng › Đợt nghiệm thu › Hóa đơn"
HISTORY_COLUMNS = ["Mã", "Ngày", "Đối tác", "Bút toán bên Nợ", "Bút toán bên Có", "Thành tiền",
                   "Chênh lệch ghi nhận", "Trạng thái"]


async def summary_table(ui: AsyncOdooUI):
    table = root(ui).locator("table.o_ar_ap_summary_table")
    await table.wait_for(state="visible")
    await wait_until(ui, partial(table.locator("tbody tr").count), lambda n: n > 0, "Số hàng Tổng hợp")
    return table


async def summary_rows(table) -> list[dict]:
    return await table.locator("tbody tr").evaluate_all("""rows => rows.map(r => ({
        level: parseInt(r.className.replace('o_ar_ap_level_', '')),
        cells: [...r.querySelectorAll('td')].map(c => c.innerText.trim().split('\\n')[0]),
        pad: parseInt((r.querySelector('td').className.match(/ps-(\\d)/) || [0, -1])[1])}))""")


@pytest.mark.case("AR-27")
async def test_summary_tree(ui, master, guide) -> None:
    mode_data(master, CASE_DATA["test_summary_tree"]["mode"])
    checks = Checks("AR-27")
    await start(ui, guide)
    await guide.step(ui, "Mở tab Tổng hợp", "Bấm tab Tổng hợp theo dõi công nợ; đợi bảng hiện.")
    await open_tab(ui, TAB_SUMMARY)
    table = await summary_table(ui)
    await guide.step(ui, "Đọc cấu trúc cây", "Không thao tác: đọc tiêu đề, cột, cấp bậc và dòng Tổng cộng.")
    card = await table.locator("xpath=ancestor::div[contains(@class,'card')][1]").inner_text()
    checks.that(SUMMARY_TITLE in card, f"Thiếu tiêu đề cây: {SUMMARY_TITLE}")
    heads = [" ".join(t.split()) for t in await table.locator("thead th").all_inner_texts()]
    for name in SUMMARY_COLUMNS:
        checks.that(name in heads, f"Thiếu cột {name}")
    rows = await summary_rows(table)
    checks.that(rows and rows[0]["level"] == 0, "Dòng đầu không phải cấp 0")
    previous = 0
    for index, row in enumerate(rows):
        if row["level"] > previous + 1 or not 0 <= row["level"] <= 4:
            checks.errors.append(f"Hàng {index} ({row['cells'][0]}): cấp {row['level']} sau cấp {previous}")
            break
        previous = row["level"]
    pads = {}
    for row in rows:
        pads.setdefault(row["level"], set()).add(row["pad"])
    checks.that(all(len(v) == 1 for v in pads.values()), f"Mỗi cấp phải thụt lề đúng một mức: {pads}")
    ordered = [min(pads[level]) for level in sorted(pads)]
    checks.that(ordered == sorted(ordered) and len(set(ordered)) == len(ordered),
                f"Thụt lề phải tăng dần theo cấp (L05): {pads}")
    footer = await table.locator("tfoot").inner_text()
    checks.that("Tổng cộng theo bộ lọc" in footer, "Thiếu dòng 'Tổng cộng theo bộ lọc'")
    note(f"{len(rows)} hàng Tổng hợp; cấp: { {k: sum(1 for r in rows if r['level'] == k) for k in sorted(pads)} }")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-28")
async def test_summary_totals(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_summary_totals"]["mode"])
    checks = Checks("AR-28")
    expected = kpi_oracle(rpc, mode.account_id, mode.company_id, False)
    await start(ui, guide)
    await guide.step(ui, "Mở tab Tổng hợp", "Bấm tab Tổng hợp theo dõi công nợ; đợi bảng hiện.")
    await open_tab(ui, TAB_SUMMARY)
    table = await summary_table(ui)
    await guide.step(ui, "Đối chiếu dòng Tổng cộng", "Không thao tác: so dòng Tổng cộng với sổ cái và với tổng cấp 0.")
    footer = [number(c) for c in (await table.locator("tfoot td").all_inner_texts())[1:6]]
    checks.equal("Tổng: Còn lại chưa cấn trừ (Nợ)", expected["debit_amount"], footer[2])
    checks.equal("Tổng: Tiền thu / ứng chưa cấn trừ (Có)", expected["credit_amount"], footer[3])
    checks.equal("Tổng: Còn phải thu", expected["balance"], footer[4])
    rows = await summary_rows(table)
    for column in range(1, 5):
        total = sum((number(r["cells"][column]) for r in rows if r["level"] == 0), Decimal(0))
        checks.equal(f"Tổng các dòng cấp 0, cột {column}", footer[column - 1], total)
    outstanding = sum((number(r["cells"][5]) for r in rows if r["level"] == 0), Decimal(0))
    note(f"Còn phải thu: tổng các dòng cấp 0 = {outstanding}, dòng Tổng cộng = {footer[4]} "
         "(khác nhau nếu đối tượng thu thừa không bị trừ: cần BA xác nhận cách tính)")
    truncated = await root(ui).locator("text=/cắt bớt|Truncated|giới hạn hiển thị/i").count()
    note(f"Cờ cắt bớt (L07) trên màn hình: {bool(truncated)}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-29")
async def test_summary_drilldown(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_summary_drilldown"]["mode"])
    checks = Checks("AR-29")
    await start(ui, guide)
    await guide.step(ui, "Mở tab Tổng hợp", "Bấm tab Tổng hợp theo dõi công nợ; đợi bảng hiện.")
    await open_tab(ui, TAB_SUMMARY)
    table = await summary_table(ui)
    rows = await summary_rows(table)
    index = next(i for i, r in enumerate(rows) if r["level"] == 0)
    name = rows[index]["cells"][0]
    await guide.step(ui, "Bấm Đối soát ở dòng cấp 0", f"Bấm nút Đối soát ở dòng {name}; đợi sang tab Đối soát.")
    await table.locator("tbody tr").nth(index).locator("button", has_text="Đối soát").click()
    await wait_until(ui, lambda: root(ui).locator("ul.nav-tabs button.active").first.inner_text(),
                     lambda t: t.strip() == TAB_RECONCILE, "Tab đang chọn")
    await ui.page.wait_for_timeout(1500)
    await settle(ui)
    await guide.step(ui, "Đọc KPI sau khi chuyển", "Không thao tác: so KPI với sổ cái của đối tượng.")
    expected = oracle(rpc, mode, False, name)
    compare_kpis(checks, f"KPI sau khi chuyển ({name})", expected, await kpis(ui))
    note(f"Ô Đối tác sau khi chuyển: {await filter_text(ui, 0)!r}")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-30")
async def test_history(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_history"]
    mode_data(master, data["mode"])
    checks = Checks("AR-30")
    await start(ui, guide)
    await guide.step(ui, "Mở tab Lịch sử", "Bấm tab Lịch sử; đợi bảng hiện.")
    await open_tab(ui, TAB_HISTORY)
    table = root(ui).locator("ul.nav-tabs ~ div table, .card table").last
    await table.wait_for(state="visible")
    await guide.step(ui, "Đối chiếu với account.partial.reconcile", "Không thao tác: so các dòng đầu với bản ghi partial.")
    heads = [" ".join(t.split()) for t in await table.locator("thead th").all_inner_texts()]
    checks.equal("Các cột Lịch sử", HISTORY_COLUMNS, heads)
    rows = await table.locator("tbody tr").evaluate_all(
        "rows => rows.map(r => [...r.querySelectorAll('td')].map(c => c.innerText.trim()))")
    tab_text = await root(ui).locator("ul.nav-tabs button", has_text=TAB_HISTORY).first.inner_text()
    checks.equal("Số dòng so với số trên tab", int(re.search(r"\((\d+)\)", tab_text).group(1)), len(rows))
    dates = [r[1] for r in rows]
    note(f"Lịch sử xếp {'giảm' if dates == sorted(dates, reverse=True) else 'không theo'} dần theo ngày (L12)")
    for row in rows[:data["sample"]]:
        partial_id = int(row[0].replace("PR-", ""))
        record = rpc.read("account.partial.reconcile", [partial_id],
                          ["amount", "debit_move_id", "credit_move_id"])
        if not record:
            checks.errors.append(f"{row[0]}: không có bản ghi account.partial.reconcile")
            continue
        checks.equal(f"{row[0]}: Thành tiền", to_decimal(record[0]["amount"]), number(row[5]))
        moves = rpc.read("account.move.line", [record[0]["debit_move_id"][0], record[0]["credit_move_id"][0]],
                         ["reconciled"])
        checks.equal(f"{row[0]}: Trạng thái", "Đã đối soát hết" if all(m["reconciled"] for m in moves)
                     else "Đối soát một phần", row[7])
    await look(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-31 .. AR-33: menu và quyền (đọc cấu hình từ database)
# --------------------------------------------------------------------------
@pytest.mark.case("AR-31")
async def test_menus(ui, rpc, guide) -> None:
    data = CASE_DATA["test_menus"]
    checks = Checks("AR-31")
    await guide.step(ui, "Đọc menu của client action từ database", "Tìm mọi menu trỏ vào ir.actions.client của màn hình.")
    action = rpc.search_read("ir.actions.client", [["tag", "=", "ar_ap_reconciliation"]], ["id"])
    checks.equal("Số client action", 1, len(action))
    menus = rpc.search_read("ir.ui.menu", [["action", "=", f"ir.actions.client,{action[0]['id']}"]],
                            ["complete_name"], context={"lang": "en_US"})
    roots = sorted({m["complete_name"].split("/")[0] for m in menus})
    note(f"Menu trỏ vào màn hình: {[m['complete_name'] for m in menus]}")
    await look(ui, guide)
    for name in data["expected_roots"]:
        checks.that(name in roots, f"Thiếu menu dưới {name} (có: {roots})")
    checks.equal("Số menu trỏ vào màn hình", data["expected_count"], len(menus))
    checks.equal("Các menu gốc", data["expected_roots"], roots)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-32")
@pytest.mark.skip(reason="Bỏ qua phân quyền theo yêu cầu: không kiểm tra ACL / nhóm quyền.")
async def test_roles(ui, rpc, guide) -> None:
    data = CASE_DATA["test_roles"]
    checks = Checks("AR-32")
    await guide.step(ui, "Đọc quyền của các nhóm User từ database", "Đối chiếu nhóm User của từng ứng dụng với ACL và menu.")
    access = rpc.search_read("ir.model.access", [["model_id.model", "=", "account.ar.ap.reconciliation"]],
                             ["group_id", "perm_read"])
    granted = {a["group_id"][0] for a in access if a["group_id"] and a["perm_read"]}
    open_to_all = any(not a["group_id"] and a["perm_read"] for a in access)
    await look(ui, guide)
    for category in data["categories"]:
        groups = rpc.search_read("res.groups", [["category_id.name", "=", category], ["name", "like", "User"]],
                                 ["id", "full_name"], context={"lang": "en_US"})
        checks.that(groups, f"Không tìm được nhóm User của {category}")
        checks.that(any(g["id"] in granted for g in groups),
                    f"{category}: không nhóm User nào ({', '.join(g['full_name'] for g in groups)}) có ACL đọc riêng"
                    + (" (chỉ được đọc nhờ ACL không gắn nhóm)" if open_to_all else ""))
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-33")
@pytest.mark.skip(reason="Bỏ qua phân quyền theo yêu cầu: không kiểm tra ACL / nhóm quyền.")
async def test_unauthorized(ui, rpc, guide) -> None:
    checks = Checks("AR-33")
    await guide.step(ui, "Đọc quyền truy cập model từ database", "Tìm ACL và rule của account.ar.ap.reconciliation.")
    access = rpc.search_read("ir.model.access", [["model_id.model", "=", "account.ar.ap.reconciliation"]],
                             ["name", "group_id", "perm_read", "perm_write", "perm_create", "perm_unlink"])
    for entry in access:
        if not entry["group_id"]:
            flags = [k for k in ("perm_read", "perm_write", "perm_create", "perm_unlink") if entry[k]]
            checks.that(not flags, f"ACL '{entry['name']}' không gắn nhóm nên mọi người dùng có quyền {flags}")
    checks.that(CASE_DATA["test_unauthorized"] == {}, "CASE_DATA['test_unauthorized'] không dùng")
    await look(ui, guide)
    rules = rpc.search_count("ir.rule", [["model_id.model", "=", "account.ar.ap.reconciliation"]])
    note(f"ir.rule của model: {rules}; ACL: {[(a['name'], a['group_id'] and a['group_id'][1]) for a in access]}")
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-34 .. AR-36: dữ liệu lớn, khác tiền tệ, kỳ khóa sổ
# --------------------------------------------------------------------------
@pytest.mark.case("AR-34")
async def test_volume(ui, master, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_volume"]["mode"])
    checks = Checks("AR-34")
    await start(ui, guide)
    began = time.monotonic()
    await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
    await switch_mode(ui, MODE_AP, mode.code)
    note(f"Thời gian đổi sang Phải trả: {time.monotonic() - began:.1f} s (chỉ ghi nhận, chưa có SLA được duyệt)")
    expected = await kpis(ui)
    for side, step in (("debit", "Tải thêm bên Nợ đến hết"), ("credit", "Tải thêm bên Có đến hết")):
        await guide.step(ui, step, "Bấm Tải thêm đến khi nút biến mất; đếm số dòng.")
        shown = await load_all(ui, side, int(expected[side + "_count"]))
        checks.equal(f"Số dòng bên {side} sau khi tải hết", int(expected[side + "_count"]), shown)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-35")
async def test_mixed_currency_by_amount(ui, master, rpc, guide) -> None:
    mode = mode_data(master, CASE_DATA["test_mixed_currency_by_amount"]["mode"])
    checks = Checks("AR-35")
    by_partner: dict[str, dict[str, list[dict]]] = {}
    for line in reconciliation_lines(rpc, mode.account_id, mode.company_id):
        if line["partner_id"] and line["amount_residual"] != 0 and line["currency_id"]:
            by_partner.setdefault(line["partner_id"][1], {"debit": [], "credit": []})[
                reconciliation_side(line)].append(line)
    pair = None
    for name, sides in sorted(by_partner.items(), key=lambda kv: kv[0].casefold()):
        for debit in sides["debit"]:
            other = next((c for c in sides["credit"] if c["currency_id"] != debit["currency_id"]
                          and c["amount_residual"] < 0), None)
            if other and debit["amount_residual"] > 0 and rpc.search_count("res.partner", [["name", "ilike", name]]) <= 7:
                pair = (name, debit, other)
                break
        if pair:
            break
    if pair is None:
        pytest.skip("BLOCKED_DATA: không có đối tượng nào vừa có dòng Nợ vừa có dòng Có khác tiền tệ")
    name, debit, credit = pair
    await start(ui, guide)
    await guide.step(ui, FILTER_STEP, "Chọn đối tượng; đợi danh sách tải lại.")
    if not await choose_partner(ui, name):
        pytest.skip(f"Đối tượng {name} không có trong bộ lọc Đối tác (lỗi L01)")
    await settle(ui)
    await guide.step(ui, SELECT_STEP, "Tick dòng Nợ và dòng Có khác tiền tệ (nhận dòng theo số bút toán và số tiền).")
    await tick(ui, "debit", debit["move_name"], int(debit["amount_residual"]))
    await tick(ui, "credit", credit["move_name"], int(-credit["amount_residual"]))
    await guide.step(ui, CHECK_STEP, "Không bấm Đối soát: đọc trạng thái nút Đối soát.")
    # Số trên màn hình là amount_residual (tiền tệ công ty), nên so theo số tiền Nợ/Có, không theo tiền tệ gốc.
    debit_total = Decimal(int(debit["amount_residual"]))
    credit_total = Decimal(int(-credit["amount_residual"]))
    shown = await selection(ui)
    checks.equal("Tổng Nợ đã chọn", debit_total, shown.get("debit_amount"))
    checks.equal("Tổng Có đã chọn", credit_total, shown.get("credit_amount"))
    checks.equal("Chênh lệch (Nợ − Có)", debit_total - credit_total, shown.get("difference"))
    checks.equal("Cấn trừ lần này", min(debit_total, credit_total), shown.get("applied"))
    checks.that(await reconcile_button(ui).is_enabled(),
                f"Dòng Nợ {debit['currency_id'][1]} và dòng Có {credit['currency_id'][1]} đã quy đổi về tiền tệ công ty "
                "nhưng nút Đối soát tắt")
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-36")
async def test_closed_period_observation(ui, rpc, guide) -> None:
    await guide.step(ui, "Đọc ngày khóa sổ của công ty", "Đọc các trường *_lock_date của res.company.")
    fields = [name for name in rpc.call("res.company", "fields_get", [], attributes=["type"])
              if name.endswith("lock_date")]
    company = rpc.read("res.users", [rpc.uid], ["company_id"])[0]["company_id"][0]
    values = rpc.read("res.company", [company], fields)[0]
    assert CASE_DATA["test_closed_period_observation"] == {} and fields, "Không đọc được trường *_lock_date"
    await look(ui, guide)
    pytest.skip("NOTE (TC49): chính sách đối soát trong kỳ khóa sổ chưa chốt (điểm mở #7). "
                f"Ngày khóa sổ hiện tại: { {k: values[k] for k in fields} }")


# --------------------------------------------------------------------------
# AR-46 .. AR-47: đối chiếu dữ liệu với sổ cái và menu Journal Items
# --------------------------------------------------------------------------
@pytest.mark.case("AR-46")
# Lặp qua mọi tài khoản Phải thu/Phải trả (~56 tài khoản trên integration.cc1.vn, xác minh ngày
# 17/12/2026): mỗi tài khoản một vòng chọn UI + chờ tải + so KPI qua RPC, vượt quá 900s mặc định
# của cả file dù không có lỗi — tăng riêng timeout cho case này thay vì cho cả file.
@pytest.mark.timeout(1800)
async def test_every_account_kpi(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_every_account_kpi"]
    checks = Checks("AR-46")
    await start(ui, guide)
    for label, key in ((MODE_AR, "receivable"), (MODE_AP, "payable")):
        mode = mode_data(master, key)
        if key == "payable":
            await guide.step(ui, SWITCH_STEP, "Bấm nút Phải trả; đợi tài khoản đổi và hết tải.")
            await switch_mode(ui, MODE_AP, mode.code)
        await guide.step(ui, "Đọc danh sách tài khoản", f"Mở ô Tài khoản ở chế độ {label}, đọc các lựa chọn.")
        options = await options_of(ui, 4)
        checks.that(options, f"Chế độ {label}: danh sách tài khoản rỗng")
        if len(options) > data["max_accounts"]:
            note(f"{label}: có {len(options)} tài khoản, chỉ đối chiếu {data['max_accounts']} tài khoản đầu")
        await guide.step(ui, "Chọn từng tài khoản và đối chiếu KPI", "Chọn lần lượt từng tài khoản; đợi KPI đổi; so với sổ cái.")
        for option in options[:data["max_accounts"]]:
            code = option.split(" ")[0]
            found = rpc.search_read("account.account", [["code", "=", code], ["company_id", "=", mode.company_id]], ["id"])
            if len(found) != 1:
                checks.that(False, f"{label}: tài khoản {code} có {len(found)} bản ghi trong công ty, không đối chiếu được")
                continue
            expected = kpi_oracle(rpc, found[0]["id"], mode.company_id, key == "payable")
            if not await choose_option(ui, 4, option):
                checks.that(False, f"{label}: không chọn được tài khoản {option}")
                continue
            zero = Decimal(0)
            try:
                # Tài khoản khối lượng lớn (vd. 331102001: 943 Nợ/3468 Có) đổi chậm hơn 30s quan sát
                # ban đầu — dùng timeout mặc định LOAD_TIMEOUT_S (90s, xác minh 17/12/2026: đổi chế
                # độ Phải trả từng mất 37.1s trên cùng môi trường) thay vì giới hạn riêng quá chặt.
                shown = await wait_until(
                    ui, partial(kpis, ui),
                    lambda k: all(k.get(f, zero) == expected[f] for f in ("debit_count", "credit_count")),
                    f"KPI tài khoản {code}")
            except AssertionError:
                shown = await kpis(ui)
            note(f"{label} {code}: sổ cái {int(expected['debit_count'])} Nợ / {int(expected['credit_count'])} Có")
            for field in ("debit_count", "debit_amount", "credit_count", "credit_amount", "balance"):
                checks.equal(f"{label} {code} - {field}", expected[field], shown.get(field, zero))
    await look(ui, guide)
    assert not checks.errors, checks.report()


JI_URL = "/web#action=account.action_account_moves_all"
JI_POSTED = re.compile(r"^(Posted|Đã vào sổ|Đã ghi sổ)$", re.I)
JI_UNRECONCILED = re.compile(r"^(Unreconciled|Chưa đối soát|Chưa được đối soát|Chưa đối chiếu)$", re.I)
JI_ACCOUNT = re.compile(r"(Account|Tài khoản)", re.I)
JI_PARTNER = re.compile(r"(Partner|Đối tác)", re.I)
JI_GROUP_PARTNER = re.compile(r"^(Partner|Đối tác)$", re.I)
JI_MENU_ITEMS = ".o_search_options .dropdown-item, .o-dropdown--menu .dropdown-item"
JI_MAX_ROWS = 5000
JI_FOOTER_JS = """() => {
    const heads = [...document.querySelectorAll('.o_list_table thead th')];
    const cells = [...document.querySelectorAll('.o_list_table tfoot td')];
    const out = {};
    heads.forEach((h, i) => { const n = h.dataset.name; if (n && cells[i] && cells[i].innerText.trim()) out[n] = cells[i].innerText.trim(); });
    return out;
}"""


async def journal_items_search(ui: AsyncOdooUI, text: str, field: re.Pattern) -> None:
    """Gõ vào ô tìm của Journal Items và chọn dòng gợi ý 'Tìm <field> cho: ...'."""
    page = ui.page
    await page.locator(".o_searchview_input").first.fill(text)
    item = page.locator(".o_searchview_autocomplete li, .o-dropdown--menu .o-autocomplete--dropdown-item, "
                        ".o_searchview_autocomplete .dropdown-item").filter(has_text=field).first
    await item.wait_for(state="visible")
    await item.click()
    await page.wait_for_timeout(800)


async def journal_items_open(ui: AsyncOdooUI, code: str, partner: str | None = None) -> None:
    """Mở Journal Items, lọc tài khoản (và đối tác) + Đã vào sổ + Chưa đối chiếu."""
    page = ui.page
    await ui.navigate(JI_URL)
    await page.locator(".o_list_view").first.wait_for(state="visible")
    facet_count = page.locator(".o_searchview_facet").count
    for _ in range(10):  # bỏ các bộ lọc mặc định
        before = await facet_count()
        if not before:
            break
        # Gỡ 1 bộ lọc làm search view render lại ngay: phần tử có thể "detached" giữa chừng click
        # (xác minh trên integration.cc1.vn ngày 17/12/2026) — thử lại thay vì để Playwright hết
        # 30s chờ trên một phần tử đã biến mất, rồi chờ số bộ lọc thực sự giảm trước khi gỡ tiếp.
        try:
            await page.locator(".o_searchview_facet .o_facet_remove").first.click(timeout=5000)
        except PlaywrightError:
            continue
        await wait_until(ui, facet_count, lambda n, before=before: n < before,
                          "Số bộ lọc mặc định đã gỡ", timeout_s=10)
    await journal_items_search(ui, code, JI_ACCOUNT)
    if partner:
        await journal_items_search(ui, partner, JI_PARTNER)
    await page.locator(".o_searchview_dropdown_toggler").first.click()
    items = page.locator(JI_MENU_ITEMS)
    await items.first.wait_for(state="visible")
    for pattern in (JI_POSTED, JI_UNRECONCILED):
        match = items.filter(has_text=pattern).first
        try:
            await match.wait_for(state="visible", timeout=10000)
        except PlaywrightError:
            labels = [" ".join(t.split()) for t in await items.all_inner_texts()]
            raise AssertionError(f"Journal Items không có bộ lọc khớp {pattern.pattern}; menu lọc có: {labels[:20]}")
        await match.click()
    await page.keyboard.press("Escape")
    await page.wait_for_timeout(1500)
    await ui.wait.for_all()
    facets = [" ".join(t.split()) for t in await page.locator(".o_searchview_facet").all_inner_texts()]
    assert len(facets) >= (3 if partner else 2), f"Bộ lọc Journal Items chưa áp dụng đủ: {facets}"


async def journal_items_read(ui: AsyncOdooUI) -> dict:
    """Số dòng ở bộ đếm trang và các tổng ở chân danh sách (theo tên cột: debit, credit, balance, amount_residual)."""
    page = ui.page
    limit = page.locator(".o_pager_limit").first
    if await limit.count() and await limit.is_visible():
        count = int((await limit.inner_text()).replace(",", "").replace(".", "").strip())
    else:
        count = await page.locator(".o_data_row").count()
    if count > await page.locator(".o_data_row").count() and count <= JI_MAX_ROWS:
        # Chân danh sách chỉ cộng các dòng đang tải (mặc định 80 dòng), nên hiện hết dòng rồi mới đọc tổng.
        await page.locator(".o_pager_value").first.click()
        await page.locator(".o_pager_value").first.fill(f"1-{count}")
        await page.keyboard.press("Enter")
        await wait_until(ui, lambda: page.locator(".o_data_row").count(), lambda n: n >= count, "Số dòng Journal Items hiện ra", 180)
    footer = {name: number(text) for name, text in (await page.evaluate(JI_FOOTER_JS)).items()}
    return {"count": count, "footer": footer}


async def journal_items_groups(ui: AsyncOdooUI) -> dict[str, int]:
    """Nhóm theo Đối tác, lật hết trang nhóm; trả về {tên nhóm: số dòng}."""
    page = ui.page
    await page.locator(".o_searchview_dropdown_toggler").first.click()
    await page.locator(JI_MENU_ITEMS).filter(has_text=JI_GROUP_PARTNER).first.click()
    await page.keyboard.press("Escape")
    await page.wait_for_timeout(1500)
    await ui.wait.for_all()
    groups: dict[str, int] = {}
    seen: set[tuple] = set()
    for _ in range(60):
        on_page = []
        for text in await page.locator(".o_group_header .o_group_name").all_inner_texts():
            found = re.match(r"^(.*?)\s*\((\d+)\)\s*$", " ".join(text.split()))
            if found:
                on_page.append((found.group(1), int(found.group(2))))
        if not on_page:
            facets = [" ".join(t.split()) for t in await page.locator(".o_searchview_facet").all_inner_texts()]
            raise AssertionError(f"Journal Items chưa nhóm được theo Đối tác; bộ lọc/nhóm hiện có: {facets}; "
                                 f"số .o_group_header: {await page.locator('.o_group_header').count()}; "
                                 f"số dòng dữ liệu: {await page.locator('.o_data_row').count()}")
        signature = tuple(on_page)
        if signature in seen:  # lật trang không đổi: đã hết
            break
        seen.add(signature)
        for name, count in on_page:  # hai đối tác trùng tên là hai nhóm: cộng cả hai
            groups[name] = groups.get(name, 0) + count
        nxt = page.locator(".o_pager_next").first
        if not await nxt.count() or await nxt.is_disabled():
            break
        await nxt.click()
        await page.wait_for_timeout(1200)
        await ui.wait.for_all()
    return groups


def open_lines(rpc: OdooRPC, mode: ReconMode) -> list[dict]:
    """Dòng chưa đối soát có số còn lại khác 0: đúng tập Journal Items và màn hình đối soát cùng hiện."""
    return [x for x in reconciliation_lines(rpc, mode.account_id, mode.company_id) if x["amount_residual"] != 0]


def book_totals(lines: list[dict]) -> dict[str, Decimal]:
    debit = to_decimal(sum(x["debit"] for x in lines))
    credit = to_decimal(sum(x["credit"] for x in lines))
    return {"count": Decimal(len(lines)), "debit": debit, "credit": credit, "balance": debit - credit,
            "amount_residual": to_decimal(sum(x["amount_residual"] for x in lines))}


def compare_journal_items(checks: Checks, where: str, expected: dict[str, Decimal], read: dict,
                          screen: dict | None = None) -> None:
    """So số dòng và các tổng của Journal Items với sổ cái; có ``screen`` thì so cả với màn hình đối soát."""
    checks.equal(f"{where}: số dòng Journal Items", expected["count"], Decimal(read["count"]))
    footer = read["footer"]
    for name in ("debit", "credit", "balance", "amount_residual"):
        if name in footer:
            checks.equal(f"{where}: tổng {name} Journal Items", expected[name], footer[name])
    if not {"debit", "credit"} <= footer.keys():
        note(f"{where}: Journal Items không có tổng Nợ/Có ở chân danh sách; chỉ đối chiếu số dòng (cột có tổng: {sorted(footer)})")
    if screen is not None:
        total = screen.get("debit_count", Decimal(0)) + screen.get("credit_count", Decimal(0))
        checks.equal(f"{where}: số dòng Journal Items so với màn hình đối soát", Decimal(read["count"]), total)
        if "amount_residual" in footer:
            checks.equal(f"{where}: số còn lại Journal Items so với Nợ − Có trên màn hình", footer["amount_residual"],
                         screen.get("debit_amount", Decimal(0)) - screen.get("credit_amount", Decimal(0)))


@pytest.mark.case("AR-47")
async def test_journal_items_cross_check(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_journal_items_cross_check"]
    checks = Checks("AR-47")
    for key in data["modes"]:
        mode = mode_data(master, key)
        await start(ui, guide)
        if key == "payable":
            await switch_mode(ui, MODE_AP, mode.code)
        await guide.step(ui, "Đọc KPI của tài khoản mặc định", f"Đọc số dòng và số tiền Nợ, Có của tài khoản {mode.code} trên màn hình đối soát.")
        shown = await kpis(ui)
        lines = open_lines(rpc, mode)
        zero_residual = len(reconciliation_lines(rpc, mode.account_id, mode.company_id)) - len(lines)
        if zero_residual:
            note(f"{mode.code}: {zero_residual} dòng chưa đánh dấu đối soát nhưng số còn lại bằng 0 (không tính)")
        await guide.step(ui, "Mở Journal Items và lọc", f"Mở Kế Toán > Journal Items, lọc tài khoản {mode.code}, Đã vào sổ, Chưa đối chiếu.")
        await journal_items_open(ui, mode.code)
        read = await journal_items_read(ui)
        await look(ui, guide)
        await guide.step(ui, "Đối chiếu số dòng", "So số dòng và tổng Nợ, Có, số còn lại của Journal Items với sổ cái và màn hình đối soát.")
        note(f"{mode.code}: Journal Items {read['count']} dòng, tổng {read['footer']}; màn hình đối soát {shown}")
        compare_journal_items(checks, mode.code, book_totals(lines), read, shown)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-48")
async def test_journal_items_by_partner(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_journal_items_by_partner"]
    checks = Checks("AR-48")
    tested = 0
    for key in data["modes"]:
        mode = mode_data(master, key)
        lines = open_lines(rpc, mode)
        names: list[str] = []
        for partner in all_partners(mode):
            if partner.name not in names and rpc.search_count("res.partner", [["name", "ilike", partner.name]]) == 1:
                names.append(partner.name)
        done = 0
        for name in names:
            if done >= data["samples"]:
                break
            await start(ui, guide)
            if key == "payable":
                await switch_mode(ui, MODE_AP, mode.code)
            await guide.step(ui, FILTER_STEP, "Mở ô Đối tác, gõ tên và chọn đối tượng; đợi danh sách đổi theo.")
            if not await choose_partner(ui, name):
                continue  # đối tượng ngoài 200 tên đầu (L01): thử đối tượng khác
            await settle(ui)
            await guide.step(ui, "Đọc số liệu màn hình đối soát", f"Đọc số dòng và số tiền Nợ, Có của đối tượng {name}.")
            shown = await kpis(ui)
            mine = [x for x in lines if x["partner_id"] and x["partner_id"][1] == name]
            await guide.step(ui, "Mở Journal Items và lọc", f"Mở Journal Items, lọc tài khoản {mode.code}, đối tác {name}, Đã vào sổ, Chưa đối chiếu.")
            await journal_items_open(ui, mode.code, partner=name)
            read = await journal_items_read(ui)
            await look(ui, guide)
            await guide.step(ui, "Đối chiếu số liệu", "So màn hình đối soát, Journal Items và sổ cái.")
            note(f"{mode.code} / {name}: sổ cái {len(mine)} dòng; Journal Items {read['count']} {read['footer']}; màn hình {shown}")
            compare_kpis(checks, f"{mode.code} / {name}: màn hình đối soát", oracle(rpc, mode, key == "payable", name), shown)
            compare_journal_items(checks, f"{mode.code} / {name}", book_totals(mine), read, shown)
            done += 1
            tested += 1
        if not done:
            note(f"{mode.code}: không có đối tượng mẫu nào chọn được trong bộ lọc (lỗi L01 hoặc tên trùng)")
    if not tested:
        pytest.skip("BLOCKED_DATA: không chọn được đối tượng mẫu nào ở cả hai chế độ")
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-49")
async def test_partnerless_lines(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_partnerless_lines"]
    checks = Checks("AR-49")
    for key in data["modes"]:
        mode = mode_data(master, key)
        await start(ui, guide)
        if key == "payable":
            await switch_mode(ui, MODE_AP, mode.code)
        await guide.step(ui, "Đọc KPI của tài khoản mặc định", f"Đọc số dòng Nợ + Có của tài khoản {mode.code}.")
        shown = await kpis(ui)
        lines = open_lines(rpc, mode)
        per_partner: dict[str, int] = {}
        partnerless = 0
        for line in lines:
            if line["partner_id"]:
                per_partner[line["partner_id"][1]] = per_partner.get(line["partner_id"][1], 0) + 1
            else:
                partnerless += 1
        note(f"{mode.code}: {len(lines)} dòng, {len(per_partner)} đối tác, {partnerless} dòng không có đối tác")
        await guide.step(ui, "Mở Journal Items nhóm theo Đối tác", f"Mở Journal Items, lọc tài khoản {mode.code}, Đã vào sổ, Chưa đối chiếu; nhóm theo Đối tác.")
        await journal_items_open(ui, mode.code)
        groups = await journal_items_groups(ui)
        await look(ui, guide)
        await guide.step(ui, "Đối chiếu từng nhóm", "So số dòng từng nhóm đối tác, nhóm không đối tác và tổng với sổ cái và KPI.")
        wrong = {name: (per_partner.get(name), count) for name, count in groups.items()
                 if name in per_partner and per_partner[name] != count}
        checks.that(not wrong, f"{mode.code}: nhóm đối tác lệch sổ cái (sổ cái, Journal Items): {dict(list(wrong.items())[:5])}")
        missing = [name for name in per_partner if name not in groups]
        checks.that(not missing, f"{mode.code}: {len(missing)} đối tác có dòng trong sổ cái nhưng không có nhóm trong Journal Items, ví dụ {missing[:3]}")
        unmatched = {name: count for name, count in groups.items() if name not in per_partner}
        checks.equal(f"{mode.code}: số dòng không có đối tác", partnerless, sum(unmatched.values()))
        checks.equal(f"{mode.code}: tổng các nhóm Journal Items", len(lines), sum(groups.values()))
        total = shown.get("debit_count", Decimal(0)) + shown.get("credit_count", Decimal(0))
        checks.equal(f"{mode.code}: tổng các nhóm so với KPI màn hình đối soát", Decimal(sum(groups.values())), total)
        if partnerless:
            note(f"{mode.code}: nhóm không đối tác trên Journal Items: {unmatched}")
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# AR-37 .. AR-44: nhóm GHI. Chỉ chạy khi ODOO_TEST_AR_AP_WRITE_DB trùng DB đang dùng (DB QA đã duyệt).
# --------------------------------------------------------------------------
WRITE_MODEL = "account.ar.ap.reconciliation"
WRITE_RUN = datetime.now().strftime("%m%d%H%M%S")


class QaFixture:
    """Bút toán QA14715 tạo qua XML-RPC: mỗi dòng có diễn giải QA14715-<lần chạy>-<case>-<D|C><n>."""

    def __init__(self, rpc: OdooRPC, mode: ReconMode, case: str) -> None:
        settings = Settings.load()
        self.rpc, self.mode, self.case = rpc, mode, case
        self.partner = rpc.search_read("res.partner", [["name", "=", settings.test_ar_ap_qa_partner]], ["id"])
        assert len(self.partner) == 1, f"BLOCKED_APPROVAL: không có đúng 1 đối tượng QA '{settings.test_ar_ap_qa_partner}'"
        journal = rpc.search_read("account.journal", [["code", "=", settings.test_ar_ap_qa_journal],
                                                      ["company_id", "=", mode.company_id]], ["id"])
        assert len(journal) == 1, f"BLOCKED_APPROVAL: không có đúng 1 sổ nhật ký '{settings.test_ar_ap_qa_journal}'"
        self.journal = journal[0]["id"]
        self.counter = account_id_of(rpc, settings.test_ar_ap_qa_counter_account, mode.company_id)
        self.lines: list[dict] = []

    @property
    def partner_name(self) -> str:
        return Settings.load().test_ar_ap_qa_partner

    def post(self, side: str, amount: int, index: int, days_ago: int, account_id: int | None = None,
             posted: bool = True) -> dict:
        label = f"QA14715-{WRITE_RUN}-{self.case}-{'D' if side == 'debit' else 'C'}{index}"
        target = account_id or self.mode.account_id
        main = {"account_id": target, "partner_id": self.partner[0]["id"], "name": label,
                "debit": amount if side == "debit" else 0, "credit": amount if side == "credit" else 0}
        other = {"account_id": self.counter, "name": label, "debit": main["credit"], "credit": main["debit"]}
        move = self.rpc.call("account.move", "create", [{
            "move_type": "entry", "journal_id": self.journal, "ref": label,
            "date": (date.today() - timedelta(days=days_ago)).isoformat(),
            "line_ids": [(0, 0, main), (0, 0, other)]}])
        if posted:
            self.rpc.call("account.move", "action_post", [[move]])
        line = self.rpc.search_read("account.move.line", [["move_id", "=", move], ["account_id", "=", target]],
                                    ["move_name", "amount_residual"])[0]
        record = {"id": line["id"], "move": move, "entry": line["move_name"], "side": side, "amount": amount,
                  "label": label}
        self.lines.append(record)
        return record

    def build(self, debits: list[int], credits: list[int]) -> tuple[list[dict], list[dict]]:
        total = len(debits) + len(credits)
        made_debits = [self.post("debit", a, i + 1, total - i) for i, a in enumerate(debits)]
        made_credits = [self.post("credit", a, i + 1, total - len(debits) - i) for i, a in enumerate(credits)]
        return made_debits, made_credits

    def residual(self, line: dict) -> int:
        value = self.rpc.read("account.move.line", [line["id"]], ["amount_residual"])[0]["amount_residual"]
        return abs(int(value))

    def partial_total(self, ids: list[int]) -> tuple[int, int]:
        found = self.rpc.search_read("account.partial.reconcile",
                                     ["|", ["debit_move_id", "in", ids], ["credit_move_id", "in", ids]], ["amount"])
        return len(found), int(sum(x["amount"] for x in found))


def write_guard() -> Settings:
    settings = Settings.load()
    if not settings.test_ar_ap_write_db:
        pytest.skip("BLOCKED_APPROVAL: nhóm test ghi tắt. Điền ODOO_TEST_AR_AP_WRITE_DB (tên DB QA đã duyệt), "
                    "ODOO_TEST_AR_AP_QA_PARTNER, ODOO_TEST_AR_AP_QA_JOURNAL, ODOO_TEST_AR_AP_QA_COUNTER_ACCOUNT")
    current = OdooConfig.require_live().database
    if settings.test_ar_ap_write_db != current:
        pytest.skip(f"BLOCKED_APPROVAL: ODOO_TEST_AR_AP_WRITE_DB={settings.test_ar_ap_write_db!r} khác DB đang dùng {current!r}")
    for name in ("test_ar_ap_qa_partner", "test_ar_ap_qa_journal", "test_ar_ap_qa_counter_account"):
        if not getattr(settings, name):
            pytest.skip(f"BLOCKED_APPROVAL: thiếu cấu hình {name.upper().replace('TEST_', 'ODOO_TEST_', 1)}")
    return settings


async def click_reconcile(ui: AsyncOdooUI) -> None:
    await reconcile_button(ui).click()
    await ui.page.wait_for_timeout(1000)
    confirm = ui.page.locator(DIALOG).locator("button.btn-primary").first
    if await confirm.count():
        await confirm.click()
    await ui.page.wait_for_timeout(1500)
    await settle(ui)


async def run_write_case(ui, master, rpc, guide, key: str, mode_key: str, debits: list[int], credits: list[int],
                         apply: int | None = None):
    """Tạo dòng QA, chọn chúng trên màn hình, đối soát; trả về (fixture, dòng Nợ, dòng Có)."""
    write_guard()
    mode = mode_data(master, mode_key)
    fixture = QaFixture(rpc, mode, key)
    await guide.step(ui, "Tạo dữ liệu QA", "Tạo và vào sổ các bút toán QA14715 của đối tượng QA qua XML-RPC.")
    made_debits, made_credits = fixture.build(debits, credits)
    await start(ui, guide, MODE_AP if mode_key == "payable" else None, mode.code)
    await guide.step(ui, FILTER_STEP, "Chọn đối tượng QA; đợi danh sách tải lại.")
    assert await choose_partner(ui, fixture.partner_name), \
        f"BLOCKED_DATA: đối tượng QA {fixture.partner_name} không có trong bộ lọc Đối tác (L01)"
    await settle(ui)
    await guide.step(ui, SELECT_STEP, "Tick các dòng QA vừa tạo (nhận dòng theo số bút toán và số tiền).")
    for line in made_debits:
        await tick(ui, "debit", line["entry"], line["amount"])
    for line in made_credits:
        await tick(ui, "credit", line["entry"], line["amount"])
    if apply is not None:
        single = side_rows(ui, "credit" if len(made_credits) == 1 else "debit").locator("input.text-end").first
        await single.fill(str(apply))
        await single.press("Tab")
        await ui.page.wait_for_timeout(1000)
    await guide.step(ui, "Bấm Đối soát và đối chiếu", "Bấm Đối soát; đọc lại số còn lại và partial qua XML-RPC.")
    await click_reconcile(ui)
    return fixture, made_debits, made_credits


def check_after(checks: Checks, fixture: QaFixture, debits, credits, left_debits, left_credits, partials) -> None:
    for line, left in zip(debits, left_debits):
        checks.equal(f"Còn lại dòng Nợ {line['label']}", left, fixture.residual(line))
    for line, left in zip(credits, left_credits):
        checks.equal(f"Còn lại dòng Có {line['label']}", left, fixture.residual(line))
    count, _ = fixture.partial_total([x["id"] for x in debits + credits])
    checks.equal("Số partial tạo ra", partials, count)


@pytest.mark.case("AR-37")
async def test_write_one_one(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_write_one_one"]
    checks = Checks("AR-37")
    fixture, debits, credits = await run_write_case(ui, master, rpc, guide, "write_ar_11", data["mode"],
                                                    data["debits"], data["credits"])
    check_after(checks, fixture, debits, credits, data["left_debits"], data["left_credits"], data["partials"])
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-38")
async def test_write_partial(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_write_partial"]
    checks = Checks("AR-38")
    fixture, debits, credits = await run_write_case(ui, master, rpc, guide, "write_partial", data["mode"],
                                                    data["debits"], data["credits"], data["apply"])
    check_after(checks, fixture, debits, credits, data["left_debits"], data["left_credits"], data["partials"])
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-39")
async def test_write_one_many(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_write_one_many"]
    checks = Checks("AR-39")
    fixture, debits, credits = await run_write_case(ui, master, rpc, guide, "write_ar_1n", data["mode"],
                                                    data["debits"], data["credits"])
    check_after(checks, fixture, debits, credits, data["left_debits"], data["left_credits"], data["partials"])
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-40")
async def test_write_many_one(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_write_many_one"]
    checks = Checks("AR-40")
    fixture, debits, credits = await run_write_case(ui, master, rpc, guide, "write_ar_n1", data["mode"],
                                                    data["debits"], data["credits"])
    check_after(checks, fixture, debits, credits, data["left_debits"], data["left_credits"], data["partials"])
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-41")
async def test_write_repeat(ui, master, rpc, guide) -> None:
    data = CASE_DATA["test_write_repeat"]
    checks = Checks("AR-41")
    write_guard()
    mode = mode_data(master, data["mode"])
    fixture = QaFixture(rpc, mode, "write_repeat")
    await guide.step(ui, "Tạo dữ liệu QA", "Tạo và vào sổ các bút toán QA14715 của đối tượng QA qua XML-RPC.")
    debits, credits = fixture.build(data["debits"], data["credits"])
    await start(ui, guide)
    await guide.step(ui, FILTER_STEP, "Chọn đối tượng QA; đợi danh sách tải lại.")
    assert await choose_partner(ui, fixture.partner_name), "BLOCKED_DATA: đối tượng QA không có trong bộ lọc Đối tác (L01)"
    await settle(ui)
    remaining = data["debits"][0]
    for credit in credits:
        await guide.step(ui, SELECT_STEP, "Tick dòng Nợ và một dòng Có, rồi Đối soát (lặp cho từng dòng Có).")
        await tick(ui, "debit", debits[0]["entry"], remaining)
        await tick(ui, "credit", credit["entry"], credit["amount"])
        await click_reconcile(ui)
        remaining -= credit["amount"]
        checks.equal(f"Còn lại dòng Nợ sau khi trừ {credit['amount']}", remaining, fixture.residual(debits[0]))
    count, total = fixture.partial_total([debits[0]["id"]])
    checks.equal("Số partial trên dòng Nợ", 3, count)
    checks.equal("Tổng partial trên dòng Nợ", data["debits"][0], total)
    await look(ui, guide)
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-42")
async def test_write_payable(ui, master, rpc, guide) -> None:
    checks = Checks("AR-42")
    mode_key = CASE_DATA["test_write_payable"]["mode"]
    for key, debits, credits, left_debits, left_credits, partials in (
            ("write_ap_11", [500000], [500000], [0], [0], 1),
            ("write_ap_1n", [1000000], [400000, 800000], [0], [0, 200000], 2),
            ("write_ap_n1", [300000, 800000], [700000], [0, 400000], [0], 2)):
        fixture, made_debits, made_credits = await run_write_case(ui, master, rpc, guide, key, mode_key,
                                                                  debits, credits)
        check_after(checks, fixture, made_debits, made_credits, left_debits, left_credits, partials)
    await look(ui, guide)
    assert not checks.errors, checks.report()


def reconcile_call(rpc: OdooRPC, mode: str, debits: list[tuple[int, int]], credits: list[tuple[int, int]]):
    payload = {"mode": mode, "debit_lines": [{"id": i, "amount": a} for i, a in debits],
               "credit_lines": [{"id": i, "amount": a} for i, a in credits]}
    return rpc.call(WRITE_MODEL, "reconcile", [], payload=payload)


@pytest.mark.case("AR-43")
async def test_server_rules(ui, master, rpc, guide) -> None:
    write_guard()
    checks = Checks("AR-43")
    mode = mode_data(master, CASE_DATA["test_server_rules"]["mode"])
    fixture = QaFixture(rpc, mode, "server_rules")
    await guide.step(ui, "Tạo dữ liệu QA", "Tạo các dòng QA14715 hợp lệ và không hợp lệ qua XML-RPC.")
    d1, d2 = fixture.post("debit", 1000000, 1, 5), fixture.post("debit", 1000000, 2, 4)
    c1, c2 = fixture.post("credit", 1000000, 1, 3), fixture.post("credit", 1000000, 2, 2)
    other_account = next(a for a in rpc.search_read("account.account", [["code", "=like", "13110100_"],
                                                                     ["company_id", "=", mode.company_id]], ["id"])
                         if a["id"] != mode.account_id)
    elsewhere = fixture.post("credit", 1000000, 3, 2, account_id=other_account["id"])
    draft = fixture.post("credit", 1000000, 4, 2, posted=False)
    bad = {
        "vượt số còn lại": ([(d1["id"], 2000000)], [(c1["id"], 2000000)]),
        "tổng bằng 0": ([(d1["id"], 0)], [(c1["id"], 0)]),
        "tổng hai bên lệch": ([(d1["id"], 1000000)], [(c1["id"], 600000)]),
        "n–n": ([(d1["id"], 500000), (d2["id"], 500000)], [(c1["id"], 500000), (c2["id"], 500000)]),
        "thiếu bên Có": ([(d1["id"], 1000000)], []),
        "khác tài khoản": ([(d1["id"], 1000000)], [(elsewhere["id"], 1000000)]),
        "chưa vào sổ": ([(d1["id"], 1000000)], [(draft["id"], 1000000)]),
        "id không tồn tại": ([(d1["id"], 1000000)], [(2147480000, 1000000)]),
    }
    await guide.step(ui, "Gọi reconcile với từng payload sai", "Mỗi payload gọi riêng; kỳ vọng server từ chối.")
    for name, (debit_part, credit_part) in bad.items():
        try:
            reconcile_call(rpc, "ar", debit_part, credit_part)
        except xmlrpc.client.Fault:
            continue
        checks.errors.append(f"Payload '{name}': server chấp nhận")
    await guide.step(ui, "Đối chiếu số dòng", "Đọc lại số còn lại của các dòng QA.")
    await look(ui, guide)
    for line in (d1, d2, c1, c2, elsewhere):
        checks.equal(f"Còn lại {line['label']}", 1000000, fixture.residual(line))
    assert not checks.errors, checks.report()


@pytest.mark.case("AR-44")
async def test_concurrency(ui, master, rpc, guide) -> None:
    write_guard()
    checks = Checks("AR-44")
    mode = mode_data(master, CASE_DATA["test_concurrency"]["mode"])
    fixture = QaFixture(rpc, mode, "concurrency")
    await guide.step(ui, "Tạo dữ liệu QA", "Tạo một dòng Nợ 1.000.000 và hai dòng Có 1.000.000 qua XML-RPC.")
    debit = fixture.post("debit", 1000000, 1, 4)
    first, second = fixture.post("credit", 1000000, 1, 3), fixture.post("credit", 1000000, 2, 2)
    await guide.step(ui, "Hai phiên cùng cấn trừ", "Hai phiên XML-RPC độc lập cùng cấn trừ dòng Nợ, chạy song song.")
    barrier = threading.Barrier(2)
    outcomes: dict[str, str] = {}

    def attempt(name: str, credit: dict) -> None:
        session = OdooRPC()
        barrier.wait()
        try:
            reconcile_call(session, "ar", [(debit["id"], 1000000)], [(credit["id"], 1000000)])
            outcomes[name] = "ok"
        except xmlrpc.client.Fault as fault:
            outcomes[name] = "từ chối: " + str(fault.faultString)[:80]

    workers = [threading.Thread(target=attempt, args=("A", first)), threading.Thread(target=attempt, args=("B", second))]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    await guide.step(ui, "Đối chiếu số dư", "Đọc lại số còn lại và tổng partial của dòng Nợ.")
    await look(ui, guide)
    note(f"Kết quả hai phiên: {outcomes}")
    count, total = fixture.partial_total([debit["id"]])
    checks.that(total <= 1000000, f"Tổng partial trên dòng Nợ {total} vượt số dư 1.000.000")
    checks.that(fixture.residual(debit) >= 0, "Dòng Nợ bị cấn trừ vượt số dư")
    checks.equal("Số phiên được chấp nhận", 1, list(outcomes.values()).count("ok"))
    assert not checks.errors, checks.report()
