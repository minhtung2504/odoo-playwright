# Hồ sơ kỹ thuật: `report.l10n_vn_xb_stock_reports.report_c99_s10dn`

Mô tả: Vietnam C99 S10-DN Report  
Loại: abstract  
Kế thừa: `report.l10n_vn_xb_stock_reports.report_c200_s10dn`  
Thuộc tính: _description=Vietnam C99 S10-DN Report

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | report/report_c99_s10dn.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_categ_valuation_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:26 | Không | - | - | - | - | 1 | - | - |

### `_get_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:59 | Có | 0/7 | - | - | - | - | - | gọi _get_categ_valuation_account,_get_valuation_accounts,_prepare_month_sum_line,_set_counterpart_accounts |

### `_get_report_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:88 | Có | 0/9 | company, company_address, format_number, opening_date, print_time, report_year, valuation_codes | - | - | 2 | - | gọi _get_valuation_accounts |

### `_get_valuation_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:31 | Không | - | - | - | - | 1 | - | gọi _get_categ_valuation_account |

### `_prepare_month_sum_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:53 | Không | - | - | - | - | - | - | - |

### `_prepare_normal_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:15 | Có | 0/3 | counterpart_account, month, move_id, notes | - | - | - | - | - |

### `_set_counterpart_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:39 | Không | - | - | - | - | 1 | - | - |

### `format_number`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_c99_s10dn.py:77 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

không có

## Menu

không có

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:26 _get_categ_valuation_account | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:31 _get_valuation_accounts | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:39 _set_counterpart_accounts | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:88 _get_report_values | Chạy quyền hệ thống (2 chỗ) |
