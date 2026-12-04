# Hồ sơ kỹ thuật: `hr.overtime.plan`

Mô tả: Overtime Plan  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Overtime Plan, _rec_name=name, _check_company_auto=True

## Số liệu

- Trường: 52 (Xboss 52, chuẩn bị sửa 0)
- Hàm: 67 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 9 (Xboss 9); báo cáo 1; cron 0; record rule 6
- Phát hiện: {'Cao': 1, 'Trung bình': 19, 'Thấp': 14, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_overtime | Tùy chỉnh Xboss | define | models/hr_overtime_plan.py:12 |
| xb_hr_overtime_attendance | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:4 |
| xb_hr_overtime_timesheet | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:4 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:5 |
| xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:4 |
| xb_hr_overtime_timesheet_attendance | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:4 |
| cc1_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:9 |
| cc1_planning_overtime | Tùy chỉnh Xboss | extend | models/hr_overtime_plan.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Plan Mode | `plan_mode` | Selection | Tùy chỉnh Xboss | - | - | employee | - | `employee` = By Employee; `company` = By Company; `department` = By Department; `category` = By Employee Tag | xb_hr_overtime:25 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_hr_overtime:31 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | False | lambda self: self._default_state() | - | `draft` = To Submit; `confirm` = To Approve; `refuse` = Refused; `validate` = Approved; `cancel` = Cancelled | xb_hr_overtime:32 | - |
| - | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_resource_calendar_id` (lưu) | resource.calendar | xb_hr_overtime:44 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_id` (lưu) | res.company | xb_hr_overtime:45 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_hr_overtime:46 | - |
| - | `tz_mismatch` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_tz_mismatch` | - | xb_hr_overtime:47 | - |
| - | `tz` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_tz` | `_tz_get` | xb_hr_overtime:48 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_department_id` (lưu) | hr.department | xb_hr_overtime:49 | - |
| Employees | `public_employee_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_public_emloyees` (lưu) | hr.employee.public | xb_hr_overtime:51 | - |
| Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_from_plan_mode` (lưu) | hr.employee | xb_hr_overtime:54 | - |
| Exclude Employees | `exclude_employee_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_exclude_employee_ids` (lưu) | hr.employee | xb_hr_overtime:57 | - |
| - | `all_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_employees` | hr.employee | xb_hr_overtime:62 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_employee_ids` (lưu) | hr.employee | xb_hr_overtime:63 | - |
| Employee Active | `active_employee` | Boolean | Tùy chỉnh Xboss | - | - | - | related `employee_id.active` | - | xb_hr_overtime:67 | - |
| Employee Company | `employee_company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id` | - | xb_hr_overtime:68 | - |
| - | `multi_employee` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_from_employee_ids` (lưu) | - | xb_hr_overtime:69 | - |
| Employee Tag | `category_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_plan_mode` (lưu) | hr.employee.category | xb_hr_overtime:72 | - |
| Company Mode | `mode_company_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_plan_mode` (lưu) | res.company | xb_hr_overtime:75 | - |
| Approver | `approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_overtime:78 | - |
| Can reset | `can_reset` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_reset` | - | xb_hr_overtime:81 | - |
| Can Approve | `can_approve` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_approve` | - | xb_hr_overtime:82 | - |
| Can Cancel | `can_cancel` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_cancel` | - | xb_hr_overtime:83 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_hr_overtime:85 | - |
| Reason | `reason_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.overtime.reason | xb_hr_overtime:87 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.context_today | - | - | xb_hr_overtime:91 | - |
| Start Time | `time_start` | Float | Tùy chỉnh Xboss | True | - | 0.0 | - | - | xb_hr_overtime:92 | - |
| End Time | `time_end` | Float | Tùy chỉnh Xboss | True | - | 0.01 | - | - | xb_hr_overtime:94 | - |
| Start Date | `date_start` | Datetime | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_start` (lưu) | - | xb_hr_overtime:97 | - |
| End Date | `date_end` | Datetime | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_end` (lưu) | - | xb_hr_overtime:101 | - |
| Force Recognition Mode | `recognition_mode` | Selection | Tùy chỉnh Xboss | - | - | - | - | `OVERTIME_RECOGNITION_MODE` | xb_hr_overtime:105 | xb_hr_overtime_attendance, xb_hr_overtime_timesheet, xb_hr_overtime_timesheet_attendance |
| Can Recognize | `can_recognize` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_recognize` | - | xb_hr_overtime:110 | - |
| Contract | `contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_id` (lưu) | hr.contract | xb_hr_overtime:113 | - |
| No Contract Warning Text | `no_contract_warning_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_no_contract_warning_text` | - | xb_hr_overtime:115 | - |
| Plan Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_line_ids` (lưu) | hr.overtime.plan.line | xb_hr_overtime:116 | - |
| Planned Hours | `planned_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_planned_hours` (lưu) | - | xb_hr_overtime:120 | - |
| Planned Overtime Pay | `planned_overtime_pay` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_planned_overtime_pay` (lưu) | - | xb_hr_overtime:122 | - |
| Actual Overtime Hours | `actual_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_hours` (lưu) | - | xb_hr_overtime:125 | - |
| Actual Overtime Pay | `actual_overtime_pay` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_overtime_pay` (lưu) | - | xb_hr_overtime:129 | - |
| Included in Non-Draft Payslip | `has_non_draft_payslips` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_non_draft_payslips` | - | xb_hr_overtime:133 | - |
| Readonly | `readonly` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_read_only` | - | xb_hr_overtime:135 | - |
| Mismatched Contracts | `mismatched_contract_employee_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_line_ids` (lưu) | hr.employee | xb_hr_overtime:136 | - |
| Matched Attendance Hours | `matched_attendance_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_matched_attendance_hours` (lưu) | - | xb_hr_overtime_attendance:8 | - |
| - | `timesheet_match_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | overtime.plan.line.timesheet.match | xb_hr_overtime_timesheet:8 | - |
| Related Timesheet Entries | `timesheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_timesheet_ids` (lưu) | account.analytic.line | xb_hr_overtime_timesheet:9 | - |
| Matched Timesheet Hours | `matched_timesheet_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_matched_timesheet_hours` (lưu) | - | xb_hr_overtime_timesheet:11 | - |
| Project | `for_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_hr_overtime_timesheet:14 | - |
| - | `project_required` | Boolean | Tùy chỉnh Xboss | - | - | - | related `reason_id.project_required` | - | xb_hr_overtime_timesheet:15 | - |
| Tasks | `project_task_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_project_task_ids` (lưu) | project.task | xb_hr_overtime_timesheet:16 | - |
| Projects | `project_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_project_ids` (lưu) | project.project | xb_hr_overtime_timesheet:18 | - |
| Approval Await Timesheet Entries | `approval_await_timesheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_need_timesheets_approval` | account.analytic.line | xb_hr_overtime_timesheet_approval:7 | - |
| - | `need_timesheets_approval` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_need_timesheets_approval` | - | xb_hr_overtime_timesheet_approval:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active_employee` | related | employee_id.active | - |
| `actual_hours` | compute | ['recognition_mode', 'line_ids.actual_hours'] | xb_hr_overtime |
| `actual_overtime_pay` | compute | ['line_ids.actual_overtime_pay'] | xb_hr_overtime |
| `all_employee_ids` | compute | ['employee_id', 'employee_ids'] | xb_hr_overtime |
| `approval_await_timesheet_ids` | compute | ['line_ids.approval_await_timesheet_ids', 'line_ids.need_timesheets_approval'] | xb_hr_overtime_timesheet_approval |
| `can_approve` | compute | ['state', 'employee_id', 'department_id'] | xb_hr_overtime |
| `can_cancel` | compute | ['uid', 'state', 'employee_id'] | xb_hr_overtime |
| `can_recognize` | compute | - | xb_hr_overtime |
| `can_reset` | compute | ['state', 'employee_id', 'department_id'] | xb_hr_overtime |
| `category_id` | compute | ['plan_mode'] | xb_hr_overtime |
| `company_id` | compute | ['employee_company_id', 'mode_company_id'] | xb_hr_overtime |
| `contract_id` | compute | ['employee_id', 'date'] | xb_hr_overtime |
| `currency_id` | related | company_id.currency_id | - |
| `date` | field_default | fields.Date.context_today | xb_hr_overtime |
| `date_end` | compute | ['date', 'time_end'] | xb_hr_overtime |
| `date_start` | compute | ['date', 'time_start'] | xb_hr_overtime |
| `department_id` | compute | ['employee_id', 'plan_mode'] | xb_hr_overtime |
| `employee_company_id` | related | employee_id.company_id | - |
| `employee_id` | compute | ['employee_ids'] | xb_hr_overtime |
| `employee_ids` | compute | ['plan_mode'] | xb_hr_overtime |
| `exclude_employee_ids` | compute | ['plan_mode', 'category_id', 'department_id', 'mode_company_id'] | xb_hr_overtime |
| `f` | create_override | - | xb_hr_overtime |
| `has_non_draft_payslips` | compute | - | xb_hr_overtime |
| `line_ids` | compute | ['date_start', 'date_end', 'recognition_mode', 'employee_id', 'employee_ids', 'category_id', 'department_id', 'mode_company_id', 'exclude_employee_ids'] | xb_hr_overtime |
| `matched_attendance_hours` | compute | ['line_ids.matched_attendance_hours'] | xb_hr_overtime_attendance |
| `matched_timesheet_hours` | compute | ['line_ids.matched_timesheet_hours'] | xb_hr_overtime_timesheet |
| `mismatched_contract_employee_ids` | compute | ['date_start', 'date_end', 'recognition_mode', 'employee_id', 'employee_ids', 'category_id', 'department_id', 'mode_company_id', 'exclude_employee_ids'] | xb_hr_overtime |
| `mode_company_id` | compute | ['plan_mode'] | xb_hr_overtime |
| `multi_employee` | compute | ['employee_ids'] | xb_hr_overtime |
| `name` | compute | ['employee_id'] | xb_hr_overtime |
| `need_timesheets_approval` | compute | ['line_ids.approval_await_timesheet_ids', 'line_ids.need_timesheets_approval'] | xb_hr_overtime_timesheet_approval |
| `no_contract_warning_text` | compute | ['mismatched_contract_employee_ids'] | xb_hr_overtime |
| `plan_mode` | field_default | employee | xb_hr_overtime |
| `planned_hours` | compute | ['line_ids.planned_hours'] | xb_hr_overtime |
| `planned_overtime_pay` | compute | ['line_ids.planned_overtime_pay'] | xb_hr_overtime |
| `project_ids` | compute | ['recognition_mode', 'timesheet_ids.project_id', 'for_project_id'] | xb_hr_overtime_timesheet |
| `project_required` | related | reason_id.project_required | - |
| `project_task_ids` | compute | ['timesheet_ids.task_id'] | xb_hr_overtime_timesheet |
| `public_employee_ids` | compute | ['all_employee_ids'] | xb_hr_overtime |
| `readonly` | compute | - | xb_hr_overtime |
| `resource_calendar_id` | compute | ['plan_mode', 'employee_id', 'department_id', 'mode_company_id', 'contract_id'] | xb_hr_overtime |
| `state` | field_default | lambda self: self._default_state() | xb_hr_overtime |
| `time_end` | field_default | 0.01 | xb_hr_overtime |
| `time_start` | field_default | - | xb_hr_overtime |
| `timesheet_ids` | compute | ['timesheet_match_ids.overtime_plan_id'] | xb_hr_overtime_timesheet |
| `tz` | compute | ['resource_calendar_id.tz'] | xb_hr_overtime |
| `tz_mismatch` | compute | ['tz', 'uid'] | xb_hr_overtime |
| `user_id` | field_default | lambda self: self.env.user | xb_hr_overtime |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | employee_id | xb_hr_overtime/models/hr_overtime_plan.py:154 |
| `resource_calendar_id` | `_compute_resource_calendar_id` | Có | plan_mode, employee_id, department_id, mode_company_id, contract_id | xb_hr_overtime/models/hr_overtime_plan.py:213 |
| `company_id` | `_compute_company_id` | Có | employee_company_id, mode_company_id | xb_hr_overtime/models/hr_overtime_plan.py:236 |
| `tz_mismatch` | `_compute_tz_mismatch` | Không | tz, uid | xb_hr_overtime/models/hr_overtime_plan.py:226 |
| `tz` | `_compute_tz` | Không | resource_calendar_id.tz | xb_hr_overtime/models/hr_overtime_plan.py:231 |
| `department_id` | `_compute_department_id` | Có | employee_id, plan_mode | xb_hr_overtime/models/hr_overtime_plan.py:244 |
| `public_employee_ids` | `_compute_public_emloyees` | Có | all_employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:187 |
| `employee_ids` | `_compute_from_plan_mode` | Có | plan_mode | xb_hr_overtime/models/hr_overtime_plan.py:162 |
| `exclude_employee_ids` | `_compute_exclude_employee_ids` | Có | plan_mode, category_id, department_id, mode_company_id | xb_hr_overtime/models/hr_overtime_plan.py:201 |
| `all_employee_ids` | `_compute_all_employees` | Không | employee_id, employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:196 |
| `employee_id` | `_compute_from_employee_ids` | Có | employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:255 |
| `multi_employee` | `_compute_from_employee_ids` | Có | employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:255 |
| `category_id` | `_compute_from_plan_mode` | Có | plan_mode | xb_hr_overtime/models/hr_overtime_plan.py:162 |
| `mode_company_id` | `_compute_from_plan_mode` | Có | plan_mode | xb_hr_overtime/models/hr_overtime_plan.py:162 |
| `can_reset` | `_compute_can_reset` | Không | state, employee_id, department_id | xb_hr_overtime/models/hr_overtime_plan.py:279 |
| `can_approve` | `_compute_can_approve` | Không | state, employee_id, department_id | xb_hr_overtime/models/hr_overtime_plan.py:289 |
| `can_cancel` | `_compute_can_cancel` | Không | uid, state, employee_id | xb_hr_overtime/models/hr_overtime_plan.py:300 |
| `date_start` | `_compute_date_start` | Có | date, time_start | xb_hr_overtime/models/hr_overtime_plan.py:355 |
| `date_end` | `_compute_date_end` | Có | date, time_end | xb_hr_overtime/models/hr_overtime_plan.py:375 |
| `can_recognize` | `_compute_can_recognize` | Không | - | xb_hr_overtime/models/hr_overtime_plan.py:490 |
| `contract_id` | `_compute_contract_id` | Có | employee_id, date | xb_hr_overtime/models/hr_overtime_plan.py:264 |
| `no_contract_warning_text` | `_compute_no_contract_warning_text` | Không | mismatched_contract_employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:399 |
| `line_ids` | `_compute_line_ids` | Có | date_start, date_end, recognition_mode, employee_id, employee_ids, category_id, department_id, mode_company_id, exclude_employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:435 |
| `planned_hours` | `_compute_planned_hours` | Có | line_ids.planned_hours | xb_hr_overtime/models/hr_overtime_plan.py:471 |
| `planned_overtime_pay` | `_compute_planned_overtime_pay` | Có | line_ids.planned_overtime_pay | xb_hr_overtime/models/hr_overtime_plan.py:476 |
| `actual_hours` | `_compute_actual_hours` | Có | recognition_mode, line_ids.actual_hours | xb_hr_overtime/models/hr_overtime_plan.py:481 |
| `actual_overtime_pay` | `_compute_actual_overtime_pay` | Có | line_ids.actual_overtime_pay | xb_hr_overtime/models/hr_overtime_plan.py:486 |
| `has_non_draft_payslips` | `_compute_has_non_draft_payslips` | Không | - | xb_hr_overtime/models/hr_overtime_plan.py:494 |
| `readonly` | `_compute_read_only` | Không | - | xb_hr_overtime/models/hr_overtime_plan.py:501 |
| `mismatched_contract_employee_ids` | `_compute_line_ids` | Có | date_start, date_end, recognition_mode, employee_id, employee_ids, category_id, department_id, mode_company_id, exclude_employee_ids | xb_hr_overtime/models/hr_overtime_plan.py:435 |
| `matched_attendance_hours` | `_compute_matched_attendance_hours` | Có | line_ids.matched_attendance_hours | xb_hr_overtime_attendance/models/hr_overtime_plan.py:11 |
| `timesheet_ids` | `_compute_timesheet_ids` | Có | timesheet_match_ids.overtime_plan_id | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:27 |
| `matched_timesheet_hours` | `_compute_matched_timesheet_hours` | Có | line_ids.matched_timesheet_hours | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:22 |
| `project_task_ids` | `_compute_project_task_ids` | Có | timesheet_ids.task_id | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:32 |
| `project_ids` | `_compute_project_ids` | Có | recognition_mode, timesheet_ids.project_id, for_project_id | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:37 |
| `approval_await_timesheet_ids` | `_compute_need_timesheets_approval` | Không | line_ids.approval_await_timesheet_ids, line_ids.need_timesheets_approval | xb_hr_overtime_timesheet_approval/models/hr_overtime_plan.py:13 |
| `need_timesheets_approval` | `_compute_need_timesheets_approval` | Không | line_ids.approval_await_timesheet_ids, line_ids.need_timesheets_approval | xb_hr_overtime_timesheet_approval/models/hr_overtime_plan.py:13 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_date` | date_start, date_end, employee_id | An employee already created overtime plan which overlaps with this period:%s; You've already created overtime plan which overlaps with this period: %s  | cc1_hr_overtime/models/hr_overtime_plan.py:13 |
| `_check_line_ids` | line_ids | This modification is not allowed in the current state. | xb_hr_overtime/models/hr_overtime_plan.py:810 |
| SQL `type_value` | CHECK((plan_mode='employee' AND (employee_id IS NOT NULL OR multi_employee IS TRUE)) or (plan_mode='company' AND mode_company_id IS NOT NULL) or (plan_mode='category' AND category_id IS NOT NULL) or ( | The employee, department, company or employee category of this plan is missing. Please make sure that your user login is linked to an employee. | xb_hr_overtime/models/hr_overtime_plan.py:12 |
| SQL `times_check` | CHECK (time_start < time_end) | The Start Time must be anterior to the End Time. | xb_hr_overtime/models/hr_overtime_plan.py:12 |
| SQL `time_start_check` | CHECK (time_start >= 0 and time_start < 24) | The Start Time must be greater than or equal to 0 and less than 24. | xb_hr_overtime/models/hr_overtime_plan.py:12 |
| SQL `time_start_check` | CHECK (time_end > 0 and time_end <= 24) | The End Time must be greater than 0 and less than or equal to 24. | xb_hr_overtime/models/hr_overtime_plan.py:12 |
| SQL `date_check` | CHECK (date_start < date_end) | The Start Date must be anterior to the End Date. | xb_hr_overtime/models/hr_overtime_plan.py:12 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | id == False or state != 'draft' | - | - | xb_hr_overtime |
| Validate | `action_validate` | object | state != 'confirm' | xb_hr_overtime.group_overtime_officer | - | xb_hr_overtime |
| Refuse | `action_refuse` | object | not can_approve or state not in ('confirm', 'validate1', 'validate') | - | - | xb_hr_overtime |
| Cancel | `action_cancel` | object | not can_cancel or state == 'cancel' | - | - | xb_hr_overtime |
| Mark as Draft | `action_draft` | object | not can_reset or state not in ['confirm', 'refuse'] | - | - | xb_hr_overtime |
| Reload | `action_recompute_plan_lines` | object | readonly | - | This action will recompute related contracts and remove existing lines before generating new ones for the table below. Are you sure to proceed? | xb_hr_overtime |
| Match Timesheet | `action_match_timesheet_entries` | object | timesheet_match_ids | base.group_no_one | - | xb_hr_overtime_timesheet |
| Rematch Timesheet | `action_match_timesheet_entries` | object | not timesheet_match_ids | base.group_no_one | - | xb_hr_overtime_timesheet |
| View approval await entries | `action_view_approval_await_timesheets` | object | - | - | - | xb_hr_overtime_timesheet_approval |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:509 | Có | 2/2 | state | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_overtime_plan.py:17 | Có | 1/0 | - | - | - | - | - | gọi _check_payslip_state |
| 3 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:164 | Có | 0/2 | - | - | - | - | - | gọi _check_limit_hours_per_day_overtime |

### `_check_date`
Decorator: `api.constrains('date_start', 'date_end', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:746 | Không | - | - | - | - | 1 | An employee already created overtime plan which overlaps with this period:%s; You've already created overtime plan which overlaps with this period: %s  | - |
| 2 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:13 | Có | 3/0 | - | - | - | 1 | An employee already created overtime plan which overlaps with this period:%s; You've already created overtime plan which overlaps with this period: %s  | - |

### `_get_employee_public_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:326 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:79 | Có | 0/2 | - | - | - | - | - | - |

### `action_resolve_contract_mismatch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:824 | Không | - | - | - | - | 2 | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_overtime_plan.py:8 | Có | 1/0 | - | - | - | 1 | You may not be able to resolve mismatch contract while overtime plan line %s still referred by the payslip '%s' which is not in draft state. Please have the payslip set to draft first. | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:711 | Có | 1/0 | f | tạo ? | - | - | - | gọi _get_compute_required_fields |
| 2 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:158 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `get_is_off_day`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:86 | Không | - | - | - | - | 1 | - | - |
| 2 | cc1_planning_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:12 | Có | 3/0 | - | - | - | 2 | - | - |

### `_action_user_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:597 | Không | - | - | - | - | - | This overtime plan cannot be canceled. | gọi _force_cancel |

### `_check_approval_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:614 | Không | - | - | - | - | - | Only an Overtime Manager can reset a refused plan.; Only an Overtime Manager can reset a started plan.; Only an Overtime Manager can reset other people plans.; Only an Overtime Officer or Manager can  | - |

### `_check_limit_hours_per_day_overtime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:94 | Không | - | - | - | - | 3 | According to regulations,  | gọi get_is_off_day |

### `_check_line_ids`
Decorator: `api.constrains('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:810 | Không | - | - | - | - | - | This modification is not allowed in the current state. | - |

### `_check_payslip_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_overtime_plan.py:22 | Không | - | - | - | - | 1 | You cannot cancel an overtime plan '%s' while it still has a reference to the payslip '%s' which is not in draft status. Please have the payslip set to draft first. | - |

### `_compute_actual_hours`
Decorator: `api.depends('recognition_mode', 'line_ids.actual_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:481 | Không | - | actual_hours | - | - | - | - | - |

### `_compute_actual_overtime_pay`
Decorator: `api.depends('line_ids.actual_overtime_pay')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:486 | Không | - | actual_overtime_pay | - | - | - | - | - |

### `_compute_all_employees`
Decorator: `api.depends('employee_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:196 | Không | - | all_employee_ids | - | - | - | - | - |

### `_compute_can_approve`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:289 | Không | - | can_approve | - | - | - | - | - |

### `_compute_can_cancel`
Decorator: `api.depends_context('uid')`, `api.depends('state', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:300 | Không | - | can_cancel | - | - | - | - | - |

### `_compute_can_recognize`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:490 | Không | - | can_recognize | - | - | - | - | - |

### `_compute_can_reset`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:279 | Không | - | can_reset | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('employee_company_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:236 | Không | - | company_id | - | - | - | - | - |

### `_compute_contract_id`
Decorator: `api.depends('employee_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:264 | Không | - | contract_id | - | - | 1 | - | - |

### `_compute_date_end`
Decorator: `api.depends('date', 'time_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:375 | Không | - | date_end | - | - | - | - | - |

### `_compute_date_start`
Decorator: `api.depends('date', 'time_start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:355 | Không | - | date_start | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id', 'plan_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:244 | Không | - | department_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('employee_id', 'date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:333 | Không | - | - | - | - | - | - | - |

### `_compute_exclude_employee_ids`
Decorator: `api.depends('plan_mode', 'category_id', 'department_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:201 | Không | - | exclude_employee_ids | - | - | - | - | - |

### `_compute_from_employee_ids`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:255 | Không | - | employee_id, multi_employee | - | - | - | - | - |

### `_compute_from_plan_mode`
Decorator: `api.depends('plan_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:162 | Không | - | category_id, employee_ids, mode_company_id | - | - | - | - | - |

### `_compute_has_non_draft_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:494 | Không | - | has_non_draft_payslips | - | - | - | - | - |

### `_compute_line_ids`
Decorator: `api.depends('date_start', 'date_end', 'recognition_mode', 'employee_id', 'employee_ids', 'category_id', 'department_id', 'mode_company_id', 'exclude_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:435 | Không | - | line_ids, mismatched_contract_employee_ids | - | - | - | - | gọi _get_employees |

### `_compute_matched_attendance_hours`
Decorator: `api.depends('line_ids.matched_attendance_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_attendance | Tùy chỉnh Xboss | models/hr_overtime_plan.py:11 | Không | - | matched_attendance_hours | - | - | - | - | - |

### `_compute_matched_timesheet_hours`
Decorator: `api.depends('line_ids.matched_timesheet_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:22 | Không | - | matched_timesheet_hours | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:154 | Không | - | name | - | - | - | - | - |

### `_compute_need_timesheets_approval`
Decorator: `api.depends('line_ids.approval_await_timesheet_ids', 'line_ids.need_timesheets_approval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | models/hr_overtime_plan.py:13 | Không | - | approval_await_timesheet_ids, need_timesheets_approval | - | - | - | - | - |

### `_compute_no_contract_warning_text`
Decorator: `api.depends('mismatched_contract_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:399 | Không | - | no_contract_warning_text | - | - | - | - | - |

### `_compute_planned_hours`
Decorator: `api.depends('line_ids.planned_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:471 | Không | - | planned_hours | - | - | - | - | - |

### `_compute_planned_overtime_pay`
Decorator: `api.depends('line_ids.planned_overtime_pay')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:476 | Không | - | planned_overtime_pay | - | - | - | - | - |

### `_compute_project_ids`
Decorator: `api.depends('recognition_mode', 'timesheet_ids.project_id', 'for_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:37 | Không | - | project_ids | - | - | - | - | - |

### `_compute_project_task_ids`
Decorator: `api.depends('timesheet_ids.task_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:32 | Không | - | project_task_ids | - | - | - | - | - |

### `_compute_public_emloyees`
Decorator: `api.depends('all_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:187 | Không | - | public_employee_ids | - | - | - | - | - |

### `_compute_read_only`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:501 | Không | - | readonly | - | - | - | - | - |

### `_compute_resource_calendar_id`
Decorator: `api.depends('plan_mode', 'employee_id', 'department_id', 'mode_company_id', 'contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:213 | Không | - | resource_calendar_id | - | - | - | - | - |

### `_compute_timesheet_ids`
Decorator: `api.depends('timesheet_match_ids.overtime_plan_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:27 | Không | - | timesheet_ids | - | - | - | - | - |

### `_compute_tz`
Decorator: `api.depends('resource_calendar_id.tz')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:231 | Không | - | tz | - | - | - | - | - |

### `_compute_tz_mismatch`
Decorator: `api.depends('tz')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:226 | Không | - | tz_mismatch | - | - | - | - | - |

### `_default_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:19 | Không | - | - | - | - | - | - | - |

### `_default_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:22 | Không | - | - | - | - | - | - | - |

### `_force_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:604 | Không | - | - | - | - | 1 | - | message_post |

### `_get_compute_required_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:736 | Không | - | - | - | - | - | - | - |

### `_get_employee_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:316 | Không | - | - | - | - | - | - | - |

### `_get_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:410 | Không | - | - | - | - | 1 | - | - |

### `_get_fields_to_trigger_match_update`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:506 | Không | - | - | - | - | - | - | - |

### `_get_responsibles_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:649 | Không | - | - | - | - | - | - | - |

### `_inverse_public_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:191 | Không | - | employee_ids | - | - | - | - | - |

### `_match_timesheet_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:44 | Không | - | - | - | - | - | - | - |

### `_message_auto_subscribe_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:722 | Có | 0/3 | - | - | - | 1 | - | nuốt lỗi |

### `_recognize_actual_overtime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:50 | Có | 0/1 | - | - | - | - | - | gọi _match_timesheet_entries |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:541 | Không | - | - | - | - | - | - | mở hr.overtime.plan.cancel |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:535 | Không | - | state | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:556 | Không | - | approver_id, state | - | - | - | Overtime Plan state must be "Refused" or "To Approve" in order to be reset to draft. | gọi activity_update,write |

### `action_match_timesheet_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet | Tùy chỉnh Xboss | models/hr_overtime_plan.py:47 | Không | - | - | - | - | - | - | gọi _match_timesheet_entries |

### `action_recompute_plan_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:818 | Không | - | - | - | - | 2 | - | - |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:582 | Không | - | approver_id, state | - | - | - | Overtime Plan must be confirmed or validated in order to refuse it. | message_post; gọi activity_update,write |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:567 | Không | - | approver_id, state | - | - | - | Overtime Plan must be confirmed in order to approve it. | gọi write |

### `action_view_approval_await_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | models/hr_overtime_plan.py:18 | Không | - | - | - | - | - | - | - |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:662 | Không | - | - | - | - | 1 | - | ref xb_hr_overtime.mail_act_overtime_plan_approval,xb_hr_overtime.model_hr_overtime_plan; activity_feedback,activity_unlink |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:312 | Không | - | - | - | - | - | Duplicating an overtime plan is not allowed. | **ghi đè không super** |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_overtime_plan.py:306 | Có | 1/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_overtime_plan | Overtime Plan | tree,kanban,form,calendar | - | - | xb_hr_overtime |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_overtime_plan | Planning | hr_overtime_planning | xb_hr_overtime.group_overtime_team_approval | xb_hr_overtime |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_print_overtime_cost_sheet | Print Overtime Cost Sheet | controller | cc1_hr_overtime.overtime_cost_sheet_template | - | cc1_hr_overtime |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_resolve_contract_mismatch | Resolve Contract Mismatch | code | model_hr_overtime_plan | xb_hr_overtime |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_overtime_plan_personal_rule | Overtime Plan - Personal | [('employee_ids.user_id','=',user.id)] | ['base.group_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_overtime |
| hr_overtime_plan_follower_rule | Overtime Plan - Follower | [('message_follower_ids.partner_id', 'in', [user.partner_id.id])] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_overtime |
| hr_overtime_plan_team_lead_rule | Overtime Plan - Team Lead | [             	'\|',             	('user_id', '=', user.id),             	('public_employee_ids.overtime_manager_id', '=', user.id)             	] | ['xb_hr_overtime.group_overtime_team_approval'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_overtime |
| hr_overtime_plan_ot_officer_rule | Overtime Plan Line - Overtime Officer | [(1,'=',1)] | ['xb_hr_overtime.group_overtime_officer'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_overtime |
| hr_overtime_plan_multi_company_rule | Overtime Plan Multi-Company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_overtime |
| hr_overtime_plan_department_manager_rule | Overtime Plan - Department Manager | [ 				'\|', 				('public_employee_ids.department_manager_id.user_id','=',user.id), 				('public_employee_ids.department_parent_manager_id.user_id','=',user.id) 			] | ['base.group_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | cc1_hr_overtime |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_hr_overtime |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `project.base.group_user` | - | group_project_milestone |
| `xb_hr_overtime.group_overtime_team_approval` | Overtime Team Approval | base.group_user |
| `xb_hr_overtime.group_overtime_officer` | Officer | hr.group_hr_user, xb_hr_overtime.group_overtime_team_approval |
| `xb_hr_overtime_attendance.xb_hr_overtime.group_overtime_officer` | - | hr_attendance.group_hr_attendance_officer |
| `xb_hr_overtime_timesheet.xb_hr_overtime.group_overtime_team_approval` | - | hr_timesheet.group_hr_timesheet_approver |
| `xb_hr_overtime_timesheet.xb_hr_overtime.group_overtime_officer` | - | hr_timesheet.group_timesheet_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_overtime/models/hr_overtime_plan.py:312 copy | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:264 _compute_contract_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:410 _get_employees | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:604 _force_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:662 activity_update | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:662 activity_update | Tham chiếu cứng: xb_hr_overtime.mail_act_overtime_plan_approval, xb_hr_overtime.model_hr_overtime_plan |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:722 _message_auto_subscribe_followers | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:722 _message_auto_subscribe_followers | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:746 _check_date | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_overtime/models/hr_overtime_plan.py:13 _check_date | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:818 action_recompute_plan_lines | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_overtime/models/hr_overtime_plan.py:824 action_resolve_contract_mismatch | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_overtime_payroll/models/hr_overtime_plan.py:8 action_resolve_contract_mismatch | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime_payroll/models/hr_overtime_plan.py:22 _check_payslip_state | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_overtime/models/hr_overtime_plan.py:86 get_is_off_day | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_planning_overtime/models/hr_overtime_plan.py:12 get_is_off_day | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_hr_overtime/models/hr_overtime_plan.py:94 _check_limit_hours_per_day_overtime | Chạy quyền hệ thống (3 chỗ) |
| sensitive_button_no_group | Trung bình | xb_hr_overtime/views/hr_overtime_plan_views.xml view_hr_overtime_plan_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_overtime/views/hr_overtime_plan_views.xml view_hr_overtime_plan_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_overtime/views/hr_overtime_plan_views.xml view_hr_overtime_plan_form | Nút Mark as Draft (action_draft) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:649 _get_responsibles_for_approval | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:44 | Trường resource_calendar_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:47 | Trường tz_mismatch không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:48 | Trường tz không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:62 | Trường all_employee_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:67 | Trường active_employee không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:68 | Trường employee_company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:78 | Trường approver_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:85 | Trường user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_overtime_plan.py:136 | Trường mismatched_contract_employee_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:9 | Trường timesheet_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:16 | Trường project_task_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_timesheet/models/hr_overtime_plan.py:18 | Trường project_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_timesheet_approval/models/hr_overtime_plan.py:7 | Trường approval_await_timesheet_ids không có trên view nào đã quét |
