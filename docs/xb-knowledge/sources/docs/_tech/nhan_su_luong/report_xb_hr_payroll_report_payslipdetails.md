# Hồ sơ kỹ thuật: `report.xb_hr_payroll.report_payslipdetails`

Mô tả: Payslip Details Report  
Loại: abstract  
Thuộc tính: _description=Payslip Details Report

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | report/report_payslip_details.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_report_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/report_payslip_details.py:88 | Không | - | - | - | - | - | - | gọi get_details_by_rule_category,get_lines_by_contribution_register |

### `get_details_by_rule_category`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/report_payslip_details.py:8 | Không | - | payslip_id, x[2] | - | 1 | - | - | - |

### `get_lines_by_contribution_register`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/report_payslip_details.py:63 | Không | - | line.slip_id.id, payslip_id | - | - | 1 | - | - |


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
| raw_sql | Cao | xb_hr_payroll/report/report_payslip_details.py:8 get_details_by_rule_category | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_hr_payroll/report/report_payslip_details.py:63 get_lines_by_contribution_register | Chạy quyền hệ thống (1 chỗ) |
