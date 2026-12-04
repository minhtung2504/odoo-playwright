# Hồ sơ kỹ thuật: `hr.payroll.contrib.action.resume`

Mô tả: Payroll Contribution Action Resume  
Loại: transient  
Kế thừa: `abstract.hr.payroll.contrib.act`  
Thuộc tính: _description=Payroll Contribution Action Resume

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/hr_payroll_contrib_action_resume.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payroll Contribution Register | `payroll_contribution_reg_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.contribution.register | xb_hr_payroll:11 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payroll_contribution_reg_ids.currency_id` | - | xb_hr_payroll:13 | - |
| Computation Base | `contribution_base` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:14 | - |
| Employee Contribution Rate (%) | `employee_contrib_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:16 | - |
| Company Contribution Rate (%) | `company_contrib_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_contrib_rate` | onchange | ['payroll_contribution_reg_ids'] | xb_hr_payroll _onchange_payroll_contribution_reg_ids |
| `contribution_base` | onchange | ['payroll_contribution_reg_ids'] | xb_hr_payroll _onchange_payroll_contribution_reg_ids |
| `currency_id` | related | payroll_contribution_reg_ids.currency_id | - |
| `employee_contrib_rate` | onchange | ['payroll_contribution_reg_ids'] | xb_hr_payroll _onchange_payroll_contribution_reg_ids |
| `payroll_contribution_reg_ids` | action_context | active_ids | xb_hr_payroll hr_payroll_contrib_action_resume_action |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_payroll_contribution_reg_ids` | payroll_contribution_reg_ids | company_contrib_rate, contribution_base, employee_contrib_rate | xb_hr_payroll/wizard/hr_payroll_contrib_action_resume.py:44 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payroll_contribution_reg_ids` | payroll_contribution_reg_ids | All the selected Payroll Contribution Registers must have the same currency; All the selected Payroll Contribution Registers must have the same Computation Base; The selected Payroll Contribution Registers must have the same Employee Contribution Rate; The selected Payroll Contribution Registers must have the same Employee Contribution Rate | xb_hr_payroll/wizard/hr_payroll_contrib_action_resume.py:20 |
| `_check_date` | payroll_contribution_reg_ids, date | - | xb_hr_payroll/wizard/hr_payroll_contrib_action_resume.py:51 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_date`
Decorator: `api.constrains('payroll_contribution_reg_ids', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_resume.py:51 | Có | 0/0 | - | - | - | - | - | - |

### `_check_payroll_contribution_reg_ids`
Decorator: `api.constrains('payroll_contribution_reg_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_resume.py:20 | Không | - | - | - | - | - | All the selected Payroll Contribution Registers must have the same currency; All the selected Payroll Contribution Registers must have the same Computation Base; The selected Payroll Contribution Regi | - |

### `_onchange_payroll_contribution_reg_ids`
Decorator: `api.onchange('payroll_contribution_reg_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_resume.py:44 | Không | - | company_contrib_rate, contribution_base, employee_contrib_rate | - | - | - | - | - |

### `process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_resume.py:54 | Không | - | date_resumed | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_payroll_contrib_action_resume_action | Resume Contribution Registers | form | - | {'default_payroll_contribution_reg_ids': active_ids} | xb_hr_payroll |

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
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
