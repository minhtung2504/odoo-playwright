# Hồ sơ kỹ thuật: `jsc.analytic.distribution.mixin`

Mô tả: JSC Analytic Distribution Mixin  
Loại: abstract  
Thuộc tính: _description=JSC Analytic Distribution Mixin

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_mpr_employee_advance | Tùy chỉnh Xboss | define | models/jsc_analytic_distribution_mixin.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `get_active_default_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/jsc_analytic_distribution_mixin.py:30 | Không | - | - | - | - | - | - | - |

### `get_parent_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/jsc_analytic_distribution_mixin.py:35 | Không | - | - | - | - | - | - | - |

### `load_analytic_distribution_by_jcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/jsc_analytic_distribution_mixin.py:40 | Không | - | - | - | - | - | - | gọi get_active_default_analytic_distribution,get_parent_id,split_analytic_distribution_by_plan |

### `split_analytic_distribution_by_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/jsc_analytic_distribution_mixin.py:8 | Không | - | bu, department, item, project | - | - | 1 | - | - |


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
| sudo | Trung bình | xb_mpr_employee_advance/models/jsc_analytic_distribution_mixin.py:8 split_analytic_distribution_by_plan | Chạy quyền hệ thống (1 chỗ) |
