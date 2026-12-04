# Hồ sơ kỹ thuật: `hr.leave`

Mô tả: Time Off  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`  
Thuộc tính: _description=Time Off, _order=date_from desc

## Số liệu

- Trường: 70 (Xboss 10, chuẩn bị sửa 2)
- Hàm: 112 (ghi đè hàm chuẩn 17, ghi đè không gọi super 1)
- Nút: 19 (Xboss 6); báo cáo 0; cron 1; record rule 14
- Phát hiện: {'Cao': 3, 'Trung bình': 9, 'Thấp': 3, 'Thông tin': 21}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_holidays | Chuẩn Odoo | define | models/hr_leave.py:34 |
| hr_holidays | Chuẩn Odoo | extend | populate/hr_leave.py:30 |
| xb_hr_holidays | Tùy chỉnh Xboss | extend | models/hr_leave.py:10 |
| xb_hr_holidays_gantt | Tùy chỉnh Xboss | extend | models/hr_leave.py:23 |
| cc1_hr_holidays | Tùy chỉnh Xboss | extend | models/hr_leave.py:6 |
| hr_work_entry_holidays | Chuẩn Odoo | extend | models/hr_leave.py:20 |
| project_timesheet_holidays | Chuẩn Odoo | extend | models/hr_holidays.py:53 |
| xb_hr_work_entry_holidays | Tùy chỉnh Xboss | extend | models/hr_leave.py:7 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_leave.py:5 |
| xb_hr_work_entry_contract_attendance_holiday | Tùy chỉnh Xboss | extend | models/hr_leave.py:4 |
| xb_project_timesheet_leave | Tùy chỉnh Xboss | extend | models/hr_leave.py:4 |
| xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | extend | models/hr_leave.py:6 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_leave.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Chuẩn Odoo | - | True | True | - | - | hr_holidays:122 | - |
| Description | `name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_description` | - | hr_holidays:124 | - |
| Time Off Description | `private_name` | Char | Chuẩn Odoo | - | - | - | - | - | hr_holidays:125 | - |
| Status | `state` | Selection | Chuẩn Odoo | - | False | - | compute `_compute_state` (lưu) | `draft` = To Submit; `confirm` = To Approve; `refuse` = Refused; `validate1` = Second Approval; `validate` = Approved | hr_holidays:126 | - |
| HR Comments | `report_note` | Text | Chuẩn Odoo | - | - | - | - | - | hr_holidays:138 | - |
| User | `user_id` | Many2one | Chuẩn Odoo | - | True | - | related `employee_id.user_id` | res.users | hr_holidays:139 | - |
| - | `manager_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_employee_id` (lưu) | hr.employee | hr_holidays:140 | - |
| - | `is_user_only_responsible` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_user_only_responsible` | - | hr_holidays:141 | - |
| Time Off Type | `holiday_status_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_from_employee_id` (lưu) | hr.leave.type | hr_holidays:143 | - |
| Color | `color` | Integer | Chuẩn Odoo | - | - | - | related `holiday_status_id.color` | - | hr_holidays:154 | - |
| Validation Type | `validation_type` | Selection | Chuẩn Odoo | - | False | - | related `holiday_status_id.leave_validation_type` | - | hr_holidays:155 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_employee_ids` (lưu) | hr.employee | hr_holidays:158 | - |
| Employee Company | `employee_company_id` | Many2one | Chuẩn Odoo | - | - | - | related `employee_id.company_id` | - | hr_holidays:162 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_company_id` (lưu) | res.company | hr_holidays:163 | - |
| Employee Active | `active_employee` | Boolean | Chuẩn Odoo | - | - | - | related `employee_id.active` | - | hr_holidays:164 | - |
| - | `tz_mismatch` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_tz_mismatch` | - | hr_holidays:165 | - |
| - | `tz` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_tz` | `_tz_get` | hr_holidays:166 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_department_id` (lưu) | hr.department | hr_holidays:167 | - |
| Reasons | `notes` | Text | Chuẩn Odoo | - | False | - | - | - | hr_holidays:169 | - |
| - | `resource_calendar_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_resource_calendar_id` (lưu) | resource.calendar | hr_holidays:171 | - |
| Start Date | `date_from` | Datetime | Chuẩn bị ghi đè | - | False | - | compute `_compute_date_from_to` (lưu) | - | hr_holidays:174 | xb_hr_holidays |
| End Date | `date_to` | Datetime | Chuẩn bị ghi đè | - | False | - | compute `_compute_date_from_to` (lưu) | - | hr_holidays:176 | xb_hr_holidays |
| Duration (Days) | `number_of_days` | Float | Chuẩn Odoo | - | - | - | compute `_compute_duration` (lưu) | - | hr_holidays:178 | - |
| Duration (Hours) | `number_of_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_duration` (lưu) | - | hr_holidays:181 | - |
| All day | `last_several_days` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_last_several_days` | - | hr_holidays:184 | - |
| Duration in days | `number_of_days_display` | Float | Chuẩn Odoo | - | - | - | compute `_compute_number_of_days_display` | - | hr_holidays:185 | - |
| Duration in hours | `number_of_hours_display` | Float | Chuẩn Odoo | - | True | - | compute `_compute_number_of_hours_display` | - | hr_holidays:188 | - |
| - | `number_of_hours_text` | Char | Chuẩn Odoo | - | - | - | compute `_compute_number_of_hours_text` | - | hr_holidays:191 | - |
| Requested (Days/Hours) | `duration_display` | Char | Chuẩn Odoo | - | - | - | compute `_compute_duration_display` (lưu) | - | hr_holidays:192 | - |
| Meeting | `meeting_id` | Many2one | Chuẩn Odoo | - | - | - | - | calendar.event | hr_holidays:195 | - |
| Parent | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.leave | hr_holidays:196 | - |
| Linked Requests | `linked_request_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.leave | hr_holidays:197 | - |
| Allocation Mode | `holiday_type` | Selection | Chuẩn Odoo | True | False | employee | - | `employee` = By Employee; `company` = By Company; `department` = By Department; `category` = By Employee Tag | hr_holidays:198 | - |
| Employees | `employee_ids` | Many2many | Chuẩn Odoo | - | True | - | compute `_compute_from_holiday_type` (lưu) | hr.employee | hr_holidays:205 | - |
| - | `multi_employee` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_from_employee_ids` (lưu) | - | hr_holidays:208 | - |
| Employee Tag | `category_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_holiday_type` (lưu) | hr.employee.category | hr_holidays:211 | - |
| Company Mode | `mode_company_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_from_holiday_type` (lưu) | res.company | hr_holidays:214 | - |
| First Approval | `first_approver_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee | hr_holidays:217 | - |
| Second Approval | `second_approver_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee | hr_holidays:220 | - |
| Can reset | `can_reset` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_reset` | - | hr_holidays:223 | - |
| Can Approve | `can_approve` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_approve` | - | hr_holidays:224 | - |
| Can Cancel | `can_cancel` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_cancel` | - | hr_holidays:225 | - |
| Attachments | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.attachment | hr_holidays:227 | - |
| Attach File | `supported_attachment_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_supported_attachment_ids` | ir.attachment | hr_holidays:229 | - |
| - | `supported_attachment_ids_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_supported_attachment_ids` | - | hr_holidays:232 | - |
| - | `all_employee_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_all_employees` | hr.employee | hr_holidays:234 | - |
| - | `leave_type_request_unit` | Selection | Chuẩn Odoo | - | True | - | related `holiday_status_id.request_unit` | - | hr_holidays:235 | - |
| - | `leave_type_support_document` | Boolean | Chuẩn Odoo | - | - | - | related `holiday_status_id.support_document` | - | hr_holidays:236 | - |
| Request Start Date | `request_date_from` | Date | Chuẩn Odoo | - | - | - | - | - | hr_holidays:241 | - |
| Request End Date | `request_date_to` | Date | Chuẩn Odoo | - | - | - | - | - | hr_holidays:242 | - |
| Hour from | `request_hour_from` | Selection | Chuẩn Odoo | - | - | - | - | `0` = 12:00 AM; `0.5` = 12:30 AM; `1` = 1:00 AM; `1.5` = 1:30 AM; `2` = 2:00 AM; `2.5` = 2:30 AM; `3` = 3:00 AM; `3.5` = 3:30 AM; `4` = 4:00 AM; `4.5` = 4:30 AM; `5` = 5:00 AM; `5.5` = 5:30 AM; `6` =  | hr_holidays:244 | - |
| Hour to | `request_hour_to` | Selection | Chuẩn Odoo | - | - | - | - | `0` = 12:00 AM; `0.5` = 12:30 AM; `1` = 1:00 AM; `1.5` = 1:30 AM; `2` = 2:00 AM; `2.5` = 2:30 AM; `3` = 3:00 AM; `3.5` = 3:30 AM; `4` = 4:00 AM; `4.5` = 4:30 AM; `5` = 5:00 AM; `5.5` = 5:30 AM; `6` =  | hr_holidays:269 | - |
| Date Period Start | `request_date_from_period` | Selection | Chuẩn Odoo | - | - | am | - | `am` = Morning; `pm` = Afternoon | hr_holidays:295 | - |
| Half Day | `request_unit_half` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_request_unit_half` (lưu) | - | hr_holidays:299 | - |
| Custom Hours | `request_unit_hours` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_request_unit_hours` (lưu) | - | hr_holidays:300 | - |
| Hatched | `is_hatched` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_hatched` | - | hr_holidays:302 | - |
| Striked | `is_striked` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_hatched` | - | hr_holidays:303 | - |
| - | `has_mandatory_day` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_mandatory_day` | - | hr_holidays:304 | - |
| - | `leave_type_increases_duration` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_leave_type_increases_duration` | - | hr_holidays:305 | - |
| Exclude Employees | `exclude_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_holidays:17 | - |
| Analytic Lines | `timesheet_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | project_timesheet_holidays:56 | - |
| Reported in last payslips | `payslip_status` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:8 | - |
| - | `timesheet_generate` | Boolean | Tùy chỉnh Xboss | - | - | - | related `holiday_status_id.timesheet_generate` | - | xb_project_timesheet_leave:7 | - |
| - | `project_required` | Boolean | Tùy chỉnh Xboss | - | - | - | related `holiday_status_id.project_required` | - | xb_project_timesheet_leave:9 | - |
| Related Project | `timesheet_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_project_timesheet_leave:10 | - |
| Related Task | `timesheet_task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_project_timesheet_leave:13 | - |
| PoW Timesheet Required | `pow_timesheet_required` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_required` (lưu) | - | xb_hr_payroll_timesheet_wfh:9 | - |
| PoW Timesheet Entries | `pow_timesheet_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.line | xb_hr_payroll_timesheet_wfh:11 | - |
| PoW Timesheet Hours | `pow_timesheet_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_hours` | - | xb_hr_payroll_timesheet_wfh:14 | - |
| Time Off Type Title | `holiday_status_name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_holiday_status_name` | - | xb_hr_payroll_timesheet_wfh:16 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hr_holidays |
| `active_employee` | related | employee_id.active | - |
| `all_employee_ids` | compute | ['employee_id', 'employee_ids'] | hr_holidays |
| `can_approve` | compute | ['state', 'employee_id', 'department_id'] | hr_holidays |
| `can_cancel` | compute | ['uid', 'state', 'employee_id'] | hr_work_entry_holidays |
| `can_reset` | compute | ['state', 'employee_id', 'department_id'] | hr_holidays |
| `category_id` | compute | ['holiday_type'] | xb_hr_holidays |
| `color` | related | holiday_status_id.color | - |
| `company_id` | compute | ['employee_company_id', 'mode_company_id'] | hr_holidays |
| `date_from` | compute | ['request_date_from_period', 'request_hour_from', 'request_hour_to', 'request_date_from', 'request_date_to', 'request_unit_half', 'request_unit_hours', 'employee_id'] | xb_hr_holidays |
| `date_to` | compute | ['request_date_from_period', 'request_hour_from', 'request_hour_to', 'request_date_from', 'request_date_to', 'request_unit_half', 'request_unit_hours', 'employee_id'] | xb_hr_holidays |
| `department_id` | create_override | - | hr_holidays |
| `department_id` | action_context | active_id | hr_holidays hr_leave_action_action_department |
| `department_id` | compute | ['employee_id', 'holiday_type'] | hr_holidays |
| `duration_display` | compute | ['number_of_hours_display', 'number_of_days_display'] | hr_holidays |
| `employee_company_id` | related | employee_id.company_id | - |
| `employee_id` | compute | ['employee_ids'] | hr_holidays |
| `employee_ids` | compute | ['holiday_type'] | xb_hr_holidays |
| `has_mandatory_day` | compute | ['date_from', 'date_to', 'holiday_status_id', 'date_from', 'date_to', 'holiday_status_id'] | xb_hr_holidays |
| `holiday_status_id` | default_get | - | hr_holidays |
| `holiday_status_id` | compute | ['employee_id', 'employee_ids'] | hr_holidays |
| `holiday_status_name` | compute | ['holiday_status_id'] | xb_hr_payroll_timesheet_wfh |
| `holiday_type` | field_default | employee | hr_holidays |
| `is_hatched` | compute | ['state'] | hr_holidays |
| `is_striked` | compute | ['state'] | hr_holidays |
| `is_user_only_responsible` | compute | ['uid', 'employee_id'] | hr_holidays |
| `last_several_days` | compute | ['number_of_days'] | hr_holidays |
| `leave_type_increases_duration` | compute | ['leave_type_request_unit', 'number_of_days'] | hr_holidays |
| `leave_type_request_unit` | related | holiday_status_id.request_unit | - |
| `leave_type_support_document` | related | holiday_status_id.support_document | - |
| `manager_id` | compute | ['employee_id', 'employee_ids'] | hr_holidays |
| `mode_company_id` | compute | ['holiday_type'] | xb_hr_holidays |
| `multi_employee` | compute | ['employee_ids'] | hr_holidays |
| `name` | compute | ['uid', 'uid'] | cc1_hr_holidays |
| `number_of_days` | compute | ['date_from', 'date_to', 'resource_calendar_id', 'holiday_status_id.request_unit'] | hr_holidays |
| `number_of_days_display` | compute | ['number_of_days'] | hr_holidays |
| `number_of_hours` | compute | ['date_from', 'date_to', 'resource_calendar_id', 'holiday_status_id.request_unit'] | hr_holidays |
| `number_of_hours_display` | compute | ['number_of_hours'] | hr_holidays |
| `number_of_hours_text` | compute | ['number_of_hours_display'] | hr_holidays |
| `pow_timesheet_hours` | compute | ['pow_timesheet_ids.unit_amount'] | xb_hr_payroll_timesheet_wfh |
| `pow_timesheet_required` | compute | ['state', 'holiday_status_id', 'employee_id'] | xb_hr_payroll_timesheet_wfh |
| `project_required` | related | holiday_status_id.project_required | - |
| `request_date_from` | default_get | - | hr_holidays |
| `request_date_from` | create_override | - | xb_hr_holidays |
| `request_date_from_period` | field_default | am | hr_holidays |
| `request_date_to` | default_get | - | hr_holidays |
| `request_date_to` | create_override | - | xb_hr_holidays |
| `request_unit_custom` | default_get | - | hr_holidays |
| `request_unit_half` | compute | ['holiday_status_id', 'request_unit_hours'] | hr_holidays |
| `request_unit_hours` | compute | ['holiday_status_id', 'request_unit_half'] | hr_holidays |
| `resource_calendar_id` | compute | ['holiday_type', 'employee_id', 'department_id', 'mode_company_id'] | hr_holidays |
| `state` | default_get | - | hr_holidays |
| `state` | create_override | - | hr_holidays |
| `state` | create_override | - | cc1_hr_holidays |
| `state` | compute | ['holiday_status_id', 'holiday_status_id'] | cc1_hr_holidays |
| `supported_attachment_ids` | compute | ['leave_type_support_document', 'attachment_ids'] | hr_holidays |
| `supported_attachment_ids_count` | compute | ['leave_type_support_document', 'attachment_ids'] | hr_holidays |
| `timesheet_generate` | related | holiday_status_id.timesheet_generate | - |
| `tz` | compute | ['resource_calendar_id.tz'] | hr_holidays |
| `tz_mismatch` | compute | ['tz', 'uid'] | hr_holidays |
| `user_id` | related | employee_id.user_id | - |
| `validation_type` | related | holiday_status_id.leave_validation_type | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_description` | Không | uid, uid | cc1_hr_holidays/models/hr_leave.py:37 |
| `state` | `_compute_state` | Có | holiday_status_id, holiday_status_id | cc1_hr_holidays/models/hr_leave.py:15 |
| `manager_id` | `_compute_from_employee_id` | Có | employee_id, employee_ids | hr_holidays/models/hr_leave.py:497 |
| `is_user_only_responsible` | `_compute_is_user_only_responsible` | Không | uid, employee_id | hr_holidays/models/hr_leave.py:510 |
| `holiday_status_id` | `_compute_from_employee_id` | Có | employee_id, employee_ids | hr_holidays/models/hr_leave.py:497 |
| `employee_id` | `_compute_from_employee_ids` | Có | employee_ids | hr_holidays/models/hr_leave.py:442 |
| `company_id` | `_compute_company_id` | Có | employee_company_id, mode_company_id | hr_holidays/models/hr_leave.py:612 |
| `tz_mismatch` | `_compute_tz_mismatch` | Không | tz, uid | hr_holidays/models/hr_leave.py:626 |
| `tz` | `_compute_tz` | Không | resource_calendar_id.tz | hr_holidays/models/hr_leave.py:631 |
| `department_id` | `_compute_department_id` | Có | employee_id, holiday_type | hr_holidays/models/hr_leave.py:516 |
| `resource_calendar_id` | `_compute_resource_calendar_id` | Có | holiday_type, employee_id, department_id, mode_company_id | hr_holidays/models/hr_leave.py:365 |
| `date_from` | `_compute_date_from_to` | Có | request_date_from_period, request_hour_from, request_hour_to, request_date_from, request_date_to, request_unit_half, request_unit_hours, employee_id | xb_hr_holidays/models/hr_leave.py:128 |
| `date_to` | `_compute_date_from_to` | Có | request_date_from_period, request_hour_from, request_hour_to, request_date_from, request_date_to, request_unit_half, request_unit_hours, employee_id | xb_hr_holidays/models/hr_leave.py:128 |
| `number_of_days` | `_compute_duration` | Có | date_from, date_to, resource_calendar_id, holiday_status_id.request_unit | hr_holidays/models/hr_leave.py:605 |
| `number_of_hours` | `_compute_duration` | Có | date_from, date_to, resource_calendar_id, holiday_status_id.request_unit | hr_holidays/models/hr_leave.py:605 |
| `last_several_days` | `_compute_last_several_days` | Không | number_of_days | hr_holidays/models/hr_leave.py:620 |
| `number_of_days_display` | `_compute_number_of_days_display` | Không | number_of_days | hr_holidays/models/hr_leave.py:636 |
| `number_of_hours_display` | `_compute_number_of_hours_display` | Không | number_of_hours | hr_holidays/models/hr_leave.py:641 |
| `number_of_hours_text` | `_compute_number_of_hours_text` | Không | number_of_hours_display | hr_holidays/models/hr_leave.py:655 |
| `duration_display` | `_compute_duration_display` | Có | number_of_hours_display, number_of_days_display | hr_holidays/models/hr_leave.py:646 |
| `employee_ids` | `_compute_from_holiday_type` | Có | holiday_type | xb_hr_holidays/models/hr_leave.py:228 |
| `multi_employee` | `_compute_from_employee_ids` | Có | employee_ids | hr_holidays/models/hr_leave.py:442 |
| `category_id` | `_compute_from_holiday_type` | Có | holiday_type | xb_hr_holidays/models/hr_leave.py:228 |
| `mode_company_id` | `_compute_from_holiday_type` | Có | holiday_type | xb_hr_holidays/models/hr_leave.py:228 |
| `can_reset` | `_compute_can_reset` | Không | state, employee_id, department_id | hr_holidays/models/hr_leave.py:665 |
| `can_approve` | `_compute_can_approve` | Không | state, employee_id, department_id | hr_holidays/models/hr_leave.py:675 |
| `can_cancel` | `_compute_can_cancel` | Không | uid, state, employee_id | hr_work_entry_holidays/models/hr_leave.py:218 |
| `supported_attachment_ids` | `_compute_supported_attachment_ids` | Không | leave_type_support_document, attachment_ids | hr_holidays/models/hr_leave.py:701 |
| `supported_attachment_ids_count` | `_compute_supported_attachment_ids` | Không | leave_type_support_document, attachment_ids | hr_holidays/models/hr_leave.py:701 |
| `all_employee_ids` | `_compute_all_employees` | Không | employee_id, employee_ids | hr_holidays/models/hr_leave.py:326 |
| `request_unit_half` | `_compute_request_unit_half` | Có | holiday_status_id, request_unit_hours | hr_holidays/models/hr_leave.py:430 |
| `request_unit_hours` | `_compute_request_unit_hours` | Có | holiday_status_id, request_unit_half | hr_holidays/models/hr_leave.py:436 |
| `is_hatched` | `_compute_is_hatched` | Không | state | hr_holidays/models/hr_leave.py:695 |
| `is_striked` | `_compute_is_hatched` | Không | state | hr_holidays/models/hr_leave.py:695 |
| `has_mandatory_day` | `_compute_has_mandatory_day` | Không | date_from, date_to, holiday_status_id, date_from, date_to, holiday_status_id | xb_hr_holidays/models/hr_leave.py:22 |
| `leave_type_increases_duration` | `_compute_leave_type_increases_duration` | Không | leave_type_request_unit, number_of_days | hr_holidays/models/hr_leave.py:559 |
| `pow_timesheet_required` | `_compute_pow_timesheet_required` | Có | state, holiday_status_id, employee_id | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:19 |
| `pow_timesheet_hours` | `_compute_pow_timesheet_hours` | Không | pow_timesheet_ids.unit_amount | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:24 |
| `holiday_status_name` | `_compute_holiday_status_name` | Không | holiday_status_id | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:36 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_date` | date_from, date_to, employee_id | An employee already booked time off which overlaps with this period:%s; You've already booked time off which overlaps with this period: %s Attempting to double-book your time off won't magically make your vacation 2x better!  | hr_holidays/models/hr_leave.py:711 |
| `_check_date_state` | date_from, date_to, employee_id | This modification is not allowed in the current state. | hr_holidays/models/hr_leave.py:778 |
| `_check_mandatory_day` | date_from, date_to | You are not allowed to request a time off on day '%s'. | xb_hr_holidays/models/hr_leave.py:47 |
| `_unlink_if_correct_states` | - | -; -; You cannot delete a time off which is in the past; You cannot delete a time off assigned to several employees | hr_holidays/models/hr_leave.py:1025 |
| `_check_timeoff_duration` | date_from, date_to, holiday_status_id | Time off duration must be greater than or equal to %s hours! | xb_hr_holidays/models/hr_leave.py:57 |
| `_check_contracts` | date_from, date_to | A leave cannot be set across multiple contracts with different working schedules.  Please create one time off for each contract.  Time off: %s  Contracts: %s | hr_work_entry_holidays/models/hr_leave.py:48 |
| SQL `type_value` | CHECK((holiday_type='employee' AND (employee_id IS NOT NULL OR multi_employee IS TRUE)) or (holiday_type='company' AND mode_company_id IS NOT NULL) or (holiday_type='category' AND category_id IS NOT N | The employee, department, company or employee category of this request is missing. Please make sure that your user login is linked to an employee. | hr_holidays/models/hr_leave.py:34 |
| SQL `date_check2` | CHECK ((date_from <= date_to)) | The start date must be before or equal to the end date. | hr_holidays/models/hr_leave.py:34 |
| SQL `date_check3` | CHECK ((request_date_from <= request_date_to)) | The request start date must be before or equal to the request end date. | hr_holidays/models/hr_leave.py:34 |
| SQL `duration_check` | CHECK ( number_of_days >= 0 ) | If you want to change the number of days you should use the 'period' mode | hr_holidays/models/hr_leave.py:34 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_approve` | object | - | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| - | `action_validate` | object | - | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| - | `action_refuse` | object | - | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| - | `action_documents` | object | - | - | - | hr_holidays |
| Confirm | `action_confirm` | object | id == False or state != 'draft' or not active | - | - | hr_holidays |
| Approve | `action_approve` | object | not active or not can_approve or state != 'confirm' | - | - | hr_holidays |
| Validate | `action_validate` | object | state != 'validate1' | hr_holidays.group_hr_holidays_user | - | hr_holidays |
| Refuse | `action_refuse` | object | not active or not can_approve or state not in ('confirm', 'validate1', 'validate') | - | - | hr_holidays |
| Cancel | `action_cancel` | object | not active or not can_cancel | - | - | hr_holidays |
| Mark as Draft | `action_draft` | object | not can_reset or state not in ['confirm', 'refuse'] | - | - | hr_holidays |
| Approve | `action_approve` | object | state != 'confirm' | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| Validate | `action_validate` | object | state != 'validate1' | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| Refuse | `action_refuse` | object | state not in ('confirm', 'validate1') | hr_holidays.group_hr_holidays_responsible | - | hr_holidays |
| - | `action_refuse` | - | - | - | - | xb_hr_holidays |
| Adjust Dates | `action_adjustment_leave` | object | leave_type_request_unit != 'day' or state != 'validate' or not employee_id | hr_holidays.group_hr_holidays_manager | - | xb_hr_holidays |
| View PoW Timesheet | `action_view_pow_timesheet` | object | state != 'validate' or not pow_timesheet_required | - | - | xb_hr_payroll_timesheet_wfh |
| View PoW Timesheet Candidates | `action_view_pow_timesheet_candidates` | object | state != 'validate' or not pow_timesheet_required | - | - | xb_hr_payroll_timesheet_wfh |
| PoW Timesheet Not Required | `action_toggle_pow_timesheet_required` | object | state != 'validate' or not pow_timesheet_required | hr_holidays.group_hr_holidays_user | This action will set the time-off as not being requiring proof of work. It also resets all the related timesheet to be non-pow. Are you sure? | xb_hr_payroll_timesheet_wfh |
| PoW Timesheet Required | `action_toggle_pow_timesheet_required` | object | state != 'validate' or pow_timesheet_required | hr_holidays.group_hr_holidays_user | This action will set the time-off as being requiring proof of work. It also finds and matches all PoW timesheet candidates to be PoW timesheet. Are you sure? | xb_hr_payroll_timesheet_wfh |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:932 | Có | 5/3 | department_id, state | tạo ? | - | 1 | - | message_post; gọi _check_double_validation_rules |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:66 | Có | 0/3 | request_date_from, request_date_to | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:25 | Có | 1/0 | state | tạo ? | - | - | - | ghi đè chuẩn |
| 4 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:160 | Có | 6/0 | - | tạo ? | - | - | There is no employee set on the time off. Please make sure you're logged in the correct company. | - |
| 5 | cc1_hcm | Tùy chỉnh Xboss | models/hr_leave.py:9 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:985 | Có | 6/3 | request_date_from, request_date_to | - | - | - | You can't manually archive/unarchive a time off.; You must have manager rights to modify/validate a time off that already begun | gọi _check_approval_update,_check_double_validation_rules,_check_validity |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:92 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 3 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:140 | Có | 8/0 | - | - | - | - | - | - |
| 4 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:161 | Có | 0/4 | - | - | - | 3 | - | - |
| 5 | cc1_hcm | Tùy chỉnh Xboss | models/hr_leave.py:14 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1430 | Không | - | active, first_approver_id, second_approver_id, state | - | - | - | Time off request must be confirmed or validated in order to refuse it. | message_post; gọi _notify_manager,activity_update |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:191 | Có | 0/2 | - | - | - | - | - | gọi _regen_work_entries |
| 3 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:137 | Có | 0/5 | holiday_id | - | - | 1 | - | gọi _check_missing_global_leave_timesheets |
| 4 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:121 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _free_pow_timesheets |

### `_action_user_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1472 | Không | - | - | - | - | - | This time off cannot be canceled. | gọi _force_cancel |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:200 | Có | 0/2 | - | - | - | 1 | - | - |
| 3 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:146 | Có | 0/5 | holiday_id | - | - | 1 | - | gọi _check_missing_global_leave_timesheets |

### `_adjust_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:174 | Không | - | date_from, date_to, number_of_days | - | - | - | Date From must be less than Date To; Time Off Type with mode calculated by day can adjust | - |
| 2 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_leave.py:131 | Có | 0/3 | active | - | - | 2 | - | - |
| 3 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_leave.py:20 | Có | 6/0 | - | - | - | - | Can't adjust Date From because there is a payslip (%s) related to this leave; Can't adjust Date To because there is a payslip (%s) related to this leave; Can't adjust the 'Date To' into within the pay | gọi _get_domain_payslip |

### `_validate_leave_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1107 | Không | - | - | tạo ? | - | 1 | - | message_post |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:186 | Có | 0/2 | - | - | - | 1 | - | - |
| 3 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:58 | Có | 1/0 | - | - | - | - | - | gọi _generate_timesheets |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1364 | Không | - | first_approver_id, second_approver_id, state | tạo hr.leave | - | - | The following employees are not supposed to work during that period:  %s; Time off request must be confirmed in order to approve it.; You can not have 2 time off that overlaps on the same day. | gọi _get_leaves_on_public_holiday,write |
| 2 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:30 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:115 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _match_timesheet_for_pow |

### `_cancel_work_entry_conflict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:78 | Không | - | active, leave_id | tạo hr.work.entry | - | 1 | - | - |
| 2 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_leave.py:10 | Không | - | active, leave_id | tạo hr.work.entry | - | 1 | - | **ghi đè không super**; ghi đè chuẩn; gọi _hande_conflict_timeoff_and_we |

### `_check_mandatory_day`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:913 | Không | - | - | - | - | - | You are not allowed to request a time off on a Mandatory Day. | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:47 | Có | 1/0 | - | - | - | - | You are not allowed to request a time off on day '%s'. | ghi đè chuẩn |

### `_compute_can_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:689 | Không | - | can_cancel | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:218 | Có | 0/4 | can_cancel | - | - | 1 | - | - |

### `_compute_date_from_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:398 | Không | - | date_from, date_to, request_date_to | - | - | - | - | gọi _to_utc |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:128 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_description`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:331 | Không | - | name | - | - | 1 | - | - |
| 2 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:37 | Có | 0/1 | name | - | - | 1 | - | ghi đè chuẩn |

### `_compute_from_holiday_type`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:464 | Không | - | category_id, employee_ids, holiday_status_id, mode_company_id | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:228 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_has_mandatory_day`
Decorator: `api.depends('date_from', 'date_to', 'holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:527 | Không | - | has_mandatory_day | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:22 | Không | - | has_mandatory_day | - | - | - | - | ghi đè chuẩn |

### `_compute_state`
Decorator: `api.depends('holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:360 | Không | - | state | - | - | - | - | - |
| 2 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:15 | Không | - | state | - | - | - | - | ghi đè chuẩn |

### `_default_get_request_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:97 | Không | - | request_date_from, request_date_to | - | - | - | - | - |
| 2 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:9 | Có | 0/2 | state | - | - | - | - | ghi đè chuẩn |

### `_force_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1479 | Không | - | - | - | - | 2 | - | message_notify,message_post |
| 2 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:154 | Có | 0/3 | - | - | - | 1 | - | - |

### `_get_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:564 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:196 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_employees_from_holiday_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1268 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:143 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_leaves_on_public_holiday`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1265 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:182 | Có | 0/0 | - | - | - | - | - | - |

### `_hande_conflict_timeoff_and_we`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_leave.py:79 | Không | - | - | tạo hr.work.entry | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance_holiday | Tùy chỉnh Xboss | models/hr_leave.py:37 | Có | 1/6 | state | - | - | - | - | - |

### `_prepare_resource_leave_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1082 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:23 | Có | 0/2 | work_entry_type_id | - | - | - | - | - |

### `_regen_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:205 | Không | - | active | tạo hr.work.entry | - | 1 | - | - |
| 2 | xb_hr_work_entry_contract_attendance_holiday | Tùy chỉnh Xboss | models/hr_leave.py:7 | Có | 5/0 | active | - | - | 1 | - | ghi đè chuẩn |

### `_timesheet_prepare_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:106 | Không | - | - | - | - | 3 | - | - |
| 2 | xb_project_timesheet_leave | Tùy chỉnh Xboss | models/hr_leave.py:18 | Có | 2/4 | account_id, project_id, task_id | - | - | 1 | - | ghi đè chuẩn |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1238 | Không | - | state | - | - | 1 | Time off request must be in Draft state ("To Submit") in order to confirm it. | gọi activity_update,write |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:176 | Có | 2/0 | - | - | - | - | - | - |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1600 | Không | - | - | tạo mail.activity | - | 1 | - | ref hr_holidays.mail_act_leave_approval,hr_holidays.mail_act_leave_second_approval,hr_holidays.model_hr_leave; activity_feedback,activity_unlink |
| 2 | cc1_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:19 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:319 | Có | 0/2 | - | - | - | - | - | - |

### `_cancel_invalid_leaves`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1794 | Không | - | - | - | - | - | - | - |

### `_check_approval_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1527 | Không | - | - | - | - | 1 | Only a Time Off Manager can reset a refused leave.; Only a Time Off Manager can reset a started leave.; Only a Time Off Manager can reset other people leaves.; Only a Time Off Officer or Manager can a | - |

### `_check_contracts`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:48 | Không | - | - | - | - | - | A leave cannot be set across multiple contracts with different working schedules.  Please create one time off for each contract.  Time off: %s  Contracts: %s | - |

### `_check_date`
Decorator: `api.constrains('date_from', 'date_to', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:711 | Không | - | - | - | - | - | An employee already booked time off which overlaps with this period:%s; You've already booked time off which overlaps with this period: %s Attempting to double-book your time off won't magically make  | - |

### `_check_date_state`
Decorator: `api.constrains('date_from', 'date_to', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:778 | Không | - | - | - | - | - | This modification is not allowed in the current state. | - |

### `_check_double_validation_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:918 | Không | - | - | - | - | - | You cannot first approve a time off for %s, because you are not his time off manager; You don't have the rights to apply second approval on a time off request | - |

### `_check_missing_global_leave_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:121 | Không | - | - | - | - | 1 | - | - |

### `_check_timeoff_duration`
Decorator: `api.constrains('date_from', 'date_to', 'holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:57 | Không | - | - | - | - | - | Time off duration must be greater than or equal to %s hours! | - |

### `_check_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:785 | Không | - | - | - | - | - | You do not have any allocation for this time off type. Please request an allocation before submitting your time off request.; %(name)s does not have a valid allocation for the leave type %(leave_type) | - |

### `_check_verified_work_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_leave.py:19 | Không | - | - | - | - | 1 | - | - |

### `_compute_all_employees`
Decorator: `api.depends('employee_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:326 | Không | - | all_employee_ids | - | - | - | - | - |

### `_compute_can_approve`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:675 | Không | - | can_approve | - | - | - | - | - |

### `_compute_can_reset`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:665 | Không | - | can_reset | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('employee_company_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:612 | Không | - | company_id | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id', 'holiday_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:516 | Không | - | department_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('tz', 'date_from', 'date_to', 'employee_id', 'holiday_status_id', 'number_of_hours_display', 'leave_type_request_unit', 'number_of_days', 'mode_company_id', 'category_id', 'department_id')`, `api.depends_context('short_name', 'hide_employee_name', 'groupby')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:831 | Không | - | - | - | - | - | - | - |

### `_compute_duration`
Decorator: `api.depends('date_from', 'date_to', 'resource_calendar_id', 'holiday_status_id.request_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:605 | Không | - | number_of_days, number_of_hours | - | - | - | - | - |

### `_compute_duration_display`
Decorator: `api.depends('number_of_hours_display', 'number_of_days_display')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:646 | Không | - | duration_display | - | - | - | - | - |

### `_compute_from_employee_id`
Decorator: `api.depends('employee_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:497 | Không | - | holiday_status_id, manager_id | - | - | - | - | - |

### `_compute_from_employee_ids`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:442 | Không | - | employee_id, multi_employee | - | - | - | - | - |

### `_compute_holiday_status_name`
Decorator: `api.depends('holiday_status_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:36 | Không | - | holiday_status_name | - | - | - | - | - |

### `_compute_is_hatched`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:695 | Không | - | is_hatched, is_striked | - | - | - | - | - |

### `_compute_is_user_only_responsible`
Decorator: `api.depends_context('uid')`, `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:510 | Không | - | is_user_only_responsible | - | - | - | - | - |

### `_compute_last_several_days`
Decorator: `api.depends('number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:620 | Không | - | last_several_days | - | - | - | - | - |

### `_compute_leave_type_increases_duration`
Decorator: `api.depends('leave_type_request_unit', 'number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:559 | Không | - | leave_type_increases_duration | - | - | - | - | - |

### `_compute_number_of_days_display`
Decorator: `api.depends('number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:636 | Không | - | number_of_days_display | - | - | - | - | - |

### `_compute_number_of_hours_display`
Decorator: `api.depends('number_of_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:641 | Không | - | number_of_hours_display | - | - | - | - | - |

### `_compute_number_of_hours_text`
Decorator: `api.depends('number_of_hours_display')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:655 | Không | - | number_of_hours_text | - | - | - | - | - |

### `_compute_pow_timesheet_hours`
Decorator: `api.depends('pow_timesheet_ids.unit_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:24 | Không | - | pow_timesheet_hours | - | - | - | - | - |

### `_compute_pow_timesheet_required`
Decorator: `api.depends('state', 'holiday_status_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:19 | Không | - | pow_timesheet_required | - | - | - | - | - |

### `_compute_request_unit_half`
Decorator: `api.depends('holiday_status_id', 'request_unit_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:430 | Không | - | request_unit_half | - | - | - | - | - |

### `_compute_request_unit_hours`
Decorator: `api.depends('holiday_status_id', 'request_unit_half')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:436 | Không | - | request_unit_hours | - | - | - | - | - |

### `_compute_resource_calendar_id`
Decorator: `api.depends('holiday_type', 'employee_id', 'department_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:365 | Không | - | resource_calendar_id | - | - | - | - | - |

### `_compute_supported_attachment_ids`
Decorator: `api.depends('leave_type_support_document', 'attachment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:701 | Không | - | supported_attachment_ids, supported_attachment_ids_count | - | - | - | - | - |

### `_compute_tz`
Decorator: `api.depends('resource_calendar_id.tz')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:631 | Không | - | tz | - | - | - | - | - |

### `_compute_tz_mismatch`
Decorator: `api.depends('tz')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:626 | Không | - | tz_mismatch | - | - | - | - | - |

### `_create_resource_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1096 | Không | - | - | tạo resource.calendar.leaves | - | 1 | - | - |

### `_free_pow_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:87 | Không | - | pow_for_timeoff_id | - | - | - | - | - |

### `_generate_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_timesheet_holidays | Chuẩn Odoo | models/hr_holidays.py:62 | Không | - | - | tạo account.analytic.line | - | 2 | - | - |

### `_get_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1737 | Không | - | - | - | - | - | - | - |

### `_get_domain_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_leave.py:11 | Không | - | - | - | - | - | - | - |

### `_get_employee_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:450 | Không | - | - | - | - | - | - | - |

### `_get_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:40 | Không | - | - | - | - | - | - | - |

### `_get_leave_interval`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:27 | Không | - | - | - | - | - | - | - |

### `_get_leave_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:95 | Không | - | - | - | - | - | - | gọi _get_leave_warning_parameters |

### `_get_leave_warning_parameters`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:58 | Không | - | 'validated' if periods[0].get('is_validated') else 'requested' | - | - | - | - | gọi _group_leaves |

### `_get_mail_redirect_suggested_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1059 | Không | - | - | - | - | - | - | - |

### `_get_overlapping_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_leave.py:28 | Không | - | - | - | - | 1 | - | - |

### `_get_pow_timesheet_candidates_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:59 | Không | - | - | - | - | 1 | - | - |

### `_get_responsible_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1579 | Không | - | - | - | - | - | - | - |

### `_group_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:115 | Không | - | - | - | - | - | - | - |

### `_inverse_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:343 | Không | - | - | - | - | 1 | - | - |

### `_inverse_supported_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:706 | Không | - | attachment_ids | - | - | - | - | - |

### `_match_timesheet_for_pow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:72 | Không | - | - | - | - | 1 | - | - |

### `_notify_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1662 | Không | - | - | - | - | 1 | - | message_notify,message_post |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1685 | Có | 0/9 | - | - | - | - | - | ref hr_holidays.group_hr_holidays_user |

### `_notify_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1456 | Không | - | - | - | - | 1 | - | message_notify |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | populate/hr_leave.py:35 | Không | - | - | - | - | - | - | - |

### `_prepare_employees_holiday_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1184 | Không | - | - | - | - | - | - | - |

### `_prepare_holidays_meeting_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1144 | Không | - | - | - | - | - | - | - |

### `_remove_resource_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1103 | Không | - | - | - | - | - | - | - |

### `_search_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:350 | Không | - | - | - | - | 1 | - | - |

### `_split_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1280 | Không | - | - | tạo hr.leave | - | - | - | gọi action_refuse |

### `_to_utc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1732 | Không | - | - | - | - | - | - | - |

### `_toggle_pow_timesheet_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:90 | Không | - | pow_timesheet_required | - | - | - | The time off '%s' requires proof of work timesheet as both its type and the employee setting require that. Please disable PoW Timesheet Required option for either of them first.; The time off '%s' doe | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1679 | Có | 1/0 | - | - | - | - | - | ref hr_holidays.mt_leave |

### `_unlink_if_correct_states`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1025 | Không | - | - | - | - | 1 | -; -; You cannot delete a time off which is in the past; You cannot delete a time off assigned to several employees | - |

### `action_adjustment_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/hr_leave.py:162 | Không | - | - | - | - | - | Only Holiday Administrator can adjust approved leaves. Please contact them | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1249 | Không | - | first_approver_id, state | - | - | - | Time off request must be confirmed ("To Approve") in order to approve it. | gọi activity_update |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1208 | Không | - | - | - | - | - | - | mở hr.holidays.cancel.leave |

### `action_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1516 | Không | - | - | - | - | - | - | mở ir.attachment |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1223 | Không | - | first_approver_id, second_approver_id, state | - | - | - | Time off request state must be "Refused" or "To Approve" in order to be reset to draft. | gọi activity_update,write |

### `action_open_records`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1067 | Không | - | - | - | - | - | - | mở hr.leave,hr.leave |

### `action_toggle_pow_timesheet_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:126 | Không | - | - | - | - | - | Only users that are granted with the access group '%s' will be able to execute this action. | ref hr_holidays.group_hr_holidays_user; gọi _toggle_pow_timesheet_required |

### `action_view_pow_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:133 | Không | - | - | - | - | - | - | - |

### `action_view_pow_timesheet_candidates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_leave.py:138 | Không | - | - | - | - | - | - | gọi _get_pow_timesheet_candidates_domain |

### `add_follower`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:907 | Không | - | - | - | - | - | - | gọi message_subscribe |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1048 | Có | 1/1 | - | - | - | - | A time off cannot be duplicated. | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:76 | Có | 0/7 | holiday_status_id, request_date_from, request_date_to, request_unit_custom, state | - | - | - | - | gọi _default_get_request_dates |

### `format_date_range_to_string`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:89 | Không | - | - | - | - | - | - | - |

### `gantt_unavailability`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays_gantt | Tùy chỉnh Xboss | models/hr_leave.py:156 | Không | - | - | - | - | - | - | - |

### `get_unusual_days`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1727 | Không | - | - | - | - | 1 | - | - |

### `message_subscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1718 | Có | 0/1 | - | - | - | 1 | - | - |

### `onchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:898 | Có | 1/0 | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_leave.py:1042 | Có | 1/0 | - | - | - | - | - | gọi _force_cancel |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_hr_holidays | models/hr_leave.py:91 | `HolidaysRequest` | `write` | `write` | hr.leave |
| cc1_hr_holidays | models/hr_leave.py:92 | `HolidaysRequest` | `unlink` | `unlink` | hr.leave |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_leave_action_new_request | Dashboard | calendar,tree,form,activity | [('user_id', '=', uid), ('employee_id.company_id', 'in', allowed_company_ids)] | {'short_name': 1, 'search_default_active_time_off': 1} | hr_holidays |
| hr_leave_action_my_request | Time Off Request | form | - | - | hr_holidays |
| hr_leave_action_my | My Time Off | tree,form,kanban,activity | [('user_id', '=', uid)] | {} | hr_holidays |
| hr_leave_action_action_approve_department | All Time Off | tree,kanban,form,calendar,activity | ['\|', '\|', '\|', '\|', ('employee_id.company_id', 'in', allowed_company_ids),                                     '&', ('multi_employee', '=', True),                                     '&', ('state | {             'search_default_waiting_for_me': 1,             'search_default_waiting_for_me_manager': 2,             'hide_employee_name': 1,             'holiday_status_display_name': False} | hr_holidays |
| hr_leave_action_holiday_allocation_id | Time Off | tree,kanban,form,calendar,activity | - | {             'hide_employee_name': 1,             'holiday_status_display_name': False} | hr_holidays |
| hr_leave_action_action_department | Time Off Analysis | graph,pivot | [('holiday_type','=','employee')] | {             'search_default_department_id': [active_id],             'default_department_id': active_id} | hr_holidays |
| action_hr_available_holidays_report | Time Off Analysis | tree,graph,pivot,calendar,form | [('active', '=', True), ('active_employee','=',True)] | {'search_default_filter_date_from': 1, 'search_default_group_employee': 1, 'search_default_group_type': 1} | hr_holidays |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_leave_menu_new_request | - | menu_hr_holidays_my_leaves | - | hr_holidays |
| hr_leave_menu_my | - | menu_hr_holidays_my_leaves | - | hr_holidays |
| menu_open_department_leave_approve | Time Off | menu_hr_holidays_management | - | hr_holidays |
| menu_hr_available_holidays_report_tree | by Employee | menu_hr_holidays_report | - | hr_holidays |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| hr_leave_cron_cancel_invalid | Time Off: Cancel invalid leaves | 1 days | - | model._cancel_invalid_leaves() | hr_holidays |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_manager_approval | Manager Approval | code | model_hr_leave | hr_holidays |
| action_hr_approval | HR Approval | code | model_hr_leave | hr_holidays |
| action_server_toggle_pow_timesheet_required | Toggle PoW Timesheet Requirement | code | model_hr_leave | xb_hr_payroll_timesheet_wfh |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_leave_rule_employee | Time Off base.group_user read | [('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_rule_employee_update | Time Off base.group_user create/write | [             ('holiday_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', 'not in', ['validate',  | ['base.group_user'] | {'read': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_rule_employee_unlink | Time Off base.group_user unlink | [('employee_id.user_id', '=', user.id), ('state', 'in', ['draft', 'confirm', 'validate1'])] | ['base.group_user'] | {'read': 'False', 'write': 'False', 'create': 'False', 'unlink': 'True'} | hr_holidays |
| hr_leave_rule_responsible_read | Time Off Responsible read | [                 ('employee_id.leave_manager_id', '=', user.id),         ] | ['hr_holidays.group_hr_holidays_responsible'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_rule_responsible_update | Time Off Responsible create/write | [             ('holiday_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', '!=', 'validate'),      | ['hr_holidays.group_hr_holidays_responsible'] | {'read': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_rule_user_read | Time Off All Approver read | [(1, '=', 1)] | ['hr_holidays.group_hr_holidays_user'] | {'write': 'True', 'create': 'True', 'unlink': 'True'} | hr_holidays |
| hr_leave_rule_officer_update | Time Off All Approver create/write | [             ('holiday_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', '!=', 'validate'),      | ['hr_holidays.group_hr_holidays_user'] | {'read': 'False', 'unlink': 'False'} | hr_holidays |
| hr_leave_rule_manager | Time Off Administrator | [(1, '=', 1)] | ['group_hr_holidays_manager'] | - | hr_holidays |
| hr_leave_rule_multicompany | Time Off: multi company global rule | [('company_id', 'in', company_ids)] | - | - | hr_holidays |
| hr_leave_rule_employee_manager | Time Off base.group_user manager read | [('employee_id.parent_id.user_id', '=', user.id)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_holidays |
| hr_leave_rule_follower | Time Off base.group_user follower read | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_holidays |
| hr_leave_rule_follower | CC1: Time Off Follower | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |
| hr_leave_rule_department_manager | CC1: Time Off Department Manager | [('employee_id.department_manager_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |
| hr_leave_rule_department_sub_manager | CC1: Time Off Department Sub Manager | [('department_id.sub_manager_ids.user_id', 'in', user.ids)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_holidays.group_hr_holidays_manager` | RWCD | hr_holidays |
| `hr_holidays.group_hr_holidays_user` | RWCD | hr_holidays |
| `base.group_user` | RWCD | hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_holidays.group_hr_holidays_responsible` | Time Off Responsible | base.group_user |
| `hr_holidays.group_hr_holidays_user` | Officer: Manage all requests | hr_holidays.group_hr_holidays_responsible |
| `hr_holidays.group_hr_holidays_manager` | Administrator | hr_holidays.group_hr_holidays_user |
| `project.base.group_user` | - | group_project_milestone |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_work_entry_holidays/models/hr_leave.py:10 _cancel_work_entry_conflict | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | cc1_hr_holidays/models/hr_leave.py:91 | Gán thay hàm HolidaysRequest.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_hr_holidays/models/hr_leave.py:92 | Gán thay hàm HolidaysRequest.unlink = unlink: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | cc1_hr_holidays/models/hr_leave.py:37 _compute_description | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_holidays/models/hr_leave.py:131 _adjust_dates | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_holidays/models/hr_leave.py:10 _cancel_work_entry_conflict | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance_holiday/models/hr_leave.py:7 _regen_work_entries | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_project_timesheet_leave/models/hr_leave.py:18 _timesheet_prepare_line_values | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:59 _get_pow_timesheet_candidates_domain | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:72 _match_timesheet_for_pow | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:126 action_toggle_pow_timesheet_required | Tham chiếu cứng: hr_holidays.group_hr_holidays_user |
| sudo | Trung bình | cc1_hcm/models/hr_leave.py:19 _check_verified_work_log | Chạy quyền hệ thống (1 chỗ) |
| todo_debug | Thấp | xb_hr_holidays/models/hr_leave.py:22 _compute_has_mandatory_day | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_leave.py:8 | Trường payslip_status không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:11 | Trường pow_timesheet_ids không có trên view nào đã quét |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:9 _default_get_request_dates | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:37 _compute_description | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:15 _compute_state | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:128 _compute_date_from_to | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:228 _compute_from_holiday_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:22 _compute_has_mandatory_day | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:196 _get_duration | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:47 _check_mandatory_day | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:66 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:25 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_leave.py:9 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:92 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_leave.py:14 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/hr_leave.py:143 _get_employees_from_holiday_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:30 action_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:115 action_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll_timesheet_wfh/models/hr_leave.py:121 action_refuse | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_holidays/models/hr_leave.py:19 activity_update | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_holidays/models/hr_leave.py:10 _cancel_work_entry_conflict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_holiday/models/hr_leave.py:7 _regen_work_entries | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project_timesheet_leave/models/hr_leave.py:18 _timesheet_prepare_line_values | Ghi đè hàm chuẩn Odoo |
