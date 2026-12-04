# Hồ sơ kỹ thuật: `hr.input.salary.period`

Mô tả: Employee Inputs Salary Period  
Loại: model  
Thuộc tính: _description=Employee Inputs Salary Period, _check_company_auto=True

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_payslip_input.py:48 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_payroll:53 | - |
| - | `year` | Integer | Tùy chỉnh Xboss | True | - | lambda self: fields.Date.today().year | - | - | xb_hr_payroll:54 | - |
| - | `month` | Selection | Tùy chỉnh Xboss | True | - | lambda self: str(fields.Date.today().month) | - | `1` = January; `2` = February; `3` = March; `4` = April; `5` = May; `6` = June; `7` = July; `8` = August; `9` = September; `10` = October; `11` = November; `12` = December | xb_hr_payroll:55 | - |
| Period | `period` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_period` (lưu) | - | xb_hr_payroll:69 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | res.currency | xb_hr_payroll:71 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_hr_payroll:72 | - |
| Salary Structure Type | `structure_type_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_structure_type_id` (lưu) | hr.payroll.structure.type | xb_hr_payroll:73 | - |
| Salary Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_structure_id` (lưu) | hr.payroll.structure | xb_hr_payroll:74 | - |
| Input Salary | `salary_rule_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.salary.rule | xb_hr_payroll:75 | - |
| Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.input.salary.line | xb_hr_payroll:76 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_hr_payroll |
| `currency_id` | related | company_id.currency_id | - |
| `month` | field_default | lambda self: str(fields.Date.today().month) | xb_hr_payroll |
| `period` | compute | ['year', 'month'] | xb_hr_payroll |
| `struct_id` | compute | ['structure_type_id'] | xb_hr_payroll |
| `structure_type_id` | compute | ['company_id'] | xb_hr_payroll |
| `year` | field_default | lambda self: fields.Date.today().year | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `period` | `_compute_period` | Có | year, month | xb_hr_payroll/models/hr_payslip_input.py:95 |
| `structure_type_id` | `_compute_structure_type_id` | Có | company_id | xb_hr_payroll/models/hr_payslip_input.py:100 |
| `struct_id` | `_compute_structure_id` | Có | structure_type_id | xb_hr_payroll/models/hr_payslip_input.py:118 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_period` | period | The period must start on the first day of the month. | xb_hr_payroll/models/hr_payslip_input.py:79 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_period`
Decorator: `api.constrains('period')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_input.py:79 | Không | - | - | - | - | - | The period must start on the first day of the month. | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'period')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_input.py:85 | Không | - | - | - | - | - | - | - |

### `_compute_period`
Decorator: `api.depends('year', 'month')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_input.py:95 | Không | - | period | - | - | - | - | - |

### `_compute_structure_id`
Decorator: `api.depends('structure_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_input.py:118 | Không | - | struct_id | - | - | - | - | - |

### `_compute_structure_type_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_input.py:100 | Không | - | structure_type_id | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_input_salary_period | Employee Inputs Salary Period | tree,form | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_payslip_input_period_line | - | menu_hr_payroll_payslips | xb_hr_payroll.group_hr_payroll_user | xb_hr_payroll |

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
| hr_input_salary_period_comp_rule | HR Input Salary Period multi-company | [('company_id', 'in', company_ids)] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
