# Hồ sơ kỹ thuật: `report.l10n_vn_xb_stock_reports.report_stockinout`

Mô tả: Vietnam C200 Stock In/Out Report  
Loại: abstract  
Kế thừa: `report.l10n_vn_stock.common`  
Thuộc tính: _description=Vietnam C200 Stock In/Out Report

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | report/report_stock_inout.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_stock_inout.py:24 | Không | - | - | - | - | - | - | gọi _prefetching,_prepare_normal_line,_prepare_sum_line,_res_lines |

### `_prefetching`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_stock_inout.py:12 | Không | - | - | - | - | 1 | - | - |

### `_prepare_normal_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_stock_inout.py:51 | Không | - | - | - | - | - | - | - |

### `_prepare_sum_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_stock_inout.py:67 | Không | - | - | - | - | - | - | - |

### `_res_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | report/report_stock_inout.py:80 | Không | - | - | - | 1 | - | - | - |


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
| raw_sql | Cao | l10n_vn_xb_stock_reports/report/report_stock_inout.py:80 _res_lines | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | l10n_vn_xb_stock_reports/report/report_stock_inout.py:12 _prefetching | Chạy quyền hệ thống (1 chỗ) |
