# Hồ sơ kỹ thuật: `hr.payroll.contrib.action.change.rates`

Mô tả: Payroll Contribution Action Change Rates  
Loại: transient  
Kế thừa: `abstract.hr.payroll.contrib.act`  
Thuộc tính: _description=Payroll Contribution Action Change Rates

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/hr_payroll_contrib_action_change_rates.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payroll Contribution Register | `payroll_contribution_reg_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.contribution.register | xb_hr_payroll:11 | - |
| Employee Contribution Rate (%) | `employee_contrib_rate` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_employee_contrib_rate` (lưu) | - | xb_hr_payroll:13 | - |
| Company Contribution Rate (%) | `company_contrib_rate` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_company_contrib_rate` (lưu) | - | xb_hr_payroll:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_contrib_rate` | compute | ['payroll_contribution_reg_ids.company_contrib_rate'] | xb_hr_payroll |
| `employee_contrib_rate` | compute | ['payroll_contribution_reg_ids.employee_contrib_rate'] | xb_hr_payroll |
| `payroll_contribution_reg_ids` | action_context | active_ids | xb_hr_payroll hr_payroll_contrib_action_change_rates_action |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_contrib_rate` | `_compute_employee_contrib_rate` | Có | payroll_contribution_reg_ids.employee_contrib_rate | xb_hr_payroll/wizard/hr_payroll_contrib_action_change_rates.py:61 |
| `company_contrib_rate` | `_compute_company_contrib_rate` | Có | payroll_contribution_reg_ids.company_contrib_rate | xb_hr_payroll/wizard/hr_payroll_contrib_action_change_rates.py:69 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payroll_contribution_reg_ids` | payroll_contribution_reg_ids | You may not be able to modify registers of different types (%s) at the same time. Please filter for a single type first.; The contribution registers of `%s` you selected have different employee contribution rates. You may want to filter for the registers of the same rate first. Details: %s; The contribution registers of `%s` you selected have different company contribution rates. You may want to filter for the registers of the same rate first. Details: %s | xb_hr_payroll/wizard/hr_payroll_contrib_action_change_rates.py:17 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_payroll_contribution_reg_ids`
Decorator: `api.constrains('payroll_contribution_reg_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_change_rates.py:17 | Không | - | - | - | - | - | You may not be able to modify registers of different types (%s) at the same time. Please filter for a single type first.; The contribution registers of `%s` you selected have different employee contri | - |

### `_compute_company_contrib_rate`
Decorator: `api.depends('payroll_contribution_reg_ids.company_contrib_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_change_rates.py:69 | Không | - | company_contrib_rate | - | - | - | - | - |

### `_compute_employee_contrib_rate`
Decorator: `api.depends('payroll_contribution_reg_ids.employee_contrib_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_change_rates.py:61 | Không | - | employee_contrib_rate | - | - | - | - | - |

### `process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_change_rates.py:76 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_payroll_contrib_action_change_rates_action | Change Contribution Rates | form | - | {'default_payroll_contribution_reg_ids': active_ids} | xb_hr_payroll |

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
