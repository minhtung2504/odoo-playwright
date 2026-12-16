"""Đối chiếu Báo cáo hiệu quả xây lắp với dữ liệu gốc (xb.cons.kpi.performance.report).

Run it directly to watch it run headed:  python tests/bao_cao_hieu_qua_xay_lap/test_bao_cao_hieu_qua_xay_lap.py
Chromium luôn mở có giao diện, kể cả khi chạy bằng pytest (muốn chạy ẩn thì đặt HEADLESS=true).
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/bao_cao_hieu_qua_xay_lap/results/.  Bảng đối chiếu của từng trường hợp: results/<test>/doi_chieu.txt.

Môi trường Hotfix, trình duyệt Chromium, công ty CC1 "Tổng công ty Xây dựng số 1 - CTCP" (chọn
trên company switcher). Dữ liệu demo mặc định: dự án GTLA.115, kỳ 10/2026.
Chỉ đọc dữ liệu nghiệp vụ: test không tạo, sửa hay xóa chứng từ nào (nút "Xuất Excel" chỉ sinh
bản ghi tạm của wizard, Odoo tự dọn).

BÁO CÁO ĐƯỢC KIỂM
  Xây lắp > Báo cáo > Báo cáo hiệu quả xây lắp: wizard chọn Tháng, Năm, Số liệu = "Tháng",
  Dự án (một hoặc nhiều), nút "Xuất Excel" -> file "CHI TIET HQXL-<tháng>-<năm>.xlsx".
  File có đúng 17 cột A-Q, mỗi dự án một dòng từ dòng 7, KHÔNG có dòng Tổng cộng. Test kiểm
  tiêu đề và giá trị của cả 17 cột trên từng dòng. Báo cáo không có bảng kết quả trên màn hình;
  riêng Sản lượng và Doanh thu còn được so với số hiển thị trên KPI Board (làm tròn 0,1 tỷ đồng).
  Chế độ "Lũy kế" không thuộc phạm vi bộ test này.

CÁC MÀN HÌNH NGUỒN MỞ TRÊN CHROMIUM  (test_hqxl_01_gtla115)
  Mỗi màn hình được lọc đúng bằng điều kiện dùng để tính, đánh khung đỏ kèm chữ cái cột, và
  chụp vào file Word. Số dòng trên màn hình phải bằng số bản ghi đọc được.
  C-G  Xây lắp > Dự án > Các dự án  (form dự án)
  B    Xây lắp > Dự án > Các dự án  (danh sách lọc theo Nhóm dự án; form không hiện trường này)
  H-J  Xây lắp > KPI Board > KPI SL, DT & Lợi nhuận gộp, bảng "Theo từng Dự án"
  K    Tồn kho > Báo cáo > Lịch sử dịch chuyển
  L    Kế toán > Tổng hợp > Sổ nhật ký > Hạng mục bút toán
  M    Xây lắp > KPI Board > Tài khoản chi phí KPI, rồi Hạng mục bút toán
  N    Xây lắp > KPI Board > Tài khoản chi phí KPI, rồi Hạng mục bút toán
  O    Xây lắp > Báo Cáo Sản Lượng > Báo Cáo Sản Lượng BB', rồi Phiếu giá nhà thầu chính
  P    Xây lắp > Phiếu giá IPC > Phiếu giá chủ đầu tư; Xây lắp > Đối tác > Kế hoạch sản lượng;
       Xây lắp > KPI Board > Số liệu đầu kỳ
  Q    Xây lắp > Báo cáo > Báo cáo hiệu quả xây lắp (file Excel)
  Bộ lọc được thêm qua "Thêm bộ lọc tùy chỉnh" (cần chế độ debug, ?debug=1).

CỘT THÔNG TIN DỰ ÁN A-G  (nguồn: project.project)
  A  #                              số thứ tự dòng: 1, 2, 3...
  B  NHÓM                           project_category_id
  C  LĨNH VỰC                       tên business_unit_id, bỏ tiền tố mã "[...] "
  D  MÃ DỰ ÁN                       project_code
  E  DỰ ÁN                          phải chứa tên dự án (name)
  F  QUẢN LÝ DỰ ÁN / BLĐ PHỤ TRÁCH  responsible_management_id
  G  GĐDA/CHT                       user_id

CỘT TÍNH TỪ CÁC CỘT KHÁC
  J  SẢN LƯỢNG DỞ DANG  = Sản lượng (H) - Doanh thu (I)
  Q  LỢI NHUẬN GỘP      = Sản lượng (H) - (Vật tư K + Thầu phụ L + Lương M + Hoạt động N
                          + Dở dang O + Tạm tính P)
  Cả hai được tính lại từ số lấy ở chứng từ gốc, không lấy từ các ô trong file Excel.

CỘT M  CHI PHÍ LƯƠNG
   Menu   : Xây lắp > KPI Board > Tài khoản chi phí KPI (xb.cons.kpi.cost.account):
            cost_group = salary, source = journal.
   Sổ cái : account.move.line đã ghi sổ, date trong tháng T, phân tích theo P, lấy theo cách
            khai báo trên dòng cấu hình (Nợ của bút toán thường trừ Có của bút toán đảo).
   Nếu tháng T không phát sinh và cấu hình bật "lấy tháng trước" (fallback_previous_month)
   thì lấy số của tháng T-1.

CÁCH LẤY DỮ LIỆU 7 CHỈ TIÊU CHÍNH  (dự án P, tháng T)

1. Sản lượng  (cột H)
   Menu   : Xây lắp > KPI Board > KPI SL, DT & Lợi nhuận gộp (/kpi-board/performance).
   Model  : xb.cons.kpi.report, không user nào đọc được qua RPC nên lấy từ nút "Excel" của board.
   Lọc    : dự án P, từ tháng T đến tháng T.
   Lấy    : sheet "Chi tiết theo dự án", dòng "Sản lượng", cột "T<tháng>/<năm>" - "TH"
            (đơn vị tỷ đồng, nhân 10^9).

2. Doanh thu  (cột I)
   Như chỉ tiêu 1, dòng "Doanh thu".

3. Sản lượng dở dang  (cột O, nhóm Chi phí; cột J cùng tên là Sản lượng - Doanh thu)
   = A - B
   A: Xây lắp > Báo cáo sản lượng > Báo Cáo Sản Lượng BB' (project.progress.report):
      project_id = P, progress_type = vendor, state = approve, week_end_date trong tháng T;
      cộng total_executed_value (Tổng giá trị thực hiện đợt này).
   B: Xây lắp > Phiếu giá IPC > Phiếu giá nhà thầu chính (construction.ipc):
      project_id = P, is_customer_ipc = False, trạng thái Approved/Paid, date (ngày nghiệm thu)
      trong tháng T; cộng executed_value_before_vat_amount.

4. Chi phí vật tư  (cột K)
   Menu   : Tồn kho > Báo cáo > Lịch sử dịch chuyển (stock.move.line).
   Lọc    : state = done, loại hoạt động internal, ngày hoàn thành trong tháng T (giờ Việt Nam).
   Kho    : kho NVL = project.material_location_ids; kho thi công = project.site_location_ids.
   Công thức: tổng (dấu x quantity x đơn giá vốn), trong đó
     dấu +  : Tồn kho NVL -> Kho thi công
     dấu -  : Kho thi công -> Tồn kho NVL (trả về)
     bằng 0 : điều chuyển giữa các kho thi công
   Đơn giá: "Giá vốn lot" lưu trên lô của dòng kho (stock.lot.cost_price). Dòng không có lô
   không có giá vốn nên không cộng (test in ra số dòng này).

5. Chi phí nhà thầu phụ  (cột L)
   Kế toán > Tổng hợp > Sổ nhật ký > Hạng mục bút toán (account.move.line): parent_state = posted, tài khoản 154101, date trong
   tháng T, analytic_distribution chứa tài khoản phân tích của P.
   = tổng debit x tỷ lệ phân bổ cho P.

6. Chi phí hoạt động  (cột N)
   Menu   : Xây lắp > KPI Board > Tài khoản chi phí KPI (xb.cons.kpi.cost.account):
            cost_group = operating, source = journal, các tài khoản đầu 6.
   Sổ cái : account.move.line đã ghi sổ, date trong tháng T, phân tích theo P.
   Công thức:
     Tháng quá khứ  : tổng Phát sinh Nợ (debit) của các tài khoản đầu 6 nói trên.
     Tháng hiện tại : cộng thêm (tổng Nợ - tổng Có) của tài khoản tạm ứng 141xx trong tháng.

7. Chi phí tạm tính  (cột P)
   = Vượt(T) - Vượt(T-1)
     Vượt(t) = max(0, IPC AB lũy kế x Hệ số - Chi phí đã ghi sổ lũy kế); trước tháng bắt đầu
     lũy kế thì bằng 0.
   Tháng bắt đầu: tháng sau bản ghi số đầu kỳ KPI đã xác nhận gần nhất trước T
                  (xb.cons.kpi.opening).
   IPC AB : Xây lắp > Phiếu giá IPC > Phiếu giá chủ đầu tư (construction.ipc):
            is_customer_ipc = True, Approved/Paid, ngày nghiệm thu trong tháng, CÓ Gói thầu
            (contract_construction_package), không phải phiếu tạm ứng;
            lấy executed_value_before_vat_amount.
   Hệ số  : Xây lắp > Đối tác > Kế hoạch sản lượng (deliverable.payment.plan, type = customer,
            state = confirm).cost_conversion_rate.
   Chi phí đã ghi sổ = opening_actual_cost + từng tháng của:
            vật tư theo "Giá vốn lot" (stock.lot.cost_price)
            + tài khoản nhà thầu phụ, lương, hoạt động theo cách lấy khai báo trong
              Tài khoản chi phí KPI (lương không phát sinh thì lấy tháng trước)
            + sản lượng dở dang (chỉ tiêu 3).
   Ví dụ GTLA.115 tháng 10/2026 trên Hotfix lúc viết file này (bắt đầu lũy kế từ 10/2026, hệ số
   chuyển đổi chi phí khi đó = 8): 115.503.137.854 x 8 = 924.025.102.832; chi phí đã ghi sổ
   -4.954.798.950,008 -> 928.979.901.782,008. Trên integration.cc1.vn (2026-12-16) hệ số của
   GTLA.115 = 0 (không có Kế hoạch sản lượng khách hàng xác nhận với hệ số khác 0), nên IPC AB
   không đóng góp và P chỉ còn = -(chi phí đã ghi sổ lũy kế) vì lũy kế bắt đầu đúng tháng báo cáo
   -> xem SỐ THAM CHIẾU DEMO bên dưới.

SỐ THAM CHIẾU DEMO: GTLA.115, KỲ 10/2026
  H  Sản lượng                      55.604.239.214
  I  Doanh thu                      16.590.732.652
  J  Sản lượng dở dang (SL - DT)    39.013.506.562
  K  Chi phí vật tư                              0
  L  Chi phí nhà thầu phụ           35.324.138.422
  M  Chi phí lương                   2.155.188.623
  N  Chi phí hoạt động                 428.918.045
  O  Sản lượng dở dang (chi phí)   -59.753.873.548
  P  Chi phí tạm tính               21.845.628.458
  Q  Lợi nhuận gộp                  55.604.239.214
  Số chụp trên integration.cc1.vn ngày 2026-12-16 (xác nhận bằng chạy live, không chỉ tính tay).
  Bản chụp cũ trên Hotfix có K=16.890.829.507,992, P=928.979.901.782,008, Q=-868.420.863.618 —
  khác hẳn vì hai môi trường là hai database khác nhau (trên integration.cc1.vn, lọc theo
  material_location_ids/site_location_ids của GTLA.115 ra domain rỗng nên K=0 — chưa tự kiểm lại
  trực tiếp 2 trường này trên form dự án; và hệ số chuyển đổi chi phí đọc được = 0). Đây là số chụp
  trên dữ liệu hiện có; nếu chứng từ kỳ 10/2026 thay đổi thì sửa lại trong CASE_DATA.

NHIỀU DỰ ÁN (test_hqxl_05_nhieu_du_an)
  Chọn cùng lúc GTLA.115 và CT000250. File phải có đúng 2 dòng, cột A là 1 và 2, không có dòng
  nào khác; cả 17 cột của từng dòng được đối chiếu như khi xuất một dự án.

SELECTOR ĐÃ XÁC MINH TRÊN CHROMIUM (Odoo 17, môi trường Hotfix)
  Nút chọn công ty    .o_switch_company_menu button
  Chuyển công ty      .o_switch_company_item[data-company-id='1'] .log_into
  Menu "Báo cáo"      .o_menu_sections [data-menu-xmlid='xb_job_costing_management.job_costing_report_menu']
                      (màn hình hẹp: nút .o_menu_sections_more button)
  Menu báo cáo        [data-menu-xmlid='xb_website_cons_kpi_dashboard.menu_kpi_performance_report']
  Hộp thoại wizard    .modal-dialog:has(button[name=action_export])
  Kỳ báo cáo          .o_field_widget[name=month] select, .o_field_widget[name=year] input,
                      input[data-value=month]
  Lọc dự án           .o_field_widget[name=project_ids] .o_tag  (bỏ tag bằng .o_delete)
  Xuất Excel          button[name=action_export]
  Bảng KPI Board      #s4 table (dòng "Sản lượng", "Doanh thu"; ô TH của tháng là ô thứ 4 sau tên)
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

import calendar
import datetime as dt
import os
import re
from decimal import ROUND_HALF_UP, Decimal
from urllib.parse import urlencode

import openpyxl
import pytest
from openpyxl.utils import get_column_letter
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: Kế toán / Ban KPI xuất Báo cáo hiệu quả xây lắp theo dự án và tháng, đối chiếu
# đủ 17 cột (A-Q) với dữ liệu gốc.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Dùng dự án có sẵn, tìm theo MÃ DỰ ÁN trong đúng công ty (mỗi mã phải ra đúng 1 dự án đang
# hoạt động). Test không tự tạo dữ liệu. Kho vật tư / kho công trình lấy từ chính dự án
# (material_location_ids, site_location_ids).

# Môi trường chạy là Hotfix, lấy từ cấu hình .env của máy (không khai báo URL trong file test).

# Công ty (res.company): CC1
COMPANY_ID = 1
COMPANY_NAME = "TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP"
# Kỳ báo cáo
MONTH, YEAR = 10, 2026
# Dự án demo mặc định (project.project.project_code): có phát sinh ở cả 7 chỉ tiêu
DEFAULT_PROJECT_CODE = "GTLA.115"
# Múi giờ nghiệp vụ so với UTC (ngày hoàn thành phiếu kho lưu theo UTC)
UTC_OFFSET_HOURS = 7
# Tài khoản chi phí nhà thầu phụ (account.account)
SUBCONTRACT_ACCOUNT = "154101"
# Đầu tài khoản tạm ứng, chỉ cộng vào chi phí hoạt động khi kỳ báo cáo là tháng hiện tại
ADVANCE_ACCOUNT = "141"
# Trạng thái phiếu giá được tính (ipc.stage)
IPC_STAGES = ["Approved", "Paid"]
# Loại thanh toán KHÔNG tính vào chi phí tạm tính (construction.ipc.payment_type): phiếu tạm ứng
IPC_AB_ADVANCE_TYPES = ["interim", "interim_recovery"]  # Thanh toán tạm, Thu hồi thanh toán tạm
# Sai lệch phải NHỎ HƠN 1 đồng (làm tròn số thập phân)
TOLERANCE = Decimal("1")
# Sai lệch cho phép khi đối chiếu đến 3 chữ số lẻ
EXACT_TOLERANCE = Decimal("0.001")

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# Mọi trường hợp đều đối chiếu đủ 17 cột trên từng dòng dự án.
# project_codes : mã các dự án chọn trên wizard (project.project.project_code)
# expected      : số tham chiếu đã biết trước theo mã dự án (đ); báo cáo phải ra đúng các số này
# tolerance     : sai lệch phải nhỏ hơn mức này (đ)
#
# Số tham chiếu của dự án demo, xác nhận bằng chạy live trên integration.cc1.vn (2026-12-16).
# Phép tính tay:
#   J = 55.604.239.214 - 16.590.732.652 = 39.013.506.562
#   N: kỳ 10/2026 đã qua nên chỉ lấy phát sinh Nợ tài khoản 6 = 428.918.045
#   O = BB' trong kỳ - phiếu giá nhà thầu chính trong kỳ = -59.753.873.548
#   P: hệ số chuyển đổi chi phí = 0 trên môi trường này nên IPC AB x hệ số = 0; lũy kế bắt đầu
#      đúng tháng báo cáo nên vượt đầu kỳ = 0; chi phí ghi sổ K+L+M+N+O = 0+35.324.138.422+
#      2.155.188.623+428.918.045-59.753.873.548 = -21.845.628.458
#      Vượt cuối kỳ = max(0, 0 - (-21.845.628.458)) = 21.845.628.458; P = 21.845.628.458 - 0
#   Q = 55.604.239.214 - (0+35.324.138.422+2.155.188.623+428.918.045-59.753.873.548+
#       21.845.628.458) = 55.604.239.214 - 0 = 55.604.239.214
GTLA_REFERENCE = {
    "san_luong": Decimal("55604239214"),
    "doanh_thu": Decimal("16590732652"),
    "chenh_lech": Decimal("39013506562"),
    "vat_tu": Decimal("0"),
    "thau_phu": Decimal("35324138422"),
    "luong": Decimal("2155188623"),
    "hoat_dong": Decimal("428918045"),
    "do_dang": Decimal("-59753873548"),
    "tam_tinh": Decimal("21845628458"),
    "loi_nhuan": Decimal("55604239214"),
}
# Bình Đăng: nhà thầu phụ = tổng Nợ 154101.
#   Q = 5.940.418.806 - (15.388.790.606 + 89.772.220) = -9.538.144.020
BINH_DANG_REFERENCE = {
    "san_luong": Decimal("5940418806"),
    "thau_phu": Decimal("15388790606"),
    "luong": Decimal("89772220"),
    "loi_nhuan": Decimal("-9538144020"),
}
CASE_DATA = {
    # DEMO MẶC ĐỊNH.
    "test_hqxl_01_gtla115": {
        "project_codes": [DEFAULT_PROJECT_CODE],
        "expected": {DEFAULT_PROJECT_CODE: GTLA_REFERENCE},
        "tolerance": EXACT_TOLERANCE,
    },
    # Dự án Bình Đăng.
    "test_hqxl_02_binh_dang": {
        "project_codes": ["CT000250"],
        "expected": {"CT000250": BINH_DANG_REFERENCE},
        "tolerance": TOLERANCE,
    },
    # Dự án có xuất vật tư ra công trình và có dở dang BB'.
    "test_hqxl_03_chi_phi_vat_tu": {
        "project_codes": ["CT000337"],
        "expected": {},
        "tolerance": TOLERANCE,
    },
    # Dự án có chi phí hoạt động (phát sinh Nợ tài khoản 627xxx).
    "test_hqxl_04_chi_phi_hoat_dong": {
        "project_codes": ["GBHV.021"],
        "expected": {},
        "tolerance": TOLERANCE,
    },
    # Hai dự án thuộc hai nhóm khác nhau trên cùng một file: mỗi dòng vẫn phải đúng số riêng.
    "test_hqxl_05_nhieu_du_an": {
        "project_codes": [DEFAULT_PROJECT_CODE, "CT000250"],
        "expected": {DEFAULT_PROJECT_CODE: GTLA_REFERENCE, "CT000250": BINH_DANG_REFERENCE},
        "tolerance": EXACT_TOLERANCE,
    },
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
REPORT_STEPS = [
    "Xem Sản lượng và Doanh thu trên KPI Board",
    "Mở Báo cáo hiệu quả xây lắp",
    "Chọn kỳ báo cáo và dự án",
    "Xuất Excel",
    "Đối chiếu 17 cột với dữ liệu gốc",
]

CASES = {
    "test_hqxl_01_gtla115": (
        "Dự án demo GTLA.115",
        "Mở lần lượt từng màn hình nguồn của các cột B-Q cho dự án GTLA.115, rồi xuất báo cáo "
        "tháng 10/2026 và đối chiếu đủ 17 cột, đến 3 chữ số lẻ.",
    ),
    "test_hqxl_02_binh_dang": (
        "Báo cáo dự án Bình Đăng",
        "Xuất báo cáo tháng 10/2026 cho dự án Bình Đăng và đối chiếu đủ 17 cột.",
    ),
    "test_hqxl_03_chi_phi_vat_tu": (
        "Dự án có chi phí vật tư",
        "Đối chiếu 17 cột, trọng tâm là chi phí vật tư theo giá vốn của từng lô.",
    ),
    "test_hqxl_04_chi_phi_hoat_dong": (
        "Dự án có chi phí hoạt động",
        "Đối chiếu 17 cột, trọng tâm là chi phí hoạt động trên các tài khoản 627.",
    ),
    "test_hqxl_05_nhieu_du_an": (
        "Xuất cùng lúc nhiều dự án",
        "Chọn GTLA.115 và CT000250 trên cùng một lần xuất; file có 2 dòng đánh số 1, 2, mỗi "
        "dòng đối chiếu đủ 17 cột.",
    ),
}

FLOWS = {
    "test_hqxl_01_gtla115": [
        "Xem thông tin dự án trên form (cột C-G)",
        "Xem Nhóm dự án (cột B)",
        "Xem Sản lượng và Doanh thu trên KPI Board",
        "Xem dịch chuyển kho vật tư (cột K)",
        "Xem bút toán chi phí nhà thầu phụ (cột L)",
        "Xem tài khoản chi phí lương (cột M)",
        "Xem bút toán chi phí lương (cột M)",
        "Xem tài khoản chi phí hoạt động (cột N)",
        "Xem bút toán chi phí hoạt động (cột N)",
        "Xem Báo cáo sản lượng BB' (cột O, phần A)",
        "Xem Phiếu giá nhà thầu chính (cột O, phần B)",
        "Xem Phiếu giá chủ đầu tư (cột P)",
        "Xem Hệ số chuyển đổi chi phí (cột P)",
        "Xem Số liệu đầu kỳ KPI (cột P)",
        "Mở Báo cáo hiệu quả xây lắp",
        "Chọn kỳ báo cáo và dự án",
        "Xuất Excel",
        "Đối chiếu 17 cột với dữ liệu gốc",
    ],
    "test_hqxl_02_binh_dang": [*REPORT_STEPS],
    "test_hqxl_03_chi_phi_vat_tu": [*REPORT_STEPS],
    "test_hqxl_04_chi_phi_hoat_dong": [*REPORT_STEPS],
    "test_hqxl_05_nhieu_du_an": [*REPORT_STEPS],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(1800)]

PERIOD = f"{MONTH:02d}/{YEAR}"
ZERO = Decimal("0")
MILLI = Decimal("0.001")
WIZARD_MENU = "xb_website_cons_kpi_dashboard.menu_kpi_performance_report"
# Màn hình nguồn: khóa -> (xmlid của menu, model)
SCREENS = {
    "du_an": ("odoo_job_costing_management.menu_job_projects", "project.project"),
    "kho": ("stock.stock_move_line_menu", "stock.move.line"),
    "but_toan": ("account.menu_action_account_moves_all", "account.move.line"),
    "tk_kpi": ("xb_cons_kpi_data.menu_kpi_cost_account", "xb.cons.kpi.cost.account"),
    "sl_bb": ("cc1_pms_menu.menu_construction_progress_report_bb", "project.progress.report"),
    "ipc_bb": ("ipc_interim_payment_certificates_odoo.menu_construction_ipc", "construction.ipc"),
    "ipc_ab": ("odoo_customer_vendor_ipc.menu_construction_ipc_customer", "construction.ipc"),
    "ke_hoach": ("deliverable_payment_plan.menu_payment_plan", "deliverable.payment.plan"),
    "dau_ky": ("xb_cons_kpi_data.menu_kpi_opening", "xb.cons.kpi.opening"),
}
# Khung đỏ kèm nhãn (chữ cái cột) quanh một phần tử, chỉ để người xem; không đổi dữ liệu.
MARK_JS = """(element, label) => {
    element.style.outline = '3px solid #e5484d';
    element.style.outlineOffset = '-2px';
    if (!label) return;
    const box = element.getBoundingClientRect();
    const tag = document.createElement('span');
    tag.textContent = label;
    tag.style.cssText = 'position:fixed;z-index:99999;pointer-events:none;background:#e5484d;'
        + 'color:#fff;font:bold 13px sans-serif;padding:2px 7px;border-radius:4px;'
        + 'left:' + Math.max(0, box.right - 30) + 'px;top:' + Math.max(0, box.top - 12) + 'px';
    document.body.appendChild(tag);
}"""
REPORT_SECTION_MENU = "xb_job_costing_management.job_costing_report_menu"
# 17 cột của file "CHI TIET HQXL": khóa -> (chỉ số cột, tiêu đề ở dòng 5 hoặc 6).
INFO_COLUMNS = {
    "stt": (1, "#"),
    "nhom": (2, "NHÓM"),
    "linh_vuc": (3, "LĨNH VỰC"),
    "ma_du_an": (4, "MÃ DỰ ÁN"),
    "du_an": (5, "DỰ ÁN"),
    "quan_ly": (6, "QUẢN LÝ DỰ ÁN / BLĐ PHỤ TRÁCH"),
    "gdda": (7, "GĐDA/CHT"),
}
COLUMNS = {
    **INFO_COLUMNS,
    "san_luong": (8, "SẢN LƯỢNG"),
    "doanh_thu": (9, "DOANH THU"),
    "chenh_lech": (10, "SẢN LƯỢNG DỞ DANG"),
    "vat_tu": (11, "CHI PHÍ VẬT TƯ"),
    "thau_phu": (12, "CHI PHÍ NHÀ THẦU PHỤ"),
    "luong": (13, "CHI PHÍ LƯƠNG"),
    "hoat_dong": (14, "CHI PHÍ HOẠT ĐỘNG"),
    "do_dang": (15, "SẢN LƯỢNG DỞ DANG"),
    "tam_tinh": (16, "CHI PHÍ TẠM TÍNH"),
    "loi_nhuan": (17, "LỢI NHUẬN GỘP"),
}
LAST_COLUMN = 17
# Sáu cột nằm dưới tiêu đề gộp "CHI PHÍ" (K-P), cũng là các khoản trừ khi tính lợi nhuận gộp.
COST_KEYS = ["vat_tu", "thau_phu", "luong", "hoat_dong", "do_dang", "tam_tinh"]
# Các cột số (H-Q)
ALL_INDICATORS = ["san_luong", "doanh_thu", "chenh_lech", *COST_KEYS, "loi_nhuan"]
LABELS = {
    "stt": "#",
    "nhom": "Nhóm",
    "linh_vuc": "Lĩnh vực",
    "ma_du_an": "Mã dự án",
    "du_an": "Dự án",
    "quan_ly": "Quản lý dự án / BLĐ phụ trách",
    "gdda": "GĐDA/CHT",
    "san_luong": "Sản lượng",
    "doanh_thu": "Doanh thu",
    "chenh_lech": "Sản lượng dở dang (SL - DT)",
    "vat_tu": "Chi phí vật tư",
    "thau_phu": "Chi phí nhà thầu phụ",
    "luong": "Chi phí lương",
    "hoat_dong": "Chi phí hoạt động",
    "do_dang": "Sản lượng dở dang (BB' - phiếu giá)",
    "tam_tinh": "Chi phí tạm tính",
    "loi_nhuan": "Lợi nhuận gộp",
}


def vn_number(value: Decimal) -> str:
    """1234567.5 -> "1.234.567,5"."""
    return f"{value:,}".translate(str.maketrans(",.", ".,"))


GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Xây lắp: Báo cáo hiệu quả xây lắp",
    subject="Báo cáo hiệu quả xây lắp (xb.cons.kpi.performance.report)",
    stem="HuongDan_XayLap_bao_cao_hieu_qua_xay_lap",
    cases=CASES,
    flows=FLOWS,
    notes=(
        f"Số liệu chụp là kỳ {PERIOD} của các dự án có sẵn trên database test. Bộ test chỉ đọc: "
        "không tạo, sửa hay xóa chứng từ.",
        f"Trước khi thao tác, chọn công ty \"{COMPANY_NAME}\" trên nút chọn công ty góc phải.",
        "Báo cáo: Xây lắp > Báo cáo > Báo cáo hiệu quả xây lắp (xb.cons.kpi.performance.report). "
        "Chọn Tháng, Năm, Số liệu = Tháng, một hoặc nhiều Dự án rồi bấm Xuất Excel. File tải về có "
        "17 cột A-Q, mỗi dự án một dòng, không có dòng Tổng cộng.",
        "Cột A-G (thông tin dự án, lấy trên form Dự án): A số thứ tự; B Nhóm dự án; C Lĩnh vực "
        "(Business Unit, không kèm mã trong ngoặc vuông); D Mã dự án; E Tên dự án; F BLĐ phụ "
        "trách; G Trưởng dự án.",
        "Cột J (Sản lượng dở dang) = Sản lượng (H) - Doanh thu (I).",
        "Cột M (Chi phí lương). Tài khoản: Xây lắp > KPI Board > Tài khoản chi phí KPI, nhóm Chi "
        "phí lương. Trên Sổ cái lấy Nợ của bút toán thường trừ Có của bút toán đảo của dự án "
        "trong tháng; tháng không phát sinh thì lấy số của tháng trước.",
        "Cột Q (Lợi nhuận gộp) = Sản lượng (H) - (Vật tư K + Nhà thầu phụ L + Lương M + Hoạt "
        "động N + Sản lượng dở dang O + Tạm tính P).",
        "Xuất nhiều dự án: ở ô Dự án giữ lại các dự án cần xem; file đánh số 1, 2... theo từng "
        "dòng và số của mỗi dòng giống như khi xuất riêng dự án đó.",
        "1. Sản lượng (cột H). Menu: Xây lắp > KPI Board > KPI SL, DT & Lợi nhuận gộp (model "
        "xb.cons.kpi.report). Lọc: dự án, từ tháng đến tháng bằng kỳ báo cáo. Lấy: dòng Sản "
        "lượng, cột TH của tháng.",
        "2. Doanh thu (cột I). Cùng màn hình và bộ lọc với Sản lượng, lấy dòng Doanh thu.",
        "3. Sản lượng dở dang (cột O) = A - B. A: Xây lắp > Báo cáo sản lượng > Báo Cáo Sản "
        "Lượng BB' (project.progress.report), lọc dự án, loại nhà thầu, đã duyệt, ngày kết thúc "
        "báo cáo trong tháng; cộng Tổng giá trị thực hiện đợt này. B: Xây lắp > Phiếu giá IPC > "
        "Phiếu giá nhà thầu chính (construction.ipc), lọc dự án, Approved/Paid, ngày nghiệm thu "
        "trong tháng; cộng Giá trị thực hiện trước VAT.",
        "4. Chi phí vật tư (cột K). Menu: Tồn kho > Báo cáo > Lịch sử dịch chuyển (stock.move.line). Lọc: đã "
        "hoàn thành, trong tháng. Cộng SL x giá vốn khi chuyển từ Tồn kho NVL sang Kho thi công "
        "của dự án, trừ khi chuyển ngược lại; điều chuyển giữa các kho thi công không tính. "
        "Giá vốn lấy trên lô (Giá vốn lot, stock.lot.cost_price).",
        f"5. Chi phí nhà thầu phụ (cột L). Menu: Kế toán > Tổng hợp > Sổ nhật ký > Hạng mục bút toán (account.move.line). Lọc: tài "
        f"khoản {SUBCONTRACT_ACCOUNT}, đã ghi sổ, trong tháng, phân tích theo dự án. Lấy tổng "
        "phát sinh Nợ.",
        "6. Chi phí hoạt động (cột N). Danh sách tài khoản: Xây lắp > KPI Board > Tài khoản chi "
        "phí KPI (xb.cons.kpi.cost.account), nhóm Chi phí hoạt động. Trên Sổ cái, lấy tổng phát "
        "sinh Nợ các tài khoản đầu 6 đó của dự án trong tháng. Chỉ khi kỳ báo cáo là tháng hiện "
        f"tại mới cộng thêm (Nợ - Có) tài khoản tạm ứng {ADVANCE_ACCOUNT}xx.",
        "7. Chi phí tạm tính (cột P) = Vượt(tháng T) - Vượt(tháng T-1), trong đó Vượt = lớn hơn "
        "giữa 0 và (IPC AB lũy kế x Hệ số chuyển đổi chi phí - Chi phí đã ghi sổ lũy kế).",
        "   IPC AB: Xây lắp > Phiếu giá IPC > Phiếu giá chủ đầu tư (construction.ipc), "
        "Approved/Paid, có Gói thầu, không phải phiếu tạm ứng; lấy giá trị thực hiện trước VAT "
        "theo ngày nghiệm thu. Hệ số: Xây lắp > Đối tác > Kế hoạch sản lượng "
        "(deliverable.payment.plan, khách hàng, đã xác nhận).",
        "   Chi phí đã ghi sổ = TH chi phí đầu kỳ (xb.cons.kpi.opening) + các tháng sau đầu kỳ "
        "của: vật tư theo giá vốn lô, nhà thầu phụ, lương, chi phí hoạt động (theo Tài khoản "
        "chi phí KPI) và sản lượng dở dang.",
        f"Dự án demo {DEFAULT_PROJECT_CODE}, kỳ {PERIOD}: "
        + "; ".join(
            f"{LABELS[key]} {vn_number(value)}"
            for key, value in GTLA_REFERENCE.items()
        )
        + ".",
    ),
)


@pytest.fixture(scope="session")
def odoo_settings():
    """Bộ test này để người xem theo dõi nên mặc định mở Chromium có giao diện.

    Biến môi trường đặt sẵn (ví dụ HEADLESS=true, SLOW_MO=700) vẫn được ưu tiên.
    """
    os.environ.setdefault("HEADLESS", "false")
    os.environ.setdefault("SLOW_MO", "300")
    return Settings.load()


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


# Ghi đè fixture cùng tên của plugin pytest-playwright (cũng cài trong venv): bản của nó xung
# đột với Runner của pytest-asyncio, ném RuntimeError "Runner.run() cannot be called from a
# running event loop" ngay ở bước setup. Nội dung dict chép lại nguyên văn từ browser_context_args
# của odoo_playwright.testing.plugin (xem tests/scm_e2e/test_scm_e2e.py).
@pytest.fixture(scope="session")
def browser_context_args(odoo_settings):
    args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        args["no_viewport"] = True
    else:
        args["viewport"] = viewport
    return args


@pytest.fixture
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


@pytest.fixture
async def cc1(async_odoo_ui, odoo_data):
    """Chuyển company switcher sang Tổng công ty (user mặc định ở công ty khác) rồi kiểm lại."""
    page = async_odoo_ui.page
    # Rời màn Thảo luận trước khi đổi công ty: trang tải lại sau khi đổi sẽ không nạp hộp thư lần
    # nữa (cc1-guard chỉ cho 20 request POST ngoài call_kw trong một lượt chạy). URL không kèm
    # cids để việc đổi công ty vẫn do nút chọn công ty thực hiện.
    await open_screen(async_odoo_ui, odoo_data, "du_an", "list", cids=False)
    toggle = page.locator(".o_switch_company_menu button").first
    item = page.locator(f".o_switch_company_item[data-company-id='{COMPANY_ID}']")
    checked = page.locator(".o_switch_company_item [role=menuitemcheckbox][aria-checked=true]")
    only_this = item.locator("[role=menuitemcheckbox][aria-checked=true]")
    await toggle.click(timeout=60000)
    await expect(item.locator(".company_label")).to_have_text(COMPANY_NAME)
    if not (await checked.count() == 1 and await only_this.count() == 1):
        async with page.expect_event("load", timeout=60000):
            await item.locator(".log_into").click()
        await toggle.click(timeout=60000)
    await expect(checked).to_have_count(1)
    await expect(only_this).to_have_count(1)
    await page.keyboard.press("Escape")
    odoo_data.rpc_context = None
    await odoo_data.initialize_context()
    companies = (odoo_data.rpc_context or {}).get("allowed_company_ids")
    assert companies == [COMPANY_ID], f"Cần RPC ở công ty [{COMPANY_ID}], thực tế {companies}"


# ---- Tiện ích --------------------------------------------------------------------------
def dec(value) -> Decimal:
    return ZERO if value in (None, False, "") else Decimal(str(value))


def money(value: Decimal) -> str:
    return f"{value.quantize(Decimal('1'), rounding=ROUND_HALF_UP):,}".replace(",", ".")


def month_bounds(period=(YEAR, MONTH)):
    year, month = period
    return dt.date(year, month, 1), dt.date(year, month, calendar.monthrange(year, month)[1])


def utc_bounds(period=(YEAR, MONTH)):
    """Đầu và cuối tháng theo giờ Việt Nam, đổi sang UTC như Odoo lưu."""
    start, end = month_bounds(period)
    shift = dt.timedelta(hours=UTC_OFFSET_HOURS)
    since = dt.datetime.combine(start, dt.time.min) - shift
    until = dt.datetime.combine(end, dt.time.max.replace(microsecond=0)) - shift
    return str(since), str(until)


def shift_month(period, step):
    index = period[0] * 12 + period[1] - 1 + step
    return index // 12, index % 12 + 1


async def search(data, model, domain, fields):
    return await data.call(model, "search_read", [domain], fields=fields, limit=None)


async def find_project(data, code):
    rows = await search(
        data, "project.project",
        [("project_code", "=", code), ("company_id", "=", COMPANY_ID)],
        ["name", "project_code", "analytic_account_id",
         "material_location_ids", "site_location_ids",
         "project_category_id", "business_unit_id", "responsible_management_id", "user_id"],
    )
    assert len(rows) == 1, f"Mã dự án {code}: cần đúng 1 dự án, tìm thấy {len(rows)}"
    assert rows[0]["analytic_account_id"], f"Dự án {code} chưa có tài khoản phân tích"
    return rows[0]


def project_info(project):
    """Giá trị mong đợi của các cột B-G, lấy từ form Dự án."""
    def shown(field):
        return project[field][1] if project[field] else ""

    return {
        "nhom": shown("project_category_id"),
        "linh_vuc": re.sub(r"^\[[^\]]*\]\s*", "", shown("business_unit_id")),
        "ma_du_an": project["project_code"],
        "du_an": project["name"],
        "quan_ly": shown("responsible_management_id"),
        "gdda": shown("user_id"),
    }


# ---- Tính độc lập từ chứng từ gốc ------------------------------------------------------
async def project_lines(data, project, prefixes, period):
    """Bút toán đã ghi sổ trong tháng của dự án, kèm tỷ lệ phân bổ phân tích cho dự án."""
    start, end = month_bounds(period)
    analytic = project["analytic_account_id"][0]
    domain = [("company_id", "=", COMPANY_ID), ("parent_state", "=", "posted"),
              ("date", ">=", str(start)), ("date", "<=", str(end)),
              ("analytic_distribution", "in", [analytic])]
    domain += ["|"] * (len(prefixes) - 1)
    domain += [("account_id.code", "=like", prefix + "%") for prefix in prefixes]
    lines = []
    for line in await search(data, "account.move.line", domain,
                             ["move_id", "debit", "credit", "analytic_distribution"]):
        share = sum(
            (dec(percent) / 100 for key, percent in (line["analytic_distribution"] or {}).items()
             if str(analytic) in key.split(",")),
            ZERO,
        )
        lines.append((line, share))
    return lines


async def analytic_totals(data, project, prefixes, period=(YEAR, MONTH)):
    """(tổng Nợ, tổng Có) trong tháng của dự án."""
    lines = await project_lines(data, project, prefixes, period)
    debit = sum((dec(line["debit"]) * share for line, share in lines), ZERO)
    credit = sum((dec(line["credit"]) * share for line, share in lines), ZERO)
    return debit, credit


async def calc_subcontract(data, project, period=(YEAR, MONTH)):
    debit, _ = await analytic_totals(data, project, [SUBCONTRACT_ACCOUNT], period)
    return debit


async def calc_operating(data, project, period=(YEAR, MONTH)):
    """Phát sinh Nợ tài khoản 6 cấu hình; tháng hiện tại cộng thêm (Nợ - Có) tài khoản 141."""
    rules = await search(
        data, "xb.cons.kpi.cost.account",
        [("company_id", "=", COMPANY_ID), ("cost_group", "=", "operating"),
         ("source", "=", "journal")],
        ["account_prefix"],
    )
    prefixes = [r["account_prefix"] for r in rules if str(r["account_prefix"]).startswith("6")]
    assert prefixes, "Tài khoản chi phí KPI chưa khai báo tài khoản đầu 6 cho chi phí hoạt động"
    total, _ = await analytic_totals(data, project, prefixes, period)
    today = dt.date.today()
    if period == (today.year, today.month):
        debit, credit = await analytic_totals(data, project, [ADVANCE_ACCOUNT], period)
        total += debit - credit
    return total


async def ipc_executed_value(data, project, *, customer: bool, period=(YEAR, MONTH),
                             extra_domain=(), with_package_only=False):
    """Tổng giá trị thực hiện trước thuế của phiếu giá được duyệt, nghiệm thu trong tháng."""
    start, end = month_bounds(period)
    stages = await search(data, "ipc.stage", [("name", "in", IPC_STAGES)], ["name"])
    assert len(stages) == len(IPC_STAGES), f"Thiếu giai đoạn IPC {IPC_STAGES}: {stages}"
    rows = await search(
        data, "construction.ipc",
        [("project_id", "=", project["id"]), ("is_customer_ipc", "=", customer),
         ("date", ">=", str(start)), ("date", "<=", str(end)),
         ("custom_status", "in", [s["id"] for s in stages]), *extra_domain],
        ["name", "executed_value_before_vat_amount", "contract_construction_package"],
    )
    if with_package_only:
        # Lọc tại đây: đưa trường này vào domain thì Odoo bỏ qua điều kiện mà không báo lỗi.
        rows = [r for r in rows if r["contract_construction_package"]]
    side = "AB" if customer else "BB'"
    for r in rows:
        print(f"  IPC {side} {r['name']}: {money(dec(r['executed_value_before_vat_amount']))}")
    return sum((dec(r["executed_value_before_vat_amount"]) for r in rows), ZERO)


async def calc_work_in_progress(data, project, period=(YEAR, MONTH)):
    start, end = month_bounds(period)
    reports = await search(
        data, "project.progress.report",
        [("project_id", "=", project["id"]), ("progress_type", "=", "vendor"),
         ("state", "=", "approve"),
         ("week_end_date", ">=", str(start)), ("week_end_date", "<=", str(end))],
        ["total_executed_value"],
    )
    produced = sum((dec(r["total_executed_value"]) for r in reports), ZERO)
    return produced - await ipc_executed_value(data, project, customer=False, period=period)


async def journal_cost(data, project, rule, period):
    """Chi phí một tài khoản theo cách lấy khai báo tại Tài khoản chi phí KPI."""
    lines = await project_lines(data, project, [rule["account_prefix"]], period)
    if not lines and rule["fallback_previous_month"]:
        lines = await project_lines(data, project, [rule["account_prefix"]], shift_month(period, -1))
    if rule["amount_method"] == "debit":
        return sum((dec(line["debit"]) * share for line, share in lines), ZERO)
    assert rule["amount_method"] == "debit_reversal", (
        f"Chưa hỗ trợ cách lấy '{rule['amount_method']}' của tài khoản {rule['account_prefix']}"
    )
    moves = await search(
        data, "account.move",
        [("id", "in", [line["move_id"][0] for line, _ in lines]), ("reversed_entry_id", "!=", False)],
        ["id"],
    )
    reversals = {m["id"] for m in moves}
    # Nợ của bút toán thường trừ Có của bút toán đảo.
    return sum(
        ((-dec(line["credit"]) if line["move_id"][0] in reversals else dec(line["debit"])) * share
         for line, share in lines),
        ZERO,
    )


async def calc_salary(data, project, period=(YEAR, MONTH)):
    """Chi phí lương theo các dòng cost_group = salary, gồm cả quy tắc lấy tháng trước."""
    rules = await search(
        data, "xb.cons.kpi.cost.account",
        [("company_id", "=", COMPANY_ID), ("cost_group", "=", "salary"),
         ("source", "=", "journal")],
        ["account_prefix", "amount_method", "fallback_previous_month"],
    )
    assert rules, "Tài khoản chi phí KPI chưa khai báo tài khoản cho chi phí lương"
    total = ZERO
    for rule in rules:
        total += await journal_cost(data, project, rule, period)
    return total


async def posted_cost(data, project, period):
    """Chi phí đã ghi sổ của một tháng: vật tư + thầu phụ + lương + hoạt động + dở dang BB'."""
    rules = await search(
        data, "xb.cons.kpi.cost.account",
        [("company_id", "=", COMPANY_ID), ("source", "=", "journal")],
        ["cost_group", "account_prefix", "amount_method", "fallback_previous_month"],
    )
    parts = {"vật tư": await calc_material(data, project, period),
             "thầu phụ": ZERO, "lương": ZERO, "hoạt động": ZERO,
             "dở dang BB'": await calc_work_in_progress(data, project, period)}
    names = {"subcontract": "thầu phụ", "salary": "lương", "operating": "hoạt động"}
    for rule in rules:
        assert rule["cost_group"] in names, f"Nhóm chi phí bút toán lạ: {rule['cost_group']}"
        parts[names[rule["cost_group"]]] += await journal_cost(data, project, rule, period)
    total = sum(parts.values(), ZERO)
    print(f"  Chi phí ghi sổ {period[1]:02d}/{period[0]}: "
          + "; ".join(f"{name} {value:,.3f}" for name, value in parts.items())
          + f"; cộng {total:,.3f}")
    return total


async def conversion_rate(data, project):
    plans = await search(
        data, "deliverable.payment.plan",
        [("project_id", "=", project["id"]), ("type", "=", "customer"), ("state", "=", "confirm")],
        ["cost_conversion_rate"],
    )
    rates = {dec(p["cost_conversion_rate"]) for p in plans}
    assert len(rates) <= 1, f"Dự án có nhiều hệ số chuyển đổi chi phí khác nhau: {rates}"
    return rates.pop() if rates else ZERO


async def latest_opening(data, project):
    """Số đầu kỳ KPI đã xác nhận gần nhất trước kỳ báo cáo; lũy kế bắt đầu từ tháng kế tiếp."""
    rows = await search(
        data, "xb.cons.kpi.opening",
        [("project_id", "=", project["id"]), ("state", "=", "confirmed")],
        ["year", "month", "opening_actual_cost"],
    )
    before = [r for r in rows if (r["year"], r["month"]) < (YEAR, MONTH)]
    assert before, f"Dự án {project['project_code']} chưa có số đầu kỳ KPI trước {PERIOD}"
    return max(before, key=lambda r: (r["year"], r["month"]))


async def calc_provisional(data, project):
    """Mức thay đổi trong tháng của phần (IPC AB x hệ số) còn vượt chi phí đã ghi sổ, lũy kế.

    Vượt(t) = max(0, IPC AB lũy kế x hệ số - (chi phí đầu kỳ + chi phí ghi sổ lũy kế)).
    """
    today = dt.date.today()
    assert (YEAR, MONTH) < (today.year, today.month), (
        "Chưa hỗ trợ kỳ là tháng hiện tại (chi phí khi đó còn cộng số dư tạm ứng 141)"
    )
    rate = await conversion_rate(data, project)
    opening = await latest_opening(data, project)
    period = shift_month((opening["year"], opening["month"]), 1)
    converted, posted = ZERO, dec(opening["opening_actual_cost"])
    excess = {}
    while period <= (YEAR, MONTH):
        value = await ipc_executed_value(
            data, project, customer=True, period=period,
            extra_domain=[("payment_type", "not in", IPC_AB_ADVANCE_TYPES)],
            with_package_only=True,
        )
        converted += value * rate
        posted += await posted_cost(data, project, period)
        excess[period] = max(ZERO, converted - posted)
        print(f"  Lũy kế đến {period[1]:02d}/{period[0]}: IPC AB x {rate} = {converted:,.3f}; "
              f"chi phí {posted:,.3f}; còn vượt {excess[period]:,.3f}")
        period = shift_month(period, 1)
    closing = excess[(YEAR, MONTH)]
    beginning = excess.get(shift_month((YEAR, MONTH), -1), ZERO)
    print(f"  Chi phí tạm tính {PERIOD} = {closing:,.3f} - {beginning:,.3f} = "
          f"{closing - beginning:,.3f}")
    return closing - beginning


async def site_moves(data, project, period):
    """Dòng kho đã hoàn thành trong tháng: (+1) kho vật tư -> kho công trình, (-1) trả về.

    Chuyển giữa hai kho công trình không nằm trong hai chiều này nên không được tính.
    """
    material, site = project["material_location_ids"], project["site_location_ids"]
    if not material or not site:
        return []
    since, until = utc_bounds(period)
    moves = []
    for sign, source, destination in ((1, material, site), (-1, site, material)):
        rows = await search(
            data, "stock.move.line",
            [("state", "=", "done"), ("picking_id.picking_type_id.code", "=", "internal"),
             ("date", ">=", since), ("date", "<=", until),
             ("location_id", "child_of", source), ("location_dest_id", "child_of", destination)],
            ["lot_id", "quantity", "picking_id"],
        )
        moves += [(sign, row) for row in rows]
    return moves


async def calc_material(data, project, period=(YEAR, MONTH)):
    """Chi phí vật tư: số lượng chuyển ra (trừ trả về) x "Giá vốn lot" của lô."""
    moves = await site_moves(data, project, period)
    lot_ids = sorted({r["lot_id"][0] for _, r in moves if r["lot_id"]})
    lots = await search(data, "stock.lot", [("id", "in", lot_ids)], ["cost_price"])
    cost = {lot["id"]: dec(lot["cost_price"]) for lot in lots}
    without_lot = sum(1 for _, r in moves if not r["lot_id"])
    if without_lot:
        print(f"  Vật tư {period[1]:02d}/{period[0]}: {without_lot} dòng kho không có lô, "
              "không có giá vốn")
    return sum(
        (sign * dec(r["quantity"]) * cost[r["lot_id"][0]] for sign, r in moves if r["lot_id"]),
        ZERO,
    )


CALCULATORS = {
    "do_dang": calc_work_in_progress,
    "vat_tu": calc_material,
    "thau_phu": calc_subcontract,
    "luong": calc_salary,
    "hoat_dong": calc_operating,
    "tam_tinh": calc_provisional,
}


# ---- KPI Board (nguồn của Sản lượng, Doanh thu) ----------------------------------------
def board_query(project):
    return urlencode({"from_month": MONTH, "from_year": YEAR, "to_month": MONTH, "to_year": YEAR,
                      "prj": project["id"]})


async def board_shown_value(ui, label):
    """Số "TH" của tháng trên bảng "Theo từng Dự án", đơn vị tỷ đồng, 1 chữ số lẻ."""
    text = await ui.page.locator("#s4 table").first.evaluate(
        """(table, label) => {
            for (const row of table.rows) {
                const cells = [...row.cells].map(c => c.innerText.trim());
                const at = cells.indexOf(label);
                // sau ô chỉ tiêu: đầu kỳ KH, đầu kỳ TH, tháng KH, tháng TH
                if (at >= 0) return cells[at + 4];
            }
            return null;
        }""",
        label,
    )
    assert text is not None, f"KPI Board không có dòng '{label}'"
    return ZERO if text == "—" else Decimal(text.replace(".", "").replace(",", "."))


async def board_exact_values(ui, project, folder):
    """Sản lượng, Doanh thu chính xác đến đồng từ file Excel của KPI Board (đơn vị tỷ đồng)."""
    response = await ui.page.request.get(
        ui.url(f"/kpi-board/performance/export?{board_query(project)}"), timeout=180000
    )
    assert response.ok, f"KPI Board xuất Excel lỗi HTTP {response.status}"
    path = folder / f"kpi_board_{project['project_code']}.xlsx"
    path.write_bytes(await response.body())
    sheet = openpyxl.load_workbook(path, data_only=True)["Chi tiết theo dự án"]
    header = {
        (sheet.cell(1, c).value, sheet.cell(2, c).value): c for c in range(1, sheet.max_column + 1)
    }
    column = header.get((f"T{MONTH}/{YEAR}", "TH"))
    assert column, f"File KPI Board không có cột TH của T{MONTH}/{YEAR}"
    values = {}
    for row in range(3, sheet.max_row + 1):
        if sheet.cell(row, 4).value != project["project_code"]:
            continue
        for key in ("san_luong", "doanh_thu"):
            if sheet.cell(row, 8).value == LABELS[key]:
                values[key] = (dec(sheet.cell(row, column).value) * 10**9).quantize(Decimal("1"))
    assert set(values) == {"san_luong", "doanh_thu"}, (
        f"File KPI Board thiếu dòng Sản lượng/Doanh thu của {project['project_code']}: {values}"
    )
    return values


# ---- Mở màn hình nguồn trên giao diện ---------------------------------------------------
async def open_screen(ui, data, key, view, record_id=None, debug=False, cids=True):
    """Mở màn hình của một menu (tra theo xmlid), dạng danh sách hoặc form."""
    xmlid, model = SCREENS[key]
    module, name = xmlid.split(".")
    refs = await search(data, "ir.model.data",
                        [("module", "=", module), ("name", "=", name)], ["res_id"])
    assert refs, f"Không tìm thấy menu {xmlid}"
    menu_id = refs[0]["res_id"]
    menus = await search(data, "ir.ui.menu", [("id", "=", menu_id)], ["action"])
    assert menus and menus[0]["action"], f"Tài khoản không mở được menu {xmlid}"
    action = menus[0]["action"].split(",")[1]
    path = (f"/web{'?debug=1' if debug else ''}#menu_id={menu_id}"
            f"&action={action}&model={model}&view_type={view}")
    if cids:
        path += f"&cids={COMPANY_ID}"
    if record_id:
        path += f"&id={record_id}"
    # Đi qua trang trắng để Odoo nạp lại hẳn, không dùng lại màn hình đang mở.
    await ui.page.goto("about:blank")
    await ui.page.goto(ui.url(path), timeout=120000)
    shown = ".o_list_view" if view == "list" else ".o_form_view"
    await expect(ui.page.locator(shown).first).to_be_visible(timeout=90000)
    await ui.wait.for_all()


async def show_filtered_list(ui, data, key, domain):
    """Mở danh sách, thay bộ lọc mặc định bằng `domain`, hiện đủ mọi dòng. Trả về số dòng."""
    count = await data.call(SCREENS[key][1], "search_count", [domain])
    assert count, f"Không có bản ghi nào để xem trên màn hình {key}: {domain}"
    await open_screen(ui, data, key, "list", debug=True)
    page = ui.page
    facets = page.locator(".o_searchview_facet")
    remaining = await facets.count()
    while remaining:
        await page.locator("input.o_searchview_input").press("Backspace")
        remaining -= 1
        await expect(facets).to_have_count(remaining, timeout=30000)
    await ui.wait.for_all()
    await page.locator(".o_searchview_dropdown_toggler").click()
    await page.locator(".o_add_custom_filter").click()
    dialog = page.locator(".modal-dialog").last
    await dialog.locator("textarea").fill(repr(domain))
    await dialog.locator("textarea").press("Tab")
    await ui.wait.for_all()
    await dialog.locator(".modal-footer .btn-primary").click()
    await expect(page.locator(".modal-dialog")).to_have_count(0, timeout=60000)
    await expect(page.locator(".o_pager_limit")).to_have_text(str(count), timeout=90000)
    if count > 80:  # mặc định mỗi trang 80 dòng, tổng cuối bảng chỉ cộng các dòng đang hiện
        await page.locator(".o_pager_value").click()
        pager = page.locator("input.o_pager_value")
        await pager.fill(f"1-{count}")
        await pager.press("Enter")
    await expect(page.locator(".o_data_row")).to_have_count(count, timeout=90000)
    await ui.wait.for_all()
    return count


async def mark(locator, label=""):
    await locator.evaluate(MARK_JS, label)


async def column_index(page, title):
    headers = [text.strip() for text in
               await page.locator(".o_list_table thead th").all_inner_texts()]
    assert title in headers, f"Danh sách không có cột '{title}': {headers}"
    return headers.index(title)


async def mark_column(page, title, label=""):
    header = page.locator(".o_list_table thead th").nth(await column_index(page, title))
    await header.scroll_into_view_if_needed()
    await mark(header, label)


def screen_amount(text):
    """"35.324.138.422 ₫" -> Decimal("35324138422")."""
    digits = re.sub(r"[^0-9,\-]", "", text).replace(",", ".")
    return Decimal(digits) if digits else ZERO


async def footer_amount(page, title, label):
    """Số tổng cuối bảng của một cột, đồng thời đánh dấu ô đó."""
    cell = page.locator(".o_list_table tfoot td").nth(await column_index(page, title))
    await cell.scroll_into_view_if_needed()
    await mark(cell, label)
    return screen_amount(await cell.inner_text())


async def column_sum(page, title):
    """Cộng các ô của một cột không có dòng tổng sẵn."""
    index = await column_index(page, title)
    cells = page.locator(f".o_list_table tbody tr.o_data_row > td:nth-child({index + 1})")
    return sum((screen_amount(text) for text in await cells.all_inner_texts()), ZERO)


def check_screen(name, shown, source):
    assert abs(shown - source) < TOLERANCE, (
        f"{name}: trên màn hình {money(shown)}, dữ liệu đọc được {money(source)}"
    )


async def mark_board(ui):
    """Đánh dấu ô tên chỉ tiêu và ô TH của tháng cho hai dòng Sản lượng, Doanh thu."""
    await ui.page.locator("#s4 table").first.evaluate(
        """(table) => {
            for (const [label, letter] of [['Sản lượng', 'H'], ['Doanh thu', 'I']]) {
                for (const row of table.rows) {
                    const cells = [...row.cells];
                    const at = cells.findIndex(c => c.innerText.trim() === label);
                    if (at < 0) continue;
                    cells[at].style.outline = '3px solid #e5484d';
                    cells[at + 4].style.outline = '3px solid #e5484d';
                    cells[at].append(' (cột ' + letter + ')');
                    break;
                }
            }
        }"""
    )


# ---- Tham quan nguồn dữ liệu của từng cột -----------------------------------------------
async def show_project_sources(ui, data, project, guide):
    """Cột B-G: form dự án và danh sách dự án lọc theo nhóm."""
    info = project_info(project)
    page = ui.page

    await guide.step(ui, "Xem thông tin dự án trên form (cột C-G)",
                     f"Vào Xây lắp > Dự án > Các dự án, mở dự án {info['ma_du_an']}. Ô Project "
                     f"Code là cột D ({info['ma_du_an']}); tên dự án ở đầu form là cột E; Business "
                     f"Unit là cột C ({info['linh_vuc']}, báo cáo bỏ mã trong ngoặc vuông); BLĐ "
                     f"phụ trách là cột F ({info['quan_ly']}); Project Manager là cột G "
                     f"({info['gdda']}).")
    await open_screen(ui, data, "du_an", "form", record_id=project["id"])
    for field, letter, key in (("project_code", "D", "ma_du_an"), ("name", "E", "du_an"),
                               ("business_unit_id", "C", "linh_vuc"),
                               ("responsible_management_id", "F", "quan_ly"),
                               ("user_id", "G", "gdda")):
        widget = page.locator(f".o_form_view .o_field_widget[name={field}]").first
        await expect(widget).to_be_visible(timeout=60000)
        shown = await widget.evaluate(
            "e => { const i = e.querySelector('input, textarea'); return i ? i.value : e.innerText }"
        )
        assert info[key].strip() in shown, (
            f"Form dự án, trường {field}: mong đợi '{info[key]}', thực tế '{shown}'"
        )
        # Ô có ảnh đại diện (F, G) không vẽ được khung quanh cả widget, nên đánh dấu ô nhập.
        box = widget.locator("input")
        await mark(box.first if key in ("quan_ly", "gdda") and await box.count() else widget,
                   letter)
    await guide.shot(ui)

    await guide.step(ui, "Xem Nhóm dự án (cột B)",
                     "Form dự án không hiện trường Nhóm, nên xem ở danh sách Các dự án: bấm mũi "
                     "tên ở ô tìm kiếm > Thêm bộ lọc tùy chỉnh, lọc đúng dự án và Nhóm dự án = "
                     f"\"{info['nhom']}\". Dự án còn lại trong danh sách nghĩa là cột B đúng.")
    assert project["project_category_id"], f"Dự án {info['ma_du_an']} chưa gán Nhóm dự án"
    count = await show_filtered_list(
        ui, data, "du_an",
        [("id", "=", project["id"]),
         ("project_category_id", "=", project["project_category_id"][0])],
    )
    assert count == 1, f"Lọc theo dự án và nhóm phải ra 1 dòng, thực tế {count}"
    await mark(page.locator(".o_searchview_facet").last, "B")
    await guide.shot(ui)


async def show_journal(ui, data, project, prefixes, letter):
    """Bút toán đã ghi sổ trong tháng của dự án; kiểm tổng Nợ cuối bảng. Trả về (số dòng, Nợ)."""
    start, end = month_bounds()
    domain = [("company_id", "=", COMPANY_ID), ("parent_state", "=", "posted"),
              ("date", ">=", str(start)), ("date", "<=", str(end)),
              ("analytic_distribution", "in", [project["analytic_account_id"][0]])]
    domain += ["|"] * (len(prefixes) - 1)
    domain += [("account_id.code", "=like", prefix + "%") for prefix in prefixes]
    count = await show_filtered_list(ui, data, "but_toan", domain)
    rows = await search(data, "account.move.line", domain, ["debit"])
    debit = sum((dec(r["debit"]) for r in rows), ZERO)
    await mark_column(ui.page, "Nợ", letter)
    check_screen(f"Tổng Nợ cột {letter}", await footer_amount(ui.page, "Nợ", letter), debit)
    return count, debit


async def cost_accounts(data, group):
    rows = await search(
        data, "xb.cons.kpi.cost.account",
        [("company_id", "=", COMPANY_ID), ("cost_group", "=", group), ("source", "=", "journal")],
        ["account_prefix"],
    )
    assert rows, f"Tài khoản chi phí KPI chưa khai báo nhóm {group}"
    return sorted(str(r["account_prefix"]) for r in rows)


async def show_cost_sources(ui, data, project, expected, guide):
    """Cột K-P: lần lượt từng màn hình chứng từ gốc."""
    page = ui.page
    code = project["project_code"]
    start, end = month_bounds()

    def number(key):
        return vn_number(expected[key].quantize(MILLI))

    # ---- K ----
    await guide.step(ui, "Xem dịch chuyển kho vật tư (cột K)",
                     "Vào Tồn kho > Báo cáo > Lịch sử dịch chuyển, lọc Trạng thái Hoàn thành, "
                     f"phiếu nội bộ, trong tháng {PERIOD}, giữa kho vật tư và kho công trình của "
                     f"{code}. Cộng Số lượng x Giá vốn lot khi đi từ Tồn kho NVL sang Kho công "
                     "trình, trừ khi trả về; điều chuyển giữa các kho công trình không tính. "
                     f"Kết quả cột K = {number('vat_tu')}.")
    material, site = project["material_location_ids"], project["site_location_ids"]
    since, until = utc_bounds()
    used = len(await site_moves(data, project, (YEAR, MONTH)))
    if used:
        count = await show_filtered_list(ui, data, "kho", [
            ("state", "=", "done"), ("picking_id.picking_type_id.code", "=", "internal"),
            ("date", ">=", since), ("date", "<=", until),
            "|",
            "&", ("location_id", "child_of", material), ("location_dest_id", "child_of", site),
            "&", ("location_id", "child_of", site), ("location_dest_id", "child_of", material),
        ])
        assert count == used, f"Màn hình có {count} dòng kho, công thức cột K dùng {used} dòng"
        for title, label in (("Số lô/sê-ri", "K"), ("Từ", ""), ("Đến", ""), ("Số lượng", "K")):
            await mark_column(page, title, label)
    else:
        # Dự án không có kho vật tư/kho công trình cấu hình, hoặc không có dịch chuyển trong
        # tháng: cột K hợp lệ bằng 0, không có màn hình nào để chụp/đánh dấu.
        print(f"  {code} kỳ {PERIOD}: không có dòng kho nào -> cột K = 0, bỏ qua chụp màn hình kho.")
    await guide.shot(ui)

    # ---- L ----
    await guide.step(ui, "Xem bút toán chi phí nhà thầu phụ (cột L)",
                     "Vào Kế toán > Tổng hợp > Sổ nhật ký > Hạng mục bút toán, lọc Đã vào sổ, "
                     f"trong tháng {PERIOD}, phân bổ phân tích của {code}, tài khoản "
                     f"{SUBCONTRACT_ACCOUNT}. Tổng cột Nợ ở cuối bảng là cột L = "
                     f"{number('thau_phu')}.")
    await show_journal(ui, data, project, [SUBCONTRACT_ACCOUNT], "L")
    await guide.shot(ui)

    # ---- M ----
    salary = await cost_accounts(data, "salary")
    await guide.step(ui, "Xem tài khoản chi phí lương (cột M)",
                     "Vào Xây lắp > KPI Board > Tài khoản chi phí KPI, lọc nhóm Chi phí lương. "
                     f"Tài khoản lương là {', '.join(salary)}; cột Cách lấy cho biết lấy Nợ trừ "
                     "bút toán đảo; ô \"Lấy tháng trước khi chưa có\" nghĩa là tháng không phát "
                     "sinh thì dùng số tháng trước.")
    await show_filtered_list(ui, data, "tk_kpi", [("company_id", "=", COMPANY_ID),
                                                  ("cost_group", "=", "salary")])
    for title, label in (("Đầu số tài khoản", "M"), ("Cách lấy", ""),
                         ("Lấy tháng trước khi chưa có", "")):
        await mark_column(page, title, label)
    await guide.shot(ui)

    await guide.step(ui, "Xem bút toán chi phí lương (cột M)",
                     f"Ở Hạng mục bút toán, lọc tài khoản {', '.join(salary)} của {code} trong "
                     f"tháng {PERIOD}. Cột M = Nợ của bút toán thường trừ Có của bút toán đảo = "
                     f"{number('luong')}.")
    await show_journal(ui, data, project, salary, "M")
    await guide.shot(ui)

    # ---- N ----
    operating = [prefix for prefix in await cost_accounts(data, "operating")
                 if prefix.startswith("6")]
    await guide.step(ui, "Xem tài khoản chi phí hoạt động (cột N)",
                     "Vào Xây lắp > KPI Board > Tài khoản chi phí KPI, lọc nhóm Chi phí hoạt "
                     f"động. Các tài khoản đầu 6 được tính: {', '.join(operating)}.")
    await show_filtered_list(ui, data, "tk_kpi", [("company_id", "=", COMPANY_ID),
                                                  ("cost_group", "=", "operating"),
                                                  ("source", "=", "journal")])
    await mark_column(page, "Đầu số tài khoản", "N")
    await guide.shot(ui)

    await guide.step(ui, "Xem bút toán chi phí hoạt động (cột N)",
                     f"Ở Hạng mục bút toán, lọc các tài khoản {', '.join(operating)} của {code} "
                     f"trong tháng {PERIOD}. Tổng cột Nợ là cột N = {number('hoat_dong')}. Chỉ "
                     "khi xem tháng hiện tại mới cộng thêm Nợ trừ Có của tài khoản tạm ứng 141.")
    await show_journal(ui, data, project, operating, "N")
    await guide.shot(ui)

    # ---- O ----
    report_domain = [("project_id", "=", project["id"]), ("progress_type", "=", "vendor"),
                     ("state", "=", "approve"),
                     ("week_end_date", ">=", str(start)), ("week_end_date", "<=", str(end))]
    reports = await search(data, "project.progress.report", report_domain,
                           ["total_executed_value"])
    produced = sum((dec(r["total_executed_value"]) for r in reports), ZERO)
    accepted = produced - expected["do_dang"]
    await guide.step(ui, "Xem Báo cáo sản lượng BB' (cột O, phần A)",
                     "Vào Xây lắp > Báo Cáo Sản Lượng > Báo Cáo Sản Lượng BB', lọc dự án "
                     f"{code}, Đã duyệt, Đến ngày trong tháng {PERIOD}. Tổng cột \"Tổng giá trị "
                     f"thực hiện đợt này\" là A = {money(produced)}.")
    await show_filtered_list(ui, data, "sl_bb", report_domain)
    title = "Tổng giá trị thực hiện đợt này"
    await mark_column(page, title, "A")
    check_screen("Phần A của cột O", await footer_amount(page, title, "A"), produced)
    await guide.shot(ui)

    stages = await search(data, "ipc.stage", [("name", "in", IPC_STAGES)], ["name"])
    ipc_domain = [("project_id", "=", project["id"]),
                  ("date", ">=", str(start)), ("date", "<=", str(end)),
                  ("custom_status", "in", [stage["id"] for stage in stages])]
    value_title = "Giá trị thực hiện (Trước VAT)"
    await guide.step(ui, "Xem Phiếu giá nhà thầu chính (cột O, phần B)",
                     "Vào Xây lắp > Phiếu giá IPC > Phiếu giá nhà thầu chính, lọc dự án "
                     f"{code}, trạng thái Approved hoặc Paid, ngày nghiệm thu trong tháng "
                     f"{PERIOD}. Cộng cột \"{value_title}\" được B = {money(accepted)}. Cột O = "
                     f"A - B = {money(produced)} - {money(accepted)} = {number('do_dang')}.")
    await show_filtered_list(ui, data, "ipc_bb",
                             [*ipc_domain, ("is_customer_ipc", "=", False)])
    await mark_column(page, value_title, "B")
    check_screen("Phần B của cột O", await column_sum(page, value_title), accepted)
    await guide.shot(ui)

    # ---- P ----
    ab_domain = [*ipc_domain, ("is_customer_ipc", "=", True),
                 ("payment_type", "not in", IPC_AB_ADVANCE_TYPES)]
    ab_rows = await search(data, "construction.ipc", ab_domain,
                           ["name", "executed_value_before_vat_amount",
                            "contract_construction_package"])
    counted = [r for r in ab_rows if r["contract_construction_package"]]
    counted_value = sum((dec(r["executed_value_before_vat_amount"]) for r in counted), ZERO)
    rate = await conversion_rate(data, project)
    detail = "; ".join(
        f"{r['name']} = {money(dec(r['executed_value_before_vat_amount']))}" for r in counted
    )
    await guide.step(ui, "Xem Phiếu giá chủ đầu tư (cột P)",
                     "Vào Xây lắp > Phiếu giá IPC > Phiếu giá chủ đầu tư, lọc dự án "
                     f"{code}, Approved hoặc Paid, trong tháng {PERIOD}, bỏ phiếu tạm ứng. Trong "
                     f"{len(ab_rows)} phiếu chỉ tính {len(counted)} phiếu có Gói thầu: {detail}. "
                     f"Cộng lại: {money(counted_value)}.")
    await show_filtered_list(ui, data, "ipc_ab", ab_domain)
    await mark_column(page, value_title, "P")
    names = {r["name"] for r in counted}
    rows = page.locator(".o_data_row")
    for i in range(await rows.count()):
        text = await rows.nth(i).inner_text()
        if any(name in text for name in names):
            await mark(rows.nth(i))
    await guide.shot(ui)

    plans = await search(
        data, "deliverable.payment.plan",
        [("project_id", "=", project["id"]), ("type", "=", "customer"), ("state", "=", "confirm")],
        ["name"],
    )
    assert plans, f"Dự án {code} chưa có Kế hoạch sản lượng đã xác nhận"
    await guide.step(ui, "Xem Hệ số chuyển đổi chi phí (cột P)",
                     "Vào Xây lắp > Đối tác > Kế hoạch sản lượng, mở kế hoạch khách hàng đã xác "
                     f"nhận của {code}. Hệ số chuyển đổi chi phí = {vn_number(rate)}; nhân với "
                     f"giá trị phiếu giá: {money(counted_value)} x {vn_number(rate)} = "
                     f"{money(counted_value * rate)}.")
    await open_screen(ui, data, "ke_hoach", "form", record_id=plans[0]["id"])
    widget = page.locator(".o_form_view .o_field_widget[name=cost_conversion_rate]")
    await expect(widget).to_be_visible(timeout=60000)
    await widget.scroll_into_view_if_needed()
    await mark(widget, "P")
    await guide.shot(ui)

    opening = await latest_opening(data, project)
    await guide.step(ui, "Xem Số liệu đầu kỳ KPI (cột P)",
                     f"Vào Xây lắp > KPI Board > Số liệu đầu kỳ, lọc dự án {code}. Bản ghi gần "
                     f"nhất trước kỳ là {opening['month']}/{opening['year']}, TH chi phí đầu kỳ "
                     f"{money(dec(opening['opening_actual_cost']))}; lũy kế tính từ tháng kế "
                     "tiếp. Vượt(T) = lớn hơn giữa 0 và (phiếu giá lũy kế x hệ số - chi phí ghi "
                     f"sổ lũy kế). Cột P = Vượt(T) - Vượt(T-1) = {number('tam_tinh')}.")
    await show_filtered_list(ui, data, "dau_ky", [("project_id", "=", project["id"])])
    for title, label in (("Tháng", ""), ("Năm", ""), ("TH chi phí đầu kỳ", "P")):
        await mark_column(page, title, label)
    await guide.shot(ui)


# ---- Wizard Báo cáo hiệu quả xây lắp ----------------------------------------------------
async def open_report_wizard(ui, data):
    """Mở theo menu: mở thẳng URL của wizard làm Odoo báo lỗi JavaScript."""
    page = ui.page
    # Đứng sẵn ở một màn hình của ứng dụng Xây lắp để thanh menu của ứng dụng hiện ra.
    await open_screen(ui, data, "du_an", "list")
    section = page.locator(f".o_menu_sections [data-menu-xmlid='{REPORT_SECTION_MENU}']")
    more = page.locator(".o_menu_sections_more button")
    await expect(section).to_have_count(1, timeout=60000)
    # Màn hình hẹp thì mục "Báo cáo" bị gom vào nút "+".
    if await section.is_visible():
        await section.click()
    else:
        await more.click()
    await page.locator(f".dropdown-menu:visible [data-menu-xmlid='{WIZARD_MENU}']").click()
    dialog = page.locator(".modal-dialog:has(button[name=action_export])")
    await expect(dialog).to_be_visible(timeout=60000)
    # Wizard điền sẵn mọi nhóm dự án; chờ danh sách dự án mặc định nạp xong.
    await expect(
        dialog.locator(".o_field_widget[name=project_ids] .o_tag").first
    ).to_be_visible(timeout=60000)
    return dialog


def css_string(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


async def keep_only_projects(dialog, names):
    """Xóa mọi tag dự án không nằm trong `names`.

    Không đụng vào ô "Nhóm dự án": mỗi lần đổi nhóm là một lời gọi onchange, còn xóa tag dự án
    thì không gọi server. cc1-guard giới hạn 20 lời gọi ghi/onchange trên wizard trong một lượt.
    """
    tags = dialog.locator(".o_field_widget[name=project_ids] .o_tag")
    keep = "".join(f":not([title={css_string(name)}])" for name in names)
    others = dialog.locator(f".o_field_widget[name=project_ids] .o_tag{keep} .o_delete")
    remaining = await others.count()
    while remaining:
        await others.first.click()
        remaining -= 1
        await expect(others).to_have_count(remaining)
    await expect(tags).to_have_count(len(names))
    for name in names:
        await expect(
            dialog.locator(f".o_field_widget[name=project_ids] .o_tag[title={css_string(name)}]")
        ).to_have_count(1)


async def select_filters(ui, dialog, projects):
    month = dialog.locator(".o_field_widget[name=month] select")
    await month.select_option(label=str(MONTH))
    year = dialog.locator(".o_field_widget[name=year] input")
    await year.fill(str(YEAR))
    await year.press("Tab")
    await ui.wait.for_all()
    await dialog.locator("input[data-value=month]").check()
    await keep_only_projects(dialog, [project["name"] for project in projects])


def read_report(path, project_codes):
    """Đọc file báo cáo, kiểm cấu trúc, trả về {mã dự án: {khóa cột: giá trị ô}}."""
    sheet = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    assert (sheet["H2"].value, sheet["H3"].value) == (MONTH, YEAR), (
        f"File báo cáo ghi kỳ {sheet['H2'].value}/{sheet['H3'].value}, mong đợi {PERIOD}"
    )
    assert sheet.max_column == LAST_COLUMN, (
        f"Báo cáo phải có {LAST_COLUMN} cột (A-Q), thực tế {sheet.max_column}"
    )
    for key, (column, title) in COLUMNS.items():
        headers = {sheet.cell(5, column).value, sheet.cell(6, column).value}
        assert title in headers, f"Cột {column} của báo cáo không phải '{title}' ({key}): {headers}"
    group = sheet.cell(5, COLUMNS["vat_tu"][0]).value
    assert group == "CHI PHÍ", f"Tiêu đề gộp của cột K-P phải là 'CHI PHÍ', thực tế {group!r}"

    # Từ dòng 7 chỉ được có đúng một dòng cho mỗi dự án đã chọn (không có dòng Tổng cộng).
    filled = [
        r for r in range(7, sheet.max_row + 1)
        if any(sheet.cell(r, c).value not in (None, "") for c in range(1, LAST_COLUMN + 1))
    ]
    assert filled == list(range(7, 7 + len(project_codes))), (
        f"Mong đợi {len(project_codes)} dòng dữ liệu từ dòng 7, thực tế các dòng {filled}"
    )
    rows = [
        {key: sheet.cell(r, column).value for key, (column, _) in COLUMNS.items()} for r in filled
    ]
    codes = [row["ma_du_an"] for row in rows]
    assert sorted(codes) == sorted(project_codes), (
        f"Báo cáo phải gồm dự án {sorted(project_codes)}, thực tế {sorted(codes)}"
    )
    numbers = [row["stt"] for row in rows]
    assert numbers == list(range(1, len(rows) + 1)), f"Cột A phải đánh số 1..{len(rows)}: {numbers}"
    return {row["ma_du_an"]: row for row in rows}


def compare_row(project, row, position, expected, reference, tolerance):
    """So 17 cột của một dòng dự án. Trả về (các dòng đối chiếu, các dòng lệch)."""
    lines, wrong = [], []

    def add(key, text, passed):
        column = COLUMNS[key][0]
        line = (f"{get_column_letter(column)} {LABELS[key]}: {text} -> "
                + ("ĐẠT" if passed else "LỆCH"))
        lines.append(line)
        if not passed:
            wrong.append(f"{project['project_code']} {line}")

    add("stt", f"mong đợi {position}; báo cáo {row['stt']}", row["stt"] == position)
    for key, value in project_info(project).items():
        shown = str(row[key] or "").strip()
        value = value.strip()
        # Ô "DỰ ÁN" có thể kèm thêm dòng "mã · nhóm" dưới tên.
        passed = value in shown if key == "du_an" else shown == value
        add(key, f"dữ liệu gốc \"{value}\"; báo cáo \"{' / '.join(shown.splitlines())}\"", passed)
    for key in ALL_INDICATORS:
        actual = dec(row[key])
        known = reference.get(key)
        compared = [expected[key]] if known is None else [expected[key], known]
        text = (f"dữ liệu gốc {vn_number(expected[key].quantize(MILLI))}; "
                f"báo cáo {vn_number(actual.quantize(MILLI))}")
        if known is not None:
            text += f"; tham chiếu {vn_number(known)}"
        add(key, text, all(abs(actual - value) < tolerance for value in compared))
    return lines, wrong


# ---- Kịch bản chung ---------------------------------------------------------------------
async def source_values(ui, data, project, folder):
    """Giá trị các cột H-Q tính từ KPI Board và chứng từ gốc."""
    expected = await board_exact_values(ui, project, folder)
    for key, calculate in CALCULATORS.items():
        expected[key] = await calculate(data, project)
    expected["chenh_lech"] = expected["san_luong"] - expected["doanh_thu"]
    expected["loi_nhuan"] = expected["san_luong"] - sum(
        (expected[key] for key in COST_KEYS), ZERO
    )
    return expected


async def run_report_case(ui, data, case, folder, guide, *, before_board=None,
                          after_board=None):
    """Kịch bản chung. `before_board`, `after_board` mở thêm các màn hình nguồn của từng cột."""
    projects = [await find_project(data, code) for code in case["project_codes"]]
    names = ", ".join(f"\"{project['name']}\"" for project in projects)
    expected = {}
    for project in projects:
        expected[project["project_code"]] = await source_values(ui, data, project, folder)
    first = projects[0]
    if before_board:
        await before_board(ui, data, first, guide)

    formulas = ". ".join(
        f"{code}: cột J = H - I = {money(values['san_luong'])} - {money(values['doanh_thu'])} = "
        f"{money(values['chenh_lech'])}" for code, values in expected.items()
    )
    await guide.step(ui, "Xem Sản lượng và Doanh thu trên KPI Board",
                     "Vào Xây lắp > KPI Board > KPI SL, DT & Lợi nhuận gộp, chọn kỳ "
                     f"{PERIOD} và lần lượt từng dự án {names}, bấm \"Áp dụng\". Ở bảng \"Theo "
                     "từng Dự án\" (đơn vị tỷ đồng), ô TH của tháng trên dòng Sản lượng là cột H, "
                     f"trên dòng Doanh thu là cột I. {formulas}.")
    shown = {}
    for project in projects:
        code = project["project_code"]
        await ui.page.goto(ui.url(f"/kpi-board/performance?{board_query(project)}"),
                           timeout=120000)
        await expect(ui.page.locator("#s4 table").first).to_contain_text(code, timeout=90000)
        await ui.page.locator("#s4").scroll_into_view_if_needed()
        shown[code] = {
            key: await board_shown_value(ui, LABELS[key]) for key in ("san_luong", "doanh_thu")
        }
    await mark_board(ui)
    await guide.shot(ui)
    if after_board:
        await after_board(ui, data, first, expected[first["project_code"]], guide)

    await guide.step(ui, "Mở Báo cáo hiệu quả xây lắp",
                     "Vào ứng dụng \"Xây lắp\", chọn menu \"Báo cáo\" > \"Báo cáo hiệu quả xây "
                     "lắp\" (màn hình hẹp thì bấm nút \"+\" trên thanh menu).")
    dialog = await open_report_wizard(ui, data)
    await guide.shot(ui)

    await guide.step(ui, "Chọn kỳ báo cáo và dự án",
                     f"Chọn Tháng {MONTH}, Năm {YEAR}, Số liệu \"Tháng\". Ở ô \"Dự án\", bấm "
                     f"dấu x để bỏ các dự án khác, chỉ giữ {names}.")
    await select_filters(ui, dialog, projects)
    await guide.shot(ui)

    await guide.step(ui, "Xuất Excel", "Bấm \"Xuất Excel\" và mở file vừa tải về.")
    async with ui.page.expect_download(timeout=180000) as download_info:
        await dialog.locator("button[name=action_export]").click()
    download = await download_info.value
    path = folder / download.suggested_filename
    await download.save_as(path)
    await guide.shot(ui)
    report = read_report(path, case["project_codes"])

    # Thứ tự dòng trong file do báo cáo quyết định (theo nhóm dự án).
    by_code = {project["project_code"]: project for project in projects}
    tables, summary, wrong = [], [], []
    for position, (code, row) in enumerate(report.items(), start=1):
        lines, bad = compare_row(by_code[code], row, position, expected[code],
                                 case["expected"].get(code, {}), case["tolerance"])
        tables.append(f"[{code} {PERIOD}] dòng {position}\n  " + "\n  ".join(lines))
        summary.append(f"{code}: " + ". ".join(lines))
        wrong += bad
    table = "\n".join(tables)
    print("\n" + table)
    (folder / "doi_chieu.txt").write_text(table + "\n", encoding="utf-8")

    await guide.step(ui, "Đối chiếu 17 cột với dữ liệu gốc",
                     "So từng cột A-Q trong file Excel với dữ liệu gốc. Cột Q (Lợi nhuận gộp) = "
                     "Sản lượng (H) - (K + L + M + N + O + P). "
                     + ". ".join(summary) + ".")
    await guide.shot(ui)

    for code, values in shown.items():
        for key, value in values.items():
            rounded = (dec(report[code][key]) / 10**9).quantize(Decimal("0.1"),
                                                                rounding=ROUND_HALF_UP)
            assert value == rounded, (
                f"{code}: {LABELS[key]} trên KPI Board hiển thị {value} tỷ, "
                f"file báo cáo là {rounded} tỷ"
            )
    assert not wrong, f"Kỳ {PERIOD}, {len(wrong)} ô lệch:\n  " + "\n  ".join(wrong)


async def test_hqxl_01_gtla115(async_odoo_ui, odoo_data, cc1, results_dir, guide):
    case = CASE_DATA["test_hqxl_01_gtla115"]
    # Chỉ trường hợp demo mở từng màn hình nguồn; các trường hợp sau chạy gọn hơn.
    await run_report_case(async_odoo_ui, odoo_data, case, results_dir, guide,
                          before_board=show_project_sources, after_board=show_cost_sources)


async def test_hqxl_02_binh_dang(async_odoo_ui, odoo_data, cc1, results_dir, guide):
    case = CASE_DATA["test_hqxl_02_binh_dang"]
    await run_report_case(async_odoo_ui, odoo_data, case, results_dir, guide)


async def test_hqxl_03_chi_phi_vat_tu(async_odoo_ui, odoo_data, cc1, results_dir, guide):
    case = CASE_DATA["test_hqxl_03_chi_phi_vat_tu"]
    await run_report_case(async_odoo_ui, odoo_data, case, results_dir, guide)


async def test_hqxl_04_chi_phi_hoat_dong(async_odoo_ui, odoo_data, cc1, results_dir, guide):
    case = CASE_DATA["test_hqxl_04_chi_phi_hoat_dong"]
    await run_report_case(async_odoo_ui, odoo_data, case, results_dir, guide)


async def test_hqxl_05_nhieu_du_an(async_odoo_ui, odoo_data, cc1, results_dir, guide):
    case = CASE_DATA["test_hqxl_05_nhieu_du_an"]
    await run_report_case(async_odoo_ui, odoo_data, case, results_dir, guide)
