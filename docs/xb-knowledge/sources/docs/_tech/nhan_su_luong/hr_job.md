# Hồ sơ kỹ thuật: `hr.job`

Mô tả: Job Position  
Loại: model  
Kế thừa: `mail.thread`, `mail.alias.mixin`  
Thuộc tính: _description=Job Position, _order=sequence, name asc

## Số liệu

- Trường: 65 (Xboss 30, chuẩn bị sửa 0)
- Hàm: 57 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 16 (Xboss 11); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr | Chuẩn Odoo | define | models/hr_job.py:8 |
| hr | Chuẩn Odoo | extend | populate/hr.py:40 |
| hr_job_category | Tùy chỉnh Xboss | extend | models/hr.py:11 |
| hr_recruitment | Chuẩn Odoo | extend | models/hr_job.py:9 |
| xb_hr_rank | Tùy chỉnh Xboss | extend | models/hr_job.py:5 |
| cc1_hr_job_description | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| hr_linkedin_recruitment | Tùy chỉnh Xboss | extend | models/hr_job.py:31 |
| hr_recruitment_survey | Chuẩn Odoo | extend | models/hr_job.py:6 |
| job_staffing_plan_manpower | Tùy chỉnh Xboss | extend | models/hr_jobs.py:4 |
| xb_hr_contract_salary | Tùy chỉnh Xboss | extend | models/hr_job.py:8 |
| xb_hr_recruitment_request | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_recruitment_survey | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_recruitment_approval | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| xb_hr_timesheet_payroll | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_job.py:4 |
| cc1_project_task_template | Tùy chỉnh Xboss | extend | models/hr_job.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr:15 | - |
| Job Position | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr:16 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | hr:17 | - |
| Total Forecasted Employees | `expected_employees` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_employees` (lưu) | - | hr:18 | - |
| Current Number of Employees | `no_of_employee` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_employees` (lưu) | - | hr:20 | - |
| Target | `no_of_recruitment` | Integer | Chuẩn Odoo | - | - | 1 | - | - | hr:22 | - |
| Hired Employees | `no_of_hired_employee` | Integer | Chuẩn Odoo | - | - | - | - | - | hr:24 | - |
| Employees | `employee_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.employee | hr:26 | - |
| Job Description | `description` | Html | Chuẩn Odoo | - | - | Perform assigned responsibilities, collaborate with team members, and adhere to company policies. Strong communication, problem-solving, and work ethic required. Adaptability, initiative, and willingn | - | - | hr:27 | - |
| Requirements | `requirements` | Text | Chuẩn Odoo | - | - | - | - | - | hr:29 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.department | hr:30 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | hr:31 | - |
| Employment Type | `contract_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.contract.type | hr:32 | - |
| Associated Tags | `category_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.category | hr_job_category:14 | - |
| Job Location | `address_id` | Many2one | Chuẩn Odoo | - | - | _default_address_id | - | res.partner | hr_recruitment:30 | - |
| Job Applications | `application_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.applicant | hr_recruitment:34 | - |
| Application Count | `application_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_application_count` | - | hr_recruitment:35 | - |
| All Application Count | `all_application_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_all_application_count` | - | hr_recruitment:36 | - |
| New Application | `new_application_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_new_application_count` | - | hr_recruitment:37 | - |
| Old Application | `old_application_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_old_application_count` | - | hr_recruitment:40 | - |
| Applicants Hired | `applicant_hired` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_applicant_hired` | - | hr_recruitment:42 | - |
| Department Manager | `manager_id` | Many2one | Chuẩn Odoo | - | True | - | related `department_id.manager_id` | hr.employee | hr_recruitment:43 | - |
| Recruiter | `user_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | hr_recruitment:46 | - |
| - | `allowed_user_ids` | Many2many | Chuẩn Odoo | - | True | - | compute `_compute_allowed_user_ids` | res.users | hr_recruitment:53 | - |
| Documents | `document_ids` | One2many | Chuẩn Odoo | - | True | - | compute `_compute_document_ids` | ir.attachment | hr_recruitment:54 | - |
| Document Count | `documents_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_document_ids` | - | hr_recruitment:55 | - |
| - | `alias_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:56 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:57 | - |
| - | `is_favorite` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_favorite` | - | hr_recruitment:58 | - |
| - | `favorite_user_ids` | Many2many | Chuẩn Odoo | - | - | _get_default_favorite_user_ids | - | res.users | hr_recruitment:59 | - |
| Interviewers | `interviewer_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.users | hr_recruitment:60 | - |
| - | `extended_interviewer_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_extended_interviewer_ids` (lưu) | res.users | hr_recruitment:66 | - |
| - | `activities_overdue` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_activities` | - | hr_recruitment:68 | - |
| - | `activities_today` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_activities` | - | hr_recruitment:69 | - |
| Applicant Properties | `applicant_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:71 | - |
| Required Ranks | `rank_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.job.rank.line | xb_hr_rank:8 | - |
| Minimum Ranks | `rank_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_rank_ids` (lưu) | hr.rank | xb_hr_rank:9 | - |
| Related Roles | `role_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_role_ids` | hr.role | xb_hr_rank:12 | - |
| Related Levels | `grade_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_grade_ids` | hr.employee.grade | xb_hr_rank:14 | - |
| Functions | `function_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.job.function | cc1_hr_job_description:7 | - |
| Function Count | `function_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_counts` | - | cc1_hr_job_description:12 | - |
| Responsibility Count | `responsibility_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_counts` | - | cc1_hr_job_description:16 | - |
| Duty Count | `duty_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_counts` | - | cc1_hr_job_description:20 | - |
| Update Key | `update_key` | Char | Tùy chỉnh Xboss | - | True | - | - | - | hr_linkedin_recruitment:35 | - |
| Access Token | `access_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | hr_linkedin_recruitment:36 | - |
| Likes Comments | `comments` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | hr_linkedin_recruitment:38 | - |
| Likes comment | `like_comment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | hr_linkedin_recruitment:40 | - |
| Likes Count | `post_likes` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | hr_linkedin_recruitment:42 | - |
| Comments Count | `post_commands` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | hr_linkedin_recruitment:44 | - |
| Interview Form | `survey_id` | Many2one | Chuẩn Odoo | - | - | - | - | survey.survey | hr_recruitment_survey:9 | - |
| Contract Template | `default_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_salary:11 | - |
| Recruitment Requests | `recuitment_request_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.recruitment.request | xb_hr_recruitment_request:7 | - |
| Recruitment Requests Count | `recuitment_requests_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_recuitment_requests_count` (lưu) | - | xb_hr_recruitment_request:12 | - |
| Required Skills | `skill_description_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_skill_description_ids` (lưu) | hr.skill.description | xb_hr_skill_framework:7 | - |
| Preferred Skills | `preferred_skill_description_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_preferred_skill_description_ids` (lưu) | hr.skill.description | xb_hr_skill_framework:11 | - |
| Assessment Form | `assessment_survey_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | survey.survey | xb_hr_recruitment_survey:7 | - |
| Extra Survey | `extra_survey_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | survey.survey | xb_hr_recruitment_survey:10 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | res.currency | xb_hr_payroll:7 | - |
| Basic Wage | `wage` | Monetary | Tùy chỉnh Xboss | True | - | 0.0 | - | - | xb_hr_payroll:9 | - |
| Monthly Advantages | `advantage_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.job.advantage | xb_hr_payroll:11 | - |
| Recruitment Requests | `recuitment_approval_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | approval.request | xb_hr_recruitment_approval:7 | - |
| Recruitment Requests Count | `recuitment_approvals_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_recuitment_approvals_count` (lưu) | - | xb_hr_recruitment_approval:10 | - |
| Timesheet Approval | `timesheet_approval` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_timesheet_approval` (lưu) | - | xb_hr_timesheet_approval:7 | - |
| Payroll Timesheet Enabled | `payroll_timesheet_enabled` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_timesheet_payroll:7 | - |
| Project Task Templates | `project_task_template_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.task | cc1_project_task_template:6 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hr |
| `activities_overdue` | compute | ['uid'] | hr_recruitment |
| `activities_today` | compute | ['uid'] | hr_recruitment |
| `address_id` | field_default | _default_address_id | hr_recruitment |
| `all_application_count` | compute | - | hr_recruitment |
| `allowed_user_ids` | compute | ['company_id'] | hr_recruitment |
| `applicant_hired` | compute | - | hr_recruitment |
| `application_count` | compute | - | hr_recruitment |
| `comments` | field_default | - | hr_linkedin_recruitment |
| `company_id` | field_default | lambda self: self.env.company | hr |
| `currency_id` | related | company_id.currency_id | - |
| `description` | field_default | Perform assigned responsibilities, collaborate with team members, and adhere to company policies. Strong communication, problem-solving, and work ethic required. Adaptability, initiative, and willingn | hr |
| `document_ids` | compute | - | hr_recruitment |
| `documents_count` | compute | - | hr_recruitment |
| `duty_count` | compute | ['function_ids', 'function_ids.responsibility_ids', 'function_ids.responsibility_ids.duty_ids'] | cc1_hr_job_description |
| `expected_employees` | compute | ['no_of_recruitment', 'employee_ids.job_id', 'employee_ids.active'] | hr |
| `extended_interviewer_ids` | compute | ['application_ids.interviewer_ids'] | hr_recruitment |
| `favorite_user_ids` | field_default | _get_default_favorite_user_ids | hr_recruitment |
| `favorite_user_ids` | create_override | - | hr_recruitment |
| `function_count` | compute | ['function_ids', 'function_ids.responsibility_ids', 'function_ids.responsibility_ids.duty_ids'] | cc1_hr_job_description |
| `grade_ids` | compute | ['rank_line_ids.grade_id'] | xb_hr_rank |
| `is_favorite` | compute | - | hr_recruitment |
| `job_id` | button_context | id | hr_recruitment %(action_hr_job_sources)d |
| `like_comment` | field_default | - | hr_linkedin_recruitment |
| `manager_id` | related | department_id.manager_id | - |
| `new_application_count` | compute | - | hr_recruitment |
| `no_of_employee` | compute | ['no_of_recruitment', 'employee_ids.job_id', 'employee_ids.active'] | hr |
| `no_of_recruitment` | field_default | 1 | hr |
| `old_application_count` | compute | ['application_count', 'new_application_count'] | hr_recruitment |
| `payroll_timesheet_enabled` | field_default | - | xb_hr_timesheet_payroll |
| `preferred_skill_description_ids` | compute | ['rank_ids.preferred_skill_description_ids'] | xb_hr_skill_framework |
| `rank_ids` | compute | ['rank_line_ids.rank_id'] | xb_hr_rank |
| `recuitment_approvals_count` | compute | ['recuitment_approval_ids'] | xb_hr_recruitment_approval |
| `recuitment_requests_count` | compute | ['recuitment_request_ids'] | xb_hr_recruitment_request |
| `responsibility_count` | compute | ['function_ids', 'function_ids.responsibility_ids', 'function_ids.responsibility_ids.duty_ids'] | cc1_hr_job_description |
| `role_ids` | compute | ['rank_line_ids.role_id'] | xb_hr_rank |
| `sequence` | field_default | 10 | hr |
| `skill_description_ids` | compute | ['rank_ids.skill_description_ids'] | xb_hr_skill_framework |
| `timesheet_approval` | compute | ['department_id'] | xb_hr_timesheet_approval |
| `user_id` | button_context | user_id | hr_recruitment %(action_hr_job_applications)d |
| `wage` | field_default | - | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `expected_employees` | `_compute_employees` | Có | no_of_recruitment, employee_ids.job_id, employee_ids.active | hr/models/hr_job.py:40 |
| `no_of_employee` | `_compute_employees` | Có | no_of_recruitment, employee_ids.job_id, employee_ids.active | hr/models/hr_job.py:40 |
| `application_count` | `_compute_application_count` | Không | - | hr_recruitment/models/hr_job.py:182 |
| `all_application_count` | `_compute_all_application_count` | Không | - | hr_recruitment/models/hr_job.py:170 |
| `new_application_count` | `_compute_new_application_count` | Không | - | hr_recruitment/models/hr_job.py:195 |
| `old_application_count` | `_compute_old_application_count` | Không | application_count, new_application_count | hr_recruitment/models/hr_job.py:239 |
| `applicant_hired` | `_compute_applicant_hired` | Không | - | hr_recruitment/models/hr_job.py:228 |
| `allowed_user_ids` | `_compute_allowed_user_ids` | Không | company_id | hr_recruitment/models/hr_job.py:117 |
| `document_ids` | `_compute_document_ids` | Không | - | hr_recruitment/models/hr_job.py:152 |
| `documents_count` | `_compute_document_ids` | Không | - | hr_recruitment/models/hr_job.py:152 |
| `is_favorite` | `_compute_is_favorite` | Không | - | hr_recruitment/models/hr_job.py:138 |
| `extended_interviewer_ids` | `_compute_extended_interviewer_ids` | Có | application_ids.interviewer_ids | hr_recruitment/models/hr_job.py:104 |
| `activities_overdue` | `_compute_activities` | Không | uid | hr_recruitment/models/hr_job.py:74 |
| `activities_today` | `_compute_activities` | Không | uid | hr_recruitment/models/hr_job.py:74 |
| `rank_ids` | `_compute_rank_ids` | Có | rank_line_ids.rank_id | xb_hr_rank/models/hr_job.py:18 |
| `role_ids` | `_compute_role_ids` | Không | rank_line_ids.role_id | xb_hr_rank/models/hr_job.py:23 |
| `grade_ids` | `_compute_grade_ids` | Không | rank_line_ids.grade_id | xb_hr_rank/models/hr_job.py:28 |
| `function_count` | `_compute_counts` | Không | function_ids, function_ids.responsibility_ids, function_ids.responsibility_ids.duty_ids | cc1_hr_job_description/models/hr_job.py:30 |
| `responsibility_count` | `_compute_counts` | Không | function_ids, function_ids.responsibility_ids, function_ids.responsibility_ids.duty_ids | cc1_hr_job_description/models/hr_job.py:30 |
| `duty_count` | `_compute_counts` | Không | function_ids, function_ids.responsibility_ids, function_ids.responsibility_ids.duty_ids | cc1_hr_job_description/models/hr_job.py:30 |
| `recuitment_requests_count` | `_compute_recuitment_requests_count` | Có | recuitment_request_ids | xb_hr_recruitment_request/models/hr_job.py:19 |
| `skill_description_ids` | `_compute_skill_description_ids` | Có | rank_ids.skill_description_ids | xb_hr_skill_framework/models/hr_job.py:17 |
| `preferred_skill_description_ids` | `_compute_preferred_skill_description_ids` | Có | rank_ids.preferred_skill_description_ids | xb_hr_skill_framework/models/hr_job.py:22 |
| `recuitment_approvals_count` | `_compute_recuitment_approvals_count` | Có | recuitment_approval_ids | xb_hr_recruitment_approval/models/hr_job.py:13 |
| `timesheet_approval` | `_compute_timesheet_approval` | Có | department_id | xb_hr_timesheet_approval/models/hr_job.py:17 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_rank_ids` | rank_ids | You should select only one rank for the same role. A rank that requires less skills is preferred. | xb_hr_rank/models/hr_job.py:33 |
| SQL `name_company_uniq` | unique(name, company_id, department_id) | The name of the job position must be unique per department in company! | hr/models/hr_job.py:8 |
| SQL `no_of_recruitment_positive` | CHECK(no_of_recruitment >= 0) | The expected number of new employees must be positive. | hr/models/hr_job.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(action_hr_job_applications)d` | action | - | - | - | hr_recruitment |
| Create | `close_dialog` | object | - | - | - | hr_recruitment |
| - | `%(action_hr_job_applications)d` | action | - | - | - | hr_recruitment |
| - | `action_open_attachments` | object | documents_count == 0 | - | - | hr_recruitment |
| - | `%(action_hr_job_sources)d` | action | - | - | - | hr_recruitment |
| - | `action_view_functions` | object | - | - | - | cc1_hr_job_description |
| - | `action_view_functions` | object | - | - | - | cc1_hr_job_description |
| - | `action_view_functions` | object | - | - | - | cc1_hr_job_description |
| Like/Comments | `likes_comments` | object | not comments | base.group_user | - | hr_linkedin_recruitment |
| Share on LinkedIn | `share_linkedin` | object | update_key | base.group_user | - | hr_linkedin_recruitment |
| Likes | `user_response_like` | object | not like_comment | - | - | hr_linkedin_recruitment |
| Comments | `user_response_commends` | object | not like_comment | - | - | hr_linkedin_recruitment |
| View Posts | `view_shared_post` | object | not like_comment | - | - | hr_linkedin_recruitment |
| Test Extra Survey | `action_test_survey` | object | - | - | - | xb_hr_recruitment_survey |
| Apply to contracts | `update_contract_advantages` | object | not advantage_ids | xb_hr_payroll.group_hr_payroll_user | All the advantages of the related contracts that are not specified in this job position will be lost. Are you sure to proceed? | xb_hr_payroll |
| - | `%(action_view_recruitment_approval_from_job)d` | action | - | - | - | xb_hr_recruitment_approval |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_job.py:48 | Có | 0/0 | - | tạo ? | - | - | - | - |
| 2 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:257 | Có | 1/4 | favorite_user_ids | tạo ?; tạo hr.recruitment.source | - | 1 | - | ref utm.utm_source_linkedin |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_job.py:60 | Có | 1/0 | - | - | - | - | - | - |
| 2 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:271 | Có | 2/4 | - | - | - | 1 | - | - |

### `_address_id_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:22 | Không | - | - | - | - | 2 | - | - |

### `_alias_get_creation_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:243 | Có | 0/3 | alias_defaults, alias_model_id, company_id, department_id, job_id, user_id | - | - | - | - | - |

### `_check_rank_ids`
Decorator: `api.constrains('rank_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_job.py:33 | Không | - | - | - | - | - | You should select only one rank for the same role. A rank that requires less skills is preferred. | - |

### `_compute_activities`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:74 | Không | - | activities_overdue, activities_today | - | 1 | - | - | - |

### `_compute_all_application_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:170 | Không | - | all_application_count | - | - | - | - | - |

### `_compute_allowed_user_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:117 | Không | - | allowed_user_ids | - | - | - | - | - |

### `_compute_applicant_hired`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:228 | Không | - | applicant_hired | - | - | - | - | - |

### `_compute_application_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:182 | Không | - | application_count | - | - | - | - | - |

### `_compute_counts`
Decorator: `api.depends('function_ids', 'function_ids.responsibility_ids', 'function_ids.responsibility_ids.duty_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_job_description | Tùy chỉnh Xboss | models/hr_job.py:30 | Không | - | duty_count, function_count, responsibility_count | - | - | - | - | - |

### `_compute_document_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:152 | Không | - | document_ids, documents_count, app_to_job[attachment.res_id], attachment.res_id | - | - | - | - | - |

### `_compute_employees`
Decorator: `api.depends('no_of_recruitment', 'employee_ids.job_id', 'employee_ids.active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_job.py:40 | Không | - | expected_employees, no_of_employee | - | - | - | - | - |

### `_compute_expected_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/hr_jobs.py:7 | Không | - | - | - | - | - | - | - |

### `_compute_extended_interviewer_ids`
Decorator: `api.depends('application_ids.interviewer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:104 | Không | - | extended_interviewer_ids | - | - | - | - | - |

### `_compute_grade_ids`
Decorator: `api.depends('rank_line_ids.grade_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_job.py:28 | Không | - | grade_ids | - | - | - | - | - |

### `_compute_is_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:138 | Không | - | is_favorite | - | - | - | - | - |

### `_compute_new_application_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:195 | Không | - | new_application_count | - | 1 | - | - | - |

### `_compute_old_application_count`
Decorator: `api.depends('application_count', 'new_application_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:239 | Không | - | old_application_count | - | - | - | - | - |

### `_compute_preferred_skill_description_ids`
Decorator: `api.depends('rank_ids.preferred_skill_description_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_job.py:22 | Không | - | preferred_skill_description_ids | - | - | - | - | - |

### `_compute_rank_ids`
Decorator: `api.depends('rank_line_ids.rank_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_job.py:18 | Không | - | rank_ids | - | - | - | - | - |

### `_compute_recuitment_approvals_count`
Decorator: `api.depends('recuitment_approval_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/hr_job.py:13 | Không | - | recuitment_approvals_count | - | - | - | - | - |

### `_compute_recuitment_requests_count`
Decorator: `api.depends('recuitment_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/hr_job.py:19 | Không | - | recuitment_requests_count | - | - | - | - | - |

### `_compute_role_ids`
Decorator: `api.depends('rank_line_ids.role_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_job.py:23 | Không | - | role_ids | - | - | - | - | - |

### `_compute_skill_description_ids`
Decorator: `api.depends('rank_ids.skill_description_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_job.py:17 | Không | - | skill_description_ids | - | - | - | - | - |

### `_compute_timesheet_approval`
Decorator: `api.depends('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/hr_job.py:17 | Không | - | timesheet_approval | - | - | - | - | - |

### `_creation_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:291 | Không | - | - | - | - | - | - | ref hr_recruitment.mt_job_new |

### `_default_address_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:15 | Không | - | - | - | - | - | - | - |

### `_get_attachments_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:294 | Không | - | - | - | - | - | - | - |

### `_get_default_favorite_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:27 | Không | - | - | - | - | - | - | - |

### `_get_first_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:188 | Không | - | - | - | - | - | - | - |

### `_get_linkedin_post_redirect_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:47 | Không | - | - | - | - | - | - | - |

### `_inverse_is_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:142 | Không | - | favorite_user_ids | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:46 | Không | - | - | - | - | - | - | - |

### `_suggest_no_of_recruitment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/hr_job.py:17 | Không | - | no_of_recruitment | - | - | - | - | - |

### `action_new_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_survey | Tùy chỉnh Xboss | models/hr_job.py:19 | Không | - | assessment_survey_id | tạo survey.survey | - | - | - | gọi write |

### `action_new_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_survey | Chuẩn Odoo | models/hr_job.py:18 | Không | - | survey_id | tạo survey.survey | - | - | - | gọi write |

### `action_open_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:318 | Không | - | - | - | - | - | - | - |

### `action_open_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:300 | Không | - | - | - | - | - | - | ref hr_recruitment.ir_attachment_view_search_inherit_hr_recruitment,hr_recruitment.ir_attachment_hr_recruitment_list_view; mở ir.attachment; gọi _get_attachments_domain |

### `action_open_late_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:325 | Không | - | - | - | - | - | - | gọi action_open_activities |

### `action_open_today_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:335 | Không | - | - | - | - | - | - | gọi action_open_activities |

### `action_test_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_survey | Tùy chỉnh Xboss | models/hr_job.py:14 | Không | - | - | - | - | - | - | - |

### `action_test_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_survey | Chuẩn Odoo | models/hr_job.py:13 | Không | - | - | - | - | - | - | - |

### `action_view_functions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_job_description | Tùy chỉnh Xboss | models/hr_job.py:37 | Không | - | - | - | - | - | - | mở hr.job.function |

### `close_dialog`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:344 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_job.py:53 | Có | 3/0 | - | - | - | - | - | - |

### `edit_dialog`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_job.py:347 | Không | - | - | - | - | - | - | ref hr.view_hr_job_form; mở hr.job |

### `get_urn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:88 | Không | - | oauth2_access_token | - | - | - | - | - |

### `likes_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:101 | Không | - | like_comment, post_commands, post_likes | tạo linkedin.comments | - | - | - | - |

### `set_recruit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/hr_job.py:33 | Có | 0/4 | - | - | - | 1 | - | gọi suggest_no_of_recruitment |

### `share_linkedin`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:52 | Không | - | comments | - | - | - | LinkedIn Access Credentials are empty.! Please fill up in Auth Provider form. | ref hr_linkedin_recruitment.provider_linkedin; mở ir.actions.act_url; gọi _get_linkedin_post_redirect_uri |

### `share_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:79 | Không | - | oauth2_access_token | - | - | - | - | - |

### `suggest_no_of_recruitment`
Decorator: `api.depends('recuitment_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_request | Tùy chỉnh Xboss | models/hr_job.py:24 | Không | - | no_of_recruitment | - | - | - | - | - |

### `update_contract_advantages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_job.py:13 | Không | - | amount, job_advantage_id | tạo hr.contract.advantage | - | - | - | - |

### `user_response_commends`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:135 | Không | - | - | - | - | - | - | mở linkedin.comments |

### `user_response_like`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:97 | Không | - | - | - | - | - | - | - |

### `view_shared_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_linkedin_recruitment | Tùy chỉnh Xboss | models/hr_job.py:146 | Không | - | - | - | - | - | - | mở ir.actions.act_url |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_job | Job Positions | tree,form | - | {"search_default_Current":1} | hr |
| create_job_simple | Create a Job Position | form | - | {'dialog_size' : 'medium'} | hr_recruitment |
| action_hr_job_config | Job Positions | tree,kanban,form | - | {'search_default_in_recruitment': 1} | hr_recruitment |
| action_hr_job | Job Positions | kanban,tree,form | - | {} | hr_recruitment |
| action_hr_job_interviewer | Job Positions | kanban,form | [             '\|',                 ('interviewer_ids', 'in', uid),                 ('extended_interviewer_ids', 'in', uid),         ] | {'create': False} | hr_recruitment |
| action_hr_job_dashboard | Job Positions Dashboard | kanban,form | - | - | xb_hr_skill_framework |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_view_hr_job | - | menu_config_recruitment | - | hr |
| menu_hr_job_position | By Job Positions | menu_crm_case_categ0_act_job | hr_recruitment.group_hr_recruitment_user | hr_recruitment |
| menu_hr_job_position_interviewer | By Job Positions | menu_crm_case_categ0_act_job | hr_recruitment.group_hr_recruitment_interviewer | hr_recruitment |
| menu_orgchart_job | Job Position | menu_orgchart_root | hr.group_hr_user | organization_chart |
| menu_hr_job | Job Positions | menu_configuration | - | xb_hr_skill_framework |
| menu_hr_job_dashboard | Job Positions | menu_dashboard | hr.group_hr_user | xb_hr_skill_framework |
| menu_hr_job_position | Job Positions | - | - | xb_hr_payroll |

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
| hr_job_comp_rule | Job multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr |
| hr_job_user_rule | User: All Applicants | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_user'] | - | hr_recruitment |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_hr_user` | RWCD | hr |
| `base.group_user` | R--- | xb_hr_base |
| `group_hr_recruitment_interviewer` | R--- | hr_recruitment |
| `xb_hr_recruitment_request.group_user` | R--- | xb_hr_recruitment_request |
| `hr_recruitment.group_hr_recruitment_manager` | RWC- | xb_hr_recruitment_request |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_interviewer` | Interviewer | base.group_user |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.group_hr_recruitment_manager` | Administrator | group_hr_recruitment_user, mail.group_mail_template_editor |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `hr_recruitment_survey.hr_recruitment.group_hr_recruitment_interviewer` | - | survey.group_survey_user |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | hr_linkedin_recruitment/models/hr_job.py:52 share_linkedin | Tham chiếu cứng: hr_linkedin_recruitment.provider_linkedin |
| sudo | Trung bình | xb_hr_recruitment_request/models/hr_job.py:33 set_recruit | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | hr_linkedin_recruitment/views/hr_job_linkedin_likes_comments_views.xml view_hr_job_form | Nút View Posts (view_shared_post) không giới hạn nhóm trên view |
| todo_debug | Thấp | hr_linkedin_recruitment/models/hr_job.py:47 _get_linkedin_post_redirect_uri | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_rank/models/hr_job.py:12 | Trường role_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_rank/models/hr_job.py:14 | Trường grade_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/hr_job.py:7 | Trường recuitment_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_request/models/hr_job.py:12 | Trường recuitment_requests_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_approval/models/hr_job.py:7 | Trường recuitment_approval_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_task_template/models/hr_job.py:6 | Trường project_task_template_ids không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: xb_web_list_rowspan
