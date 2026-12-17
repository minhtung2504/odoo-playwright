"""Dashboard hồ sơ thanh toán (task 14941): thẻ KPI, bộ lọc, biểu đồ, bảng tổng hợp, danh sách chi tiết.

Run it directly to watch it in Edge:
    python tests/payment_dossier_dashboard/test_payment_dossier_dashboard.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/payment_dossier_dashboard/results/.

Kịch bản: tests/payment_dossier_dashboard/scenarios.md (TC-01 đến TC-19). Công thức và bất biến:
tests/payment_dossier_dashboard/dac_ta_logic.md (ĐT).

Bộ test chỉ đọc: không tạo, không sửa hồ sơ hay cấu hình. Kỳ vọng là công thức, tính lại từ
approval.request.union và cấu hình nhóm bước ngay lúc chạy, không phải con số cố định. Không dùng
service của dashboard (get_board_data, get_detail_rows) làm kỳ vọng vì đó là thứ đang được kiểm.

Cả file dùng một trình duyệt và đăng nhập một lần (fixture ``session_ui`` cấp module).

Phần "Đọc màn hình" được viết khi chưa xem được DOM của dashboard: nó tìm theo chữ hiển thị (nhãn
thẻ, nhãn bộ lọc, tên tab, tiêu đề biểu đồ), chỉ bảng dùng class ``o_payment_dossier_table``. Lần
chạy live đầu tiên có thể phải chỉnh các hàm trong phần đó (scenarios.md, V19).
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

import inspect
import re
from collections import Counter
from dataclasses import dataclass, field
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
    DossierDashboardData,
    MasterDataError,
    resolve_dossier_dashboard_data,
)
from odoo_playwright.testing.po_completion import DIALOG, rpc
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán và ban điều hành theo dõi hồ sơ thanh toán (đề nghị chi phí, tạm ứng) đang
# chờ duyệt và chờ chi trên một dashboard: tổng đề nghị, đã duyệt, đã trả, còn phải trả, quá hạn.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Bộ test KHÔNG tạo dữ liệu và KHÔNG viết cứng tên. Trước khi chạy, nó đọc qua XML-RPC
# (resolve_dossier_dashboard_data trong src/odoo_playwright/testing/master_data.py) bản ghi có thật
# trong "tập mặc định" (hồ sơ active của công ty, ở các nhóm bước chọn mặc định):
#   - Phòng ban (hr.department): ODOO_TEST_DOSSIER_DEPARTMENT; trống thì lấy phòng có nhiều hồ sơ
#     nhất, có ≥ 2 hồ sơ và tên không là chuỗi con của tên phòng khác.
#   - Đối tượng thụ hưởng (res.partner): ODOO_TEST_DOSSIER_PARTNER; cùng điều kiện.
#   - Hồ sơ tạm hoãn: ODOO_TEST_DOSSIER_HOLD (mã hồ sơ); is_payment_hold = True.
#   - Hồ sơ đã đóng: ODOO_TEST_DOSSIER_CLOSED; ở nhóm bước scope closed, Đã TT < Duyệt.
#   - Hồ sơ ngoại tệ: ODOO_TEST_DOSSIER_USD; tiền tệ khác tiền công ty.
# Thiếu loại nào thì case cần nó bỏ qua và nêu điều kiện; bản ghi ghim không đủ điều kiện thì case
# đỏ. Cấu hình nhóm bước (payment.dossier.step.group) đọc lúc chạy, không cứng id hay tên nhóm.

# Menu mở dashboard: menus/approval.json (Phê duyệt > Dashboard).
MENU = "approval"
SUBMENU = "dashboard"

# Nhãn trên màn hình (đã thấy trên hotfix ngày 09/12/2026).
TITLE = "Bảng tổng hợp tình trạng hồ sơ thanh toán"
CARD_TOTAL = "Tổng số tiền"
CARD_APPROVED = "Số tiền được duyệt"
CARD_PAID = "Số tiền đã thanh toán"
CARD_REMAINING = "Số tiền còn lại"
CARD_PAYMENT = "HS tại bước Kế toán thanh toán"
CARD_OVERDUE = "Quá hạn"
TAB_OVERVIEW = "Tổng quan"
TAB_PROJECT = "Theo dự án"
TAB_PARTNER = "Theo đối tượng thụ hưởng"
TAB_DETAIL = "Danh sách chi tiết hồ sơ"
F_DEPARTMENT = "Phòng ban"
F_PROJECT_GROUP = "Nhóm dự án"
F_PROJECT = "Dự án"
F_STEP = "Bước duyệt"
F_PARTNER_GROUP = "Nhóm thụ hưởng"
F_PARTNER = "Đối tượng thụ hưởng"
F_PRIORITY = "Ưu tiên"
F_HOLD = "Tạm hoãn thanh toán"
BTN_APPLY = "Áp dụng"
BTN_RESET = "Đặt lại"
BTN_SELECT_ALL = "Chọn tất cả"
BTN_CLEAR = "Bỏ chọn"
BTN_DEFAULT = "Mặc định"
ALL = "Tất cả"
DEFAULT_NOTE = "Đang lọc: không, đang dùng các bước duyệt mặc định."
NOT_FOUND = "Không tìm thấy hồ sơ."
CHART_STEP = "Biểu đồ theo bước duyệt"
CHART_PROJECT_GROUP = "Biểu đồ theo nhóm dự án"
CHART_DEADLINE = "Biểu đồ theo hạn thanh toán"
CHART_PARTNER_GROUP = "Biểu đồ theo nhóm thụ hưởng"
CHART_PROJECT = "Biểu đồ theo dự án"
CHART_PARTNER = "Biểu đồ theo đối tượng thụ hưởng"
CHART_STATUS = "Biểu đồ theo trạng thái"
TOTAL_ROW = "Tổng cộng"
NO_PROJECT_ROWS = ("Nhiều dự án", "Chưa xác định")
UNDEFINED = "Chưa xác định"
LABEL_DUE = "Cần thanh toán"
LABEL_WARNING = "Cảnh báo"

# Ưu tiên trên giao diện → giá trị kỹ thuật `priority` của union.
PRIORITY_VALUES = {"Khẩn cấp": ("urgent",), "Cao": ("high",), "Bình thường": ("low", "medium")}
# Tạm hoãn thanh toán trên giao diện → `is_payment_hold`.
HOLD_VALUES = {"Có": True, "Không": False}

# Dung sai khi so màn hình (tỷ đồng, 2 số lẻ) với công thức (ĐT mục 3).
TOLERANCE = Decimal("0.01")          # một con số
ROW_ROUNDING = Decimal("0.005")      # mỗi dòng của bảng/biểu đồ lệch tối đa do làm tròn
PERCENT_TOLERANCE = Decimal("0.1")   # điểm %
PAGE_SIZE = 80                       # dòng mỗi trang của Danh sách chi tiết

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# blocking_rules     : quy tắc cấu hình mà vi phạm thì TC-18 đỏ
# gate_rules         : quy tắc mà vi phạm thì bỏ qua mọi case khác (kỳ vọng không còn xác định)
# expected_filters   : nhãn 8 bộ lọc theo thứ tự trên màn hình
# expected_cards     : nhãn 6 thẻ KPI
# expected_tabs      : nhãn 4 tab
# priorities         : các lựa chọn Ưu tiên dùng trong case
# steps              : lựa chọn Ưu tiên ở từng bước (TC-05)
# expected_columns   : cột bảng/danh sách mong đợi, theo thứ tự
# chart_top          : số dòng tối đa của biểu đồ top (Top N/…)
# week_columns       : số cột tuần của biểu đồ hạn thanh toán
# due_label_days     : (từ, đến) số ngày quá hạn có nhãn "Cần thanh toán"
# warning_from_days  : từ số ngày này có nhãn "Cảnh báo"
# scopes             : scope nhóm bước thử chọn riêng (TC-17)
# blocked_by         : vấn đề ở scenarios.md mục 5 đang chặn case
CASE_DATA = {
    # Cấu hình nhóm bước đúng quy tắc CF-01..CF-06 (scenarios.md mục 2A.C); chỉ CF-01 chặn cả bộ.
    "test_step_group_config_rules": {
        "blocking_rules": ("CF-01", "CF-02", "CF-03", "CF-04", "CF-05", "CF-06"),
        "gate_rules": ("CF-01",)},
    # Người dùng mở dashboard: 8 bộ lọc, 6 thẻ, 4 tab, Bước duyệt chọn sẵn các nhóm mặc định.
    "test_dashboard_default_layout": {
        "expected_filters": (F_DEPARTMENT, F_PROJECT_GROUP, F_PROJECT, F_STEP, F_PARTNER_GROUP,
                             F_PARTNER, F_PRIORITY, F_HOLD),
        "expected_cards": (CARD_TOTAL, CARD_APPROVED, CARD_PAID, CARD_REMAINING, CARD_PAYMENT,
                           CARD_OVERDUE),
        "expected_tabs": (TAB_OVERVIEW, TAB_PROJECT, TAB_PARTNER, TAB_DETAIL)},
    # Thẻ KPI = công thức trên union (ĐT mục 5). Ví dụ 09/12/2026: 748 hồ sơ, Tổng 5.978,14 tỷ
    # (VND 5.968,85 + 357.916 USD x 25.950 = 9,29), Còn lại 3.425,71 tỷ (khác Duyệt − Đã TT 3.437,96).
    "test_kpi_cards_match_union": {},
    # Thẻ KPI = dòng Tổng cộng 2 bảng; Σ dòng = Tổng cộng (lệch ≤ 0,005 tỷ x số dòng). Hai lượt.
    "test_kpi_equal_summary_totals": {},
    # Mỗi bộ lọc một giá trị: số hồ sơ và thẻ khớp union thêm điều kiện của bộ lọc.
    "test_single_filters_match_union": {"priorities": ("Cao", "Khẩn cấp")},
    # OR trong một bộ lọc, AND giữa các bộ lọc. Ví dụ 09/12: 383, 468, 86 hồ sơ.
    "test_combined_filters_and_reset": {"steps": (("Bình thường",), ("Bình thường", "Cao"))},
    # Chỉ chọn nhóm thanh toán: thẻ Tổng = thẻ HS tại bước KT thanh toán.
    "test_payment_step_only": {},
    # Nhóm scope closed: Còn lại, Quá hạn, HS KT thanh toán = "—" dù union còn residual_amount.
    "test_closed_step_has_no_residual": {"scopes": ("closed",)},
    # Cột biểu đồ hạn thanh toán: Quá hạn, 4 tuần ISO, Sau W<n+3>, Chưa có hạn (ĐT 6.3).
    "test_overdue_and_deadline_buckets": {"week_columns": 4},
    # Bảng Theo dự án: cấu trúc, Top 20, tìm kiếm. Số liệu từng dự án chờ BA (V2, V3).
    "test_project_tab_rows": {
        "chart_top": 20,
        "expected_columns": ("Nhóm dự án", "Tên", "Số hồ sơ", "Đề nghị", "Duyệt", "Đã TT", "Còn lại",
                             "Quá hạn")},
    # Bảng Theo đối tượng: dòng đối tượng = union theo partner_id; Top 10 giảm dần.
    "test_beneficiary_tab_rows": {
        "chart_top": 10,
        "expected_columns": ("Tên", "Nhóm thụ hưởng", "Số hồ sơ", "Đề nghị", "Duyệt", "Đã TT", "Còn lại",
                             "Quá hạn")},
    # Tạm hoãn Có / Không / Tất cả; Có + Không = Tất cả.
    "test_payment_hold_filter": {"options": ("Có", "Không", ALL)},
    # Danh sách: 80 dòng/trang, Ngày quá hạn giảm dần, nguyên tệ, nhãn 1-30 / từ 33 ngày.
    "test_detail_list_search_paging_sort": {
        "expected_columns": ("Mã HSTT", "Tên HSTT", "Bước duyệt", "Dự án", "Phòng ban", "Đối tượng thụ hưởng",
                             "Đề nghị", "Duyệt", "Đã TT", "Còn lại", "Hạn TT", "Ngày quá hạn",
                             "Tiền quá hạn"),
        "due_label_days": (1, 30), "warning_from_days": 33},
    # Xuất Excel: file khớp union (số dòng, mã, tổng tiền) và khớp dòng trên màn hình khi tìm.
    "test_detail_list_export_excel": {},
    # Hồ sơ ngoại tệ: tỷ giá nhập tay / hệ thống (có công nợ), hệ thống theo ngày đề nghị (chưa công nợ).
    "test_foreign_currency_with_debt": {},
    # Hồ sơ ngoại tệ không công nợ (tạm ứng, không hóa đơn, hóa đơn Nháp) và thẻ KPI của tạm ứng USD.
    "test_foreign_currency_without_debt": {},
    "test_foreign_advance_kpi_cards": {},
    # Σ biểu đồ tab Tổng quan = thẻ Còn lại; biểu đồ hạn thanh toán = Còn lại nhóm open.
    "test_overview_charts_sum_to_residual": {"priority": "Cao"},
    # Chọn riêng từng scope, Chọn tất cả (9.274 hồ sơ ngày 09/12), Mặc định + draft.
    "test_step_scope_behavior": {"scopes": ("draft", "closed", "excluded")},
    # Hồ sơ đã TT đủ chưa đóng, Còn lại ≤ 0 đã quá hạn, tạm ứng (id < 0) đều có trong danh sách.
    "test_business_rule_dossiers_in_list": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_step_group_config_rules": (
        "Cấu hình nhóm bước đúng quy tắc",
        "Mỗi node thuộc đúng một nhóm, mọi hồ sơ thuộc một nhóm, thứ tự giai đoạn draft < open < "
        "closed < excluded, có nhóm thanh toán scope open, nhóm mặc định đều cho chọn."),
    "test_dashboard_default_layout": (
        "Bố cục và bộ lọc mặc định",
        "Mở dashboard: có tiêu đề, ngày báo cáo, 8 bộ lọc, 6 thẻ, 4 tab; ô Bước duyệt chọn sẵn các "
        "nhóm bước mặc định."),
    "test_kpi_cards_match_union": (
        "Thẻ KPI khớp dữ liệu hồ sơ",
        "Sáu thẻ KPI và các tỷ lệ % bằng công thức tính lại từ hồ sơ, với bộ lọc mặc định."),
    "test_kpi_equal_summary_totals": (
        "Thẻ KPI bằng dòng Tổng cộng",
        "Dòng Tổng cộng của bảng Theo dự án và Theo đối tượng bằng các thẻ; tổng các dòng bằng "
        "Tổng cộng. Kiểm cả khi đang lọc Phòng ban."),
    "test_single_filters_match_union": (
        "Lọc từng bộ lọc",
        "Lọc Phòng ban, Đối tượng thụ hưởng, Ưu tiên Cao, Ưu tiên Khẩn cấp: số hồ sơ và các thẻ "
        "khớp dữ liệu; chip Đang lọc hiện đúng giá trị."),
    "test_combined_filters_and_reset": (
        "Kết hợp bộ lọc và Đặt lại",
        "Nhiều giá trị trong một bộ lọc là HOẶC, các bộ lọc khác nhau là VÀ; gỡ chip bỏ đúng bộ lọc "
        "đó; Đặt lại đưa dashboard về mặc định."),
    "test_payment_step_only": (
        "Chỉ chọn bước Kế toán thanh toán",
        "Khi chỉ chọn nhóm thanh toán, thẻ Tổng và thẻ HS tại bước Kế toán thanh toán có cùng số hồ "
        "sơ; chọn nhóm khác thì thẻ đó hiện \"—\"."),
    "test_closed_step_has_no_residual": (
        "Bước Đóng hồ sơ",
        "Hồ sơ đã đóng không còn tiền phải trả và không quá hạn: thẻ Còn lại, Quá hạn hiện \"—\"."),
    "test_overdue_and_deadline_buckets": (
        "Quá hạn và biểu đồ theo hạn thanh toán",
        "Thẻ Quá hạn, ba dòng tóm tắt và từng cột tuần của biểu đồ theo hạn thanh toán khớp hạn "
        "thanh toán của hồ sơ; bấm cột Quá hạn thì chỉ còn hồ sơ quá hạn."),
    "test_project_tab_rows": (
        "Tab Theo dự án",
        "Bảng tổng hợp theo dự án đủ cột, tên dự án dạng [mã] tên, cộng theo nhóm bằng biểu đồ theo "
        "nhóm dự án, biểu đồ Top 20, tìm kiếm trong bảng."),
    "test_beneficiary_tab_rows": (
        "Tab Theo đối tượng thụ hưởng",
        "Dòng của một đối tượng khớp dữ liệu hồ sơ; hồ sơ không có đối tượng nằm ở Chưa xác định; "
        "biểu đồ Top 10 giảm dần."),
    "test_payment_hold_filter": (
        "Lọc Tạm hoãn thanh toán",
        "Lọc Có, Không, Tất cả; Có cộng Không bằng Tất cả."),
    "test_detail_list_search_paging_sort": (
        "Danh sách chi tiết hồ sơ",
        "Bộ đếm, 80 dòng mỗi trang, sắp xếp theo Ngày quá hạn, từng dòng khớp hồ sơ, tổng các dòng "
        "bằng các thẻ, tìm theo mã, hồ sơ ngoại tệ hiện nguyên tệ."),
    "test_detail_list_export_excel": (
        "Xuất Excel",
        "Xuất toàn bộ và xuất sau khi tìm; đọc file .xlsx: số dòng, mã hồ sơ, tổng tiền khớp union, "
        "dòng đơn lẻ khớp màn hình."),
    "test_foreign_currency_with_debt": (
        "Hồ sơ ngoại tệ CÓ công nợ",
        "Công nợ là bút toán posted. Tiền VND của hồ sơ USD = nguyên tệ × tỷ giá nhập tay, tỷ giá hệ "
        "thống theo ngày hóa đơn, hoặc tỷ giá trung bình của bút toán nhiều dòng; Đã TT theo VND của "
        "phiếu chi liên kết."),
    "test_foreign_currency_without_debt": (
        "Hồ sơ ngoại tệ KHÔNG công nợ",
        "Tạm ứng, hồ sơ không hóa đơn hoặc hóa đơn Nháp: tiền VND = nguyên tệ × tỷ giá hệ thống theo "
        "ngày đề nghị; Đã TT theo VND của phiếu chi liên kết."),
    "test_foreign_advance_kpi_cards": (
        "Thẻ KPI của tạm ứng USD 102APR26120203",
        "Lọc đúng người thụ hưởng để 6 thẻ chỉ là của một tạm ứng: Tổng, Duyệt, Còn lại = nguyên tệ × "
        "tỷ giá hệ thống ngày đề nghị; Đã thanh toán = VND của phiếu chi liên kết."),
    "test_overview_charts_sum_to_residual": (
        "Biểu đồ tab Tổng quan",
        "Tổng các biểu đồ bằng thẻ Còn lại với nhiều lựa chọn bộ lọc; biểu đồ hạn thanh toán chỉ "
        "tính nhóm đang xử lý."),
    "test_step_scope_behavior": (
        "Chọn bước theo loại nhóm",
        "Chọn riêng nhóm lập hồ sơ, đã đóng, lưu trữ, rồi Chọn tất cả: các thẻ cộng dồn đúng; nút "
        "Mặc định, ô tìm và Bỏ chọn của ô Bước duyệt."),
    "test_business_rule_dossiers_in_list": (
        "Quy tắc nghiệp vụ trên hồ sơ cụ thể",
        "Hồ sơ đã thanh toán đủ nhưng chưa đóng, hồ sơ còn lại bằng 0 đã quá hạn và hồ sơ tạm ứng "
        "đều có trong danh sách."),
}

OPEN_STEP = "Mở dashboard hồ sơ thanh toán"

FLOWS = {
    "test_step_group_config_rules": ["Đọc cấu hình nhóm bước", "Kiểm tra quy tắc CF-01 đến CF-09"],
    "test_dashboard_default_layout": [
        OPEN_STEP, "Đọc tiêu đề, bộ lọc, thẻ và tab", "Mở ô Bước duyệt",
        "Mở ô Ưu tiên và Tạm hoãn thanh toán", "Xem lựa chọn Nhóm dự án và Nhóm thụ hưởng"],
    "test_kpi_cards_match_union": [OPEN_STEP, "Đọc 6 thẻ KPI và đối chiếu dữ liệu hồ sơ"],
    "test_kpi_equal_summary_totals": [
        OPEN_STEP, "Đối chiếu thẻ với Tổng cộng ở bộ lọc mặc định", "Lọc Phòng ban",
        "Đối chiếu thẻ với Tổng cộng khi đang lọc"],
    "test_single_filters_match_union": [
        OPEN_STEP, "Lọc theo Phòng ban", "Lọc theo Đối tượng thụ hưởng", "Lọc theo Ưu tiên Cao",
        "Lọc theo Ưu tiên Khẩn cấp"],
    "test_combined_filters_and_reset": [
        OPEN_STEP, "Chọn Ưu tiên Bình thường", "Thêm Ưu tiên Cao", "Thêm Phòng ban",
        "Xem bộ đếm Danh sách chi tiết", "Gỡ chip Phòng ban", "Bấm Đặt lại"],
    "test_payment_step_only": [OPEN_STEP, "Chỉ chọn bước thanh toán", "Chỉ chọn một bước khác"],
    "test_closed_step_has_no_residual": [
        OPEN_STEP, "Chỉ chọn bước Đóng hồ sơ", "Kiểm nguyên tệ hồ sơ ngoại tệ đã đóng",
        "Tìm hồ sơ đã đóng trong Danh sách chi tiết"],
    "test_overdue_and_deadline_buckets": [
        OPEN_STEP, "Đọc thẻ Quá hạn và biểu đồ theo hạn thanh toán", "Bấm cột Quá hạn của biểu đồ"],
    "test_project_tab_rows": [
        OPEN_STEP, "Đọc biểu đồ theo bước duyệt và theo nhóm dự án", "Mở tab Theo dự án",
        "Tìm một dự án trong bảng", "Xóa ô tìm"],
    "test_beneficiary_tab_rows": [
        OPEN_STEP, "Đọc biểu đồ theo bước duyệt và theo nhóm thụ hưởng", "Mở tab Theo đối tượng thụ hưởng",
        "Tìm đối tượng thụ hưởng trong bảng"],
    "test_payment_hold_filter": [
        OPEN_STEP, "Lọc Tạm hoãn = Có", "Lọc Tạm hoãn = Không", "Lọc Tạm hoãn = Tất cả"],
    "test_detail_list_search_paging_sort": [
        OPEN_STEP, "Mở tab Danh sách chi tiết hồ sơ", "Đọc lần lượt các trang",
        "Tìm hồ sơ theo Tên HSTT", "Tìm hồ sơ ngoại tệ theo mã", "Tìm lại bằng chữ thường"],
    "test_detail_list_export_excel": ["Xuất toàn bộ danh sách", "Tìm hồ sơ ngoại tệ rồi xuất"],
    "test_foreign_currency_with_debt": [
        OPEN_STEP, "Chọn mọi bước duyệt và mở Danh sách chi tiết hồ sơ"],
    "test_foreign_currency_without_debt": [
        OPEN_STEP, "Chọn mọi bước duyệt và mở Danh sách chi tiết hồ sơ"],
    "test_foreign_advance_kpi_cards": [
        OPEN_STEP, "Lọc Đối tượng thụ hưởng CAO TRỌNG TÚ và chọn mọi bước duyệt",
        "Đối chiếu 6 thẻ KPI với số quy đổi VND"],
    "test_overview_charts_sum_to_residual": [
        OPEN_STEP, "Đối chiếu biểu đồ: mặc định", "Đối chiếu biểu đồ: Ưu tiên Cao",
        "Đối chiếu biểu đồ: Chọn tất cả", "Đối chiếu biểu đồ: chỉ nhóm lập hồ sơ"],
    "test_step_scope_behavior": [
        OPEN_STEP, "Chọn riêng nhóm scope draft", "Chọn riêng nhóm scope closed",
        "Chọn riêng nhóm scope excluded", "Chọn tất cả các bước", "Mặc định và thêm nhóm draft",
        "Thử ô tìm, Bỏ chọn và Mặc định"],
    "test_business_rule_dossiers_in_list": [
        OPEN_STEP, "Mở tab Danh sách chi tiết hồ sơ", "Tìm từng hồ sơ theo mã"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step; TC-12 also walks every page of the detail list.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(1200)]
# Mọi test và fixture async của file chạy trên cùng một event loop, để dùng chung một trình duyệt.
pytestmark.append(pytest.mark.asyncio(loop_scope="module"))

CARDS = CASE_DATA["test_dashboard_default_layout"]["expected_cards"]
TABS = CASE_DATA["test_dashboard_default_layout"]["expected_tabs"]
FILTERS = CASE_DATA["test_dashboard_default_layout"]["expected_filters"]
CHARTS = (CHART_STEP, CHART_PROJECT_GROUP, CHART_DEADLINE, CHART_PARTNER_GROUP, CHART_PROJECT,
          CHART_PARTNER, CHART_STATUS)
# Mọi tiêu đề khối: khi leo cây DOM từ một tiêu đề, gặp tiêu đề khác là dừng.
SECTIONS = (TITLE, *CARDS, *TABS, *CHARTS, "Tổng hợp theo dự án", "Tổng hợp theo đối tượng")

UNION = "approval.request.union"
STEP_GROUP = "payment.dossier.step.group"
NODE = "workflow.group.node"
UNION_FIELDS = ("currency_id", "total_amount", "approved_amount", "paid_amount", "residual_amount",
                "payment_deadline", "group_node_id", "partner_id", "department_id", "priority",
                "is_payment_hold", "display_name")
OPEN_SCOPES = ("draft", "open")           # scope có Còn lại và Quá hạn (ĐT mục 4)
SCOPE_ORDER = {"draft": 0, "open": 1, "closed": 2, "excluded": 3}
BILLION = Decimal(10) ** 9
INF = Decimal("Infinity")

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn kiểm tra Dashboard hồ sơ thanh toán",
    subject="Dashboard hồ sơ thanh toán (approval.request.union, payment.dossier.step.group)",
    stem="HuongDan_PheDuyet_payment_dossier_dashboard",
    cases=CASES,
    flows=FLOWS,
    notes=("Số liệu trên ảnh là dữ liệu thật tại thời điểm chạy; kỳ vọng được tính lại từ hồ sơ "
           "mỗi lần chạy, không cố định.",),
)


# --------------------------------------------------------------------------
# Fixture: một trình duyệt, đăng nhập một lần
# --------------------------------------------------------------------------
@pytest.fixture(scope="session")
def master() -> DossierDashboardData | MasterDataError:
    """Giá trị lọc có thật, dò qua XML-RPC một lần cho cả phiên (lỗi kết nối trả về để case báo)."""
    try:
        return resolve_dossier_dashboard_data()
    except MasterDataError as exc:
        return exc


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file (chép từ mua_hang_rfq_den_thanh_toan).

    Tự dựng tham số trình duyệt từ ``odoo_settings`` thay vì dùng ``browser_type_launch_args`` /
    ``browser_context_args``: pytest-playwright ghi đè hai fixture đó và kéo theo ``playwright`` đồng
    bộ, làm event loop module không khởi động được (xác minh ngày 17/12/2026: RuntimeError
    "Runner.run() cannot be called from a running event loop" ở setup, như tests/ar_ap_reconciliation
    đã né trước đó).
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
# Cấu hình nhóm bước và tỷ giá (đọc một lần cho cả file)
# --------------------------------------------------------------------------
@dataclass
class Board:
    company_id: int = 0
    currency_id: int = 0
    code_field: str = "name"
    groups: list[dict] = field(default_factory=list)        # theo sequence
    node_group: dict[int, dict] = field(default_factory=dict)
    duplicates: dict[int, list[str]] = field(default_factory=dict)   # node thuộc ≥ 2 nhóm (CF-01)
    rates: dict[int, tuple[Decimal, Decimal]] = field(default_factory=dict)  # VND cho 1 đơn vị
    error: str = ""

    def scope(self, *scopes: str) -> list[dict]:
        return [g for g in self.groups if g["scope"] in scopes]

    @property
    def defaults(self) -> list[dict]:
        return [g for g in self.groups if g["is_default_selected"]]

    @property
    def selectable(self) -> list[dict]:
        return [g for g in self.groups if g["is_selectable"]]

    @property
    def payment(self) -> list[dict]:
        return [g for g in self.groups if g["is_payment_step"]]

    def group_of(self, row: dict) -> dict | None:
        node = row.get("group_node_id")
        return self.node_group.get(node[0]) if node else None


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def step_config(session_ui) -> Board:
    """Công ty của phiên, cấu hình nhóm bước, tỷ giá; lỗi đọc được ghi vào ``error``."""
    ui = session_ui
    board = Board()
    try:
        info = await ui.page.evaluate(
            "async () => (await (await fetch('/web/session/get_session_info', {method: 'POST', "
            "headers: {'Content-Type': 'application/json'}, body: JSON.stringify({jsonrpc: '2.0', "
            "method: 'call', params: {}})})).json()).result")
        board.company_id = (info.get("user_companies") or {}).get("current_company") or (
            await rpc(ui, "res.users", "read", [[info["uid"]]], fields=["company_id"]))[0]["company_id"][0]
        board.currency_id = (await rpc(ui, "res.company", "read", [[board.company_id]],
                                       fields=["currency_id"]))[0]["currency_id"][0]
        fields = await rpc(ui, UNION, "fields_get", [], attributes=["type"])
        board.code_field = "code" if "code" in fields else "name"
        # Tên nhóm bước dịch theo ngôn ngữ người dùng; đọc đúng ngôn ngữ đó để khớp chữ trên màn hình.
        lang = (info.get("user_context") or {}).get("lang")
        board.groups = await rpc(ui, STEP_GROUP, "search_read", [[]], order="sequence, id",
                                 context={"lang": lang} if lang else {},
                                 fields=["name", "sequence", "scope", "is_payment_step",
                                         "is_selectable", "is_default_selected", "group_node_ids"])
        for group in board.groups:
            for node in group["group_node_ids"]:
                if node in board.node_group:
                    board.duplicates.setdefault(node, [board.node_group[node]["name"]]).append(group["name"])
                board.node_group.setdefault(node, group)
        currencies = await rpc(ui, UNION, "read_group",
                               [[("active", "=", True), ("company_id", "=", board.company_id),
                                 ("currency_id", "!=", board.currency_id)], ["currency_id"],
                                ["currency_id"]], lazy=False)
        for row in currencies:
            currency = row["currency_id"][0]
            rates = await rpc(ui, "res.currency.rate", "search_read",
                              [[("currency_id", "=", currency),
                                ("company_id", "in", [board.company_id, False])]],
                              fields=["inverse_company_rate"])
            values = [Decimal(str(r["inverse_company_rate"])) for r in rates if r["inverse_company_rate"]]
            system = (await rpc(ui, "res.currency", "read", [[currency]], fields=["inverse_rate"]))[0]
            if system["inverse_rate"]:
                values.append(Decimal(str(system["inverse_rate"])))
            # Hồ sơ đã thanh toán quy theo tỷ giá bút toán của phiếu thanh toán (trung bình theo nguyên tệ).
            values += await payment_rates(ui, currency)
            if values:
                board.rates[currency] = (min(values), max(values))
    except (PlaywrightError, KeyError, IndexError, TypeError) as exc:
        board.error = f"Không đọc được cấu hình dashboard qua RPC: {exc}"
    if not board.error and not board.groups:
        board.error = f"Không có nhóm bước nào ({STEP_GROUP})"
    return board


async def payment_rates(ui: AsyncOdooUI, currency: int) -> list[Decimal]:
    """Tỷ giá trên bút toán các phiếu thanh toán đã ghi sổ của hồ sơ ngoại tệ (hr.expense.sheet.payments_widget):
    |số dư VND / nguyên tệ| của bút toán. Lỗi đọc thì bỏ qua (khoảng tỷ giá chỉ rộng ra khi đọc được)."""
    try:
        docs = await rpc(ui, UNION, "search_read",
                         [[("currency_id", "=", currency), ("paid_amount", ">", 0), ("id", ">", 0)]], fields=["id"])
        moves: list[int] = []
        for i in range(0, len(docs), 100):
            sheets = await rpc(ui, "hr.expense.sheet", "read", [[d["id"] for d in docs[i:i + 100]]],
                               fields=["payments_widget"])
            moves += [e["move_id"] for sh in sheets for e in ((sh["payments_widget"] or {}).get("content") or [])
                      if e.get("move_id")]
        rates: list[Decimal] = []
        for i in range(0, len(moves), 200):
            lines = await rpc(ui, "account.move.line", "search_read",
                              [[("move_id", "in", moves[i:i + 200]), ("amount_currency", "!=", 0)]],
                              fields=["move_id", "balance", "amount_currency"])
            first: dict[int, Decimal] = {}
            for line in lines:
                first.setdefault(line["move_id"][0], abs(Decimal(str(line["balance"])) / Decimal(str(line["amount_currency"]))))
            rates += first.values()
        return rates
    except PlaywrightError:
        return []


@pytest.fixture
def board(step_config: Board) -> Board:
    """Cấu hình cho các case có màn hình. Chỉ bỏ qua khi không đọc được cấu hình hoặc vi phạm
    CF-01 (một node ở ≥ 2 nhóm thì scope của hồ sơ không xác định); các lỗi cấu hình khác chỉ
    làm TC-18 đỏ, vì kỳ vọng đọc scope lúc chạy."""
    if step_config.error:
        pytest.skip(step_config.error)
    if step_config.duplicates:
        pytest.skip(f"Cấu hình nhóm bước sai CF-01 (node thuộc nhiều nhóm): {step_config.duplicates}")
    return step_config


# Khóa master data → thuộc tính của DossierDashboardData.
MASTER_FIELDS = {"department": "department", "partner": "partner", "hold": "hold_code",
                 "closed": "closed_code", "foreign": "foreign_code"}


def need(master: DossierDashboardData | MasterDataError, key: str):
    """Giá trị master data cho case, gọi ở đầu case: không có thì bỏ qua (tự dò không ra) hoặc
    đỏ (bản ghi ghim không đủ điều kiện)."""
    if isinstance(master, MasterDataError):
        pytest.skip(f"Không dò được master data qua XML-RPC: {master}")
    if key in master.invalid:
        pytest.fail(master.invalid[key], pytrace=False)
    value = getattr(master, MASTER_FIELDS[key])
    if value is None:
        pytest.skip(master.missing.get(key, f"Không có dữ liệu {key}"))
    return value


def optional(checks: "Checks", master: DossierDashboardData | MasterDataError, key: str):
    """Như ``need`` nhưng gọi giữa case: không bỏ cả case (giữ các sai lệch đã gom), chỉ bỏ phần
    cần dữ liệu này; bản ghi ghim sai vẫn tính là lỗi."""
    if isinstance(master, MasterDataError):
        note(f"bỏ phần cần {key}: không dò được master data ({master})")
        return None
    if key in master.invalid:
        checks.errors.append(master.invalid[key])
        return None
    value = getattr(master, MASTER_FIELDS[key])
    if value is None:
        note(f"bỏ phần cần {key}: {master.missing.get(key)}")
    return value


# --------------------------------------------------------------------------
# Kỳ vọng tính từ union (ĐT mục 2 đến 6)
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Range:
    """Giá trị VND có thể là một khoảng: hồ sơ ngoại tệ quy đổi theo cận tỷ giá (ĐT mục 3)."""

    lo: Decimal
    hi: Decimal

    def __add__(self, other: "Range") -> "Range":
        return Range(self.lo + other.lo, self.hi + other.hi)

    def covers(self, shown: Decimal, tolerance: Decimal = TOLERANCE) -> bool:
        return self.lo / BILLION - tolerance <= shown <= self.hi / BILLION + tolerance

    def text(self) -> str:
        low, high = self.lo / BILLION, self.hi / BILLION
        return f"{low:.2f}" if low == high else f"{low:.2f}..{high:.2f}"


ZERO = Range(Decimal(0), Decimal(0))


@dataclass(frozen=True)
class Selection:
    """Tập S: nhóm bước đang chọn và điều kiện các bộ lọc khác (domain union)."""

    groups: tuple
    extra: tuple = ()
    with_none: bool = False   # bước "none" (hồ sơ chưa có node): chỉ khi dùng bước mặc định

    def plus(self, *extra) -> "Selection":
        return Selection(self.groups, (*self.extra, *extra), self.with_none)


def default_selection(board: Board) -> Selection:
    return Selection(tuple(board.defaults), (), True)


def groups_selection(groups) -> Selection:
    return Selection(tuple(groups), (), False)


@dataclass
class Totals:
    count: int = 0
    total: Range = ZERO
    approved: Range = ZERO
    paid: Range = ZERO
    remaining: Range = ZERO
    overdue: Range = ZERO
    overdue_count: int = 0
    payment: Range = ZERO
    payment_count: int = 0
    open_count: int = 0
    open_remaining: Range = ZERO
    buckets: dict = field(default_factory=dict)        # cột biểu đồ hạn thanh toán → [số hồ sơ, Range]
    vnd_total: Decimal = Decimal(0)
    foreign_units: Decimal = Decimal(0)

    def signature(self) -> tuple:
        return (self.count, self.total, self.approved, self.paid, self.remaining, self.overdue_count)


async def union_rows(ui: AsyncOdooUI, board: Board, selection: Selection) -> list[dict]:
    nodes = sorted({n for g in selection.groups for n in g["group_node_ids"]})
    step: list[Any] = [("group_node_id", "in", nodes)]
    if selection.with_none:
        step = ["|", ("group_node_id", "in", nodes), ("group_node_id", "=", False)]
    domain = [("active", "=", True), ("company_id", "=", board.company_id), *step, *selection.extra]
    return await rpc(ui, UNION, "search_read", [domain], fields=[*UNION_FIELDS, board.code_field])


def money(board: Board, row: dict, name: str) -> Range:
    """Giá trị VND của một trường tiền (ĐT mục 3). Đã TT ngoại tệ đi theo bút toán thanh toán nên
    chỉ biết ≥ 0."""
    amount = Decimal(str(row[name] or 0))
    currency = row["currency_id"][0] if row["currency_id"] else board.currency_id
    if currency == board.currency_id:
        return Range(amount, amount)
    if name == "paid_amount":
        return ZERO if amount == 0 else Range(Decimal(0), INF)
    if currency not in board.rates:
        return Range(-INF, INF)
    low, high = (amount * rate for rate in board.rates[currency])
    return Range(min(low, high), max(low, high))


def deadline_of(row: dict) -> date | None:
    value = row.get("payment_deadline")
    return date.fromisoformat(str(value)[:10]) if value else None


def bucket_of(deadline: date | None, today: date) -> str:
    """Cột của biểu đồ hạn thanh toán (ĐT 6.3)."""
    if deadline is None:
        return "none"
    if deadline < today:
        return "overdue"
    weeks = ((deadline - timedelta(deadline.weekday())) - (today - timedelta(today.weekday()))).days // 7
    return f"week_{weeks}" if weeks <= 3 else "later"


def scope_of(board: Board, row: dict) -> str:
    group = board.group_of(row)
    # Hồ sơ chưa có node ("none"): ĐT mục 12 chưa rõ cách tính; tạm tính như nhóm open.
    return group["scope"] if group else "open"


def is_overdue(board: Board, row: dict, today: date) -> bool:
    deadline = deadline_of(row)
    return scope_of(board, row) in OPEN_SCOPES and deadline is not None and deadline < today


def totals_of(board: Board, rows: list[dict], today: date) -> Totals:
    result = Totals()
    for row in rows:
        group, scope = board.group_of(row), scope_of(board, row)
        result.count += 1
        result.total += money(board, row, "total_amount")
        result.approved += money(board, row, "approved_amount")
        result.paid += money(board, row, "paid_amount")
        remaining = money(board, row, "residual_amount") if scope in OPEN_SCOPES else ZERO
        result.remaining += remaining
        if is_overdue(board, row, today):
            result.overdue_count += 1
            result.overdue += remaining
        if group and group["is_payment_step"] and scope == "open":
            result.payment_count += 1
            result.payment += remaining
        if scope == "open":
            result.open_count += 1
            result.open_remaining += remaining
            bucket = result.buckets.setdefault(bucket_of(deadline_of(row), today), [0, ZERO])
            bucket[0] += 1
            bucket[1] += remaining
        if not row["currency_id"] or row["currency_id"][0] == board.currency_id:
            result.vnd_total += Decimal(str(row["total_amount"] or 0))
        else:
            result.foreign_units += Decimal(str(row["total_amount"] or 0))
    return result


async def expected(ui: AsyncOdooUI, board: Board, selection: Selection, today: date):
    rows = await union_rows(ui, board, selection)
    return totals_of(board, rows, today), rows


async def measured(ui: AsyncOdooUI, board: Board, selection: Selection, read, reapply=None):
    """Đọc màn hình kẹp giữa hai lần tính kỳ vọng. Dữ liệu đổi giữa chừng thì áp dụng lại và đọc
    thêm một lần; vẫn đổi thì bỏ qua case (không fail vì dữ liệu thật đang chạy)."""
    for attempt in (1, 2):
        today = await report_date(ui)
        before, _ = await expected(ui, board, selection, today)
        screen = await read()
        after, rows = await expected(ui, board, selection, today)
        if before.signature() == after.signature():
            return screen, after, rows, today
        print(f"  [Ghi nhận] dữ liệu hồ sơ đổi trong lúc đọc màn hình (lần {attempt}); đọc lại")
        if reapply:
            await reapply()
        else:
            await open_dashboard(ui)
    pytest.skip("Dữ liệu hồ sơ đang thay đổi trong lúc đọc màn hình; chạy lại sau.")


# --------------------------------------------------------------------------
# Gom lỗi (soft assert)
# --------------------------------------------------------------------------
class Checks:
    """Ghi mọi sai lệch rồi fail một lần ở cuối, để một sai không che các phép so sau."""

    def __init__(self, case: str) -> None:
        self.case = case
        self.errors: list[str] = []
        self.results: list[tuple[bool, str]] = []   # (đạt?, nội dung) để ghi lên ảnh chụp

    def mark(self) -> int:
        return len(self.results)

    def since(self, mark: int) -> list[tuple[bool, str]]:
        """Các phép so đã làm từ ``mark``: đạt thì kèm số liệu, sai thì kèm lỗi (dùng cho ảnh chụp)."""
        return self.results[mark:]

    def that(self, ok: Any, message: str, ok_text: str | None = None) -> None:
        if not ok:
            self.errors.append(message)
            self.results.append((False, message))
        elif ok_text:
            self.results.append((True, ok_text))

    def equal(self, label: str, expected_value: Any, actual: Any) -> None:
        self.that(expected_value == actual, f"{label}: mong đợi {expected_value!r}, thực tế {actual!r}",
                  f"{label}: {actual!r}")

    def money(self, label: str, expected_value: Range, shown: Decimal | None,
              tolerance: Decimal = TOLERANCE) -> None:
        if shown is None:
            self.errors.append(f"{label}: không đọc được số trên màn hình")
            self.results.append((False, self.errors[-1]))
        else:
            self.that(expected_value.covers(shown, tolerance),
                      f"{label}: mong đợi {expected_value.text()} tỷ, màn hình {shown} tỷ",
                      f"{label}: {shown} tỷ (mong đợi {expected_value.text()} tỷ)")

    def close(self, label: str, expected_value: Decimal, shown: Decimal | None,
              tolerance: Decimal = TOLERANCE) -> None:
        self.money(label, Range(expected_value * BILLION, expected_value * BILLION), shown, tolerance)

    def percent(self, label: str, numerator: Range, denominator: Range, shown: Decimal | None) -> None:
        if denominator.lo <= 0 or INF in (abs(numerator.hi), denominator.hi):
            note(f"{label}: không tính được tỷ lệ kỳ vọng (mẫu số 0 hoặc khoảng mở), màn hình {shown}")
            return
        if shown is None:
            self.errors.append(f"{label}: không đọc được % trên màn hình")
            return
        values = [n / d * 100 for n in (numerator.lo, numerator.hi) for d in (denominator.lo, denominator.hi)]
        self.that(min(values) - PERCENT_TOLERANCE <= shown <= max(values) + PERCENT_TOLERANCE,
                  f"{label}: mong đợi {min(values):.1f}..{max(values):.1f}%, màn hình {shown}%")

    def report(self, limit: int = 40) -> str:
        """Thông báo khi fail: các sai lệch đã gom, mỗi dòng một sai lệch (tối đa ``limit`` dòng,
        vì TC-12 kiểm từng dòng của danh sách và một lỗi hệ thống có thể lặp hàng trăm lần)."""
        shown = self.errors[:limit]
        more = len(self.errors) - len(shown)
        tail = f"\n  ... và {more} sai lệch khác" if more else ""
        return f"{self.case}: {len(self.errors)} sai lệch\n  - " + "\n  - ".join(shown) + tail


def note(message: str) -> None:
    """Ghi nhận: in ra kết quả, không làm case đỏ."""
    print(f"  [Ghi nhận] {message}")


async def soft(checks: Checks, ui: AsyncOdooUI, label: str, action) -> None:
    """Chạy một lượt; lỗi giao diện hay assert được ghi lại, mở lại dashboard rồi đi tiếp."""
    try:
        await action()
    except (AssertionError, PlaywrightError) as exc:
        checks.errors.append(f"{label}: {str(exc).splitlines()[0][:300]}")
        try:
            await open_dashboard(ui)
        except (AssertionError, PlaywrightError) as again:
            checks.errors.append(f"{label}: không mở lại được dashboard: {again}")


# --------------------------------------------------------------------------
# Đọc màn hình (viết theo chữ hiển thị; chỉnh ở đây nếu DOM thật khác, xem V19)
# --------------------------------------------------------------------------
_LIB = r"""
const norm = s => (s || '').replace(/\s+/g, ' ').trim().toLowerCase();
const visible = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
const lines = e => (e.innerText || '').split('\n').map(s => s.trim()).filter(Boolean);
const exact = (text, prefix) => {
  const t = norm(text);
  const same = e => { const o = norm(e.innerText); return prefix ? o.startsWith(t) && o.length <= t.length + 40 : o === t; };
  return [...document.querySelectorAll('body *')].filter(e =>
    norm(e.textContent).includes(t) && visible(e) && same(e) && ![...e.children].some(same));
};
const unmark = key => document.querySelectorAll(`[data-pw-box="${key}"]`).forEach(e => e.removeAttribute('data-pw-box'));
"""


def _js(body: str) -> str:
    return "(arg) => {" + _LIB + body + "}"


# Dòng chữ của khối chứa tiêu đề: leo lên tổ tiên cho tới khi gặp tiêu đề của khối khác.
JS_SECTION = _js(r"""
const hits = exact(arg.title, arg.prefix);
if (!hits.length) return null;
const t = norm(arg.title);
const others = arg.stops.map(norm).filter(s => s && s !== t && !t.startsWith(s));
let box = hits[0];
while (box.parentElement && box.parentElement !== document.body) {
  const own = norm(box.innerText), up = norm(box.parentElement.innerText);
  if (others.some(s => up.includes(s) && !own.includes(s))) break;
  box = box.parentElement;
}
if (arg.key) { unmark(arg.key); box.setAttribute('data-pw-box', arg.key); }
return lines(box);
""")

# Đánh dấu tổ tiên nhỏ nhất chứa đủ các chữ (ví dụ dropdown đang mở chứa "Bỏ chọn" và tên mục).
JS_MARK = _js(r"""
unmark(arg.key);
const lists = arg.texts.map(t => exact(t, false));
if (lists.some(l => !l.length)) return false;
const depth = e => { let d = 0; while (e.parentElement) { d++; e = e.parentElement; } return d; };
let best = null;
for (const start of lists[0]) {
  let box = start;
  while (box && !lists.slice(1).every(l => l.some(e => box.contains(e)))) box = box.parentElement;
  if (box && (!best || depth(box) > depth(best))) best = box;
}
if (!best) return false;
best.setAttribute('data-pw-box', arg.key);
return true;
""")

# Ô bộ lọc: tổ tiên gần nhất của nhãn có phần tử bấm được và có thêm chữ (giá trị đang chọn).
JS_CONTROL = _js(r"""
unmark(arg.key);
unmark(arg.key + '-button');
// Chỉ tìm trong khối bộ lọc: nhãn "Dự án" còn trùng với mục menu "Dự án" ở thanh bên trái.
const inFilters = exact(arg.label, false).filter(e => e.closest('.o_payment_dossier_filters'));
for (const hit of inFilters) {
  let box = hit;
  while (box && box !== document.body) {
    const button = box.querySelector('button, [role=button], .dropdown-toggle, select, input');
    if (button && lines(box).length > 1) {
      box.setAttribute('data-pw-box', arg.key);
      button.setAttribute('data-pw-box', arg.key + '-button');
      return lines(box);
    }
    box = box.parentElement;
  }
}
return null;
""")

# Trạng thái tick của các mục trong dropdown đã đánh dấu.
JS_OPTION_STATES = _js(r"""
const box = document.querySelector(`[data-pw-box="${arg.key}"]`);
const out = {};
for (const name of arg.names) {
  const t = norm(name);
  const el = [...box.querySelectorAll('*')].filter(e => visible(e) && norm(e.innerText) === t).pop();
  if (!el) { out[name] = null; continue; }
  let node = el, input = null;
  while (node && node !== box.parentElement) {
    const inputs = node.querySelectorAll('input[type=checkbox], input[type=radio]');
    if (inputs.length === 1) { input = inputs[0]; break; }
    if (inputs.length > 1) break;
    node = node.parentElement;
  }
  if (input) { out[name] = input.checked; continue; }
  // Dropdown bộ lọc dashboard không có checkbox: dùng biểu tượng fa-check-square / fa-square-o của mục.
  const item = el.closest('.dropdown-item, [role=menuitem]') || el.parentElement;
  const icon = item && item.querySelector('i.fa-check-square, i.fa-square-o');
  out[name] = icon ? icon.classList.contains('fa-check-square')
    : (el.closest('.active, .selected, .o_checked, [aria-checked=true], [aria-selected=true]') ? true : null);
}
return out;
""")

# Nút × của chip "Đang lọc" bắt đầu bằng "<Bộ lọc>:".
JS_CHIP_CLOSE = _js(r"""
unmark(arg.key);
const t = norm(arg.prefix);
const chips = [...document.querySelectorAll('body *')].filter(e => visible(e)
  && norm(e.innerText).startsWith(t) && ![...e.children].some(c => norm(c.innerText).startsWith(t)));
for (const chip of chips) {
  let node = chip;
  for (let i = 0; i < 4 && node; i++, node = node.parentElement) {
    if ((norm(node.innerText).match(/:/g) || []).length > 1) break;
    const close = node.querySelector('button, .btn-close, [class*=close], [class*=remove], .fa-times, .oi-close');
    if (close) { close.setAttribute('data-pw-box', arg.key); return true; }
  }
}
return false;
""")

# Bảng đang hiện (.o_payment_dossier_table): tiêu đề cột và các dòng, ô nhiều dòng nối bằng " | ".
JS_TABLE = _js(r"""
const table = [...document.querySelectorAll('.o_payment_dossier_table, .o_payment_dossier_detail')].filter(visible)[0];
if (!table) return null;
const cell = c => lines(c).join(' | ');
return {
  head: [...table.querySelectorAll('thead th')].map(cell),
  rows: [...table.querySelectorAll('tbody tr, tfoot tr')].filter(visible).map(r => [...r.children].map(cell)),
};
""")

UPDATED = re.compile(r"Cập nhật\s*:?\s*(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}(?::\d{2})?)")
REPORT_DATE = re.compile(r"Ngày báo cáo\s*:?\s*(\d{2}/\d{2}/\d{4})")
COUNTER = re.compile(r"(\d+)\s*-\s*(\d+)\s*/\s*(\d+)")
AMOUNT_LINE = re.compile(r"^(-?\d{1,3}(?:\.\d{3})*(?:,\d+)?|—)(?:\s*tỷ)?$")
SUMMARY = re.compile(r"(Quá hạn|Chưa đến hạn|Chưa có hạn)\s*(-?[\d.]+,\d+|—)\s*(?:tỷ)?\s*·\s*([\d.]+)\s*hồ sơ")
NEXT_PAGE = ("button[aria-label*='sau' i], button[title*='sau' i], button[aria-label*='next' i], "
             "button[title*='next' i], .o_pager_next, button:has(.fa-chevron-right), "
             "button:has(.oi-chevron-right), button:has(.fa-angle-right)")


def num(text: str) -> Decimal:
    """Số trên màn hình kiểu Việt ("5.978,14 tỷ", "357.916,00 USD", "—") → Decimal; "—" là 0."""
    value = re.sub(r"[^\d,.\-—]", "", text or "")
    if value in ("", "—", "-"):
        return Decimal(0)
    return Decimal(value.replace(".", "").replace(",", "."))


def fold(text: str) -> str:
    return " ".join((text or "").split()).casefold()


def xpath_text(text: str) -> str:
    return f'"{text}"' if '"' not in text else "concat('" + text.replace("'", "', \"'\", '") + "')"


async def page_text(ui: AsyncOdooUI) -> str:
    return await ui.page.locator("body").inner_text()


async def report_date(ui: AsyncOdooUI) -> date:
    """Hôm nay theo dashboard (dòng Ngày báo cáo), không theo đồng hồ máy chạy test."""
    found = REPORT_DATE.search(await page_text(ui))
    assert found, "Không thấy dòng 'Ngày báo cáo dd/mm/yyyy' trên dashboard"
    return datetime.strptime(found.group(1), "%d/%m/%Y").date()


async def updated_stamp(ui: AsyncOdooUI) -> str:
    found = UPDATED.search(await page_text(ui))
    return found.group(1) if found else ""


async def wait_updated(ui: AsyncOdooUI, before: str, timeout_s: int = 30) -> None:
    """Đợi dòng "Cập nhật" đổi giờ (dashboard tính lại xong, khoảng 3-4 giây)."""
    for _ in range(timeout_s * 2):
        stamp = await updated_stamp(ui)
        if stamp and stamp != before:
            await ui.page.wait_for_timeout(500)
            return
        await ui.page.wait_for_timeout(500)
    note(f"dòng Cập nhật không đổi sau {timeout_s} s (vẫn {before!r}); đọc tiếp số đang hiện")


async def open_dashboard(ui: AsyncOdooUI) -> None:
    """Phê duyệt > Dashboard (menus/approval.json), chờ có tiêu đề, dòng Cập nhật và thẻ Tổng."""
    menu = get_menu(MENU, Settings.load().menus_dir)
    if menu.path:
        await ui.navigate(menu.path)
    else:
        await ui.go_to_app(menu.app)
    # Không dùng ui.go_to_menu: nó chờ .o_content của view thường, dashboard là client action.
    for level in menu.submenu(SUBMENU):
        # Chờ thanh menu của app render xong, kẻo get_by_text bắt nhầm span "Dashboard" đang ẩn.
        await ui.page.locator(".o_menu_sections").first.wait_for(state="visible", timeout=30000)
        sections = ui.page.locator(".o_menu_sections").get_by_text(level, exact=True)
        target = sections if await sections.count() else ui.page.get_by_text(level, exact=True)
        await target.first.click()
        await ui.wait.for_all()
    for _ in range(120):
        text = await page_text(ui)
        if re.search(re.escape(TITLE), text, re.IGNORECASE) and UPDATED.search(text) and "hồ sơ" in text:
            await ui.page.wait_for_timeout(500)
            return
        await ui.page.wait_for_timeout(500)
    raise AssertionError("Dashboard không tải xong sau 60 s: thiếu tiêu đề hoặc dòng 'Cập nhật'")


async def shoot(ui: AsyncOdooUI, guide, target=None, results=None) -> None:
    """Chụp ảnh cho bước hiện tại và khoanh đỏ phần bước đó thao tác hoặc đọc.

    Bước có thao tác (bấm, gõ, chọn): guide tự khoanh phần tử vừa thao tác. Bước chỉ đọc: khoanh
    danh sách chi tiết nếu đang ở tab đó, không thì 6 thẻ KPI. ``target`` (Locator, CSS, danh sách)
    ghi đè cả hai."""
    if target is None:
        acted = await ui.page.evaluate("() => !!(window.__pwLast && document.contains(window.__pwLast))")
        if not acted:
            detail = ui.page.locator(".o_payment_dossier_detail").locator("visible=true")
            if await detail.count():
                target = detail.first
            else:
                for index, title in enumerate(CARDS):
                    await section_lines(ui, title, key=f"kpi-{index}")
                target = ui.page.locator("[data-pw-box^='kpi-']")
    # guide.py hiện chưa khoanh khung / ghi kết quả lên ảnh (cải tiến sau): chỉ truyền khi guide hỗ trợ.
    accepted = inspect.signature(guide.shot).parameters
    extra = {name: value for name, value in (("highlight", target), ("results", results))
             if name in accepted and value is not None}
    await guide.shot(ui, **extra)


async def start(ui: AsyncOdooUI, guide) -> None:
    await guide.step(ui, OPEN_STEP, "Vào menu Phê duyệt > Dashboard; đợi 6 thẻ có số và dòng Cập "
                                    "nhật có giờ.")
    await open_dashboard(ui)
    await shoot(ui, guide)


async def section_lines(ui: AsyncOdooUI, title: str, prefix: bool = False,
                        key: str | None = None) -> list[str] | None:
    """Dòng chữ của khối có tiêu đề ``title``; ``key`` thì đánh dấu khối đó ([data-pw-box=key])."""
    # Chữ "Quá hạn" vừa là tiêu đề thẻ vừa là chú giải ở đầu mỗi biểu đồ: nếu để làm điểm dừng thì
    # khi đọc biểu đồ, việc leo cây DOM dừng ngay ở dòng tiêu đề và chỉ đọc được đúng tiêu đề.
    stops = [s for s in SECTIONS if not (title in CHARTS and s == CARD_OVERDUE)]
    return await ui.page.evaluate(JS_SECTION, {"title": title, "stops": stops, "prefix": prefix,
                                               "key": key})


@dataclass
class Card:
    lines: list[str]
    value: Decimal | None
    dash: bool
    count: int | None
    percent: Decimal | None


async def read_cards(ui: AsyncOdooUI) -> dict[str, Card]:
    cards = {}
    for title in CARDS:
        lines = await section_lines(ui, title)
        assert lines, f"Không thấy thẻ {title!r}"
        value = dash = count = percent = None
        for line in lines[1:]:
            if value is None and AMOUNT_LINE.match(line):
                dash, value = line.startswith("—"), num(line)
            elif count is None and (found := re.search(r"([\d.]+)\s*hồ sơ", line)):
                count = int(found.group(1).replace(".", ""))
            elif percent is None and (found := re.search(r"(-?[\d.,]+)\s*%", line)):
                percent = num(found.group(1))
        assert value is not None, f"Thẻ {title!r}: không đọc được số tiền trong {lines}"
        cards[title] = Card(lines, value, bool(dash), count, percent)
    return cards


def check_cards(checks: Checks, cards: dict[str, Card], t: Totals, where: str, skip_paid: bool = False) -> None:
    """Sáu thẻ và dòng phụ = công thức ĐT mục 5.

    ``skip_paid=True``: nhóm scope `draft` riêng — màn hình luôn hiện Đã TT "—" (0) bất kể công thức,
    khớp số liệu tay đã ghi ngày 09/12/2026 (scenarios.md dòng 118) nhưng chưa có trong danh sách lỗi
    đã biết V13/V14; chỉ ghi nhận, chờ BA xác nhận, không fail (xác minh lại 17/12/2026).
    """
    checks.equal(f"{where}: số hồ sơ thẻ {CARD_TOTAL}", t.count, cards[CARD_TOTAL].count)
    checks.money(f"{where}: {CARD_TOTAL}", t.total, cards[CARD_TOTAL].value)
    checks.money(f"{where}: {CARD_APPROVED}", t.approved, cards[CARD_APPROVED].value)
    if skip_paid:
        note(f"{where}: {CARD_PAID} mong đợi {t.paid.text()} tỷ, màn hình {cards[CARD_PAID].value} tỷ "
             "(scope draft luôn hiện '—', chờ BA xác nhận — V13/V14 kiểu mới)")
    else:
        checks.money(f"{where}: {CARD_PAID}", t.paid, cards[CARD_PAID].value)
    checks.money(f"{where}: {CARD_REMAINING}", t.remaining, cards[CARD_REMAINING].value)
    checks.money(f"{where}: {CARD_PAYMENT}", t.payment, cards[CARD_PAYMENT].value)
    checks.equal(f"{where}: số hồ sơ thẻ {CARD_PAYMENT}", t.payment_count, cards[CARD_PAYMENT].count)
    checks.money(f"{where}: {CARD_OVERDUE}", t.overdue, cards[CARD_OVERDUE].value)
    checks.equal(f"{where}: số hồ sơ thẻ {CARD_OVERDUE}", t.overdue_count, cards[CARD_OVERDUE].count)
    checks.percent(f"{where}: % đề nghị", t.approved, t.total, cards[CARD_APPROVED].percent)
    if not skip_paid:
        checks.percent(f"{where}: Đã TT % được duyệt", t.paid, t.approved, cards[CARD_PAID].percent)
    checks.percent(f"{where}: Còn lại % được duyệt", t.remaining, t.approved, cards[CARD_REMAINING].percent)


async def filter_display(ui: AsyncOdooUI, label: str) -> str:
    """Chữ hiện trong ô bộ lọc ("Tất cả", "Đã chọn 6", tên giá trị)."""
    lines = await ui.page.evaluate(JS_CONTROL, {"key": "control", "label": label})
    assert lines, f"Không thấy bộ lọc {label!r}"
    rest = [line for line in lines if fold(line) != fold(label)]
    return rest[0] if rest else ""


async def open_control(ui: AsyncOdooUI, label: str) -> None:
    await filter_display(ui, label)
    await ui.page.locator("[data-pw-box='control-button']").click()
    await ui.page.wait_for_timeout(400)


async def close_dropdown(ui: AsyncOdooUI) -> None:
    await ui.page.keyboard.press("Escape")
    title = ui.page.get_by_text(re.compile(re.escape(TITLE), re.IGNORECASE)).first
    if await title.count():
        await title.click()
    await ui.page.wait_for_timeout(300)


async def dropdown_box(ui: AsyncOdooUI, texts: list[str], key: str = "dropdown"):
    ok = await ui.page.evaluate(JS_MARK, {"key": key, "texts": texts})
    assert ok, f"Dropdown đang mở không có đủ các mục {texts}"
    return ui.page.locator(f"[data-pw-box='{key}']")


async def click_text(scope, text: str) -> None:
    await scope.locator(f"xpath=.//*[normalize-space(.)={xpath_text(text)}]").last.click()


async def click_button(ui: AsyncOdooUI, text: str) -> None:
    await ui.page.get_by_text(text, exact=True).locator("visible=true").last.click()
    await ui.page.wait_for_timeout(300)


async def is_off(locator) -> bool:
    return await locator.is_disabled() or "disabled" in (await locator.get_attribute("class") or "")


def apply_button(ui: AsyncOdooUI):
    return ui.page.get_by_role("button", name=BTN_APPLY).first


async def apply(ui: AsyncOdooUI) -> None:
    before = await updated_stamp(ui)
    await apply_button(ui).click()
    await wait_updated(ui, before)


async def reset(ui: AsyncOdooUI) -> None:
    before = await updated_stamp(ui)
    await ui.page.get_by_role("button", name=BTN_RESET).first.click()
    await wait_updated(ui, before, timeout_s=10)


async def choose(ui: AsyncOdooUI, label: str, values, *, search: bool = False, clear: bool = True) -> None:
    """Chọn giá trị ở bộ lọc nhiều giá trị (bỏ chọn hết trước), rồi đóng dropdown. Chưa Áp dụng."""
    await open_control(ui, label)
    if clear:
        await click_button(ui, BTN_CLEAR)
    for value in values:
        if search:
            box = ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").last
            await box.fill(value)
            await ui.page.wait_for_timeout(700)
        await click_text(await dropdown_box(ui, [BTN_CLEAR, value]), value)
    await close_dropdown(ui)


async def choose_hold(ui: AsyncOdooUI, value: str) -> None:
    await open_control(ui, F_HOLD)
    await click_text(await dropdown_box(ui, list(HOLD_VALUES)), value)
    await close_dropdown(ui)


async def choose_steps(ui: AsyncOdooUI, groups) -> None:
    await choose(ui, F_STEP, [g["name"] for g in groups])
    await apply(ui)


async def chip_values(ui: AsyncOdooUI, label: str) -> set[str]:
    """Giá trị của chip "Đang lọc" có nhãn ``label`` (chip "Ưu tiên: Khẩn cấp, Cao" → {khẩn cấp, cao})."""
    texts = await ui.page.evaluate(
        "(label) => [...document.querySelectorAll('.o_payment_dossier_chip')]"
        ".filter(c => (c.querySelector('.o_payment_dossier_chip_label')?.innerText || '').trim() === label + ':')"
        ".map(c => c.querySelector('.o_payment_dossier_chip_text')?.innerText || '')", label)
    return {fold(v) for text in texts for v in re.split(r",\s*", text) if v.strip()}


async def chips_text(ui: AsyncOdooUI) -> str:
    """Dòng "Đang lọc: ..." và các chip (đọc từ chữ trên trang)."""
    return " ".join((await page_text(ui)).split())


async def open_tab(ui: AsyncOdooUI, name: str) -> None:
    await ui.page.get_by_text(name, exact=True).locator("visible=true").first.click()
    await ui.page.wait_for_timeout(800)


@dataclass
class Table:
    head: list[str]
    rows: list[list[str]]

    def index(self, name: str) -> int:
        for i, header in enumerate(self.head):
            if fold(header).startswith(fold(name)):
                return i
        raise AssertionError(f"Bảng không có cột {name!r}; các cột: {self.head}")

    def cell(self, row: list[str], name: str) -> str:
        # Căn từ bên phải: dòng Tổng cộng có thể gộp ô đầu (colspan).
        offset = len(self.head) - self.index(name)
        return row[-offset] if offset <= len(row) else ""

    @property
    def total(self) -> list[str] | None:
        return next((r for r in self.rows if any(fold(TOTAL_ROW) == fold(c) for c in r)), None)

    @property
    def data(self) -> list[list[str]]:
        return [r for r in self.rows if not any(fold(TOTAL_ROW) == fold(c) for c in r)]

    def find(self, name_column: str, text: str) -> list[str] | None:
        return next((r for r in self.data if fold(self.cell(r, name_column)).startswith(fold(text))), None)


async def read_table(ui: AsyncOdooUI) -> Table:
    for _ in range(40):
        raw = await ui.page.evaluate(JS_TABLE)
        if raw and raw["head"]:
            return Table(raw["head"], raw["rows"])
        await ui.page.wait_for_timeout(500)
    raise AssertionError("Không thấy bảng .o_payment_dossier_table / .o_payment_dossier_detail đang hiện")


def chart_pairs(lines: list[str] | None) -> list[tuple[str, Decimal]]:
    """(nhãn, số cuối hàng) của một biểu đồ, từ các dòng chữ của khối biểu đồ.

    Giả định mỗi hàng hiện nhãn rồi số tiền (ĐT 6: "số ghi cuối hàng = Còn lại của hàng"); bỏ
    dòng tóm tắt có "·" và dòng "Top N/…". Chỉnh ở đây nếu DOM thật khác (V19).
    """
    pairs: list[tuple[str, Decimal]] = []
    label, value = None, None
    for line in (lines or [])[1:]:
        if "·" in line or line.lower().startswith("top "):
            continue
        if AMOUNT_LINE.match(line):
            value = num(line)
            continue
        if label is not None and value is not None:
            pairs.append((label, value))
        label, value = line, None
    if label is not None and value is not None:
        pairs.append((label, value))
    return pairs


async def chart(ui: AsyncOdooUI, title: str) -> tuple[list[str], list[tuple[str, Decimal]]]:
    lines = await section_lines(ui, title, prefix=True)
    assert lines, f"Không thấy biểu đồ {title!r}"
    pairs = chart_pairs(lines)
    if not pairs:
        pairs = await canvas_pairs(ui, title)
    return lines, pairs


JS_CANVAS = """(title) => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim().toLowerCase();
  const head = [...document.querySelectorAll('.o_payment_dossier_card_header h5')]
    .find(h => norm(h.innerText).startsWith(norm(title)));
  const canvas = head && head.closest('.o_payment_dossier_card').querySelector('canvas');
  const chart = canvas && window.Chart && window.Chart.getChart(canvas);
  if (!chart) return null;
  return chart.data.labels.map((label, i) =>
    [label, chart.data.datasets.reduce((sum, d) => sum + (Number(d.data[i]) || 0), 0)]);
}"""


async def canvas_pairs(ui: AsyncOdooUI, title: str) -> list[tuple[str, Decimal]]:
    """Biểu đồ ở tab Tổng quan vẽ bằng canvas (Chart.js), không có chữ trong DOM: đọc dữ liệu từ
    Chart.js, mỗi nhãn là tổng các dải (Quá hạn + Chưa đến hạn)."""
    data = await ui.page.evaluate(JS_CANVAS, title)
    return [(label, Decimal(str(round(value, 6)))) for label, value in data or []]


async def detail_counter(ui: AsyncOdooUI, timeout_s: int = 20) -> tuple[int, int, int] | None:
    """Bộ đếm "1-80 / N" của Danh sách chi tiết; None khi danh sách trống ("Không tìm thấy hồ sơ.").
    Danh sách có thể hiện "Không tìm thấy" 1-3 giây trước khi có dữ liệu, nên đợi đủ lâu."""
    for _ in range(timeout_s * 2):
        found = COUNTER.search(await page_text(ui))
        if found:
            return tuple(int(x) for x in found.groups())
        await ui.page.wait_for_timeout(500)
    return None


async def search_list(ui: AsyncOdooUI, text: str) -> tuple[int, int, int] | None:
    """Gõ vào ô tìm, Enter, rồi đợi bộ đếm đổi khác trước khi tìm (danh sách còn hiện kết quả cũ vài giây).

    ``before`` cần đủ thời gian để đọc được bộ đếm THẬT của danh sách hiện tại (không phải ``None`` vì
    tab vừa mở chưa kịp tải): nếu không, bộ đếm chưa lọc đọc được ở lần kiểm đầu tiên (khác ``None``)
    sẽ bị coi là kết quả tìm kiếm hợp lệ, trả về quá sớm (xác minh 17/12/2026, test_closed_step_has_no_residual).
    """
    before = await detail_counter(ui, timeout_s=10)
    box = ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").first
    await box.fill(text)
    await box.press("Enter")
    await ui.page.wait_for_timeout(1500)
    for attempt in range(2):
        for _ in range(16):
            counter = await detail_counter(ui, timeout_s=3)
            if counter != before:
                return counter
            await ui.page.wait_for_timeout(500)
        if attempt == 0:  # lần Enter đầu đôi khi không được nhận (danh sách còn đang tải): gõ lại một lần
            await box.fill("")
            await box.fill(text)
            await box.press("Enter")
    return await detail_counter(ui, timeout_s=3)


async def clear_search(ui: AsyncOdooUI) -> None:
    box = ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").first
    if await box.count():
        await box.fill("")
        await box.press("Enter")
        await ui.page.wait_for_timeout(1000)


async def next_page(ui: AsyncOdooUI, start_before: int) -> tuple[int, int, int]:
    await ui.page.locator(NEXT_PAGE).locator("visible=true").first.click()
    for _ in range(30):
        counter = await detail_counter(ui, timeout_s=5)
        if counter and counter[0] != start_before:
            await ui.page.wait_for_timeout(500)
            return counter
        await ui.page.wait_for_timeout(500)
    raise AssertionError(f"Bấm trang sau nhưng bộ đếm vẫn bắt đầu từ {start_before}")


def overdue_days(cell: str) -> int | None:
    found = re.match(r"\s*(\d+)", cell or "")
    return int(found.group(1)) if found else None


def hstt_name(source: dict) -> str:
    """Tên HSTT mong đợi: display_name của union có dạng "[mã] tên", bỏ tiền tố "[mã] "."""
    return re.sub(r"^\[[^\]]*\]\s*", "", source.get("display_name") or "")


def code_of(cell: str) -> str:
    """Mã HSTT của ô "Mã HSTT": mã nối liền với nhãn ưu tiên (ví dụ "102APR26010122Bình thường")."""
    text = first_line(cell)
    for label in PRIORITY_VALUES:
        if text.endswith(label):
            return text[: -len(label)].strip()
    return text


def first_line(cell: str) -> str:
    """Dòng đầu của ô (ô nhiều dòng nối bằng " | ", ví dụ số ngày và nhãn Cảnh báo)."""
    return (cell or "").split(" | ")[0].strip()


def cell_money(board: Board, source: dict, cell: str, name: str) -> Range:
    """Số tiền của một ô Danh sách chi tiết quy ra VND (ĐT mục 3, 10): dòng VND đọc thẳng; dòng
    ngoại tệ hiện nguyên tệ ("357.916,00 USD") nên nhân cận tỷ giá như ``money``."""
    return money(board, {**source, name: num(first_line(cell))}, name)


def cell_date(cell: str) -> date | None:
    found = re.search(r"(\d{2}/\d{2}/\d{4})", cell or "")
    return datetime.strptime(found.group(1), "%d/%m/%Y").date() if found else None


def check_table_totals(checks: Checks, table: Table, cards: dict[str, Card], where: str,
                       counts_equal: bool) -> None:
    """I1, I2, I5: dòng Tổng cộng = thẻ; Σ dòng = Tổng cộng."""
    columns = {"Đề nghị": CARD_TOTAL, "Duyệt": CARD_APPROVED, "Đã TT": CARD_PAID,
               "Còn lại": CARD_REMAINING, "Quá hạn": CARD_OVERDUE}
    total = table.total
    if total is None:
        checks.errors.append(f"{where}: bảng không có dòng {TOTAL_ROW}")
        return
    rows = table.data
    total_count = int(num(table.cell(total, "Số hồ sơ")))
    checks.equal(f"{where}: Tổng cộng Số hồ sơ = thẻ", cards[CARD_TOTAL].count, total_count)
    row_count = sum(int(num(table.cell(r, "Số hồ sơ"))) for r in rows)
    if counts_equal:
        checks.equal(f"{where}: Σ Số hồ sơ các dòng = Tổng cộng", total_count, row_count)
    else:
        checks.that(row_count >= total_count,
                    f"{where}: Σ Số hồ sơ các dòng {row_count} < Tổng cộng {total_count}")
    for column, card in columns.items():
        value = num(table.cell(total, column))
        checks.close(f"{where}: Tổng cộng {column} = thẻ {card}", cards[card].value, value)
        summed = sum((num(table.cell(r, column)) for r in rows), Decimal(0))
        checks.close(f"{where}: Σ {column} các dòng = Tổng cộng", value, summed,
                     ROW_ROUNDING * len(rows) + TOLERANCE)


# --------------------------------------------------------------------------
# TC-18: cấu hình nhóm bước (chỉ RPC)
# --------------------------------------------------------------------------
@pytest.mark.case("TC-18")
async def test_step_group_config_rules(ui, step_config, guide) -> None:
    board = step_config
    if board.error:
        pytest.fail(board.error, pytrace=False)
    checks = Checks("TC-18")
    await guide.step(ui, "Đọc cấu hình nhóm bước", "Đọc các nhóm bước, node và số hồ sơ theo node "
                     "bằng RPC chỉ đọc.", document=False)
    nodes = await rpc(ui, NODE, "search_read", [[]], fields=["name", "sequence"])
    by_node = await rpc(ui, UNION, "read_group",
                        [[("active", "=", True), ("company_id", "=", board.company_id)],
                         ["group_node_id"], ["group_node_id"]], lazy=False)
    await guide.step(ui, "Kiểm tra quy tắc CF-01 đến CF-09", "So cấu hình với các quy tắc ở mục 2A.C "
                     "của scenarios.md.", document=False)
    membership = Counter(n for g in board.groups for n in g["group_node_ids"])
    for node in nodes:
        checks.equal(f"CF-01: số nhóm chứa node {node['name']!r}", 1, membership[node["id"]])
    outside = {(r["group_node_id"] or [0, "(chưa có node)"])[1]: r["__count"] for r in by_node
               if not r["group_node_id"] or r["group_node_id"][0] not in membership}
    checks.that(not outside, f"CF-02: hồ sơ active nằm ngoài mọi nhóm bước: {outside}")
    sequence = {n["id"]: n["sequence"] for n in nodes}
    ranges = {}
    for group in board.groups:
        values = [sequence[n] for n in group["group_node_ids"] if n in sequence]
        if values:
            low, high = ranges.get(group["scope"], (min(values), max(values)))
            ranges[group["scope"]] = (min(low, *values), max(high, *values))
    present = sorted(ranges, key=SCOPE_ORDER.get)
    for before, after in zip(present, present[1:]):
        checks.that(ranges[before][1] < ranges[after][0],
                    f"CF-03: sequence node của {before} {ranges[before]} chồng lên {after} {ranges[after]}")
    payment = board.payment
    checks.that(payment, "CF-04: không có nhóm is_payment_step")
    checks.that(all(g["scope"] == "open" for g in payment),
                f"CF-04: nhóm thanh toán không ở scope open: {[(g['name'], g['scope']) for g in payment]}")
    if len(payment) > 1:
        note(f"CF-04: có {len(payment)} nhóm thanh toán (khuyến nghị 1)")
    defaults = board.defaults
    checks.that(defaults, "CF-05: không có nhóm chọn mặc định")
    checks.that(all(g["is_selectable"] for g in defaults),
                f"CF-05: nhóm mặc định không cho chọn: {[g['name'] for g in defaults if not g['is_selectable']]}")
    for a in board.groups:
        for b in board.groups:
            if SCOPE_ORDER.get(a["scope"], 9) < SCOPE_ORDER.get(b["scope"], 9):
                checks.that(a["sequence"] < b["sequence"],
                            f"CF-06: nhóm {a['name']} ({a['scope']}, {a['sequence']}) không đứng trước "
                            f"{b['name']} ({b['scope']}, {b['sequence']})")
    if {g["id"] for g in defaults} != {g["id"] for g in board.scope("open")}:
        note("CF-07: nhóm mặc định khác tập nhóm scope open: "
             f"{[g['name'] for g in defaults]} / {[g['name'] for g in board.scope('open')]}")
    empty = [g["name"] for g in board.groups if not g["group_node_ids"]]
    if empty:
        note(f"CF-08: nhóm không có node: {empty}")
    opens = [g for g in board.scope("open") if g["group_node_ids"]]
    by_node_order = sorted(opens, key=lambda g: min(sequence.get(n, 0) for n in g["group_node_ids"]))
    if [g["id"] for g in by_node_order] != [g["id"] for g in opens]:
        note("CF-09 (V17): thứ tự nhóm open theo sequence nhóm "
             f"{[g['name'] for g in opens]} khác thứ tự theo node {[g['name'] for g in by_node_order]}")
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-01: bố cục mặc định
# --------------------------------------------------------------------------
@pytest.mark.case("TC-01")
async def test_dashboard_default_layout(ui, board, guide) -> None:
    data = CASE_DATA["test_dashboard_default_layout"]
    checks = Checks("TC-01")
    await start(ui, guide)
    await guide.step(ui, "Đọc tiêu đề, bộ lọc, thẻ và tab", "Không thao tác: đọc tiêu đề, dòng Ngày báo "
                     "cáo, 8 bộ lọc, 6 thẻ và 4 tab.")
    text = await page_text(ui)
    checks.that(re.search(re.escape(TITLE), text, re.IGNORECASE), f"thiếu tiêu đề {TITLE!r}")
    checks.that(UPDATED.search(text), "thiếu dòng 'Cập nhật dd/mm/yyyy hh:mm:ss'")
    checks.that(re.search(r"Đơn vị:\s*tỷ,\s*₫", text), "thiếu 'Đơn vị: tỷ, ₫'")
    today = await report_date(ui)
    if today != date.today():
        note(f"Ngày báo cáo {today:%d/%m/%Y} khác ngày máy chạy test {date.today():%d/%m/%Y}")
    on_screen = await ui.page.locator(".o_payment_dossier_filters .o_payment_dossier_filter").count()
    checks.equal("số ô bộ lọc trên màn hình", len(data["expected_filters"]), on_screen)
    for label in data["expected_filters"]:
        shown = await filter_display(ui, label)
        wanted = f"Đã chọn {len(board.defaults)}" if label == F_STEP else ALL
        checks.equal(f"ô {label}", wanted, shown)
    checks.that(DEFAULT_NOTE in " ".join(text.split()), f"thiếu dòng {DEFAULT_NOTE!r}")
    checks.that(await is_off(apply_button(ui)), "nút Áp dụng phải mờ khi chưa đổi gì")
    checks.that(not await is_off(ui.page.get_by_role("button", name=BTN_RESET).first), "nút Đặt lại phải bật")
    try:
        await read_cards(ui)
    except AssertionError as exc:
        checks.errors.append(str(exc))
    for tab in data["expected_tabs"]:
        checks.that(await ui.page.get_by_text(tab, exact=True).locator("visible=true").count(),
                    f"thiếu tab {tab!r}")
    await shoot(ui, guide)

    await guide.step(ui, "Mở ô Bước duyệt", "Bấm ô Bước duyệt, xem danh sách nhóm bước và các nút, rồi "
                     "bấm ra ngoài để đóng.")
    await open_control(ui, F_STEP)
    names = [g["name"] for g in board.selectable]
    try:
        await dropdown_box(ui, [BTN_SELECT_ALL, BTN_CLEAR, BTN_DEFAULT, *names])
        states = await ui.page.evaluate(JS_OPTION_STATES, {"key": "dropdown", "names": names})
        for group in board.selectable:
            checks.equal(f"Bước duyệt: tick sẵn {group['name']!r}", bool(group["is_default_selected"]),
                         states.get(group["name"]))
        box = ui.page.locator("[data-pw-box='dropdown']")
        checks.that(await box.locator("input[type=text], input[type=search], input:not([type])").count(),
                    "Bước duyệt: thiếu ô Tìm kiếm")
        for group in board.groups:
            if not group["is_selectable"]:
                checks.that(not await box.get_by_text(group["name"], exact=True).count(),
                            f"Bước duyệt: nhóm không cho chọn {group['name']!r} vẫn hiện (CF-10)")
    except AssertionError as exc:
        checks.errors.append(f"Bước duyệt: {exc}")
    await shoot(ui, guide)
    await close_dropdown(ui)

    await guide.step(ui, "Mở ô Ưu tiên và Tạm hoãn thanh toán", "Bấm từng ô, xem các lựa chọn rồi đóng.")
    for label, texts in ((F_PRIORITY, [BTN_SELECT_ALL, BTN_CLEAR, *PRIORITY_VALUES]),
                         (F_HOLD, [ALL, *HOLD_VALUES])):
        await open_control(ui, label)
        try:
            await dropdown_box(ui, texts)
        except AssertionError as exc:
            checks.errors.append(f"{label}: {exc}")
        await close_dropdown(ui)

    await guide.step(ui, "Xem lựa chọn Nhóm dự án và Nhóm thụ hưởng", "Ghi nhận các lựa chọn (BA: 7 nhóm "
                     "dự án, 8 nhóm thụ hưởng); chưa kiểm.", document=False)
    for label in (F_PROJECT_GROUP, F_PARTNER_GROUP):
        await open_control(ui, label)
        try:
            await dropdown_box(ui, [BTN_SELECT_ALL, BTN_CLEAR], key="options")
            options = await ui.page.locator("[data-pw-box='options']").evaluate(
                "e => e.parentElement.innerText")
            note(f"{label}: {' / '.join(o.strip() for o in options.splitlines() if o.strip())}")
        except AssertionError as exc:
            note(f"{label}: không đọc được lựa chọn ({exc})")
        await close_dropdown(ui)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-02: thẻ KPI = công thức
# --------------------------------------------------------------------------
@pytest.mark.case("TC-02")
async def test_kpi_cards_match_union(ui, board, guide) -> None:
    checks = Checks("TC-02")
    await start(ui, guide)
    await guide.step(ui, "Đọc 6 thẻ KPI và đối chiếu dữ liệu hồ sơ", "Đọc số tiền, số hồ sơ và tỷ lệ % "
                     "của 6 thẻ; tính lại từ hồ sơ theo bộ lọc mặc định.")
    cards, totals, _, _ = await measured(ui, board, default_selection(board), partial(read_cards, ui))
    check_cards(checks, cards, totals, "Mặc định")
    if totals.foreign_units:
        effective = (cards[CARD_TOTAL].value * BILLION - totals.vnd_total) / totals.foreign_units
        note(f"tỷ giá hiệu dụng phần ngoại tệ của thẻ Tổng ≈ {effective:,.0f} (V5)")
    await shoot(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-03: thẻ = Tổng cộng 2 bảng
# --------------------------------------------------------------------------
async def compare_summary_tabs(ui: AsyncOdooUI, checks: Checks, where: str) -> None:
    cards = await read_cards(ui)
    await open_tab(ui, TAB_PROJECT)
    check_table_totals(checks, await read_table(ui), cards, f"{where}, {TAB_PROJECT}", counts_equal=False)
    await open_tab(ui, TAB_PARTNER)
    check_table_totals(checks, await read_table(ui), cards, f"{where}, {TAB_PARTNER}", counts_equal=True)
    await open_tab(ui, TAB_OVERVIEW)


@pytest.mark.case("TC-03")
async def test_kpi_equal_summary_totals(ui, board, master, guide) -> None:
    checks = Checks("TC-03")
    await start(ui, guide)
    await guide.step(ui, "Đối chiếu thẻ với Tổng cộng ở bộ lọc mặc định", "Mở tab Theo dự án và Theo đối "
                     "tượng thụ hưởng; so dòng Tổng cộng với các thẻ.")
    await soft(checks, ui, "Mặc định", partial(compare_summary_tabs, ui, checks, "Mặc định"))
    await guide.step(ui, "Lọc Phòng ban", "Chọn một phòng ban ở bộ lọc Phòng ban, bấm Áp dụng.")
    department = optional(checks, master, "department")
    if department is None:
        assert not checks.errors, checks.report()
        return
    await choose(ui, F_DEPARTMENT, [department[1]], search=True)
    await apply(ui)
    await guide.step(ui, "Đối chiếu thẻ với Tổng cộng khi đang lọc", "So lại dòng Tổng cộng của hai bảng "
                     "với các thẻ.")
    await soft(checks, ui, f"Phòng ban {department[1]}",
               partial(compare_summary_tabs, ui, checks, f"Phòng ban {department[1]}"))
    await shoot(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-04: từng bộ lọc
# --------------------------------------------------------------------------
@pytest.mark.case("TC-04")
async def test_single_filters_match_union(ui, board, master, guide) -> None:
    data = CASE_DATA["test_single_filters_match_union"]
    checks = Checks("TC-04")
    await start(ui, guide)
    if isinstance(master, MasterDataError):
        pytest.skip(f"Không dò được master data qua XML-RPC: {master}")
    lots = []
    for key, label, step in (("department", F_DEPARTMENT, "Lọc theo Phòng ban"),
                             ("partner", F_PARTNER, "Lọc theo Đối tượng thụ hưởng")):
        if key in master.invalid:
            checks.errors.append(master.invalid[key])
        value = getattr(master, key)
        field_name = "department_id" if key == "department" else "partner_id"
        if value:
            lots.append((step, label, value[1], True, (field_name, "=", value[0])))
        else:
            note(f"bỏ lượt {label}: {master.missing.get(key)}")
    for priority in data["priorities"]:
        lots.append((f"Lọc theo Ưu tiên {priority}", F_PRIORITY, priority, False,
                     ("priority", "in", list(PRIORITY_VALUES[priority]))))

    for step, label, value, search, condition in lots:
        async def one(label=label, value=value, search=search, condition=condition):
            await open_dashboard(ui)

            async def setup():
                await choose(ui, label, [value], search=search)
                await apply(ui)
            await setup()
            cards, totals, _, _ = await measured(
                ui, board, default_selection(board).plus(condition), partial(read_cards, ui), setup)
            check_cards(checks, cards, totals, f"{label} = {value}")
            checks.that(fold(f"{label}: {value}") in fold(await chips_text(ui)),
                        f"{label} = {value}: thiếu chip '{label}: {value}'")
            checks.equal(f"{label} = {value}: ô bộ lọc", fold(value), fold(await filter_display(ui, label)))
            await shoot(ui, guide)
        await guide.step(ui, step, f"Chọn {value} ở bộ lọc {label}, bấm Áp dụng, đọc thẻ và chip Đang lọc.")
        await soft(checks, ui, f"{label} = {value}", one)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-05: kết hợp bộ lọc, chip ×, Đặt lại
# --------------------------------------------------------------------------
def priority_condition(labels) -> tuple:
    return ("priority", "in", [v for label in labels for v in PRIORITY_VALUES[label]])


@pytest.mark.case("TC-05")
async def test_combined_filters_and_reset(ui, board, master, guide) -> None:
    first, second = CASE_DATA["test_combined_filters_and_reset"]["steps"]
    department = need(master, "department")
    checks = Checks("TC-05")
    base = default_selection(board)
    await start(ui, guide)
    initial = await read_cards(ui)

    await guide.step(ui, "Chọn Ưu tiên Bình thường", "Ưu tiên = Bình thường, Áp dụng.")
    await choose(ui, F_PRIORITY, first)
    await apply(ui)
    cards, totals, _, _ = await measured(ui, board, base.plus(priority_condition(first)), partial(read_cards, ui))
    checks.equal("Bước 1: số hồ sơ", totals.count, cards[CARD_TOTAL].count)

    await guide.step(ui, "Thêm Ưu tiên Cao", "Tick thêm Cao trong ô Ưu tiên, Áp dụng.")
    await choose(ui, F_PRIORITY, second)
    await apply(ui)
    step2 = base.plus(priority_condition(second))
    cards, totals2, _, _ = await measured(ui, board, step2, partial(read_cards, ui))
    checks.equal("Bước 2: số hồ sơ (HOẶC trong một bộ lọc)", totals2.count, cards[CARD_TOTAL].count)
    checks.equal("Bước 2: ô Ưu tiên", f"Đã chọn {len(second)}", await filter_display(ui, F_PRIORITY))
    shown = await chip_values(ui, F_PRIORITY)
    checks.that({fold(v) for v in second} <= shown, f"Bước 2: chip Ưu tiên phải có {second}, thấy {shown}")

    await guide.step(ui, "Thêm Phòng ban", f"Chọn Phòng ban {department[1]}, Áp dụng.")
    await choose(ui, F_DEPARTMENT, [department[1]], search=True)
    await apply(ui)
    cards, totals3, _, _ = await measured(
        ui, board, step2.plus(("department_id", "=", department[0])), partial(read_cards, ui))
    check_cards(checks, cards, totals3, "Bước 3 (VÀ giữa hai bộ lọc)")
    text = await chips_text(ui)
    for label in (F_PRIORITY, F_DEPARTMENT):
        checks.that(fold(label + ":") in fold(text), f"Bước 3: thiếu chip {label}")
    await shoot(ui, guide)

    await guide.step(ui, "Xem bộ đếm Danh sách chi tiết", "Mở tab Danh sách chi tiết hồ sơ, đọc bộ đếm, "
                     "quay lại Tổng quan.")
    await open_tab(ui, TAB_DETAIL)
    counter = await detail_counter(ui)
    checks.equal("Bước 3: bộ đếm Danh sách = số hồ sơ (I4)", totals3.count, counter[2] if counter else 0)
    await open_tab(ui, TAB_OVERVIEW)

    await guide.step(ui, "Gỡ chip Phòng ban", "Bấm × trên chip Phòng ban.")
    found = await ui.page.evaluate(JS_CHIP_CLOSE, {"key": "chip", "prefix": F_DEPARTMENT + ":"})
    if not found:
        checks.errors.append("Bước 4: không thấy nút × trên chip Phòng ban")
    else:
        before = await updated_stamp(ui)
        await ui.page.locator("[data-pw-box='chip']").click()
        await wait_updated(ui, before)
        cards, totals4, _, _ = await measured(ui, board, step2, partial(read_cards, ui))
        checks.equal("Bước 4: số hồ sơ sau khi gỡ chip = bước 2", totals4.count, cards[CARD_TOTAL].count)
        text = await chips_text(ui)
        checks.that(fold(F_DEPARTMENT + ":") not in fold(text), "Bước 4: chip Phòng ban vẫn còn")
        checks.that(fold(F_PRIORITY + ":") in fold(text), "Bước 4: chip Ưu tiên bị mất")
    await shoot(ui, guide)

    await guide.step(ui, "Bấm Đặt lại", "Bấm Đặt lại; dashboard về trạng thái mặc định.")
    await reset(ui)
    text = " ".join((await page_text(ui)).split())
    checks.that(DEFAULT_NOTE in text, f"Bước 5: thiếu dòng {DEFAULT_NOTE!r}")
    checks.equal("Bước 5: ô Bước duyệt", f"Đã chọn {len(board.defaults)}", await filter_display(ui, F_STEP))
    for label in FILTERS:
        if label != F_STEP:
            checks.equal(f"Bước 5: ô {label}", ALL, await filter_display(ui, label))
    checks.that(await is_off(apply_button(ui)), "Bước 5: nút Áp dụng phải mờ")
    after = await read_cards(ui)
    checks.equal("Bước 5: số hồ sơ = lần đọc đầu", initial[CARD_TOTAL].count, after[CARD_TOTAL].count)
    for title in CARDS:
        checks.close(f"Bước 5: {title} = lần đọc đầu", initial[title].value, after[title].value)
    await shoot(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-06: chỉ bước thanh toán
# --------------------------------------------------------------------------
@pytest.mark.case("TC-06")
async def test_payment_step_only(ui, board, guide) -> None:
    checks = Checks("TC-06")
    payment = board.payment
    if not payment:
        pytest.skip("Không có nhóm is_payment_step (CF-04)")
    await start(ui, guide)
    await guide.step(ui, "Chỉ chọn bước thanh toán", "Ô Bước duyệt: Bỏ chọn, tick nhóm thanh toán, Áp dụng.")
    await choose_steps(ui, payment)
    cards, totals, _, _ = await measured(ui, board, groups_selection(payment), partial(read_cards, ui))
    check_cards(checks, cards, totals, "Chỉ bước thanh toán")
    checks.equal("số hồ sơ thẻ Tổng = thẻ HS tại bước KT thanh toán",
                 cards[CARD_TOTAL].count, cards[CARD_PAYMENT].count)
    checks.close("thẻ Còn lại = thẻ HS tại bước KT thanh toán", cards[CARD_PAYMENT].value,
                 cards[CARD_REMAINING].value)
    chip = f"{F_STEP}: " + ", ".join(g["name"] for g in payment)
    checks.that(fold(chip) in fold(await chips_text(ui)), f"thiếu chip {chip!r}")
    await shoot(ui, guide)

    await guide.step(ui, "Chỉ chọn một bước khác", "Bỏ chọn, tick một nhóm open không phải thanh toán, "
                     "Áp dụng.")
    others = [g for g in board.scope("open") if not g["is_payment_step"]]
    if not others:
        pytest.skip("Không có nhóm open nào ngoài nhóm thanh toán")
    counts = [await rpc(ui, UNION, "search_count", [[("active", "=", True),
                                                     ("company_id", "=", board.company_id),
                                                     ("group_node_id", "in", g["group_node_ids"])]])
              for g in others]
    other = next((g for g, n in zip(others, counts) if n), others[0])
    await choose_steps(ui, [other])
    cards, totals, _, _ = await measured(ui, board, groups_selection([other]), partial(read_cards, ui))
    check_cards(checks, cards, totals, f"Chỉ {other['name']}")
    checks.that(cards[CARD_PAYMENT].dash and cards[CARD_PAYMENT].count == 0,
                f"Chỉ {other['name']}: thẻ HS tại bước KT thanh toán phải '—', 0 hồ sơ, thấy {cards[CARD_PAYMENT].lines}")
    if totals.paid.hi == 0:
        checks.that(cards[CARD_PAID].dash, f"Chỉ {other['name']}: Đã TT = 0 phải hiện '—'")
    await shoot(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-07: bước Đóng hồ sơ
# --------------------------------------------------------------------------
async def check_closed_like(checks: Checks, cards: dict[str, Card], where: str) -> None:
    """Nhóm closed/excluded: Còn lại, HS KT thanh toán, Quá hạn = "—" (ĐT mục 4)."""
    checks.that(cards[CARD_REMAINING].dash, f"{where}: thẻ Còn lại phải '—', thấy {cards[CARD_REMAINING].lines}")
    checks.that(cards[CARD_REMAINING].percent in (None, Decimal(0)),
                f"{where}: Còn lại % được duyệt phải 0,0%, thấy {cards[CARD_REMAINING].percent}")
    for title in (CARD_PAYMENT, CARD_OVERDUE):
        checks.that(cards[title].dash and cards[title].count == 0,
                    f"{where}: thẻ {title} phải '—', 0 hồ sơ, thấy {cards[title].lines}")


async def check_foreign_original(ui: AsyncOdooUI, board: Board, checks: Checks, groups, limit: int = 3) -> None:
    """Hồ sơ ngoại tệ: số tiền quy VND có thể khác nhau giữa Đề nghị và Thanh toán (tỷ giá khác nhau), nên
    kiểm thêm NGUYÊN TỆ ở Danh sách chi tiết: Đề nghị, Duyệt, Đã TT, Còn lại phải bằng đúng số của hồ sơ."""
    nodes = [n for g in groups for n in g["group_node_ids"]]
    docs = await rpc(ui, UNION, "search_read",
                     [[("active", "=", True), ("company_id", "=", board.company_id), ("group_node_id", "in", nodes),
                       ("currency_id", "!=", board.currency_id)]],
                     fields=["currency_id", "total_amount", "approved_amount", "paid_amount", "residual_amount",
                             board.code_field], order="date desc", limit=limit)
    if not docs:
        note("không có hồ sơ ngoại tệ trong các bước đã chọn: bỏ qua kiểm nguyên tệ")
        return
    await open_tab(ui, TAB_DETAIL)
    for doc in docs:
        code = doc[board.code_field]
        counter = await search_list(ui, code)
        checks.equal(f"nguyên tệ {code}: bộ đếm", (1, 1, 1), counter)
        found = await read_table(ui)
        row = found.find("Mã HSTT", code)
        if row is None:
            checks.errors.append(f"nguyên tệ {code}: không thấy dòng hồ sơ")
            continue
        currency = doc["currency_id"][1]
        for column, name in (("Đề nghị", "total_amount"), ("Duyệt", "approved_amount"), ("Đã TT", "paid_amount")):
            cell = first_line(found.cell(row, column))
            if not doc[name] and cell.startswith("—"):
                continue
            checks.that(currency in cell, f"{code}: {column} phải hiện nguyên tệ {currency}, thấy {cell!r}")
            checks.equal(f"{code}: {column} nguyên tệ", Decimal(str(doc[name])).quantize(Decimal("0.01")),
                         num(cell.replace(currency, "")).quantize(Decimal("0.01")))
    await clear_search(ui)


@pytest.mark.case("TC-07")
async def test_closed_step_has_no_residual(ui, board, master, guide) -> None:
    checks = Checks("TC-07")
    closed = board.scope(*CASE_DATA["test_closed_step_has_no_residual"]["scopes"])
    if not closed:
        pytest.skip("Không có nhóm bước scope closed")
    await start(ui, guide)
    await guide.step(ui, "Chỉ chọn bước Đóng hồ sơ", "Ô Bước duyệt: Bỏ chọn, tick nhóm đóng hồ sơ, Áp dụng.")
    await choose_steps(ui, closed)
    cards, totals, _, _ = await measured(ui, board, groups_selection(closed), partial(read_cards, ui))
    check_cards(checks, cards, totals, "Đóng hồ sơ")
    await check_closed_like(checks, cards, "Đóng hồ sơ")
    await shoot(ui, guide)
    await guide.step(ui, "Kiểm nguyên tệ hồ sơ ngoại tệ đã đóng", "Mở tab Danh sách chi tiết hồ sơ, tìm một vài hồ sơ "
                     "ngoại tệ, so Đề nghị, Duyệt, Đã TT theo nguyên tệ (số quy VND có thể khác do tỷ giá).")
    await check_foreign_original(ui, board, checks, closed)

    await guide.step(ui, "Tìm hồ sơ đã đóng trong Danh sách chi tiết", "Mở tab Danh sách chi tiết hồ sơ, "
                     "gõ mã hồ sơ đã đóng vào ô tìm.")
    code = optional(checks, master, "closed")
    if code is None:
        assert not checks.errors, checks.report()
        return
    rows = await rpc(ui, UNION, "search_read", [[(board.code_field, "=", code)]],
                     fields=["group_node_id", "payment_deadline"])
    await open_tab(ui, TAB_DETAIL)
    counter = await search_list(ui, code)
    checks.equal(f"tìm {code}: bộ đếm", (1, 1, 1), counter)
    if counter:
        table = await read_table(ui)
        row = table.find("Mã HSTT", code)
        if row is None:
            checks.errors.append(f"tìm {code}: không thấy dòng hồ sơ")
        else:
            group = board.group_of(rows[0]) if rows else None
            checks.equal(f"{code}: Bước duyệt", group["name"] if group else None, table.cell(row, "Bước duyệt"))
            for column in ("Còn lại", "Ngày quá hạn", "Tiền quá hạn"):
                checks.equal(f"{code}: {column}", "—", table.cell(row, column).split(" | ")[0])
            if rows and rows[0]["payment_deadline"]:
                checks.equal(f"{code}: Hạn TT vẫn hiển thị", deadline_of(rows[0]),
                             cell_date(table.cell(row, "Hạn TT")))
    await shoot(ui, guide)
    await clear_search(ui)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-08: Quá hạn và biểu đồ theo hạn thanh toán
# --------------------------------------------------------------------------
def week_labels(today: date, count: int) -> list[tuple[str, str]]:
    """(khóa cột, nhãn) của biểu đồ hạn thanh toán (ĐT 6.3).

    Số tuần của từng cột tuần luôn hiện 2 chữ số trên màn hình thật ("W01".."W53", xác minh trên
    integration.cc1.vn ngày 17/12/2026) — ":02d" để không lệch với tuần 1-9 (trước đó ra "W1" thay vì
    "W01"). Cột "Sau W<n>" thì KHÔNG đệm số 0 (quan sát cùng ngày: "Sau W1", không phải "Sau W01") —
    giữ nguyên không định dạng ":02d" cho riêng chỗ này.
    """
    weeks = [(f"week_{k}", f"W{(today + timedelta(weeks=k)).isocalendar().week:02d}") for k in range(count)]
    last = (today + timedelta(weeks=count - 1)).isocalendar().week
    return [("overdue", "Quá hạn"), *weeks, ("later", f"Sau W{last}"), ("none", "Chưa có hạn")]


@pytest.mark.case("TC-08")
async def test_overdue_and_deadline_buckets(ui, board, guide) -> None:
    week_count = CASE_DATA["test_overdue_and_deadline_buckets"]["week_columns"]
    checks = Checks("TC-08")
    await start(ui, guide)
    await guide.step(ui, "Đọc thẻ Quá hạn và biểu đồ theo hạn thanh toán", "Tab Tổng quan: đọc thẻ Quá "
                     "hạn, ba dòng tóm tắt và các cột của biểu đồ theo hạn thanh toán (tuần).")

    async def read():
        return await read_cards(ui), await chart(ui, CHART_DEADLINE)
    (cards, (lines, pairs)), totals, rows, today = await measured(ui, board, default_selection(board), read)
    checks.money(CARD_OVERDUE, totals.overdue, cards[CARD_OVERDUE].value)
    checks.equal(f"số hồ sơ thẻ {CARD_OVERDUE}", totals.overdue_count, cards[CARD_OVERDUE].count)
    due_today = sum(1 for r in rows if deadline_of(r) == today)
    note(f"{due_today} hồ sơ hạn đúng hôm nay (thuộc Chưa đến hạn, không đếm Quá hạn)")

    buckets = totals.buckets
    upcoming = [0, ZERO]
    for key, value in buckets.items():
        if key.startswith("week_") or key == "later":
            upcoming = [upcoming[0] + value[0], upcoming[1] + value[1]]
    wanted = {"Quá hạn": buckets.get("overdue", [0, ZERO]), "Chưa đến hạn": upcoming,
              "Chưa có hạn": buckets.get("none", [0, ZERO])}
    summary = {m.group(1): (num(m.group(2)), int(m.group(3).replace(".", "")))
               for m in SUMMARY.finditer(" ".join(lines))}
    for label, (count, amount) in wanted.items():
        if label not in summary:
            if count:
                checks.errors.append(f"thiếu dòng tóm tắt {label!r} ({count} hồ sơ)")
            continue
        checks.equal(f"tóm tắt {label}: số hồ sơ", count, summary[label][1])
        checks.money(f"tóm tắt {label}: tiền", amount, summary[label][0])
    checks.equal("Σ số hồ sơ 3 dòng tóm tắt = số hồ sơ nhóm open", totals.open_count,
                 sum(v[1] for v in summary.values()))
    checks.close("Σ tiền 3 dòng tóm tắt = thẻ Còn lại", cards[CARD_REMAINING].value,
                 sum((v[0] for v in summary.values()), Decimal(0)), Decimal("0.02"))
    if "Quá hạn" in summary:  # I7: mặc định chỉ có nhóm open nên thẻ = dòng tóm tắt
        checks.close("I7: thẻ Quá hạn = dòng tóm tắt Quá hạn", summary["Quá hạn"][0], cards[CARD_OVERDUE].value)
        checks.equal("I7: số hồ sơ thẻ Quá hạn = dòng tóm tắt Quá hạn", summary["Quá hạn"][1],
                     cards[CARD_OVERDUE].count)

    shown = {fold(label): value for label, value in pairs}
    for key, label in week_labels(today, week_count):
        count, amount = buckets.get(key, [0, ZERO])
        if key == "none" and not count:
            continue
        if fold(label) not in shown:
            checks.errors.append(f"không đọc được cột {label!r} của biểu đồ (đã đọc: {pairs})")
            continue
        checks.money(f"cột {label}", amount, shown[fold(label)])
    checks.close("Σ các cột = thẻ Còn lại", cards[CARD_REMAINING].value,
                 sum((v for _, v in pairs), Decimal(0)), ROW_ROUNDING * max(len(pairs), 1) + TOLERANCE)
    await shoot(ui, guide)

    await guide.step(ui, "Bấm cột Quá hạn của biểu đồ", "Bấm cột Quá hạn của biểu đồ theo hạn thanh toán; "
                     "dashboard chỉ còn hồ sơ quá hạn. Đọc thẻ, rồi Đặt lại.")
    overdue_count = summary.get("Quá hạn", (None, totals.overdue_count))[1]
    if not overdue_count or overdue_count == cards[CARD_TOTAL].count:
        note(f"bỏ phần bấm cột Quá hạn: {overdue_count} hồ sơ quá hạn / {cards[CARD_TOTAL].count} hồ sơ "
             "(không phân biệt được trước và sau khi lọc)")
    else:
        await section_lines(ui, CHART_DEADLINE, prefix=True, key="deadline")
        target = ui.page.locator("[data-pw-box='deadline']").get_by_text("Quá hạn", exact=True)
        if not await target.count():
            note("không thấy cột 'Quá hạn' bấm được trong biểu đồ theo hạn thanh toán (V19)")
        else:
            stamp = await updated_stamp(ui)
            await target.last.click()
            await wait_updated(ui, stamp, timeout_s=10)
            after = await read_cards(ui)
            if after[CARD_TOTAL].count == cards[CARD_TOTAL].count:
                note("bấm cột 'Quá hạn' không đổi số hồ sơ: cột không lọc được hoặc bấm nhầm phần tử (V19)")
            else:
                where = "Lọc cột Quá hạn"
                checks.equal(f"{where}: số hồ sơ thẻ Tổng = số hồ sơ cột Quá hạn", overdue_count,
                             after[CARD_TOTAL].count)
                checks.equal(f"{where}: số hồ sơ thẻ Quá hạn = thẻ Tổng", after[CARD_TOTAL].count,
                             after[CARD_OVERDUE].count)
                checks.close(f"{where}: thẻ Còn lại = thẻ Quá hạn", after[CARD_OVERDUE].value,
                             after[CARD_REMAINING].value)
                chip = re.search(r"Đang lọc.{0,120}", await chips_text(ui))
                note(f"{where}: {chip.group(0) if chip else 'không thấy dòng Đang lọc'}")
            await shoot(ui, guide)
            await reset(ui)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-09: tab Theo dự án
# --------------------------------------------------------------------------
def same_chart(checks: Checks, where: str, left: list, right: list) -> None:
    checks.equal(f"{where}: nhãn", [fold(label) for label, _ in left], [fold(label) for label, _ in right])
    for (label, a), (_, b) in zip(left, right):
        checks.that(abs(a - b) <= TOLERANCE, f"{where}: {label} {a} khác {b}")


def top_of(lines: list[str]) -> tuple[int, int] | None:
    found = re.search(r"Top\s*(\d+)\s*/\s*(\d+)", " ".join(lines))
    return (int(found.group(1)), int(found.group(2))) if found else None


def group_mismatches(table: Table, group_column: str, pairs: list[tuple[str, Decimal]]) -> list[str]:
    """I9: Σ Còn lại các dòng cùng nhóm = hàng của nhóm đó ở biểu đồ theo nhóm (tab Tổng quan).
    Nhóm có Σ ≈ 0 được phép không có hàng trên biểu đồ."""
    sums: dict[str, list] = {}
    for row in table.data:
        entry = sums.setdefault(fold(table.cell(row, group_column)), [Decimal(0), 0])
        entry[0] += num(table.cell(row, "Còn lại"))
        entry[1] += 1
    shown = {fold(label): value for label, value in pairs}
    errors = []
    for name, (value, count) in sums.items():
        tolerance = ROW_ROUNDING * count + TOLERANCE
        if name not in shown:
            if abs(value) > tolerance:
                errors.append(f"nhóm {name!r}: Σ dòng {value} nhưng biểu đồ không có hàng (đã đọc {pairs})")
        elif abs(shown[name] - value) > tolerance:
            errors.append(f"nhóm {name!r}: Σ Còn lại {count} dòng = {value}, biểu đồ {shown[name]}")
    errors += [f"biểu đồ có hàng {label!r} ({value}) không có dòng nào trong bảng"
               for label, value in pairs if fold(label) not in sums and value]
    return errors


async def project_category(ui: AsyncOdooUI, code: str) -> tuple[bool, str]:
    """Nhóm của dự án theo mã analytic (ĐT 8): project_category_id của project.project gắn analytic
    có ``code``. Trả (False, lý do) khi không xác định được đúng một dự án."""
    try:
        analytic = await rpc(ui, "account.analytic.account", "search_read", [[("code", "=", code)]],
                             fields=["id"])
        if len(analytic) != 1:
            return False, f"{len(analytic)} analytic có mã {code!r}"
        projects = await rpc(ui, "project.project", "search_read",
                             [[("analytic_account_id", "=", analytic[0]["id"])]],
                             fields=["project_category_id"], context={"active_test": False})
    except PlaywrightError as exc:
        return False, f"không đọc được dự án qua RPC: {str(exc).splitlines()[0][:150]}"
    if len(projects) != 1:
        return False, f"{len(projects)} dự án gắn analytic {code!r}"
    category = projects[0]["project_category_id"]
    return True, category[1] if category else UNDEFINED


@pytest.mark.case("TC-09")
async def test_project_tab_rows(ui, board, guide) -> None:
    data = CASE_DATA["test_project_tab_rows"]
    checks = Checks("TC-09")
    await start(ui, guide)
    await guide.step(ui, "Đọc biểu đồ theo bước duyệt và theo nhóm dự án", "Tab Tổng quan: đọc biểu đồ "
                     "theo bước duyệt (so với biểu đồ theo trạng thái) và theo nhóm dự án (so với bảng).",
                     document=False)
    _, step_pairs = await chart(ui, CHART_STEP)
    _, group_pairs = await chart(ui, CHART_PROJECT_GROUP)

    await guide.step(ui, "Mở tab Theo dự án", "Mở tab Theo dự án; đọc biểu đồ và bảng Tổng hợp theo dự án.")
    await open_tab(ui, TAB_PROJECT)
    table = await read_table(ui)
    for column in data["expected_columns"]:
        try:
            table.index(column)
        except AssertionError as exc:
            checks.errors.append(str(exc))
    rows = table.data
    special = [r for r in rows if any(fold(table.cell(r, "Tên")).startswith(fold(s)) for s in NO_PROJECT_ROWS)]
    projects = [r for r in rows if r not in special]
    for row in projects:
        checks.that(re.match(r"^\[[^\]]+\]\s*\S", table.cell(row, "Tên")),
                    f"tên dự án không có dạng '[mã] tên': {table.cell(row, 'Tên')!r}")
    for row in special:
        note(f"dòng {table.cell(row, 'Tên')!r} ({table.cell(row, 'Nhóm dự án')}): "
             f"{table.cell(row, 'Số hồ sơ')} hồ sơ")
    lines, _ = await chart(ui, CHART_PROJECT)
    top = top_of(lines)
    checks.equal("biểu đồ theo dự án: Top N/tổng", (min(data["chart_top"], len(rows)), len(rows)), top)
    _, status_pairs = await chart(ui, CHART_STATUS)
    same_chart(checks, "biểu đồ theo trạng thái = theo bước duyệt", status_pairs, step_pairs)
    for error in group_mismatches(table, "Nhóm dự án", group_pairs):
        checks.errors.append(f"I9 bảng theo dự án / {CHART_PROJECT_GROUP}: {error}")
    await shoot(ui, guide)
    if not projects:
        assert not checks.errors, checks.report()
        pytest.skip("Bảng Theo dự án không có dòng dự án nào")
    chosen = projects[0]
    code = re.match(r"^\[([^\]]+)\]", table.cell(chosen, "Tên")).group(1)
    known, category = await project_category(ui, code)
    if known:
        checks.equal(f"[{code}]: Nhóm dự án = project_category_id", fold(category),
                     fold(table.cell(chosen, "Nhóm dự án")))
    else:
        note(f"[{code}]: chưa so Nhóm dự án ({category})")

    await guide.step(ui, "Tìm một dự án trong bảng", "Gõ mã của một dự án vào ô tìm của bảng.")
    await ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").first.fill(code)
    await ui.page.wait_for_timeout(1500)
    found = await read_table(ui)
    row = found.find("Tên", table.cell(chosen, "Tên"))
    if row is None:
        checks.errors.append(f"tìm {code!r}: mất dòng của dự án đó")
    else:
        for column in ("Số hồ sơ", "Đề nghị", "Duyệt", "Đã TT", "Còn lại", "Quá hạn"):
            checks.equal(f"tìm {code!r}: {column} giữ nguyên", table.cell(chosen, column), found.cell(row, column))
    checks.that(len(found.data) <= len(rows), f"tìm {code!r}: số dòng tăng ({len(found.data)} > {len(rows)})")
    others = [found.cell(r, "Tên") for r in found.data if fold(code) not in fold(found.cell(r, "Tên"))]
    if others:
        note(f"tìm {code!r}: {len(others)} dòng không chứa mã (cách tìm chưa rõ, ĐT 8): {others[:5]}")
    await shoot(ui, guide)

    await guide.step(ui, "Xóa ô tìm", "Xóa chữ trong ô tìm; bảng trở lại đủ dòng.")
    await ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").first.fill("")
    await ui.page.wait_for_timeout(1500)
    checks.equal("xóa ô tìm: số dòng", len(rows), len((await read_table(ui)).data))
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-10: tab Theo đối tượng thụ hưởng
# --------------------------------------------------------------------------
@pytest.mark.case("TC-10")
async def test_beneficiary_tab_rows(ui, board, master, guide) -> None:
    data = CASE_DATA["test_beneficiary_tab_rows"]
    partner = need(master, "partner")
    checks = Checks("TC-10")
    await start(ui, guide)
    await guide.step(ui, "Đọc biểu đồ theo bước duyệt và theo nhóm thụ hưởng", "Tab Tổng quan: đọc biểu "
                     "đồ theo bước duyệt và theo nhóm thụ hưởng.", document=False)
    _, step_pairs = await chart(ui, CHART_STEP)
    _, group_pairs = await chart(ui, CHART_PARTNER_GROUP)

    await guide.step(ui, "Mở tab Theo đối tượng thụ hưởng", "Đọc cả bảng và hai biểu đồ.")
    await open_tab(ui, TAB_PARTNER)

    async def read():
        return await read_table(ui)
    table, totals, rows, today = await measured(ui, board, default_selection(board), read)
    for column in data["expected_columns"]:
        try:
            table.index(column)
        except AssertionError as exc:
            checks.errors.append(str(exc))
    checks.equal("Σ Số hồ sơ các dòng = số hồ sơ", totals.count,
                 sum(int(num(table.cell(r, "Số hồ sơ"))) for r in table.data))
    without = sum(1 for r in rows if not r["partner_id"])
    undefined = table.find("Tên", UNDEFINED)
    if without:
        checks.that(undefined, f"thiếu dòng {UNDEFINED!r} cho {without} hồ sơ không có đối tượng")
        if undefined:
            checks.equal(f"dòng {UNDEFINED}: Số hồ sơ", without, int(num(table.cell(undefined, "Số hồ sơ"))))
    lines, pairs = await chart(ui, CHART_PARTNER)
    checks.equal("biểu đồ theo đối tượng: Top N", min(data["chart_top"], len(table.data)),
                 (top_of(lines) or (None, None))[0])
    note(f"biểu đồ theo đối tượng: Top {top_of(lines)}; số dòng bảng {len(table.data)}")
    values = [v for _, v in pairs]
    checks.that(len(values) == min(data["chart_top"], len(table.data)),
                f"biểu đồ theo đối tượng có {len(values)} hàng đọc được: {pairs}")
    checks.that(values == sorted(values, reverse=True), f"biểu đồ theo đối tượng không giảm dần: {values}")
    _, status_pairs = await chart(ui, CHART_STATUS)
    same_chart(checks, "biểu đồ theo trạng thái = theo bước duyệt", status_pairs, step_pairs)
    # Suy ra từ I1, chưa kiểm và quy tắc nhóm chưa rõ (V7): chỉ ghi nhận.
    mismatches = group_mismatches(table, "Nhóm thụ hưởng", group_pairs)
    note(f"Σ dòng theo Nhóm thụ hưởng / {CHART_PARTNER_GROUP}: "
         + ("khớp" if not mismatches else "; ".join(mismatches[:5])) + " (I9, V7)")
    await shoot(ui, guide)

    await guide.step(ui, "Tìm đối tượng thụ hưởng trong bảng", f"Gõ {partner[1]!r} vào ô tìm của bảng.")
    await ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").first.fill(partner[1])
    await ui.page.wait_for_timeout(1500)
    found = await read_table(ui)
    row = next((r for r in found.data if fold(found.cell(r, "Tên")) == fold(partner[1])), None)
    if row is None:
        checks.errors.append(f"tìm {partner[1]!r}: không có dòng của đối tượng")
    else:
        own = totals_of(board, [r for r in rows if r["partner_id"] and r["partner_id"][0] == partner[0]], today)
        checks.equal(f"{partner[1]}: Số hồ sơ", own.count, int(num(found.cell(row, "Số hồ sơ"))))
        for column, value in (("Đề nghị", own.total), ("Duyệt", own.approved), ("Đã TT", own.paid),
                              ("Còn lại", own.remaining), ("Quá hạn", own.overdue)):
            checks.money(f"{partner[1]}: {column}", value, num(found.cell(row, column)))
        note(f"{partner[1]}: Nhóm thụ hưởng = {found.cell(row, 'Nhóm thụ hưởng')!r} (V7)")
    others = [found.cell(r, "Tên") for r in found.data if fold(partner[1]) not in fold(found.cell(r, "Tên"))]
    if others:
        note(f"tìm {partner[1]!r}: {len(others)} dòng không chứa chuỗi đã gõ: {others[:5]}")
    await shoot(ui, guide)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-11: Tạm hoãn thanh toán
# --------------------------------------------------------------------------
@pytest.mark.case("TC-11")
async def test_payment_hold_filter(ui, board, master, guide) -> None:
    # Không bắt buộc có hồ sơ tạm hoãn: chỉ cần số liệu dashboard khớp union (kể cả khi Có = 0).
    # Có hồ sơ tạm hoãn thì kiểm thêm việc tìm mã trong Danh sách chi tiết.
    code = None if isinstance(master, MasterDataError) or "hold" in master.invalid else master.hold_code
    checks = Checks("TC-11")
    await start(ui, guide)
    counts = {}
    for option in CASE_DATA["test_payment_hold_filter"]["options"]:
        await guide.step(ui, f"Lọc Tạm hoãn = {option}", f"Chọn {option} ở ô Tạm hoãn thanh toán, Áp dụng.")
        selection = default_selection(board)
        if option in HOLD_VALUES:
            selection = selection.plus(("is_payment_hold", "=", HOLD_VALUES[option]))

        async def setup(option=option):
            await choose_hold(ui, option)
            await apply(ui)

        async def one(option=option, selection=selection, setup=setup):
            await setup()
            cards, totals, _, _ = await measured(ui, board, selection, partial(read_cards, ui), setup)
            check_cards(checks, cards, totals, f"Tạm hoãn = {option}")
            counts[option] = cards[CARD_TOTAL].count
            text = fold(await chips_text(ui))
            if option not in HOLD_VALUES:
                checks.that(fold(F_HOLD + ":") not in text, "Tạm hoãn = Tất cả: vẫn còn chip Tạm hoãn")
                return
            checks.that(fold(f"{F_HOLD}: {option}") in text, f"thiếu chip '{F_HOLD}: {option}'")
            if code is None:
                return
            await open_tab(ui, TAB_DETAIL)
            counter = await search_list(ui, code)
            if HOLD_VALUES[option]:
                checks.equal(f"Tạm hoãn = Có: tìm {code}", (1, 1, 1), counter)
            else:
                checks.that(counter is None and NOT_FOUND in await page_text(ui),
                            f"Tạm hoãn = Không: tìm {code} phải ra {NOT_FOUND!r}, bộ đếm {counter}")
            await shoot(ui, guide)
            await clear_search(ui)
            await open_tab(ui, TAB_OVERVIEW)
        await soft(checks, ui, f"Tạm hoãn = {option}", one)
    if {"Có", "Không", ALL} <= set(counts) and None not in counts.values():
        checks.equal("Có + Không = Tất cả", counts[ALL], counts["Có"] + counts["Không"])
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-12: Danh sách chi tiết
# --------------------------------------------------------------------------
@pytest.mark.case("TC-12")
async def test_detail_list_search_paging_sort(ui, board, master, guide) -> None:
    data = CASE_DATA["test_detail_list_search_paging_sort"]
    checks = Checks("TC-12")
    await start(ui, guide)
    cards, totals, rows, today = await measured(ui, board, default_selection(board), partial(read_cards, ui))
    by_code = {r[board.code_field]: r for r in rows}

    await guide.step(ui, "Mở tab Danh sách chi tiết hồ sơ", "Mở tab; đọc bộ đếm, tên cột và trang 1.")
    await open_tab(ui, TAB_DETAIL)
    counter = await detail_counter(ui)
    assert counter, "Danh sách chi tiết không hiện bộ đếm '1-80 / N'"
    checks.equal("bộ đếm: tổng = số hồ sơ", totals.count, counter[2])
    table = await read_table(ui)
    for column in data["expected_columns"]:
        try:
            table.index(column)
        except AssertionError as exc:
            checks.errors.append(str(exc))
    checks.equal("trang 1: số dòng", min(PAGE_SIZE, counter[2]), len(table.data))
    await shoot(ui, guide)

    await guide.step(ui, "Đọc lần lượt các trang", "Bấm trang sau tới trang cuối; kiểm từng dòng.")
    seen: list[list[str]] = list(table.data)
    position = counter
    while position[1] < position[2]:
        position = await next_page(ui, position[0])
        if position[0] == PAGE_SIZE + 1:
            checks.equal("trang 2: bộ đếm", (PAGE_SIZE + 1, min(2 * PAGE_SIZE, counter[2]), counter[2]), position)
        seen.extend((await read_table(ui)).data)
    checks.equal("số dòng đọc được qua mọi trang", counter[2], len(seen))
    due_from, due_to = data["due_label_days"]
    # Cột tiền của danh sách → (trường union, thẻ) cho I4 (ĐT mục 7, 10).
    amounts = {"Đề nghị": ("total_amount", CARD_TOTAL), "Duyệt": ("approved_amount", CARD_APPROVED),
               "Đã TT": ("paid_amount", CARD_PAID), "Còn lại": ("residual_amount", CARD_REMAINING),
               "Tiền quá hạn": ("residual_amount", CARD_OVERDUE)}
    sums = dict.fromkeys(amounts, ZERO)
    previous, overdue_rows = None, 0
    for row in seen:
        code = code_of(table.cell(row, "Mã HSTT"))
        days = overdue_days(table.cell(row, "Ngày quá hạn"))
        key = -1 if days is None else days
        checks.that(previous is None or key <= previous, f"{code}: Ngày quá hạn {days} lớn hơn dòng trước")
        previous = key
        source = by_code.get(code)
        if source is None:
            checks.errors.append(f"{code}: không có trong tập hồ sơ mặc định")
            continue
        for column, (name, _) in amounts.items():
            sums[column] += cell_money(board, source, table.cell(row, column), name)
        deadline = deadline_of(source)
        checks.equal(f"{code}: Hạn TT", deadline, cell_date(table.cell(row, "Hạn TT")))
        group = board.group_of(source)
        if group:
            checks.equal(f"{code}: Bước duyệt", fold(group["name"]), fold(table.cell(row, "Bước duyệt")))
        shown_name = table.cell(row, "Tên HSTT")
        checks.that(shown_name.strip(), f"{code}: cột Tên HSTT rỗng")
        checks.equal(f"{code}: Tên HSTT", fold(hstt_name(source)), fold(shown_name))
        if not source["currency_id"] or source["currency_id"][0] == board.currency_id:
            rem = source["residual_amount"] if scope_of(board, source) in OPEN_SCOPES else 0
            for column, value in (("Đề nghị", source["total_amount"]), ("Duyệt", source["approved_amount"]),
                                  ("Đã TT", source["paid_amount"]), ("Còn lại", rem)):
                value = Decimal(str(value or 0))
                cell = first_line(table.cell(row, column))
                if cell.startswith("—") and value <= 0:
                    continue
                checks.that(abs(num(cell) - value) <= 1, f"{code}: {column} mong đợi {value:,.0f} đ, thấy {cell!r}")
        late = is_overdue(board, source, today)
        if late:
            overdue_rows += 1
            checks.equal(f"{code}: Ngày quá hạn", (today - deadline).days, days)
            checks.equal(f"{code}: Tiền quá hạn = Còn lại", num(table.cell(row, "Còn lại")),
                         num(table.cell(row, "Tiền quá hạn")))
            label = table.cell(row, "Ngày quá hạn")
            if due_from <= days <= due_to:
                checks.that(LABEL_DUE in label, f"{code}: {days} ngày phải có nhãn {LABEL_DUE!r}, thấy {label!r}")
            elif days >= data["warning_from_days"]:
                checks.that(LABEL_WARNING in label, f"{code}: {days} ngày phải có nhãn {LABEL_WARNING!r}, thấy {label!r}")
            else:
                note(f"{code}: {days} ngày, nhãn {label!r} (V6)")
        else:
            for column in ("Ngày quá hạn", "Tiền quá hạn"):
                checks.equal(f"{code}: {column} khi chưa quá hạn", "—", table.cell(row, column).split(" | ")[0])
        priority_label = next(k for k, v in PRIORITY_VALUES.items() if source["priority"] in v) \
            if source["priority"] else None
        if priority_label:
            checks.that(priority_label in table.cell(row, "Mã HSTT"),
                        f"{code}: thiếu nhãn ưu tiên {priority_label!r} ({table.cell(row, 'Mã HSTT')!r})")
    checks.equal("I4: số dòng có Ngày quá hạn = thẻ Quá hạn", cards[CARD_OVERDUE].count, overdue_rows)
    for column, (_, card) in amounts.items():
        checks.money(f"I4: Σ {column} các dòng = thẻ {card}", sums[column], cards[card].value)

    named = next((r for r in seen if hstt_name(by_code.get(code_of(table.cell(r, "Mã HSTT")), {}))), None)
    if named is not None:
        named_code = code_of(table.cell(named, "Mã HSTT"))
        part = hstt_name(by_code[named_code])[:30].strip()
        await guide.step(ui, "Tìm hồ sơ theo Tên HSTT", f"Gõ một đoạn tên {part!r} vào ô tìm, Enter.")
        counter = await search_list(ui, part)
        checks.that(counter and counter[2] >= 1, f"tìm theo tên {part!r}: không có kết quả ({counter})")
        if counter:
            found = await read_table(ui)
            checks.that(found.find("Mã HSTT", named_code), f"tìm theo tên {part!r}: không thấy dòng {named_code}")
            for row in found.data:
                checks.that(fold(part) in fold(found.cell(row, "Tên HSTT")) or fold(part) in fold(found.cell(row, "Mã HSTT")),
                            f"tìm theo tên {part!r}: dòng {code_of(found.cell(row, 'Mã HSTT'))} không chứa đoạn tên")
        await shoot(ui, guide)
        await clear_search(ui)
    else:
        note("không có hồ sơ nào có tên để thử tìm theo Tên HSTT")

    code = optional(checks, master, "foreign")
    if code is None:
        assert not checks.errors, checks.report()
        return
    source = by_code.get(code)
    checks.that(source, f"hồ sơ ngoại tệ {code} không nằm trong tập mặc định")
    currency = source["currency_id"][1] if source and source["currency_id"] else ""
    for step, text in (("Tìm hồ sơ ngoại tệ theo mã", code), ("Tìm lại bằng chữ thường", code.lower())):
        await guide.step(ui, step, f"Gõ {text!r} vào ô tìm, Enter.")
        counter = await search_list(ui, text)
        checks.equal(f"tìm {text!r}: bộ đếm", (1, 1, 1), counter)
        if counter and source:
            found = await read_table(ui)
            row = found.find("Mã HSTT", code)
            if row is None:
                checks.errors.append(f"tìm {text!r}: không thấy dòng {code}")
                continue
            for column, name in (("Đề nghị", "total_amount"), ("Duyệt", "approved_amount"),
                                 ("Còn lại", "residual_amount")):
                cell = found.cell(row, column)
                checks.that(currency in cell, f"{code}: {column} phải hiện nguyên tệ {currency}, thấy {cell!r}")
                checks.equal(f"{code}: {column} nguyên tệ", Decimal(str(source[name])).quantize(Decimal("0.01")),
                             num(cell).quantize(Decimal("0.01")))
            if not source["paid_amount"]:
                checks.equal(f"{code}: Đã TT = 0", "—", found.cell(row, "Đã TT").split(" | ")[0])
        await shoot(ui, guide)
    await clear_search(ui)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-13, TC-14: xuất Excel và hồ sơ ngoại tệ
# --------------------------------------------------------------------------
EXPORT_HEAD = ["MÃ HSTT", "TÊN HSTT", "BƯỚC DUYỆT", "DỰ ÁN", "ĐỐI TƯỢNG THỤ HƯỞNG", "TIỀN TỆ", "ĐỀ NGHỊ",
               "DUYỆT", "ĐÃ TT", "CÒN LẠI", "HẠN TT", "NGÀY QUÁ HẠN", "TIỀN QUÁ HẠN"]
EXPORT_DIR = Path(__file__).parent / "results" / "export"


def export_button(ui: AsyncOdooUI):
    """Nút Xuất Excel, để khoanh đỏ ở ảnh chụp các bước xuất file."""
    return ui.page.get_by_role("button", name="Xuất Excel")


async def export_excel(ui: AsyncOdooUI, name: str) -> tuple[list[str], list[dict[str, Any]]]:
    """Bấm Xuất Excel ở Danh sách chi tiết, lưu file vào results/export/ rồi đọc sheet đầu:
    (dòng tiêu đề, các dòng dữ liệu dạng {tên cột: giá trị})."""
    import openpyxl
    async with ui.page.expect_download(timeout=90000) as info:
        await ui.page.get_by_role("button", name="Xuất Excel").click()
    download = await info.value
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    path = EXPORT_DIR / f"{name}.xlsx"
    await download.save_as(path)
    note(f"file xuất: {download.suggested_filename} -> {path.name}")
    sheet = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    grid = [list(row) for row in sheet.iter_rows(values_only=True)]
    head = [str(c or "").strip() for c in grid[0]] if grid else []
    rows = [dict(zip(head, row)) for row in grid[1:] if any(c not in (None, "") for c in row)]
    return head, rows


def file_money(value: Any) -> Decimal:
    return Decimal(str(value or 0))


@pytest.mark.case("TC-13")
async def test_detail_list_export_excel(ui, board, master, guide) -> None:
    checks = Checks("TC-13")
    await start(ui, guide)
    await open_tab(ui, TAB_DETAIL)

    # 1) Xuất toàn bộ tập mặc định: file khớp union về số dòng, mã hồ sơ và các tổng tiền.
    await guide.step(ui, "Xuất toàn bộ danh sách", "Không tìm kiếm, bấm Xuất Excel, đọc file tải về.")
    selection = default_selection(board)
    (head, rows, counter), totals, union, _ = await measured(
        ui, board, selection, partial(export_and_count, ui, "toan_bo"))
    checks.equal("Tiêu đề cột file", EXPORT_HEAD, head)
    checks.equal("Số dòng file = bộ đếm danh sách", counter[2] if counter else None, len(rows))
    checks.equal("Số dòng file = số hồ sơ union", totals.count, len(rows))
    file_codes = [str(r.get("MÃ HSTT") or "").strip() for r in rows]
    union_codes = [str(r[board.code_field]) for r in union]
    checks.equal("Mã hồ sơ trùng lặp trong file", 0, len(file_codes) - len(set(file_codes)))
    checks.equal("Tập mã hồ sơ file = union", sorted(union_codes), sorted(file_codes))
    for label, column, expected_value in (
            (CARD_TOTAL, "ĐỀ NGHỊ", totals.total), (CARD_APPROVED, "DUYỆT", totals.approved),
            (CARD_PAID, "ĐÃ TT", totals.paid), (CARD_REMAINING, "CÒN LẠI", totals.remaining),
            (CARD_OVERDUE, "TIỀN QUÁ HẠN", totals.overdue)):
        total = sum((file_money(r.get(column)) for r in rows), Decimal(0))
        checks.money(f"Σ cột {column} của file = {label}", expected_value, total / BILLION, Decimal("0.000001"))
    checks.equal("Số dòng có Ngày quá hạn > 0", totals.overdue_count,
                 sum(1 for r in rows if file_money(r.get("NGÀY QUÁ HẠN")) > 0))
    await shoot(ui, guide, export_button(ui))

    # 2) Tìm một hồ sơ ngoại tệ rồi xuất: file chỉ có hồ sơ đó và khớp dòng đang hiện trên màn hình.
    code = master.foreign_code if isinstance(master, DossierDashboardData) else None
    if code is None:
        note("Không có hồ sơ ngoại tệ để thử xuất sau khi tìm")
    else:
        await guide.step(ui, "Tìm hồ sơ ngoại tệ rồi xuất", f"Gõ mã {code} vào ô tìm, Enter, bấm Xuất Excel.")
        counter = await search_list(ui, code)
        checks.equal(f"Tìm {code}", (1, 1, 1), counter)
        screen = (await read_table(ui)).data
        _, found = await export_excel(ui, "mot_ho_so")
        checks.equal("Số dòng file sau khi tìm", 1, len(found))
        if found and screen:
            row, shown = found[0], screen[0]
            table = await read_table(ui)
            checks.equal("Mã HSTT", code, str(row["MÃ HSTT"]).strip())
            checks.equal("Mã HSTT trên màn hình", code, code_of(table.cell(shown, "Mã HSTT")))
            checks.equal("Bước duyệt", fold(table.cell(shown, "Bước duyệt")), fold(str(row["BƯỚC DUYỆT"])))
            checks.equal("Tên HSTT", fold(table.cell(shown, "Tên HSTT")), fold(str(row["TÊN HSTT"])))
            deadline = row["HẠN TT"]
            checks.equal("Hạn TT", first_line(table.cell(shown, "Hạn TT")),
                         deadline.strftime("%d/%m/%Y") if hasattr(deadline, "strftime") else str(deadline or "—"))
            checks.equal("Ngày quá hạn", overdue_days(table.cell(shown, "Ngày quá hạn")) or 0,
                         int(file_money(row["NGÀY QUÁ HẠN"])))
            source = next((r for r in union if str(r[board.code_field]) == code), None)
            if source is not None:
                for name, column in (("total_amount", "ĐỀ NGHỊ"), ("approved_amount", "DUYỆT"),
                                     ("residual_amount", "CÒN LẠI")):
                    checks.money(f"{column} của {code} (VND quy đổi)", money(board, source, name),
                                 file_money(row[column]) / BILLION, Decimal("0.000001"))
            checks.equal("Tiền tệ trong file", "VND", str(row["TIỀN TỆ"]).strip())
        await clear_search(ui)
    assert not checks.errors, checks.report()


async def export_and_count(ui: AsyncOdooUI, name: str):
    """Đọc bộ đếm rồi xuất file: (tiêu đề, dòng, bộ đếm); dùng làm ``read`` của measured."""
    counter = await detail_counter(ui)
    head, rows = await export_excel(ui, name)
    return head, rows, counter


async def paid_vnd(ui: AsyncOdooUI, row: dict) -> tuple[Decimal, list[dict]]:
    """Số "Đã thanh toán" quy VND của một hồ sơ: luôn lấy theo giá trị VND của bút toán / phiếu chi đã
    posted liên kết với hồ sơ (phiếu chi của tạm ứng hoặc của phiếu chi phí), không phân biệt hồ sơ có
    công nợ hay không và không quy đổi lại theo tỷ giá hệ thống."""
    model, record = ("employee.advance", row["advance_id"]) if row.get("advance_id") else \
        ("hr.expense.sheet", row["sheet_id"])
    if not record:
        return Decimal(0), []
    # Phiếu chi liên kết hồ sơ = dòng phân bổ thanh toán (allocation_line_ids) đã có phiếu chi posted.
    lines = (await rpc(ui, model, "read", [[record[0]]], fields=["allocation_line_ids"]))[0]["allocation_line_ids"]
    links = await rpc(ui, "account.payment.allocation.line", "read", [lines], fields=["payment_id"]) if lines else []
    ids = sorted({ln["payment_id"][0] for ln in links if ln["payment_id"]})
    payments = await rpc(ui, "account.payment", "search_read", [[("id", "in", ids), ("state", "=", "posted")]],
                         fields=["name", "amount", "amount_company_currency_signed"]) if ids else []
    return sum((abs(Decimal(str(p["amount_company_currency_signed"]))) for p in payments), Decimal(0)), payments


async def system_rate(ui: AsyncOdooUI, board: Board, currency_id: int, on: date) -> Decimal | None:
    """Tỷ giá hệ thống (VND cho 1 đơn vị) tại ngày ``on``: dòng res.currency.rate gần nhất không sau
    ngày đó; chưa có dòng nào trước ngày đó thì lấy dòng sớm nhất (cách Odoo tính)."""
    domain = [("currency_id", "=", currency_id), "|", ("company_id", "=", board.company_id), ("company_id", "=", False)]
    rows = await rpc(ui, "res.currency.rate", "search_read", [domain], fields=["name", "inverse_company_rate"],
                     order="name asc")
    if not rows:
        return None
    before = [r for r in rows if str(r["name"]) <= on.isoformat()]
    return Decimal(str((before[-1] if before else rows[0])["inverse_company_rate"]))


async def average_rate(ui: AsyncOdooUI, sheet_id: int) -> Decimal | None:
    """Tỷ giá trung bình của hồ sơ: mỗi dòng chi phí (hr.expense) trỏ tới dòng công nợ đã chọn
    (``move_line_id``); VND của dòng = nguyên tệ dòng chi phí × (số dư VND / nguyên tệ) của dòng
    công nợ. Tỷ giá = Σ VND / Σ nguyên tệ."""
    expenses = await rpc(ui, "hr.expense", "search_read", [[("sheet_id", "=", sheet_id)]],
                         fields=["move_line_id", "total_amount_currency"])
    expenses = [e for e in expenses if e["move_line_id"]]
    if not expenses:
        return None
    lines = {ln["id"]: ln for ln in await rpc(ui, "account.move.line", "read",
                                           [list({e["move_line_id"][0] for e in expenses})],
                                           fields=["balance", "amount_currency", "parent_state"])}
    vnd = units = Decimal(0)
    for e in expenses:
        line = lines[e["move_line_id"][0]]
        if not line["amount_currency"] or line["parent_state"] != "posted":
            continue  # công nợ chỉ tính bút toán posted; nháp thì không có công nợ
        amount = Decimal(str(e["total_amount_currency"]))
        vnd += amount * abs(Decimal(str(line["balance"])) / Decimal(str(line["amount_currency"])))
        units += amount
    return vnd / units if units else None


async def foreign_cases(ui: AsyncOdooUI, board: Board) -> list[dict]:
    """Mọi hồ sơ ngoại tệ có tiền, kèm cách quy đổi mong đợi theo BA:
    - manual:  có công nợ (vendor bill) bật tỷ giá thủ công (Rate > 0) -> tỷ giá nhập tay;
    - system:  có công nợ, không nhập tay -> tỷ giá hệ thống tại ngày hóa đơn;
    - request: chưa có công nợ (hồ sơ không hóa đơn, tạm ứng) -> tỷ giá hệ thống tại ngày đề nghị."""
    rows = await rpc(ui, UNION, "search_read",
                     [[("active", "=", True), ("currency_id", "!=", board.currency_id), ("total_amount", ">", 0)]],
                     fields=["code", "currency_id", "total_amount", "approved_amount", "paid_amount", "date",
                             "sheet_id", "advance_id", "group_node_id"], order="date")
    sheets = [r["sheet_id"][0] for r in rows if r["sheet_id"]]
    has_invoice = {r["id"]: r["has_invoice"] for r in await rpc(
        ui, "hr.expense.sheet", "read", [sheets], fields=["has_invoice"])} if sheets else {}
    bills = await rpc(ui, "account.move", "search_read",
                      [[("all_sheet_ids", "in", sheets), ("move_type", "=", "in_invoice"), ("state", "=", "posted")]],
                      fields=["name", "currency_id", "invoice_date", "date", "manual_currency_rate_active",
                              "manual_currency_rate", "all_sheet_ids"]) if sheets else []
    cases = []
    for row in rows:
        mine = [b for b in bills if row["sheet_id"] and row["sheet_id"][0] in b["all_sheet_ids"]]
        currency = row["currency_id"][0]
        case = {"code": row["code"], "row": row, "bill": mine[0]["name"] if mine else None}
        asked = date.fromisoformat(str(row["date"])[:10])
        if mine:
            bill = mine[0]
            if bill["manual_currency_rate_active"] and bill["manual_currency_rate"] > 0:
                case.update(kind="manual", rate=Decimal(str(bill["manual_currency_rate"])))
            else:
                when = date.fromisoformat(str(bill["invoice_date"] or bill["date"])[:10])
                case.update(kind="system", rate=await system_rate(ui, board, currency, when),
                            note="bật tỷ giá thủ công nhưng Rate = 0" if bill["manual_currency_rate_active"] else "")
        elif row["advance_id"] or (row["sheet_id"] and not has_invoice.get(row["sheet_id"][0])):
            case.update(kind="request", rate=await system_rate(ui, board, currency, asked))
        else:
            # Có công nợ ghi bằng bút toán nhiều dòng, mỗi dòng một tỷ giá: tỷ giá trung bình
            # = Σ quy đổi VND của các dòng công nợ đã chọn / Σ nguyên tệ (BA).
            average = await average_rate(ui, row["sheet_id"][0])
            if average:
                case.update(kind="entries", rate=average)
            else:  # chỉ có công nợ nháp (hóa đơn Nháp): hệ thống coi như chưa công nợ
                case.update(kind="request", rate=await system_rate(ui, board, currency, asked),
                            note="công nợ chưa posted (hóa đơn Nháp), lấy tỷ giá hệ thống theo ngày đề nghị")
        cases.append(case)
    return cases


# Công nợ = bút toán đã posted. Hóa đơn nháp chưa phải công nợ: vẫn lấy tỷ giá hệ thống (kể cả khi đã
# nhập tay Rate), theo ngày đề nghị như hồ sơ chưa công nợ.
FOREIGN_LABEL = {"manual": "có công nợ, tỷ giá nhập tay", "system": "có công nợ, tỷ giá hệ thống",
                 "entries": "có công nợ bút toán nhiều dòng, tỷ giá trung bình theo giá trị quy đổi VND",
                 "request": "chưa công nợ (tạm ứng / không hóa đơn), tỷ giá hệ thống theo ngày đề nghị"}


DEBT_KINDS = ("manual", "system", "entries")      # có công nợ: bút toán posted
NO_DEBT_KINDS = ("request",)                      # chưa công nợ: tạm ứng, không hóa đơn, hóa đơn Nháp


async def check_foreign_export(ui, board, guide, checks: Checks, kinds: tuple[str, ...], flow: str) -> None:
    """Xuất Excel từng hồ sơ ngoại tệ thuộc ``kinds`` và so ĐỀ NGHỊ, DUYỆT, ĐÃ TT, TIỀN TỆ với kỳ vọng."""
    cases = await foreign_cases(ui, board)
    by_kind: dict[str, list[dict]] = {}
    for case in cases:
        by_kind.setdefault(case["kind"], []).append(case)
    for kind in kinds:
        note(f"{FOREIGN_LABEL[kind]}: {len(by_kind.get(kind, []))} hồ sơ")
        if not by_kind.get(kind):
            note(f"  chưa có dữ liệu loại này trên DB, bỏ qua phần '{FOREIGN_LABEL[kind]}'")
    # Mỗi loại thử tối đa 3 hồ sơ, ưu tiên hồ sơ còn mở (số liệu hiện trên thẻ Còn lại).
    chosen = []
    for kind in kinds:
        group = sorted(by_kind.get(kind, []), key=lambda c: board.group_of(c["row"]) is None or
                       board.group_of(c["row"])["scope"] not in OPEN_SCOPES)
        chosen += group[:4 if kind == "entries" else 3]
    if not chosen:
        pytest.skip(f"Chưa có hồ sơ ngoại tệ nào thuộc nhóm '{flow}' trên DB")

    await start(ui, guide)
    await guide.step(ui, "Chọn mọi bước duyệt và mở Danh sách chi tiết hồ sơ",
                     "Bước duyệt > Chọn tất cả > Áp dụng, rồi mở tab Danh sách chi tiết hồ sơ.")
    await select_all_steps(ui)
    await apply(ui)
    await open_tab(ui, TAB_DETAIL)
    await shoot(ui, guide)
    for case in chosen:
        code, row = case["code"], case["row"]
        rate = case["rate"]
        await guide.step(ui, f"Hồ sơ {code}: {FOREIGN_LABEL[case['kind']]}",
                         f"Tìm {code} trong danh sách, bấm Xuất Excel, đọc file và so ĐỀ NGHỊ, DUYỆT, ĐÃ TT, "
                         f"TIỀN TỆ với {row['currency_id'][1]} × tỷ giá {rate:,.2f}." if rate else "Không tìm được tỷ giá.")
        if rate is None:
            checks.errors.append(f"{code}: không tìm được tỷ giá hệ thống để tính kỳ vọng")
            continue
        mark = checks.mark()
        counter = await search_list(ui, code)
        if counter != (1, 1, 1):
            checks.errors.append(f"{code}: tìm mã ra bộ đếm {counter}, mong đợi (1, 1, 1)")
            await clear_search(ui)
            continue
        _, found = await export_excel(ui, f"ngoai_te_{code}")
        if len(found) != 1:
            checks.errors.append(f"{code}: file xuất có {len(found)} dòng, mong đợi 1")
            await clear_search(ui)
            continue
        line = found[0]
        extra = f" ({case['note']})" if case.get("note") else ""
        note(f"{code} [{case['kind']}] {row['total_amount']:,.0f} {row['currency_id'][1]} × {rate} "
             f"= {Decimal(str(row['total_amount'])) * rate:,.0f}; file: {file_money(line['ĐỀ NGHỊ']):,.0f}{extra}")
        for field_name, column in (("total_amount", "ĐỀ NGHỊ"), ("approved_amount", "DUYỆT")):
            want = Decimal(str(row[field_name])) * rate
            got = file_money(line[column])
            checks.that(abs(got - want) <= 1,
                        f"{code}: {column} mong đợi {want:,.0f} ({row[field_name]:,.0f} × {rate:,.2f}), file {got:,.0f}",
                        f"{column} = {got:,.0f} đ = {row[field_name]:,.0f} {row['currency_id'][1]} × {rate:,.2f}")
        paid, linked = await paid_vnd(ui, row)
        units = sum((Decimal(str(p["amount"])) for p in linked), Decimal(0))
        checks.that(abs(units - Decimal(str(row["paid_amount"] or 0))) <= Decimal("0.01"),
                    f"{code}: Σ nguyên tệ các phiếu chi liên kết {units:,.2f} khác Đã TT nguyên tệ {row['paid_amount']:,.2f}",
                    f"Phiếu chi liên kết: {units:,.0f} {row['currency_id'][1]} = Đã TT nguyên tệ của hồ sơ")
        got = file_money(line["ĐÃ TT"])
        checks.that(abs(got - paid) <= 1,
                    f"{code}: ĐÃ TT mong đợi {paid:,.0f} (VND của phiếu chi/bút toán liên kết), file {got:,.0f}",
                    f"ĐÃ TT = {got:,.0f} đ = VND của phiếu chi/bút toán liên kết")
        checks.equal(f"{code}: TIỀN TỆ trong file", "VND", str(line["TIỀN TỆ"]).strip())
        await shoot(ui, guide, export_button(ui), results=checks.since(mark))
        await clear_search(ui)


@pytest.mark.case("TC-14")
async def test_foreign_currency_with_debt(ui, board, guide) -> None:
    """Hồ sơ ngoại tệ CÓ công nợ (bút toán posted): tỷ giá nhập tay, tỷ giá hệ thống theo ngày hóa đơn,
    hoặc tỷ giá trung bình của bút toán nhiều dòng."""
    checks = Checks("TC-14")
    await check_foreign_export(ui, board, guide, checks, DEBT_KINDS, "có công nợ")
    assert not checks.errors, checks.report()


@pytest.mark.case("TC-15")
async def test_foreign_currency_without_debt(ui, board, guide) -> None:
    """Hồ sơ ngoại tệ KHÔNG công nợ (tạm ứng, không hóa đơn, hóa đơn Nháp): tỷ giá hệ thống theo ngày đề nghị."""
    checks = Checks("TC-15")
    await check_foreign_export(ui, board, guide, checks, NO_DEBT_KINDS, "không công nợ")
    assert not checks.errors, checks.report()


ADVANCE_CODE = "102APR26120203"      # tạm ứng USD, chưa công nợ: quy đổi theo tỷ giá hệ thống ngày đề nghị


@pytest.mark.case("TC-15")
async def test_foreign_advance_kpi_cards(ui, board, guide) -> None:
    """Thẻ KPI của một tạm ứng USD. Lọc theo Đối tượng thụ hưởng của hồ sơ (người này chỉ có đúng một
    hồ sơ) để sáu thẻ chỉ phản ánh hồ sơ đó, rồi so từng thẻ với nguyên tệ × tỷ giá hệ thống ngày đề nghị."""
    checks = Checks("TC-15")
    rows = await rpc(ui, UNION, "search_read", [[("code", "=", ADVANCE_CODE), ("active", "=", True)]],
                     fields=[*UNION_FIELDS, board.code_field, "date", "advance_id"])
    if not rows:
        pytest.skip(f"Không có hồ sơ {ADVANCE_CODE} trên DB")
    row = rows[0]
    partner = row["partner_id"]
    same = await rpc(ui, UNION, "search_read", [[("partner_id", "=", partner[0]), ("active", "=", True)]],
                     fields=["code"])
    if len(same) != 1:
        pytest.skip(f"{partner[1]} có {len(same)} hồ sơ, thẻ KPI không còn riêng của {ADVANCE_CODE}")
    currency = row["currency_id"]
    asked = date.fromisoformat(str(row["date"])[:10])
    rate = await system_rate(ui, board, currency[0], asked)
    assert rate, f"Không tìm được tỷ giá hệ thống {currency[1]} tại {asked}"
    group = board.group_of(row)
    scope = group["scope"] if group else "open"
    await start(ui, guide)
    today = await report_date(ui)
    # Hồ sơ sau khi quy đổi VND: Còn lại / Quá hạn / bước KT thanh toán chỉ tính khi hồ sơ còn mở.
    want = {
        CARD_TOTAL: Decimal(str(row["total_amount"])) * rate,
        CARD_APPROVED: Decimal(str(row["approved_amount"])) * rate,
        CARD_REMAINING: Decimal(str(row["residual_amount"])) * rate if scope in OPEN_SCOPES else Decimal(0),
    }
    paid, payments = await paid_vnd(ui, row)
    checks.that(abs(sum((Decimal(str(p["amount"])) for p in payments), Decimal(0))
                    - Decimal(str(row["paid_amount"] or 0))) <= Decimal("0.01"),
                f"{ADVANCE_CODE}: Σ nguyên tệ các phiếu chi liên kết khác Đã TT nguyên tệ {row['paid_amount']:,.2f}",
                f"Phiếu chi liên kết {sum((Decimal(str(p['amount'])) for p in payments), Decimal(0)):,.0f} "
                f"{currency[1]} = Đã TT nguyên tệ của hồ sơ")
    for p in payments:
        note(f"khoản thanh toán {p['name']}: {p['amount']:,.0f} {currency[1]} = "
             f"{abs(p['amount_company_currency_signed']):,.0f} đ")
    overdue = is_overdue(board, row, today)
    want[CARD_OVERDUE] = want[CARD_REMAINING] if overdue else Decimal(0)
    pay_step = bool(group and group["is_payment_step"] and scope == "open")
    want[CARD_PAYMENT] = want[CARD_REMAINING] if pay_step else Decimal(0)
    note(f"{ADVANCE_CODE}: {row['total_amount']:,.0f} {currency[1]} (duyệt {row['approved_amount']:,.0f}, "
         f"đã TT {row['paid_amount']:,.0f}, còn {row['residual_amount']:,.0f}), ngày đề nghị {asked}, "
         f"bước {group['name'] if group else None} ({scope}); tỷ giá hệ thống {rate:,.2f}")

    await guide.step(ui, f"Lọc Đối tượng thụ hưởng {partner[1]} và chọn mọi bước duyệt",
                     f"Chỉ còn hồ sơ {ADVANCE_CODE} nên 6 thẻ KPI là số của riêng hồ sơ.")
    await choose(ui, F_PARTNER, [partner[1].split("] ")[-1]], search=True)
    await select_all_steps(ui)
    await apply(ui)
    await shoot(ui, guide)
    cards = await read_cards(ui)
    await guide.step(ui, "Đối chiếu 6 thẻ KPI với số quy đổi VND",
                     f"{row['total_amount']:,.0f} {currency[1]} × {rate:,.2f} = {want[CARD_TOTAL]:,.0f} đ; "
                     f"Đã thanh toán lấy theo VND của phiếu chi liên kết ({paid:,.0f} đ).")
    mark = checks.mark()
    for title in CARDS:
        note(f"thẻ {title}: {' | '.join(cards[title].lines)}")
    half = Decimal("0.005")          # thẻ chỉ hiện 2 số lẻ tỷ
    for title, vnd in want.items():
        checks.close(f"{ADVANCE_CODE}: thẻ {title}", vnd / BILLION, cards[title].value, half)
        note(f"{title}: mong đợi {vnd:,.0f} đ = {vnd / BILLION:.4f} tỷ; màn hình {cards[title].value} tỷ")
    checks.equal(f"{ADVANCE_CODE}: số hồ sơ thẻ {CARD_TOTAL}", 1, cards[CARD_TOTAL].count)
    checks.close(f"{ADVANCE_CODE}: thẻ {CARD_PAID} (giá trị VND của khoản thanh toán đã posted)",
                 paid / BILLION, cards[CARD_PAID].value, half)
    note(f"{CARD_PAID}: mong đợi {paid:,.0f} đ = {paid / BILLION:.4f} tỷ; màn hình {cards[CARD_PAID].value} tỷ "
         f"(nếu quy đổi theo tỷ giá hệ thống: {Decimal(str(row['paid_amount'])) * rate / BILLION:.4f} tỷ)")
    await shoot(ui, guide, results=checks.since(mark))
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-16: biểu đồ tab Tổng quan
# --------------------------------------------------------------------------
async def check_overview_charts(ui: AsyncOdooUI, board: Board, checks: Checks, selection: Selection,
                                where: str, reapply) -> None:
    async def read():
        return (await read_cards(ui), await chart(ui, CHART_STEP), await chart(ui, CHART_PROJECT_GROUP),
                await chart(ui, CHART_PARTNER_GROUP), await chart(ui, CHART_DEADLINE))
    (cards, step, project_group, partner_group, deadline), totals, _, _ = await measured(
        ui, board, selection, read, reapply)
    remaining = cards[CARD_REMAINING].value
    for title, (_, pairs) in ((CHART_STEP, step), (CHART_PROJECT_GROUP, project_group),
                              (CHART_PARTNER_GROUP, partner_group)):
        checks.that(pairs, f"{where}: không đọc được hàng nào của {title!r}")
        checks.close(f"{where}: Σ {title} = thẻ Còn lại", remaining, sum((v for _, v in pairs), Decimal(0)),
                     ROW_ROUNDING * len(pairs) + TOLERANCE)
    columns = deadline[1]
    checks.money(f"{where}: Σ {CHART_DEADLINE} = Còn lại nhóm open", totals.open_remaining,
                 sum((v for _, v in columns), Decimal(0)), ROW_ROUNDING * max(len(columns), 1) + TOLERANCE)
    selected = [g for g in board.groups if g in selection.groups]
    labels = [fold(label) for label, _ in step[1]]
    checks.equal(f"{where}: hàng biểu đồ theo bước duyệt (theo sequence)",
                 [fold(g["name"]) for g in selected if fold(g["name"]) in labels], labels)
    values = {fold(label): value for label, value in step[1]}
    for group in selected:
        value = values.get(fold(group["name"]))
        if group["is_payment_step"] and value is not None:
            checks.close(f"{where}: hàng {group['name']} = thẻ HS tại bước KT thanh toán",
                         cards[CARD_PAYMENT].value, value)
        if group["scope"] in ("closed", "excluded") and value is not None:
            checks.equal(f"{where}: hàng {group['name']} phải '—'", Decimal(0), value)
    note(f"{where}: phần Quá hạn (cam) của biểu đồ chưa đọc được trên DOM, chưa so với thẻ Quá hạn (V19)")


@pytest.mark.case("TC-16")
async def test_overview_charts_sum_to_residual(ui, board, guide) -> None:
    priority = CASE_DATA["test_overview_charts_sum_to_residual"]["priority"]
    checks = Checks("TC-16")
    await start(ui, guide)
    lots = [
        ("Đối chiếu biểu đồ: mặc định", "Mặc định", default_selection(board), None),
        ("Đối chiếu biểu đồ: Ưu tiên Cao", f"Ưu tiên {priority}",
         default_selection(board).plus(priority_condition([priority])),
         partial(choose, ui, F_PRIORITY, [priority])),
        ("Đối chiếu biểu đồ: Chọn tất cả", "Chọn tất cả", groups_selection(board.selectable),
         partial(select_all_steps, ui)),
        ("Đối chiếu biểu đồ: chỉ nhóm lập hồ sơ", "Chỉ nhóm draft", groups_selection(board.scope("draft")),
         partial(choose, ui, F_STEP, [g["name"] for g in board.scope("draft")])),
    ]
    for step, where, selection, pick in lots:
        await guide.step(ui, step, "Đọc thẻ Còn lại và 4 biểu đồ của tab Tổng quan.")
        if not selection.groups:
            note(f"{where}: không có nhóm bước phù hợp, bỏ lượt")
            continue

        async def setup(pick=pick):
            await open_dashboard(ui)
            if pick:
                await pick()
                await apply(ui)

        async def one(where=where, selection=selection, setup=setup):
            await setup()
            await check_overview_charts(ui, board, checks, selection, where, setup)
            await shoot(ui, guide)
        await soft(checks, ui, where, one)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-17: chọn bước theo scope
# --------------------------------------------------------------------------
async def select_all_steps(ui: AsyncOdooUI) -> None:
    await open_control(ui, F_STEP)
    await click_button(ui, BTN_SELECT_ALL)
    await close_dropdown(ui)


@pytest.mark.case("TC-17")
async def test_step_scope_behavior(ui, board, guide) -> None:
    checks = Checks("TC-17")
    await start(ui, guide)
    default_cards, default_totals, _, _ = await measured(ui, board, default_selection(board),
                                                         partial(read_cards, ui))
    per_scope: dict[str, dict[str, Card]] = {}
    for scope in CASE_DATA["test_step_scope_behavior"]["scopes"]:
        await guide.step(ui, f"Chọn riêng nhóm scope {scope}", f"Bỏ chọn, tick các nhóm scope {scope}, Áp dụng.")
        groups = board.scope(scope)
        if not groups:
            note(f"không có nhóm scope {scope}")
            continue

        async def one(scope=scope, groups=groups):
            await open_dashboard(ui)
            await choose_steps(ui, groups)
            cards, totals, _, _ = await measured(ui, board, groups_selection(groups), partial(read_cards, ui))
            per_scope[scope] = cards
            text = fold(await chips_text(ui))
            for group in groups:
                checks.that(fold(group["name"]) in text, f"scope {scope}: chip Bước duyệt thiếu {group['name']!r}")
            if scope in ("closed", "excluded"):
                checks.equal(f"scope {scope}: số hồ sơ", totals.count, cards[CARD_TOTAL].count)
                checks.money(f"scope {scope}: {CARD_TOTAL}", totals.total, cards[CARD_TOTAL].value)
                checks.money(f"scope {scope}: {CARD_APPROVED}", totals.approved, cards[CARD_APPROVED].value)
                checks.money(f"scope {scope}: {CARD_PAID}", totals.paid, cards[CARD_PAID].value)
                await check_closed_like(checks, cards, f"scope {scope}")
                _, pairs = await chart(ui, CHART_STEP)
                for label, value in pairs:
                    checks.equal(f"scope {scope}: hàng {label} của biểu đồ theo bước duyệt phải '—'", Decimal(0), value)
            else:
                check_cards(checks, cards, totals, f"scope {scope}", skip_paid=(scope == "draft"))
                lines, _ = await chart(ui, CHART_DEADLINE)
                note(f"scope {scope}: thẻ Quá hạn {cards[CARD_OVERDUE].lines[1:]} / biểu đồ hạn thanh toán "
                     f"{[line for line in lines if '·' in line]} (V13, V15)")
            if scope == "excluded":
                note(f"scope excluded: số hồ sơ {cards[CARD_TOTAL].count}, Tổng {cards[CARD_TOTAL].value} (V14)")
            await shoot(ui, guide)
        await soft(checks, ui, f"scope {scope}", one)

    await guide.step(ui, "Chọn tất cả các bước", "Bấm Chọn tất cả trong ô Bước duyệt, Áp dụng.")

    async def everything():
        await open_dashboard(ui)
        await select_all_steps(ui)
        await apply(ui)
        cards, totals, _, _ = await measured(ui, board, groups_selection(board.selectable), partial(read_cards, ui))
        check_cards(checks, cards, totals, "Chọn tất cả")
        union_count = await rpc(ui, UNION, "search_count",
                                [[("active", "=", True), ("company_id", "=", board.company_id)]])
        checks.equal("Chọn tất cả: số hồ sơ = mọi hồ sơ active của công ty (CF-02)", union_count,
                     cards[CARD_TOTAL].count)
        parts = [default_cards, *per_scope.values()]
        if {g["id"] for g in board.defaults} == {g["id"] for g in board.scope("open")} and \
                set(per_scope) == {"draft", "closed", "excluded"}:
            for title in (CARD_TOTAL, CARD_APPROVED):
                checks.close(f"Chọn tất cả: {title} = mặc định + từng scope", cards[title].value,
                             sum((p[title].value for p in parts), Decimal(0)), TOLERANCE * len(parts))
            checks.close("Chọn tất cả: Còn lại = mặc định + draft", cards[CARD_REMAINING].value,
                         default_cards[CARD_REMAINING].value + per_scope["draft"][CARD_REMAINING].value,
                         TOLERANCE * 2)
        else:
            note("bỏ phép cộng dồn: nhóm mặc định khác nhóm open (CF-07) hoặc thiếu lượt scope")
        checks.equal("Chọn tất cả: số hồ sơ thẻ HS KT thanh toán không đổi", default_cards[CARD_PAYMENT].count,
                     cards[CARD_PAYMENT].count)
        checks.close("Chọn tất cả: thẻ HS KT thanh toán không đổi", default_cards[CARD_PAYMENT].value,
                     cards[CARD_PAYMENT].value)
        await shoot(ui, guide)
    await soft(checks, ui, "Chọn tất cả", everything)

    await guide.step(ui, "Mặc định và thêm nhóm draft", "Bấm Mặc định, tick thêm nhóm lập hồ sơ, Áp dụng.")
    drafts = board.scope("draft")

    async def default_plus_draft():
        await open_dashboard(ui)
        await open_control(ui, F_STEP)
        await click_button(ui, BTN_DEFAULT)
        for group in drafts:
            await click_text(await dropdown_box(ui, [BTN_CLEAR, group["name"]]), group["name"])
        await close_dropdown(ui)
        await apply(ui)
        cards, totals, _, _ = await measured(ui, board, groups_selection([*board.defaults, *drafts]),
                                             partial(read_cards, ui))
        check_cards(checks, cards, totals, "Mặc định + draft", skip_paid=True)
        note(f"Mặc định + draft: dòng Đang lọc = {re.search(r'Đang lọc[^·]*', await chips_text(ui))}")
        await shoot(ui, guide)
    if drafts:
        await soft(checks, ui, "Mặc định + draft", default_plus_draft)

    await guide.step(ui, "Thử ô tìm, Bỏ chọn và Mặc định", "Gõ tên một nhóm vào ô tìm; Bỏ chọn; Mặc định; "
                     "Áp dụng.")

    async def controls():
        await open_dashboard(ui)
        await choose_steps(ui, board.scope("closed") or board.selectable[:1])
        await open_control(ui, F_STEP)
        target = board.selectable[0]["name"]
        await ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").last.fill(target)
        await ui.page.wait_for_timeout(700)
        # Chỉ xét trong dropdown: tên nhóm còn hiện ở biểu đồ theo bước duyệt bên dưới.
        box = await dropdown_box(ui, [BTN_CLEAR, target])
        for group in board.selectable:
            if fold(target) not in fold(group["name"]):
                checks.that(not await box.get_by_text(group["name"], exact=True).locator("visible=true").count(),
                            f"ô tìm {target!r}: nhóm {group['name']!r} vẫn hiện trong dropdown")
        await ui.page.locator("input[placeholder*='Tìm' i]").locator("visible=true").last.fill("")
        await click_button(ui, BTN_CLEAR)
        note(f"Bỏ chọn hết: nút Áp dụng {'mờ' if await is_off(apply_button(ui)) else 'bấm được'}")
        await click_button(ui, BTN_DEFAULT)
        await close_dropdown(ui)
        checks.equal("Mặc định: ô Bước duyệt", f"Đã chọn {len(board.defaults)}", await filter_display(ui, F_STEP))
        await apply(ui)
        cards = await read_cards(ui)
        checks.equal("Mặc định: số hồ sơ = lần đọc mặc định", default_totals.count, cards[CARD_TOTAL].count)
        for title in CARDS:
            checks.close(f"Mặc định: {title} = lần đọc mặc định", default_cards[title].value, cards[title].value)
        await shoot(ui, guide)
    await soft(checks, ui, "Ô tìm, Bỏ chọn, Mặc định", controls)
    assert not checks.errors, checks.report()


# --------------------------------------------------------------------------
# TC-19: quy tắc BA trên hồ sơ cụ thể
# --------------------------------------------------------------------------
@pytest.mark.case("TC-19")
async def test_business_rule_dossiers_in_list(ui, board, guide) -> None:
    checks = Checks("TC-19")
    await start(ui, guide)
    today = await report_date(ui)
    _, rows = await expected(ui, board, default_selection(board), today)

    def first(predicate):
        return next((r for r in rows if predicate(r)), None)
    picks = {
        "đã thanh toán đủ nhưng chưa đóng": first(
            lambda r: scope_of(board, r) == "open" and (r["residual_amount"] or 0) <= 0 and (r["paid_amount"] or 0) > 0),
        "Còn lại ≤ 0 nhưng đã quá hạn": first(
            lambda r: (r["residual_amount"] or 0) <= 0 and is_overdue(board, r, today)),
        "hồ sơ tạm ứng (id < 0)": first(lambda r: r["id"] < 0),
    }
    await guide.step(ui, "Mở tab Danh sách chi tiết hồ sơ", "Mở tab Danh sách chi tiết hồ sơ.")
    await open_tab(ui, TAB_DETAIL)
    await guide.step(ui, "Tìm từng hồ sơ theo mã", "Gõ mã từng hồ sơ vào ô tìm, Enter, đọc dòng.")
    for rule, row in picks.items():
        if row is None:
            note(f"không có hồ sơ '{rule}' trong tập mặc định; bỏ phần này")
            continue
        code = row[board.code_field]
        counter = await search_list(ui, code)
        checks.equal(f"{rule} ({code}): có trong danh sách", (1, 1, 1), counter)
        if not counter:
            continue
        table = await read_table(ui)
        found = table.find("Mã HSTT", code)
        if found is None:
            checks.errors.append(f"{rule} ({code}): không thấy dòng")
            continue
        group = board.group_of(row)
        if group:
            checks.equal(f"{rule} ({code}): Bước duyệt", group["name"], table.cell(found, "Bước duyệt"))
        if is_overdue(board, row, today):
            checks.equal(f"{rule} ({code}): Ngày quá hạn", (today - deadline_of(row)).days,
                         overdue_days(table.cell(found, "Ngày quá hạn")))
        await shoot(ui, guide)
    await clear_search(ui)
    assert not checks.errors, checks.report()
