# Hồ sơ kỹ thuật: `hr.recruitment.request`

Mô tả: Recruitment Request  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Recruitment Request

## Số liệu

- Trường: 76 (Xboss 76, chuẩn bị sửa 0)
- Hàm: 40 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 2; cron 1; record rule 6
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 12, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_recruitment_request | Tùy chỉnh Xboss | define | models/recruitment_request.py:5 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/recruitment_request.py:13 |
| cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | extend | models/recruitment_request.py:5 |
| cc1_hr_site | Tùy chỉnh Xboss | extend | models/hr_recruitment_request.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Subject | `name` | Char | Tùy chỉnh Xboss | True | False | - | compute `_compute_name` (lưu) | - | xb_hr_recruitment_request:15 | cc1_hcm_recruitment |
| Requested Position | `job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_recruitment_request:20 | - |
| Job Title | `job_tmp` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:27 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self._default_department_id() | - | hr.department | xb_hr_recruitment_request:31 | - |
| Recruiter | `recruiter_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_recruiter` (lưu) | res.users | xb_hr_recruitment_request:38 | - |
| Requested By | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user | - | res.users | xb_hr_recruitment_request:44 | - |
| Hired Employees | `no_of_hired_employee` | Integer | Tùy chỉnh Xboss | True | - | - | compute `_count_dept_employees` | - | xb_hr_recruitment_request:51 | - |
| Expected Employees | `expected_employees` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_hr_recruitment_request:57 | - |
| Date Expected | `date_expected` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_hr_recruitment_request:65 | - |
| Job Description | `description` | Html | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_recruitment_request:72 | - |
| Job Requirements | `requirements` | Html | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_recruitment_request:77 | - |
| Reason | `reason` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:82 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | draft | - | `draft` = Draft; `refused` = Refused; `confirmed` = Waiting Approval; `accepted` = Approved; `recruiting` = In Recruitment; `done` = Done | xb_hr_recruitment_request:86 | - |
| Date Confirmed | `date_confirmed` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:101 | - |
| Date Approved | `date_accepted` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:102 | - |
| Date Refused | `date_refused` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:104 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_company` (lưu) | res.company | xb_hr_recruitment_request:105 | - |
| Applicants | `applicant_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.applicant | xb_hr_recruitment_request:111 | - |
| Recruited Employees | `employee_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_recruited_employees` (lưu) | hr.employee | xb_hr_recruitment_request:113 | - |
| # of Employees | `employees_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_count_recruited_employees` (lưu) | - | xb_hr_recruitment_request:116 | - |
| Recruited Employees Rate | `recruited_employees` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_recruited_employee_percentage` (lưu) | - | xb_hr_recruitment_request:118 | - |
| # of Applications | `applicants_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_count_applicants` (lưu) | - | xb_hr_recruitment_request:120 | - |
| Approved By | `approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_hr_recruitment_request:123 | - |
| Proposed Contract Type | `contract_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract.type | xb_hr_recruitment_request:126 | - |
| Recruitment Tags | `recruitment_tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.recruitment.tag | xb_hr_recruitment_request:130 | - |
| More than expected | `more_than_expected` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_more_than_expected` (lưu) | - | xb_hr_recruitment_request:131 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | cc1_hcm_recruitment:21 | - |
| Is Special | `is_special` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:22 | - |
| Is Internal Request | `is_internal_request` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:23 | - |
| Work Location | `work_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.location | cc1_hcm_recruitment:24 | - |
| Reason Reject | `reason_reject` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:26 | - |
| Report For | `report_for_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_hcm_recruitment:27 | - |
| Degree | `degree_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.recruitment.degree | cc1_hcm_recruitment:29 | - |
| Experience Years | `experience_years` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:30 | - |
| Experience Details | `experience_details` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:31 | - |
| Computer Exp | `computer_exp` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:32 | - |
| Skill | `skill_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.skill | cc1_hcm_recruitment:33 | - |
| Major | `major_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.major | cc1_hcm_recruitment:34 | - |
| Area | `area_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.area | cc1_hcm_recruitment:35 | - |
| Appearance Requirements | `appearance_requirements` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:36 | - |
| Certificate Requirements | `certificate_requirements` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:37 | - |
| Level | `level_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | cc1_hcm_recruitment:38 | - |
| Foreign | `foreign` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:41 | - |
| Other Benefit | `other_benefit` | Char | Tùy chỉnh Xboss | - | - | lambda self: self._default_other_benefit() | - | - | cc1_hcm_recruitment:43 | - |
| Working Schedule | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env['res.company']._company_default_get().resource_calendar_id.id | - | resource.calendar | cc1_hcm_recruitment:46 | - |
| Contract Duration | `contract_duration` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:50 | - |
| Replacement Reason | `replacement_reason` | Selection | Tùy chỉnh Xboss | - | - | - | - | `transfer` = Transfer; `resignation` = Resignation | cc1_hcm_recruitment:52 | - |
| Replace Recruitment | `replace_recruitment` | Selection | Tùy chỉnh Xboss | - | - | - | - | `BUDGET_TYPE` | cc1_hcm_recruitment:56 | - |
| Employee to Replace | `emp_replace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | cc1_hcm_recruitment:59 | - |
| Employees to Replace | `emp_replace_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | cc1_hcm_recruitment:64 | - |
| Employee Transfer Request | `emp_transfer_request` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:72 | - |
| Date End Replace | `date_end_replace` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:75 | - |
| Extra recruitment | `extra_recruitment` | Selection | Tùy chỉnh Xboss | - | - | - | - | `BUDGET_TYPE` | cc1_hcm_recruitment:76 | - |
| New recruitment | `new_recruitment` | Selection | Tùy chỉnh Xboss | - | - | - | - | `BUDGET_TYPE` | cc1_hcm_recruitment:79 | - |
| Min salary | `min_salary` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:83 | - |
| Mid salary | `mid_salary` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:84 | - |
| Max salary | `max_salary` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:85 | - |
| Min salary level | `min_salary_level` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:86 | - |
| Mid salary level | `mid_salary_level` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:87 | - |
| Max salary level | `max_salary_level` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:88 | - |
| Qualificate profile | `qualificate_profile` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:90 | - |
| Project type | `project_type` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:91 | - |
| Certificate | `certificate` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:92 | - |
| - | `after_department_access_right` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:93 | - |
| Internal Reclassify | `is_internal_reclassify` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_hcm_recruitment:95 | - |
| - | `is_sent_overdue_mail` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:97 | - |
| Job Description File | `job_description_file` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:99 | - |
| Job Description Filename | `job_description_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:102 | - |
| - | `log_workflow_trans_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_log_workflow_trans_ids` | log.workflow.trans | cc1_hcm_recruitment:104 | - |
| Notification Date | `notify_handler_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:106 | - |
| - | `department_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `department_id.type` | - | cc1_hcm_recruitment:109 | - |
| Request Department Domain | `request_department_domain` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_request_department_domain` | - | cc1_hcm_recruitment:110 | - |
| - | `count_applicant_ready_to_hire` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_applicant_ready_to_hire` | - | cc1_hcm_recruitment:112 | - |
| Staffing Plan Warning | `staffing_plan_warning` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_staffing_plan_warning` | - | cc1_hcm_recruitment_staffing_plan:8 | - |
| Staffing Plan Warning Message | `staffing_plan_warning_message` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_staffing_plan_warning` | - | cc1_hcm_recruitment_staffing_plan:9 | - |
| Construction Site | `is_site` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_site:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | cc1_hcm_recruitment |
| `applicants_count` | compute | ['applicant_ids'] | xb_hr_recruitment_request |
| `company_id` | compute | ['job_id', 'department_id'] | xb_hr_recruitment_request |
| `count_applicant_ready_to_hire` | compute | ['applicant_ids', 'applicant_ids.stage_id.is_ready_to_hire'] | cc1_hcm_recruitment |
| `date_expected` | field_default | fields.Date.today | xb_hr_recruitment_request |
| `department_id` | field_default | lambda self: self._default_department_id() | xb_hr_recruitment_request |
| `department_type` | related | department_id.type | - |
| `description` | onchange | ['job_id'] | xb_hr_recruitment_request _onchange_job_id |
| `employee_ids` | compute | ['applicant_ids', 'applicant_ids.emp_id', 'applicant_ids', 'applicant_ids.emp_id', 'applicant_ids.is_internal', 'applicant_ids.stage_id.hired_stage'] | cc1_hcm_recruitment |
| `employees_count` | compute | ['employee_ids'] | xb_hr_recruitment_request |
| `expected_employees` | field_default | 1 | xb_hr_recruitment_request |
| `is_internal_reclassify` | field_default | - | cc1_hcm_recruitment |
| `is_site` | action_context | True | cc1_hr_site action_site_recruitment_request |
| `is_special` | action_context | True | cc1_hcm_recruitment hr_recruitment_request_action_special |
| `log_workflow_trans_ids` | compute | - | cc1_hcm_recruitment |
| `more_than_expected` | compute | ['expected_employees', 'employees_count'] | xb_hr_recruitment_request |
| `name` | compute | ['department_id', 'job_id'] | cc1_hcm_recruitment |
| `no_of_hired_employee` | compute | ['job_id', 'department_id'] | xb_hr_recruitment_request |
| `other_benefit` | field_default | lambda self: self._default_other_benefit() | cc1_hcm_recruitment |
| `recruited_employees` | compute | ['employees_count', 'expected_employees'] | xb_hr_recruitment_request |
| `recruiter_id` | compute | ['job_id'] | xb_hr_recruitment_request |
| `replace_recruitment` | onchange | ['replacement_reason'] | cc1_hcm_recruitment onchange_replacement_reason |
| `request_department_domain` | compute | ['user_id', 'uid'] | cc1_hcm_recruitment |
| `requirements` | onchange | ['job_id'] | xb_hr_recruitment_request _onchange_job_id |
| `resource_calendar_id` | field_default | lambda self: self.env['res.company']._company_default_get().resource_calendar_id.id | cc1_hcm_recruitment |
| `staffing_plan_warning` | compute | ['job_id', 'department_id', 'level_id', 'date_expected', 'expected_employees'] | cc1_hcm_recruitment_staffing_plan |
| `staffing_plan_warning_message` | compute | ['job_id', 'department_id', 'level_id', 'date_expected', 'expected_employees'] | cc1_hcm_recruitment_staffing_plan |
| `state` | field_default | draft | xb_hr_recruitment_request |
| `user_id` | field_default | lambda self: self.env.user | xb_hr_recruitment_request |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_department_id` | department_id | - | xb_hr_recruitment_request/models/recruitment_request.py:207 |
| `_onchange_job_id` | job_id | description, requirements | xb_hr_recruitment_request/models/recruitment_request.py:215 |
| `onchange_replacement_reason` | replacement_reason | replace_recruitment | cc1_hcm_recruitment/models/recruitment_request.py:165 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | department_id, job_id | cc1_hcm_recruitment/models/recruitment_request.py:150 |
| `recruiter_id` | `_compute_recruiter` | Có | job_id | xb_hr_recruitment_request/models/recruitment_request.py:165 |
| `no_of_hired_employee` | `_count_dept_employees` | Không | job_id, department_id | xb_hr_recruitment_request/models/recruitment_request.py:187 |
| `company_id` | `_compute_company` | Có | job_id, department_id | xb_hr_recruitment_request/models/recruitment_request.py:155 |
| `employee_ids` | `_compute_recruited_employees` | Có | applicant_ids, applicant_ids.emp_id, applicant_ids, applicant_ids.emp_id, applicant_ids.is_internal, applicant_ids.stage_id.hired_stage | cc1_hcm_recruitment/models/recruitment_request.py:159 |
| `employees_count` | `_count_recruited_employees` | Có | employee_ids | xb_hr_recruitment_request/models/recruitment_request.py:223 |
| `recruited_employees` | `_compute_recruited_employee_percentage` | Có | employees_count, expected_employees | xb_hr_recruitment_request/models/recruitment_request.py:228 |
| `applicants_count` | `_count_applicants` | Có | applicant_ids | xb_hr_recruitment_request/models/recruitment_request.py:234 |
| `more_than_expected` | `_compute_more_than_expected` | Có | expected_employees, employees_count | xb_hr_recruitment_request/models/recruitment_request.py:179 |
| `log_workflow_trans_ids` | `_compute_log_workflow_trans_ids` | Không | - | cc1_hcm_recruitment/models/recruitment_request.py:206 |
| `request_department_domain` | `_compute_request_department_domain` | Không | user_id, uid | cc1_hcm_recruitment/models/recruitment_request.py:121 |
| `count_applicant_ready_to_hire` | `_compute_count_applicant_ready_to_hire` | Không | applicant_ids, applicant_ids.stage_id.is_ready_to_hire | cc1_hcm_recruitment/models/recruitment_request.py:115 |
| `staffing_plan_warning` | `_compute_staffing_plan_warning` | Không | job_id, department_id, level_id, date_expected, expected_employees | cc1_hcm_recruitment_staffing_plan/models/recruitment_request.py:12 |
| `staffing_plan_warning_message` | `_compute_staffing_plan_warning` | Không | job_id, department_id, level_id, date_expected, expected_employees | cc1_hcm_recruitment_staffing_plan/models/recruitment_request.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_existing_request` | job_id, level_id, department_id, state, create_date | An existing request for this job position already exists. | cc1_hcm_recruitment/models/recruitment_request.py:186 |
| `_check_grade_department` | department_id, level_id | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | cc1_hcm_recruitment/models/recruitment_request.py:172 |
| SQL `expected_employees_check` | CHECK(expected_employees > 0) | Expected Employees must be greater than 0 | xb_hr_recruitment_request/models/recruitment_request.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit to Manager | `action_confirm` | object | state not in ['draft'] | xb_hr_recruitment_request.group_user | - | xb_hr_recruitment_request |
| Approve | `action_accept` | object | state not in ['confirmed'] | hr_recruitment.group_hr_recruitment_manager | - | xb_hr_recruitment_request |
| Refuse | `action_refuse` | object | state not in ['confirmed','accepted'] | hr_recruitment.group_hr_recruitment_manager | - | xb_hr_recruitment_request |
| Set to Draft | `action_draft` | object | state not in ['confirmed','refused'] | - | - | xb_hr_recruitment_request |
| Start Recruitment | `action_start_recruit` | object | state not in ['accepted'] | hr_recruitment.group_hr_recruitment_user | - | xb_hr_recruitment_request |
| Set to Done | `action_done` | object | state not in ['recruiting'] | hr_recruitment.group_hr_recruitment_user,hr_recruitment.group_hr_recruitment_manager | - | xb_hr_recruitment_request |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_existing_request`
Decorator: `api.constrains('job_id', 'level_id', 'department_id', 'state', 'create_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:308 | Không | - | - | - | - | 1 | An existing request for this job position already exists | gọi _check_existing_domain_request |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:186 | Không | - | - | - | - | 1 | An existing request for this job position already exists. | - |

### `_compute_recruited_employees`
Decorator: `api.depends('applicant_ids', 'applicant_ids.emp_id', 'applicant_ids.is_internal', 'applicant_ids.stage_id.hired_stage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:170 | Không | - | employee_ids | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:159 | Không | - | employee_ids | - | - | - | - | - |

### `_default_department_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:10 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:137 | Có | 0/2 | - | - | - | 1 | - | - |

### `_check_existing_domain_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:299 | Không | - | - | - | - | - | - | - |

### `_check_grade_department`
Decorator: `api.constrains('department_id', 'level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:172 | Không | - | - | - | - | - | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | - |

### `_check_recruitment_request_overdue`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:238 | Không | - | - | - | - | - | - | ref cc1_hcm_recruitment.email_template_recruitment_remind_approve; send_mail |

### `_check_staffing_plan_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | models/recruitment_request.py:18 | Không | - | - | - | - | - | - | - |

### `_compute_company`
Decorator: `api.depends('job_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:155 | Không | - | company_id | - | - | - | - | - |

### `_compute_count_applicant_ready_to_hire`
Decorator: `api.depends('applicant_ids', 'applicant_ids.stage_id.is_ready_to_hire')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:115 | Không | - | count_applicant_ready_to_hire | - | - | - | - | - |

### `_compute_log_workflow_trans_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:206 | Không | - | log_workflow_trans_ids | - | - | - | - | - |

### `_compute_more_than_expected`
Decorator: `api.depends('expected_employees', 'employees_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:179 | Không | - | more_than_expected | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('department_id', 'job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:150 | Không | - | name | - | - | - | - | - |

### `_compute_recruited_employee_percentage`
Decorator: `api.depends('employees_count', 'expected_employees')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:228 | Không | - | recruited_employees | - | - | - | - | - |

### `_compute_recruiter`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:165 | Không | - | recruiter_id | - | - | - | - | - |

### `_compute_request_department_domain`
Decorator: `api.depends('user_id')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:121 | Không | - | request_department_domain | - | - | - | - | - |

### `_compute_staffing_plan_warning`
Decorator: `api.depends('job_id', 'department_id', 'level_id', 'date_expected', 'expected_employees')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | models/recruitment_request.py:12 | Không | - | staffing_plan_warning, staffing_plan_warning_message | - | - | - | - | - |

### `_count_applicants`
Decorator: `api.depends('applicant_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:234 | Không | - | applicants_count | - | - | - | - | - |

### `_count_dept_employees`
Decorator: `api.depends('job_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:187 | Không | - | no_of_hired_employee | - | - | - | - | - |

### `_count_recruited_employees`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:223 | Không | - | employees_count | - | - | - | - | - |

### `_default_other_benefit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:16 | Không | - | - | - | - | - | - | - |

### `_get_notify_handler_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:233 | Không | - | - | - | - | - | - | - |

### `_onchange_job_id`
Decorator: `api.onchange('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:215 | Không | - | description, requirements | - | - | - | - | - |

### `_prepare_new_job_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:245 | Không | - | - | - | - | - | - | - |

### `_staffing_plan_validation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | models/recruitment_request.py:26 | Không | - | - | - | - | - | You are not allowed to request exceed the staffing plan. | activity_schedule |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:140 | Có | 2/0 | - | - | - | - | - | ref xb_hr_recruitment_request.mt_recruitment_request_approved,xb_hr_recruitment_request.mt_recruitment_request_refused,xb_hr_recruitment_request.mt_recruitment_request_confirmed,xb_hr_recruitment_requ |

### `action_accept`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:256 | Không | - | job_id, state | tạo ? | - | - | Please select an existing job or contact your administrator for further help. | gọi _prepare_new_job_data,write |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:238 | Không | - | date_confirmed, state | - | - | - | - | gọi write |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:289 | Không | - | state | - | - | - | - | gọi write |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:294 | Không | - | state | - | - | - | - | gọi write |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:277 | Không | - | approver_id, date_refused, state | - | - | - | - | gọi write |

### `action_start_recruit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:284 | Không | - | state | - | - | - | - | gọi write |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | models/recruitment_request.py:42 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:271 | Có | 0/3 | company, hr_department_legal_name | - | - | - | - | - |

### `get_soft_skills_str`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:213 | Không | - | - | - | - | - | - | - |

### `get_website_detail_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:266 | Không | - | - | - | - | - | - | - |

### `get_workflow_signing_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:220 | Không | - | - | - | - | - | - | - |

### `onchange_department_id`
Decorator: `api.onchange('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/recruitment_request.py:207 | Không | - | domain | - | - | - | - | - |

### `onchange_replacement_reason`
Decorator: `api.onchange('replacement_reason')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:165 | Không | - | replace_recruitment | - | - | - | - | - |

### `open_website_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:263 | Không | - | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/recruitment_request.py:254 | Có | 0/2 | - | - | - | - | - | activity_schedule |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| recruitment_request_action | Recruitment Requests | tree,form,calendar,pivot,graph | [] | {'search_default_ftr_draft':1,'search_default_ftr_refused':1,'search_default_group_job_id':1} | xb_hr_recruitment_request |
| recruitment_request_to_approve_action | To Approve Recruitment Requests | tree,form,calendar,pivot,graph | [('state','=','confirmed')] | - | xb_hr_recruitment_request |
| recruitment_approved_request_action | Recruitment Requests | tree,form,calendar,pivot,graph | [('state','in',('accepted','recruiting'))] | - | xb_hr_recruitment_request |
| recruitment_done_request_action | Done Recruitment Requests | tree,form,calendar,pivot,graph | [('state','=','done')] | {'search_default_group_job_id':1} | xb_hr_recruitment_request |
| hr_recruitment_request_action_special | Recruitment Request (Special) | kanban,tree,form,calendar,pivot,graph | [('is_special','=', True)] | {'is_special': True,'default_is_special': True} | cc1_hcm_recruitment |
| action_site_recruitment_request | Job Postings | kanban,tree,form,calendar,pivot,graph | [('is_site', '=', True)] | {'default_is_site': True} | cc1_hr_site |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| to_recruitment_request_menu | Recruitment Requests | to_recruitment_request_root_menu | xb_hr_recruitment_request.group_user | xb_hr_recruitment_request |
| to_recruitment_request_to_approve_menu | Requests to Approve | to_recruitment_request_root_menu | xb_hr_recruitment_request.group_user | xb_hr_recruitment_request |
| to_recruitment_approved_requests_menu | Approved Requests | to_recruitment_request_root_menu | xb_hr_recruitment_request.group_user | xb_hr_recruitment_request |
| to_recruitment_done_requests_menu | Done Requests | to_recruitment_request_root_menu | xb_hr_recruitment_request.group_user | xb_hr_recruitment_request |
| recruitment_request_special | Recruitment Requests (Special) | xb_hr_recruitment_request.to_recruitment_request_root_menu | cc1_hcm_recruitment.group_recruitment_special_requester,hr_recruitment.group_hr_recruitment_user | cc1_hcm_recruitment |
| menu_site_recruitment_request | - | menu_site_recruitment | - | cc1_hr_site |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_print_yeu_cau_tuyen_dung | Yêu cầu tuyển dụng | controller | yeu_cau_tuyen_dung | - | cc1_hcm_recruitment |
| action_print_bang_mo_ta_cong_viec | Bảng mô tả công việc | controller | bang_mo_ta_cong_viec | - | cc1_hcm_recruitment |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_check_recruitment_request_overdue | Recruitment Request: Send Reminder Email for Approval | 12 hours | True | model._check_recruitment_request_overdue() | cc1_hcm_recruitment |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_recruitment_remind_approve | Yêu cầu tuyển dụng: Email nhắc nhở phê duyệt | [Phê duyệt] Yêu cầu Tuyển dụng {{ object.name }} | {{ ctx.get('user').email_formatted if ctx.get('user') else '' }} | - | cc1_hcm_recruitment |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| property_rule_recruitment_request_user | Personal Recruitment Request Rule | [('user_id','=',user.id)] | ['xb_hr_recruitment_request.group_user'] | - | xb_hr_recruitment_request |
| recruitment_request_rule_follower_user | Recruitment Request Follower Rule | [['message_partner_ids', 'in', [user.partner_id.id]]] | ['xb_hr_recruitment_request.group_user'] | {'read': '1', 'write': '1', 'create': '0', 'unlink': '0'} | xb_hr_recruitment_request |
| recruitment_request_rule_recruiter | Recruitment Request Recruiter Rule | [('recruiter_id', '=', user.id)] | ['hr_recruitment.group_hr_recruitment_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_hr_recruitment_request |
| property_rule_recruitment_request_approver | Recruitment Request Approver Rule | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_recruitment_request |
| hr_recruitment_request_comp_rule | Recruitment Request multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_recruitment_request |
| hr_recruitment_request_rule_site_candidate | Site candidate: published construction-site recruitment requests | [('is_site', '=', True), ('website_published', '=', True), ('state', '=', 'recruiting')] | ['group_site_candidate'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_site |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_recruitment_request.group_user` | RWCD | xb_hr_recruitment_request |
| `hr_recruitment.group_hr_recruitment_user` | R--- | xb_hr_recruitment_request |
| `hr_recruitment.group_hr_recruitment_manager` | R--- | xb_hr_recruitment_request |
| `group_site_candidate` | R--- | cc1_hr_site |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.group_hr_recruitment_manager` | Administrator | group_hr_recruitment_user, mail.group_mail_template_editor |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
| `cc1_hr_site.group_site_candidate` | Site candidate | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | cc1_hcm_recruitment/models/recruitment_request.py:137 _default_department_id | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_recruitment_request/models/recruitment_request.py:140 _track_subtype | Tham chiếu cứng: xb_hr_recruitment_request.mt_recruitment_request_approved, xb_hr_recruitment_request.mt_recruitment_request_refused, xb_hr_recruitment_request.mt_recruitment_request_confirmed, xb_hr_ |
| sudo | Trung bình | xb_hr_recruitment_request/models/recruitment_request.py:308 _check_existing_request | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/recruitment_request.py:186 _check_existing_request | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment/models/recruitment_request.py:238 _check_recruitment_request_overdue | Tham chiếu cứng: cc1_hcm_recruitment.email_template_recruitment_remind_approve |
| sensitive_button_no_group | Trung bình | xb_hr_recruitment_request/views/recruitment_request.xml recruitment_request_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:51 | Trường no_of_hired_employee không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:101 | Trường date_confirmed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:102 | Trường date_accepted không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:104 | Trường date_refused không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:123 | Trường approver_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/recruitment_request.py:131 | Trường more_than_expected không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:26 | Trường reason_reject không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:93 | Trường after_department_access_right không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:95 | Trường is_internal_reclassify không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:97 | Trường is_sent_overdue_mail không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:104 | Trường log_workflow_trans_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/recruitment_request.py:106 | Trường notify_handler_date không có trên view nào đã quét |
| cron | Thông tin | cc1_hcm_recruitment/data/ir_cron_data.xml | Cron Recruitment Request: Send Reminder Email for Approval (12 hours) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_website_recruitment
