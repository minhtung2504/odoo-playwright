# Hồ sơ kỹ thuật: `hr.payroll.contribution.register`

Mô tả: Payroll Contribution Register  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Payroll Contribution Register, _rec_name=registered_number

## Số liệu

- Trường: 24 (Xboss 24, chuẩn bị sửa 0)
- Hàm: 31 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 9 (Xboss 9); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 2, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_payroll_contribution_register.py:8 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/hr_payroll_contribution_register.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_hr_payroll:14 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id.currency_id` | - | xb_hr_payroll:17 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id` | - | xb_hr_payroll:19 | - |
| Type | `type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.contribution.type | xb_hr_payroll:21 | - |
| Computation Block | `computation_block` | Selection | Tùy chỉnh Xboss | True | False | month | compute `_compute_computation_block` (lưu) | `day` = Day; `week` = Week; `month` = Month | xb_hr_payroll:26 | - |
| Days in Month | `days_in_months` | Selection | Tùy chỉnh Xboss | True | False | fixed | compute `_compute_days_in_months` (lưu) | `fixed` = Fixed as 28 days; `flexible` = Flexible | xb_hr_payroll:33 | - |
| Computation Method | `computation_method` | Selection | Tùy chỉnh Xboss | True | False | - | compute `_compute_computation_method` (lưu) | `half_up` = Half-up Duration Rounding; `max_unpaid_days` = Unpaid Days Limitation | xb_hr_payroll:38 | - |
| Maximum Unpaid Days | `max_unpaid_days` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_max_unpaid_days` (lưu) | - | xb_hr_payroll:45 | - |
| Registration Number | `registered_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:47 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today() | - | - | xb_hr_payroll:52 | - |
| Date Suspended | `date_suspended` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:57 | - |
| Date Resumed | `date_resumed` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:61 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:65 | - |
| Computation Base | `contribution_base` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:70 | - |
| Employee Contribution Register | `employee_contrib_reg_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `type_id.employee_contrib_reg_id` | hr.contribution.register | xb_hr_payroll:74 | - |
| Employee Contribution Rate | `employee_contrib_rate` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_employee_contrib_rate` (lưu) | - | xb_hr_payroll:79 | - |
| Company Contribution Rate (%) | `company_contrib_rate` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_company_contrib_rate` (lưu) | - | xb_hr_payroll:84 | - |
| Payslip Line Computation Details | `payslips_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslips_count` | - | xb_hr_payroll:90 | - |
| Contribution Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `type_id.employee_contrib_reg_id.partner_id` | res.partner | xb_hr_payroll:92 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | draft | - | `draft` = Draft; `confirmed` = Confirmed; `suspended` = Suspended; `resumed` = Resumed; `done` = Closed; `cancelled` = Cancelled | xb_hr_payroll:96 | - |
| Payroll Contribution History | `payroll_contribution_history_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.payroll.contribution.history | xb_hr_payroll:106 | - |
| Current History Line | `current_history_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_current_history_id` (lưu) | hr.payroll.contribution.history | xb_hr_payroll:110 | - |
| Monthly Max. Contribution by Employee | `max_contribution_employee` | Monetary | Tùy chỉnh Xboss | - | True | - | related `type_id.max_contribution_employee` | - | xb_hr_payroll_administrative_region:9 | - |
| Monthly Max. Contribution by Company | `max_contribution_company` | Monetary | Tùy chỉnh Xboss | - | True | - | related `type_id.max_contribution_company` | - | xb_hr_payroll_administrative_region:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_contrib_rate` | compute | ['type_id'] | xb_hr_payroll |
| `company_id` | related | employee_id.company_id | - |
| `computation_block` | field_default | month | xb_hr_payroll |
| `computation_block` | compute | ['type_id'] | xb_hr_payroll |
| `computation_method` | compute | ['type_id'] | xb_hr_payroll |
| `currency_id` | related | employee_id.company_id.currency_id | - |
| `current_history_id` | compute | ['payroll_contribution_history_ids'] | xb_hr_payroll |
| `date_from` | field_default | fields.Date.today() | xb_hr_payroll |
| `days_in_months` | field_default | fixed | xb_hr_payroll |
| `days_in_months` | compute | ['type_id'] | xb_hr_payroll |
| `employee_contrib_rate` | compute | ['type_id'] | xb_hr_payroll |
| `employee_contrib_reg_id` | related | type_id.employee_contrib_reg_id | - |
| `employee_id` | action_context | active_id | xb_hr_payroll act_hr_payroll_contribution_register |
| `max_contribution_company` | related | type_id.max_contribution_company | - |
| `max_contribution_employee` | related | type_id.max_contribution_employee | - |
| `max_unpaid_days` | compute | ['type_id'] | xb_hr_payroll |
| `partner_id` | related | type_id.employee_contrib_reg_id.partner_id | - |
| `payslips_count` | compute | - | xb_hr_payroll |
| `state` | field_default | draft | xb_hr_payroll |
| `type_id` | action_context | active_id | xb_hr_payroll act_hr_payroll_contribution_reg_all |
| `type_id` | action_context | active_id | xb_hr_payroll act_hr_payroll_contribution_reg_current |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `computation_block` | `_compute_computation_block` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:139 |
| `days_in_months` | `_compute_days_in_months` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:147 |
| `computation_method` | `_compute_computation_method` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:155 |
| `max_unpaid_days` | `_compute_max_unpaid_days` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:163 |
| `employee_contrib_rate` | `_compute_employee_contrib_rate` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:171 |
| `company_contrib_rate` | `_compute_company_contrib_rate` | Có | type_id | xb_hr_payroll/models/hr_payroll_contribution_register.py:179 |
| `payslips_count` | `_compute_payslips_count` | Không | - | xb_hr_payroll/models/hr_payroll_contribution_register.py:480 |
| `current_history_id` | `_compute_current_history_id` | Có | payroll_contribution_history_ids | xb_hr_payroll/models/hr_payroll_contribution_register.py:187 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_registered_number_duplicates` | employee_id, type_id, registered_number | There is another registration with the same employee and same registration number of %s. Please use that existing one instead of creating new one, or enter another registration number. | xb_hr_payroll/models/hr_payroll_contribution_register.py:114 |
| `constrains_registration` | employee_id, type_id, date_from | The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please re-input Date From of this registration; The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please re-input Date To of this registration; The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please close/delete that registration before creating a new o | xb_hr_payroll/models/hr_payroll_contribution_register.py:487 |
| `_unlink_if_draft_state` | - | You may not be able to delete the payroll contribution register '%s' while its state is not Draft. | xb_hr_payroll/models/hr_payroll_contribution_register.py:526 |
| `_check_contribution_amount` | contribution_base, max_contribution_employee, max_contribution_company | Amount %s is greater than the Max. Contribution Base which is %s Please enter an amount less than or equal to this.; Amount %s is less than the Min. Contribution Base which is %s Please enter an amount greater than or equal to this.; Amount %s is greater than the Max. Contribution by Employee which is %s Please enter an amount less than or equal to this.; Amount %s is greater than the Max. Contribution by Company which is %s Please enter an amount less than or equal to this. | xb_hr_payroll_administrative_region/models/hr_payroll_contribution_register.py:15 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Reset to draft | `action_draft` | object | state != 'cancelled' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Confirm | `action_confirm` | object | state != 'draft' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Change Computation Base | `action_change_base` | object | state not in ['confirmed', 'resumed'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Change Rates | `action_change_rates` | object | state not in ['confirmed', 'resumed'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Suspend | `action_suspend` | object | state not in ['confirmed', 'resumed'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Resume | `action_resume` | object | state not in ['done', 'suspended'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Close | `action_done` | object | state not in ['confirmed', 'suspended', 'resumed'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Cancel | `action_cancel` | object | state not in ['done', 'confirmed', 'confirmed', 'resumed'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| - | `action_view_payslips` | object | - | - | - | xb_hr_payroll |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_history_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:216 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:33 | Có | 0/2 | max_contribution_company, max_contribution_employee | - | - | - | - | - |

### `_check_contribution_amount`
Decorator: `api.constrains('contribution_base', 'max_contribution_employee', 'max_contribution_company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:15 | Không | - | - | - | - | - | Amount %s is greater than the Max. Contribution Base which is %s Please enter an amount less than or equal to this.; Amount %s is less than the Min. Contribution Base which is %s Please enter an amoun | - |

### `_check_registered_number_duplicates`
Decorator: `api.constrains('employee_id', 'type_id', 'registered_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:114 | Không | - | - | - | - | - | There is another registration with the same employee and same registration number of %s. Please use that existing one instead of creating new one, or enter another registration number. | - |

### `_compute_company_contrib_rate`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:179 | Không | - | company_contrib_rate | - | - | - | - | - |

### `_compute_computation_block`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:139 | Không | - | computation_block | - | - | - | - | - |

### `_compute_computation_method`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:155 | Không | - | computation_method | - | - | - | - | - |

### `_compute_current_history_id`
Decorator: `api.depends('payroll_contribution_history_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:187 | Không | - | current_history_id | - | - | - | - | - |

### `_compute_days_in_months`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:147 | Không | - | days_in_months | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('type_id', 'registered_number', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:128 | Không | - | - | - | - | - | - | - |

### `_compute_employee_contrib_rate`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:171 | Không | - | employee_contrib_rate | - | - | - | - | - |

### `_compute_max_unpaid_days`
Decorator: `api.depends('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:163 | Không | - | max_unpaid_days | - | - | - | - | - |

### `_compute_payslips_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:480 | Không | - | payslips_count | - | - | - | - | - |

### `_create_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:228 | Không | - | - | tạo ? | - | - | - | gọi _prepare_history_data |

### `_ensure_not_modify_past_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:243 | Không | - | - | - | - | - | The date `%s` is not valid for the `%s` for %s. You may have two options as below: * Specifying a date that is later than or equal to `%s`; * Excluding the above mentioned register from modification i | - |

### `_link_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:257 | Không | - | payroll_contribution_type_ids | - | - | - | - | - |

### `_prepare_date_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:357 | Không | - | - | - | - | - | - | - |

### `_unlink_if_draft_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:526 | Không | - | - | - | - | - | You may not be able to delete the payroll contribution register '%s' while its state is not Draft. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:200 | Không | - | date_resumed, date_suspended, date_to, state | - | - | - | You may not be able to cancel the Payroll Contribution Register '%s' while its state is neither Confirmed nor Suspended nor Resumed nor Done.; You cannot set cancel a payroll contribution register whi | - |

### `action_change_base`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:278 | Không | - | contribution_base, current_history_id, date_to | - | - | - | Please specify the date on which the Computation Base is changed | gọi _create_history,_ensure_not_modify_past_history,_prepare_date_to |

### `action_change_rates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:309 | Không | - | date_to | - | - | - | Please specify the date on which the Payroll Contribution Rate change happened! | gọi _create_history,_ensure_not_modify_past_history,_prepare_date_to |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:348 | Không | - | current_history_id, state | - | - | - | - | gọi _create_history,_link_contracts |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:421 | Không | - | current_history_id, date_to, state | - | - | - | You cannot mark the contribution register '%s' as Closed while its state is neither Suspended nor Confirmed nor Resumed.; The Closed Date (%s) must NOT be earlier than the Date From (%s); The Closed D | gọi _create_history,_ensure_not_modify_past_history,_prepare_date_to |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:194 | Không | - | state | - | - | - | You cannot set an payroll contribution register back to draft state while its state is not Cancelled! | - |

### `action_resume`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:386 | Không | - | company_contrib_rate, contribution_base, date_to, employee_contrib_rate | - | - | - | You cannot resume the contribution register '%s' while its state is neither Suspended nor Done.; The Date Resumed (%s) must NOT be earlier than the Date Suspended (%s); Date Resumed is required! | gọi _create_history,_ensure_not_modify_past_history,_prepare_date_to |

### `action_suspend`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:365 | Không | - | current_history_id, date_to, state | - | - | - | You cannot suspend the contribution register '%s' while its state is neither Confirmed nor Resumed nor Done.; The Date Suspended (%s) must NOT be earlier than the Date From (%s) | gọi _create_history,_ensure_not_modify_past_history,_prepare_date_to |

### `action_view_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:512 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `constrains_registration`
Decorator: `api.constrains('employee_id', 'type_id', 'date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:487 | Không | - | - | - | - | - | The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please re-input Date From of this registration; The employee  | - |

### `get_employee_payslip_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:476 | Không | - | - | - | - | - | - | - |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:463 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:532 | Có | 1/0 | - | - | - | - | - | - |

### `valid_for_sal_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payroll_contribution_register.py:456 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_hr_payroll_contribution_register | HR Payroll Contribution Register | tree,form,pivot,graph | - | {'search_default_employee_id':[active_id],'default_employee_id': 			active_id} | xb_hr_payroll |
| xb_hr_payroll_contribution_register_action | Payroll Contribution Register | tree,form,pivot,graph | - | {'create': False} | xb_hr_payroll |
| act_hr_payroll_contribution_reg_all | Total Payroll Contribution Registers | tree,form | - | {'search_default_type_id': [active_id], 				'default_type_id': active_id, 'search_default_confirmed_resumed':1, 				'search_default_done':1, 'search_default_suspended':1} | xb_hr_payroll |
| act_hr_payroll_contribution_reg_current | Current Payroll Contribution Registers | tree,form | - | {'search_default_type_id': [active_id], 				'default_type_id': active_id, 'search_default_confirmed_resumed':1} | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_menu_payroll_contribution_register | Payroll Contribution Register | xb_hr_payroll.menu_hr_payroll_employees_root | xb_hr_payroll.group_hr_payroll_user | xb_hr_payroll |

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
| hr_payroll_contribution_register_comp_rule | HR Payroll Contribution Register multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_payroll |
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |
| `xb_hr_payroll.group_hr_payroll_manager` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_payroll.group_hr_payroll_manager` | Administrator | xb_hr_payroll.group_hr_payroll_user, hr_contract.group_hr_contract_manager |
| `xb_hr_payroll_administrative_region.xb_hr_payroll.group_hr_payroll_manager` | - | xb_administrative_region.group_administrative_region_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_payroll/models/hr_payroll_contribution_register.py:463 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_hr_payroll/models/hr_payroll_contribution_register.py:463 name_search | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payroll_contribution_register.py:512 action_view_payslips | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payroll_contribution_register.py:74 | Trường employee_contrib_reg_id không có trên view nào đã quét |
