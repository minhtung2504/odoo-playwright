# Hồ sơ kỹ thuật: `hr.payroll.structure.type`

Mô tả: Salary Structure Type  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Salary Structure Type

## Số liệu

- Trường: 8 (Xboss 4, chuẩn bị sửa 2)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_contract | Chuẩn Odoo | define | models/hr_payroll_structure_type.py:7 |
| xb_hr_contract_salary | Tùy chỉnh Xboss | extend | models/hr_salary_structure_type.py:7 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_payroll_structure_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn bị ghi đè | True | - | - | - | - | hr_contract:11 | xb_hr_payroll |
| Default Working Hours | `default_resource_calendar_id` | Many2one | Chuẩn bị ghi đè | - | - | lambda self: self.env.company.resource_calendar_id | - | resource.calendar | hr_contract:12 | xb_hr_payroll |
| Country | `country_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company.country_id | - | res.country | hr_contract:15 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `country_id.code` | - | hr_contract:16 | - |
| - | `salary_benefits_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract.salary.benefit | xb_hr_contract_salary:11 | - |
| Regular Salary Structure | `property_regular_struct_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.structure | xb_hr_payroll:17 | - |
| 13th-Month Salary Structure | `property_thirteen_month_struct_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.structure | xb_hr_payroll:21 | - |
| Salary Structures | `struct_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.structure | xb_hr_payroll:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `country_code` | related | country_id.code | - |
| `country_id` | field_default | lambda self: self.env.company.country_id | hr_contract |
| `default_resource_calendar_id` | field_default | lambda self: self.env.company.resource_calendar_id | xb_hr_payroll |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_default_regular_struct_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_structure_type.py:9 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_payroll_structure_type_action | Salary Structure Type | tree,form | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_payroll_structure_type_menu | - | - | - | xb_hr_payroll |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_hr_payroll_structure_type_multi_company | HR Payroll Structure Type: Multi Company | ['\|', ('country_id', '=', False), ('country_id', 'in', user.env.companies.mapped('country_id').ids)] | - | - | hr_contract |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_contract.group_hr_contract_manager` | RWCD | hr_contract |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr_contract.hr_contract.group_hr_contract_manager` | Administrator | hr_contract.group_hr_contract_employee_manager |
| `xb_hr_contract_sign.hr_contract.group_hr_contract_manager` | - | xb_sign.group_sign_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_salary_structure_type.py:11 | Trường salary_benefits_ids không có trên view nào đã quét |
