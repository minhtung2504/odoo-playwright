# Hồ sơ kỹ thuật: `hr.leave.allocation`

Mô tả: Time Off Allocation  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Time Off Allocation, _order=create_date desc

## Số liệu

- Trường: 47 (Xboss 9, chuẩn bị sửa 6)
- Hàm: 56 (ghi đè hàm chuẩn 6, ghi đè không gọi super 0)
- Nút: 7 (Xboss 1); báo cáo 1; cron 1; record rule 9
- Phát hiện: {'Cao': 11, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 8}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_holidays | Chuẩn Odoo | define | models/hr_leave_allocation.py:22 |
| hr_holidays | Chuẩn Odoo | extend | populate/hr_leave_allocation.py:8 |
| xb_hr_holidays | Tùy chỉnh Xboss | extend | models/hr_leave_allocation.py:21 |
| xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | extend | models/hr_leave_allocation.py:14 |
| cc1_hr_leave_accrual_plan | Tùy chỉnh Xboss | extend | models/hr_leave_allocation.py:37 |
| cc1_hr_leave_allocation | Tùy chỉnh Xboss | extend | models/hr_leave_allocation.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_description` | - | hr_holidays:42 | - |
| Description with validity | `name_validity` | Char | Chuẩn Odoo | - | - | - | compute `_compute_description_validity` | - | hr_holidays:48 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_holidays:49 | - |
| Allocation Description | `private_name` | Char | Chuẩn bị ghi đè | - | - | ***** | - | - | hr_holidays:50 | xb_hr_leave_accrual_plan |
| Status | `state` | Selection | Chuẩn bị ghi đè | - | True | confirm | - | `confirm` = To Approve; `refuse` = Refused; `validate` = Approved | hr_holidays:51 | xb_hr_leave_accrual_plan |
| Start Date | `date_from` | Date | Chuẩn bị ghi đè | True | - | fields.Date.context_today | - | - | hr_holidays:60 | xb_hr_holidays |
| End Date | `date_to` | Date | Chuẩn bị ghi đè | - | - | - | - | - | hr_holidays:62 | xb_hr_holidays |
| Time Off Type | `holiday_status_id` | Many2one | Chuẩn Odoo | True | False | _default_holiday_status_id | compute `_compute_holiday_status_id` (lưu) | hr.leave.type | hr_holidays:63 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_employee_ids` (lưu) | hr.employee | hr_holidays:67 | - |
| - | `employee_company_id` | Many2one | Chuẩn Odoo | - | True | - | related `employee_id.company_id` | - | hr_holidays:69 | - |
| Active Employee | `active_employee` | Boolean | Chuẩn Odoo | - | True | - | related `employee_id.active` | - | hr_holidays:70 | - |
| Manager | `manager_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_manager_id` (lưu) | hr.employee | hr_holidays:71 | - |
| Reasons | `notes` | Text | Chuẩn Odoo | - | False | - | - | - | hr_holidays:72 | - |
| Number of Days | `number_of_days` | Float | Chuẩn Odoo | - | False | 1 | compute `_compute_from_holiday_status_id` (lưu) | - | hr_holidays:74 | - |
| Duration (days) | `number_of_days_display` | Float | Chuẩn Odoo | - | - | - | compute `_compute_number_of_days_display` | - | hr_holidays:77 | - |
| Duration (hours) | `number_of_hours_display` | Float | Chuẩn Odoo | - | - | - | compute `_compute_number_of_hours_display` | - | hr_holidays:80 | - |
| Allocated (Days/Hours) | `duration_display` | Char | Chuẩn Odoo | - | - | - | compute `_compute_duration_display` | - | hr_holidays:83 | - |
| Parent | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.leave.allocation | hr_holidays:86 | - |
| Linked Requests | `linked_request_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.leave.allocation | hr_holidays:87 | - |
| First Approval | `approver_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee | hr_holidays:88 | - |
| Validation Type | `validation_type` | Selection | Chuẩn Odoo | - | True | - | related `holiday_status_id.allocation_validation_type` | - | hr_holidays:91 | - |
| Can Approve | `can_approve` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_approve` | - | hr_holidays:92 | - |
| - | `type_request_unit` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_type_request_unit` | `hour` = Hours; `half_day` = Half Day; `day` = Day | hr_holidays:93 | - |
| Allocation Mode | `holiday_type` | Selection | Chuẩn bị ghi đè | True | False | employee | - | `employee` = By Employee; `company` = By Company; `department` = By Department; `category` = By Time Off Group | hr_holidays:99 | xb_hr_leave_accrual_plan |
| Employees | `employee_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_from_holiday_type` (lưu) | hr.employee | hr_holidays:109 | - |
| - | `multi_employee` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_from_employee_ids` (lưu) | - | hr_holidays:111 | - |
| Company Mode | `mode_company_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_holiday_type` (lưu) | res.company | hr_holidays:114 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_department_id` (lưu) | hr.department | hr_holidays:116 | - |
| Time Off Group | `category_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_from_holiday_type` (lưu) | hr.employee.category | hr_holidays:119 | xb_hr_leave_accrual_plan |
| Date of the last accrual allocation | `lastcall` | Date | Chuẩn Odoo | - | True | - | - | - | hr_holidays:122 | - |
| Date of the next accrual allocation | `nextcall` | Date | Chuẩn Odoo | - | True | False | - | - | hr_holidays:123 | - |
| - | `already_accrued` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_holidays:124 | - |
| Allocation Type | `allocation_type` | Selection | Chuẩn Odoo | True | True | regular | - | `regular` = Regular Allocation; `accrual` = Accrual Allocation | hr_holidays:125 | - |
| - | `is_officer` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_officer` | - | hr_holidays:129 | - |
| - | `accrual_plan_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_holiday_status_id` (lưu) | hr.leave.accrual.plan | hr_holidays:130 | - |
| - | `max_leaves` | Float | Chuẩn Odoo | - | - | - | compute `_compute_leaves` | - | hr_holidays:133 | - |
| Time off Taken | `leaves_taken` | Float | Chuẩn Odoo | - | - | - | compute `_compute_leaves` | - | hr_holidays:134 | - |
| Accrual Plan Available | `has_accrual_plan` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_accrual_plan` | - | hr_holidays:135 | - |
| Accrual Date Start | `accrual_date_start` | Date | Tùy chỉnh Xboss | - | - | fields.Date.context_today | - | - | xb_hr_holidays:29 | - |
| Accrual Date End | `accrual_date_end` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:32 | - |
| Passed Probation | `passed_probation` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_leave_accrual_plan:26 | - |
| Actual Lastcall | `actual_lastcall` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_leave_accrual_plan:36 | - |
| Last Executed Carryover Date | `last_executed_carryover_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_leave_accrual_plan:37 | - |
| Expiring Carryover Days | `expiring_carryover_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_leave_accrual_plan:38 | - |
| Carried over days expiration date | `carried_over_days_expiration_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_leave_accrual_plan:39 | - |
| Yearly Accrued Amount | `yearly_accrued_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_leave_accrual_plan:40 | - |
| Allocation Code | `allocation_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_leave_allocation:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `accrual_date_start` | field_default | fields.Date.context_today | xb_hr_holidays |
| `accrual_plan_id` | compute | ['holiday_status_id', 'allocation_type', 'number_of_hours_display', 'number_of_days_display', 'date_to'] | hr_holidays |
| `active` | field_default | True | hr_holidays |
| `active_employee` | related | employee_id.active | - |
| `allocation_type` | field_default | regular | hr_holidays |
| `allocation_type` | action_context | 'accrual' | xb_hr_leave_accrual_plan accrual_packages_allocation_act_window |
| `already_accrued` | onchange | ['date_from', 'accrual_plan_id', 'date_to', 'employee_id'] | xb_hr_leave_accrual_plan _onchange_date_from |
| `can_approve` | compute | ['state', 'employee_id', 'department_id'] | hr_holidays |
| `carried_over_days_expiration_date` | onchange | ['date_from', 'accrual_plan_id', 'date_to', 'employee_id'] | xb_hr_leave_accrual_plan _onchange_date_from |
| `category_id` | compute | ['holiday_type'] | hr_holidays |
| `date_from` | field_default | fields.Date.context_today | xb_hr_holidays |
| `department_id` | create_override | - | hr_holidays |
| `department_id` | compute | ['holiday_type', 'employee_id'] | hr_holidays |
| `duration_display` | compute | ['number_of_hours_display', 'number_of_days_display'] | hr_holidays |
| `employee_company_id` | related | employee_id.company_id | - |
| `employee_id` | create_override | - | hr_holidays |
| `employee_id` | compute | ['employee_ids', 'allocation_type', 'accrual_plan_id', 'employee_ids'] | xb_hr_leave_accrual_plan |
| `employee_ids` | compute | ['holiday_type'] | hr_holidays |
| `expiring_carryover_days` | onchange | ['date_from', 'accrual_plan_id', 'date_to', 'employee_id'] | xb_hr_leave_accrual_plan _onchange_date_from |
| `has_accrual_plan` | compute | ['accrual_plan_id'] | hr_holidays |
| `holiday_status_id` | field_default | _default_holiday_status_id | hr_holidays |
| `holiday_status_id` | compute | ['accrual_plan_id'] | hr_holidays |
| `holiday_type` | field_default | employee | xb_hr_leave_accrual_plan |
| `holiday_type` | action_context | 'category' | xb_hr_leave_accrual_plan accrual_packages_allocation_act_window |
| `holiday_type` | onchange | ['allocation_type'] | xb_hr_leave_accrual_plan _onchange_allocation_type |
| `is_officer` | compute | ['uid', 'allocation_type'] | hr_holidays |
| `leaves_taken` | compute | ['employee_id', 'holiday_status_id'] | hr_holidays |
| `manager_id` | compute | ['employee_id'] | hr_holidays |
| `max_leaves` | compute | ['employee_id', 'holiday_status_id'] | hr_holidays |
| `mode_company_id` | compute | ['holiday_type'] | hr_holidays |
| `multi_employee` | compute | ['employee_ids', 'allocation_type', 'accrual_plan_id', 'employee_ids'] | xb_hr_leave_accrual_plan |
| `name` | compute | ['uid', 'holiday_status_id'] | hr_holidays |
| `name_validity` | compute | ['name', 'date_from', 'date_to'] | hr_holidays |
| `nextcall` | field_default | - | hr_holidays |
| `number_of_days` | field_default | 1 | hr_holidays |
| `number_of_days` | compute | ['holiday_status_id', 'allocation_type', 'number_of_hours_display', 'number_of_days_display', 'date_to'] | hr_holidays |
| `number_of_days_display` | compute | ['number_of_days'] | hr_holidays |
| `number_of_hours_display` | compute | ['number_of_days', 'holiday_status_id', 'employee_id', 'holiday_type'] | hr_holidays |
| `passed_probation` | field_default | - | xb_hr_leave_accrual_plan |
| `private_name` | field_default | ***** | xb_hr_leave_accrual_plan |
| `state` | field_default | confirm | xb_hr_leave_accrual_plan |
| `type_request_unit` | compute | ['allocation_type', 'holiday_status_id', 'accrual_plan_id'] | hr_holidays |
| `validation_type` | related | holiday_status_id.allocation_validation_type | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_allocation_type` | allocation_type | holiday_type | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:43 |
| `_onchange_date_from` | date_from, accrual_plan_id, date_to, employee_id | already_accrued, carried_over_days_expiration_date, expiring_carryover_days | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:138 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_description` | Không | uid, holiday_status_id | hr_holidays/models/hr_leave_allocation.py:162 |
| `name_validity` | `_compute_description_validity` | Không | name, date_from, date_to | hr_holidays/models/hr_leave_allocation.py:208 |
| `holiday_status_id` | `_compute_holiday_status_id` | Có | accrual_plan_id | hr_holidays/models/hr_leave_allocation.py:314 |
| `employee_id` | `_compute_from_employee_ids` | Có | employee_ids, allocation_type, accrual_plan_id, employee_ids | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:51 |
| `manager_id` | `_compute_manager_id` | Có | employee_id | hr_holidays/models/hr_leave_allocation.py:309 |
| `number_of_days` | `_compute_from_holiday_status_id` | Có | holiday_status_id, allocation_type, number_of_hours_display, number_of_days_display, date_to | hr_holidays/models/hr_leave_allocation.py:326 |
| `number_of_days_display` | `_compute_number_of_days_display` | Không | number_of_days | hr_holidays/models/hr_leave_allocation.py:226 |
| `number_of_hours_display` | `_compute_number_of_hours_display` | Không | number_of_days, holiday_status_id, employee_id, holiday_type | hr_holidays/models/hr_leave_allocation.py:231 |
| `duration_display` | `_compute_duration_display` | Không | number_of_hours_display, number_of_days_display | hr_holidays/models/hr_leave_allocation.py:240 |
| `can_approve` | `_compute_can_approve` | Không | state, employee_id, department_id | hr_holidays/models/hr_leave_allocation.py:249 |
| `type_request_unit` | `_compute_type_request_unit` | Không | allocation_type, holiday_status_id, accrual_plan_id | hr_holidays/models/hr_leave_allocation.py:359 |
| `employee_ids` | `_compute_from_holiday_type` | Có | holiday_type | hr_holidays/models/hr_leave_allocation.py:274 |
| `multi_employee` | `_compute_from_employee_ids` | Có | employee_ids, allocation_type, accrual_plan_id, employee_ids | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:51 |
| `mode_company_id` | `_compute_from_holiday_type` | Có | holiday_type | hr_holidays/models/hr_leave_allocation.py:274 |
| `department_id` | `_compute_department_id` | Có | holiday_type, employee_id | hr_holidays/models/hr_leave_allocation.py:298 |
| `category_id` | `_compute_from_holiday_type` | Có | holiday_type | hr_holidays/models/hr_leave_allocation.py:274 |
| `is_officer` | `_compute_is_officer` | Không | uid, allocation_type | hr_holidays/models/hr_leave_allocation.py:156 |
| `accrual_plan_id` | `_compute_from_holiday_status_id` | Có | holiday_status_id, allocation_type, number_of_hours_display, number_of_days_display, date_to | hr_holidays/models/hr_leave_allocation.py:326 |
| `max_leaves` | `_compute_leaves` | Không | employee_id, holiday_status_id | hr_holidays/models/hr_leave_allocation.py:217 |
| `leaves_taken` | `_compute_leaves` | Không | employee_id, holiday_status_id | hr_holidays/models/hr_leave_allocation.py:217 |
| `has_accrual_plan` | `_compute_has_accrual_plan` | Không | accrual_plan_id | hr_holidays/models/hr_leave_allocation.py:204 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_date_from_date_to` | date_from, date_to | The Start Date of the Validity Period must be anterior to the End Date. | hr_holidays/models/hr_leave_allocation.py:148 |
| `_unlink_if_correct_states` | - | You cannot delete an allocation request which is in %s state. | hr_holidays/models/hr_leave_allocation.py:804 |
| `_unlink_if_no_leaves` | - | You cannot delete an allocation request which has some validated leaves. | hr_holidays/models/hr_leave_allocation.py:810 |
| `_check_accrual_date_start_stop` | accrual_date_start, accrual_date_end | Accrual Date Start must be smaller than Accrual Date End | xb_hr_holidays/models/hr_leave_allocation.py:87 |
| `_check_date_from_to` | date_from, date_to | Start Date must be smaller than End Date | xb_hr_holidays/models/hr_leave_allocation.py:93 |
| SQL `type_value` | CHECK( (holiday_type='employee' AND (employee_id IS NOT NULL OR multi_employee IS TRUE)) or (holiday_type='category' AND category_id IS NOT NULL) or (holiday_type='department' AND department_id IS NOT | The employee, department, company or employee category of this request is missing. Please make sure that your user login is linked to an employee. | hr_holidays/models/hr_leave_allocation.py:22 |
| SQL `duration_check` | CHECK( ( number_of_days > 0 AND allocation_type='regular') or (allocation_type != 'regular')) | The duration must be greater than 0. | hr_holidays/models/hr_leave_allocation.py:22 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Validate | `action_validate` | object | state == 'validate' | - | - | hr_holidays |
| Refuse | `action_refuse` | object | not can_approve or state not in ('confirm', 'validate') | - | - | hr_holidays |
| Validate | `action_validate` | object | state != 'confirm' | hr_holidays.group_hr_holidays_user | - | hr_holidays |
| Refuse | `action_refuse` | object | state != 'confirm' | hr_holidays.group_hr_holidays_user | - | hr_holidays |
| - | `action_validate` | object | - | - | - | hr_holidays |
| - | `action_refuse` | object | - | - | - | hr_holidays |
| - | `action_refuse` | object | - | - | - | xb_hr_leave_accrual_plan |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_holiday_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:821 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave_allocation.py:35 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:57 | Có | 0/2 | date_from, number_of_days | - | - | - | - | ghi đè chuẩn |

### `_update_accrual`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:611 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave_allocation.py:64 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:101 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_from_employee_ids`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:260 | Không | - | employee_id, multi_employee | - | - | - | - | - |
| 2 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:51 | Có | 0/1 | employee_id | - | - | - | - | ghi đè chuẩn |

### `_onchange_allocation_type`
Decorator: `api.onchange('allocation_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:927 | Không | - | number_of_days | - | - | - | - | - |
| 2 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:43 | Có | 0/2 | holiday_type | - | - | - | - | ghi đè chuẩn |

### `_onchange_date_from`
Decorator: `api.onchange('date_from', 'accrual_plan_id', 'date_to', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:939 | Không | - | already_accrued, lastcall, nextcall, number_of_days, number_of_days_display, number_of_hours_display | - | - | - | - | gọi _process_accrual_plans |
| 2 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:138 | Có | 4/0 | already_accrued, carried_over_days_expiration_date, expiring_carryover_days | - | - | - | - | ghi đè chuẩn |

### `_process_accrual_plan_level`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:444 | Không | - | - | - | - | 1 | - | gọi _get_accrual_plan_level_work_entry_prorata |
| 2 | cc1_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:96 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_allocation_factor_from_work_entry_log |

### `_action_validate_create_childs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:851 | Không | - | already_accrued, lastcall, nextcall, number_of_days | tạo hr.leave.allocation | - | - | - | - |

### `_add_days_to_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:380 | Không | - | number_of_days | - | - | - | - | gọi _process_accrual_plan_level |

### `_add_lastcalls`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:691 | Không | - | lastcall, nextcall | - | - | - | - | - |

### `_check_accrual_date_start_stop`
Decorator: `api.constrains('accrual_date_start', 'accrual_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave_allocation.py:87 | Không | - | - | - | - | - | Accrual Date Start must be smaller than Accrual Date End | - |

### `_check_approval_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:902 | Không | - | - | - | - | 1 | Only a time off Officer/Responsible or Manager can approve or refuse time off requests.; Only a time off Manager can approve its own requests. | - |

### `_check_date_from_date_to`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:148 | Không | - | - | - | - | - | The Start Date of the Validity Period must be anterior to the End Date. | - |

### `_check_date_from_to`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave_allocation.py:93 | Không | - | - | - | - | - | Start Date must be smaller than End Date | - |

### `_compute_can_approve`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:249 | Không | - | can_approve | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('holiday_type', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:298 | Không | - | department_id | - | - | - | - | - |

### `_compute_description`
Decorator: `api.depends_context('uid')`, `api.depends('holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:162 | Không | - | name | - | - | 2 | - | - |

### `_compute_description_validity`
Decorator: `api.depends('name', 'date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:208 | Không | - | name_validity | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('holiday_type', 'mode_company_id', 'department_id', 'category_id', 'employee_id', 'holiday_status_id', 'type_request_unit', 'number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:666 | Không | - | - | - | - | 4 | - | - |

### `_compute_duration_display`
Decorator: `api.depends('number_of_hours_display', 'number_of_days_display')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:240 | Không | - | duration_display | - | - | - | - | - |

### `_compute_from_holiday_status_id`
Decorator: `api.depends('holiday_status_id', 'allocation_type', 'number_of_hours_display', 'number_of_days_display', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:326 | Không | - | accrual_plan_id, number_of_days | - | - | 1 | - | - |

### `_compute_from_holiday_type`
Decorator: `api.depends('holiday_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:274 | Không | - | category_id, employee_ids, mode_company_id | - | - | - | - | - |

### `_compute_has_accrual_plan`
Decorator: `api.depends('accrual_plan_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:204 | Không | - | has_accrual_plan | - | - | 1 | - | - |

### `_compute_holiday_status_id`
Decorator: `api.depends('accrual_plan_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:314 | Không | - | holiday_status_id | - | - | - | - | gọi _default_holiday_status_id |

### `_compute_is_officer`
Decorator: `api.depends_context('uid')`, `api.depends('allocation_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:156 | Không | - | is_officer | - | - | - | - | - |

### `_compute_leaves`
Decorator: `api.depends('employee_id', 'holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:217 | Không | - | leaves_taken, max_leaves | - | - | - | - | - |

### `_compute_manager_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:309 | Không | - | manager_id | - | - | - | - | - |

### `_compute_number_of_days_display`
Decorator: `api.depends('number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:226 | Không | - | number_of_days_display | - | - | - | - | - |

### `_compute_number_of_hours_display`
Decorator: `api.depends('number_of_days', 'holiday_status_id', 'employee_id', 'holiday_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:231 | Không | - | number_of_hours_display | - | - | 1 | - | - |

### `_compute_type_request_unit`
Decorator: `api.depends('allocation_type', 'holiday_status_id', 'accrual_plan_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:359 | Không | - | type_request_unit | - | - | - | - | - |

### `_default_holiday_status_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:30 | Không | - | - | - | - | - | - | - |

### `_domain_holiday_status_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:37 | Không | - | - | - | - | - | - | - |

### `_generate_missing_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:83 | Không | - | - | tạo ? | - | - | - | gọi create |

### `_get_accrual_plan_level_work_entry_prorata`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:419 | Không | - | - | - | - | 1 | - | - |

### `_get_allocation_factor_from_work_entry_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_leave_allocation.py:40 | Không | - | - | - | - | - | - | - |

### `_get_carryover_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:363 | Không | - | - | - | - | - | - | - |

### `_get_current_accrual_plan_level_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:389 | Không | - | - | - | - | - | - | - |

### `_get_future_leaves_on`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:624 | Không | - | - | - | - | 1 | - | - |

### `_get_mail_redirect_suggested_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:814 | Không | - | - | - | - | - | - | - |

### `_get_request_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:349 | Không | - | - | - | - | 1 | - | - |

### `_get_responsible_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:958 | Không | - | - | - | - | - | - | - |

### `_inverse_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:187 | Không | - | - | - | - | 1 | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:1012 | Có | 0/9 | - | - | - | - | - | ref hr_holidays.group_hr_holidays_user |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | populate/hr_leave_allocation.py:13 | Không | - | - | - | - | - | - | - |

### `_process_accrual_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:464 | Không | - | already_accrued, lastcall, nextcall, number_of_days | - | - | 4 | - | _message_log |

### `_search_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:193 | Không | - | - | - | - | 1 | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:1006 | Có | 1/0 | - | - | - | - | - | ref hr_holidays.mt_leave_allocation |

### `_unlink_if_correct_states`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:804 | Không | - | - | - | - | - | You cannot delete an allocation request which is in %s state. | - |

### `_unlink_if_no_leaves`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:810 | Không | - | - | - | - | - | You cannot delete an allocation request which has some validated leaves. | - |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:889 | Không | - | approver_id, state | - | - | - | Allocation request must be confirmed or validated in order to refuse it. | gọi activity_update,write |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:840 | Không | - | approver_id, state | - | - | - | - | - |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:967 | Không | - | - | tạo mail.activity | - | 1 | - | ref hr_holidays.mail_act_leave_allocation_approval; activity_feedback,activity_unlink |

### `add_follower`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:713 | Không | - | - | - | - | - | - | gọi message_subscribe |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:719 | Có | 1/3 | department_id, employee_id | tạo ? | - | - | Incorrect state for new allocation | - |

### `message_subscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:1045 | Có | 0/1 | - | - | - | 1 | - | - |

### `onchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:652 | Có | 1/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave_allocation.py:745 | Có | 4/4 | - | - | - | - | You cannot archive an allocation which is in confirm or validate state.; You cannot reduce the duration below the duration of leaves already taken by the employee. | gọi _add_lastcalls,_check_approval_update,add_follower |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:568 | `HolidaysAllocation` | `_get_current_accrual_plan_level_id` | `_get_current_accrual_plan_level_id` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:569 | `HolidaysAllocation` | `_add_lastcalls` | `_add_lastcalls` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:570 | `HolidaysAllocation` | `_process_accrual_plans` | `_process_accrual_plans` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:571 | `HolidaysAllocation` | `action_refuse` | `action_refuse` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:572 | `HolidaysAllocation` | `_compute_display_name` | `_compute_display_name` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:573 | `HolidaysAllocation` | `_add_days_to_allocation` | `_add_days_to_allocation` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:574 | `HolidaysAllocation` | `_get_future_leaves_on` | `_get_future_leaves_on` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:575 | `HolidaysAllocation` | `_compute_leaves` | `_compute_leaves` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:576 | `HolidaysAllocation` | `_get_carryover_date` | `_get_carryover_date` | hr.leave.allocation |
| xb_hr_leave_accrual_plan | models/hr_leave_allocation.py:577 | `HolidaysAllocation` | `create` | `create` | hr.leave.allocation |
| cc1_hr_leave_accrual_plan | models/hr_leave_allocation.py:33 | `HolidaysAllocation` | `_process_accrual_plan_level` | `_process_accrual_plan_level` | hr.leave.allocation |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_leave_allocation_action_my | My Allocations | tree,kanban,form,activity | [('employee_id.user_id', '=', uid)] | {'search_default_year': 1 , 'is_employee_allocation': True} | hr_holidays |
| hr_leave_allocation_action_all | All Allocations | tree,kanban,form,activity | [] | {} | hr_holidays |
| hr_leave_allocation_action_approve_department | Allocations | tree,form,kanban,activity | [] | {'search_default_my_team': 1,'search_default_approve': 2, 'search_default_active_employee': 3} | hr_holidays |
| accrual_packages_allocation_act_window | Time Off Packages | tree,form,kanban,activity | [('allocation_type', '=', 'accrual'), ('holiday_type', '=', 'category')] | {'search_default_approve': 2, 'default_allocation_type': 'accrual', 'default_holiday_type': 'category'} | xb_hr_leave_accrual_plan |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_open_allocation | My Allocations | menu_hr_holidays_my_leaves | - | hr_holidays |
| hr_holidays_menu_manager_approve_allocations | Allocations | menu_hr_holidays_management | hr_holidays.group_hr_holidays_user | hr_holidays |
| menu_accrual_packages_allocation | Time Off Packages | hr_holidays.menu_hr_holidays_configuration | - | xb_hr_leave_accrual_plan |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_holidayssummary | Time Off Summary | qweb-pdf | hr_holidays.report_holidayssummary | hr_holidays.paperformat_hrsummary | hr_holidays |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| hr_leave_allocation_cron_accrual | Accrual Time Off: Updates the number of time off | 1 days | - | model._update_accrual() | hr_holidays |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| ir_actions_server_approve_allocations | Approve Allocations | code | hr_holidays.model_hr_leave_allocation | hr_holidays |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_leave_allocation_rule_multicompany | Time Off: multi company global rule | [             '\|',                 '&',                     ('employee_id', '=', False),                     '\|',                         ('employee_ids', '=', False),                         ('empl | - | - | hr_holidays |
| hr_leave_allocation_rule_employee | Allocations: employee: read own | [             '\|',                 ('employee_id.leave_manager_id', '=', user.id),                 ('employee_id.user_id', '=', user.id),         ] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_allocation_rule_employee_update | Allocations: base.group_user create/write | [             ('holiday_status_id.requires_allocation', '=', 'yes'),             ('holiday_status_id.employee_requests', '=', 'yes'),             ('holiday_type', '=', 'employee'),             '\|',   | ['base.group_user'] | {'read': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_allocation_rule_officer_read | Allocations: see all time off: read all | [(1, '=', 1)] | ['hr_holidays.group_hr_holidays_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leav_allocation_rule_employee_unlink | Allocations base.group_user unlink | [('employee_id.user_id', '=', user.id), ('state', '=', 'draft')] | ['base.group_user'] | {'read': 'False', 'write': 'False', 'create': 'False'} | hr_holidays |
| hr_leave_allocation_rule_officer_update | Allocations: holiday user: create/write | [             ('holiday_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', '!=', 'validate'),      | ['hr_holidays.group_hr_holidays_user'] | - | hr_holidays |
| hr_leave_allocation_rule_manager | Allocations: administrator: no limit | [(1, '=', 1)] | ['group_hr_holidays_manager'] | - | hr_holidays |
| hr_leave_allocation_rule_employee_manager | Allocations: employee: manager read | [('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_holidays |
| hr_leave_allocation_rule_follower | Allocations: follower read | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_holidays |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_holidays.group_hr_holidays_manager` | RWCD | hr_holidays |
| `hr_holidays.group_hr_holidays_user` | RWCD | hr_holidays |
| `base.group_user` | RWCD | hr_holidays |
| `base.group_user` | R--- | cc1_hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_holidays.group_hr_holidays_user` | Officer: Manage all requests | hr_holidays.group_hr_holidays_responsible |
| `hr_holidays.group_hr_holidays_manager` | Administrator | hr_holidays.group_hr_holidays_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:568 | Gán thay hàm HolidaysAllocation._get_current_accrual_plan_level_id = _get_current_accrual_plan_level_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:569 | Gán thay hàm HolidaysAllocation._add_lastcalls = _add_lastcalls: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:570 | Gán thay hàm HolidaysAllocation._process_accrual_plans = _process_accrual_plans: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:571 | Gán thay hàm HolidaysAllocation.action_refuse = action_refuse: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:572 | Gán thay hàm HolidaysAllocation._compute_display_name = _compute_display_name: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:573 | Gán thay hàm HolidaysAllocation._add_days_to_allocation = _add_days_to_allocation: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:574 | Gán thay hàm HolidaysAllocation._get_future_leaves_on = _get_future_leaves_on: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:575 | Gán thay hàm HolidaysAllocation._compute_leaves = _compute_leaves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:576 | Gán thay hàm HolidaysAllocation._get_carryover_date = _get_carryover_date: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:577 | Gán thay hàm HolidaysAllocation.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_hr_leave_accrual_plan/models/hr_leave_allocation.py:33 | Gán thay hàm HolidaysAllocation._process_accrual_plan_level = _process_accrual_plan_level: thay toàn bộ hàm, không theo thứ tự kế thừa |
| todo_debug | Thấp | cc1_hr_leave_accrual_plan/models/hr_leave_allocation.py:40 _get_allocation_factor_from_work_entry_log | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | cc1_hr_leave_allocation/models/hr_leave_allocation.py:13 | Trường allocation_code không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:51 _compute_from_employee_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_leave_accrual_plan/models/hr_leave_allocation.py:96 _process_accrual_plan_level | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave_allocation.py:64 _update_accrual | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:101 _update_accrual | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave_allocation.py:35 _prepare_holiday_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:57 _prepare_holiday_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:43 _onchange_allocation_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_leave_allocation.py:138 _onchange_date_from | Ghi đè hàm chuẩn Odoo |
