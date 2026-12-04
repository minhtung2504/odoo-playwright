# Hồ sơ kỹ thuật: `hr.contract`

Mô tả: Employee Contract  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `analytic.mixin`  
Thuộc tính: _description=Employee Contract

## Số liệu

- Trường: 107 (Xboss 77, chuẩn bị sửa 11)
- Hàm: 212 (ghi đè hàm chuẩn 20, ghi đè không gọi super 16)
- Nút: 28 (Xboss 27); báo cáo 1; cron 3; record rule 6
- Phát hiện: {'Cao': 22, 'Trung bình': 40, 'Thấp': 12, 'Thông tin': 41}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_contract | Chuẩn Odoo | define | models/hr_contract.py:18 |
| hr_job_category | Tùy chỉnh Xboss | extend | models/hr.py:23 |
| hr_work_entry_contract | Chuẩn Odoo | extend | models/hr_contract.py:20 |
| xb_hr_contract | Tùy chỉnh Xboss | extend | models/hr_contract.py:9 |
| xb_hr_contract_sign | Tùy chỉnh Xboss | extend | models/hr_contract.py:8 |
| xb_hr_shift_rotation | Tùy chỉnh Xboss | extend | models/hr_contract.py:7 |
| hr_work_entry_holidays | Chuẩn Odoo | extend | models/hr_contract.py:12 |
| xb_hr_attendance_validation | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |
| xb_hr_contract_salary | Tùy chỉnh Xboss | extend | models/hr_contract.py:18 |
| xb_hr_seniority | Tùy chỉnh Xboss | extend | models/hr_contract.py:5 |
| xb_hr_work_entry_contract | Tùy chỉnh Xboss | extend | models/hr_contract.py:23 |
| xb_hr_contract_salary_holidays | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |
| xb_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_contract.py:13 |
| xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:8 |
| xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | extend | models/hr_contract.py:11 |
| xb_hr_work_entry_holidays | Tùy chỉnh Xboss | extend | models/hr_contract.py:5 |
| cc1_planning | Tùy chỉnh Xboss | extend | models/hr_contract.py:9 |
| xb_hr_overtime_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:7 |
| xb_hr_overtime_timesheet | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_contract.py:20 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | extend | models/hr_contract.py:15 |
| xb_hr_work_entry_contract_manual_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:3 |
| xb_hr_work_entry_contract_planning_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:11 |
| xb_hr_contract_appendix | Tùy chỉnh Xboss | extend | models/hr_contract.py:8 |
| xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | extend | models/hr_contract.py:7 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_overtime_timesheet_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_payroll_meal | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_timesheet_payroll | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| xb_hr_work_entry_contract_attendance_planning_manual_attendance | Tùy chỉnh Xboss | extend | models/hr_contract.py:3 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/hr_contract.py:5 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/hr_employee.py:14 |
| cc1_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_contract.py:11 |
| cc1_hcm_contract_sign | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |
| cc1_hr_contract_report | Tùy chỉnh Xboss | extend | models/hr_contract.py:22 |
| cc1_hr_leave_accrual_plan | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |
| hotfix_cc1_hcm_2 | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| hotfix_cc1_hcm_6 | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| hotfix_cc1_hcm_7 | Tùy chỉnh Xboss | extend | models/hr_contract.py:4 |
| hotfix_cc1_hcm_payslip_1 | Tùy chỉnh Xboss | extend | models/hr_contract.py:92 |
| hotfix_cc1_hcm_payslip_2 | Tùy chỉnh Xboss | extend | models/hr_contract.py:97 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_contract.py:5 |
| hotfix_cc1_hr_contract_report_2 | Tùy chỉnh Xboss | extend | models/hr_contract.py:7 |
| hotfix_cc1_hr_contract_report_property_template | Tùy chỉnh Xboss | extend | models/hr_contract.py:9 |
| xb_hr_contract_mysign | Tùy chỉnh Xboss | extend | models/hr_contract.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Contract Reference | `name` | Char | Chuẩn bị ghi đè | True | False | - | compute `_compute_name` (lưu) | - | hr_contract:24 | xb_hr_contract, cc1_hcm_payslip |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_contract:25 | - |
| Salary Structure Type | `structure_type_id` | Many2one | Chuẩn bị ghi đè | True | False | lambda self: self._default_structure_type_id() | compute `_compute_structure_type_id` (lưu) | hr.payroll.structure.type | hr_contract:26 | xb_hr_contract |
| Employee | `employee_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | hr.employee | hr_contract:27 | cc1_hcm |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_employee_contract` (lưu) | hr.department | hr_contract:28 | - |
| Job Position | `job_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_employee_contract` (lưu) | hr.job | hr_contract:30 | xb_hr_contract |
| Contract Start Date | `date_start` | Date | Chuẩn bị ghi đè | True | - | fields.Date.today | - | - | hr_contract:32 | xb_hr_contract |
| Actual Termination Date | `date_end` | Date | Chuẩn bị ghi đè | - | - | - | - | - | hr_contract:33 | xb_hr_contract |
| End of Trial Period | `trial_date_end` | Date | Chuẩn bị ghi đè | - | False | - | compute `_compute_trial_date_end` (lưu) | - | hr_contract:35 | xb_hr_contract, cc1_hcm |
| Working Schedule | `resource_calendar_id` | Many2one | Chuẩn bị ghi đè | - | False | lambda self: self.env.company.resource_calendar_id.id | compute `_compute_employee_contract` (lưu) | resource.calendar | hr_contract:37 | cc1_hcm |
| Basic Wage | `wage` | Monetary | Chuẩn bị ghi đè | True | False | - | compute `_compute_wage` (lưu) | - | hr_contract:41 | xb_hr_payroll |
| Contract Wage | `contract_wage` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_contract_wage` | - | hr_contract:42 | - |
| Notes | `notes` | Html | Chuẩn Odoo | - | - | - | - | - | hr_contract:43 | - |
| Status | `state` | Selection | Chuẩn Odoo | - | - | draft | - | `draft` = New; `open` = Running; `close` = Expired; `cancel` = Cancelled | hr_contract:44 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | True | False | lambda self: self.env.company | compute `_compute_employee_contract` (lưu) | res.company | hr_contract:51 | - |
| Company country | `company_country_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.country_id` | res.country | hr_contract:53 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | True | - | related `company_country_id.code` | - | hr_contract:54 | - |
| Contract Type | `contract_type_id` | Many2one | Chuẩn bị ghi đè | True | - | lambda self: self._get_default_contract_type_id() | - | hr.contract.type | hr_contract:55 | xb_hr_contract |
| - | `contracts_count` | Integer | Chuẩn Odoo | - | - | - | related `employee_id.contracts_count` | - | hr_contract:56 | - |
| Kanban State | `kanban_state` | Selection | Chuẩn Odoo | - | - | normal | - | `normal` = Grey; `done` = Green; `blocked` = Red | hr_contract:64 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.currency_id` | - | hr_contract:69 | - |
| Work Permit No | `permit_no` | Char | Chuẩn Odoo | - | False | - | related `employee_id.permit_no` | - | hr_contract:70 | - |
| Visa No | `visa_no` | Char | Chuẩn Odoo | - | False | - | related `employee_id.visa_no` | - | hr_contract:71 | - |
| HR Responsible | `hr_responsible_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | hr_contract:76 | - |
| - | `calendar_mismatch` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_calendar_mismatch` | - | hr_contract:78 | - |
| - | `first_contract_date` | Date | Chuẩn Odoo | - | - | - | related `employee_id.first_contract_date` | - | hr_contract:79 | - |
| Generated From | `date_generated_from` | Datetime | Chuẩn Odoo | True | True | lambda self: datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) | - | - | hr_work_entry_contract:24 | - |
| Generated To | `date_generated_to` | Datetime | Chuẩn Odoo | True | True | lambda self: datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) | - | - | hr_work_entry_contract:26 | - |
| Last Generation Date | `last_generation_date` | Date | Chuẩn Odoo | - | True | - | - | - | hr_work_entry_contract:28 | - |
| - | `work_entry_source` | Selection | Chuẩn bị ghi đè | True | - | attendance | - | `calendar` = Working Schedule | hr_work_entry_contract:29 | xb_hr_work_entry_contract, xb_hr_work_entry_contract_attendance, xb_hr_work_entry_contract_planning, cc1_hcm_payslip |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | lambda self: self._default_code() | - | - | xb_hr_contract:25 | cc1_hcm |
| Work Address | `address_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_address_id` (lưu) | res.partner | xb_hr_contract:29 | cc1_hcm |
| Mode | `mode` | Selection | Tùy chỉnh Xboss | True | - | lambda self: self._default_mode() | - | `new` = New; `renewal` = Renewal | xb_hr_contract:31 | xb_hr_contract_appendix |
| Contract End Date | `contract_date_end` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract:49 | - |
| Number Of Times Contract | `number_of_times_contract` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_hr_contract:58 | - |
| Signed Date | `signed_date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_signed_date` (lưu) | - | xb_hr_contract:60 | - |
| Signed By | `signer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_contract:61 | cc1_hcm |
| Requested Signatures | `sign_request_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sign.request | xb_hr_contract_sign:12 | - |
| - | `sign_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sign_request_count` | - | xb_hr_contract_sign:13 | - |
| Accepted Shift Rotation | `accept_shift_rotation` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_shift_rotation:10 | - |
| Shift Rotation Rule | `rule_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | shift.rotation.rule | xb_hr_shift_rotation:11 | - |
| Begin Rule Line | `begin_shift_rotation_rule_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | shift.rotation.rule.line | xb_hr_shift_rotation:12 | - |
| Shift Schedule | `shift_scheduling_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | shift.scheduling.line | xb_hr_shift_rotation:14 | - |
| Origin Contract | `origin_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_salary:21 | - |
| Is origin contract a contract template? | `is_origin_contract_template` | Boolean | Tùy chỉnh Xboss | - | True | - | compute `_compute_is_origin_contract_template` | - | xb_hr_contract_salary:22 | - |
| Created From Token | `hash_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_salary:23 | - |
| - | `applicant_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.applicant | xb_hr_contract_salary:24 | cc1_hcm_recruitment |
| Proposed Contracts Count | `contract_reviews_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_reviews_count` | - | xb_hr_contract_salary:25 | - |
| Contract Template | `default_contract_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_default_contract` (lưu) | hr.contract | xb_hr_contract_salary:26 | - |
| New Contract Document Template | `sign_template_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_sign_template_id` (lưu) | sign.template | xb_hr_contract_salary:31 | - |
| Contract Update Document Template | `contract_update_template_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_contract_update_template_id` (lưu) | sign.template | xb_hr_contract_salary:33 | - |
| # Signatures | `signatures_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_signatures_count` | - | xb_hr_contract_salary:37 | - |
| - | `image_1920_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_salary:39 | - |
| - | `image_1920` | Image | Tùy chỉnh Xboss | - | False | - | related `employee_id.image_1920` | - | xb_hr_contract_salary:40 | - |
| Extra Time Off | `holidays` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_salary:42 | - |
| Wage with Holidays | `wage_with_holidays` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_wage_with_holidays` | - | xb_hr_contract_salary:44 | - |
| Wage on Payroll | `wage_on_signature` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_salary:46 | cc1_hcm |
| - | `salary_offer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract.salary.offer | xb_hr_contract_salary:47 | - |
| - | `salary_offers_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_salary_offers_count` | - | xb_hr_contract_salary:48 | - |
| Yearly Cost (Real) | `final_yearly_costs` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_final_yearly_costs` (lưu) | - | xb_hr_contract_salary:51 | - |
| Monthly Cost (Real) | `monthly_yearly_costs` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_monthly_yearly_costs` | - | xb_hr_contract_salary:58 | - |
| Contract Age in years | `years` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_age` | - | xb_hr_seniority:8 | - |
| Contract Age in months | `months` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_age` | - | xb_hr_seniority:9 | - |
| Contract Age | `contract_age_text` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_age` | - | xb_hr_seniority:10 | - |
| Allocation | `leave_allocation_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.leave.allocation | xb_hr_contract_salary_holidays:9 | - |
| Overtime Recognition Mode | `overtime_recognition_mode` | Selection | Tùy chỉnh Xboss | - | - | False | - | `OVERTIME_RECOGNITION_MODE` | xb_hr_overtime:16 | xb_hr_overtime_attendance, xb_hr_overtime_timesheet, xb_hr_overtime_timesheet_attendance |
| Overtime Plan Lines | `overtime_plan_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.overtime.plan.line | xb_hr_overtime:21 | - |
| - | `overtime_plans_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_plans_count` | - | xb_hr_overtime:22 | - |
| Overtime Base Mode | `overtime_base_mode` | Selection | Tùy chỉnh Xboss | True | - | wage_and_advantages | - | `manual` = Manual Input; `wage` = Basic Wage | xb_hr_overtime:23 | xb_hr_overtime_payroll, cc1_hcm_payslip |
| Overtime Base Amount | `overtime_base_amount` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_overtime_base_amount` (lưu) | - | xb_hr_overtime:31 | cc1_hcm |
| Salary Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_structure` (lưu) | hr.payroll.structure | xb_hr_payroll:34 | - |
| 13th-Month Salary Structure | `thirteen_month_struct_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_structure` (lưu) | hr.payroll.structure | xb_hr_payroll:38 | - |
| Monthly Advantages | `advantage_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract.advantage | xb_hr_payroll:43 | - |
| Gross Salary | `gross_salary` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_gross_sal` (lưu) | - | xb_hr_payroll:44 | - |
| Total Advantages | `total_advantage` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_advantage` (lưu) | - | xb_hr_payroll:45 | - |
| Payroll Contribution Types | `payroll_contribution_type_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_payroll_contribution_type_ids` (lưu) | hr.payroll.contribution.type | xb_hr_payroll:46 | cc1_hcm_payslip |
| Payroll Contribution Registers | `payroll_contribution_register_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payroll_contribution_registers` (lưu) | hr.payroll.contribution.register | xb_hr_payroll:51 | - |
| Personal Tax Policy | `personal_tax_policy` | Selection | Tùy chỉnh Xboss | True | False | escalation | compute `_compute_from_contract_type_id` (lưu) | `TAX_POLICY` | xb_hr_payroll:55 | - |
| Tax Rule | `personal_tax_rule_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_tax_rule` (lưu) | personal.tax.rule | xb_hr_payroll:63 | cc1_hcm |
| - | `payslip_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip | xb_hr_payroll:68 | - |
| Payslips Count | `payslips_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslips_count` | - | xb_hr_payroll:70 | - |
| Salary Computation Mode | `salary_computation_mode` | Selection | Tùy chỉnh Xboss | True | False | day_basis | compute `_compute_from_contract_type_id` (lưu) | `hour_basis` = Hour Basis; `day_basis` = Day Basis | xb_hr_payroll:71 | cc1_hcm_payslip |
| Payslips Auto-Generation | `payslips_auto_generation` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_payslips_auto_generation` (lưu) | - | xb_hr_payroll:79 | - |
| Timesheet Approval | `timesheet_approval` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_timesheet_approval` (lưu) | - | xb_hr_timesheet_approval:7 | - |
| Enable Planning for Attendance | `use_planning_for_attendance` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_use_planning_for_attendance` (lưu) | - | xb_hr_work_entry_contract_attendance_planning:18 | - |
| Is an Appendix | `is_appendix` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_appendix:27 | - |
| Parent Contract | `parent_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_appendix:30 | - |
| Base Contract | `parent_origin_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_appendix:34 | - |
| Appendices | `appendix_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_appendix:37 | - |
| Appendix Count | `appendix_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_appendix_count` | - | xb_hr_contract_appendix:40 | - |
| Former Wage | `former_wage` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_contract_appendix:43 | - |
| Leave Allocation | `leave_allocation_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.leave.allocation | xb_hr_leave_accrual_plan:10 | - |
| Annual Leave Pay | `annual_leave_ap_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_annual_leave_ap_ids` (lưu) | hr.leave.accrual.plan | xb_hr_leave_accrual_plan:12 | - |
| Expense Account | `account_expense_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_hr_payroll_account:15 | - |
| Salary Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._get_default_journal_id() | - | account.journal | xb_hr_payroll_account:20 | - |
| Administrative Region | `administrative_region_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_administrative_region_id` (lưu) | administrative.region | xb_hr_payroll_administrative_region:7 | - |
| Administrative Region Payroll Contributions | `admin_region_payroll_contrib_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_admin_region_payroll_contrib_ids` | admin.region.payroll.contrib | xb_hr_payroll_administrative_region:9 | - |
| Set Meal Price | `set_pay_per_meal` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll_meal:7 | - |
| Pay Per Meal | `pay_per_meal` | Monetary | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.meal_emp_price or 0.0 | - | - | xb_hr_payroll_meal:10 | - |
| Payroll Timesheet Enabled | `payroll_timesheet_enabled` | Boolean | Tùy chỉnh Xboss | - | False | False | compute `_compute_payroll_timesheet_enabled` (lưu) | - | xb_hr_timesheet_payroll:7 | - |
| Job Level | `job_level_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_employee_contract` (lưu) | hr.employee.grade | cc1_hcm:16 | - |
| Email | `work_email` | Char | Tùy chỉnh Xboss | - | - | - | related `employee_id.work_email` | - | cc1_hcm:19 | - |
| - | `job_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `contract_type_id.job_type` | - | cc1_hcm:20 | - |
| Probation Salary Percentage | `probation_salary_percentage` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:24 | - |
| Days before receive result | `day_before_receive_expire` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_day_before_receive_expire` | - | cc1_hcm:28 | - |
| Authorized Signer | `is_authorized_signer` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_cc1_hcm_7:7 | - |
| - | `is_from_applicant` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_from_applicant` (lưu) | - | cc1_hcm_recruitment:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `accept_shift_rotation` | field_default | - | xb_hr_shift_rotation |
| `active` | field_default | True | hr_contract |
| `address_id` | compute | ['company_id'] | cc1_hcm |
| `admin_region_payroll_contrib_ids` | compute | ['administrative_region_id', 'payroll_contribution_type_ids'] | xb_hr_payroll_administrative_region |
| `administrative_region_id` | compute | ['employee_id'] | xb_hr_payroll_administrative_region |
| `annual_leave_ap_ids` | compute | ['contract_type_id'] | xb_hr_leave_accrual_plan |
| `appendix_count` | compute | ['appendix_ids'] | xb_hr_contract_appendix |
| `calendar_mismatch` | compute | ['employee_id.resource_calendar_id', 'resource_calendar_id'] | hr_contract |
| `code` | field_default | lambda self: self._default_code() | cc1_hcm |
| `code` | create_override | - | xb_hr_contract |
| `code` | create_override | - | cc1_hcm |
| `company_country_id` | related | company_id.country_id | - |
| `company_id` | field_default | lambda self: self.env.company | hr_contract |
| `company_id` | compute | ['employee_id', 'structure_type_id', 'employee_id'] | cc1_hcm |
| `contract_age_text` | compute | ['date_start', 'date_end'] | xb_hr_seniority |
| `contract_date_end` | onchange | ['date_start', 'contract_type_id'] | cc1_hcm_payslip _onchange_set_contract_date_end |
| `contract_reviews_count` | compute | ['origin_contract_id'] | xb_hr_contract_salary |
| `contract_type_id` | field_default | lambda self: self._get_default_contract_type_id() | xb_hr_contract |
| `contract_update_template_id` | compute | ['default_contract_id'] | xb_hr_contract_salary |
| `contract_wage` | compute | ['wage', 'wage', 'wage_on_signature'] | xb_hr_contract_salary |
| `contracts_count` | related | employee_id.contracts_count | - |
| `country_code` | related | company_country_id.code | - |
| `currency_id` | related | company_id.currency_id | - |
| `date_end` | onchange | ['contract_date_end'] | xb_hr_contract _onchange_contract_date_end |
| `date_end` | onchange | ['date_start', 'contract_type_id'] | cc1_hcm_payslip _onchange_set_contract_date_end |
| `date_generated_from` | field_default | lambda self: datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) | hr_work_entry_contract |
| `date_generated_to` | field_default | lambda self: datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) | hr_work_entry_contract |
| `date_start` | field_default | fields.Date.today | xb_hr_contract |
| `day_before_receive_expire` | compute | - | cc1_hcm |
| `default_contract_id` | compute | ['job_id'] | xb_hr_contract_salary |
| `department_id` | compute | ['employee_id', 'structure_type_id', 'employee_id'] | cc1_hcm |
| `final_yearly_costs` | onchange | ['final_yearly_costs'] | xb_hr_contract_salary _onchange_final_yearly_costs |
| `final_yearly_costs` | compute | ["lambda self: ('wage', 'structure_type_id.salary_benefits_ids.res_field_id', 'structure_type_id.salary_benefits_ids.impacts_net_salary', *self._get_benefit_fields())"] | xb_hr_contract_salary |
| `first_contract_date` | related | employee_id.first_contract_date | - |
| `gross_salary` | compute | ['wage', 'advantage_ids', 'advantage_ids.amount', 'advantage_ids.amount_type', 'wage', 'total_advantage'] | cc1_hcm_payslip |
| `hr_responsible_id` | onchange | ['default_contract_id'] | xb_hr_contract_salary _onchange_default_contract_id |
| `image_1920` | related | employee_id.image_1920 | - |
| `is_appendix` | action_context | True | xb_hr_contract_appendix action_hr_appendix |
| `is_from_applicant` | compute | ['applicant_id'] | cc1_hcm_recruitment |
| `is_origin_contract_template` | compute | ['origin_contract_id'] | xb_hr_contract_salary |
| `job_id` | compute | ['employee_id', 'structure_type_id', 'employee_id'] | cc1_hcm |
| `job_level_id` | compute | ['employee_id', 'structure_type_id', 'employee_id'] | cc1_hcm |
| `job_type` | related | contract_type_id.job_type | - |
| `journal_id` | field_default | lambda self: self._get_default_journal_id() | xb_hr_payroll_account |
| `kanban_state` | field_default | normal | hr_contract |
| `mode` | field_default | lambda self: self._default_mode() | xb_hr_contract_appendix |
| `monthly_yearly_costs` | compute | ['final_yearly_costs'] | xb_hr_contract_salary |
| `months` | compute | ['date_start', 'date_end'] | xb_hr_seniority |
| `name` | compute | ['contract_type_id', 'employee_id'] | cc1_hcm_payslip |
| `number_of_times_contract` | field_default | 1 | xb_hr_contract |
| `overtime_base_amount` | compute | ['overtime_base_mode', 'wage', 'advantage_ids', 'advantage_ids.amount', 'gross_salary'] | xb_hr_overtime_payroll |
| `overtime_base_mode` | field_default | wage_and_advantages | cc1_hcm_payslip |
| `overtime_plans_count` | compute | - | xb_hr_overtime |
| `overtime_recognition_mode` | field_default | - | xb_hr_overtime_timesheet_attendance |
| `pay_per_meal` | field_default | lambda self: self.env.company.meal_emp_price or 0.0 | xb_hr_payroll_meal |
| `payroll_contribution_register_ids` | compute | ['employee_id', 'payroll_contribution_type_ids'] | xb_hr_payroll |
| `payroll_contribution_type_ids` | compute | ['contract_type_id'] | cc1_hcm_payslip |
| `payroll_timesheet_enabled` | field_default | - | xb_hr_timesheet_payroll |
| `payroll_timesheet_enabled` | compute | ['job_id'] | xb_hr_timesheet_payroll |
| `payslips_auto_generation` | compute | ['company_id'] | xb_hr_payroll |
| `payslips_count` | compute | - | xb_hr_payroll |
| `permit_no` | related | employee_id.permit_no | - |
| `personal_tax_policy` | field_default | escalation | xb_hr_payroll |
| `personal_tax_policy` | default_get | - | cc1_hcm_payslip |
| `personal_tax_policy` | compute | ['contract_type_id'] | xb_hr_payroll |
| `personal_tax_rule_id` | compute | ['personal_tax_policy', 'company_id', 'contract_type_id'] | xb_hr_payroll |
| `resource_calendar_id` | field_default | lambda self: self.env.company.resource_calendar_id.id | cc1_hcm |
| `resource_calendar_id` | onchange | ['structure_type_id'] | hr_contract _onchange_structure_type_id |
| `resource_calendar_id` | compute | ['employee_id', 'structure_type_id', 'employee_id'] | cc1_hcm |
| `salary_computation_mode` | field_default | day_basis | cc1_hcm_payslip |
| `salary_computation_mode` | compute | ['contract_type_id'] | xb_hr_payroll |
| `salary_offers_count` | compute | - | xb_hr_contract_salary |
| `sign_request_count` | compute | ['sign_request_ids'] | xb_hr_contract_sign |
| `sign_template_id` | compute | ['default_contract_id'] | xb_hr_contract_salary |
| `signatures_count` | compute | ['sign_request_ids.nb_closed'] | xb_hr_contract_salary |
| `signed_date` | compute | ['date_start'] | xb_hr_contract |
| `state` | field_default | draft | hr_contract |
| `struct_id` | compute | ['structure_type_id'] | xb_hr_payroll |
| `structure_type_id` | field_default | lambda self: self._default_structure_type_id() | xb_hr_contract |
| `structure_type_id` | compute | ['company_id', 'company_id', 'job_id'] | xb_hr_contract_salary |
| `thirteen_month_struct_id` | compute | ['structure_type_id'] | xb_hr_payroll |
| `timesheet_approval` | compute | ['department_id', 'job_id'] | xb_hr_timesheet_approval |
| `total_advantage` | compute | ['advantage_ids', 'advantage_ids.amount', 'advantage_ids.amount_type', 'advantage_ids', 'advantage_ids.amount', 'advantage_ids.amount_type', 'advantage_ids.is_in_contract'] | cc1_hcm_payslip |
| `trial_date_end` | onchange | ['contract_type_id'] | cc1_hcm _onchange_contract_type_id |
| `trial_date_end` | compute | ['contract_type_id', 'date_end', 'contract_date_end'] | cc1_hcm |
| `use_planning_for_attendance` | compute | ['resource_calendar_id', 'work_entry_source'] | xb_hr_work_entry_contract_attendance_planning |
| `visa_no` | related | employee_id.visa_no | - |
| `wage` | onchange | ['final_yearly_costs'] | xb_hr_contract_salary _onchange_final_yearly_costs |
| `wage` | onchange | ['wage_on_signature', 'probation_salary_percentage'] | cc1_hcm _onchange_set_wage_probation |
| `wage` | compute | ['job_id'] | xb_hr_payroll |
| `wage_with_holidays` | compute | ['holidays', 'wage', 'final_yearly_costs'] | xb_hr_contract_salary |
| `work_email` | related | employee_id.work_email | - |
| `work_entry_source` | field_default | attendance | cc1_hcm_payslip |
| `years` | compute | ['date_start', 'date_end'] | xb_hr_seniority |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_structure_type_id` | structure_type_id | resource_calendar_id | hr_contract/models/hr_contract.py:120 |
| `_onchange_contract_date_end` | contract_date_end | date_end | xb_hr_contract/models/hr_contract.py:73 |
| `_onchange_default_contract_id` | default_contract_id | hr_responsible_id | xb_hr_contract_salary/models/hr_contract.py:91 |
| `_onchange_wage_with_holidays` | wage_with_holidays | - | xb_hr_contract_salary/models/hr_contract.py:195 |
| `_onchange_final_yearly_costs` | final_yearly_costs | final_yearly_costs, wage | xb_hr_contract_salary/models/hr_contract.py:199 |
| `_onchange_set_contract_date_end` | date_start, contract_type_id | contract_date_end, date_end | cc1_hcm_payslip/models/hr_contract.py:49 |
| `_onchange_contract_type_id` | contract_type_id | trial_date_end | cc1_hcm/models/hr_contract.py:89 |
| `_onchange_set_wage_probation` | wage_on_signature, probation_salary_percentage | wage | cc1_hcm/models/hr_contract.py:94 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | contract_type_id, employee_id | cc1_hcm_payslip/models/hr_contract.py:23 |
| `structure_type_id` | `_compute_structure_type_id` | Có | company_id, company_id, job_id | xb_hr_contract_salary/models/hr_contract.py:185 |
| `department_id` | `_compute_employee_contract` | Có | employee_id, structure_type_id, employee_id | cc1_hcm/models/hr_contract.py:61 |
| `job_id` | `_compute_employee_contract` | Có | employee_id, structure_type_id, employee_id | cc1_hcm/models/hr_contract.py:61 |
| `trial_date_end` | `_compute_trial_date_end` | Có | contract_type_id, date_end, contract_date_end | cc1_hcm/models/hr_contract.py:77 |
| `resource_calendar_id` | `_compute_employee_contract` | Có | employee_id, structure_type_id, employee_id | cc1_hcm/models/hr_contract.py:61 |
| `wage` | `_compute_wage` | Có | job_id | xb_hr_payroll/models/hr_contract.py:289 |
| `contract_wage` | `_compute_contract_wage` | Không | wage, wage, wage_on_signature | xb_hr_contract_salary/models/hr_contract.py:69 |
| `company_id` | `_compute_employee_contract` | Có | employee_id, structure_type_id, employee_id | cc1_hcm/models/hr_contract.py:61 |
| `calendar_mismatch` | `_compute_calendar_mismatch` | Không | employee_id.resource_calendar_id, resource_calendar_id | hr_contract/models/hr_contract.py:82 |
| `address_id` | `_compute_address_id` | Có | company_id | cc1_hcm/models/hr_contract.py:83 |
| `signed_date` | `_compute_signed_date` | Có | date_start | xb_hr_contract/models/hr_contract.py:68 |
| `sign_request_count` | `_compute_sign_request_count` | Không | sign_request_ids | xb_hr_contract_sign/models/hr_contract.py:25 |
| `is_origin_contract_template` | `_compute_is_origin_contract_template` | Không | origin_contract_id | xb_hr_contract_salary/models/hr_contract.py:79 |
| `contract_reviews_count` | `_compute_contract_reviews_count` | Không | origin_contract_id | xb_hr_contract_salary/models/hr_contract.py:239 |
| `default_contract_id` | `_compute_default_contract` | Có | job_id | xb_hr_contract_salary/models/hr_contract.py:84 |
| `sign_template_id` | `_compute_sign_template_id` | Có | default_contract_id | xb_hr_contract_salary/models/hr_contract.py:245 |
| `contract_update_template_id` | `_compute_contract_update_template_id` | Có | default_contract_id | xb_hr_contract_salary/models/hr_contract.py:251 |
| `signatures_count` | `_compute_signatures_count` | Không | sign_request_ids.nb_closed | xb_hr_contract_salary/models/hr_contract.py:234 |
| `wage_with_holidays` | `_compute_wage_with_holidays` | Không | holidays, wage, final_yearly_costs | xb_hr_contract_salary/models/hr_contract.py:123 |
| `salary_offers_count` | `_compute_salary_offers_count` | Không | - | xb_hr_contract_salary/models/hr_contract.py:95 |
| `final_yearly_costs` | `_compute_final_yearly_costs` | Có | lambda self: ('wage', 'structure_type_id.salary_benefits_ids.res_field_id', 'structure_type_id.salary_benefits_ids.impacts_net_salary', *self._get_benefit_fields()) | xb_hr_contract_salary/models/hr_contract.py:180 |
| `monthly_yearly_costs` | `_compute_monthly_yearly_costs` | Không | final_yearly_costs | xb_hr_contract_salary/models/hr_contract.py:206 |
| `years` | `_compute_contract_age` | Không | date_start, date_end | xb_hr_seniority/models/hr_contract.py:13 |
| `months` | `_compute_contract_age` | Không | date_start, date_end | xb_hr_seniority/models/hr_contract.py:13 |
| `contract_age_text` | `_compute_contract_age` | Không | date_start, date_end | xb_hr_seniority/models/hr_contract.py:13 |
| `overtime_plans_count` | `_compute_overtime_plans_count` | Không | - | xb_hr_overtime/models/hr_contract.py:40 |
| `overtime_base_amount` | `_compute_overtime_base_amount` | Có | overtime_base_mode, wage, advantage_ids, advantage_ids.amount, gross_salary | xb_hr_overtime_payroll/models/hr_contract.py:18 |
| `struct_id` | `_compute_structure` | Có | structure_type_id | xb_hr_payroll/models/hr_contract.py:300 |
| `thirteen_month_struct_id` | `_compute_structure` | Có | structure_type_id | xb_hr_payroll/models/hr_contract.py:300 |
| `gross_salary` | `_compute_gross_sal` | Có | wage, advantage_ids, advantage_ids.amount, advantage_ids.amount_type, wage, total_advantage | cc1_hcm_payslip/models/hr_contract.py:68 |
| `total_advantage` | `_compute_total_advantage` | Có | advantage_ids, advantage_ids.amount, advantage_ids.amount_type, advantage_ids, advantage_ids.amount, advantage_ids.amount_type, advantage_ids.is_in_contract | cc1_hcm_payslip/models/hr_contract.py:60 |
| `payroll_contribution_type_ids` | `_compute_payroll_contribution_type_ids` | Có | contract_type_id | cc1_hcm_payslip/models/hr_contract.py:73 |
| `payroll_contribution_register_ids` | `_compute_payroll_contribution_registers` | Có | employee_id, payroll_contribution_type_ids | xb_hr_payroll/models/hr_contract.py:141 |
| `personal_tax_policy` | `_compute_from_contract_type_id` | Có | contract_type_id | xb_hr_payroll/models/hr_contract.py:294 |
| `personal_tax_rule_id` | `_compute_tax_rule` | Có | personal_tax_policy, company_id, contract_type_id | xb_hr_payroll/models/hr_contract.py:103 |
| `payslips_count` | `_compute_payslips_count` | Không | - | xb_hr_payroll/models/hr_contract.py:147 |
| `salary_computation_mode` | `_compute_from_contract_type_id` | Có | contract_type_id | xb_hr_payroll/models/hr_contract.py:294 |
| `payslips_auto_generation` | `_compute_payslips_auto_generation` | Có | company_id | xb_hr_payroll/models/hr_contract.py:86 |
| `timesheet_approval` | `_compute_timesheet_approval` | Có | department_id, job_id | xb_hr_timesheet_approval/models/hr_contract.py:15 |
| `use_planning_for_attendance` | `_compute_use_planning_for_attendance` | Có | resource_calendar_id, work_entry_source | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:26 |
| `appendix_count` | `_compute_appendix_count` | Không | appendix_ids | xb_hr_contract_appendix/models/hr_contract.py:72 |
| `annual_leave_ap_ids` | `_compute_annual_leave_ap_ids` | Có | contract_type_id | xb_hr_leave_accrual_plan/models/hr_contract.py:16 |
| `administrative_region_id` | `_compute_administrative_region_id` | Có | employee_id | xb_hr_payroll_administrative_region/models/hr_contract.py:13 |
| `admin_region_payroll_contrib_ids` | `_compute_admin_region_payroll_contrib_ids` | Không | administrative_region_id, payroll_contribution_type_ids | xb_hr_payroll_administrative_region/models/hr_contract.py:21 |
| `payroll_timesheet_enabled` | `_compute_payroll_timesheet_enabled` | Có | job_id | xb_hr_timesheet_payroll/models/hr_contract.py:13 |
| `job_level_id` | `_compute_employee_contract` | Có | employee_id, structure_type_id, employee_id | cc1_hcm/models/hr_contract.py:61 |
| `day_before_receive_expire` | `_compute_day_before_receive_expire` | Không | - | cc1_hcm/models/hr_contract.py:66 |
| `is_from_applicant` | `_compute_is_from_applicant` | Có | applicant_id | cc1_hcm_recruitment/models/hr_contract.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_current_contract` | employee_id, state, kanban_state, date_start, date_end | An employee can only have one contract at the same time. (Excluding Draft and Cancelled contracts).  Employee: %(employee_name)s | hr_contract/models/hr_contract.py:126 |
| `_check_dates` | date_start, date_end | Contract %(contract)s: start date (%(start)s) must be earlier than contract end date (%(end)s). | hr_contract/models/hr_contract.py:157 |
| `check_number_of_times_contract` | number_of_times_contract | Number Of Times Contract must be greater than 1 | xb_hr_contract/models/hr_contract.py:78 |
| `_unlink_if_sign_request_canceled` | - | You can't delete a contract linked to a signed document, archive it instead. | xb_hr_contract_sign/models/hr_contract.py:30 |
| `_check_shift_rotation_rule` | rule_id, begin_shift_rotation_rule_line_id | The 'shift rotation rule' %s has no line. Please select another one; The 'begin rule line' has no line. Please select another one | xb_hr_shift_rotation/models/hr_contract.py:17 |
| `_check_contracts` | date_start, date_end, state | - | hr_work_entry_holidays/models/hr_contract.py:17 |
| `_check_hr_responsible_id` | hr_responsible_id, sign_template_id | HR Responsible %s should be a User of Sign and have a valid email address when New Contract Document Template is specified | xb_hr_contract_salary/models/hr_contract.py:63 |
| `_unlink_except_contract_with_payslip` | - | You cannot delete the contract %s while it is still referred by the payslip %s. It is required to delete all the related payslip first. Or, you could close/cancel the contract. | xb_hr_payroll/models/hr_contract.py:343 |
| `_check_appendix_parent` | is_appendix, parent_contract_id, employee_id, state | %s must be based on an existing contract.; The employee of %s cannot be different from the employee in %s.; %s cannot be based on a contract that is in draft or canceled status.; %s will not need to be based on another contract.; %s has generated an appendix. This contract cannot be in draft or canceled status. | xb_hr_contract_appendix/models/hr_contract.py:48 |
| `_check_appendix_dates` | parent_contract_id, state, kanban_state, date_start, date_end | The term of %s cannot be earlier or later than the term of %s.; The end date of %s is earlier than the end date of %s. | xb_hr_contract_appendix/models/hr_contract.py:64 |
| `_check_contract_end_date` | is_appendix, contract_type_id, state, contract_date_end | %s is a fixed-term contract. Please add the end date for this contract.; %s must have the final effective date earlier than or equal to the contract end date. | cc1_hcm_payslip/models/hr_contract.py:41 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_open_contract_list` | object | contracts_count == 0 | hr_contract.group_hr_contract_manager | - | hr_contract |
| - | `open_sign_requests` | object | sign_request_count == 0 | xb_sign.group_sign_user | - | xb_hr_contract_sign |
| - | `action_view_origin_contract` | object | not origin_contract_id or is_origin_contract_template | - | - | xb_hr_contract_salary |
| - | `action_show_contract_reviews` | object | not employee_id or contract_reviews_count == 0 | - | - | xb_hr_contract_salary |
| - | `action_show_offers` | object | salary_offers_count == 0 | - | - | xb_hr_contract_salary |
| Generate Offer | `%(xb_hr_contract_salary.generate_simulation_link_action)d` | action | not employee_id | hr_contract.group_hr_contract_manager | - | xb_hr_contract_salary |
| - | `action_list_leaves` | object | not leave_allocation_id | - | - | xb_hr_contract_salary_holidays |
| - | `action_view_overtime_plans` | object | - | xb_hr_overtime.group_overtime_officer | - | xb_hr_overtime |
| - | `action_view_payslips` | object | - | hr.group_hr_user | - | xb_hr_payroll |
| View Registers | `action_view_registers` | object | - | - | - | xb_hr_payroll |
| Click to generate missing Payroll Contribution Registers from Contract Information | `generate_payroll_contribution_registers` | object | not payroll_contribution_type_ids | - | - | xb_hr_payroll |
| Create Appendix | `action_create_appendix` | object | is_appendix | - | Are you sure you want to create an appendix? | xb_hr_contract_appendix |
| - | `action_open_contract_list` | - | - | - | - | xb_hr_contract_appendix |
| - | `action_open_appendix_list` | object | is_appendix or not id | hr_contract.group_hr_contract_manager | - | xb_hr_contract_appendix |
| - | `action_open_contract_list` | - | - | - | - | xb_hr_contract_appendix |
| Contract Renewal | `action_contract_renewal` | object | not date_end or (state != 'open' or kanban_state != 'blocked') and state != 'close' | - | Are you sure you want to renew the contract for this employee? | cc1_hcm |
| Contract Termination | `action_terminate_contract` | object | state != 'open' or kanban_state == 'done' | - | Are you sure you want to terminate this contract? | cc1_hcm |
| Create Appendix | `action_create_appendix` | object | state != 'open' | - | Are you sure you want to create an appendix? | cc1_hcm |
| Create Appendix | `action_open_create_appendix_wizard` | object | state != 'close' or is_appendix | - | - | cc1_hcm |
| Update Data | `action_edit_simple_contract_data` | object | state not in ['open', 'close'] | - | - | cc1_hcm |
| - | `action_open_contract_list` | object | contracts_count == 0 or is_appendix | hr_contract.group_hr_contract_manager | - | cc1_hcm |
| - | `action_open_appendix_list` | object | is_appendix or not id | hr_contract.group_hr_contract_manager | - | cc1_hcm |
| - | `action_view_payslips` | object | - | hr.group_hr_user | - | cc1_hcm |
| - | `action_view_overtime_plans` | object | - | xb_hr_overtime.group_overtime_officer | - | cc1_hcm |
| Click to generate missing Payroll Contribution Registers from Contract Information | `generate_payroll_contribution_registers` | object | not payroll_contribution_type_ids | - | - | cc1_hcm |
| View Registers | `action_view_registers` | object | - | - | - | cc1_hcm |
| - | `open_sign_requests` | object | sign_request_count == 0 | xb_sign.group_sign_user | - | cc1_hcm_contract_sign |
| Create Appendix | `action_open_appendix_date_wizard` | object | state != 'close' or is_appendix | - | - | hotfix_cc1_hcm_6 |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:295 | Có | 1/11 | date_end, state, kanban_state, resource_calendar_id | - | - | 2 | - | gọi _assign_open_contract |
| 2 | hr_job_category | Tùy chỉnh Xboss | models/hr.py:64 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _remove_tags,_tag_employees |
| 3 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:433 | Có | 0/6 | - | - | - | 1 | - | gọi _cancel_work_entries,_get_fields_that_recompute_we |
| 4 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:15 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; message_post |
| 5 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:81 | Có | 0/6 | resource_calendar_id | tạo hr.leave | - | - | Changing the contract on this employee changes their working schedule in a period they already took leaves. Changing this working schedule changes the duration of these leaves in such a way the employ | message_post_with_source |
| 6 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:19 | Có | 3/3 | - | - | - | 2 | - | ghi đè chuẩn; gọi _get_affected_hr_attendance,_get_fields_to_trigger_recompute_hr_attendance |
| 7 | xb_hr_contract_salary_holidays | Tùy chỉnh Xboss | models/hr_contract.py:11 | Có | 0/2 | state | - | - | - | - | ghi đè chuẩn; message_post |
| 8 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:44 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 9 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:177 | Có | 3/1 | code | - | - | 2 | - | ghi đè chuẩn; message_post; gọi _generate_code_base_on_contract_type |

### `_get_more_vals_attendance_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:50 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:149 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_contract.py:13 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/hr_contract.py:19 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_hr_overtime_attendance | Tùy chỉnh Xboss | models/hr_contract.py:13 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_contract.py:30 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_attendance_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:88 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_contract.py:19 | Có | 1/8 | - | - | - | 1 | - | ghi đè chuẩn |
| 3 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/hr_contract.py:38 | Có | 1/8 | - | - | - | 1 | - | ghi đè chuẩn |
| 4 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_contract.py:41 | Có | 1/14 | - | - | - | 2 | - | ghi đè chuẩn |
| 5 | xb_hr_work_entry_contract_planning_attendance | Tùy chỉnh Xboss | models/hr_contract.py:14 | Có | 0/11 | - | - | - | 1 | - | ghi đè chuẩn |

### `_get_interval_work_entry_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:121 | Không | - | - | - | - | - | - | gọi _get_default_work_entry_type_id |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:204 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_contract.py:139 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_work_entry_contract_manual_attendance | Tùy chỉnh Xboss | models/hr_contract.py:6 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_hr_work_entry_contract_attendance_planning_manual_attendance | Tùy chỉnh Xboss | models/hr_contract.py:11 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_appendix_default_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:76 | Không | - | - | - | - | - | Unable to determine the employee of %s.; Unable to create an appendix for %s. This contract has expired. | - |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:92 | Có | 0/4 | advantage_ids | tạo ? | - | - | - | - |
| 3 | hotfix_cc1_hcm_6 | Tùy chỉnh Xboss | models/hr_contract.py:22 | Có | 0/2 | date_end | - | - | - | - | - |
| 4 | hotfix_cc1_hcm_payslip_1 | Tùy chỉnh Xboss | models/hr_contract.py:95 | Có | 0/4 | advantage_ids | tạo ? | - | - | - | - |
| 5 | hotfix_cc1_hcm_payslip_2 | Tùy chỉnh Xboss | models/hr_contract.py:100 | Có | 0/4 | advantage_ids | tạo ? | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:335 | Có | 0/4 | - | tạo ? | - | - | - | - |
| 2 | hr_job_category | Tùy chỉnh Xboss | models/hr.py:58 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:91 | Có | 1/0 | code | tạo ? | - | - | - | ghi đè chuẩn; số CT hr.contract |
| 4 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:11 | Có | 0/4 | - | tạo ? | - | 1 | - | ghi đè chuẩn |
| 5 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:153 | Có | 1/0 | code | tạo ? | - | - | - | ghi đè chuẩn; gọi _generate_code_base_on_contract_type |

### `_get_group_fields_for_payslip_consolidation`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:379 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_contract.py:68 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_contract.py:18 | Có | 0/2 | - | - | - | - | - | - |
| 4 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_employee.py:18 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_compute_employee_contract`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:94 | Không | - | company_id, department_id, job_id, resource_calendar_id | - | - | - | - | - |
| 2 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:84 | Có | 0/1 | resource_calendar_id | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:61 | Có | 0/1 | job_level_id | - | - | - | - | ghi đè chuẩn |

### `_get_employee_vals_to_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:165 | Không | - | department_id, job_id | - | - | - | - | - |
| 2 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_contract.py:30 | Có | 0/2 | administrative_region_id | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:417 | Có | 2/2 | grade_id | - | - | 1 | - | ghi đè chuẩn |

### `_get_more_vals_leave_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:54 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:35 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_contract.py:15 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_overtime_attendance_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:73 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:168 | Không | - | - | - | - | 1 | - | **ghi đè không super** |
| 3 | xb_hr_overtime_attendance | Tùy chỉnh Xboss | models/hr_contract.py:21 | Có | 0/15 | - | - | - | 2 | - | - |

### `action_print_mail_merge_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:25 | Không | - | - | - | - | 1 | Template is belong to other company: %s; You must up template file | mở ir.actions.act_url |
| 2 | hotfix_cc1_hr_contract_report_2 | Tùy chỉnh Xboss | models/hr_contract.py:10 | Không | - | - | - | - | 1 | Template is belong to other company: %s; You must up template file | **ghi đè không super**; mở ir.actions.act_url |
| 3 | hotfix_cc1_hr_contract_report_property_template | Tùy chỉnh Xboss | models/hr_contract.py:12 | Không | - | - | - | - | 1 | f'Template is belong to other company: {template_file_id.company_id.name}'; You must up template file | **ghi đè không super**; mở ir.actions.act_url |

### `_assign_open_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:275 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:93 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _generate_timeoff_accrual_plan_default |

### `_compute_contract_wage`
Decorator: `api.depends('wage', 'wage_on_signature')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:281 | Không | - | contract_wage | - | - | - | - | - |
| 2 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:69 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_gross_sal`
Decorator: `api.depends('wage', 'total_advantage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:91 | Không | - | gross_salary | - | - | - | - | - |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:68 | Không | - | gross_salary | - | - | - | - | - |

### `_compute_overtime_base_amount`
Decorator: `api.depends('advantage_ids', 'advantage_ids.amount', 'gross_salary')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:36 | Không | - | overtime_base_amount | - | - | - | - | gọi _get_overtime_base_amount |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_contract.py:18 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_structure_type_id`
Decorator: `api.depends('company_id', 'job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:102 | Không | - | structure_type_id | - | - | - | - | - |
| 2 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:185 | Có | 2/0 | structure_type_id | - | - | - | - | ghi đè chuẩn |

### `_compute_total_advantage`
Decorator: `api.depends('advantage_ids', 'advantage_ids.amount', 'advantage_ids.amount_type', 'advantage_ids.is_in_contract')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:97 | Không | - | total_advantage | - | - | - | - | - |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:60 | Không | - | total_advantage | - | - | - | - | - |

### `_default_mode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:18 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:11 | Có | 1/0 | - | - | - | - | - | - |

### `_get_advatage_amount_by_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:98 | Không | - | - | - | - | - | - | gọi get_contract_advatage_by_code |
| 2 | hotfix_cc1_hcm_2 | Tùy chỉnh Xboss | models/hr_contract.py:7 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi get_contract_advatage_by_code |

### `_get_bypassing_work_entry_type_codes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:57 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_contract.py:8 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `_get_contract_wage_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:291 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:72 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn; gọi _is_struct_from_country |

### `_get_contract_work_entries_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:131 | Không | - | resource.id | - | - | - | - | gọi _get_attendance_intervals,_get_bypassing_work_entry_type_codes,_get_resource_calendar_leaves |
| 2 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:79 | Không | - | resource.id | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _get_attendance_intervals,_get_bypassing_work_entry_type_codes,_get_overtime_attendance_intervals,_get_resource_calendar_leaves |

### `_get_contracts_to_close`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:335 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:257 | Có | 0/1 | - | - | - | - | - | - |

### `_get_interval_leave_work_entry_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:60 | Không | - | - | - | - | - | - | ref hr_work_entry_contract.work_entry_type_leave; gọi _get_leave_work_entry_type_dates |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:42 | Không | - | - | - | - | - | - | **ghi đè không super**; ref hr_work_entry_contract.work_entry_type_leave; gọi _get_leave_work_entry_type_dates |

### `_get_leave_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:76 | Không | - | - | - | - | - | - | gọi _get_sub_leave_domain |
| 2 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:397 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_get_leave_work_entry_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:46 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:29 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_month_cycle_start_end`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:119 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_contract.py:32 | Có | 4/0 | - | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_get_overtime_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:76 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:199 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_overtime_base_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:143 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_contract.py:21 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_overtime_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:59 | Không | - | contract | - | - | - | - | gọi _get_unavailable_intervals |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/hr_contract.py:13 | Có | 4/1 | contract | - | - | - | - | gọi _get_unavailable_intervals |

### `_get_report_templates_for_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:59 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_cc1_hr_contract_report_2 | Tùy chỉnh Xboss | models/hr_contract.py:43 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_salary_costs_factor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:86 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:210 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_get_sub_leave_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:73 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:74 | Có | 0/1 | - | - | - | - | - | - |

### `_get_valid_leave_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:127 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_contract.py:147 | Có | 5/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_work_hours_in_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:127 | Không | - | - | - | - | - | - | gọi _get_month_cycle_start_end |
| 2 | cc1_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:9 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_month_cycle_start_end |

### `_prepare_accrual_allocation_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:53 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:9 | Có | 0/4 | accrual_date_start, date_from | - | - | - | - | - |

### `_recompute_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:449 | Không | - | - | tạo hr.work.entry.regeneration.wizard | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:443 | Có | 1/1 | - | - | - | 1 | - | ghi đè chuẩn |

### `_remove_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:395 | Không | - | date_generated_from, date_generated_to | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:29 | Không | - | date_generated_from, date_generated_to | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `action_create_appendix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:126 | Không | - | create | - | - | 1 | -; This is not a valid contract! No employees are linked to this contract.; A valid contract could not be found as the basis for the appendix. | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:290 | Có | 1/0 | - | - | - | - | - | - |

### `action_print_contract_report_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:45 | Không | - | - | - | - | - | No report templates configured on this contract type. | gọi _get_report_templates_for_wizard |
| 2 | hotfix_cc1_hr_contract_report_2 | Tùy chỉnh Xboss | models/hr_contract.py:29 | Không | - | - | - | - | - | No report templates configured on this contract type. | **ghi đè không super**; gọi _get_report_templates_for_wizard |

### `action_signature_request_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:48 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:22 | Có | 0/8 | - | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_contract.py:26 | Có | 4/0 | - | - | - | 3 | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:252 | Có | 0/1 | - | - | - | - | You cannot duplicate an contract. | - |

### `generate_payroll_contribution_registers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:118 | Không | - | payroll_contribution_register_ids | tạo hr.payroll.contribution.register | - | - | Please select an employee first! | gọi _compute_payroll_contribution_registers,write |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:79 | Có | 0/1 | - | - | - | - | - | - |

### `open_sign_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:35 | Không | - | - | - | - | - | - | mở sign.request |
| 2 | cc1_hcm_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:11 | Không | - | - | - | - | - | - | **ghi đè không super**; mở sign.request |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_job_category | Tùy chỉnh Xboss | models/hr.py:89 | Có | 1/0 | - | - | - | - | - | - |
| 2 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:31 | Có | 1/3 | - | - | - | 1 | - | gọi _get_affected_hr_attendance |

### `update_state`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:175 | Không | - | - | - | - | - | - | activity_schedule,message_post |
| 2 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:234 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; activity_schedule,message_post; gọi _get_contracts_to_close |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:50 | Có | 0/1 | - | - | 1 | - | - | - |

### `_benefit_black_list`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:166 | Không | - | - | - | - | - | - | - |

### `_benefit_white_list`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:172 | Không | - | - | - | - | - | - | - |

### `_cancel_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:415 | Không | - | - | - | - | 2 | - | - |

### `_check_appendix_dates`
Decorator: `api.constrains('parent_contract_id', 'state', 'kanban_state', 'date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:64 | Không | - | - | - | - | - | The term of %s cannot be earlier or later than the term of %s.; The end date of %s is earlier than the end date of %s. | - |

### `_check_appendix_parent`
Decorator: `api.constrains('is_appendix', 'parent_contract_id', 'employee_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:48 | Không | - | - | - | - | - | %s must be based on an existing contract.; The employee of %s cannot be different from the employee in %s.; %s cannot be based on a contract that is in draft or canceled status.; %s will not need to b | - |

### `_check_contract_end_date`
Decorator: `api.constrains('is_appendix', 'contract_type_id', 'state', 'contract_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:41 | Không | - | - | - | - | - | %s is a fixed-term contract. Please add the end date for this contract.; %s must have the final effective date earlier than or equal to the contract end date. | - |

### `_check_contracts`
Decorator: `api.constrains('date_start', 'date_end', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:17 | Không | - | - | - | - | - | - | gọi _get_leaves |

### `_check_current_contract`
Decorator: `api.constrains('employee_id', 'state', 'kanban_state', 'date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:126 | Không | - | - | - | - | - | An employee can only have one contract at the same time. (Excluding Draft and Cancelled contracts).  Employee: %(employee_name)s | - |

### `_check_dates`
Decorator: `api.constrains('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:157 | Không | - | - | - | - | - | Contract %(contract)s: start date (%(start)s) must be earlier than contract end date (%(end)s). | - |

### `_check_hr_responsible_id`
Decorator: `api.constrains('hr_responsible_id', 'sign_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:63 | Không | - | - | - | - | - | HR Responsible %s should be a User of Sign and have a valid email address when New Contract Document Template is specified | - |

### `_check_shift_rotation_rule`
Decorator: `api.constrains('rule_id', 'begin_shift_rotation_rule_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_shift_rotation | Tùy chỉnh Xboss | models/hr_contract.py:17 | Không | - | - | - | - | - | The 'shift rotation rule' %s has no line. Please select another one; The 'begin rule line' has no line. Please select another one | - |

### `_clean_redundant_salary_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:261 | Không | - | - | - | - | - | - | nuốt lỗi; gọi unlink |

### `_compute_address_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:83 | Không | - | address_id | - | - | - | - | - |

### `_compute_admin_region_payroll_contrib_ids`
Decorator: `api.depends('administrative_region_id', 'payroll_contribution_type_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_contract.py:21 | Không | - | admin_region_payroll_contrib_ids | - | - | - | - | gọi _get_admin_region_payroll_contrib_domain |

### `_compute_administrative_region_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_contract.py:13 | Không | - | administrative_region_id | - | - | - | - | - |

### `_compute_annual_leave_ap_ids`
Decorator: `api.depends('contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:16 | Không | - | annual_leave_ap_ids | - | - | - | - | - |

### `_compute_appendix_count`
Decorator: `api.depends('appendix_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:72 | Không | - | appendix_count | - | - | - | - | - |

### `_compute_calendar_mismatch`
Decorator: `api.depends('employee_id.resource_calendar_id', 'resource_calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:82 | Không | - | calendar_mismatch | - | - | - | - | - |

### `_compute_contract_age`
Decorator: `api.depends('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_contract.py:13 | Không | - | contract_age_text, months, years | - | - | - | - | - |

### `_compute_contract_reviews_count`
Decorator: `api.depends('origin_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:239 | Không | - | contract_reviews_count | - | - | - | - | - |

### `_compute_contract_update_template_id`
Decorator: `api.depends('default_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:251 | Không | - | contract_update_template_id | - | - | - | - | - |

### `_compute_day_before_receive_expire`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:66 | Không | - | day_before_receive_expire | - | - | - | - | - |

### `_compute_default_contract`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:84 | Không | - | default_contract_id | - | - | - | - | - |

### `_compute_final_yearly_costs`
Decorator: `api.depends(lambda self: ('wage', 'structure_type_id.salary_benefits_ids.res_field_id', 'structure_type_id.salary_benefits_ids.impacts_net_salary', *self._get_benefit_fields()))`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:180 | Không | - | final_yearly_costs | - | - | - | - | gọi _get_benefit_fields |

### `_compute_from_contract_type_id`
Decorator: `api.depends('contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:294 | Không | - | personal_tax_policy, salary_computation_mode | - | - | - | - | - |

### `_compute_is_from_applicant`
Decorator: `api.depends('applicant_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_contract.py:12 | Không | - | is_from_applicant | - | - | - | - | - |

### `_compute_is_origin_contract_template`
Decorator: `api.depends('origin_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:79 | Không | - | is_origin_contract_template | - | - | - | - | - |

### `_compute_monthly_yearly_costs`
Decorator: `api.depends('final_yearly_costs')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:206 | Không | - | monthly_yearly_costs | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('contract_type_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:23 | Không | - | name | - | - | - | - | - |

### `_compute_overtime_plans_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:40 | Không | - | overtime_plans_count | - | - | - | - | - |

### `_compute_payroll_contribution_registers`
Decorator: `api.depends('employee_id', 'payroll_contribution_type_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:141 | Không | - | payroll_contribution_register_ids | - | - | - | - | gọi _get_payroll_contribution_register_domain |

### `_compute_payroll_contribution_type_ids`
Decorator: `api.depends('contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:73 | Không | - | payroll_contribution_type_ids | - | - | - | - | - |

### `_compute_payroll_timesheet_enabled`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_contract.py:13 | Không | - | payroll_timesheet_enabled | - | - | - | - | - |

### `_compute_payslips_auto_generation`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:86 | Không | - | payslips_auto_generation | - | - | - | - | - |

### `_compute_payslips_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:147 | Không | - | payslips_count | - | - | - | - | - |

### `_compute_salary_offers_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:95 | Không | - | salary_offers_count | - | - | - | - | - |

### `_compute_sign_request_count`
Decorator: `api.depends('sign_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:25 | Không | - | sign_request_count | - | - | - | - | - |

### `_compute_sign_template_id`
Decorator: `api.depends('default_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:245 | Không | - | sign_template_id | - | - | - | - | - |

### `_compute_signatures_count`
Decorator: `api.depends('sign_request_ids.nb_closed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:234 | Không | - | signatures_count | - | - | - | - | - |

### `_compute_signed_date`
Decorator: `api.depends('date_start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:68 | Không | - | signed_date | - | - | - | - | - |

### `_compute_structure`
Decorator: `api.depends('structure_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:300 | Không | - | struct_id, thirteen_month_struct_id | - | - | - | - | - |

### `_compute_tax_rule`
Decorator: `api.depends('personal_tax_policy', 'company_id', 'contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:103 | Không | - | personal_tax_rule_id | - | - | - | - | - |

### `_compute_timesheet_approval`
Decorator: `api.depends('department_id', 'job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/hr_contract.py:15 | Không | - | timesheet_approval | - | - | - | - | - |

### `_compute_trial_date_end`
Decorator: `api.depends('contract_type_id', 'date_end', 'contract_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:77 | Không | - | trial_date_end | - | - | - | - | - |

### `_compute_use_planning_for_attendance`
Decorator: `api.depends('resource_calendar_id', 'work_entry_source')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_contract.py:26 | Không | - | use_planning_for_attendance | - | - | - | - | - |

### `_compute_wage`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:289 | Không | - | wage | - | - | - | - | - |

### `_compute_wage_with_holidays`
Decorator: `api.depends('holidays', 'wage', 'final_yearly_costs')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:123 | Không | - | wage_with_holidays | - | - | - | - | - |

### `_create_accrual_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:70 | Không | - | leave_allocation_ids | tạo hr.leave.allocation | - | - | - | message_post; gọi _prepare_accrual_allocation_data,write |

### `_create_sign_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:76 | Không | - | - | tạo ir.attachment; tạo sign.template | - | - | Missing report template config; Missing contract sign template: %s; Template %s contains signature fields that require non-MySign authentication methods | ref xb_hr_contract_mysign.sign_template_tag_contract_sign; gọi get_contract_report_datas |

### `_cron_generate_missing_work_entries`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:464 | Không | - | - | - | - | - | - | ref hr_work_entry_contract.ir_cron_generate_missing_work_entries |

### `_currency_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:68 | Không | - | - | - | - | - | - | - |

### `_default_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:15 | Không | - | - | - | - | - | - | - |

### `_default_structure_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:12 | Không | - | - | - | - | - | - | ref hr_contract.structure_type_employee |

### `_expand_states`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:90 | Không | - | - | - | - | - | - | - |

### `_filter_contract_age`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_contract.py:52 | Không | - | - | - | - | - | - | - |

### `_generate_code_base_on_contract_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:109 | Không | - | - | - | - | 1 | - | - |

### `_generate_shift_scheduling_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_shift_rotation | Tùy chỉnh Xboss | models/hr_contract.py:35 | Không | - | begin_shift_rotation_rule_line_id, shift_scheduling_line_ids | - | - | - | Rotating frequency 'quarterly' and 'biannually' are not supported yet. | gọi write |

### `_generate_timeoff_accrual_plan_default`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_contract.py:20 | Không | - | accrual_date_end, date_to, leave_allocation_ids | - | - | - | - | - |

### `_generate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:333 | Không | - | date_generated_from, date_generated_to, last_generation_date | tạo hr.work.entry | - | - | Sorry, generating work entries from cancelled contracts is not allowed. | gọi write |

### `_get_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_contract.py:56 | Không | - | - | - | - | 1 | - | - |

### `_get_admin_region_payroll_contrib_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_contract.py:35 | Không | - | - | - | - | - | - | - |

### `_get_affected_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:42 | Không | - | - | - | - | 1 | - | gọi _prepare_affected_hr_attendance_domain |

### `_get_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_contract.py:37 | Không | - | - | - | - | - | - | - |

### `_get_benefit_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:146 | Không | - | - | - | - | - | - | - |

### `_get_benefit_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:154 | Không | - | - | - | - | - | - | gọi _benefit_black_list,_benefit_white_list |

### `_get_benefits_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:214 | Không | - | - | - | - | - | - | - |

### `_get_contract_wage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:285 | Không | - | - | - | - | - | - | gọi _get_contract_wage_field |

### `_get_contribution_advantages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:133 | Không | - | - | - | - | - | - | - |

### `_get_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:71 | Không | - | - | - | - | - | - | - |

### `_get_default_contract_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:21 | Không | - | - | - | - | - | - | - |

### `_get_default_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_contract.py:8 | Không | - | - | - | - | 1 | - | - |

### `_get_default_work_entry_type_id`
Decorator: `ormcache('self.structure_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:39 | Không | - | - | - | - | - | - | ref hr_work_entry.work_entry_type_attendance |

### `_get_discrepancy_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:366 | Không | - | - | - | - | 2 | - | gọi _get_group_fields_for_payslip_consolidation |

### `_get_email_cc_for_contract_expiration_evaluation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:428 | Không | - | - | - | - | 3 | - | - |

### `_get_fields_that_recompute_we`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:459 | Không | - | - | - | - | - | - | - |

### `_get_fields_to_trigger_recompute_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:39 | Không | - | - | - | - | - | - | - |

### `_get_gender`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:65 | Không | - | - | - | - | - | - | - |

### `_get_gross_from_employer_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:228 | Không | - | - | - | - | - | - | gọi _get_benefits_costs,_get_salary_costs_factor |

### `_get_group_hashcode_for_payslip_consolidation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:382 | Không | - | - | - | - | 1 | - | gọi _get_group_fields_for_payslip_consolidation |

### `_get_hr_responsible_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:73 | Không | - | - | - | - | - | - | ref hr.group_hr_user |

### `_get_identification_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:75 | Không | - | - | - | - | - | - | - |

### `_get_leave_work_entry_type_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:43 | Không | - | - | - | - | - | - | gọi _get_leave_work_entry_type |

### `_get_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_contract.py:20 | Không | - | - | - | - | - | - | - |

### `_get_lunch_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:105 | Không | - | - | - | - | - | - | - |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:119 | Có | 0/1 | - | - | - | - | - | - |

### `_get_overtime_recognition_mode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:74 | Không | - | - | - | - | - | - | - |

### `_get_overtime_standard_hour_pay`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:104 | Không | - | - | - | - | - | - | gọi _get_work_hours_in_month |

### `_get_payroll_contribution_base`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:136 | Không | - | - | - | - | - | - | gọi _get_contribution_advantages |

### `_get_payroll_contribution_register_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:151 | Không | - | - | - | - | - | - | - |

### `_get_redundant_salary_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:256 | Không | - | - | - | - | - | - | - |

### `_get_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:102 | Không | - | - | - | - | - | - | - |

### `_get_resource_calendar_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:124 | Không | - | - | - | - | - | - | gọi _get_resource_calendar,_qualify_interval |

### `_get_resource_calendar_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:85 | Không | - | - | - | - | - | - | gọi _get_leave_domain |

### `_get_resource_calendar_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:106 | Không | - | - | - | - | - | - | gọi _get_resource_calendar_intervals |

### `_get_trial_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:351 | Không | - | - | - | - | - | - | - |

### `_get_unavailable_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:190 | Không | - | contract | - | - | - | The given start must be `datetime` type but got `%s` (%s); The given end must be `datetime` type but got `%s` (%s) | gọi _get_resource_calendar_map |

### `_get_work_entries_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:258 | Không | - | date_generated_from, date_generated_to | - | - | - | - | gọi _get_contract_work_entries_values |

### `_get_yearly_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:110 | Không | - | - | - | - | - | - | gọi _get_benefits_costs,_get_salary_costs_factor,_get_yearly_cost_sacrifice_fixed,_get_yearly_cost_sacrifice_ratio |

### `_get_yearly_cost_sacrifice_fixed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:107 | Không | - | - | - | - | - | - | - |

### `_get_yearly_cost_sacrifice_ratio`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:104 | Không | - | - | - | - | - | - | - |

### `_inverse_wage_with_holidays`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:131 | Không | - | final_yearly_costs, wage | - | - | - | - | - |

### `_is_salary_sacrifice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:118 | Không | - | - | - | - | - | - | - |

### `_is_struct_from_country`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:354 | Không | - | - | - | - | 1 | - | - |

### `_onchange_contract_date_end`
Decorator: `api.onchange('contract_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:73 | Không | - | date_end | - | - | - | - | - |

### `_onchange_contract_type_id`
Decorator: `api.onchange('contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:89 | Không | - | trial_date_end | - | - | - | - | - |

### `_onchange_default_contract_id`
Decorator: `api.onchange('default_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:91 | Không | - | hr_responsible_id | - | - | - | - | - |

### `_onchange_final_yearly_costs`
Decorator: `api.onchange('final_yearly_costs')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:199 | Không | - | final_yearly_costs, wage | - | - | - | - | gọi _get_gross_from_employer_costs |

### `_onchange_set_contract_date_end`
Decorator: `api.onchange('date_start', 'contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:49 | Không | - | contract_date_end, date_end | - | - | - | - | - |

### `_onchange_set_wage_probation`
Decorator: `api.onchange('wage_on_signature', 'probation_salary_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:94 | Không | - | wage | - | - | - | - | - |

### `_onchange_structure_type_id`
Decorator: `api.onchange('structure_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:120 | Không | - | resource_calendar_id | - | - | - | - | - |

### `_onchange_wage_with_holidays`
Decorator: `api.onchange('wage_with_holidays')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:195 | Không | - | - | - | - | - | - | gọi _inverse_wage_with_holidays |

### `_prepare_affected_hr_attendance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_contract.py:45 | Không | - | - | - | - | - | - | - |

### `_prepare_contrib_history_date_breaks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:171 | Không | - | - | - | - | - | - | gọi _qualify_interval |

### `_prepare_hr_payslip_contribution_lines_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:196 | Không | - | - | - | - | - | - | gọi _prepare_contrib_history_date_breaks |

### `_prepare_overtime_plan_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:77 | Không | - | - | - | - | - | - | gọi _get_overtime_intervals,_get_overtime_recognition_mode |

### `_prepare_payslip_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:242 | Không | - | - | - | - | - | - | gọi _qualify_interval |

### `_prepare_work_entries_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:265 | Không | - | date_generated_from, date_generated_to, last_generation_date | - | - | - | Sorry, generating work entries from cancelled contracts is not allowed. | gọi write |

### `_prepare_worked_day_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:410 | Không | - | - | - | - | - | - | - |

### `_print_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_contract.py:60 | Không | - | - | - | - | - | - | - |

### `_qualify_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:140 | Không | - | - | - | - | - | The given start and end passed into the method `_qualify_interval(start, end)` must be in the same type. This could be a programming error... | - |

### `_remove_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_job_category | Tùy chỉnh Xboss | models/hr.py:26 | Không | - | category_ids | - | - | - | - | - |

### `_safe_write_for_cron`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:260 | Không | - | - | - | - | - | - | gọi write |

### `_search_contract_age_in_months`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_contract.py:79 | Không | - | - | - | - | - | - | gọi _filter_contract_age |

### `_search_contract_age_in_years`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_contract.py:76 | Không | - | - | - | - | - | - | gọi _filter_contract_age |

### `_sign_post_send_completed_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:105 | Không | - | kanban_state, state | - | - | - | - | - |

### `_sorted_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:56 | Không | - | - | - | - | - | - | - |

### `_tag_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_job_category | Tùy chỉnh Xboss | models/hr.py:42 | Không | - | category_ids | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:346 | Có | 2/0 | - | - | - | - | - | ref hr_contract.mt_contract_pending,hr_contract.mt_contract_close |

### `_unlink_except_contract_with_payslip`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:343 | Không | - | - | - | - | - | You cannot delete the contract %s while it is still referred by the payslip %s. It is required to delete all the related payslip first. Or, you could close/cancel the contract. | - |

### `_unlink_if_sign_request_canceled`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_contract.py:30 | Không | - | - | - | - | - | You can't delete a contract linked to a signed document, archive it instead. | - |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:332 | Có | 0/3 | default_contract_id | - | - | - | - | - |

### `action_contract_renewal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:294 | Không | - | advantage_ids, probation_salary_percentage, wage, wage_on_signature | tạo ? | - | - | This is not a valid contract! No employees are linked to this contract.; Contract renewal is only available if you already have a prior contract.; You cannot renew this contract! This is not the emplo | - |

### `action_delete_pending_signature_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:41 | Không | - | - | - | - | - | - | - |

### `action_edit_simple_contract_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:269 | Không | - | - | - | - | - | Data update is only available for open or close %s. | ref cc1_hcm.hr_contract_edit_simple_form_view; mở hr.contract |

### `action_list_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary_holidays | Tùy chỉnh Xboss | models/hr_contract.py:21 | Không | - | - | - | - | - | - | - |

### `action_open_appendix_date_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_cc1_hcm_6 | Tùy chỉnh Xboss | models/hr_contract.py:7 | Không | - | - | - | - | - | - | mở hotfix.hr.contract.appendix.wizard |

### `action_open_appendix_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:108 | Không | - | create | - | - | - | - | - |

### `action_open_contract_form`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:359 | Không | - | res_id, view_id, view_mode, views | - | - | - | - | ref hr_contract.hr_contract_view_form,hr_contract.hr_contract_view_form |

### `action_open_contract_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:370 | Không | - | - | - | - | - | - | - |

### `action_open_contract_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_contract.py:376 | Không | - | context, domain, views | - | - | - | - | - |

### `action_open_create_appendix_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_contract.py:177 | Không | - | - | - | - | - | - | mở hr.contract.appendix.wizard |

### `action_show_contract_reviews`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:281 | Không | - | - | - | - | - | - | mở hr.contract |

### `action_show_offers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:296 | Không | - | res_id, views | - | - | - | - | - |

### `action_signature_request_preview_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:49 | Không | - | - | - | - | - | Missing sign template | gọi _create_sign_template |

### `action_signature_template_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:124 | Không | - | - | - | - | - | You can't create a new signature request for a contract that has already been signed | - |

### `action_terminate_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_contract.py:381 | Không | - | kanban_state | - | - | - | This is not a valid contract! No employees are linked to this contract.; Contract termination is only available when this employee already has a contract.; You cannot terminate this contract! This is  | - |

### `action_view_origin_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:290 | Không | - | - | - | - | - | - | ref hr_contract.hr_contract_view_form |

### `action_view_overtime_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_contract.py:51 | Không | - | domain | - | - | - | - | - |

### `action_view_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:269 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `action_view_registers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:467 | Không | - | - | - | - | - | - | - |

### `check_contract_signable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:37 | Không | - | - | - | - | - | You can't request signatures for a contract that has date start in the past | - |

### `check_number_of_times_contract`
Decorator: `api.constrains('number_of_times_contract')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:78 | Không | - | - | - | - | - | Number Of Times Contract must be greater than 1 | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_contract.py:31 | Có | 0/5 | personal_tax_policy | - | - | - | - | - |

### `generate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:307 | Không | - | - | - | - | 1 | - | - |

### `get_advatage_amount_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:334 | Không | - | - | - | - | - | - | gọi get_contract_advatage_by_code |

### `get_advatages_obj`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:305 | Không | - | - | - | - | - | - | - |

### `get_all_structures`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:157 | Không | - | - | - | - | - | - | - |

### `get_contract_advatage_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_contract.py:316 | Không | - | - | - | - | - | - | - |

### `get_contract_report_datas`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/hr_contract.py:10 | Không | - | - | - | - | - | Missing contract report template | - |

### `get_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_shift_rotation | Tùy chỉnh Xboss | models/hr_contract.py:25 | Không | - | - | - | - | - | - | - |

### `has_static_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_contract.py:301 | Không | - | - | - | - | - | - | - |

### `parse_benefit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_contract_report | Tùy chỉnh Xboss | models/hr_contract.py:94 | Không | - | benefit_total, benefit_total_reader, benefit_total_value, f'{item.code}_value', item.code | - | - | - | - | - |

### `send_expiration_notice_period_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_contract.py:343 | Không | - | - | - | - | - | - | ref xb_hr_contract.expiring_soon_contract_mail_template; send_mail |

### `send_offer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_contract.py:308 | Không | - | - | - | - | - | - | ref xb_hr_contract_salary.mail_template_send_offer; mở mail.compose.message |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_hr_work_entry_contract | models/hr_contract.py:20 | `hr_work_entry_contract_HrContract` | `_generate_work_entries` | `_generate_work_entries` | hr.contract |
| xb_hr_work_entry_contract_attendance_planning_overtime | models/hr_contract.py:19 | `HrContract` | `_get_valid_leave_intervals` | `_get_valid_leave_intervals` | hr.contract |
| cc1_hr_contract_report | models/hr_contract.py:20 | `HrContractBase` | `send_expiration_notice_period_mail` | `send_expiration_notice_period_mail` | hr.contract |
| hotfix_cc1_hcm_payslip_1 | models/hr_contract.py:90 | `CC1_HrContract` | `action_contract_renewal` | `action_contract_renewal` | hr.contract |
| hotfix_cc1_hcm_payslip_2 | models/hr_contract.py:95 | `CC1_HrContract` | `action_contract_renewal` | `action_contract_renewal` | hr.contract |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_contract | Contracts | tree,kanban,form,activity | [('employee_id', '!=', False)] | {'search_default_group_by_state': 1} | hr_contract |
| action_hr_contract_templates | Contract Templates | tree,form | [('employee_id', '=', False)] | - | xb_hr_contract_salary |
| action_hr_appendix | Appendixs | tree,kanban,form,activity | [('employee_id', '!=', False), ('is_appendix', '=', True)] | {'search_default_group_by_state': 1, 'default_is_appendix': True, 'create': False} | xb_hr_contract_appendix |
| hr_contract_applicant | Contracts | tree,kanban,form | [('is_from_applicant', '=', True)] | - | cc1_hcm_recruitment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_menu_contract | Contracts | hr.menu_hr_employee_payroll | hr_contract.group_hr_contract_manager | hr_contract |
| hr_menu_contract_templates | Templates | hr_contract.menu_human_resources_configuration_contract | hr.group_hr_manager | xb_hr_contract_salary |
| hr_menu_all_contracts | Contracts | menu_hr_payroll_employees_root | - | xb_hr_payroll |
| hr_menu_appendix | Appendixs | hr.menu_hr_employee_payroll | hr_contract.group_hr_contract_manager | xb_hr_contract_appendix |
| menu_hr_contract_applicant | Contracts | hr_recruitment.menu_hr_recruitment_root | hr_recruitment.group_hr_recruitment_user | cc1_hcm_recruitment |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_print_ds_hd_hien_hanh | DS hợp đồng hiện hành | controller | hd_hien_hanh | - | cc1_hcm |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_data_contract_update_state | HR Contract: update state | 1 days | - | model.with_context(from_cron=True).update_state() | hr_contract |
| ir_cron_generate_missing_work_entries | Generate Missing Work Entries | 1 days | True | model._cron_generate_missing_work_entries() | hr_work_entry_contract |
| ir_cron_clean_redundant_salary_data | Archive/Delete redundant generated salary data | 1 days | True | model._clean_redundant_salary_data() | xb_hr_contract_salary |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_signature_request_wizard | Signature request | code | xb_hr_contract_sign.model_hr_contract | xb_hr_contract_sign |
| action_server_print_contract_docx | Contract Report(DOCX) | code | xb_hr_payroll.model_hr_contract | cc1_hr_contract_report |
| action_server_print_contract_pdf | Contract Report(PDF) | code | xb_hr_payroll.model_hr_contract | cc1_hr_contract_report |
| action_server_print_contract_wizard | Contract Report (Select Template) | code | xb_hr_payroll.model_hr_contract | cc1_hr_contract_report |
| action_server_print_contract_wizard | Contract Report (Select Template) | code | xb_hr_payroll.model_hr_contract | hotfix_cc1_hr_contract_report_2 |
| action_signature_template_wizard | Signature request | code | xb_hr_contract_mysign.model_hr_contract | xb_hr_contract_mysign |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| expiring_soon_contract_mail_template | Hợp đồng: Thông báo sắp hết hạn hợp đồng lao động | Sắp hết hạn hợp đồng lao động | {{ object.employee_id and object.employee_id.work_email or object.employee_id.user_id and object.employee_id.user_id.partner_id.email }} | - | xb_hr_contract |
| expired_trial_contract_mail_template | Hợp đồng: Thông báo thời gian hết hạn thử việc | Thời gian hết hạn thử việc | {{ object.employee_id and object.employee_id.work_email or object.employee_id.user_id and object.employee_id.user_id.partner_id.email }} | - | xb_hr_contract |
| mau_email_gui_danh_gia_thu_viec_7_ngay | Hợp đồng: Mẫu email gửi đánh giá thử việc (7 ngày) | ${object.date_end and object.date_end.strftime('%m.%Y') or ''} Thông báo đánh giá thời gian thử việc | ${object.email_to} | - | cc1_hcm |
| mail_template_thong_bao_danh_gia_hop_dong_het_han | Hợp đồng: Thông báo đánh giá hợp đồng hết hạn | [TB] Đánh giá hợp đồng hết hạn | {{ object.employee_id.sudo().department_manager_id.user_id.email_formatted }} | - | cc1_hcm |
| mau_email_thong_bao_ky_so_hop_dong | Ký số: Thông báo ký số hợp đồng | THÔNG BÁO MỜI KÝ SỐ {{ '' if ctx.get('reminder_times') == 0 else 'LẦN THỨ ' + str(ctx.get('reminder_times') + 1) }} | - | 3 | xb_hr_contract_mysign |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_hr_contract_employee_manager | HR Contract: Employee Manager | ['\|', ('employee_id.parent_id.user_id', '=', user.id), ('employee_id.user_id', '=', user.id)] | ['hr_contract.group_hr_contract_employee_manager'] | - | hr_contract |
| ir_rule_hr_contract_manager | HR Contract: Contract Manager | [(1, '=', 1)] | ['hr_contract.group_hr_contract_manager'] | - | hr_contract |
| ir_rule_hr_contract_multi_company | HR Contract: Multi Company | [('company_id', 'in', company_ids)] | - | - | hr_contract |
| hr_contract_rule_officer | Officer - All contracts (View only) | [(1, '=', 1)] | ['xb_hr_payroll.group_hr_payroll_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| hr_contract_rule_admin | Administrator - All contracts | [(1,'=',1)] | ['xb_hr_payroll.group_hr_payroll_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_payroll |
| hr_contract_for_recruiter | Hr contract: recruiter | [('applicant_id', '!=', False)] | ['cc1_hcm_recruitment.group_recruitment_talent_acquisition', 'cc1_hcm_recruitment.group_recruitment_hr_contract'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_hcm_recruitment |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_contract.group_hr_contract_manager` | RWCD | hr_contract |
| `hr_contract.group_hr_contract_employee_manager` | R--- | hr_contract |
| `xb_hr_payroll.group_hr_payroll_user` | R--- | xb_hr_payroll |
| `cc1_hcm_recruitment.group_recruitment_talent_acquisition` | RWCD | cc1_hcm_recruitment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr_contract.hr_contract.group_hr_contract_employee_manager` | Employee Manager | base.group_user |
| `hr_contract.hr_contract.group_hr_contract_manager` | Administrator | hr_contract.group_hr_contract_employee_manager |
| `xb_hr_contract_sign.hr_contract.group_hr_contract_manager` | - | xb_sign.group_sign_user |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_payroll.group_hr_payroll_manager` | Administrator | xb_hr_payroll.group_hr_payroll_user, hr_contract.group_hr_contract_manager |
| `xb_hr_overtime_payroll.xb_hr_payroll.group_hr_payroll_user` | - | xb_hr_overtime.group_overtime_officer, hr_contract.group_hr_contract_manager |
| `xb_hr_payroll_administrative_region.xb_hr_payroll.group_hr_payroll_manager` | - | xb_administrative_region.group_administrative_region_manager |
| `xb_hr_timesheet_payroll.xb_hr_payroll.group_hr_payroll_user` | - | hr_timesheet.group_timesheet_manager |
| `cc1_hcm_recruitment.group_recruitment_hr_contract` | Contract and Benefits | hr_recruitment.group_hr_recruitment_user |
| `cc1_hcm_recruitment.group_recruitment_talent_acquisition` | TA(Talent Acquisition) | hr_recruitment.group_hr_recruitment_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_contract_salary/models/hr_contract.py:210 _get_salary_costs_factor | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_contract/models/hr_contract.py:234 update_state | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_payroll/models/hr_contract.py:397 _get_leave_domain | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_work_entry_contract/models/hr_contract.py:79 _get_contract_work_entries_values | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_work_entry_contract/models/hr_contract.py:29 _remove_work_entries | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hcm_contract_sign/models/hr_contract.py:11 open_sign_requests | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_overtime/models/hr_contract.py:168 _get_overtime_attendance_intervals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_overtime/models/hr_contract.py:199 _get_overtime_attendances | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hr_overtime/models/hr_contract.py:9 _get_work_hours_in_month | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_overtime_payroll/models/hr_contract.py:21 _get_overtime_base_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hcm_payslip/models/hr_employee.py:18 _get_group_fields_for_payslip_consolidation | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | cc1_hcm/models/hr_contract.py:50 _auto_init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_cc1_hcm_2/models/hr_contract.py:7 _get_advatage_amount_by_field | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hr_contract_report_2/models/hr_contract.py:10 action_print_mail_merge_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hr_contract_report_property_template/models/hr_contract.py:12 action_print_mail_merge_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hr_contract_report_2/models/hr_contract.py:29 action_print_contract_report_wizard | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hr_contract_report_2/models/hr_contract.py:43 _get_report_templates_for_wizard | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_hr_work_entry_contract/models/hr_contract.py:20 | Gán thay hàm hr_work_entry_contract_HrContract._generate_work_entries = _generate_work_entries: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_work_entry_contract_attendance_planning_overtime/models/hr_contract.py:19 | Gán thay hàm HrContract._get_valid_leave_intervals = _get_valid_leave_intervals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_hr_contract_report/models/hr_contract.py:20 | Gán thay hàm HrContractBase.send_expiration_notice_period_mail = send_expiration_notice_period_mail: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_cc1_hcm_payslip_1/models/hr_contract.py:90 | Gán thay hàm CC1_HrContract.action_contract_renewal = action_contract_renewal: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_cc1_hcm_payslip_2/models/hr_contract.py:95 | Gán thay hàm CC1_HrContract.action_contract_renewal = action_contract_renewal: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | cc1_hcm/models/hr_contract.py:417 _get_employee_vals_to_update | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_attendance_validation/models/hr_contract.py:19 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_hcm/models/hr_contract.py:177 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_attendance_validation/models/hr_contract.py:11 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_attendance_validation/models/hr_contract.py:31 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_contract.py:19 _get_attendance_intervals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning/models/hr_contract.py:38 _get_attendance_intervals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:41 _get_attendance_intervals | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning_attendance/models/hr_contract.py:14 _get_attendance_intervals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm/models/hr_contract.py:443 _recompute_work_entries | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_contract/models/hr_contract.py:12 _default_structure_type_id | Tham chiếu cứng: hr_contract.structure_type_employee |
| env_ref | Trung bình | xb_hr_contract/models/hr_contract.py:343 send_expiration_notice_period_mail | Tham chiếu cứng: xb_hr_contract.expiring_soon_contract_mail_template |
| sudo | Trung bình | xb_hr_attendance_validation/models/hr_contract.py:42 _get_affected_hr_attendance | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_hr_contract_salary/models/hr_contract.py:261 _clean_redundant_salary_data | Bắt lỗi rồi bỏ qua im lặng |
| env_ref | Trung bình | xb_hr_contract_salary/models/hr_contract.py:290 action_view_origin_contract | Tham chiếu cứng: hr_contract.hr_contract_view_form |
| env_ref | Trung bình | xb_hr_contract_salary/models/hr_contract.py:308 send_offer | Tham chiếu cứng: xb_hr_contract_salary.mail_template_send_offer |
| sudo | Trung bình | xb_hr_overtime/models/hr_contract.py:168 _get_overtime_attendance_intervals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_overtime_attendance/models/hr_contract.py:21 _get_overtime_attendance_intervals | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_overtime_payroll/models/hr_contract.py:32 _get_month_cycle_start_end | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| env_ref | Trung bình | xb_hr_payroll/models/hr_contract.py:269 action_view_payslips | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| sudo | Trung bình | xb_hr_payroll/models/hr_contract.py:366 _get_discrepancy_fields | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/hr_contract.py:382 _get_group_hashcode_for_payslip_consolidation | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_contract_appendix/models/hr_contract.py:126 action_create_appendix | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_contract.py:8 _get_default_journal_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_contract.py:26 copy | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_contract.py:56 _get_accounts | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm/models/hr_contract.py:109 _generate_code_base_on_contract_type | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm/models/hr_contract.py:269 action_edit_simple_contract_data | Tham chiếu cứng: cc1_hcm.hr_contract_edit_simple_form_view |
| sudo | Trung bình | cc1_hcm/models/hr_contract.py:428 _get_email_cc_for_contract_expiration_evaluation | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | cc1_hr_contract_report/models/hr_contract.py:25 action_print_mail_merge_report | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_hr_contract_report_2/models/hr_contract.py:10 action_print_mail_merge_report | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_hr_contract_report_property_template/models/hr_contract.py:12 action_print_mail_merge_report | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_contract_mysign/models/hr_contract.py:76 _create_sign_template | Tham chiếu cứng: xb_hr_contract_mysign.sign_template_tag_contract_sign |
| stacked_overrides | Trung bình | write | 6 module Xboss lần lượt ghi đè hàm này (hr_job_category, xb_hr_contract_sign, xb_hr_attendance_validation, xb_hr_contract_salary_holidays, xb_hr_overtime, cc1_hcm); chỉ bản cuối và các tầng nó gọi sup |
| stacked_overrides | Trung bình | create | 4 module Xboss lần lượt ghi đè hàm này (hr_job_category, xb_hr_contract, xb_hr_attendance_validation, cc1_hcm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _get_more_vals_attendance_interval | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_overtime, xb_hr_work_entry_contract_attendance, xb_hr_work_entry_contract_planning, xb_hr_overtime_attendance, xb_hr_work_entry_contract_attendance_planni |
| stacked_overrides | Trung bình | _get_attendance_intervals | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_work_entry_contract_attendance, xb_hr_work_entry_contract_planning, xb_hr_work_entry_contract_attendance_planning, xb_hr_work_entry_contract_planning_atte |
| stacked_overrides | Trung bình | _get_interval_work_entry_type | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_overtime, xb_hr_work_entry_contract_attendance_planning, xb_hr_work_entry_contract_manual_attendance, xb_hr_work_entry_contract_attendance_planning_manual |
| stacked_overrides | Trung bình | _get_group_fields_for_payslip_consolidation | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_payroll, xb_hr_payroll_account, xb_hr_timesheet_payroll, cc1_hcm_payslip); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _prepare_appendix_default_values | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_contract_appendix, cc1_hcm_payslip, hotfix_cc1_hcm_6, hotfix_cc1_hcm_payslip_1, hotfix_cc1_hcm_payslip_2); chỉ bản cuối và các tầng nó gọi super mới có hi |
| todo_debug | Thấp | xb_hr_work_entry_contract/models/hr_contract.py:60 _print_intervals | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_hr_payroll/models/hr_contract.py:410 _prepare_worked_day_data | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_contract.py:23 | Trường hash_token không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_contract.py:24 | Trường applicant_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_contract.py:39 | Trường image_1920_filename không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_contract.py:47 | Trường salary_offer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_seniority/models/hr_contract.py:9 | Trường months không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/hr_contract.py:21 | Trường overtime_plan_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_contract.py:68 | Trường payslip_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_leave_accrual_plan/models/hr_contract.py:10 | Trường leave_allocation_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm/models/hr_contract.py:28 | Trường day_before_receive_expire không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_contract.py:9 | Trường is_from_applicant không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_contract_salary/models/hr_contract.py:210 _get_salary_costs_factor | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract/models/hr_contract.py:84 _compute_employee_contract | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_contract.py:61 _compute_employee_contract | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract_salary/models/hr_contract.py:185 _compute_structure_type_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll_administrative_region/models/hr_contract.py:30 _get_employee_vals_to_update | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_contract.py:417 _get_employee_vals_to_update | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract/models/hr_contract.py:234 update_state | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_leave_accrual_plan/models/hr_contract.py:93 _assign_open_contract | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract_salary/models/hr_contract.py:69 _compute_contract_wage | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract_salary/models/hr_contract.py:72 _get_contract_wage_field | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hr_job_category/models/hr.py:64 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract_sign/models/hr_contract.py:15 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/hr_contract.py:19 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract_salary_holidays/models/hr_contract.py:11 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_contract.py:44 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_contract.py:177 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hr_job_category/models/hr.py:58 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract/models/hr_contract.py:91 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/hr_contract.py:11 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_contract.py:153 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_contract.py:149 _get_more_vals_attendance_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_contract.py:13 _get_more_vals_attendance_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_planning/models/hr_contract.py:19 _get_more_vals_attendance_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime_attendance/models/hr_contract.py:13 _get_more_vals_attendance_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:30 _get_more_vals_attendance_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_holidays/models/hr_contract.py:15 _get_more_vals_leave_interval | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_holidays/models/hr_contract.py:8 _get_bypassing_work_entry_type_codes | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll/models/hr_contract.py:397 _get_leave_domain | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_contract.py:19 _get_attendance_intervals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_planning/models/hr_contract.py:38 _get_attendance_intervals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:41 _get_attendance_intervals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_planning_attendance/models/hr_contract.py:14 _get_attendance_intervals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_contract.py:204 _get_interval_work_entry_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:139 _get_interval_work_entry_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_manual_attendance/models/hr_contract.py:6 _get_interval_work_entry_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning_manual_attendance/models/hr_contract.py:11 _get_interval_work_entry_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning/models/hr_contract.py:147 _get_valid_leave_intervals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract/models/hr_contract.py:79 _get_contract_work_entries_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract/models/hr_contract.py:29 _remove_work_entries | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_contract.py:443 _recompute_work_entries | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_contract_salary/data/ir_cron_data.xml | Cron Archive/Delete redundant generated salary data (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub
