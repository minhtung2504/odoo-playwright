# Hồ sơ kỹ thuật: `hr.payslip`

Mô tả: Pay Slip  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _order=date_to DESC, id DESC, _description=Pay Slip

## Số liệu

- Trường: 99 (Xboss 99, chuẩn bị sửa 0)
- Hàm: 138 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 20 (Xboss 20); báo cáo 4; cron 0; record rule 4
- Phát hiện: {'Cao': 3, 'Trung bình': 27, 'Thấp': 19, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_payslip.py:15 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/hr_payslip.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/hr_payslip.py:5 |
| xb_hr_payroll_attendance | Tùy chỉnh Xboss | extend | models/hr_payslip.py:8 |
| xb_hr_payroll_meal | Tùy chỉnh Xboss | extend | models/hr_payslip.py:6 |
| xb_hr_payroll_planning | Tùy chỉnh Xboss | extend | models/hr_payslip.py:5 |
| xb_hr_timesheet_payroll | Tùy chỉnh Xboss | extend | models/hr_payslip.py:7 |
| xb_portal_hr_payslip | Tùy chỉnh Xboss | extend | models/hr_payslip.py:8 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/hr_payslip.py:5 |
| xb_hr_expense_payroll | Tùy chỉnh Xboss | extend | models/hr_payslip.py:4 |
| xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | extend | models/hr_payslip.py:4 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_payslip.py:5 |
| cc1_hr_payrol_attendance_planning_overtime | Tùy chỉnh Xboss | extend | models/hr_payslip.py:4 |
| cc1_hcm_payslip_report | Tùy chỉnh Xboss | extend | models/hr_payslip.py:6 |
| cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | extend | models/hr_payslip.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| 13th-Month Pay | `thirteen_month_pay` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:29 | - |
| 13th-Month Pay Year | `thirteen_month_pay_year` | Integer | Tùy chỉnh Xboss | - | - | lambda self: self._default_thirteen_month_pay_year() | - | - | xb_hr_payroll:31 | - |
| 13th-Month Pay Incl. Trial | `thirteen_month_pay_include_trial` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:34 | - |
| Payslip Batches | `payslip_run_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payslip.run | xb_hr_payroll:39 | - |
| Salary Cycle | `salary_cycle_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self._default_salary_cycle_id() | compute `_compute_salary_cycle` (lưu) | hr.salary.cycle | xb_hr_payroll:41 | - |
| Payslip Name | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_hr_payroll:47 | - |
| Reference | `number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:49 | - |
| - | `is_payslip_trial` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_payslip_trial` | - | xb_hr_payroll:50 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_from` (lưu) | - | xb_hr_payroll:52 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_to` (lưu) | - | xb_hr_payroll:56 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | False | draft | - | `draft` = Draft; `verify` = Waiting; `done` = Done; `cancel` = Rejected | xb_hr_payroll:59 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company | compute `_compute_company` (lưu) | res.company | xb_hr_payroll:69 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | xb_hr_payroll:73 | - |
| Made Payment Order ?  | `paid` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:74 | - |
| Internal Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:75 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_hr_payroll:78 | - |
| Contracts | `contract_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | compute `_compute_contracts` (lưu) | hr.contract | xb_hr_payroll:79 | - |
| Contracts Count | `contracts_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_contracts_count` | - | xb_hr_payroll:83 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_job` (lưu) | hr.department | xb_hr_payroll:84 | - |
| Job | `job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_job` (lưu) | hr.job | xb_hr_payroll:85 | - |
| Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_struct` (lưu) | hr.payroll.structure | xb_hr_payroll:86 | - |
| Payslip Inputs | `input_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_input_line_ids` (lưu) | hr.payslip.input | xb_hr_payroll:95 | - |
| Payslip Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.payslip.line | xb_hr_payroll:99 | - |
| Payslip Computation Details | `payslip_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslip_lines_count` | - | xb_hr_payroll:100 | - |
| Details by Salary Rule Category | `details_by_salary_rule_category` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_details_by_salary_rule_category` | hr.payslip.line | xb_hr_payroll:101 | - |
| Cost Lines | `cost_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_cost_lines` | hr.payslip.line | xb_hr_payroll:104 | - |
| Basic Wage | `basic_wage` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_basic` (lưu) | - | xb_hr_payroll:109 | - |
| Gross Salary | `gross_salary` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_gross_salary` (lưu) | - | xb_hr_payroll:110 | - |
| Company Cost | `company_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_cost` (lưu) | - | xb_hr_payroll:111 | - |
| Net Salary | `net_salary` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_net` (lưu) | - | xb_hr_payroll:113 | - |
| Date Confirmed | `date_confirmed` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:114 | - |
| Credit Note | `credit_note` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:117 | - |
| Refund for | `refund_for_payslip_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payslip | xb_hr_payroll:119 | - |
| Refunds | `refund_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip | xb_hr_payroll:121 | - |
| Refunds Count | `refunds_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_refunds_count` | - | xb_hr_payroll:123 | - |
| Contribution History Lines | `hr_payslip_contribution_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_hr_payslip_contribution_line_ids` (lưu) | hr.payslip.contribution.line | xb_hr_payroll:126 | - |
| Calendar Working Hours | `calendar_working_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_calendar_working_days_hours` (lưu) | - | xb_hr_payroll:131 | - |
| Calendar Working Days | `calendar_working_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_calendar_working_days_hours` (lưu) | - | xb_hr_payroll:135 | - |
| Duty Working Hours | `duty_working_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duty_working_days_hours` (lưu) | - | xb_hr_payroll:141 | - |
| Duty Working Days | `duty_working_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duty_working_days_hours` (lưu) | - | xb_hr_payroll:143 | - |
| Total Leave Days | `leave_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_leave_days_hours` | - | xb_hr_payroll:147 | - |
| Total Leave Hours | `leave_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_leave_days_hours` | - | xb_hr_payroll:150 | - |
| Unpaid Leave Days | `unpaid_leave_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_unpaid_leave_days_hours` | - | xb_hr_payroll:153 | - |
| Unpaid Leave Hours | `unpaid_leave_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_unpaid_leave_days_hours` | - | xb_hr_payroll:155 | - |
| Worked Days | `worked_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_worked_days_hours` | - | xb_hr_payroll:159 | - |
| Worked Hours | `worked_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_worked_days_hours` | - | xb_hr_payroll:160 | - |
| Workdays Type | `worked_days_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_worked_days_line_ids` (lưu) | hr.payslip.worked_days | xb_hr_payroll:163 | - |
| Work Entries | `work_entry_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entry_ids` (lưu) | hr.work.entry | xb_hr_payroll:166 | - |
| Work Entries Count | `work_entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entry_count` | - | xb_hr_payroll:169 | - |
| Work Entry is Conflicted | `warning_we_conflict` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_we_warning` | - | xb_hr_payroll:172 | - |
| Work Entry Not Validated | `warning_we_no_validate` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_we_warning` | - | xb_hr_payroll:173 | - |
| Work Entry Does Not Exist | `warning_we_no_exists` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_we_warning` | - | xb_hr_payroll:174 | - |
| Total Dependant | `employee_total_dependant` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_total_dependant` (lưu) | - | xb_hr_payroll:177 | - |
| Personal Income Tax Base | `personal_tax_base` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_personal_tax_base` (lưu) | - | xb_hr_payroll:178 | - |
| Personal Income Tax Policy | `personal_tax_policy` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_personal_tax_policy` (lưu) | `TAX_POLICY` | xb_hr_payroll:179 | - |
| Tax Rule | `personal_tax_rule_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_personal_tax_policy` (lưu) | personal.tax.rule | xb_hr_payroll:180 | - |
| Personal Deduction | `personal_tax_base_deduction` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_get_dependent_deduction` (lưu) | - | xb_hr_payroll:181 | - |
| Dependent Deduction | `dependent_deduction` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_get_dependent_deduction` (lưu) | - | xb_hr_payroll:182 | - |
| Personal Income Tax Details | `payslip_personal_income_tax_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | payslip.personal.income.tax | xb_hr_payroll:183 | - |
| Is Different Tax Rules | `is_different_tax_rule` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_different_tax_rule` | - | xb_hr_payroll:184 | - |
| Employee Contact | `employee_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_partner_id` | res.partner | xb_hr_payroll:187 | - |
| Employee Language | `employee_lang` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_lang` | - | xb_hr_payroll:188 | - |
| Overtime Plan Lines | `overtime_plan_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_plan_line_ids` (lưu) | hr.overtime.plan.line | xb_hr_overtime_payroll:7 | - |
| Overtime Entries Count | `overtime_plan_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_plan_lines_count` | - | xb_hr_overtime_payroll:12 | - |
| Accounting Date | `date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_date` (lưu) | - | xb_hr_payroll_account:15 | - |
| Salary Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self._get_default_journal_id() | compute `_compute_journal_id` (lưu) | account.journal | xb_hr_payroll_account:18 | - |
| Accounting Entry | `move_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_hr_payroll_account:21 | - |
| - | `non_work_contact_alert` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_non_work_contact_alert` | - | xb_hr_payroll_account:22 | - |
| Attendances | `attendance_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_ids` | hr.attendance | xb_hr_payroll_attendance:11 | - |
| Attendance Entries Count | `attendance_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_ids` | - | xb_hr_payroll_attendance:14 | - |
| Total Attendance Hours | `total_attendance_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_attendance_hours` | - | xb_hr_payroll_attendance:15 | - |
| Late Coming Hours | `late_attendance_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:16 | - |
| Early Leave Hours | `early_leave_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:17 | - |
| Late Comings | `late_attendance_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:18 | - |
| Early Leaves | `early_leave_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:19 | - |
| Valid Attendance Hours | `valid_attendance_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:20 | - |
| Missing Check-outs | `missing_checkout_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_params` | - | xb_hr_payroll_attendance:21 | - |
| Meals Count | `meals_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_meals_count` | - | xb_hr_payroll_meal:9 | - |
| HR Meal Order Line | `meal_order_line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.meal.order.line | xb_hr_payroll_meal:10 | - |
| Timesheet | `timesheet_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_timesheet_lines` (lưu) | account.analytic.line | xb_hr_timesheet_payroll:10 | - |
| Timesheet Lines Count | `timesheet_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_timesheet_lines_count` | - | xb_hr_timesheet_payroll:12 | - |
| Timesheet Cost | `timesheet_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_timesheet_cost` (lưu) | - | xb_hr_timesheet_payroll:13 | - |
| Total Timesheet Hours | `total_timesheet_hours` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_total_timesheet_hours` | - | xb_hr_timesheet_payroll:16 | - |
| Portal Access URL | `access_url` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_access_url` | - | xb_portal_hr_payslip:11 | - |
| Access Token | `access_token` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_access_token` (lưu) | - | xb_portal_hr_payslip:12 | - |
| - | `payslip_run_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `payslip_run_id.state` | - | cc1_hcm_payslip:8 | - |
| HR Expenses | `hr_expense_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.expense | xb_hr_expense_payroll:7 | - |
| PoW-Required Time-Off Hours | `pow_required_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_required_hours_days` | - | xb_hr_payroll_timesheet_wfh:7 | - |
| PoW-Required Time-Off Days | `pow_required_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_required_hours_days` | - | xb_hr_payroll_timesheet_wfh:8 | - |
| PoW Timesheet | `pow_timesheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_ids` | account.analytic.line | xb_hr_payroll_timesheet_wfh:9 | - |
| PoW Timesheet Count | `pow_timesheet_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_ids` | - | xb_hr_payroll_timesheet_wfh:12 | - |
| PoW Timesheet Hours | `pow_timesheet_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_duration` | - | xb_hr_payroll_timesheet_wfh:13 | - |
| PoW Timesheet Days | `pow_timesheet_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_duration` | - | xb_hr_payroll_timesheet_wfh:14 | - |
| Missing PoW Hours | `missing_pow_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_duration` | - | xb_hr_payroll_timesheet_wfh:15 | - |
| Missing PoW Days | `missing_pow_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pow_timesheet_duration` | - | xb_hr_payroll_timesheet_wfh:16 | - |
| Is Settlement | `is_settlement` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_hcm_payslip_report_mysign:10 | - |
| Signer | `signer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_hcm_payslip_report_mysign:11 | - |
| Requested Signatures | `sign_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.request | cc1_hcm_payslip_report_mysign:12 | - |
| - | `sign_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sign_request_count` | - | cc1_hcm_payslip_report_mysign:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_token` | compute | - | xb_portal_hr_payslip |
| `access_url` | compute | - | xb_portal_hr_payslip |
| `attendance_count` | compute | - | xb_hr_payroll_attendance |
| `attendance_ids` | compute | - | xb_hr_payroll_attendance |
| `basic_wage` | compute | ['line_ids.total', 'company_id'] | xb_hr_payroll |
| `calendar_working_days` | compute | ['date_from', 'date_to', 'contract_ids'] | xb_hr_payroll_planning |
| `calendar_working_hours` | compute | ['date_from', 'date_to', 'contract_ids'] | xb_hr_payroll_planning |
| `company_cost` | compute | ['line_ids.salary_rule_id.category_id.paid_by_company', 'line_ids.total'] | xb_hr_payroll |
| `company_id` | field_default | lambda self: self.env.company | xb_hr_payroll |
| `company_id` | compute | ['employee_id'] | xb_hr_payroll |
| `contract_ids` | compute | ['employee_id', 'date_from', 'date_to', 'thirteen_month_pay_include_trial'] | xb_hr_payroll |
| `contracts_count` | compute | ['contract_ids'] | xb_hr_payroll |
| `cost_line_ids` | compute | - | xb_hr_payroll |
| `currency_id` | compute | ['contract_ids'] | xb_hr_payroll |
| `date` | compute | ['payslip_run_id.date'] | xb_hr_payroll_account |
| `date_from` | compute | ['thirteen_month_pay', 'thirteen_month_pay_year', 'salary_cycle_id'] | xb_hr_payroll |
| `date_to` | compute | ['thirteen_month_pay', 'thirteen_month_pay_year', 'date_from'] | xb_hr_payroll |
| `department_id` | compute | ['contract_ids', 'employee_id'] | xb_hr_payroll |
| `dependent_deduction` | compute | ['personal_tax_rule_id', 'employee_id'] | xb_hr_payroll |
| `details_by_salary_rule_category` | compute | - | xb_hr_payroll |
| `duty_working_days` | compute | ['date_from', 'date_to', 'contract_ids'] | xb_hr_payroll_planning |
| `duty_working_hours` | compute | ['date_from', 'date_to', 'contract_ids'] | xb_hr_payroll_planning |
| `early_leave_count` | compute | - | xb_hr_payroll_attendance |
| `early_leave_hours` | compute | - | xb_hr_payroll_attendance |
| `employee_id` | action_context | active_id | xb_hr_payroll act_hr_employee_payslip_list |
| `employee_lang` | compute | - | xb_hr_payroll |
| `employee_partner_id` | compute | - | xb_hr_payroll |
| `employee_total_dependant` | compute | ['employee_id'] | xb_hr_payroll |
| `gross_salary` | compute | ['line_ids.total', 'company_id'] | xb_hr_payroll |
| `hr_payslip_contribution_line_ids` | compute | ['employee_id', 'contract_ids', 'date_from', 'date_to'] | xb_hr_payroll |
| `input_line_ids` | compute | ['struct_id'] | xb_hr_payroll |
| `is_different_tax_rule` | compute | - | xb_hr_payroll |
| `is_payslip_trial` | compute | - | xb_hr_payroll |
| `is_settlement` | field_default | - | cc1_hcm_payslip_report_mysign |
| `job_id` | compute | ['contract_ids', 'employee_id'] | xb_hr_payroll |
| `journal_id` | field_default | lambda self: self._get_default_journal_id() | xb_hr_payroll_account |
| `journal_id` | create_override | - | xb_hr_payroll_account |
| `journal_id` | compute | ['contract_ids'] | xb_hr_payroll_account |
| `late_attendance_count` | compute | - | xb_hr_payroll_attendance |
| `late_attendance_hours` | compute | - | xb_hr_payroll_attendance |
| `leave_days` | compute | - | xb_hr_payroll |
| `leave_hours` | compute | - | xb_hr_payroll |
| `meals_count` | compute | ['meal_order_line_ids.quantity'] | xb_hr_payroll_meal |
| `missing_checkout_count` | compute | - | xb_hr_payroll_attendance |
| `missing_pow_days` | compute | ['work_entry_ids', 'pow_required_hours', 'pow_required_days'] | xb_hr_payroll_timesheet_wfh |
| `missing_pow_hours` | compute | ['work_entry_ids', 'pow_required_hours', 'pow_required_days'] | xb_hr_payroll_timesheet_wfh |
| `name` | compute | ['thirteen_month_pay', 'thirteen_month_pay_year', 'date_from'] | xb_hr_payroll |
| `net_salary` | compute | ['line_ids.total', 'company_id'] | xb_hr_payroll |
| `non_work_contact_alert` | compute | - | xb_hr_payroll_account |
| `overtime_plan_line_ids` | compute | ['date_from', 'date_to', 'employee_id', 'thirteen_month_pay', 'state', 'date_from', 'date_to', 'employee_id', 'thirteen_month_pay', 'state'] | cc1_hr_payrol_attendance_planning_overtime |
| `overtime_plan_lines_count` | compute | - | xb_hr_overtime_payroll |
| `payslip_lines_count` | compute | - | xb_hr_payroll |
| `payslip_run_state` | related | payslip_run_id.state | - |
| `personal_tax_base` | compute | ['line_ids.total', 'company_id'] | xb_hr_payroll |
| `personal_tax_base_deduction` | compute | ['personal_tax_rule_id', 'employee_id'] | xb_hr_payroll |
| `personal_tax_policy` | compute | ['contract_ids'] | xb_hr_payroll |
| `personal_tax_rule_id` | compute | ['contract_ids'] | xb_hr_payroll |
| `pow_required_days` | compute | ['work_entry_ids'] | xb_hr_payroll_timesheet_wfh |
| `pow_required_hours` | compute | ['work_entry_ids'] | xb_hr_payroll_timesheet_wfh |
| `pow_timesheet_count` | compute | ['work_entry_ids'] | xb_hr_payroll_timesheet_wfh |
| `pow_timesheet_days` | compute | ['work_entry_ids', 'pow_required_hours', 'pow_required_days'] | xb_hr_payroll_timesheet_wfh |
| `pow_timesheet_hours` | compute | ['work_entry_ids', 'pow_required_hours', 'pow_required_days'] | xb_hr_payroll_timesheet_wfh |
| `pow_timesheet_ids` | compute | ['work_entry_ids'] | xb_hr_payroll_timesheet_wfh |
| `refunds_count` | compute | ['refund_ids'] | xb_hr_payroll |
| `salary_cycle_id` | field_default | lambda self: self._default_salary_cycle_id() | xb_hr_payroll |
| `salary_cycle_id` | compute | ['company_id'] | xb_hr_payroll |
| `sign_request_count` | compute | ['sign_request_ids'] | cc1_hcm_payslip_report_mysign |
| `state` | field_default | draft | xb_hr_payroll |
| `struct_id` | compute | ['contract_ids', 'thirteen_month_pay'] | xb_hr_payroll |
| `thirteen_month_pay_year` | field_default | lambda self: self._default_thirteen_month_pay_year() | xb_hr_payroll |
| `timesheet_cost` | compute | ['company_cost', 'duty_working_hours', 'timesheet_line_ids.unit_amount'] | xb_hr_timesheet_payroll |
| `timesheet_line_ids` | compute | ['employee_id', 'date_from', 'date_to'] | xb_hr_timesheet_payroll |
| `timesheet_lines_count` | compute | - | xb_hr_timesheet_payroll |
| `total_attendance_hours` | compute | - | xb_hr_payroll_attendance |
| `total_timesheet_hours` | field_default | - | xb_hr_timesheet_payroll |
| `total_timesheet_hours` | compute | ['timesheet_line_ids.unit_amount'] | xb_hr_timesheet_payroll |
| `unpaid_leave_days` | compute | - | xb_hr_payroll |
| `unpaid_leave_hours` | compute | - | xb_hr_payroll |
| `valid_attendance_hours` | compute | - | xb_hr_payroll_attendance |
| `warning_we_conflict` | compute | - | xb_hr_payroll |
| `warning_we_no_exists` | compute | - | xb_hr_payroll |
| `warning_we_no_validate` | compute | - | xb_hr_payroll |
| `work_entry_count` | compute | - | xb_hr_payroll |
| `work_entry_ids` | compute | ['worked_days_line_ids'] | xb_hr_payroll |
| `worked_days` | compute | - | xb_hr_payroll |
| `worked_days_line_ids` | compute | ['employee_id', 'contract_ids', 'date_from', 'date_to'] | xb_hr_payroll |
| `worked_hours` | compute | - | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `salary_cycle_id` | `_compute_salary_cycle` | Có | company_id | xb_hr_payroll/models/hr_payslip.py:345 |
| `name` | `_compute_name` | Có | thirteen_month_pay, thirteen_month_pay_year, date_from | xb_hr_payroll/models/hr_payslip.py:810 |
| `is_payslip_trial` | `_compute_is_payslip_trial` | Không | - | xb_hr_payroll/models/hr_payslip.py:391 |
| `date_from` | `_compute_date_from` | Có | thirteen_month_pay, thirteen_month_pay_year, salary_cycle_id | xb_hr_payroll/models/hr_payslip.py:351 |
| `date_to` | `_compute_date_to` | Có | thirteen_month_pay, thirteen_month_pay_year, date_from | xb_hr_payroll/models/hr_payslip.py:372 |
| `company_id` | `_compute_company` | Có | employee_id | xb_hr_payroll/models/hr_payslip.py:208 |
| `currency_id` | `_compute_currency_id` | Có | contract_ids | xb_hr_payroll/models/hr_payslip.py:234 |
| `contract_ids` | `_compute_contracts` | Có | employee_id, date_from, date_to, thirteen_month_pay_include_trial | xb_hr_payroll/models/hr_payslip.py:383 |
| `contracts_count` | `_compute_contracts_count` | Không | contract_ids | xb_hr_payroll/models/hr_payslip.py:406 |
| `department_id` | `_compute_department_job` | Có | contract_ids, employee_id | xb_hr_payroll/models/hr_payslip.py:213 |
| `job_id` | `_compute_department_job` | Có | contract_ids, employee_id | xb_hr_payroll/models/hr_payslip.py:213 |
| `struct_id` | `_compute_struct` | Có | contract_ids, thirteen_month_pay | xb_hr_payroll/models/hr_payslip.py:845 |
| `input_line_ids` | `_compute_input_line_ids` | Có | struct_id | xb_hr_payroll/models/hr_payslip.py:854 |
| `payslip_lines_count` | `_compute_payslip_lines_count` | Không | - | xb_hr_payroll/models/hr_payslip.py:495 |
| `details_by_salary_rule_category` | `_compute_details_by_salary_rule_category` | Không | - | xb_hr_payroll/models/hr_payslip.py:487 |
| `cost_line_ids` | `_compute_cost_lines` | Không | - | xb_hr_payroll/models/hr_payslip.py:491 |
| `basic_wage` | `_compute_basic` | Có | line_ids.total, company_id | xb_hr_payroll/models/hr_payslip.py:451 |
| `gross_salary` | `_compute_gross_salary` | Có | line_ids.total, company_id | xb_hr_payroll/models/hr_payslip.py:463 |
| `company_cost` | `_compute_company_cost` | Có | line_ids.salary_rule_id.category_id.paid_by_company, line_ids.total | xb_hr_payroll/models/hr_payslip.py:473 |
| `net_salary` | `_compute_net` | Có | line_ids.total, company_id | xb_hr_payroll/models/hr_payslip.py:478 |
| `refunds_count` | `_compute_refunds_count` | Không | refund_ids | xb_hr_payroll/models/hr_payslip.py:446 |
| `hr_payslip_contribution_line_ids` | `_compute_hr_payslip_contribution_line_ids` | Có | employee_id, contract_ids, date_from, date_to | xb_hr_payroll/models/hr_payslip.py:892 |
| `calendar_working_hours` | `_compute_calendar_working_days_hours` | Có | date_from, date_to, contract_ids | xb_hr_payroll_planning/models/hr_payslip.py:8 |
| `calendar_working_days` | `_compute_calendar_working_days_hours` | Có | date_from, date_to, contract_ids | xb_hr_payroll_planning/models/hr_payslip.py:8 |
| `duty_working_hours` | `_compute_duty_working_days_hours` | Có | date_from, date_to, contract_ids | xb_hr_payroll_planning/models/hr_payslip.py:17 |
| `duty_working_days` | `_compute_duty_working_days_hours` | Có | date_from, date_to, contract_ids | xb_hr_payroll_planning/models/hr_payslip.py:17 |
| `leave_days` | `_compute_leave_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:311 |
| `leave_hours` | `_compute_leave_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:311 |
| `unpaid_leave_days` | `_compute_unpaid_leave_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:324 |
| `unpaid_leave_hours` | `_compute_unpaid_leave_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:324 |
| `worked_days` | `_compute_worked_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:338 |
| `worked_hours` | `_compute_worked_days_hours` | Không | - | xb_hr_payroll/models/hr_payslip.py:338 |
| `worked_days_line_ids` | `_compute_worked_days_line_ids` | Có | employee_id, contract_ids, date_from, date_to | xb_hr_payroll/models/hr_payslip.py:396 |
| `work_entry_ids` | `_compute_work_entry_ids` | Có | worked_days_line_ids | xb_hr_payroll/models/hr_payslip.py:500 |
| `work_entry_count` | `_compute_work_entry_count` | Không | - | xb_hr_payroll/models/hr_payslip.py:504 |
| `warning_we_conflict` | `_compute_we_warning` | Không | - | xb_hr_payroll/models/hr_payslip.py:508 |
| `warning_we_no_validate` | `_compute_we_warning` | Không | - | xb_hr_payroll/models/hr_payslip.py:508 |
| `warning_we_no_exists` | `_compute_we_warning` | Không | - | xb_hr_payroll/models/hr_payslip.py:508 |
| `employee_total_dependant` | `_compute_employee_total_dependant` | Có | employee_id | xb_hr_payroll/models/hr_payslip.py:240 |
| `personal_tax_base` | `_compute_personal_tax_base` | Có | line_ids.total, company_id | xb_hr_payroll/models/hr_payslip.py:457 |
| `personal_tax_policy` | `_compute_personal_tax_policy` | Có | contract_ids | xb_hr_payroll/models/hr_payslip.py:220 |
| `personal_tax_rule_id` | `_compute_personal_tax_policy` | Có | contract_ids | xb_hr_payroll/models/hr_payslip.py:220 |
| `personal_tax_base_deduction` | `_compute_get_dependent_deduction` | Có | personal_tax_rule_id, employee_id | xb_hr_payroll/models/hr_payslip.py:245 |
| `dependent_deduction` | `_compute_get_dependent_deduction` | Có | personal_tax_rule_id, employee_id | xb_hr_payroll/models/hr_payslip.py:245 |
| `is_different_tax_rule` | `_compute_is_different_tax_rule` | Không | - | xb_hr_payroll/models/hr_payslip.py:226 |
| `employee_partner_id` | `_compute_employee_partner_id` | Không | - | xb_hr_payroll/models/hr_payslip.py:903 |
| `employee_lang` | `_compute_employee_lang` | Không | - | xb_hr_payroll/models/hr_payslip.py:907 |
| `overtime_plan_line_ids` | `_compute_overtime_plan_line_ids` | Có | date_from, date_to, employee_id, thirteen_month_pay, state, date_from, date_to, employee_id, thirteen_month_pay, state | cc1_hr_payrol_attendance_planning_overtime/models/hr_payslip.py:8 |
| `overtime_plan_lines_count` | `_compute_overtime_plan_lines_count` | Không | - | xb_hr_overtime_payroll/models/hr_payslip.py:31 |
| `date` | `_compute_date` | Có | payslip_run_id.date | xb_hr_payroll_account/models/hr_payslip.py:40 |
| `journal_id` | `_compute_journal_id` | Có | contract_ids | xb_hr_payroll_account/models/hr_payslip.py:51 |
| `non_work_contact_alert` | `_compute_non_work_contact_alert` | Không | - | xb_hr_payroll_account/models/hr_payslip.py:24 |
| `attendance_ids` | `_compute_attendance_ids` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:25 |
| `attendance_count` | `_compute_attendance_ids` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:25 |
| `total_attendance_hours` | `_compute_total_attendance_hours` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:64 |
| `late_attendance_hours` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `early_leave_hours` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `late_attendance_count` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `early_leave_count` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `valid_attendance_hours` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `missing_checkout_count` | `_compute_attendance_params` | Không | - | xb_hr_payroll_attendance/models/hr_payslip.py:68 |
| `meals_count` | `_compute_meals_count` | Không | meal_order_line_ids.quantity | xb_hr_payroll_meal/models/hr_payslip.py:13 |
| `timesheet_line_ids` | `_compute_timesheet_lines` | Có | employee_id, date_from, date_to | xb_hr_timesheet_payroll/models/hr_payslip.py:19 |
| `timesheet_lines_count` | `_compute_timesheet_lines_count` | Không | - | xb_hr_timesheet_payroll/models/hr_payslip.py:22 |
| `timesheet_cost` | `_compute_timesheet_cost` | Có | company_cost, duty_working_hours, timesheet_line_ids.unit_amount | xb_hr_timesheet_payroll/models/hr_payslip.py:95 |
| `total_timesheet_hours` | `_compute_total_timesheet_hours` | Không | timesheet_line_ids.unit_amount | xb_hr_timesheet_payroll/models/hr_payslip.py:30 |
| `access_url` | `_compute_access_url` | Không | - | xb_portal_hr_payslip/models/hr_payslip.py:21 |
| `access_token` | `_compute_access_token` | Có | - | xb_portal_hr_payslip/models/hr_payslip.py:14 |
| `pow_required_hours` | `_compute_pow_required_hours_days` | Không | work_entry_ids | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:57 |
| `pow_required_days` | `_compute_pow_required_hours_days` | Không | work_entry_ids | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:57 |
| `pow_timesheet_ids` | `_compute_pow_timesheet_ids` | Không | work_entry_ids | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:19 |
| `pow_timesheet_count` | `_compute_pow_timesheet_ids` | Không | work_entry_ids | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:19 |
| `pow_timesheet_hours` | `_compute_pow_timesheet_duration` | Không | work_entry_ids, pow_required_hours, pow_required_days | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:67 |
| `pow_timesheet_days` | `_compute_pow_timesheet_duration` | Không | work_entry_ids, pow_required_hours, pow_required_days | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:67 |
| `missing_pow_hours` | `_compute_pow_timesheet_duration` | Không | work_entry_ids, pow_required_hours, pow_required_days | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:67 |
| `missing_pow_days` | `_compute_pow_timesheet_duration` | Không | work_entry_ids, pow_required_hours, pow_required_days | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:67 |
| `sign_request_count` | `_compute_sign_request_count` | Không | sign_request_ids | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:16 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_multi_contracts` | contract_ids, thirteen_month_pay | Inconsistent contracts! Please separate the payslip '%s' into multiple ones to ensure that each payslip contains contracts with the same value in the following fields: %s | xb_hr_payroll/models/hr_payslip.py:191 |
| `_check_dates` | date_from, date_to | The 'Date From' of the payslip '%s' must be earlier than its 'Date To'. | xb_hr_payroll/models/hr_payslip.py:535 |
| `_check_employee_batch` | employee_id, payslip_run_id | There are more than 1 payslip for the employee '%s' in the payslip batch '%s' that overlaps the current one, which is not allowed. | xb_hr_payroll/models/hr_payslip.py:541 |
| `_check_thirteen_month_pay_year` | thirteen_month_pay, thirteen_month_pay_year | - | xb_hr_payroll/models/hr_payslip.py:563 |
| `_unlink_except_verify_done_state` | - | You cannot delete a payslip which is not draft or cancelled! | xb_hr_payroll/models/hr_payslip.py:663 |
| `_unlink_if_sign_request_canceled` | - | You can't delete a payslip linked to a signed document, archive it instead. | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:21 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_payslip_verify` | object | state != 'draft' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Send Email | `action_payslip_send_wizard` | object | - | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Mark as Done | `action_payslip_done` | object | state != 'verify' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Refund | `refund_sheet` | object | state not in ['verify', 'done'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Set to Draft | `action_payslip_draft` | object | state != 'cancel' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Compute Sheet | `compute_sheet` | object | state != 'draft' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Cancel Payslip | `action_payslip_cancel` | object | state not in ['verify', 'done'] | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| - | `action_view_contracts` | object | - | hr_contract.group_hr_contract_manager | - | xb_hr_payroll |
| - | `%(act_payslip_lines)d` | action | - | - | - | xb_hr_payroll |
| - | `action_view_work_entries` | object | - | - | - | xb_hr_payroll |
| - | `action_view_refunds` | object | not refunds_count | - | - | xb_hr_payroll |
| - | `action_view_overtime_plan_lines` | object | not overtime_plan_lines_count | - | - | xb_hr_overtime_payroll |
| Get Overtime Data | `action_compute_overtime_plan_line_ids` | object | state != 'draft' | - | - | xb_hr_overtime_payroll |
| Get Overtimes in duration & re-compute | `action_compute_ot_lines_in_ps_duration` | object | state != 'draft' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_overtime_payroll |
| - | `action_view_attendance` | object | not attendance_count | - | - | xb_hr_payroll_attendance |
| - | `compute_sheet` | - | - | - | - | xb_hr_timesheet_payroll |
| Load Timesheets | `action_load_timesheets` | object | state != 'draft' | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_timesheet_payroll |
| - | `action_view_timesheet` | object | not timesheet_lines_count | - | - | xb_hr_timesheet_payroll |
| - | `action_view_pow_timesheet` | object | not pow_timesheet_count | - | - | xb_hr_payroll_timesheet_wfh |
| - | `open_sign_requests` | object | sign_request_count == 0 | xb_sign.group_sign_user | - | cc1_hcm_payslip_report_mysign |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_payslip_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:619 | Không | - | state | - | - | - | - | gọi _unset_timeoff_payslip_status |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:63 | Có | 7/0 | - | - | - | 2 | Direct canceling a payslip belong to a batch is not allowed. Please validate the corresponding payslip batch instead.; You cannot cancel the payslips having full or partial reconciled accounting journ | - |
| 3 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/hr_payslip.py:23 | Có | 1/0 | meal_order_line_ids | - | - | - | - | - |
| 4 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:48 | Có | 1/0 | state, hr_payslip_id | - | - | 1 | - | - |

### `action_payslip_verify`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:601 | Không | - | date_confirmed, state | - | - | - | You may not be able to confirm the payslip '%s' while its status is not Draft. | gọi _set_timeoff_payslip_status,compute_sheet |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:103 | Có | 0/5 | date, move_id | tạo account.move | - | 2 | Direct verifying a payslip belong to a batch is not allowed. Please validate the corresponding payslip batch instead. | gọi _compute_details_by_salary_rule_category |
| 3 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:60 | Có | 0/4 | - | - | - | - | - | - |

### `compute_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:675 | Không | - | slip_id | tạo hr.payslip.line; tạo payslip.personal.income.tax | 2 | - | You must not compute payslip %s while its state is not Draft. | số CT salary.slip; gọi _recompute_fields |
| 2 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/hr_payslip.py:19 | Có | 1/0 | - | - | - | - | - | gọi _link_hr_meal_order_line |
| 3 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:30 | Có | 1/0 | - | - | - | - | - | gọi _link_hr_expenses |

### `_compute_calendar_working_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:262 | Không | - | calendar_working_days, calendar_working_hours | - | - | - | - | gọi _get_contracts,_get_resource_calendar |
| 2 | xb_hr_payroll_planning | Tùy chỉnh Xboss | models/hr_payslip.py:8 | Có | 2/0 | calendar_working_days, calendar_working_hours | - | - | - | - | - |

### `_compute_duty_working_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:289 | Không | - | duty_working_days, duty_working_hours | - | - | - | - | gọi _get_contracts,_get_resource_calendar |
| 2 | xb_hr_payroll_planning | Tùy chỉnh Xboss | models/hr_payslip.py:17 | Có | 2/0 | duty_working_days, duty_working_hours | - | - | - | - | - |

### `_compute_overtime_plan_line_ids`
Decorator: `api.depends('date_from', 'date_to', 'employee_id', 'thirteen_month_pay', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:16 | Không | - | overtime_plan_line_ids | - | - | - | - | gọi _get_overtime_entries |
| 2 | cc1_hr_payrol_attendance_planning_overtime | Tùy chỉnh Xboss | models/hr_payslip.py:8 | Không | - | overtime_plan_line_ids | - | - | - | - | gọi _get_overtime_entries |

### `_get_overtime_entries_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:35 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_payrol_attendance_planning_overtime | Tùy chỉnh Xboss | models/hr_payslip.py:26 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_worked_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:332 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:53 | Có | 0/2 | - | - | - | - | - | - |

### `_recompute_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:667 | Không | - | - | - | - | - | - | gọi _compute_contracts,_compute_employee_total_dependant,_compute_get_dependent_deduction,_compute_hr_payslip_contribution_line_ids,_compute_input_line_ids,_compute_worked_days_line_ids |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:49 | Có | 0/1 | - | - | - | - | - | gọi _compute_overtime_plan_line_ids |

### `_set_timeoff_payslip_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:572 | Không | - | payslip_status | - | - | - | - | - |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:10 | Có | 0/0 | - | - | - | - | - | - |

### `_unset_timeoff_payslip_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:582 | Không | - | payslip_status | - | - | - | - | - |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:13 | Có | 0/0 | - | - | - | - | - | - |

### `action_load_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:134 | Không | - | - | - | - | - | - | gọi _load_timesheets |
| 2 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_payslip.py:90 | Có | 0/2 | - | - | - | - | - | gọi _compute_pow_timesheet_duration,_compute_pow_timesheet_ids |

### `action_payslip_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:613 | Không | - | state | - | - | - | You cannot mark the payslip '%s' as done while it is not in Waiting state | - |
| 2 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:34 | Có | 0/4 | state | - | - | 1 | - | - |

### `action_payslip_send_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:947 | Không | - | default_composition_mode, default_model, default_res_ids, default_template_id, default_use_template | - | - | - | - | ref xb_hr_payroll.email_template_payslip; mở mail.compose.message |
| 2 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:117 | Có | 1/2 | - | - | - | - | - | ref cc1_hcm_payslip_report.mau_email_gui_bang_quyet_toan_thoi_viec; gọi _check_is_termination_payslip |

### `_calculate_payslip_employee_hourly_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:75 | Không | - | - | - | - | - | - | gọi _get_payslips_for_13thmonth |

### `_calculate_timesheet_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:26 | Không | - | - | - | - | - | - | - |

### `_check_dates`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:535 | Không | - | - | - | - | - | The 'Date From' of the payslip '%s' must be earlier than its 'Date To'. | - |

### `_check_employee_batch`
Decorator: `api.constrains('employee_id', 'payslip_run_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:541 | Không | - | - | - | - | - | There are more than 1 payslip for the employee '%s' in the payslip batch '%s' that overlaps the current one, which is not allowed. | - |

### `_check_is_termination_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_payslip.py:8 | Không | - | - | - | - | - | - | - |

### `_check_multi_contracts`
Decorator: `api.constrains('contract_ids', 'thirteen_month_pay')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:191 | Không | - | - | - | - | - | Inconsistent contracts! Please separate the payslip '%s' into multiple ones to ensure that each payslip contains contracts with the same value in the following fields: %s | - |

### `_check_thirteen_month_pay_year`
Decorator: `api.constrains('thirteen_month_pay', 'thirteen_month_pay_year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:563 | Không | - | - | - | - | - | - | gọi _check_thirteen_month_pay_year_valid |

### `_check_thirteen_month_pay_year_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:568 | Không | - | - | - | - | - | The year must be between 1970 and 9998 | - |

### `_compute_access_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_portal_hr_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:14 | Không | - | access_token | - | - | 1 | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_portal_hr_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:21 | Không | - | access_url | - | - | - | - | - |

### `_compute_attendance_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip.py:25 | Không | - | attendance_count, attendance_ids | - | - | - | - | gọi _prepare_attendance_domain |

### `_compute_attendance_params`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip.py:68 | Không | - | early_leave_count, early_leave_hours, late_attendance_count, late_attendance_hours, missing_checkout_count, valid_attendance_hours | - | - | - | - | - |

### `_compute_basic`
Decorator: `api.depends('line_ids.total', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:451 | Không | - | basic_wage | - | - | - | - | gọi _get_salary_line_total |

### `_compute_company`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:208 | Không | - | company_id | - | - | - | - | - |

### `_compute_company_cost`
Decorator: `api.depends('line_ids.salary_rule_id.category_id.paid_by_company', 'line_ids.total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:473 | Không | - | company_cost | - | - | - | - | gọi _get_cost_lines |

### `_compute_contracts`
Decorator: `api.depends('employee_id', 'date_from', 'date_to', 'thirteen_month_pay_include_trial')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:383 | Không | - | contract_ids | - | - | - | - | gọi _get_employee_contracts |

### `_compute_contracts_count`
Decorator: `api.depends('contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:406 | Không | - | contracts_count | - | 1 | - | - | - |

### `_compute_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:491 | Không | - | cost_line_ids | - | - | - | - | gọi _get_cost_lines |

### `_compute_currency_id`
Decorator: `api.depends('contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:234 | Không | - | currency_id | - | - | - | - | gọi _get_contracts |

### `_compute_date`
Decorator: `api.depends('payslip_run_id.date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:40 | Không | - | date | - | - | - | - | - |

### `_compute_date_from`
Decorator: `api.depends('thirteen_month_pay', 'thirteen_month_pay_year', 'salary_cycle_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:351 | Không | - | date_from | - | - | - | - | gọi _check_thirteen_month_pay_year_valid,_get_salary_cycle |

### `_compute_date_to`
Decorator: `api.depends('thirteen_month_pay', 'thirteen_month_pay_year', 'date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:372 | Không | - | date_to | - | - | - | - | - |

### `_compute_department_job`
Decorator: `api.depends('contract_ids', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:213 | Không | - | department_id, job_id | - | - | - | - | gọi _get_contracts |

### `_compute_details_by_salary_rule_category`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:487 | Không | - | details_by_salary_rule_category | - | - | - | - | - |

### `_compute_employee_lang`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:907 | Không | - | employee_lang | - | - | - | - | - |

### `_compute_employee_partner_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:903 | Không | - | employee_partner_id | - | - | 1 | - | - |

### `_compute_employee_total_dependant`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:240 | Không | - | employee_total_dependant | - | - | - | - | - |

### `_compute_get_dependent_deduction`
Decorator: `api.depends('personal_tax_rule_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:245 | Không | - | dependent_deduction, personal_tax_base_deduction | - | - | - | - | - |

### `_compute_gross_salary`
Decorator: `api.depends('line_ids.total', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:463 | Không | - | gross_salary | - | - | - | - | gọi _get_salary_line_total |

### `_compute_hr_payslip_contribution_line_ids`
Decorator: `api.depends('employee_id', 'contract_ids', 'date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:892 | Không | - | hr_payslip_contribution_line_ids | - | - | 1 | - | gọi _get_contracts |

### `_compute_input_line_ids`
Decorator: `api.depends('struct_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:854 | Không | - | input_line_ids | tạo ? | - | - | - | - |

### `_compute_is_different_tax_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:226 | Không | - | is_different_tax_rule | - | - | - | - | - |

### `_compute_is_payslip_trial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:391 | Không | - | is_payslip_trial | - | - | - | - | - |

### `_compute_journal_id`
Decorator: `api.depends('contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:51 | Không | - | journal_id | - | - | - | - | - |

### `_compute_leave_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:311 | Không | - | leave_days, leave_hours | - | - | - | - | - |

### `_compute_meals_count`
Decorator: `api.depends('meal_order_line_ids.quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/hr_payslip.py:13 | Không | - | meals_count | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('thirteen_month_pay', 'thirteen_month_pay_year', 'date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:810 | Không | - | name | - | - | - | - | gọi _get_salary_slip_name |

### `_compute_net`
Decorator: `api.depends('line_ids.total', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:478 | Không | - | net_salary | - | - | - | - | gọi _get_salary_line_total |

### `_compute_non_work_contact_alert`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:24 | Không | - | non_work_contact_alert | - | - | - | - | - |

### `_compute_overtime_plan_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:31 | Không | - | overtime_plan_lines_count | - | - | - | - | - |

### `_compute_payslip_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:495 | Không | - | payslip_lines_count | - | - | - | - | - |

### `_compute_personal_tax_base`
Decorator: `api.depends('line_ids.total', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:457 | Không | - | personal_tax_base | - | - | - | - | gọi _get_salary_line_total |

### `_compute_personal_tax_policy`
Decorator: `api.depends('contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:220 | Không | - | personal_tax_policy, personal_tax_rule_id | - | - | - | - | gọi _get_contracts |

### `_compute_pow_required_hours_days`
Decorator: `api.depends('work_entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_payslip.py:57 | Không | - | pow_required_days, pow_required_hours | - | - | - | - | - |

### `_compute_pow_timesheet_duration`
Decorator: `api.depends('work_entry_ids', 'pow_required_hours', 'pow_required_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_payslip.py:67 | Không | - | missing_pow_days, missing_pow_hours, pow_timesheet_days, pow_timesheet_hours | - | - | - | - | - |

### `_compute_pow_timesheet_ids`
Decorator: `api.depends('work_entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_payslip.py:19 | Không | - | pow_timesheet_count, pow_timesheet_ids | - | - | - | - | - |

### `_compute_refunds_count`
Decorator: `api.depends('refund_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:446 | Không | - | refunds_count | - | - | - | - | - |

### `_compute_salary_cycle`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:345 | Không | - | salary_cycle_id | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_compute_sign_request_count`
Decorator: `api.depends('sign_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:16 | Không | - | sign_request_count | - | - | - | - | - |

### `_compute_struct`
Decorator: `api.depends('contract_ids', 'thirteen_month_pay')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:845 | Không | - | struct_id | - | - | - | - | gọi _get_contracts |

### `_compute_timesheet_cost`
Decorator: `api.depends('company_cost', 'duty_working_hours', 'timesheet_line_ids.unit_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:95 | Không | - | timesheet_cost | - | - | - | - | gọi _calculate_payslip_employee_hourly_cost,_calculate_timesheet_hours |

### `_compute_timesheet_lines`
Decorator: `api.depends('employee_id', 'date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:19 | Không | - | - | - | - | - | - | gọi _load_timesheets |

### `_compute_timesheet_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:22 | Không | - | timesheet_lines_count | - | - | - | - | - |

### `_compute_total_attendance_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip.py:64 | Không | - | total_attendance_hours | - | - | - | - | - |

### `_compute_total_timesheet_hours`
Decorator: `api.depends('timesheet_line_ids.unit_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:30 | Không | - | total_timesheet_hours | - | - | - | - | gọi _calculate_timesheet_hours |

### `_compute_unpaid_leave_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:324 | Không | - | unpaid_leave_days, unpaid_leave_hours | - | - | - | - | - |

### `_compute_we_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:508 | Không | - | warning_we_conflict, warning_we_no_exists, warning_we_no_validate | - | - | - | - | - |

### `_compute_work_entry_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:504 | Không | - | work_entry_count | - | - | - | - | - |

### `_compute_work_entry_ids`
Decorator: `api.depends('worked_days_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:500 | Không | - | work_entry_ids | - | - | - | - | - |

### `_compute_worked_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:338 | Không | - | worked_days, worked_hours | - | - | - | - | gọi _get_worked_work_entries |

### `_compute_worked_days_line_ids`
Decorator: `api.depends('employee_id', 'contract_ids', 'date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:396 | Không | - | worked_days_line_ids | - | - | 1 | - | gọi _get_contracts |

### `_create_sign_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:57 | Không | - | - | tạo ir.attachment; tạo sign.template | - | - | - | ref cc1_hcm_payslip_report_mysign.template_sign_payslip_settlement,cc1_hcm_payslip_report_mysign.sign_template_tag_payslip; gọi _get_final_payslip_settlement_report |

### `_created_sign_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:39 | Không | - | - | - | - | - | - | message_post |

### `_default_salary_cycle_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:22 | Không | - | - | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_default_thirteen_month_pay_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:25 | Không | - | - | - | - | - | - | - |

### `_format_with_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:49 | Không | - | - | - | - | - | - | - |

### `_get_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:440 | Không | - | - | - | - | - | - | - |

### `_get_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:468 | Không | - | - | - | - | - | - | - |

### `_get_date_of_termination`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:112 | Không | - | - | - | - | - | - | - |

### `_get_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:834 | Không | - | - | - | - | - | - | - |

### `_get_default_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:8 | Không | - | - | - | - | 1 | - | - |

### `_get_employee_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:431 | Không | - | - | - | - | - | - | gọi _include_trial_contracts |

### `_get_final_payslip_settlement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:50 | Không | - | - | - | - | - | - | ref cc1_hcm_payslip_report.action_report_print_final_payslip_settlement |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:108 | Có | 0/1 | - | - | - | - | - | - |

### `_get_overtime_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:45 | Không | - | - | - | - | - | - | gọi _get_overtime_entries_domain |

### `_get_payslips_for_13thmonth`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:731 | Không | - | - | - | - | - | - | - |

### `_get_report_base_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_portal_hr_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:25 | Không | - | - | - | - | - | - | - |

### `_get_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:254 | Không | - | - | - | - | - | - | gọi _get_contracts |

### `_get_salary_cycle`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:727 | Không | - | - | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_get_salary_line_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:483 | Không | - | - | - | - | - | - | - |

### `_get_salary_slip_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:814 | Không | - | - | - | - | - | - | - |

### `_get_sign_send_request_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:74 | Không | - | cc_employee_private_email_ids | - | - | - | - | ref cc1_hcm_payslip_report_mysign.mau_email_thong_bao_ky_so_quyet_toan_thoi_viec,cc1_hcm_payslip_report_mysign.mau_email_thong_bao_hoan_thanh_ky_so_quyet_toan_thoi_viec,cc1_hcm_payslip_report_mysign.s |

### `_get_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:117 | Không | - | - | - | - | 1 | - | gọi _get_timesheets_domain |

### `_get_timesheets_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:108 | Không | - | - | - | - | - | - | - |

### `_get_unusual_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:743 | Không | - | - | - | - | - | - | gọi _get_resource_calendar |

### `_include_trial_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:424 | Không | - | - | - | - | - | - | - |

### `_link_hr_expenses`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:19 | Không | - | hr_expense_ids | - | - | 1 | - | gọi _prepare_hr_expense_domain |

### `_link_hr_meal_order_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/hr_payslip.py:28 | Không | - | meal_order_line_ids | - | - | - | - | - |

### `_load_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:124 | Không | - | timesheet_line_ids | - | - | - | - | gọi _get_timesheets |

### `_prepare_account_move_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:89 | Không | - | - | - | - | - | - | - |

### `_prepare_attendance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip.py:57 | Không | - | - | - | - | - | - | - |

### `_prepare_baselocaldict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:759 | Không | - | - | - | - | - | - | gọi _get_payslips_for_13thmonth |

### `_prepare_hr_expense_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:9 | Không | - | - | - | - | - | - | - |

### `_prepare_localdict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:788 | Không | - | - | - | - | - | - | gọi _get_contracts,_prepare_baselocaldict |

### `_prepare_payslip_line_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:791 | Không | - | - | - | - | - | - | gọi _get_contracts,_prepare_localdict |

### `_unlink_except_verify_done_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:663 | Không | - | - | - | - | - | You cannot delete a payslip which is not draft or cancelled! | - |

### `_unlink_if_sign_request_canceled`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:21 | Không | - | - | - | - | - | You can't delete a payslip linked to a signed document, archive it instead. | - |

### `_update_employee_hourly_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:34 | Không | - | hourly_cost | - | - | - | - | gọi _calculate_payslip_employee_hourly_cost |

### `_update_timesheet_lines_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:40 | Không | - | - | - | - | - | - | gọi _calculate_payslip_employee_hourly_cost,_get_timesheets |

### `action_compute_ot_lines_in_ps_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:61 | Không | - | - | - | - | - | - | - |

### `action_compute_overtime_plan_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:58 | Không | - | - | - | - | - | - | gọi _compute_overtime_plan_line_ids |

### `action_payslip_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:623 | Không | - | state | - | - | - | You must cancel the payslip '%s' before you can set it to Draft. | - |

### `action_payslip_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:938 | Không | - | - | - | - | 1 | - | ref xb_hr_payroll.email_template_payslip; message_post_with_source |

### `action_signature_request_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:96 | Không | - | - | - | - | - | This is not a settlement payslip | gọi _create_sign_template |

### `action_update_inputs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:998 | Không | - | - | - | - | - | - | - |

### `action_view_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip.py:93 | Không | - | context, domain | - | - | - | - | - |

### `action_view_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:976 | Không | - | - | - | - | - | - | - |

### `action_view_overtime_plan_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:68 | Không | - | context, domain | - | - | - | - | - |

### `action_view_pow_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/hr_payslip.py:95 | Không | - | - | - | - | - | - | - |

### `action_view_refunds`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:911 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `action_view_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:100 | Không | - | - | - | - | - | - | - |

### `action_view_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:929 | Không | - | - | - | - | - | - | ref hr_work_entry.hr_work_entry_view_tree,hr_work_entry.hr_work_entry_view_form |

### `check_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:659 | Không | - | - | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:593 | Có | 0/3 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip.py:33 | Có | 1/0 | journal_id | tạo ? | - | - | - | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:53 | Có | 0/2 | advantage_amounts, f'{adv.code}_CURRENT', f'{adv.code}_OLD', salary_current, salary_old | - | - | - | - | - |

### `get_average_amount_in_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:983 | Không | - | - | - | - | - | - | gọi _get_payslips_for_13thmonth |

### `get_portal_pdf_preview_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_portal_hr_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:28 | Không | - | - | - | - | 1 | - | - |

### `get_portal_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_portal_hr_payslip | Tùy chỉnh Xboss | models/hr_payslip.py:34 | Không | - | - | - | - | 1 | - | - |

### `get_salary_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:9 | Không | - | - | - | - | - | - | gọi _format_with_currency |

### `get_work_days_for_salary_calculation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip.py:88 | Không | - | - | - | - | - | - | - |

### `open_sign_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/hr_payslip.py:26 | Không | - | - | - | - | - | - | mở sign.request |

### `refund_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:629 | Không | - | number | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form,xb_hr_payroll.view_hr_payslip_tree; số CT salary.slip; mở hr.payslip |

### `sorted_by_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip.py:825 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_view_hr_payslip_form | Payslips | tree,pivot,graph,kanban,form | - | - | xb_hr_payroll |
| act_hr_employee_payslip_list | Payslips | tree,pivot,form | - | {'search_default_employee_id':[active_id],'default_employee_id':active_id} | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_payslips | - | menu_hr_payroll_payslips | base.group_user | xb_hr_payroll |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_payslip | Payslip | qweb-pdf | xb_hr_payroll.report_payslip | - | xb_hr_payroll |
| payslip_details_report | PaySlip Details | qweb-pdf | xb_hr_payroll.report_payslipdetails | - | xb_hr_payroll |
| action_report_template_payslip_report | Payslip Report | controller | hr_payslip_report | - | cc1_hcm_payslip_report |
| action_report_print_final_payslip_settlement | Final Payslip Settlement | controller | hr_payslip_report_termination | - | cc1_hcm_payslip_report |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_payslip_send_mail | Send Mail | code | model_hr_payslip | xb_hr_payroll |
| action_server_payslip_update_inputs | Update Inputs Salary | code | model_hr_payslip | xb_hr_payroll |
| action_signature_template_wizard | Payslip Settlement - Signature request | code | cc1_hcm_payslip_report_mysign.model_hr_payslip | cc1_hcm_payslip_report_mysign |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_payslip | Payslip - Send by Email | {{object.name or 'n/a' }} // {{object.company_id.name}} | - | {{object.employee_partner_id.id}} | xb_hr_payroll |
| mau_email_thong_bao_kiem_tra_phieu_luong | Bảng lương: thông báo kiểm tra phiếu lương | [Thông báo] Kiểm tra phiếu lương {{ object.date_from.strftime('tháng %m-%Y') }} | - | {{ object.employee_partner_id.ids }} | cc1_hcm_payslip_report |
| mau_email_gui_bang_quyet_toan_thoi_viec | Phiếu lương: gửi bảng quyết toán thôi việc | Bảng quyết toán thôi việc | - | {{ object.employee_partner_id.id }} | cc1_hcm_payslip_report |
| mau_email_thong_bao_hoan_thanh_ky_so_quyet_toan_thoi_viec | Ký số: Thông báo hoàn thành ký số Quyết toán thôi việc | CC1_QUYET TOAN THOI VIEC {{ctx.get('payslip_month')}} | - | 3 | cc1_hcm_payslip_report_mysign |
| mau_email_thong_bao_ky_so_quyet_toan_thoi_viec | Ký số: Thông báo ký số Quyết toán thôi việc | THÔNG BÁO MỜI KÝ SỐ | - | 3 | cc1_hcm_payslip_report_mysign |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_payroll_personal_payslip | Personal Payslips | [('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| hr_payslip_team_leader | Team Leader and subordinates Payslips | [             	'\|',             	('employee_id', 'in', (user.employee_id.subordinate_ids \| user.employee_ids.subordinate_ids).ids),             	('employee_id.department_id.manager_id.user_id', '=', | ['xb_hr_payroll.group_hr_payroll_team_leader'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| hr_payroll_rule_officer | Officer - All Payslips | [(1, '=', 1)] | ['xb_hr_payroll.group_hr_payroll_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_payroll |
| hr_payslip_comp_rule | HR Payslip multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_payroll |
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `project.base.group_user` | - | group_project_milestone |
| `xb_hr_payroll.group_hr_payroll_team_leader` | Team Leader | base.group_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_overtime_payroll.xb_hr_payroll.group_hr_payroll_user` | - | xb_hr_overtime.group_overtime_officer, hr_contract.group_hr_contract_manager |
| `xb_hr_timesheet_payroll.xb_hr_payroll.group_hr_payroll_user` | - | hr_timesheet.group_timesheet_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_payroll/models/hr_payslip.py:406 _compute_contracts_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_hr_payroll/models/hr_payslip.py:675 compute_sheet | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | cc1_hr_payrol_attendance_planning_overtime/models/hr_payslip.py:26 _get_overtime_entries_domain | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:22 _default_salary_cycle_id | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:345 _compute_salary_cycle | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| sudo | Trung bình | xb_hr_payroll/models/hr_payslip.py:396 _compute_worked_days_line_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_payslip.py:103 action_payslip_verify | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense_payroll/models/hr_payslip.py:34 action_payslip_done | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_payslip.py:63 action_payslip_cancel | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense_payroll/models/hr_payslip.py:48 action_payslip_cancel | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:629 refund_sheet | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form, xb_hr_payroll.view_hr_payslip_tree |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:727 _get_salary_cycle | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| sudo | Trung bình | xb_hr_payroll/models/hr_payslip.py:892 _compute_hr_payslip_contribution_line_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/hr_payslip.py:903 _compute_employee_partner_id | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:911 action_view_refunds | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:929 action_view_work_entries | Tham chiếu cứng: hr_work_entry.hr_work_entry_view_tree, hr_work_entry.hr_work_entry_view_form |
| sudo | Trung bình | xb_hr_payroll/models/hr_payslip.py:938 action_payslip_send | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:938 action_payslip_send | Tham chiếu cứng: xb_hr_payroll.email_template_payslip |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip.py:947 action_payslip_send_wizard | Tham chiếu cứng: xb_hr_payroll.email_template_payslip |
| env_ref | Trung bình | cc1_hcm_payslip_report/models/hr_payslip.py:117 action_payslip_send_wizard | Tham chiếu cứng: cc1_hcm_payslip_report.mau_email_gui_bang_quyet_toan_thoi_viec |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_payslip.py:8 _get_default_journal_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_payroll/models/hr_payslip.py:117 _get_timesheets | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_portal_hr_payslip/models/hr_payslip.py:14 _compute_access_token | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_portal_hr_payslip/models/hr_payslip.py:28 get_portal_pdf_preview_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_portal_hr_payslip/models/hr_payslip.py:34 get_portal_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_payroll/models/hr_payslip.py:19 _link_hr_expenses | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:50 _get_final_payslip_settlement_report | Tham chiếu cứng: cc1_hcm_payslip_report.action_report_print_final_payslip_settlement |
| env_ref | Trung bình | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:57 _create_sign_template | Tham chiếu cứng: cc1_hcm_payslip_report_mysign.template_sign_payslip_settlement, cc1_hcm_payslip_report_mysign.sign_template_tag_payslip |
| env_ref | Trung bình | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:74 _get_sign_send_request_values | Tham chiếu cứng: cc1_hcm_payslip_report_mysign.mau_email_thong_bao_ky_so_quyet_toan_thoi_viec, cc1_hcm_payslip_report_mysign.mau_email_thong_bao_hoan_thanh_ky_so_quyet_toan_thoi_viec, cc1_hcm_payslip_ |
| stacked_overrides | Trung bình | action_payslip_cancel | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_payroll, xb_hr_payroll_account, xb_hr_payroll_meal, xb_hr_expense_payroll); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:50 | Trường is_payslip_trial không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:104 | Trường cost_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:114 | Trường date_confirmed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:119 | Trường refund_for_payslip_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:121 | Trường refund_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:141 | Trường duty_working_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:150 | Trường leave_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:155 | Trường unpaid_leave_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:160 | Trường worked_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:166 | Trường work_entry_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:187 | Trường employee_partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip.py:188 | Trường employee_lang không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_attendance/models/hr_payslip.py:11 | Trường attendance_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_meal/models/hr_payslip.py:9 | Trường meals_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_timesheet_payroll/models/hr_payslip.py:10 | Trường timesheet_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_portal_hr_payslip/models/hr_payslip.py:11 | Trường access_url không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_portal_hr_payslip/models/hr_payslip.py:12 | Trường access_token không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_timesheet_wfh/models/hr_payslip.py:9 | Trường pow_timesheet_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_payslip_report_mysign/models/hr_payslip.py:12 | Trường sign_request_ids không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub
