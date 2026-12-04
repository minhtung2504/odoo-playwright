# Hồ sơ kỹ thuật: `abstract.hr.salary.rule`

Mô tả: Hr Salary Rule Abstract  
Loại: abstract  
Thuộc tính: _description=Hr Salary Rule Abstract

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 12, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/abstract_hr_salary_rule.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_payroll:9 | - |
| Salary Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.structure | xb_hr_payroll:10 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `struct_id.company_id` | - | xb_hr_payroll:11 | - |
| - | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_payroll:13 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | True | - | 5 | - | - | xb_hr_payroll:16 | - |
| - | `quantity` | Char | Tùy chỉnh Xboss | - | - | 1.0 | - | - | xb_hr_payroll:18 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.salary.rule.category | xb_hr_payroll:23 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_payroll:25 | - |
| Appears on Payslip | `appears_on_payslip` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_payroll:27 | - |
| Contribution Register | `register_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contribution.register | xb_hr_payroll:29 | - |
| Contribution Register Category | `register_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `register_id.category_id` | hr.contribution.category | xb_hr_payroll:31 | - |
| Description | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:33 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_payroll |
| `appears_on_payslip` | field_default | True | xb_hr_payroll |
| `company_id` | related | struct_id.company_id | - |
| `quantity` | field_default | 1.0 | xb_hr_payroll |
| `register_category_id` | related | register_id.category_id | - |
| `sequence` | field_default | 5 | xb_hr_payroll |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_register_partner` | register_id | The contribution category '%s' requires a partner for its contribution registers. Please specify a partner for the contribution register '%s' | xb_hr_payroll/models/abstract_hr_salary_rule.py:36 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_register_partner`
Decorator: `api.constrains('register_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/abstract_hr_salary_rule.py:36 | Không | - | - | - | - | - | The contribution category '%s' requires a partner for its contribution registers. Please specify a partner for the contribution register '%s' | - |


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
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:9 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:10 | Trường struct_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:11 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:13 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:16 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:18 | Trường quantity không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:23 | Trường category_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:25 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:27 | Trường appears_on_payslip không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:29 | Trường register_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:31 | Trường register_category_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/abstract_hr_salary_rule.py:33 | Trường note không có trên view nào đã quét |
