# Hồ sơ kỹ thuật: `hr.employee`

Mô tả: Employee  
Loại: model  
Kế thừa: `hr.employee.base`, `mail.thread.main.attachment`, `mail.activity.mixin`, `resource.mixin`, `avatar.mixin`, `xb.base`  
Thuộc tính: _description=Employee, _order=department_sequence,job_sequence,name

## Số liệu

- Trường: 214 (Xboss 120, chuẩn bị sửa 13)
- Hàm: 209 (ghi đè hàm chuẩn 9, ghi đè không gọi super 6)
- Nút: 49 (Xboss 37); báo cáo 2; cron 4; record rule 1
- Phát hiện: {'Cao': 9, 'Trung bình': 30, 'Thấp': 27, 'Thông tin': 21}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr | Chuẩn Odoo | define | models/hr_employee.py:19 |
| hr | Chuẩn Odoo | extend | populate/hr.py:76 |
| dev_employee_complaint | Tùy chỉnh Xboss | extend | models/hr_employee.py:14 |
| hr_attendance | Chuẩn Odoo | extend | models/hr_employee.py:11 |
| hr_contract | Chuẩn Odoo | extend | models/hr_employee.py:35 |
| hr_holidays | Chuẩn Odoo | extend | models/hr_employee.py:10 |
| hr_hourly_cost | Chuẩn Odoo | extend | models/hr_employee.py:6 |
| hr_org_chart | Chuẩn Odoo | extend | models/hr_employee.py:7 |
| hr_skills | Chuẩn Odoo | extend | models/hr_employee.py:7 |
| hr_work_entry | Chuẩn Odoo | extend | models/hr_employee.py:6 |
| xb_employee_documents | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_appraisal | Tùy chỉnh Xboss | extend | models/hr_employee.py:7 |
| xb_hr_base | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_employee_grade | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_employee_relative | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| xb_hr_profiles | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_role | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| hotfix_old_address | Tùy chỉnh Xboss | extend | models/hr_employee.py:3 |
| hotfix_old_address_2 | Tùy chỉnh Xboss | extend | models/hr_employee.py:3 |
| hr_recruitment | Chuẩn Odoo | extend | models/hr_employee.py:7 |
| hr_work_entry_contract | Chuẩn Odoo | extend | models/hr_employee.py:7 |
| hrr4_hcm | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_award | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_barcode_in_emp_name | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_contract | Tùy chỉnh Xboss | extend | models/hr_employee.py:14 |
| xb_hr_contract_sign | Tùy chỉnh Xboss | extend | models/hr_employee.py:7 |
| xb_hr_discipline | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_employee_birthday | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| xb_hr_employee_relative_birthdate | Tùy chỉnh Xboss | extend | models/hr_employee_relative_birthdate.py:4 |
| xb_hr_employee_resign | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_meal | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_rank | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_shift_rotation | Tùy chỉnh Xboss | extend | models/hr_employee.py:8 |
| xb_hr_welfare_insurance | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_planning | Tùy chỉnh Xboss | extend | models/hr.py:12 |
| hr_expense | Chuẩn Odoo | extend | models/hr_employee.py:33 |
| hr_timesheet | Chuẩn Odoo | extend | models/hr_employee.py:9 |
| xb_attendance_device | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_reclassify | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_recruitment | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_recruitment_request | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_seniority | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_work_entry_contract | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| material_purchase_requisitions | Tùy chỉnh Xboss | extend | models/hr_employee.py:14 |
| project_timesheet_holidays | Chuẩn Odoo | extend | models/hr_employee.py:8 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_project | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_attendance_device_face | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| l10n_vn_xb_hr_account | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_contract_appendix | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | extend | models/hr_employee.py:8 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_project_timesheet_timeoff_payroll | Tùy chỉnh Xboss | extend | models/hr_employee.py:5 |
| xb_hr_timesheet_payroll | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| sale_timesheet | Chuẩn Odoo | extend | models/hr_employee.py:6 |
| cc1_hcm_document | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| cc1_hr_leave_allocation | Tùy chỉnh Xboss | extend | models/hr_employee.py:12 |
| hotfix_cc1_hcm_5 | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| hrr4_documentary | Tùy chỉnh Xboss | extend | models/hr_birthday_notify.py:9 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_employee.py:12 |
| cc1_hr_transfer | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| cc1_hr_site | Tùy chỉnh Xboss | extend | models/hr_employee.py:6 |
| hotfix_cc1_hr_transfer | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/hr_employee.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee Name | `name` | Char | Chuẩn Odoo | - | False | - | related `resource_id.name` | - | hr:39 | - |
| User | `user_id` | Many2one | Chuẩn Odoo | - | False | - | related `resource_id.user_id` | res.users | hr:40 | - |
| User's partner | `user_partner_id` | Many2one | Chuẩn Odoo | - | - | - | related `user_id.partner_id` | - | hr:41 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | False | True | related `resource_id.active` | - | hr:42 | - |
| - | `resource_calendar_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr:43 | - |
| - | `department_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr:44 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | True | - | - | - | res.company | hr:45 | - |
| Company Country | `company_country_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.country_id` | res.country | hr:46 | - |
| - | `company_country_code` | Char | Chuẩn Odoo | - | True | - | related `company_country_id.code` | - | hr:47 | - |
| Private Street | `private_street` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_private_street` (lưu) | - | hr:49 | xb_hr_profiles |
| Private Street2 | `private_street2` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_private_street2` (lưu) | - | hr:50 | xb_hr_profiles |
| Private City | `private_city` | Char | Chuẩn Odoo | - | - | - | - | - | hr:51 | - |
| Private State | `private_state_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_private_state_id` (lưu) | res.country.state | hr:52 | xb_hr_profiles |
| Private Zip | `private_zip` | Char | Chuẩn Odoo | - | - | - | - | - | hr:56 | - |
| Private Country | `private_country_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_private_country_id` (lưu) | res.country | hr:57 | xb_hr_profiles |
| Private Phone | `private_phone` | Char | Chuẩn Odoo | - | - | - | - | - | hr:58 | - |
| Private Email | `private_email` | Char | Chuẩn Odoo | - | - | - | - | - | hr:59 | - |
| Lang | `lang` | Selection | Chuẩn Odoo | - | - | - | - | `_lang_get` | hr:60 | - |
| Nationality (Country) | `country_id` | Many2one | Chuẩn bị ghi đè | - | - | lambda self: self._default_country_id() | - | res.country | hr:61 | xb_hr_profiles |
| - | `gender` | Selection | Chuẩn Odoo | - | - | - | - | `male` = Male; `female` = Female; `other` = Other | hr:63 | - |
| Marital Status | `marital` | Selection | Chuẩn bị ghi đè | - | False | single | compute `_compute_marital` (lưu) | `single` = Single; `married` = Married; `cohabitant` = Legal Cohabitant; `widower` = Widower; `divorced` = Divorced | hr:68 | xb_hr_employee_relative |
| Spouse Complete Name | `spouse_complete_name` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_spouse_name` (lưu) | - | hr:75 | xb_hr_employee_relative |
| Spouse Birthdate | `spouse_birthdate` | Date | Chuẩn bị ghi đè | - | False | - | compute `_compute_spouse_birthdate` (lưu) | - | hr:76 | xb_hr_employee_relative_birthdate |
| Number of Dependent Children | `children` | Integer | Chuẩn bị ghi đè | - | - | - | compute `_compute_dependant` (lưu) | - | hr:77 | xb_hr_employee_relative |
| Place of Birth | `place_of_birth` | Char | Chuẩn Odoo | - | - | - | - | - | hr:78 | - |
| Country of Birth | `country_of_birth` | Many2one | Chuẩn bị ghi đè | - | - | lambda self: self._default_country_id() | - | res.country | hr:79 | xb_hr_profiles |
| Date of Birth | `birthday` | Date | Chuẩn Odoo | - | - | - | - | - | hr:80 | - |
| SSN No | `ssnid` | Char | Chuẩn Odoo | - | - | - | - | - | hr:81 | - |
| SIN No | `sinid` | Char | Chuẩn Odoo | - | - | - | - | - | hr:82 | - |
| Identification No | `identification_id` | Char | Chuẩn Odoo | - | - | - | - | - | hr:83 | - |
| Passport No | `passport_id` | Char | Chuẩn Odoo | - | - | - | - | - | hr:84 | - |
| Bank Account Number | `bank_account_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | res.partner.bank | hr:85 | cc1_hcm_payslip |
| Work Permit No | `permit_no` | Char | Chuẩn Odoo | - | - | - | - | - | hr:92 | - |
| Visa No | `visa_no` | Char | Chuẩn Odoo | - | - | - | - | - | hr:93 | - |
| Visa Expiration Date | `visa_expire` | Date | Chuẩn Odoo | - | - | - | - | - | hr:94 | - |
| Work Permit Expiration Date | `work_permit_expiration_date` | Date | Chuẩn Odoo | - | - | - | - | - | hr:95 | - |
| Work Permit | `has_work_permit` | Binary | Chuẩn Odoo | - | - | - | - | - | hr:96 | - |
| - | `work_permit_scheduled_activity` | Boolean | Chuẩn Odoo | - | - | False | - | - | hr:97 | - |
| work_permit_name | `work_permit_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_work_permit_name` | - | hr:98 | - |
| Additional Note | `additional_note` | Text | Chuẩn Odoo | - | - | - | - | - | hr:99 | - |
| Certificate Level | `certificate` | Selection | Chuẩn Odoo | - | - | other | - | `graduate` = Graduate; `bachelor` = Bachelor; `master` = Master; `doctor` = Doctor; `other` = Other | hr:100 | - |
| Field of Study | `study_field` | Char | Chuẩn Odoo | - | - | - | - | - | hr:107 | - |
| School | `study_school` | Char | Chuẩn Odoo | - | - | - | - | - | hr:108 | - |
| Contact Name | `emergency_contact` | Char | Chuẩn Odoo | - | - | - | - | - | hr:109 | - |
| Contact Phone | `emergency_phone` | Char | Chuẩn Odoo | - | - | - | - | - | hr:110 | - |
| Home-Work Distance | `km_home_work` | Integer | Chuẩn Odoo | - | - | - | - | - | hr:111 | - |
| Employee Type | `employee_type` | Selection | Chuẩn Odoo | True | - | employee | - | `employee` = Employee; `student` = Student; `trainee` = Trainee; `contractor` = Contractor; `freelance` = Freelancer | hr:112 | - |
| - | `job_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr:121 | - |
| Direct subordinates | `child_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.employee | hr:123 | - |
| Tags | `category_ids` | Many2many | Chuẩn Odoo | - | - | - | - | hr.employee.category | hr:124 | - |
| Notes | `notes` | Text | Chuẩn Odoo | - | - | - | - | - | hr:129 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | hr:130 | - |
| Badge ID | `barcode` | Char | Chuẩn Odoo | - | - | - | - | - | hr:131 | - |
| PIN | `pin` | Char | Chuẩn Odoo | - | - | - | - | - | hr:132 | - |
| Departure Reason | `departure_reason_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.departure.reason | hr:134 | - |
| Additional Information | `departure_description` | Html | Chuẩn Odoo | - | - | - | - | - | hr:136 | - |
| Departure Date | `departure_date` | Date | Chuẩn Odoo | - | - | - | - | - | hr:137 | - |
| ID Card Copy | `id_card` | Binary | Chuẩn Odoo | - | - | - | - | - | hr:139 | - |
| Driving License | `driving_license` | Binary | Chuẩn Odoo | - | - | - | - | - | hr:140 | - |
| - | `private_car_plate` | Char | Chuẩn Odoo | - | - | - | - | - | hr:141 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.currency_id` | res.currency | hr:142 | - |
| Properties | `employee_properties` | Properties | Chuẩn Odoo | - | - | - | - | - | hr:144 | - |
| Complaint | `complaint_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | dev.employee.complaint | dev_employee_complaint:17 | - |
| - | `attendance_manager_id` | Many2one | Chuẩn Odoo | - | False | - | - | res.users | hr_attendance:14 | - |
| - | `attendance_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.attendance | hr_attendance:19 | - |
| - | `last_attendance_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_last_attendance_id` (lưu) | hr.attendance | hr_attendance:21 | - |
| - | `last_check_in` | Datetime | Chuẩn Odoo | - | - | - | related `last_attendance_id.check_in` | - | hr_attendance:24 | - |
| - | `last_check_out` | Datetime | Chuẩn Odoo | - | - | - | related `last_attendance_id.check_out` | - | hr_attendance:27 | - |
| Attendance Status | `attendance_state` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_attendance_state` | `checked_out` = Checked out; `checked_in` = Checked in | hr_attendance:30 | - |
| - | `hours_last_month` | Float | Chuẩn Odoo | - | - | - | compute `_compute_hours_last_month` | - | hr_attendance:34 | - |
| - | `hours_today` | Float | Chuẩn Odoo | - | - | - | compute `_compute_hours_today` | - | hr_attendance:36 | - |
| - | `hours_previously_today` | Float | Chuẩn Odoo | - | - | - | compute `_compute_hours_today` | - | hr_attendance:39 | - |
| - | `last_attendance_worked_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_hours_today` | - | hr_attendance:42 | - |
| - | `hours_last_month_display` | Char | Chuẩn Odoo | - | - | - | compute `_compute_hours_last_month` | - | hr_attendance:45 | - |
| - | `overtime_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.attendance.overtime | hr_attendance:47 | - |
| - | `total_overtime` | Float | Chuẩn Odoo | - | - | - | compute `_compute_total_overtime` | - | hr_attendance:49 | - |
| Company Vehicle | `vehicle` | Char | Chuẩn Odoo | - | - | - | - | - | hr_contract:38 | - |
| Employee Contracts | `contract_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.contract | hr_contract:39 | - |
| Current Contract | `contract_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.contract | hr_contract:40 | - |
| - | `calendar_mismatch` | Boolean | Chuẩn Odoo | - | - | - | related `contract_id.calendar_mismatch` | - | hr_contract:43 | - |
| Contract Count | `contracts_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_contracts_count` | - | hr_contract:44 | - |
| Contract Warning | `contract_warning` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_contract_warning` (lưu) | - | hr_contract:45 | - |
| - | `first_contract_date` | Date | Chuẩn bị ghi đè | - | - | - | compute `_compute_first_contract_date` (lưu) | - | hr_contract:46 | xb_hr_seniority, cc1_hcm |
| Current Time Off Type | `current_leave_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_current_leave` | hr.leave.type | hr_holidays:13 | - |
| Hourly Cost | `hourly_cost` | Monetary | Chuẩn bị ghi đè | - | - | 0.0 | - | - | hr_hourly_cost:9 | xb_hr_timesheet_payroll |
| Subordinates | `subordinate_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_compute_subordinates` | hr.employee | hr_org_chart:10 | - |
| - | `is_subordinate` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_subordinate` | - | hr_org_chart:12 | - |
| Resume lines | `resume_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.resume.line | hr_skills:10 | - |
| Skills | `employee_skill_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.employee.skill | hr_skills:11 | - |
| - | `skill_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_skill_ids` (lưu) | hr.skill | hr_skills:12 | - |
| - | `has_work_entries` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_work_entries` | - | hr_work_entry:9 | - |
| HR Documents | `document_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | employee.document | xb_employee_documents:7 | - |
| Employee Document Count | `document_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_count` | - | xb_employee_documents:8 | - |
| Next Appraisal Date | `next_appraisal_date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_next_appraisal_date` (lưu) | - | xb_hr_appraisal:10 | - |
| Last Appraisal Date | `last_appraisal_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:13 | - |
| - | `related_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_related_partner` | res.partner | xb_hr_appraisal:16 | - |
| - | `ongoing_appraisal_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ongoing_appraisal_count` (lưu) | - | xb_hr_appraisal:17 | - |
| - | `appraisal_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_appraisal_count` (lưu) | - | xb_hr_appraisal:18 | - |
| - | `uncomplete_goals_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_uncomplete_goals_count` | - | xb_hr_appraisal:19 | - |
| - | `appraisal_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal | xb_hr_appraisal:20 | - |
| - | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_base:7 | - |
| Personal Tax Code | `vat` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_work_contact_details` (lưu) | - | xb_hr_base:9 | - |
| Superiors | `parent_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_managers` | hr.employee | xb_hr_base:16 | - |
| Coaches | `coach_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_coach_ids` | hr.employee | xb_hr_base:21 | - |
| Place of Origin | `place_of_origin` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_base:26 | - |
| Annual Leave Days | `annual_leave_days` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_base:27 | - |
| - | `grade_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_grade:9 | - |
| Related | `relative_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | xb_hr_employee_relative:9 | - |
| Other Dependant | `other_dependant` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_dependant` (lưu) | - | xb_hr_employee_relative:15 | - |
| Total Dependant | `total_dependant` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_dependant` (lưu) | - | xb_hr_employee_relative:18 | - |
| Relation Type | `emergency_relation_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `RELATION_TYPE` | xb_hr_employee_relative:23 | - |
| Religion | `religion_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_religion_id() | - | hr.religion | xb_hr_profiles:17 | - |
| Ethnic | `ethnic_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_ethnic_id() | - | hr.ethnic | xb_hr_profiles:20 | - |
| Permanent Country | `permanent_country_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_country_id() | - | res.country | xb_hr_profiles:31 | - |
| Permanent State | `permanent_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_hr_profiles:35 | - |
| Permanent District | `permanent_district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_hr_profiles:40 | - |
| Permanent Ward | `permanent_ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_hr_profiles:44 | - |
| Permanent Street | `permanent_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:48 | - |
| Temporary Country | `temporary_country_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_country_id() | - | res.country | xb_hr_profiles:52 | - |
| Temporary State | `temporary_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_hr_profiles:56 | - |
| Temporary District | `temporary_district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_hr_profiles:61 | - |
| Temporary Ward | `temporary_ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_hr_profiles:65 | - |
| Temporary Street | `temporary_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:69 | - |
| Effective Date of Social Insurance | `social_insurance_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:73 | - |
| Health No. | `insurance_health_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:75 | - |
| Effective Date of Health Insurance | `health_insurance_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:77 | - |
| Effective Date of Join Union | `join_union_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:79 | - |
| Effective Date of Deduction Itself | `deduction_itself_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:81 | - |
| Maternity Leave | `has_maternity_leave` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:83 | - |
| Maternity Leave Start Date | `maternity_leave_start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:85 | - |
| Maternity Leave End Date | `maternity_leave_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:87 | - |
| Identification Date | `identification_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:91 | - |
| Identification Expire Date | `identification_expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:93 | - |
| Identification Place | `identification_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:95 | - |
| Passport Date | `passport_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:99 | - |
| Passport Expire Date | `passport_expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:101 | - |
| Passport Place | `passport_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_profiles:103 | - |
| - | `role_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_role:9 | - |
| Applicant | `applicant_id` | One2many | Chuẩn Odoo | - | - | - | - | hr.applicant | hr_recruitment:10 | - |
| Department Sequence | `department_sequence` | Integer | Tùy chỉnh Xboss | - | - | - | related `department_id.sequence` | - | hrr4_hcm:8 | - |
| Job Title Sequence | `job_sequence` | Integer | Tùy chỉnh Xboss | - | - | - | related `job_id.sequence` | - | hrr4_hcm:9 | - |
| Awards | `award_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.award | xb_hr_award:7 | - |
| Show Award | `show_award` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_award_for_current_user` | - | xb_hr_award:8 | - |
| Requested Signatures | `sign_request_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sign.request | xb_hr_contract_sign:11 | - |
| - | `sign_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sign_request_count` | - | xb_hr_contract_sign:13 | - |
| Disciplines | `discipline_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.discipline | xb_hr_discipline:7 | - |
| Show Discipline | `show_discipline` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_discipline_for_current_user` | - | xb_hr_discipline:8 | - |
| Day of Birth | `dyob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_hr_employee_birthday:9 | - |
| Month of Birth | `mob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_hr_employee_birthday:10 | - |
| Year of Birth | `yob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_hr_employee_birthday:11 | - |
| - | `birthday_by_week` | Selection | Tùy chỉnh Xboss | - | - | - | - | `this_week` = This week; `last_week` = Last week; `next_week` = Next week | xb_hr_employee_birthday:12 | - |
| Resignations | `hr_employee_resignation_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.resignation | xb_hr_employee_resign:7 | - |
| Resignations Count | `hr_employee_resignations_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_hr_employee_resignations_count` (lưu) | - | xb_hr_employee_resign:8 | - |
| Resigned | `resigned` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_resigned` (lưu) | - | xb_hr_employee_resign:11 | - |
| Meals | `meal_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.meal.order.line | xb_hr_meal:7 | - |
| Meals Count | `meals_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_meals_count` | - | xb_hr_meal:11 | - |
| - | `rank_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_rank:8 | - |
| - | `next_rank_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_rank:9 | - |
| Shift Schedule | `shift_scheduling_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | shift.scheduling.line | xb_hr_shift_rotation:12 | - |
| Welfare insurances | `welfare_insurance_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.welfare.insurance | xb_hr_welfare_insurance:7 | - |
| - | `default_planning_role_id` | Many2one | Tùy chỉnh Xboss | - | False | - | related `resource_id.default_role_id` | - | xb_planning:18 | - |
| - | `planning_role_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | related `resource_id.role_ids` | - | xb_planning:21 | - |
| Security Token | `employee_token` | Char | Tùy chỉnh Xboss | - | True | _default_employee_token | - | - | xb_planning:26 | - |
| Expense | `expense_manager_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_expense_manager` (lưu) | res.users | hr_expense:46 | - |
| - | `has_timesheet` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_timesheet` | - | hr_timesheet:12 | - |
| Unmapped Machines | `unamapped_attendance_device_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | attendance.device | xb_attendance_device:8 | - |
| Created from Device | `created_from_attendance_device` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_attendance_device:12 | - |
| Finger Template | `finger_templates_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | finger.template | xb_attendance_device:14 | - |
| Finger Templates | `total_finger_template_records` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_finger_template_records` | - | xb_attendance_device:15 | - |
| Mapped Device Users | `device_user_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | attendance.device.user | xb_attendance_device:16 | - |
| Reclassifies | `reclassify_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.reclassify.employee | xb_hr_reclassify:7 | - |
| Applicants Count | `hr_applicants_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_hr_applicants_count` | - | xb_hr_recruitment:7 | - |
| Recruitment Request | `request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.recruitment.request | xb_hr_recruitment_request:7 | - |
| First Non-Trial Contract Date | `first_non_trial_contract_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_first_non_trial_contract_date` (lưu) | - | xb_hr_seniority:13 | - |
| Termination Date | `termination_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_termination_date` (lưu) | - | xb_hr_seniority:16 | - |
| Seniority | `employee_seniority_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.employee.seniority | xb_hr_seniority:20 | - |
| Seniority in years | `seniority_years` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_seniority` | - | xb_hr_seniority:21 | - |
| Seniority in months | `seniority_months` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_seniority` | - | xb_hr_seniority:25 | - |
| Non-Trial Seniority in years | `non_trial_seniority_years` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_non_trial_seniority` | - | xb_hr_seniority:29 | - |
| Non-Trial Seniority in months | `non_trial_seniority_months` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_non_trial_seniority` | - | xb_hr_seniority:34 | - |
| Seniority Message | `seniority_message` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_seniority_message` | - | xb_hr_seniority:39 | - |
| - | `job_position_skills_required` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_skill_framework:8 | - |
| Destination Location | `dest_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | material_purchase_requisitions:17 | - |
| Advance Account | `advance_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_advance_account_id` (lưu) | - | xb_hr_account:7 | - |
| Attendance Face | `attendance_face_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_face_id` | aws.rekognition.face | xb_attendance_device_face:7 | - |
| Payslips | `slip_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.payslip | xb_hr_payroll:8 | - |
| Payslips Count | `payslips_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslips_count` | - | xb_hr_payroll:9 | - |
| Payroll Contribution to 3rd-Party | `payroll_contribution_reg_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.payroll.contribution.register | xb_hr_payroll:12 | - |
| Payroll Contribution Register | `payroll_contribution_reg_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payroll_contribution_reg_count` | - | xb_hr_payroll:16 | - |
| Personal Income Tax Analysis Lines | `personal_income_tax_analysis_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | payslip.personal.income.tax.analysis | xb_hr_payroll:17 | - |
| Current Contract Currency | `contract_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `contract_id.currency_id` | - | xb_hr_payroll:19 | - |
| Current Gross Salary | `gross_salary` | Monetary | Tùy chỉnh Xboss | - | - | - | related `contract_id.gross_salary` | - | xb_hr_payroll:20 | - |
| Administrative Region | `administrative_region_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | administrative.region | xb_hr_payroll_administrative_region:7 | - |
| Salary Transfer Via Bank | `salary_to_bank` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_payslip:7 | - |
| PoW Timesheet Required | `pow_timesheet_required` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_payroll_timesheet_wfh:7 | - |
| Home Town | `home_town` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:9 | - |
| Spouse Mobile | `spouse_mobile` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:11 | - |
| Accident Insruance | `has_accident_insruance` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:14 | - |
| Identity Card No. | `identity_card_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:17 | - |
| Identity date | `identity_card_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:19 | - |
| Identity expire date | `identity_card_expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:21 | - |
| Identity place | `identity_card_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:23 | - |
| Employee Option | `employee_option` | Selection | Tùy chỉnh Xboss | - | - | - | - | `EMPLOYEE_OPTIONS` | cc1_hcm:26 | - |
| - | `department_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `department_id.type` | - | cc1_hcm:28 | - |
| Is Manual Input First Contract Date | `is_manual_input_first_contract_date` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:31 | - |
| Recommender | `recommender` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:15 | - |
| Weight | `weight` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:16 | - |
| Height | `height` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:17 | - |
| Hospital | `hospital_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.hospital | cc1_hcm_recruitment:18 | - |
| - | `has_deformity` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:20 | - |
| - | `deformity` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:21 | - |
| Construction Site | `is_site` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_site:9 | - |
| Responsible Packages | `contract_package_responsible_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | hrr4_pms:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hr |
| `active` | related | resource_id.active | - |
| `advance_account_id` | compute | ['company_id', 'company_id.advance_account_id'] | xb_hr_account |
| `appraisal_count` | compute | ['appraisal_ids'] | xb_hr_appraisal |
| `attendance_face_id` | compute | - | xb_attendance_device_face |
| `attendance_state` | compute | ['last_attendance_id.check_in', 'last_attendance_id.check_out', 'last_attendance_id'] | hr_attendance |
| `calendar_mismatch` | related | contract_id.calendar_mismatch | - |
| `certificate` | field_default | other | hr |
| `children` | compute | ['relative_ids', 'relative_ids.is_dependant', 'relative_ids.type'] | xb_hr_employee_relative |
| `color` | field_default | - | hr |
| `company_country_code` | related | company_country_id.code | - |
| `company_country_id` | related | company_id.country_id | - |
| `company_id` | default_get | - | sale_timesheet |
| `company_type` | create_override | - | cc1_hcm |
| `contract_currency_id` | related | contract_id.currency_id | - |
| `contract_warning` | compute | ['contract_id', 'contract_id.state', 'contract_id.kanban_state'] | hr_contract |
| `contracts_count` | compute | - | hr_contract |
| `country_id` | field_default | lambda self: self._default_country_id() | xb_hr_profiles |
| `country_of_birth` | field_default | lambda self: self._default_country_id() | xb_hr_profiles |
| `currency_id` | related | company_id.currency_id | - |
| `current_leave_id` | compute | - | hr_holidays |
| `default_planning_role_id` | related | resource_id.default_role_id | - |
| `default_planning_role_id` | onchange | ['planning_role_ids'] | xb_planning _onchange_planning_role_ids |
| `department_id` | action_context | active_id | hr act_employee_from_department |
| `department_id` | action_context | active_id | hr_holidays hr_employee_action_from_department |
| `department_sequence` | related | department_id.sequence | - |
| `department_type` | related | department_id.type | - |
| `document_count` | compute | - | xb_employee_documents |
| `dyob` | compute | ['birthday'] | xb_hr_employee_birthday |
| `employee_id` | button_context | id | hr_contract action_open_contract |
| `employee_id` | button_context | id | cc1_hcm action_open_contract |
| `employee_token` | field_default | _default_employee_token | xb_planning |
| `employee_type` | field_default | employee | hr |
| `ethnic_id` | field_default | lambda self: self._default_ethnic_id() | xb_hr_profiles |
| `expense_manager_id` | compute | ['parent_id'] | hr_expense |
| `first_contract_date` | compute | ['contract_ids.state', 'contract_ids.date_start', 'contract_ids.active', 'contract_ids.state', 'contract_ids.date_start', 'contract_ids.active', 'is_manual_input_first_contract_date'] | cc1_hcm |
| `first_non_trial_contract_date` | compute | ['contract_ids', 'contract_ids.date_start', 'contract_ids.date_end', 'contract_ids.trial_date_end', 'contract_ids.state', 'contract_ids', 'contract_ids.date_start', 'contract_ids.date_end', 'contract_ | cc1_hcm |
| `gross_salary` | related | contract_id.gross_salary | - |
| `has_timesheet` | compute | - | hr_timesheet |
| `has_work_entries` | compute | - | hr_work_entry |
| `hourly_cost` | field_default | - | xb_hr_timesheet_payroll |
| `hours_last_month` | compute | - | hr_attendance |
| `hours_last_month_display` | compute | - | hr_attendance |
| `hours_previously_today` | compute | - | hr_attendance |
| `hours_today` | compute | - | hr_attendance |
| `hr_applicants_count` | compute | - | xb_hr_recruitment |
| `hr_employee_resignations_count` | compute | ['hr_employee_resignation_ids'] | xb_hr_employee_resign |
| `is_site` | action_context | True | cc1_hr_site action_site_employee |
| `job_sequence` | related | job_id.sequence | - |
| `last_attendance_id` | compute | ['attendance_ids'] | hr_attendance |
| `last_attendance_worked_hours` | compute | - | hr_attendance |
| `last_check_in` | related | last_attendance_id.check_in | - |
| `last_check_out` | related | last_attendance_id.check_out | - |
| `marital` | field_default | single | xb_hr_employee_relative |
| `marital` | compute | ['relative_ids', 'relative_ids.type'] | xb_hr_employee_relative |
| `meals_count` | compute | ['meal_ids'] | xb_hr_meal |
| `mob` | compute | ['birthday'] | xb_hr_employee_birthday |
| `name` | related | resource_id.name | - |
| `name` | create_override | - | hr |
| `name` | onchange | ['user_id'] | hr _onchange_user |
| `next_appraisal_date` | compute | ['ongoing_appraisal_count', 'company_id.appraisal_plan'] | xb_hr_appraisal |
| `non_trial_seniority_months` | compute | - | cc1_hcm |
| `non_trial_seniority_years` | compute | - | cc1_hcm |
| `ongoing_appraisal_count` | compute | ['appraisal_ids.state'] | xb_hr_appraisal |
| `other_dependant` | compute | ['relative_ids', 'relative_ids.is_dependant', 'relative_ids.type'] | xb_hr_employee_relative |
| `partner_type_id` | create_override | - | cc1_hcm |
| `payroll_contribution_reg_count` | compute | - | xb_hr_payroll |
| `payslips_count` | compute | - | xb_hr_payroll |
| `permanent_country_id` | field_default | lambda self: self._default_country_id() | xb_hr_profiles |
| `plan_date_deadline` | button_context | first_contract_date | cc1_hcm hr.plan_wizard_action |
| `planning_role_ids` | related | resource_id.role_ids | - |
| `planning_role_ids` | onchange | ['default_planning_role_id'] | xb_planning _onchange_default_planning_role_id |
| `pow_timesheet_required` | field_default | True | xb_hr_payroll_timesheet_wfh |
| `private_country_id` | compute | ['permanent_country_id'] | xb_hr_profiles |
| `private_state_id` | compute | ['permanent_state_id'] | xb_hr_profiles |
| `private_street` | compute | ['permanent_street', 'permanent_ward_id', 'permanent_district_id', 'permanent_state_id', 'permanent_country_id'] | xb_hr_profiles |
| `private_street2` | compute | ['temporary_street', 'temporary_ward_id', 'temporary_district_id', 'temporary_state_id', 'temporary_country_id'] | xb_hr_profiles |
| `related_partner_id` | compute | - | xb_hr_appraisal |
| `religion_id` | field_default | lambda self: self._default_religion_id() | xb_hr_profiles |
| `resigned` | compute | ['hr_employee_resignation_ids', 'contract_ids', 'contract_ids.state'] | xb_hr_employee_resign |
| `seniority_message` | compute | - | xb_hr_seniority |
| `seniority_months` | compute | - | cc1_hcm |
| `seniority_years` | compute | - | cc1_hcm |
| `show_award` | compute | ['user_id'] | xb_hr_award |
| `show_discipline` | compute | ['user_id'] | xb_hr_discipline |
| `sign_request_count` | compute | - | xb_hr_contract_sign |
| `skill_ids` | compute | ['employee_skill_ids.skill_id'] | hr_skills |
| `spouse_birthdate` | compute | ['relative_ids', 'marital'] | xb_hr_employee_relative_birthdate |
| `spouse_complete_name` | compute | ['relative_ids', 'marital'] | xb_hr_employee_relative |
| `temporary_country_id` | field_default | lambda self: self._default_country_id() | xb_hr_profiles |
| `termination_date` | compute | ['contract_ids', 'contract_ids.date_start', 'contract_ids.date_end', 'contract_ids.state'] | xb_hr_seniority |
| `total_dependant` | compute | ['relative_ids', 'relative_ids.is_dependant', 'relative_ids.type'] | xb_hr_employee_relative |
| `total_finger_template_records` | compute | - | xb_attendance_device |
| `total_overtime` | compute | ['overtime_ids.duration', 'attendance_ids'] | hr_attendance |
| `unamapped_attendance_device_ids` | create_override | - | xb_attendance_device |
| `uncomplete_goals_count` | compute | - | xb_hr_appraisal |
| `user_id` | related | resource_id.user_id | - |
| `user_partner_id` | related | user_id.partner_id | - |
| `users` | create_override | - | hr_attendance |
| `vat` | compute | ['work_contact_id.vat'] | xb_hr_base |
| `work_permit_name` | compute | ['name', 'permit_no'] | hr |
| `work_permit_scheduled_activity` | field_default | - | hr |
| `yob` | compute | ['birthday'] | xb_hr_employee_birthday |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_user` | user_id | name | hr/models/hr_employee.py:363 |
| `_onchange_timezone` | resource_calendar_id | - | hr/models/hr_employee.py:369 |
| `_onchange_company_id` | company_id | - | hr/models/hr_employee.py:531 |
| `_onchange_default_planning_role_id` | default_planning_role_id | planning_role_ids | xb_planning/models/hr.py:78 |
| `_onchange_planning_role_ids` | planning_role_ids | default_planning_role_id | xb_planning/models/hr.py:82 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `private_street` | `_compute_private_street` | Có | permanent_street, permanent_ward_id, permanent_district_id, permanent_state_id, permanent_country_id | xb_hr_profiles/models/hr_employee.py:133 |
| `private_street2` | `_compute_private_street2` | Có | temporary_street, temporary_ward_id, temporary_district_id, temporary_state_id, temporary_country_id | xb_hr_profiles/models/hr_employee.py:138 |
| `private_state_id` | `_compute_private_state_id` | Có | permanent_state_id | xb_hr_profiles/models/hr_employee.py:128 |
| `private_country_id` | `_compute_private_country_id` | Có | permanent_country_id | xb_hr_profiles/models/hr_employee.py:123 |
| `marital` | `_compute_marital` | Có | relative_ids, relative_ids.type | xb_hr_employee_relative/models/hr_employee.py:26 |
| `spouse_complete_name` | `_compute_spouse_name` | Có | relative_ids, marital | xb_hr_employee_relative/models/hr_employee.py:34 |
| `spouse_birthdate` | `_compute_spouse_birthdate` | Có | relative_ids, marital | xb_hr_employee_relative_birthdate/models/hr_employee_relative_birthdate.py:10 |
| `children` | `_compute_dependant` | Có | relative_ids, relative_ids.is_dependant, relative_ids.type | xb_hr_employee_relative/models/hr_employee.py:54 |
| `work_permit_name` | `_compute_work_permit_name` | Không | name, permit_no | hr/models/hr_employee.py:184 |
| `last_attendance_id` | `_compute_last_attendance_id` | Có | attendance_ids | hr_attendance/models/hr_employee.py:149 |
| `attendance_state` | `_compute_attendance_state` | Không | last_attendance_id.check_in, last_attendance_id.check_out, last_attendance_id | hr_attendance/models/hr_employee.py:156 |
| `hours_last_month` | `_compute_hours_last_month` | Không | - | hr_attendance/models/hr_employee.py:96 |
| `hours_today` | `_compute_hours_today` | Không | - | hr_attendance/models/hr_employee.py:120 |
| `hours_previously_today` | `_compute_hours_today` | Không | - | hr_attendance/models/hr_employee.py:120 |
| `last_attendance_worked_hours` | `_compute_hours_today` | Không | - | hr_attendance/models/hr_employee.py:120 |
| `hours_last_month_display` | `_compute_hours_last_month` | Không | - | hr_attendance/models/hr_employee.py:96 |
| `total_overtime` | `_compute_total_overtime` | Không | overtime_ids.duration, attendance_ids | hr_attendance/models/hr_employee.py:89 |
| `contracts_count` | `_compute_contracts_count` | Không | - | hr_contract/models/hr_employee.py:91 |
| `contract_warning` | `_compute_contract_warning` | Có | contract_id, contract_id.state, contract_id.kanban_state | hr_contract/models/hr_employee.py:87 |
| `first_contract_date` | `_compute_first_contract_date` | Có | contract_ids.state, contract_ids.date_start, contract_ids.active, contract_ids.state, contract_ids.date_start, contract_ids.active, is_manual_input_first_contract_date | cc1_hcm/models/hr_employee.py:35 |
| `current_leave_id` | `_compute_current_leave` | Không | - | hr_holidays/models/hr_employee.py:16 |
| `skill_ids` | `_compute_skill_ids` | Có | employee_skill_ids.skill_id | hr_skills/models/hr_employee.py:15 |
| `has_work_entries` | `_compute_has_work_entries` | Không | - | hr_work_entry/models/hr_employee.py:11 |
| `document_count` | `_compute_document_count` | Không | - | xb_employee_documents/models/hr_employee.py:10 |
| `next_appraisal_date` | `_compute_next_appraisal_date` | Có | ongoing_appraisal_count, company_id.appraisal_plan | xb_hr_appraisal/models/hr_employee.py:53 |
| `related_partner_id` | `_compute_related_partner` | Không | - | xb_hr_appraisal/models/hr_employee.py:28 |
| `ongoing_appraisal_count` | `_compute_ongoing_appraisal_count` | Có | appraisal_ids.state | xb_hr_appraisal/models/hr_employee.py:40 |
| `appraisal_count` | `_compute_appraisal_count` | Có | appraisal_ids | xb_hr_appraisal/models/hr_employee.py:33 |
| `uncomplete_goals_count` | `_compute_uncomplete_goals_count` | Không | - | xb_hr_appraisal/models/hr_employee.py:46 |
| `vat` | `_compute_work_contact_details` | Có | work_contact_id.vat | xb_hr_base/models/hr_employee.py:30 |
| `other_dependant` | `_compute_dependant` | Có | relative_ids, relative_ids.is_dependant, relative_ids.type | xb_hr_employee_relative/models/hr_employee.py:54 |
| `total_dependant` | `_compute_dependant` | Có | relative_ids, relative_ids.is_dependant, relative_ids.type | xb_hr_employee_relative/models/hr_employee.py:54 |
| `show_award` | `_compute_show_award_for_current_user` | Không | user_id | xb_hr_award/models/hr_employee.py:21 |
| `sign_request_count` | `_compute_sign_request_count` | Không | - | xb_hr_contract_sign/models/hr_employee.py:18 |
| `show_discipline` | `_compute_show_discipline_for_current_user` | Không | user_id | xb_hr_discipline/models/hr_employee.py:21 |
| `dyob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_hr_employee_birthday/models/hr_employee.py:19 |
| `mob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_hr_employee_birthday/models/hr_employee.py:19 |
| `yob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_hr_employee_birthday/models/hr_employee.py:19 |
| `hr_employee_resignations_count` | `_compute_hr_employee_resignations_count` | Có | hr_employee_resignation_ids | xb_hr_employee_resign/models/hr_employee.py:14 |
| `resigned` | `_compute_resigned` | Có | hr_employee_resignation_ids, contract_ids, contract_ids.state | xb_hr_employee_resign/models/hr_employee.py:34 |
| `meals_count` | `_compute_meals_count` | Không | meal_ids | xb_hr_meal/models/hr_employee.py:14 |
| `expense_manager_id` | `_compute_expense_manager` | Có | parent_id | hr_expense/models/hr_employee.py:56 |
| `has_timesheet` | `_compute_has_timesheet` | Không | - | hr_timesheet/models/hr_employee.py:14 |
| `total_finger_template_records` | `_compute_total_finger_template_records` | Không | - | xb_attendance_device/models/hr_employee.py:18 |
| `hr_applicants_count` | `_compute_hr_applicants_count` | Không | - | xb_hr_recruitment/models/hr_employee.py:13 |
| `first_non_trial_contract_date` | `_compute_first_non_trial_contract_date` | Có | contract_ids, contract_ids.date_start, contract_ids.date_end, contract_ids.trial_date_end, contract_ids.state, contract_ids, contract_ids.date_start, contract_ids.date_end, contract_ids.trial_date_end | cc1_hcm/models/hr_employee.py:61 |
| `termination_date` | `_compute_termination_date` | Có | contract_ids, contract_ids.date_start, contract_ids.date_end, contract_ids.state | xb_hr_seniority/models/hr_employee.py:65 |
| `seniority_years` | `_compute_seniority` | Không | - | cc1_hcm/models/hr_employee.py:72 |
| `seniority_months` | `_compute_seniority` | Không | - | cc1_hcm/models/hr_employee.py:72 |
| `non_trial_seniority_years` | `_compute_non_trial_seniority` | Không | - | cc1_hcm/models/hr_employee.py:87 |
| `non_trial_seniority_months` | `_compute_non_trial_seniority` | Không | - | cc1_hcm/models/hr_employee.py:87 |
| `seniority_message` | `_compute_seniority_message` | Không | - | xb_hr_seniority/models/hr_employee.py:90 |
| `advance_account_id` | `_compute_advance_account_id` | Có | company_id, company_id.advance_account_id | xb_hr_account/models/hr_employee.py:14 |
| `attendance_face_id` | `_compute_attendance_face_id` | Không | - | xb_attendance_device_face/models/hr_employee.py:23 |
| `payslips_count` | `_compute_payslips_count` | Không | - | xb_hr_payroll/models/hr_employee.py:25 |
| `payroll_contribution_reg_count` | `_compute_payroll_contribution_reg_count` | Không | - | xb_hr_payroll/models/hr_employee.py:31 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_verify_pin` | pin | The PIN must be a sequence of digits. | hr/models/hr_employee.py:351 |
| `_check_ssnid` | ssnid | - | hr/models/hr_employee.py:357 |
| `_unlink_except_open_contract` | - | You cannot delete an employee with a running contract. | hr_contract/models/hr_employee.py:240 |
| `_check_next_appraisal_date` | next_appraisal_date | You cannot set 'Next Appraisal Date' in the past. | xb_hr_appraisal/models/hr_employee.py:23 |
| `_check_grade_department` | department_id, grade_id | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | xb_hr_employee_grade/models/hr_employee.py:12 |
| `_check_marital_partner` | relative_ids | The employee %(name)s can not have both husband and wife at the same time. | xb_hr_employee_relative/models/hr_employee.py:46 |
| `_check_role_department` | department_id, role_id | Department Inconsistency! The role '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the role or the employee | xb_hr_role/models/hr_employee.py:13 |
| `_check_first_contract_date` | first_contract_date, first_non_trial_contract_date | The first contract date cannot be later than the actual first contract date in the first non trial contract. Please check and correct the date. | cc1_hcm/models/hr_employee.py:46 |
| SQL `barcode_uniq` | unique (barcode) | The Badge ID must be unique, this one is already assigned to another employee. | hr/models/hr_employee.py:19 |
| SQL `user_uniq` | unique (user_id, company_id) | A user cannot be linked to multiple employees in the same company. | hr/models/hr_employee.py:19 |
| SQL `employee_token_unique` | unique(employee_token) | Error: each employee token must be unique | xb_planning/models/hr.py:12 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Launch Plan | `%(plan_wizard_action)d` | action | not active | hr.group_hr_user | - | hr |
| Generate | `generate_random_barcode` | object | barcode | - | - | hr |
| Print Badge | `%(hr_employee_print_badge)d` | action | not barcode | - | - | hr |
| Launch Plan | `%(plan_wizard_action)d` | action | - | hr.group_hr_user | - | hr |
| - | `action_open_last_month_attendances` | object | hours_last_month == 0 | hr_attendance.group_hr_attendance_officer | - | hr_attendance |
| - | `action_open_last_month_overtime` | object | total_overtime == 0.0 | hr_attendance.group_hr_attendance_officer | - | hr_attendance |
| - | `action_open_contract` | object | employee_type not in ['employee', 'student', 'trainee'] | hr_contract.group_hr_contract_manager | - | hr_contract |
| - | `action_time_off_dashboard` | object | not is_absent | - | - | hr_holidays |
| - | `action_time_off_dashboard` | object | not show_leaves | base.group_user | - | hr_holidays |
| - | `%(hr_org_chart.action_hr_employee_org_chart)d` | action | not parent_id and not child_ids | - | - | hr_org_chart |
| - | `action_open_work_entries` | object | not has_work_entries | - | - | hr_work_entry |
| - | `%(action_employee_document_context)d` | action | - | - | - | xb_employee_documents |
| Request Appraisal | `action_send_appraisal_request` | object | parent_user_id != uid and ongoing_appraisal_count != 0 | !xb_hr_appraisal.group_hr_appraisal_user | - | xb_hr_appraisal |
| Request Appraisal | `action_send_appraisal_request` | object | ongoing_appraisal_count != 0 | xb_hr_appraisal.group_hr_appraisal_user | - | xb_hr_appraisal |
| - | `action_open_last_appraisal` | object | not last_appraisal_id | - | - | xb_hr_appraisal |
| Signature Request | `%(sign_contract_wizard_action)d` | action | - | hr_contract.group_hr_contract_manager | - | xb_hr_contract_sign |
| - | `open_employee_sign_requests` | object | sign_request_count == 0 | hr_contract.group_hr_contract_manager | - | xb_hr_contract_sign |
| - | `action_view_resignations` | object | hr_employee_resignations_count >= 0 | - | - | xb_hr_employee_resign |
| - | `%(hr_employee_action_meal_order_line)d` | action | - | xb_hr_meal.hr_meal_group_user | - | xb_hr_meal |
| - | `action_view_planning` | object | not has_slots | - | - | xb_planning |
| - | `action_timesheet_from_employee` | object | not has_timesheet | hr_timesheet.group_hr_timesheet_user | - | hr_timesheet |
| - | `action_view_finger_template` | object | - | xb_attendance_device.group_attendance_devices_manager | - | xb_attendance_device |
| - | `action_view_applicants` | object | hr_applicants_count == 0 | hr_recruitment.group_hr_recruitment_user | - | xb_hr_recruitment |
| View Seniority | `action_view_employee_seniority` | object | not first_contract_date | - | - | xb_hr_seniority |
| - | `action_view_skill_reports` | object | - | - | - | xb_hr_skill_framework |
| - | `action_view_unmet_skill_report` | object | - | - | - | xb_hr_skill_framework |
| - | `action_view_qualified_skill_report` | object | - | - | - | xb_hr_skill_framework |
| - | `action_view_overtime_report` | object | - | - | - | xb_hr_overtime |
| Reset Attendance Face | `action_reset_attendance_face` | object | not attendance_face_id | hr.group_hr_manager | The employee will have to register the face again from the mobile app. Continue? | xb_attendance_device_face |
| - | `action_view_payslips` | object | - | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| - | `action_view_payroll_contribution_registers` | object | not payroll_contribution_reg_count | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| - | `action_update_employee_hourly_cost` | object | - | hr_timesheet.group_timesheet_manager | This action calculate hourly cost base on its payslip data and update the result into this field. Are you sure to proceed? | xb_hr_timesheet_payroll |
| - | `action_open_contract` | object | employee_type not in ['employee', 'student', 'trainee'] | hr_contract.group_hr_contract_employee_manager | - | cc1_hcm |
| - | `hr_org_chart.action_hr_employee_org_chart` | action | not parent_id and not child_ids | - | - | cc1_hcm |
| Launch Plan | `hr.plan_wizard_action` | action | not active | hr.group_hr_user | - | cc1_hcm |
| - | `action_view_skill_reports` | object | - | - | - | cc1_hcm |
| - | `action_view_unmet_skill_report` | object | - | - | - | cc1_hcm |
| - | `action_view_qualified_skill_report` | object | - | - | - | cc1_hcm |
| - | `action_view_payslips` | object | - | - | - | cc1_hcm |
| - | `action_view_payroll_contribution_registers` | object | not payroll_contribution_reg_count | - | - | cc1_hcm |
| - | `action_view_finger_template` | object | - | xb_attendance_device.group_attendance_devices_manager | - | cc1_hcm |
| - | `action_open_last_month_attendances` | object | hours_last_month == 0 | hr_attendance.group_hr_attendance_officer | - | cc1_hcm |
| - | `action_open_last_month_overtime` | object | total_overtime == 0.0 | hr_attendance.group_hr_attendance_officer | - | cc1_hcm |
| - | `action_view_overtime_report` | object | - | - | - | cc1_hcm |
| View Seniority | `action_view_employee_seniority` | object | - | - | - | cc1_hcm |
| Generate | `generate_random_barcode` | object | barcode | - | - | cc1_hcm |
| Print Badge | `hr.hr_employee_print_badge` | action | not barcode | - | - | cc1_hcm |
| - | `action_open_employee_document_list` | object | - | hr.group_hr_user | - | cc1_hcm_document |
| - | `action_view_applicants` | object | hr_applicants_count == 0 | hr_recruitment.group_hr_recruitment_user | - | cc1_hcm_recruitment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:447 | Có | 3/3 | work_permit_scheduled_activity | - | - | 2 | - | message_post; gọi _remove_work_contact_id,_sync_user |
| 2 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:63 | Có | 2/2 | groups_id | - | - | 2 | - | ref hr_attendance.group_hr_attendance_officer |
| 3 | hr_contract | Chuẩn Odoo | models/hr_employee.py:230 | Có | 0/2 | resource_calendar_id | - | - | - | - | - |
| 4 | hr_skills | Chuẩn Odoo | models/hr_employee.py:37 | Có | 0/2 | - | - | - | - | - | - |
| 5 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:66 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:30 | Có | 1/0 | - | - | - | 1 | The employee '%s' is currently referred by an attendance machine user. Hence, you can not change the Badge ID of the employee | ghi đè chuẩn |
| 7 | project_timesheet_holidays | Chuẩn Odoo | models/hr_employee.py:23 | Có | 3/3 | - | - | - | - | - | - |
| 8 | l10n_vn_xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:24 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _apply_vietnam_empoloyee_payable_account |
| 9 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:143 | Có | 2/0 | company_type, partner_type_id | - | - | - | - | ghi đè chuẩn; gọi get_partner_type_employee |
| 10 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_employee.py:11 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _site_demote_users |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:409 | Có | 1/10 | name | tạo ? | - | 4 | - | ref hr.menu_hr_root; gọi _remove_work_contact_id,_sync_user |
| 2 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:53 | Có | 4/0 | users | tạo ? | - | 1 | - | ref hr_attendance.group_hr_attendance_officer |
| 3 | hr_skills | Chuẩn Odoo | models/hr_employee.py:20 | Có | 0/5 | - | tạo ?; tạo hr.resume.line | - | - | - | ref hr_skills.resume_type_experience |
| 4 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:58 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | hr_recruitment | Chuẩn Odoo | models/hr_employee.py:13 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 6 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:23 | Có | 0/2 | unamapped_attendance_device_ids | tạo ? | - | 1 | - | ghi đè chuẩn |
| 7 | project_timesheet_holidays | Chuẩn Odoo | models/hr_employee.py:12 | Có | 0/3 | - | tạo ? | - | - | - | - |
| 8 | l10n_vn_xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:19 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 9 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:133 | Có | 1/2 | company_type, partner_type_id | tạo ? | - | - | - | ghi đè chuẩn; gọi get_partner_type_employee |

### `_compute_display_name`
Decorator: `api.depends('company_id', 'user_id')`, `api.depends_context('allowed_company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:211 | Có | 0/1 | - | - | - | - | - | - |
| 2 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:38 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_planning | Tùy chỉnh Xboss | models/hr.py:35 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 4 | hr_timesheet | Chuẩn Odoo | models/hr_employee.py:28 | Có | 0/4 | - | - | - | 1 | - | - |

### `_get_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:143 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_old_address | Tùy chỉnh Xboss | models/hr_employee.py:6 | Có | 0/0 | - | - | - | - | - | - |
| 3 | hotfix_old_address_2 | Tùy chỉnh Xboss | models/hr_employee.py:6 | Có | 0/0 | - | - | - | - | - | - |

### `_get_user_m2o_to_empty_on_archived_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:490 | Không | - | - | - | - | - | - | - |
| 2 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:29 | Có | 0/0 | - | - | - | - | - | - |
| 3 | hr_expense | Chuẩn Odoo | models/hr_employee.py:66 | Có | 0/0 | - | - | - | - | - | - |

### `_remove_work_contact_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:373 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:162 | Không | - | - | - | - | 1 | - | **ghi đè không super**; ghi đè chuẩn |
| 3 | hotfix_cc1_hcm_5 | Tùy chỉnh Xboss | models/hr_employee.py:7 | Không | - | - | - | - | 1 | - | **ghi đè không super**; ghi đè chuẩn |

### `_compute_first_contract_date`
Decorator: `api.depends('contract_ids.state', 'contract_ids.date_start', 'contract_ids.active', 'is_manual_input_first_contract_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:82 | Không | - | first_contract_date | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:35 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_first_non_trial_contract_date`
Decorator: `api.depends('contract_ids', 'contract_ids.date_start', 'contract_ids.date_end', 'contract_ids.trial_date_end', 'contract_ids.state', 'contract_ids.job_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:53 | Không | - | first_non_trial_contract_date | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:61 | Không | - | first_non_trial_contract_date | - | - | - | - | - |

### `_compute_non_trial_seniority`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:82 | Không | - | non_trial_seniority_months, non_trial_seniority_years | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:87 | Không | - | non_trial_seniority_months, non_trial_seniority_years | - | - | - | - | - |

### `_compute_seniority`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:74 | Không | - | seniority_months, seniority_years | - | - | - | - | - |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:72 | Không | - | seniority_months, seniority_years | - | - | - | - | gọi _get_first_contract_date |

### `_employee_attendance_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:557 | Không | - | - | - | - | - | - | gọi _get_expected_attendances |
| 2 | hr_contract | Chuẩn Odoo | models/hr_employee.py:167 | Có | 1/0 | - | - | - | 1 | - | gọi _get_expected_attendances |

### `_get_calendar_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:578 | Không | - | - | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | models/hr_employee.py:209 | Có | 2/4 | - | - | - | 1 | - | - |

### `_get_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:98 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:17 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_expected_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:565 | Không | - | - | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | models/hr_employee.py:189 | Có | 2/4 | - | - | - | 1 | - | - |

### `_get_timesheets_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project_timesheet_timeoff_payroll | Tùy chỉnh Xboss | models/hr_employee.py:8 | Có | 0/2 | - | - | - | - | - | - |
| 2 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_unusual_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:600 | Không | - | - | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | models/hr_employee.py:144 | Có | 1/5 | - | - | - | 2 | - | - |

### `_is_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_award | Tùy chỉnh Xboss | models/hr_employee.py:11 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_employee.py:11 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:79 | Có | 0/1 | - | ghi hr.attendance | - | 1 | - | - |
| 2 | xb_planning | Tùy chỉnh Xboss | models/hr.py:86 | Có | 0/4 | - | - | - | 1 | - | ghi đè chuẩn |

### `action_create_transfer_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_transfer | Tùy chỉnh Xboss | models/hr_employee.py:34 | Không | - | transfer_leaves | - | - | - | - | gọi action_copy_to_company |
| 2 | hotfix_cc1_hr_transfer | Tùy chỉnh Xboss | models/hr_employee.py:7 | Có | 0/2 | transfer_leaves | - | - | - | - | - |

### `generate_work_entries`
Decorator: `api.returns('hr.work.entry', lambda value: value.ids)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_employee.py:10 | Không | - | - | - | - | - | - | gọi _get_all_contracts,_get_contracts |
| 2 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_employee.py:8 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:482 | Có | 1/1 | - | - | - | - | - | - |
| 2 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:75 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_apply_vietnam_empoloyee_payable_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:7 | Không | - | property_account_payable_id | - | - | 2 | - | - |

### `_attendance_action_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:161 | Không | - | check_out | tạo hr.attendance | - | 1 | Cannot perform check out on %(empl_name)s, could not find corresponding check in. Your attendances have probably been modified manually by human resources. | - |

### `_build_name_seach_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_barcode_in_emp_name | Tùy chỉnh Xboss | models/hr_employee.py:17 | Không | - | - | - | - | - | - | - |

### `_calc_advance_time_off_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_employee.py:21 | Không | - | actual_lastcall, date_from, date_to, lastcall, nextcall, number_of_days | - | - | - | - | message_post; gọi _parse_leave_allocation_data |

### `_check_employee_unreconciled_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/hr_employee.py:26 | Không | - | - | - | - | - | - | gọi _prepare_unreconciled_move_lines_domain |

### `_check_first_contract_date`
Decorator: `api.constrains('first_contract_date', 'first_non_trial_contract_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:46 | Không | - | - | - | - | - | The first contract date cannot be later than the actual first contract date in the first non trial contract. Please check and correct the date. | - |

### `_check_grade_department`
Decorator: `api.constrains('department_id', 'grade_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_grade | Tùy chỉnh Xboss | models/hr_employee.py:12 | Không | - | - | - | - | - | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | - |

### `_check_marital_partner`
Decorator: `api.constrains('relative_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/hr_employee.py:46 | Không | - | - | - | - | - | The employee %(name)s can not have both husband and wife at the same time. | - |

### `_check_next_appraisal_date`
Decorator: `api.constrains('next_appraisal_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:23 | Không | - | - | - | - | - | You cannot set 'Next Appraisal Date' in the past. | - |

### `_check_private_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:249 | Không | - | - | - | - | - | The fields %r you try to read is not available on the public employee profile. | - |

### `_check_role_department`
Decorator: `api.constrains('department_id', 'role_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_role | Tùy chỉnh Xboss | models/hr_employee.py:13 | Không | - | - | - | - | - | Department Inconsistency! The role '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the role or the employee | - |

### `_check_ssnid`
Decorator: `api.constrains('ssnid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:357 | Không | - | - | - | - | - | - | - |

### `_check_verified_work_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:107 | Không | - | - | - | - | - | Your work log for the period has been finalized. If you need to make any adjustments, please contact your department manager or HR staff for assistance.  Reference details:  %s | - |

### `_compute_advance_account_id`
Decorator: `api.depends('company_id', 'company_id.advance_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | advance_account_id | - | - | - | - | gọi _get_default_advance_account |

### `_compute_appraisal_count`
Decorator: `api.depends('appraisal_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:33 | Không | - | appraisal_count | - | - | - | - | - |

### `_compute_attendance_face_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/hr_employee.py:23 | Không | - | attendance_face_id | - | - | - | - | - |

### `_compute_attendance_state`
Decorator: `api.depends('last_attendance_id.check_in', 'last_attendance_id.check_out', 'last_attendance_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:156 | Không | - | attendance_state | - | - | 1 | - | - |

### `_compute_avatar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:171 | Có | 2/0 | - | - | - | 1 | - | - |

### `_compute_avatar_1024`
Decorator: `api.depends('name', 'user_id.avatar_1024', 'image_1024')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:156 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_128`
Decorator: `api.depends('name', 'user_id.avatar_128', 'image_128')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:168 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_1920`
Decorator: `api.depends('name', 'user_id.avatar_1920', 'image_1920')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:152 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_256`
Decorator: `api.depends('name', 'user_id.avatar_256', 'image_256')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:164 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_512`
Decorator: `api.depends('name', 'user_id.avatar_512', 'image_512')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:160 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_contract_warning`
Decorator: `api.depends('contract_id', 'contract_id.state', 'contract_id.kanban_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:87 | Không | - | contract_warning | - | - | - | - | - |

### `_compute_contracts_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:91 | Không | - | contracts_count | - | - | 1 | - | - |

### `_compute_current_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:16 | Không | - | current_leave_id | - | - | 1 | - | - |

### `_compute_dependant`
Decorator: `api.depends('relative_ids', 'relative_ids.is_dependant', 'relative_ids.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/hr_employee.py:54 | Không | - | children, other_dependant, total_dependant | - | - | - | - | - |

### `_compute_document_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/hr_employee.py:10 | Không | - | document_count | - | - | - | - | - |

### `_compute_expense_manager`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_employee.py:56 | Không | - | expense_manager_id | - | - | - | - | - |

### `_compute_has_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/hr_employee.py:14 | Không | - | has_timesheet | - | 1 | - | - | - |

### `_compute_has_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_employee.py:11 | Không | - | has_work_entries | - | 1 | - | - | - |

### `_compute_hours_last_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:96 | Không | - | hours_last_month, hours_last_month_display | - | - | - | - | - |

### `_compute_hours_today`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:120 | Không | - | hours_previously_today, hours_today, last_attendance_worked_hours | - | - | - | - | - |

### `_compute_hr_applicants_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/hr_employee.py:13 | Không | - | hr_applicants_count | - | - | - | - | - |

### `_compute_hr_employee_resignations_count`
Decorator: `api.depends('hr_employee_resignation_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | hr_employee_resignations_count | - | - | - | - | - |

### `_compute_last_attendance_id`
Decorator: `api.depends('attendance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:149 | Không | - | last_attendance_id | - | - | - | - | - |

### `_compute_marital`
Decorator: `api.depends('relative_ids', 'relative_ids.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/hr_employee.py:26 | Không | - | marital | - | - | - | - | - |

### `_compute_meals_count`
Decorator: `api.depends('meal_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_meal | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | meals_count | - | - | 1 | - | - |

### `_compute_next_appraisal_date`
Decorator: `api.depends('ongoing_appraisal_count', 'company_id.appraisal_plan')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:53 | Không | - | next_appraisal_date | - | - | - | - | - |

### `_compute_ongoing_appraisal_count`
Decorator: `api.depends('appraisal_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:40 | Không | - | ongoing_appraisal_count | - | - | - | - | - |

### `_compute_payroll_contribution_reg_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:31 | Không | - | payroll_contribution_reg_count | - | - | 1 | - | - |

### `_compute_payslips_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:25 | Không | - | payslips_count | - | - | - | - | - |

### `_compute_private_country_id`
Decorator: `api.depends('permanent_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:123 | Không | - | private_country_id | - | - | - | - | - |

### `_compute_private_state_id`
Decorator: `api.depends('permanent_state_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:128 | Không | - | private_state_id | - | - | - | - | - |

### `_compute_private_street`
Decorator: `api.depends('permanent_street', 'permanent_ward_id', 'permanent_district_id', 'permanent_state_id', 'permanent_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:133 | Không | - | private_street | - | - | - | - | gọi _get_address |

### `_compute_private_street2`
Decorator: `api.depends('temporary_street', 'temporary_ward_id', 'temporary_district_id', 'temporary_state_id', 'temporary_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:138 | Không | - | private_street2 | - | - | - | - | gọi _get_address |

### `_compute_related_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:28 | Không | - | related_partner_id | - | - | - | - | - |

### `_compute_resigned`
Decorator: `api.depends('hr_employee_resignation_ids', 'contract_ids', 'contract_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee.py:34 | Không | - | resigned | - | - | - | - | - |

### `_compute_seniority_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:90 | Không | - | seniority_message | - | - | - | - | - |

### `_compute_show_award_for_current_user`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_award | Tùy chỉnh Xboss | models/hr_employee.py:21 | Không | - | show_award | - | - | - | - | - |

### `_compute_show_discipline_for_current_user`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_employee.py:21 | Không | - | show_discipline | - | - | - | - | - |

### `_compute_sign_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_employee.py:18 | Không | - | sign_request_count | - | - | 1 | - | ref xb_sign.sign_item_role_employee |

### `_compute_skill_ids`
Decorator: `api.depends('employee_skill_ids.skill_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee.py:15 | Không | - | skill_ids | - | - | - | - | - |

### `_compute_spouse_birthdate`
Decorator: `api.depends('relative_ids', 'marital')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative_birthdate | Tùy chỉnh Xboss | models/hr_employee_relative_birthdate.py:10 | Không | - | spouse_birthdate | - | - | - | - | - |

### `_compute_spouse_name`
Decorator: `api.depends('relative_ids', 'marital')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/hr_employee.py:34 | Không | - | spouse_complete_name | - | - | - | - | - |

### `_compute_termination_date`
Decorator: `api.depends('contract_ids', 'contract_ids.date_start', 'contract_ids.date_end', 'contract_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:65 | Không | - | termination_date | - | - | - | - | - |

### `_compute_total_finger_template_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:18 | Không | - | total_finger_template_records | - | - | - | - | - |

### `_compute_total_overtime`
Decorator: `api.depends('overtime_ids.duration', 'attendance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:89 | Không | - | total_overtime | - | - | - | - | - |

### `_compute_uncomplete_goals_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:46 | Không | - | uncomplete_goals_count | - | - | - | - | - |

### `_compute_work_contact_details`
Decorator: `api.depends('work_contact_id.vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:30 | Có | 0/1 | vat | - | - | - | - | - |

### `_compute_work_permit_name`
Decorator: `api.depends('name', 'permit_no')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:184 | Không | - | work_permit_name | - | - | - | - | - |

### `_compute_yy_mm_of_birth`
Decorator: `api.depends('birthday')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee.py:19 | Không | - | dyob, mob, yob | - | - | - | - | - |

### `_copy_cache_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:256 | Không | - | - | - | - | - | - | - |

### `_create_future_public_holidays_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_timesheet_holidays | Chuẩn Odoo | models/hr_employee.py:60 | Không | - | - | tạo account.analytic.line | - | 1 | - | - |

### `_cron_check_work_permit_validity`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:272 | Không | - | work_permit_scheduled_activity | - | - | - | - | activity_schedule |

### `_default_country_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:8 | Không | - | - | - | - | - | - | - |

### `_default_employee_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:15 | Không | - | - | - | - | - | - | - |

### `_default_ethnic_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | - | - | - | - | - | - |

### `_default_religion_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_profiles | Tùy chỉnh Xboss | models/hr_employee.py:11 | Không | - | - | - | - | - | - | - |

### `_delete_future_public_holidays_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_timesheet_holidays | Chuẩn Odoo | models/hr_employee.py:55 | Không | - | global_leave_id | - | - | 1 | - | - |

### `_filter_seniority_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:121 | Không | - | - | - | - | - | - | - |

### `_get_advance_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:30 | Không | - | - | - | - | - | - | gọi _get_receivable_account |

### `_get_age`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:608 | Không | - | - | - | - | - | - | - |

### `_get_all_contracts`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:138 | Không | - | - | - | - | - | - | - |

### `_get_appraisal_plan_starting_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:80 | Không | - | - | - | - | - | - | - |

### `_get_attendace_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:154 | Không | - | - | - | - | - | - | - |

### `_get_attendance_face`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/hr_employee.py:11 | Không | - | - | - | - | 2 | - | - |

### `_get_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:117 | Có | 0/4 | - | - | - | 2 | - | - |

### `_get_calendar_periods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:268 | Không | - | - | - | - | 1 | - | - |

### `_get_contracts_of_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:27 | Không | - | - | - | - | - | - | - |

### `_get_default_advance_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:18 | Không | - | - | - | - | - | - | - |

### `_get_employee_m2o_to_empty_on_archived_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:487 | Không | - | - | - | - | - | - | - |

### `_get_first_contract_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:55 | Không | - | - | - | - | - | - | gọi _get_first_contracts |

### `_get_first_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:48 | Không | - | - | - | - | 1 | - | - |

### `_get_incoming_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:114 | Không | - | - | - | - | - | - | gọi _get_contracts |

### `_get_last_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:72 | Không | - | - | - | - | - | - | - |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:95 | Có | 0/2 | - | - | - | - | - | - |

### `_get_mandatory_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:111 | Không | - | - | - | - | - | - | - |

### `_get_non_contract_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:35 | Không | - | - | - | - | - | - | - |

### `_get_non_contract_resource_calendar_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:39 | Không | - | r | - | - | - | - | gọi _get_non_contract_resource_calendar |

### `_get_payable_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:22 | Không | - | - | - | - | - | - | - |

### `_get_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:80 | Không | - | - | - | - | - | - | - |

### `_get_payslips_in_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:64 | Không | - | - | - | - | - | - | - |

### `_get_public_holidays`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:83 | Không | - | - | - | - | - | - | - |

### `_get_receivable_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_employee.py:26 | Không | - | - | - | - | - | - | - |

### `_get_resource_calendar_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:53 | Không | - | employee | - | - | - | The given date_start and date_end passed into the method `_get_resource_calendar_intervals(start, end)` must be in the same type. This could be a programming error...; The given date_start must be ear | gọi _get_contracts |

### `_get_timesheet_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/hr_employee.py:7 | Không | - | - | - | 1 | - | - | - |

### `_get_tz`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:542 | Không | - | - | - | - | - | - | - |

### `_get_tz_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:551 | Không | - | - | - | - | - | - | - |

### `_get_unaccent_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:39 | Không | - | - | - | - | - | - | - |

### `_get_valid_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:41 | Không | - | - | - | - | - | - | - |

### `_get_value_of_leave_allocation_for_contract`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_leave_allocation | Tùy chỉnh Xboss | models/hr_employee.py:38 | Không | - | - | - | - | - | - | - |

### `_get_work_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:148 | Không | - | - | - | - | - | - | gọi _get_resource_calendar_intervals |

### `_group_hr_expense_user_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_employee.py:36 | Không | - | - | - | - | - | - | ref hr_expense.group_hr_expense_team_approver |

### `_init_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:41 | Có | 0/0 | - | - | 1 | - | - | gọi _default_employee_token |

### `_inverse_first_contract_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:38 | Không | - | is_manual_input_first_contract_date | - | - | - | - | - |

### `_inverse_work_contact_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee.py:49 | Có | 0/1 | vat | - | - | 1 | - | - |

### `_is_leave_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:44 | Không | - | - | - | - | - | - | - |

### `_lang_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:34 | Không | - | - | - | - | - | - | - |

### `_mail_get_partner_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:621 | Không | - | - | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:531 | Không | - | - | - | - | - | - | - |

### `_onchange_default_planning_role_id`
Decorator: `api.onchange('default_planning_role_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:78 | Không | - | planning_role_ids | - | - | - | - | - |

### `_onchange_planning_role_ids`
Decorator: `api.onchange('planning_role_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:82 | Không | - | default_planning_role_id | - | - | - | - | - |

### `_onchange_timezone`
Decorator: `api.onchange('resource_calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:369 | Không | - | - | - | - | - | - | - |

### `_onchange_user`
Decorator: `api.onchange('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:363 | Không | - | name | - | - | - | - | gọi _sync_user |

### `_parse_leave_allocation_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_leave_accrual_plan | Tùy chỉnh Xboss | models/hr_employee.py:11 | Không | - | - | - | - | - | - | - |

### `_phone_get_number_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:618 | Không | - | - | - | - | - | - | - |

### `_planning_get_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:59 | Không | - | employee.id | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:83 | Có | 0/2 | - | - | - | - | - | gọi _populate_set_manager |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:88 | Không | - | - | - | - | - | - | - |

### `_populate_set_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:134 | Không | - | - | - | - | - | - | - |

### `_prepare_device_user_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:42 | Không | - | - | - | - | - | - | gọi _get_unaccent_name |

### `_prepare_resource_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:395 | Có | 0/6 | - | - | - | - | - | - |

### `_prepare_unreconciled_move_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/hr_employee.py:8 | Không | - | - | - | - | 1 | Journal is invalid! Journal %s does not belong to company %s. | - |

### `_prepare_upload_to_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:145 | Không | - | - | - | - | - | - | mở employee.upload.wizard |

### `_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:307 | Có | 0/2 | - | - | - | 1 | You do not have access to this document. | - |

### `_search_birthday`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee.py:31 | Không | - | - | - | - | - | - | - |

### `_search_non_trial_seniority_months`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:154 | Không | - | - | - | - | - | - | gọi _filter_seniority_message |

### `_search_non_trial_seniority_years`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:151 | Không | - | - | - | - | - | - | gọi _filter_seniority_message |

### `_search_seniority_months`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:148 | Không | - | - | - | - | - | - | gọi _filter_seniority_message |

### `_search_seniority_years`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:145 | Không | - | - | - | - | - | - | gọi _filter_seniority_message |

### `_send_birthday_notification_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee.py:112 | Không | - | - | - | - | - | - | ref xb_hr_employee_birthday.email_template_birthday_notification |

### `_site_demote_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_employee.py:20 | Không | - | - | - | - | 2 | - | - |

### `_slot_get_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/hr.py:68 | Không | - | - | - | - | - | - | ref xb_planning.planning_action_open_shift,xb_planning.planning_menu_root |

### `_sync_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:384 | Không | - | image_1920, tz | - | - | - | - | - |

### `_unlink_except_open_contract`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:240 | Không | - | - | - | - | - | You cannot delete an employee with a running contract. | - |

### `_upcoming_appraisal_creation_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee.py:60 | Không | - | - | - | - | - | - | - |

### `_update_employee_hourly_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_employee.py:22 | Không | - | - | - | - | - | - | gọi _get_last_payslip |

### `_verify_pin`
Decorator: `api.constrains('pin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:351 | Không | - | - | - | - | - | The PIN must be a sequence of digits. | - |

### `action_copy_to_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_transfer | Tùy chỉnh Xboss | models/hr_employee.py:7 | Không | - | - | - | - | - | - | mở hr.employee.copy.wizard |

### `action_create_concurrent_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_transfer | Tùy chỉnh Xboss | models/hr_employee.py:19 | Không | - | reuse_contact, reuse_user | - | - | - | - | gọi action_copy_to_company |

### `action_create_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:190 | Không | - | - | - | - | - | This employee already has an user. | ref hr.view_users_simple_form; mở res.users |

### `action_open_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/hr_employee.py:244 | Không | - | - | - | - | - | - | - |

### `action_open_employee_document_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_document | Tùy chỉnh Xboss | models/hr_employee.py:9 | Không | - | - | - | - | - | - | ref cc1_hcm_document.employee_document_view_kanban |

### `action_open_last_month_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:200 | Không | - | - | - | - | - | - | ref hr_attendance.hr_attendance_employee_simple_tree_view; mở hr.attendance |

### `action_open_last_month_overtime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_employee.py:214 | Không | - | - | - | - | - | - | mở hr.attendance.overtime |

### `action_open_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_employee.py:23 | Không | - | - | - | - | - | - | mở hr.work.entry |

### `action_reset_attendance_face`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/hr_employee.py:27 | Không | - | - | - | - | - | - | message_post |

### `action_time_off_dashboard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:32 | Không | - | - | - | - | - | - | ref hr_holidays.hr_leave_employee_view_dashboard; mở hr.leave |

### `action_timesheet_from_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/hr_employee.py:64 | Không | - | - | - | - | - | - | - |

### `action_unlink_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/hr_employee.py:46 | Không | - | - | tạo hr.employee.delete.wizard | - | - | You cannot delete employees who have timesheets. | ref hr_timesheet.hr_employee_delete_wizard_form; mở hr.employee.delete.wizard |

### `action_update_employee_hourly_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/hr_employee.py:31 | Không | - | - | - | - | - | - | gọi _update_employee_hourly_cost |

### `action_upload_to_attendance_by_icloud`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:126 | Không | - | - | - | - | - | Employee '%s' is connected to the attendance device using protocol 'TCP or UDP'. Therefore, the 'icloud' protocol cannot be used to upload | ref xb_attendance_device.employee_upload_wizard_icloud_view_form; gọi _prepare_upload_to_attendance |

### `action_upload_to_attendance_by_tcp_udp`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:107 | Không | - | - | - | - | - | Employee '%s' is connected to the attendance device using protocol 'icloud'. Therefore, the 'TCP or UDP' protocol cannot be used to upload | ref xb_attendance_device.employee_upload_wizard_tcp_udp_view_form; gọi _prepare_upload_to_attendance |

### `action_view_applicants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/hr_employee.py:20 | Không | - | context, domain, res_id, views | - | - | - | - | ref hr_recruitment.crm_case_form_view_job |

### `action_view_employee_seniority`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_seniority | Tùy chỉnh Xboss | models/hr_employee.py:157 | Không | - | context, domain | - | - | - | - | - |

### `action_view_finger_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:92 | Không | - | context, domain, res_id, views | - | - | - | - | ref xb_attendance_device.view_finger_template_form |

### `action_view_payroll_contribution_registers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:40 | Không | - | - | - | - | - | - | - |

### `action_view_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:46 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `action_view_resignations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee.py:18 | Không | - | - | - | - | - | - | ref xb_hr_employee_resign.hr_employee_resignation_form |

### `create_device_user_if_not_exist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:54 | Không | - | uid, user_id | tạo attendance.device.user | - | - | - | gọi _prepare_device_user_data |

### `create_shift_scheduling_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_shift_rotation | Tùy chỉnh Xboss | models/hr_employee.py:14 | Không | - | - | tạo ? | - | - | The shift rotation line for employee %s are overlapped | - |

### `cron_notify_birthday_managers`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee.py:75 | Không | - | - | - | - | - | Invalid day_of_week: %s. Must be 0-6. | gọi _send_birthday_notification_email |

### `cron_send_next_week_birthday`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/hr_birthday_notify.py:13 | Không | - | - | tạo mail.mail | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/hr_employee.py:10 | Có | 0/3 | company_id | - | - | - | - | - |

### `fetch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:231 | Có | 0/6 | - | - | - | - | - | gọi _check_private_fields,_copy_cache_from |

### `generate_leave_allocation_for_contract`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_leave_allocation | Tùy chỉnh Xboss | models/hr_employee.py:16 | Không | - | - | tạo hr.leave.allocation | - | - | - | ref hr_holidays.holiday_status_cl; gọi _get_value_of_leave_allocation_for_contract |

### `generate_random_barcode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:538 | Không | - | barcode | - | - | - | - | - |

### `get_employee_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_employee.py:92 | Không | - | - | - | - | - | - | - |

### `get_employee_classify_department`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_employee.py:23 | Không | - | - | - | - | - | - | - |

### `get_formview_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:337 | Có | 0/3 | res_model | - | - | - | - | - |

### `get_formview_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:325 | Có | 1/1 | - | - | - | - | - | ref hr.hr_employee_public_view_form |

### `get_import_templates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:594 | Không | - | - | - | - | - | - | - |

### `get_last_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_appendix | Tùy chỉnh Xboss | models/hr_employee.py:8 | Không | - | - | - | - | - | - | gọi _get_contracts |

### `get_mandatory_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:47 | Không | - | - | - | - | - | - | gọi _get_mandatory_days |

### `get_mandatory_days_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:97 | Không | - | - | - | - | - | - | gọi _get_mandatory_days |

### `get_partner_type_employee`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_employee.py:126 | Không | - | - | - | - | - | - | ref xb_partner_type.partner_type_employee |

### `get_public_holidays_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:68 | Không | - | - | - | - | - | - | gọi _get_public_holidays,_get_tz |

### `get_special_days_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_employee.py:61 | Không | - | - | - | - | - | - | gọi get_mandatory_days_data,get_public_holidays_data |

### `get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:293 | Có | 0/1 | - | - | - | - | - | - |

### `get_views`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:299 | Có | 0/3 | hr.employee | - | - | - | - | - |

### `list_leaves_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/hr_employee.py:197 | Không | - | employee.id | - | - | - | - | gọi _get_resource_calendar_intervals |

### `name_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_barcode_in_emp_name | Tùy chỉnh Xboss | models/hr_employee.py:7 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_barcode_in_emp_name | Tùy chỉnh Xboss | models/hr_employee.py:24 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _build_name_seach_domain |

### `open_employee_sign_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_sign | Tùy chỉnh Xboss | models/hr_employee.py:32 | Không | - | - | - | - | 1 | - | ref xb_sign.sign_request_view_kanban,xb_hr_contract_sign.sign_request_employee_view_kanban,xb_sign.sign_item_role_employee; mở sign.request |

### `search_fetch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:217 | Có | 0/6 | - | - | - | - | - | gọi _check_private_fields |

### `toggle_active`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee.py:493 | Có | 0/6 | departure_date, departure_description, departure_reason_id | - | - | - | - | mở hr.departure.wizard; gọi _get_employee_m2o_to_empty_on_archived_employees,_get_user_m2o_to_empty_on_archived_employees |

### `upload_xb_attendance_device`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_employee.py:79 | Không | - | - | - | - | - | - | gọi create_device_user_if_not_exist,generate_random_barcode |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| just_workflow_engine | models/base.py:345 | `VM` | `get_view` | `new_fields_view_get` | - |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| open_view_employee_list_my | Employees | kanban,tree,form,activity,graph,pivot | [] | {'chat_icon': True} | hr |
| open_view_employee_tree | Employees Structure | tree,form | [('parent_id','=',False)] | - | hr |
| open_view_employee_list | Employees | form,tree | - | - | hr |
| act_employee_from_department | Employees | tree,kanban,form | - | {                 "searchpanel_default_department_id": active_id,                 "default_department_id": active_id,                 "search_default_group_department": 1,                 "search_defa | hr |
| hr_employee_action_from_department | Absent Employees | tree,kanban,form | - | {            'search_default_on_timeoff': 1,            'searchpanel_default_department_id': active_id,            'default_department_id': active_id} | hr_holidays |
| action_hr_employee_org_chart | Org Chart | hierarchy,kanban,tree,form,activity,graph,pivot | [] | {'chat_icon': True} | hr_org_chart |
| action_site_employee | Employees | kanban,tree,form,activity | [('is_site', '=', True)] | {'default_is_site': True, 'chat_icon': True} | cc1_hr_site |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_employee_user | Employees | menu_hr_employee_payroll | - | hr |
| menu_hr_employee_org_chart | Org Chart | hr.menu_hr_employee_payroll | hr.group_hr_user | hr_org_chart |
| planning_menu_settings_employee | Employees | planning_menu_settings | xb_planning.group_planning_manager | xb_planning |
| menu_hr_employee_user | Employees | menu_hr_employee | hr.group_hr_user | xb_hr_skill_framework |
| menu_site_employee | - | menu_site_employees | - | cc1_hr_site |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| hr_employee_print_badge | Print Badge | qweb-pdf | hr.print_employee_badge | - | hr |
| action_report_employee_cv | Employee Resume | qweb-pdf | hr_skills.report_employee_cv | hr_skills.paperformat_resume | hr_skills |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_data_check_work_permit_validity | HR Employee: check work permit validity | 1 days | - | model._cron_check_work_permit_validity() | hr |
| ir_cron_notify_birthday_managers | HR Employee: notify birthday managers | 1 days | False | model.cron_notify_birthday_managers() #day_of_week = 0 (Monday) to 6 (Sunday), default to 4 (Friday) | xb_hr_employee_birthday |
| ir_cron_generate_leave_allocation_for_contract | Time Off Allocation: Generate Leave Allocation for Contract | 1 days | False | # params: # day_to_allocate: The day of the month to allocate the yearly leave allocation # employee_domain: Extra domain of employees to allocate the leave allocation # holiday_status_id: ID of the h | cc1_hr_leave_allocation |
| ir_cron_weekly_birthday | Birthday Reminder Next Week | 1 days | True | model.cron_send_next_week_birthday() | hrr4_documentary |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_hr_employee_create_user | Create User | code | model_hr_employee | hr |
| action_print_employees_cv | Print Resume | code | hr.model_hr_employee | hr_skills |
| action_create_multi_appraisals | Request Appraisals | code | hr.model_hr_employee | xb_hr_appraisal |
| model_hr_employee_action_planning_view | View Planning | code | xb_planning.model_hr_employee | xb_planning |
| unlink_employee_action | Delete | code | hr.model_hr_employee | hr_timesheet |
| action_employee_upload_tcp_udp | Upload to Attendance Machine by TCP/UDP | code | model_hr_employee | xb_attendance_device |
| action_employee_upload_icloud | Upload to Attendance Machine by Icloud | code | model_hr_employee | xb_attendance_device |
| action_set_employee_not_come_work | Employee did not come to work | code | model_hr_employee | cc1_hcm |
| action_create_concurrent_employee | Create Concurrent Employee | code | hr.model_hr_employee | cc1_hr_transfer |
| action_create_transfer_employee | Create Transfer Employee | code | hr.model_hr_employee | cc1_hr_transfer |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_birthday_notification | Thông báo sinh nhật nhân viên | [REMINDER] Thông báo danh sách nhân viên có sinh nhật trong tháng {{ ctx.get('target_month') }}/{{ ctx.get('target_year') }} | {{ object.work_email if object.work_email else 'hr@xboss.com' }} | - | xb_hr_employee_birthday |
| mail_template_employee_not_come_work | Nhân viên: Thông báo nhân viên không đến nhận việc | [TB] Nhân viên {{ object.name }} sẽ không đến nhận việc | {{ ctx.get('email_to') if ctx.get('email_to') else '' }} | - | cc1_hcm |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_employee_comp_rule | Employee multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_hr_user` | RWCD | hr |
| `base.group_system` | R--- | hr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `website.base.group_system` | - | website.group_website_designer |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_hcm/models/hr_employee.py:162 _remove_work_contact_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hcm_5/models/hr_employee.py:7 _remove_work_contact_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_discipline/models/hr_employee.py:11 _is_manager | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_barcode_in_emp_name/models/hr_employee.py:7 name_get | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_barcode_in_emp_name/models/hr_employee.py:24 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_planning/models/hr.py:41 _init_column | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_hr_project/models/hr_employee.py:7 _get_timesheet_tasks | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_hr_timesheet_payroll/models/hr_employee.py:14 _get_timesheets_domain | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | just_workflow_engine/models/base.py:345 | Gán thay hàm VM.get_view = new_fields_view_get: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| sudo | Trung bình | cc1_hcm/models/hr_employee.py:162 _remove_work_contact_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_hcm_5/models/hr_employee.py:7 _remove_work_contact_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_attendance_device/models/hr_employee.py:23 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_attendance_device/models/hr_employee.py:30 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/hr.py:86 action_archive | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_base/models/hr_employee.py:49 _inverse_work_contact_details | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_barcode_in_emp_name/models/hr_employee.py:7 name_get | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_contract_sign/models/hr_employee.py:18 _compute_sign_request_count | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_contract_sign/models/hr_employee.py:18 _compute_sign_request_count | Tham chiếu cứng: xb_sign.sign_item_role_employee |
| sudo | Trung bình | xb_hr_contract_sign/models/hr_employee.py:32 open_employee_sign_requests | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_contract_sign/models/hr_employee.py:32 open_employee_sign_requests | Tham chiếu cứng: xb_sign.sign_request_view_kanban, xb_hr_contract_sign.sign_request_employee_view_kanban, xb_sign.sign_item_role_employee |
| env_ref | Trung bình | xb_hr_employee_birthday/models/hr_employee.py:112 _send_birthday_notification_email | Tham chiếu cứng: xb_hr_employee_birthday.email_template_birthday_notification |
| env_ref | Trung bình | xb_hr_employee_resign/models/hr_employee.py:18 action_view_resignations | Tham chiếu cứng: xb_hr_employee_resign.hr_employee_resignation_form |
| sudo | Trung bình | xb_hr_meal/models/hr_employee.py:14 _compute_meals_count | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_planning/models/hr.py:68 _slot_get_url | Tham chiếu cứng: xb_planning.planning_action_open_shift, xb_planning.planning_menu_root |
| env_ref | Trung bình | xb_attendance_device/models/hr_employee.py:92 action_view_finger_template | Tham chiếu cứng: xb_attendance_device.view_finger_template_form |
| env_ref | Trung bình | xb_attendance_device/models/hr_employee.py:107 action_upload_to_attendance_by_tcp_udp | Tham chiếu cứng: xb_attendance_device.employee_upload_wizard_tcp_udp_view_form |
| env_ref | Trung bình | xb_attendance_device/models/hr_employee.py:126 action_upload_to_attendance_by_icloud | Tham chiếu cứng: xb_attendance_device.employee_upload_wizard_icloud_view_form |
| env_ref | Trung bình | xb_hr_recruitment/models/hr_employee.py:20 action_view_applicants | Tham chiếu cứng: hr_recruitment.crm_case_form_view_job |
| sudo | Trung bình | xb_attendance_device_face/models/hr_employee.py:11 _get_attendance_face | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/hr_employee.py:31 _compute_payroll_contribution_reg_count | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_employee.py:46 action_view_payslips | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| sudo | Trung bình | l10n_vn_xb_hr_account/models/hr_employee.py:7 _apply_vietnam_empoloyee_payable_account | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_employee_advance/models/hr_employee.py:8 _prepare_unreconciled_move_lines_domain | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm/models/hr_employee.py:126 get_partner_type_employee | Tham chiếu cứng: xb_partner_type.partner_type_employee |
| env_ref | Trung bình | cc1_hcm_document/models/hr_employee.py:9 action_open_employee_document_list | Tham chiếu cứng: cc1_hcm_document.employee_document_view_kanban |
| env_ref | Trung bình | cc1_hr_leave_allocation/models/hr_employee.py:16 generate_leave_allocation_for_contract | Tham chiếu cứng: hr_holidays.holiday_status_cl |
| sudo | Trung bình | cc1_hr_site/models/hr_employee.py:20 _site_demote_users | Chạy quyền hệ thống (2 chỗ) |
| stacked_overrides | Trung bình | create | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_base, xb_attendance_device, l10n_vn_xb_hr_account, cc1_hcm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | write | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_base, xb_attendance_device, l10n_vn_xb_hr_account, cc1_hcm, cc1_hr_site); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | xb_employee_documents/models/hr_employee.py:7 | Trường document_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_employee.py:16 | Trường related_partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_employee.py:19 | Trường uncomplete_goals_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_employee.py:20 | Trường appraisal_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee.py:16 | Trường parent_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee.py:21 | Trường coach_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_profiles/models/hr_employee.py:40 | Trường permanent_district_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_profiles/models/hr_employee.py:61 | Trường temporary_district_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_hcm/models/hr_employee.py:8 | Trường department_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_hcm/models/hr_employee.py:9 | Trường job_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_sign/models/hr_employee.py:11 | Trường sign_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_birthday/models/hr_employee.py:12 | Trường birthday_by_week không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_resign/models/hr_employee.py:7 | Trường hr_employee_resignation_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_resign/models/hr_employee.py:11 | Trường resigned không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_meal/models/hr_employee.py:7 | Trường meal_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_shift_rotation/models/hr_employee.py:12 | Trường shift_scheduling_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/hr.py:26 | Trường employee_token không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/hr_employee.py:12 | Trường created_from_attendance_device không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/hr_employee.py:14 | Trường finger_templates_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/hr_employee.py:7 | Trường request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_seniority/models/hr_employee.py:29 | Trường non_trial_seniority_years không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_seniority/models/hr_employee.py:34 | Trường non_trial_seniority_months không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_employee.py:8 | Trường slip_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_employee.py:12 | Trường payroll_contribution_reg_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_employee.py:17 | Trường personal_income_tax_analysis_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm/models/hr_employee.py:26 | Trường employee_option không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm/models/hr_employee.py:31 | Trường is_manual_input_first_contract_date không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_base/models/hr_employee.py:38 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning/models/hr.py:35 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_employee.py:162 _remove_work_contact_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_cc1_hcm_5/models/hr_employee.py:7 _remove_work_contact_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_base/models/hr_employee.py:58 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_attendance_device/models/hr_employee.py:23 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_hr_account/models/hr_employee.py:19 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_employee.py:133 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_base/models/hr_employee.py:66 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_attendance_device/models/hr_employee.py:30 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_hr_account/models/hr_employee.py:24 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_employee.py:143 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_site/models/hr_employee.py:11 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_base/models/hr_employee.py:75 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning/models/hr.py:86 action_archive | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/models/hr_employee.py:35 _compute_first_contract_date | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_contract/models/hr_employee.py:17 _get_contracts | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract/models/hr_employee.py:8 generate_work_entries | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_employee_birthday/data/ir_cron.xml | Cron HR Employee: notify birthday managers (1 days) |
| cron | Thông tin | cc1_hr_leave_allocation/data/ir_cron_data.xml | Cron Time Off Allocation: Generate Leave Allocation for Contract (1 days) |
| cron | Thông tin | hrr4_documentary/data/cron.xml | Cron Birthday Reminder Next Week (1 days) |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"hrr4_hcm": ["/Users/macmini/Documents/Code/xboss-odoo/cc1/hrr4_hcm", "/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/hrr4_hcm"]}
- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_website_recruitment, hr_timesheet_payroll
