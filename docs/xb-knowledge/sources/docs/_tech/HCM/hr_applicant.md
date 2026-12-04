# Hồ sơ kỹ thuật: `hr.applicant`

Mô tả: Applicant  
Loại: model  
Kế thừa: `mail.thread.cc`, `mail.thread.main.attachment`, `mail.thread.blacklist`, `mail.thread.phone`, `mail.activity.mixin`, `utm.mixin`, `extract.mixin`  
Thuộc tính: _description=Applicant, _order=priority desc, id desc

## Số liệu

- Trường: 180 (Xboss 119, chuẩn bị sửa 5)
- Hàm: 166 (ghi đè hàm chuẩn 11, ghi đè không gọi super 3)
- Nút: 29 (Xboss 21); báo cáo 7; cron 2; record rule 10
- Phát hiện: {'Cao': 5, 'Trung bình': 41, 'Thấp': 30, 'Thông tin': 20}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_recruitment | Chuẩn Odoo | define | models/hr_applicant.py:22 |
| hr_recruitment_skills | Chuẩn Odoo | extend | models/hr_applicant.py:7 |
| hr_recruitment_survey | Chuẩn Odoo | extend | models/hr_applicant.py:8 |
| xb_hr_contract_salary | Tùy chỉnh Xboss | extend | models/hr_applicant.py:7 |
| xb_hr_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant.py:4 |
| xb_hr_recruitment_request | Tùy chỉnh Xboss | extend | models/hr_applicant.py:4 |
| xb_hr_recruitment_sankey | Tùy chỉnh Xboss | extend | models/hr_applicant.py:5 |
| xb_hr_recruitment_extract | Tùy chỉnh Xboss | extend | models/hr_applicant.py:20 |
| xb_hr_recruitment_miner | Tùy chỉnh Xboss | extend | models/hr_applicant.py:7 |
| xb_hr_recruitment_skills_resume | Tùy chỉnh Xboss | extend | models/hr_applicant.py:4 |
| xb_hr_recruitment_survey | Tùy chỉnh Xboss | extend | models/hr_applicant.py:5 |
| xb_hr_recruitment_approval | Tùy chỉnh Xboss | extend | models/hr_applicant.py:4 |
| xb_hr_payroll_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant.py:4 |
| cc1_hr_payroll_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant.py:5 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant.py:135 |
| cc1_hcm_recruitment_form | Tùy chỉnh Xboss | extend | models/hr_applicant.py:3 |
| cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | extend | models/hr_applicant.py:6 |
| cc1_hr_recruitment_extract | Tùy chỉnh Xboss | extend | models/hr_applicant.py:5 |
| cc1_hr_site | Tùy chỉnh Xboss | extend | models/hr_applicant.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Subject / Application | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr_recruitment:35 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_recruitment:36 | - |
| Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:37 | - |
| Email | `email_from` | Char | Chuẩn Odoo | - | - | - | compute `_compute_partner_phone_email` (lưu) | - | hr_recruitment:38 | - |
| - | `email_normalized` | Char | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:40 | - |
| Probability | `probability` | Float | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:41 | - |
| Contact | `partner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | hr_recruitment:42 | - |
| Stage | `stage_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_stage` (lưu) | hr.recruitment.stage | hr_recruitment:44 | - |
| Last Stage | `last_stage_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.recruitment.stage | hr_recruitment:49 | - |
| Tags | `categ_ids` | Many2many | Chuẩn Odoo | - | - | - | - | hr.applicant.category | hr_recruitment:51 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_company` (lưu) | res.company | hr_recruitment:52 | - |
| Recruiter | `user_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_user` (lưu) | res.users | hr_recruitment:53 | - |
| Hire Date | `date_closed` | Datetime | Chuẩn Odoo | - | False | - | compute `_compute_date_closed` (lưu) | - | hr_recruitment:56 | - |
| Assigned | `date_open` | Datetime | Chuẩn Odoo | - | True | - | - | - | hr_recruitment:57 | - |
| Last Stage Update | `date_last_stage_update` | Datetime | Chuẩn Odoo | - | - | fields.Datetime.now | - | - | hr_recruitment:58 | - |
| Evaluation | `priority` | Selection | Chuẩn bị ghi đè | - | - | 0 | - | `AVAILABLE_PRIORITIES` | hr_recruitment:59 | cc1_hcm_recruitment |
| Applied Job | `job_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_job_id` (lưu) | hr.job | hr_recruitment:60 | cc1_hcm_recruitment |
| Proposed Salary Extra | `salary_proposed_extra` | Char | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:61 | - |
| Expected Salary Extra | `salary_expected_extra` | Char | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:62 | - |
| Proposed Salary | `salary_proposed` | Float | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:63 | - |
| Expected Salary | `salary_expected` | Float | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:64 | - |
| Availability | `availability` | Date | Chuẩn bị ghi đè | - | False | - | compute `_compute_availability` (lưu) | - | hr_recruitment:65 | cc1_hcm_recruitment |
| Applicant's Name | `partner_name` | Char | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:66 | - |
| Phone | `partner_phone` | Char | Chuẩn Odoo | - | False | - | compute `_compute_partner_phone_email` (lưu) | - | hr_recruitment:67 | - |
| Sanitized Phone Number | `partner_phone_sanitized` | Char | Chuẩn Odoo | - | - | - | compute `_compute_partner_phone_sanitized` (lưu) | - | hr_recruitment:69 | - |
| Mobile | `partner_mobile` | Char | Chuẩn Odoo | - | False | - | compute `_compute_partner_phone_email` (lưu) | - | hr_recruitment:70 | - |
| Sanitized Mobile Number | `partner_mobile_sanitized` | Char | Chuẩn Odoo | - | - | - | compute `_compute_partner_mobile_sanitized` (lưu) | - | hr_recruitment:72 | - |
| Degree | `type_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.recruitment.degree | hr_recruitment:73 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_department` (lưu) | hr.department | hr_recruitment:74 | - |
| Days to Open | `day_open` | Float | Chuẩn Odoo | - | - | - | compute `_compute_day` | - | hr_recruitment:77 | - |
| Days to Close | `day_close` | Float | Chuẩn Odoo | - | - | - | compute `_compute_day` | - | hr_recruitment:78 | - |
| Delay to Close | `delay_close` | Float | Chuẩn Odoo | - | True | - | compute `_compute_delay` (lưu) | - | hr_recruitment:79 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | hr_recruitment:80 | - |
| Employee | `emp_id` | Many2one | Chuẩn bị ghi đè | - | - | lambda self: self._default_emp_id() | - | hr.employee | hr_recruitment:81 | xb_hr_recruitment |
| Employee Active | `emp_is_active` | Boolean | Chuẩn Odoo | - | - | - | related `emp_id.active` | - | hr_recruitment:82 | - |
| User Email | `user_email` | Char | Chuẩn Odoo | - | True | - | related `user_id.email` | - | hr_recruitment:83 | - |
| Number of Attachments | `attachment_number` | Integer | Chuẩn Odoo | - | - | - | compute `_get_attachment_number` | - | hr_recruitment:84 | - |
| Employee Name | `employee_name` | Char | Chuẩn Odoo | - | False | - | related `emp_id.name` | - | hr_recruitment:85 | - |
| Attachments | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.attachment | hr_recruitment:86 | - |
| Kanban State | `kanban_state` | Selection | Chuẩn Odoo | True | - | normal | - | `normal` = Grey; `done` = Green; `blocked` = Red | hr_recruitment:87 | - |
| Kanban Blocked | `legend_blocked` | Char | Chuẩn Odoo | - | - | - | related `stage_id.legend_blocked` | - | hr_recruitment:92 | - |
| Kanban Valid | `legend_done` | Char | Chuẩn Odoo | - | - | - | related `stage_id.legend_done` | - | hr_recruitment:93 | - |
| Kanban Ongoing | `legend_normal` | Char | Chuẩn Odoo | - | - | - | related `stage_id.legend_normal` | - | hr_recruitment:94 | - |
| - | `application_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_application_count` | - | hr_recruitment:95 | - |
| Refuse Reason | `refuse_reason_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.applicant.refuse.reason | hr_recruitment:96 | - |
| Meetings | `meeting_ids` | One2many | Chuẩn Odoo | - | - | - | - | calendar.event | hr_recruitment:97 | - |
| - | `meeting_display_text` | Char | Chuẩn Odoo | - | - | - | compute `_compute_meeting_display` | - | hr_recruitment:98 | - |
| - | `meeting_display_date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_meeting_display` | - | hr_recruitment:99 | - |
| - | `campaign_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:101 | - |
| - | `medium_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:102 | - |
| - | `source_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:103 | - |
| Interviewers | `interviewer_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.users | hr_recruitment:104 | - |
| LinkedIn Profile | `linkedin_profile` | Char | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:107 | - |
| - | `application_status` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_application_status` | `ongoing` = Ongoing; `hired` = Hired; `refused` = Refused; `archived` = Archived | hr_recruitment:108 | - |
| Properties | `applicant_properties` | Properties | Chuẩn bị ghi đè | - | - | - | - | - | hr_recruitment:114 | cc1_hcm_recruitment |
| Skills | `applicant_skill_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.applicant.skill | hr_recruitment_skills:10 | - |
| - | `skill_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_skill_ids` (lưu) | hr.skill | hr_recruitment_skills:11 | - |
| - | `is_interviewer` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_interviewer` | - | hr_recruitment_skills:12 | - |
| Survey | `survey_id` | Many2one | Chuẩn Odoo | - | True | - | related `job_id.survey_id` | survey.survey | hr_recruitment_survey:11 | - |
| Responses | `response_ids` | One2many | Chuẩn Odoo | - | - | - | - | survey.user_input | hr_recruitment_survey:12 | - |
| - | `salary_offer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract.salary.offer | xb_hr_contract_salary:10 | - |
| - | `salary_offers_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_salary_offers_count` | - | xb_hr_contract_salary:11 | - |
| Proposed Contracts | `proposed_contracts` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_contract_salary:12 | - |
| Proposed Contracts Count | `proposed_contracts_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_proposed_contracts_count` | - | xb_hr_contract_salary:13 | - |
| Experience | `experience` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:16 | - |
| Nationality (Country) | `country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country | xb_hr_recruitment:17 | - |
| Gender | `gender` | Selection | Tùy chỉnh Xboss | - | - | - | - | `male` = Male; `female` = Female; `other` = Other | xb_hr_recruitment:18 | - |
| Marital Status | `marital` | Selection | Tùy chỉnh Xboss | - | - | - | - | `single` = Single; `married` = Married; `widower` = Widower; `divorced` = Divorced | xb_hr_recruitment:23 | - |
| Birth Date | `birth_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:29 | - |
| Contract | `contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract | xb_hr_recruitment:31 | - |
| Probation contract type | `contract_type_probation_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contract.type | xb_hr_recruitment:34 | - |
| Probation Rate | `probation_rate` | Integer | Tùy chỉnh Xboss | - | - | lambda self: self._get_default_probation_rate() | - | - | xb_hr_recruitment:36 | - |
| Manager | `manager_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_manager_id` (lưu) | hr.employee | xb_hr_recruitment:41 | cc1_hcm_recruitment |
| Working Schedule | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env['res.company']._company_default_get().resource_calendar_id.id | - | resource.calendar | xb_hr_recruitment:43 | - |
| Work Location | `work_location_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_work_location_id` (lưu) | hr.work.location | xb_hr_recruitment:48 | cc1_hcm_recruitment |
| Ethnic | `ethnic_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.ethnic | xb_hr_recruitment:49 | - |
| Religion | `religion_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.religion | xb_hr_recruitment:51 | - |
| Place of Birth | `place_of_birth` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:53 | - |
| Identification No. | `identification_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:54 | - |
| Identification Date | `identification_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:55 | - |
| Identification Expiration Date | `identification_expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:56 | - |
| Identification Place | `identification_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:57 | - |
| Number of Children | `children` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment:59 | - |
| Recruitment Request | `request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.recruitment.request | xb_hr_recruitment_request:7 | - |
| - | `application_status_store` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_application_status_store` (lưu) | `ongoing` = Ongoing; `hired` = Hired; `refused` = Refused; `archived` = Archived | xb_hr_recruitment_sankey:9 | - |
| - | `address` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_extract:24 | - |
| Resumé lines | `resume_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.resume.line | xb_hr_recruitment_skills_resume:7 | - |
| Assessment Template | `assessment_survey_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `job_id.assessment_survey_id` | survey.survey | xb_hr_recruitment_survey:8 | - |
| Assessment Responses | `assessment_response_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | survey.user_input | xb_hr_recruitment_survey:9 | - |
| Recruitment Request | `approval_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_approval_id` (lưu) | approval.request | xb_hr_recruitment_approval:8 | - |
| Monthly Advantages | `advantage_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.advantage | xb_hr_payroll_recruitment:7 | - |
| Currency | `company_currency` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_currency` | res.currency | xb_hr_payroll_recruitment:9 | - |
| Total Advantages | `total_advantage` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_advantage` (lưu) | - | cc1_hr_payroll_recruitment:8 | - |
| Total Income | `total_income` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_income` (lưu) | - | cc1_hr_payroll_recruitment:11 | - |
| Is Internal | `is_internal` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:160 | - |
| Is Internal Manager Process | `is_internal_manager_process` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:161 | - |
| Level | `level_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_level_id` (lưu) | hr.employee.grade | cc1_hcm_recruitment:164 | - |
| Status for change | `status_change` | Selection | Tùy chỉnh Xboss | - | - | - | - | `[('promotion', _('Promotion')), ('transfer', _('Transfer')), ('salary_adjustment', _('Salary Adjustment'))]` | cc1_hcm_recruitment:170 | - |
| Major | `major_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.major | cc1_hcm_recruitment:177 | - |
| Interview Round 1 | `interview_round_1` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:180 | - |
| Interview Round 2 | `interview_round_2` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:181 | - |
| Interview Round 3 | `interview_round_3` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:182 | - |
| Interview Online | `is_interview_online` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:183 | - |
| Online interview link 1 | `online_interview_link_1` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:184 | - |
| Online interview link 2 | `online_interview_link_2` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:185 | - |
| Date receive job | `date_receive_job` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_receive_job` (lưu) | - | cc1_hcm_recruitment:186 | - |
| Reason propose salary again | `reason_propose_salary_again` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:187 | - |
| Recommender | `recommender` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:189 | - |
| - | `access_token` | Char | Tùy chỉnh Xboss | True | - | lambda x: str(uuid.uuid4()) | - | - | cc1_hcm_recruitment:191 | - |
| Link Form Applicant | `link_qr_code_applicant` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_link_qr_code_applicant` | - | cc1_hcm_recruitment:194 | - |
| Acceptable Expected Salary | `salary_acceptable_expected` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:197 | - |
| Contract type | `contract_type_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_contract_type_id` (lưu) | hr.contract.type | cc1_hcm_recruitment:199 | - |
| Skills Computer | `skill_computer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.skill | cc1_hcm_recruitment:202 | - |
| Skills Language | `skill_language_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.skill | cc1_hcm_recruitment:205 | - |
| Resume Experience lines | `resume_line_experience_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.resume.line | cc1_hcm_recruitment:209 | - |
| Resume Project lines | `resume_line_project_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.resume.line | cc1_hcm_recruitment:212 | - |
| Resume Education lines | `resume_line_education_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.resume.line | cc1_hcm_recruitment:215 | - |
| Resume Certificate lines | `resume_line_certificate_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.resume.line | cc1_hcm_recruitment:218 | - |
| Permanent Country | `permanent_country_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_country_id() | - | res.country | cc1_hcm_recruitment:222 | - |
| Permanent State | `permanent_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | cc1_hcm_recruitment:226 | - |
| Permanent District | `permanent_district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | cc1_hcm_recruitment:231 | - |
| Permanent Ward | `permanent_ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | cc1_hcm_recruitment:235 | - |
| Permanent Street | `permanent_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:239 | - |
| Temporary Country | `temporary_country_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_country_id() | - | res.country | cc1_hcm_recruitment:241 | - |
| Temporary State | `temporary_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | cc1_hcm_recruitment:245 | - |
| Temporary District | `temporary_district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | cc1_hcm_recruitment:250 | - |
| Temporary Ward | `temporary_ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | cc1_hcm_recruitment:254 | - |
| Temporary Street | `temporary_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:258 | - |
| Weight | `weight` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:260 | - |
| Height | `height` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:261 | - |
| Related | `relative_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | cc1_hcm_recruitment:263 | - |
| Employee Applicant Reclassify | `reclassify_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.reclassify.employee | cc1_hcm_recruitment:265 | - |
| Number of reclassify | `reclassify_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_reclassify_count` (lưu) | - | cc1_hcm_recruitment:269 | - |
| Social No. | `sinid` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:272 | - |
| Hospital | `hospital_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.hospital | cc1_hcm_recruitment:273 | - |
| Personal Tax No. | `emp_tax` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:275 | - |
| Identity card | `identity_card` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:276 | - |
| Identity date | `identity_card_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:277 | - |
| Identity expire date | `identity_card_expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:278 | - |
| Identity place | `identity_card_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:279 | - |
| Vietcombank Account | `vietcombank_account` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:281 | - |
| Viettinbank Account | `viettinbank_account` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:282 | - |
| BIDV Account | `bidv_account` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:283 | - |
| SHB Account | `shb_account` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:284 | - |
| - | `auto_send_mail` | Boolean | Tùy chỉnh Xboss | - | - | - | related `stage_id.auto_send_mail` | - | cc1_hcm_recruitment:286 | - |
| - | `log_workflow_trans_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_log_workflow_trans_ids` | log.workflow.trans | cc1_hcm_recruitment:288 | - |
| Other source | `other_source` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:290 | - |
| Training Courses | `cc1_training_courses` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:291 | - |
| Driving Force | `cc1_driving_force` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:292 | - |
| - | `has_deformity` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:293 | - |
| - | `deformity` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:294 | - |
| - | `strengths` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:295 | - |
| - | `weakness` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:296 | - |
| - | `interest` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:297 | - |
| Accept Shift | `accept_shift` | Selection | Tùy chỉnh Xboss | - | - | yes | - | `yes` = Yes; `no` = No; `other` = Other | cc1_hcm_recruitment:298 | - |
| - | `shift_note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:302 | - |
| Accept Business Trip | `accept_business_trip` | Selection | Tùy chỉnh Xboss | - | - | yes | - | `yes` = Yes; `no` = No; `other` = Other | cc1_hcm_recruitment:303 | - |
| - | `business_trip_note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:307 | - |
| - | `has_criminal_prosecution` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:308 | - |
| - | `criminal_prosecution` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:309 | - |
| - | `exceed_proposed_salary_range` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_exceed_proposed_salary_range` (lưu) | - | cc1_hcm_recruitment:310 | - |
| Manager's comments and approval | `comment_manager` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:312 | - |
| Comments from HR | `comment_hr` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:313 | - |
| Comments and approval from BOM | `comment_bom` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:314 | - |
| Notification Date | `notify_handler_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:316 | - |
| Documents | `document_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | employee.document | cc1_hcm_recruitment:320 | - |
| Documents Count | `document_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_count` | - | cc1_hcm_recruitment:321 | - |
| Date receive job | `job_receive_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:323 | - |
| Hour receive job | `job_receive_hour` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_job_receive_hour` (lưu) | - | cc1_hcm_recruitment:324 | - |
| Related Emergency | `relative_emergency_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | cc1_hcm_recruitment_form:7 | - |
| Related Family | `relative_family_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | cc1_hcm_recruitment_form:9 | - |
| Related Family | `relative_worked_cc1_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | cc1_hcm_recruitment_form:11 | - |
| Applicant Reference | `applicant_reference_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant.reference | cc1_hcm_recruitment_form:14 | - |
| Has assessment todo | `has_assessment_todo` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_assessment_todo` | - | cc1_hcm_recruitment_survey:9 | - |
| Completed Assessment | `completed_assessment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | survey.user_input | cc1_hcm_recruitment_survey:10 | - |
| Construction Site | `is_site` | Boolean | Tùy chỉnh Xboss | - | - | - | related `request_id.is_site` | - | cc1_hr_site:13 | - |
| Sent with Application | `site_parent_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.applicant | cc1_hr_site:14 | - |
| Sent by | `site_parent_name` | Char | Tùy chỉnh Xboss | - | - | - | related `site_parent_id.partner_name` | - | cc1_hr_site:15 | - |
| Applications Sent for Others | `site_child_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.applicant | cc1_hr_site:16 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `accept_business_trip` | field_default | yes | cc1_hcm_recruitment |
| `accept_shift` | field_default | yes | cc1_hcm_recruitment |
| `access_token` | field_default | lambda x: str(uuid.uuid4()) | cc1_hcm_recruitment |
| `active` | field_default | True | hr_recruitment |
| `advantage_ids` | onchange | ['emp_id'] | cc1_hcm_recruitment onchange_employee_id |
| `application_count` | compute | ['email_from', 'partner_mobile_sanitized', 'partner_phone_sanitized'] | hr_recruitment |
| `application_status` | compute | ['refuse_reason_id', 'date_closed'] | hr_recruitment |
| `application_status_store` | compute | ['refuse_reason_id', 'date_closed'] | xb_hr_recruitment_sankey |
| `approval_id` | compute | ['job_id'] | xb_hr_recruitment_approval |
| `assessment_survey_id` | related | job_id.assessment_survey_id | - |
| `attachment_number` | compute | - | hr_recruitment |
| `auto_send_mail` | related | stage_id.auto_send_mail | - |
| `availability` | compute | ['job_receive_date'] | cc1_hcm_recruitment |
| `color` | field_default | - | hr_recruitment |
| `company_currency` | compute | ['company_id'] | xb_hr_payroll_recruitment |
| `company_id` | compute | ['job_id', 'department_id'] | hr_recruitment |
| `contract_type_id` | compute | ['request_id'] | cc1_hcm_recruitment |
| `date_closed` | compute | ['stage_id.hired_stage'] | hr_recruitment |
| `date_last_stage_update` | field_default | fields.Datetime.now | hr_recruitment |
| `date_open` | create_override | - | hr_recruitment |
| `date_receive_job` | compute | ['job_receive_date', 'job_receive_hour'] | cc1_hcm_recruitment |
| `day_close` | compute | ['date_open', 'date_closed'] | hr_recruitment |
| `day_open` | compute | ['date_open', 'date_closed'] | hr_recruitment |
| `delay_close` | compute | ['day_open', 'day_close'] | hr_recruitment |
| `department_id` | action_context | active_id | hr_recruitment hr_applicant_action_from_department |
| `department_id` | action_context | active_id | hr_recruitment action_hr_recruitment_report_filtered_department |
| `department_id` | compute | ['job_id', 'request_id'] | cc1_hcm_recruitment |
| `document_count` | compute | ['document_ids'] | cc1_hcm_recruitment |
| `email_from` | create_override | - | hr_recruitment |
| `email_from` | onchange | ['emp_id'] | cc1_hcm_recruitment onchange_employee_id |
| `email_from` | compute | ['partner_id'] | hr_recruitment |
| `emp_id` | field_default | lambda self: self._default_emp_id() | xb_hr_recruitment |
| `emp_is_active` | related | emp_id.active | - |
| `employee_name` | related | emp_id.name | - |
| `exceed_proposed_salary_range` | compute | ['request_id', 'request_id.max_salary', 'salary_proposed'] | cc1_hcm_recruitment |
| `has_assessment_todo` | compute | ['assessment_response_ids', 'uid'] | cc1_hcm_recruitment_survey |
| `is_internal` | action_context | True | cc1_hcm_recruitment crm_case_categ0_act_job_special |
| `is_internal` | action_context | True | cc1_hcm_recruitment crm_case_categ0_act_job_special_manager_process |
| `is_internal` | action_context | False | cc1_hr_site action_site_applicant |
| `is_internal_manager_process` | action_context | True | cc1_hcm_recruitment crm_case_categ0_act_job_special_manager_process |
| `is_interviewer` | compute | ['uid', 'interviewer_ids', 'job_id.interviewer_ids'] | hr_recruitment_skills |
| `is_site` | related | request_id.is_site | - |
| `job_id` | action_context | active_id | hr_recruitment action_hr_job_applications |
| `job_id` | action_context | active_id | hr_recruitment action_hr_applicant_new |
| `job_id` | action_context | active_id | hr_recruitment action_hr_recruitment_report_filtered_job |
| `job_id` | action_context | active_id | hr_recruitment action_hr_job_new_application |
| `job_id` | compute | ['request_id'] | cc1_hcm_recruitment |
| `job_receive_hour` | compute | ['job_receive_date'] | cc1_hcm_recruitment |
| `kanban_state` | field_default | normal | hr_recruitment |
| `legend_blocked` | related | stage_id.legend_blocked | - |
| `legend_done` | related | stage_id.legend_done | - |
| `legend_normal` | related | stage_id.legend_normal | - |
| `level_id` | compute | ['request_id'] | cc1_hcm_recruitment |
| `link_qr_code_applicant` | compute | ['access_token'] | cc1_hcm_recruitment |
| `log_workflow_trans_ids` | compute | - | cc1_hcm_recruitment |
| `manager_id` | compute | ['request_id'] | cc1_hcm_recruitment |
| `meeting_display_date` | compute | ['lang', 'meeting_ids', 'meeting_ids.start'] | hr_recruitment |
| `meeting_display_text` | compute | ['lang', 'meeting_ids', 'meeting_ids.start'] | hr_recruitment |
| `name` | onchange | ['job_id'] | hr_recruitment _onchange_job_id |
| `partner_mobile` | onchange | ['emp_id'] | cc1_hcm_recruitment onchange_employee_id |
| `partner_mobile` | compute | ['partner_id'] | hr_recruitment |
| `partner_mobile_sanitized` | compute | ['partner_mobile'] | hr_recruitment |
| `partner_name` | onchange | ['emp_id'] | cc1_hcm_recruitment onchange_employee_id |
| `partner_phone` | compute | ['partner_id'] | hr_recruitment |
| `partner_phone_sanitized` | compute | ['partner_phone'] | hr_recruitment |
| `permanent_country_id` | field_default | lambda self: self._default_country_id() | cc1_hcm_recruitment |
| `priority` | field_default | 0 | cc1_hcm_recruitment |
| `probation_rate` | field_default | lambda self: self._get_default_probation_rate() | xb_hr_recruitment |
| `proposed_contracts_count` | compute | - | xb_hr_contract_salary |
| `reclassify_count` | compute | ['reclassify_ids'] | cc1_hcm_recruitment |
| `resource_calendar_id` | field_default | lambda self: self.env['res.company']._company_default_get().resource_calendar_id.id | xb_hr_recruitment |
| `salary_offers_count` | compute | - | xb_hr_contract_salary |
| `salary_proposed` | onchange | ['emp_id'] | cc1_hcm_recruitment onchange_employee_id |
| `site_parent_name` | related | site_parent_id.partner_name | - |
| `skill_ids` | compute | ['applicant_skill_ids.skill_id'] | hr_recruitment_skills |
| `stage_id` | compute | ['job_id'] | hr_recruitment |
| `survey_id` | related | job_id.survey_id | - |
| `temporary_country_id` | field_default | lambda self: self._default_country_id() | cc1_hcm_recruitment |
| `total_advantage` | compute | ['advantage_ids', 'advantage_ids.amount', 'advantage_ids.next_amount', 'advantage_ids.is_in_contract', 'contract_type_probation_id'] | cc1_hr_payroll_recruitment |
| `total_income` | compute | ['salary_proposed', 'total_advantage'] | cc1_hr_payroll_recruitment |
| `user_email` | related | user_id.email | - |
| `user_id` | compute | ['job_id', 'request_id'] | cc1_hcm_recruitment |
| `work_location_id` | compute | ['request_id'] | cc1_hcm_recruitment |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_job_id` | job_id | name | hr_recruitment/models/hr_applicant.py:129 |
| `onchange_employee_id` | emp_id | advantage_ids, email_from, partner_mobile, partner_name, salary_proposed | cc1_hcm_recruitment/models/hr_applicant.py:1101 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `email_from` | `_compute_partner_phone_email` | Có | partner_id | hr_recruitment/models/hr_applicant.py:307 |
| `stage_id` | `_compute_stage` | Có | job_id | hr_recruitment/models/hr_applicant.py:287 |
| `company_id` | `_compute_company` | Có | job_id, department_id | hr_recruitment/models/hr_applicant.py:272 |
| `user_id` | `_compute_user` | Có | job_id, request_id | cc1_hcm_recruitment/models/hr_applicant.py:416 |
| `date_closed` | `_compute_date_closed` | Có | stage_id.hired_stage | hr_recruitment/models/hr_applicant.py:358 |
| `job_id` | `_compute_job_id` | Có | request_id | cc1_hcm_recruitment/models/hr_applicant.py:360 |
| `availability` | `_compute_availability` | Có | job_receive_date | cc1_hcm_recruitment/models/hr_applicant.py:477 |
| `partner_phone` | `_compute_partner_phone_email` | Có | partner_id | hr_recruitment/models/hr_applicant.py:307 |
| `partner_phone_sanitized` | `_compute_partner_phone_sanitized` | Có | partner_phone | hr_recruitment/models/hr_applicant.py:343 |
| `partner_mobile` | `_compute_partner_phone_email` | Có | partner_id | hr_recruitment/models/hr_applicant.py:307 |
| `partner_mobile_sanitized` | `_compute_partner_mobile_sanitized` | Có | partner_mobile | hr_recruitment/models/hr_applicant.py:348 |
| `department_id` | `_compute_department` | Có | job_id, request_id | cc1_hcm_recruitment/models/hr_applicant.py:410 |
| `day_open` | `_compute_day` | Không | date_open, date_closed | hr_recruitment/models/hr_applicant.py:135 |
| `day_close` | `_compute_day` | Không | date_open, date_closed | hr_recruitment/models/hr_applicant.py:135 |
| `delay_close` | `_compute_delay` | Có | day_open, day_close | hr_recruitment/models/hr_applicant.py:151 |
| `attachment_number` | `_get_attachment_number` | Không | - | hr_recruitment/models/hr_applicant.py:250 |
| `application_count` | `_compute_application_count` | Không | email_from, partner_mobile_sanitized, partner_phone_sanitized | hr_recruitment/models/hr_applicant.py:159 |
| `meeting_display_text` | `_compute_meeting_display` | Không | lang, meeting_ids, meeting_ids.start | hr_recruitment/models/hr_applicant.py:216 |
| `meeting_display_date` | `_compute_meeting_display` | Không | lang, meeting_ids, meeting_ids.start | hr_recruitment/models/hr_applicant.py:216 |
| `application_status` | `_compute_application_status` | Không | refuse_reason_id, date_closed | hr_recruitment/models/hr_applicant.py:239 |
| `skill_ids` | `_compute_skill_ids` | Có | applicant_skill_ids.skill_id | hr_recruitment_skills/models/hr_applicant.py:22 |
| `is_interviewer` | `_compute_is_interviewer` | Không | uid, interviewer_ids, job_id.interviewer_ids | hr_recruitment_skills/models/hr_applicant.py:16 |
| `salary_offers_count` | `_compute_salary_offers_count` | Không | - | xb_hr_contract_salary/models/hr_applicant.py:27 |
| `proposed_contracts_count` | `_compute_proposed_contracts_count` | Không | - | xb_hr_contract_salary/models/hr_applicant.py:15 |
| `manager_id` | `_compute_manager_id` | Có | request_id | cc1_hcm_recruitment/models/hr_applicant.py:434 |
| `work_location_id` | `_compute_work_location_id` | Có | request_id | cc1_hcm_recruitment/models/hr_applicant.py:439 |
| `application_status_store` | `_compute_application_status_store` | Có | refuse_reason_id, date_closed | xb_hr_recruitment_sankey/models/hr_applicant.py:17 |
| `approval_id` | `_compute_approval_id` | Có | job_id | xb_hr_recruitment_approval/models/hr_applicant.py:13 |
| `company_currency` | `_compute_company_currency` | Không | company_id | xb_hr_payroll_recruitment/models/hr_applicant.py:13 |
| `total_advantage` | `_compute_total_advantage` | Có | advantage_ids, advantage_ids.amount, advantage_ids.next_amount, advantage_ids.is_in_contract, contract_type_probation_id | cc1_hr_payroll_recruitment/models/hr_applicant.py:17 |
| `total_income` | `_compute_total_income` | Có | salary_proposed, total_advantage | cc1_hr_payroll_recruitment/models/hr_applicant.py:26 |
| `level_id` | `_compute_level_id` | Có | request_id | cc1_hcm_recruitment/models/hr_applicant.py:365 |
| `date_receive_job` | `_compute_date_receive_job` | Có | job_receive_date, job_receive_hour | cc1_hcm_recruitment/models/hr_applicant.py:482 |
| `link_qr_code_applicant` | `_compute_link_qr_code_applicant` | Không | access_token | cc1_hcm_recruitment/models/hr_applicant.py:444 |
| `contract_type_id` | `_compute_contract_type_id` | Có | request_id | cc1_hcm_recruitment/models/hr_applicant.py:370 |
| `reclassify_count` | `_compute_reclassify_count` | Có | reclassify_ids | cc1_hcm_recruitment/models/hr_applicant.py:429 |
| `log_workflow_trans_ids` | `_compute_log_workflow_trans_ids` | Không | - | cc1_hcm_recruitment/models/hr_applicant.py:454 |
| `exceed_proposed_salary_range` | `_compute_exceed_proposed_salary_range` | Có | request_id, request_id.max_salary, salary_proposed | cc1_hcm_recruitment/models/hr_applicant.py:421 |
| `document_count` | `_compute_document_count` | Không | document_ids | cc1_hcm_recruitment/models/hr_applicant.py:490 |
| `job_receive_hour` | `_compute_job_receive_hour` | Có | job_receive_date | cc1_hcm_recruitment/models/hr_applicant.py:462 |
| `has_assessment_todo` | `_compute_has_assessment_todo` | Không | assessment_response_ids, uid | cc1_hcm_recruitment_survey/models/hr_applicant.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_grade_department` | department_id, level_id | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | cc1_hcm_recruitment/models/hr_applicant.py:495 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Employee | `create_employee_from_applicant` | object | emp_id or not active or not date_closed | hr_recruitment.group_hr_recruitment_user | - | hr_recruitment |
| Refuse | `archive_applicant` | object | not active | - | - | hr_recruitment |
| Restore | `toggle_active` | object | active | - | - | hr_recruitment |
| - | `action_open_employee` | object | not (emp_id or emp_is_active) | hr.group_hr_user | - | hr_recruitment |
| - | `action_applications_email` | object | application_count == 0 | - | - | hr_recruitment |
| - | `action_makeMeeting` | object | not id | - | - | hr_recruitment |
| Send Interview | `action_send_survey` | object | not active or not survey_id | - | - | hr_recruitment_survey |
| - | `action_print_survey` | object | not survey_id or not response_ids | - | - | hr_recruitment_survey |
| - | `action_show_proposed_contracts` | object | proposed_contracts_count == 0 | hr_recruitment.group_hr_recruitment_user | - | xb_hr_contract_salary |
| - | `action_show_offers` | object | salary_offers_count == 0 | hr_recruitment.group_hr_recruitment_user | - | xb_hr_contract_salary |
| - | `create_employee_from_applicant` | - | - | - | - | xb_hr_contract_salary |
| Generate Offer | `%(generate_offer_link_action)d` | action | not active | hr_recruitment.group_hr_recruitment_user | - | xb_hr_contract_salary |
| Digitize document | `action_send_ai_extract` | object | not extract_can_show_send_button | - | - | xb_hr_recruitment_extract |
| - | `action_send_ai_extract` | object | - | - | - | xb_hr_recruitment_extract |
| Send Assessment | `action_send_assessment_survey` | object | not active or not assessment_survey_id | - | - | xb_hr_recruitment_survey |
| - | `action_print_assessment_survey` | object | not assessment_survey_id or not assessment_response_ids | - | - | xb_hr_recruitment_survey |
| - | `create_employee_from_applicant` | - | - | - | - | cc1_hcm_recruitment |
| Create Contract | `create_contract_from_applicant` | object | not emp_id or is_internal or not active or not date_closed | hr_recruitment.group_hr_recruitment_user | This action will create a contract for this applicant and cannot be undone. Please consider carefully before proceeding. | cc1_hcm_recruitment |
| Create Reclassify | `create_employee_reclassify` | object | not emp_id or not is_internal or not active | - | - | cc1_hcm_recruitment |
| Choose Employee Back To Work | `choose_employee_back_to_work` | object | is_internal or emp_id | - | - | cc1_hcm_recruitment |
| - | `action_open_applicant_document_list` | object | not id | - | - | cc1_hcm_recruitment |
| - | `action_view_employee_reclassify` | object | not reclassify_count | - | - | cc1_hcm_recruitment |
| - | `action_open_employee_plan_wizard` | object | not emp_id or is_internal | hr.group_hr_user | - | cc1_hcm_recruitment |
| Send email manually | `send_mail_manually` | object | auto_send_mail | - | - | cc1_hcm_recruitment |
| - | `%(cc1_hcm_recruitment.action_report_form_applicant_info_qr_code)d` | action | - | - | - | cc1_hcm_recruitment |
| Assess | `action_open_assessment_applicant_link` | object | state == 'done' or not can_do_assessment | - | - | cc1_hcm_recruitment_survey |
| Print | `print_assess_applicant_result` | object | state != 'done' | - | - | cc1_hcm_recruitment_survey |
| Print | `print_assess_applicant_result` | object | state != 'done' | - | - | cc1_hcm_recruitment_survey |
| - | `action_take_assessment_survey` | object | not has_assessment_todo or not assessment_response_ids | - | - | cc1_hcm_recruitment_survey |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_employee_create_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:668 | Không | - | - | - | - | 1 | - | - |
| 2 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant.py:26 | Có | 0/2 | employee_skill_ids | - | - | - | - | - |
| 3 | xb_hr_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:61 | Có | 0/2 | birthday, country_id, ethnic_id, gender, identification_date, identification_expire_date, identification_id, identification_place, marital, parent_id, place_of_birth, religion_id, resource_calendar_id | - | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_recruitment_skills_resume | Tùy chỉnh Xboss | models/hr_applicant.py:9 | Có | 0/4 | resume_line_ids | - | - | - | - | ghi đè chuẩn |
| 5 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:717 | Có | 0/6 | attachment_ids, challenges, deformity, degree, degree_id, employee_skill_ids, grade_id, has_deformity, height, home_town, hospital_id, identity_card_date, identity_card_expire_date, identity_card_id,  | - | - | - | - | ghi đè chuẩn |
| 6 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:378 | Có | 0/2 | is_site | - | - | - | - | ghi đè chuẩn |

### `action_makeMeeting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:457 | Không | - | partner_id, context | tạo res.partner | - | - | You must define a Contact Name for this applicant. | ref hr_recruitment.categ_meet_interview |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:374 | Không | - | context | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; ref hr_recruitment.categ_meet_interview |
| 3 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:79 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `action_print_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_survey | Chuẩn Odoo | models/hr_applicant.py:14 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:56 | Có | 1/3 | - | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:32 | Có | 1/3 | - | - | - | - | - | ghi đè chuẩn; gọi _get_interview_surveys |

### `create_employee_from_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:649 | Không | - | partner_id | tạo hr.employee; tạo res.partner | - | - | Please provide an applicant name. | gọi _check_interviewer_access,_get_employee_create_vals |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:797 | Có | 0/16 | bank_account_id, emp_id, employee_id, salary_to_bank | tạo hr.reclassify.employee; tạo res.partner.bank | - | 1 | Missing date receive job; Can't find reclassify type onboard; Unable to create an account for %s because the record for this bank could not be found! | ghi đè chuẩn; gọi write |
| 3 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:384 | Có | 2/3 | - | - | - | 1 | - | ghi đè chuẩn; gọi _site_candidate_user,_site_create_hired_user |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:593 | Có | 10/2 | email_from, partner_id, priority, stage_id | - | - | - | - | gọi _email_is_blacklisted |
| 2 | xb_hr_recruitment_miner | Tùy chỉnh Xboss | models/hr_applicant.py:11 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1255 | Có | 9/0 | - | - | - | 1 | Routing mail from %s to %s with Message-Id %s: No create applicant, because no attachments; Routing mail from %s to %s with Message-Id %s: No create applicant, because subject not valid; Routing mail  | ghi đè chuẩn; ref cc1_hcm_recruitment.utm_source_email |

### `_compute_department`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:282 | Không | - | department_id | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:410 | Không | - | department_id | - | - | - | - | ghi đè chuẩn |

### `_compute_user`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:302 | Không | - | user_id | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:416 | Không | - | user_id | - | - | - | - | ghi đè chuẩn |

### `_get_interview_test_urls`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1169 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:69 | Có | 0/4 | - | - | - | - | - | gọi _get_inprocess_interview_survey |

### `_inverse_partner_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:317 | Không | - | partner_id | - | - | - | You must define a Contact Name for this applicant. | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:327 | Không | - | partner_id, default_company_type, default_partner_type_id | - | - | - | You must define a Contact Name for this applicant. | **ghi đè không super**; ghi đè chuẩn; ref cc1_hcm_recruitment.res_partner_type_applicant |

### `_prepare_applicant_vals_copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1336 | Không | - | applicant_skill_ids, attachment_ids, company_id, document_ids, partner_id, relative_ids, resource_calendar_id, resume_line_ids, source_id | tạo ?; tạo ? | - | 2 | - | ref cc1_hcm_recruitment.utm_source_ecosystem; gọi _get_fields_to_copy_applicant |
| 2 | cc1_hcm_recruitment_form | Tùy chỉnh Xboss | models/hr_applicant.py:17 | Có | 0/2 | applicant_reference_ids | - | - | - | - | - |

### `_prepare_recruitment_interview_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1172 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:23 | Có | 1/1 | - | - | - | - | - | gọi _generate_interview_survey |

### `_track_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:541 | Có | 0/3 | stage_id | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:960 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_update_employee_from_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:694 | Không | - | - | - | - | - | - | - |
| 2 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant.py:35 | Có | 3/0 | - | tạo hr.employee.skill | - | - | - | - |

### `_update_info_from_recruitment_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_miner | Tùy chỉnh Xboss | models/hr_applicant.py:18 | Không | - | - | - | - | - | - | gọi _determine_recruitment_request_from_subject,write |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1239 | Có | 0/2 | email_from, partner_id | - | - | 1 | - | gọi write |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:370 | Có | 1/3 | date_open, email_from | tạo ?; tạo calendar.event | - | 2 | - | ref hr_recruitment.categ_meet_interview |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:915 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `extract_resume`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:387 | Không | - | - | - | - | - | - | ref hr_skills.resume_type_education,hr_skills.resume_type_experience; gọi extract_edu_certificate,extract_experience |
| 2 | cc1_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:8 | Có | 0/3 | resume_line_ids | - | - | - | - | ref cc1_hcm_recruitment.resume_type_external_certificate; gọi extract_edu_certificate |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:395 | Có | 3/3 | date_last_stage_update, date_open, email_from, kanban_state, last_stage_id | - | - | 1 | - | gọi _email_is_blacklisted,_update_employee_from_applicant |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:921 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `SITE_OTHER_PERSON_FIELDS`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:70 | Không | - | - | - | - | - | - | - |

### `SITE_WRITEABLE_FIELDS`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:26 | Không | - | - | - | - | - | - | - |

### `SITE_WRITEABLE_LINE_FIELDS`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:48 | Không | - | - | - | - | - | - | - |

### `_append_cv_resume_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:325 | Không | - | - | - | - | - | - | - |

### `_autosend_for_digitization`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:45 | Không | - | - | - | - | - | - | - |

### `_check_applicant_overdue`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1084 | Không | - | - | - | - | - | - | ref cc1_hcm_recruitment.email_template_applicant_remind_approve; send_mail |

### `_check_grade_department`
Decorator: `api.constrains('department_id', 'level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:495 | Không | - | - | - | - | - | Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employ | - |

### `_check_interviewer_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:365 | Không | - | - | - | - | - | You are not allowed to perform this action. | - |

### `_compute_application_count`
Decorator: `api.depends('email_from', 'partner_mobile_sanitized', 'partner_phone_sanitized')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:159 | Không | - | application_count | - | 1 | - | - | - |

### `_compute_application_status`
Decorator: `api.depends('refuse_reason_id', 'date_closed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:239 | Không | - | application_status | - | - | - | - | - |

### `_compute_application_status_store`
Decorator: `api.depends('refuse_reason_id', 'date_closed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_sankey | Tùy chỉnh Xboss | models/hr_applicant.py:17 | Không | - | application_status_store | - | - | - | - | - |

### `_compute_approval_id`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/hr_applicant.py:13 | Không | - | approval_id | - | - | - | - | - |

### `_compute_availability`
Decorator: `api.depends('job_receive_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:477 | Không | - | availability | - | - | - | - | - |

### `_compute_company`
Decorator: `api.depends('job_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:272 | Không | - | company_id | - | - | - | - | - |

### `_compute_company_currency`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:13 | Không | - | company_currency | - | - | - | - | - |

### `_compute_contract_type_id`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:370 | Không | - | contract_type_id | - | - | - | - | - |

### `_compute_date_closed`
Decorator: `api.depends('stage_id.hired_stage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:358 | Không | - | date_closed | - | - | - | - | - |

### `_compute_date_receive_job`
Decorator: `api.depends('job_receive_date', 'job_receive_hour')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:482 | Không | - | date_receive_job | - | - | - | - | - |

### `_compute_day`
Decorator: `api.depends('date_open', 'date_closed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:135 | Không | - | day_close, day_open | - | - | - | - | - |

### `_compute_delay`
Decorator: `api.depends('day_open', 'day_close')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:151 | Không | - | delay_close | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('partner_name')`, `api.depends_context('show_partner_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:586 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_document_count`
Decorator: `api.depends('document_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:490 | Không | - | document_count | - | - | - | - | - |

### `_compute_exceed_proposed_salary_range`
Decorator: `api.depends('request_id', 'request_id.max_salary', 'salary_proposed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:421 | Không | - | exceed_proposed_salary_range | - | - | - | - | - |

### `_compute_has_assessment_todo`
Decorator: `api.depends('assessment_response_ids')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:14 | Không | - | has_assessment_todo | - | - | - | - | - |

### `_compute_is_in_extractable_state`
Decorator: `api.depends('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:27 | Không | - | - | - | - | - | - | - |

### `_compute_is_interviewer`
Decorator: `api.depends_context('uid')`, `api.depends('interviewer_ids', 'job_id.interviewer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant.py:16 | Không | - | is_interviewer | - | - | - | - | - |

### `_compute_job_id`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:360 | Không | - | job_id | - | - | - | - | - |

### `_compute_job_receive_hour`
Decorator: `api.depends('job_receive_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:462 | Không | - | job_receive_hour | - | - | - | - | - |

### `_compute_level_id`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:365 | Không | - | level_id | - | - | - | - | - |

### `_compute_link_qr_code_applicant`
Decorator: `api.depends('access_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:444 | Không | - | link_qr_code_applicant | - | - | - | - | - |

### `_compute_log_workflow_trans_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:454 | Không | - | log_workflow_trans_ids | - | - | - | - | - |

### `_compute_manager_id`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:434 | Không | - | manager_id | - | - | - | - | - |

### `_compute_meeting_display`
Decorator: `api.depends_context('lang')`, `api.depends('meeting_ids', 'meeting_ids.start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:216 | Không | - | meeting_display_date, meeting_display_text | - | - | - | - | - |

### `_compute_partner_mobile_sanitized`
Decorator: `api.depends('partner_mobile')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:348 | Không | - | partner_mobile_sanitized | - | - | - | - | - |

### `_compute_partner_phone_email`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:307 | Không | - | email_from, partner_mobile, partner_phone | - | - | - | - | - |

### `_compute_partner_phone_sanitized`
Decorator: `api.depends('partner_phone')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:343 | Không | - | partner_phone_sanitized | - | - | - | - | - |

### `_compute_proposed_contracts_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_applicant.py:15 | Không | - | proposed_contracts_count | - | - | - | - | - |

### `_compute_reclassify_count`
Decorator: `api.depends('reclassify_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:429 | Không | - | reclassify_count | - | - | - | - | - |

### `_compute_salary_offers_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_applicant.py:27 | Không | - | salary_offers_count | - | - | - | - | - |

### `_compute_skill_ids`
Decorator: `api.depends('applicant_skill_ids.skill_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant.py:22 | Không | - | skill_ids | - | - | - | - | - |

### `_compute_stage`
Decorator: `api.depends('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:287 | Không | - | stage_id | - | - | - | - | - |

### `_compute_total_advantage`
Decorator: `api.depends('advantage_ids', 'advantage_ids.amount', 'advantage_ids.next_amount', 'advantage_ids.is_in_contract', 'contract_type_probation_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_payroll_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:17 | Không | - | total_advantage | - | - | - | - | - |

### `_compute_total_income`
Decorator: `api.depends('salary_proposed', 'total_advantage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_payroll_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:26 | Không | - | total_income | - | - | - | - | - |

### `_compute_work_location_id`
Decorator: `api.depends('request_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:439 | Không | - | work_location_id | - | - | - | - | - |

### `_creation_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:554 | Không | - | - | - | - | - | - | ref hr_recruitment.mt_applicant_new |

### `_cv_date_value`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:350 | Không | - | - | - | - | - | - | - |

### `_cv_resume_date_value`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:361 | Không | - | - | - | - | - | - | gọi _cv_date_value |

### `_cv_resume_period_description`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:377 | Không | - | - | - | - | - | - | - |

### `_cv_summary_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:198 | Không | - | - | - | - | - | - | - |

### `_default_country_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:138 | Không | - | - | - | - | - | - | - |

### `_default_emp_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:7 | Không | - | - | - | - | - | - | - |

### `_determine_recruitment_request_from_subject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_miner | Tùy chỉnh Xboss | models/hr_applicant.py:40 | Không | - | - | - | - | - | - | gọi _get_published_recruitment_request |

### `_email_is_blacklisted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:422 | Không | - | - | - | - | 1 | - | - |

### `_generate_interview_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:40 | Không | - | - | - | - | 1 | - | gọi _get_interview_surveys |

### `_generate_report_password`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:507 | Không | - | - | - | - | - | - | - |

### `_get_address_contact`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:680 | Không | - | - | - | - | - | - | - |

### `_get_advatage_amount_by_contract_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:618 | Không | - | - | - | - | - | - | gọi _get_applicant_advatage_by_code |

### `_get_applicant_advatage_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_payroll_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:30 | Không | - | - | - | - | - | - | - |

### `_get_applicant_management_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:559 | Không | - | - | - | - | 1 | - | - |

### `_get_applicant_probation_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:577 | Không | - | end_date, end_date_formatted, number_of_days, official_salary, official_salary_formatted, probation_salary, probation_salary_formatted, start_date, start_date_formatted | - | - | - | - | - |

### `_get_attachment_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:250 | Không | - | attachment_number | - | - | - | - | - |

### `_get_chatgpt_response`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:120 | Không | - | - | tạo ? | - | 1 | Please configure the OpenAI API key before analyzing CVs.; The AI did not complete the CV extraction. Please try again.; The configured CV AI model is invalid. Please select it again.; The configured  | - |

### `_get_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1203 | Không | - | - | - | - | - | - | - |

### `_get_comparison_salary_bracket_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:657 | Không | - | - | - | - | - | - | - |

### `_get_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:605 | Không | - | - | - | - | - | - | - |

### `_get_contract_create_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1023 | Không | - | - | - | - | - | There's no contract type to create a contract. | - |

### `_get_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:614 | Không | - | - | - | - | - | - | - |

### `_get_default_probation_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:10 | Không | - | - | - | - | 1 | - | - |

### `_get_fields_to_copy_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1333 | Không | - | - | - | - | - | - | - |

### `_get_form_applicant_info_qr_code_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:693 | Không | - | - | - | - | - | - | - |

### `_get_inprocess_interview_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:49 | Không | - | - | - | - | - | - | gọi _get_interview_surveys |

### `_get_internal_salary_gap_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:635 | Không | - | - | - | - | 1 | - | - |

### `_get_interview_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:513 | Không | - | date, datetime, interview_link, test_deadline, test_deadline_str, time | - | - | 1 | - | - |

### `_get_interview_surveys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:29 | Không | - | - | - | - | - | - | - |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1321 | Có | 0/2 | - | - | - | - | - | - |

### `_get_notify_handler_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1079 | Không | - | - | - | - | - | - | - |

### `_get_published_recruitment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_miner | Tùy chỉnh Xboss | models/hr_applicant.py:37 | Không | - | - | - | - | 1 | - | - |

### `_get_recruitment_contact_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1207 | Không | - | - | - | - | - | - | gọi _get_company |

### `_get_similar_applicants_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:195 | Không | - | - | - | - | - | - | - |

### `_message_get_suggested_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:572 | Có | 0/2 | - | - | - | 1 | - | - |

### `_message_post_after_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:626 | Có | 1/0 | name, partner_id | - | - | - | - | - |

### `_move_to_hired_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_applicant.py:36 | Không | - | stage_id | - | - | - | - | - |

### `_notify_get_reply_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:563 | Có | 3/1 | - | - | - | - | - | - |

### `_onchange_job_id`
Decorator: `api.onchange('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:129 | Không | - | name | - | - | - | - | - |

### `_phone_get_number_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:352 | Không | - | - | - | - | - | - | - |

### `_process_extracted_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:151 | Không | - | description, experience, key, type_id | - | - | - | - | gọi _cv_date_value,_cv_summary_description,extract_resume,extract_skill_type,find_degree |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:259 | Không | - | - | - | - | - | - | - |

### `_send_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:55 | Không | - | - | tạo survey.invite | - | 1 | - | ref xb_hr_recruitment_survey.mail_template_assess_applicant_invite |

### `_send_mail_to_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:929 | Không | - | attachment_ids | tạo ir.attachment | - | 1 | - | send_mail; gọi _generate_report_password |

### `_site_apply`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:81 | Không | - | - | - | - | - | - | gọi _site_create_applications |

### `_site_attachment_commands`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:323 | Không | - | - | tạo ? | - | - | Unsupported change on the attachments. | - |

### `_site_candidate_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:356 | Không | - | - | - | - | 1 | - | - |

### `_site_check_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:75 | Không | - | - | - | - | - | You cannot set these fields on an application: %s | - |

### `_site_create_applications`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:172 | Không | - | - | tạo ?; tạo ? | - | 1 | - | gọi _site_prepare_create_vals,_site_prepare_other_person_vals |

### `_site_create_hired_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:360 | Không | - | - | - | - | 1 | - | - |

### `_site_guest_apply`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:238 | Không | - | - | - | - | 2 | - | - |

### `_site_is_closed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:126 | Không | - | - | - | - | - | - | - |

### `_site_line_commands`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:295 | Không | - | - | - | - | 2 | Unsupported change on %s.; You can only change the rows of your own application. | gọi _site_attachment_commands,_site_check_fields,_site_line_defaults,_site_skill_values |

### `_site_line_defaults`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:264 | Không | - | - | - | - | - | - | ref resume_line_types[fname] |

### `_site_link_line_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:345 | Không | - | res_id, res_model | - | - | - | - | - |

### `_site_link_unclaimed_applications`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:224 | Không | - | email_from, partner_id | - | - | - | - | gọi _site_unclaimed_applications |

### `_site_prepare_create_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:132 | Không | - | - | - | - | 2 | Please choose a published job.; Please enter your phone number.; Please enter your full name.; Please enter your email address.; You have already applied for this job. | gọi _site_check_fields |

### `_site_prepare_other_person_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:188 | Không | - | - | - | - | 1 | Please enter the phone number of every team member.; Each team member needs a different phone number. | gọi _site_check_fields,_site_prepare_create_vals |

### `_site_prepare_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:253 | Không | - | attachment_ids, fname | - | - | - | Unsupported change on the attachments. | gọi _site_attachment_commands,_site_line_commands |

### `_site_skill_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:282 | Không | - | - | - | - | 1 | - | - |

### `_site_stage_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:101 | Không | - | - | - | - | 3 | - | - |

### `_site_unclaimed_applications`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:209 | Không | - | - | - | - | 1 | - | - |

### `_site_update_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_site | Tùy chỉnh Xboss | models/hr_applicant.py:87 | Không | - | - | - | - | 1 | You can only change your own application.; This application is closed (hired or not selected); its information can no longer be changed. | gọi _site_check_fields |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:557 | Có | 2/0 | - | - | - | - | - | ref hr_recruitment.mt_applicant_stage_changed |

### `_update_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:238 | Không | - | - | - | - | - | f'Error updating document: {e}' | gọi write |

### `action_applications_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:513 | Không | - | - | - | - | - | - | mở self._name; gọi _get_similar_applicants_domain |

### `action_copy_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1381 | Không | - | res_id | tạo hr.applicant | - | - | - | message_post; mở hr.applicant; gọi _prepare_applicant_vals_copy |

### `action_open_applicant_document_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1296 | Không | - | - | - | - | - | - | - |

### `action_open_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:494 | Không | - | - | - | - | - | - | ref hr_recruitment.ir_attachment_view_search_inherit_hr_recruitment,hr_recruitment.ir_attachment_hr_recruitment_list_view; mở ir.attachment |

### `action_open_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:531 | Không | - | - | - | - | - | - | mở hr.employee |

### `action_open_employee_plan_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1188 | Không | - | - | - | - | - | - | - |

### `action_print_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:11 | Không | - | - | - | - | - | - | - |

### `action_send_ai_extract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:49 | Không | - | extract_state, extract_status | - | - | - | No text could be read from this CV. Please use a text PDF or DOCX file.; The AI did not return CV information. Please try again.; No usable applicant information was found in this CV.; The AI did not  | - |

### `action_send_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:31 | Không | - | - | - | - | - | - | ref xb_hr_recruitment_survey.mail_template_assess_applicant_invite; mở survey.invite |

### `action_send_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:733 | Không | - | - | - | - | - | - | mở applicant.send.mail |

### `action_send_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_survey | Chuẩn Odoo | models/hr_applicant.py:34 | Không | - | partner_id | tạo res.partner | - | 1 | Please provide an applicant name. | ref hr_recruitment_survey.mail_template_applicant_interview_invite; mở survey.invite |

### `action_show_offers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_applicant.py:67 | Không | - | res_id, views | - | - | - | - | - |

### `action_show_proposed_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_salary | Tùy chỉnh Xboss | models/hr_applicant.py:47 | Không | - | res_id, views | - | - | - | - | gọi _check_interviewer_access |

### `action_take_assessment_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | models/hr_applicant.py:18 | Không | - | - | - | - | - | - | - |

### `action_view_employee_reclassify`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:987 | Không | - | - | - | - | - | You are not allow to view the reclassify | - |

### `archive_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:698 | Không | - | - | - | - | - | - | mở applicant.get.refuse.reason |

### `choose_employee_back_to_work`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1175 | Không | - | - | - | - | - | - | - |

### `create_contract_from_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1001 | Không | - | - | tạo hr.contract | - | - | Please create an Employee to continue!; Unable to determine the type of contract for this applicant.; Please add date receive job for the applicant. | gọi _get_contract_create_vals |

### `create_employee_reclassify`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:869 | Không | - | - | - | - | 1 | Can't find reclassify type; Missing date receive job | ref xb_hr_reclassify.hr_reclassify_employee_form_reclassify |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1211 | Có | 0/5 | company, company_contact, contract, hr_department_legal_name, hr_department_legal_name_short, management_info, probation, probation_info, salary_bracket, salary_gap | - | - | 7 | - | gọi _get_company |

### `extract_edu_certificate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:248 | Không | - | - | - | - | - | - | gọi _append_cv_resume_line,_cv_resume_date_value,_cv_resume_period_description,find_degree,find_major,find_university |

### `extract_experience`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:296 | Không | - | - | - | - | - | - | gọi _append_cv_resume_line,_cv_resume_date_value,_cv_resume_period_description |

### `extract_skill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:429 | Không | - | - | - | - | - | - | - |

### `extract_skill_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:401 | Không | - | - | - | - | - | - | gọi extract_skill |

### `find_degree`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:456 | Không | - | - | - | - | - | - | - |

### `find_major`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:472 | Không | - | - | - | - | - | - | - |

### `find_university`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_extract | Tùy chỉnh Xboss | models/hr_applicant.py:463 | Không | - | - | tạo hr.university | - | - | - | - |

### `get_applicant_gender`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:551 | Không | - | - | - | - | - | - | - |

### `get_empty_list_help`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:426 | Có | 3/0 | - | - | - | - | - | - |

### `get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:451 | Có | 1/0 | - | - | - | - | - | ref hr_recruitment.hr_applicant_view_form_interviewer |

### `get_viin_sankey_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_sankey | Tùy chỉnh Xboss | models/hr_applicant.py:59 | Không | - | - | - | 1 | 1 | - | - |

### `get_workflow_signing_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:704 | Không | - | - | - | - | - | - | - |

### `hook_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_sankey | Tùy chỉnh Xboss | models/hr_applicant.py:55 | Không | - | - | - | - | - | - | gọi hook_stage_chain_for_applicant_conversion |

### `hook_stage_chain_for_applicant_conversion`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_sankey | Tùy chỉnh Xboss | models/hr_applicant.py:28 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:116 | Có | 0/2 | - | - | 2 | - | - | - |

### `onchange_employee_id`
Decorator: `api.onchange('emp_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:1101 | Không | - | advantage_ids, email_from, partner_mobile, partner_name, salary_proposed, former_amount | - | - | 1 | - | - |

### `reset_applicant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:709 | Không | - | refuse_reason_id, stage_id | - | - | - | - | - |

### `send_mail_manually`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_applicant.py:963 | Không | - | default_applicant_id, default_email_cc, default_email_layout_xmlid, default_model, default_multi_email_recruitment, default_template_id | - | - | - | Configure the email template in the previous stage before proceeding. | - |

### `toggle_active`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_applicant.py:725 | Có | 1/3 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_hcm_recruitment | models/hr_applicant.py:49 | `HrApplicantSkills` | `_update_employee_from_applicant` | `_update_employee_from_applicant` | hr.applicant |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_job_applications | Applications | kanban,tree,form,graph,calendar,pivot,activity | - | {'search_default_job_id': [active_id], 'default_job_id': active_id, 'search_default_stage':1,'dialog_size':'medium'} | hr_recruitment |
| action_hr_applicant_new | - | form | - | {'default_job_id': active_id} | hr_recruitment |
| crm_case_categ0_act_job | Applications | kanban,tree,form,pivot,graph,calendar,activity | - | {'search_default_stage':1} | hr_recruitment |
| hr_applicant_action_from_department | New Applications | kanban,tree,form,graph,calendar,pivot | [('stage_id.sequence','<=','1')] | {             'search_default_department_id': active_id,             'default_department_id': active_id} | hr_recruitment |
| hr_applicant_action_analysis | Recruitment Analysis | graph,pivot | - | {'search_default_creation_month': 1, 'search_default_job': 2} | hr_recruitment |
| action_hr_recruitment_report_filtered_department | Recruitment Analysis | graph,pivot | - | {             'search_default_department_id': [active_id],             'default_department_id': active_id} | hr_recruitment |
| action_hr_recruitment_report_filtered_job | Recruitment Analysis | graph,pivot | - | {             'search_default_creation_month': 1,             'search_default_job_id': [active_id],             'default_job_id': active_id} | hr_recruitment |
| action_hr_job_new_application | New Application | form | - | {'search_default_job_id': [active_id], 'default_job_id': active_id} | hr_recruitment |
| crm_case_categ0_act_job_special | Applications (special) | kanban,tree,form,pivot,graph,calendar,activity | [('is_internal_manager_process', '=', False), ('is_internal', '=', True)] | {'default_is_internal': True} | cc1_hcm_recruitment |
| crm_case_categ0_act_job_special_manager_process | Applications (special manager process) | kanban,tree,form,pivot,graph,calendar,activity | [('is_internal_manager_process', '=', True), ('is_internal', '=', True)] | {'default_is_internal_manager_process': True, 'default_is_internal': True, 'create': False} | cc1_hcm_recruitment |
| action_site_applicant | Applicants | kanban,tree,form,pivot,graph,calendar,activity | [('is_site', '=', True)] | {'default_is_internal': False} | cc1_hr_site |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_crm_case_categ_all_app | All Applications | menu_crm_case_categ0_act_job | - | hr_recruitment |
| hr_applicant_report_menu | Recruitment Analysis | report_hr_recruitment | - | hr_recruitment |
| menu_crm_case_categ_all_app_special | Applications (special) | hr_recruitment.menu_crm_case_categ0_act_job | - | cc1_hcm_recruitment |
| menu_crm_case_categ_all_app_special_manager_process | Applications (special manager process) | hr_recruitment.menu_crm_case_categ0_act_job | - | cc1_hcm_recruitment |
| menu_site_applicant | - | menu_site_recruitment | - | cc1_hr_site |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_print_thong_tin_ung_vien | Thông tin ứng viên | controller | thong_tin_ung_vien | - | cc1_hcm_recruitment |
| action_print_phieu_ung_tuyen_noi_bo | Phiếu ứng tuyển nội bộ | controller | phieu_ung_tuyen_noi_bo | - | cc1_hcm_recruitment |
| action_print_phieu_duyet_luong | Phiếu duyệt lương | controller | phieu_duyet_luong_ung_vien | - | cc1_hcm_recruitment |
| action_print_cc1_thay_doi_tinh_trang_nhan_su | Phiếu thay đổi tình trạng nhân sự | controller | cc1_thay_doi_tinh_trang_nhan_su | - | cc1_hcm_recruitment |
| action_print_cc1_thu_moi_nhan_viec | Thư mời nhận việc | controller | cc1_thu_moi_nhan_viec | - | cc1_hcm_recruitment |
| action_print_cc1_danh_muc_ho_so_nhan_viec | Danh mục hồ sơ nhận việc | controller | cc1_danh_muc_ho_so_nhan_viec | - | cc1_hcm_recruitment |
| action_report_form_applicant_info_qr_code | QR Code Form for Applicant Information | qweb-html | cc1_hcm_recruitment.report_form_applicant_info_qr_code | - | cc1_hcm_recruitment |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_ocr_validate | Recruitment OCR: Validate CV | 1 days | True | model._cron_validate() | xb_hr_recruitment_extract |
| ir_cron_check_applicant_overdue | HR Applicant: Send Reminder Email for Approval | 12 hours | True | model._check_applicant_overdue() | cc1_hcm_recruitment |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_applicant_send_mail | Send Email | code | hr_recruitment.model_hr_applicant | hr_recruitment |
| ir_actions_server_refuse_applicant | Refuse | code | hr_recruitment.model_hr_applicant | hr_recruitment |
| ir_actions_server_digitize_cv | Digitize document | code | hr_recruitment.model_hr_applicant | xb_hr_recruitment_extract |
| action_send_email_thong_bao_ung_vien_chap_nhan_offer | [TB] Ứng viên chấp nhận offer | code | - | cc1_hcm_recruitment |
| action_share_applicant | Share Applicant | code | - | cc1_hcm_recruitment |
| action_server_create_interview_survey | Create Interview Survey | code | - | cc1_hcm_recruitment_survey |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_data_applicant_refuse | Recruitment: Refuse | Your Job Application: {{ object.job_id.name }} | {{ (not object.partner_id and object.email_from or '') }} | {{ object.partner_id.id or '' }} | hr_recruitment |
| email_template_data_applicant_interest | Recruitment: Interest | Your Job Application: {{ object.job_id.name }} | {{ (not object.partner_id and object.email_from or '') }} | {{ object.partner_id.id or '' }} | hr_recruitment |
| email_template_data_applicant_congratulations | Recruitment: Application Acknowledgement | Your Job Application: {{ object.job_id.name }} | {{ (not object.partner_id and object.email_from or '') }} | {{ object.partner_id.id or '' }} | hr_recruitment |
| email_template_data_applicant_not_interested | Recruitment: Not interested anymore | Your Job Application: {{ object.job_id.name }} | {{ (not object.partner_id and object.email_from or '') }} | {{ object.partner_id.id or '' }} | hr_recruitment |
| mau_mail_thu_phan_hoi_thong_tin_uv_ung_tuyen | Ứng viên: Thư phản hồi thông tin ứng viên ứng tuyển | Cảm ơn bạn đã ứng tuyển vào {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }}! | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_moi_pv_chuyen_mon_1 | Ứng viên: Thư mời phỏng vấn chuyên môn 1 (có bài test) | Thư mời phỏng vấn từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_moi_pv_chuyen_mon_1_noi_bo | Ứng viên: Thư mời phỏng vấn chuyên môn 1 - nội bộ | Thư mời phỏng vấn từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_moi_pv_chuyen_mon_2 | Ứng viên: Thư mời phỏng vấn chuyên môn 2, 3 | Thư mời phỏng vấn vòng 2 từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_moi_pv_chuyen_mon_2_noi_bo | Ứng viên: Thư Mời Phỏng Vấn Chuyên Môn 2 - Nội Bộ | Thư mời phỏng vấn từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_cam_on_ung_vien_khong_dat | Ứng viên: Thư cảm ơn (ứng viên không đạt) | Thư cảm ơn từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_cam_on_ung_vien_offer_khong_thanh_cong | Ứng viên: Thư cảm ơn (ứng viên sau khi offer không thành công) | Thư cảm ơn từ {{ object._get_company().partner_id.sudo().short_code or object._get_company().name }} | {{ object.email_from }} | - | cc1_hcm_recruitment |
| cc1_thu_moi_nhan_viec | Ứng viên: Thư mời nhận việc | Thư mời nhận việc | {{ object.email_from }} | - | cc1_hcm_recruitment |
| email_temlate_send_department_invite_to_interview | Ứng viên: Thư mời phòng ban phỏng vấn | Thư mời phỏng vấn | {{ ', '.join([partner.email_normalized or '' for partner in (object.interviewer_ids + (object.manager_id.sudo().user_id or object.department_id.sudo().manager_id.user_id)).mapped('partner_id')]) }} | - | cc1_hcm_recruitment |
| email_template_applicant_remind_approve | Ứng viên: Email nhắc nhở phê duyệt | [Phê duyệt] Hồ sơ Ứng viên {{ object.name }} | {{ ctx.get('user').email_formatted if ctx.get('user') else '' }} | - | cc1_hcm_recruitment |
| email_template_thong_bao_ung_vien_chap_nhan_offer | Ứng viên: Thông báo ứng viên chấp nhận offer | {{ ' - '.join(filter(None, ['Thông tin ứng viên đã nhận offer', object.partner_name, object.job_id.name])) }} | {{ object._get_company().hr_department_id.sudo().manager_id.work_email or '' }} | - | cc1_hcm_recruitment |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_applicant_comp_rule | Applicant multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr_recruitment |
| hr_applicant_interviewer_rule | Applicant Interviewer | [             '\|',                 ('job_id.interviewer_ids', 'in', user.id),                 ('interviewer_ids', 'in', user.id),         ] | ['hr_recruitment.group_hr_recruitment_interviewer'] | {'create': 'False', 'unlink': 'False'} | hr_recruitment |
| hr_applicant_user_rule | User: All Applicants | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_user'] | - | hr_recruitment |
| hr_applicant_rule_for_follower | Applicant Followers | [['message_partner_ids', 'in', [user.partner_id.id]]] | ['base.group_user'] | {'read': '1', 'write': '1', 'create': '0', 'unlink': '0'} | xb_hr_recruitment |
| property_rule_hr_applicant_recruitment_request_user | Personal HR Applicants Recruitment Request Rule | ['\|',('request_id','=',False),('request_id.user_id','=',user.id)] | ['xb_hr_recruitment_request.group_user'] | - | xb_hr_recruitment_request |
| property_rule_hr_applicant_group_base_user | HR Applicant Base Group User Rule | ['\|', '\|', ('approval_id.employee_id.user_id','=',user.id),                                         ('department_id.manager_id.user_id','=',user.id),                                         ('job_id | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_recruitment_approval |
| property_rule_hr_applicant_recruitment_user | HR Applicant Recruitment Officer | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_user'] | - | xb_hr_recruitment_approval |
| applicant_rule_for_normal_recruiter | Applicant: Recruiter | ['\|', ('user_id', '=', user.id), ('create_uid', '=', user.id)] | ['hr_recruitment.group_hr_recruitment_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_hcm_recruitment |
| hr_applicant_rule_site_candidate | Site candidate: own applications | [('partner_id', '=', user.partner_id.id)] | ['group_site_candidate'] | - | cc1_hr_site |
| hr_applicant_rule_site_parent | Site candidate: applications sent with own application | [('site_parent_id.partner_id', '=', user.partner_id.id)] | ['group_site_candidate'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_site |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_hr_recruitment_interviewer` | RW-- | hr_recruitment |
| `group_hr_recruitment_user` | RWCD | hr_recruitment |
| `xb_hr_recruitment_request.group_user` | RWCD | xb_hr_recruitment_request |
| `hr_recruitment.group_hr_recruitment_manager` | RWCD | xb_hr_recruitment_request |
| `base.group_user` | R--- | xb_hr_recruitment_approval |
| `group_site_candidate` | R--- | cc1_hr_site |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_interviewer` | Interviewer | base.group_user |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.group_hr_recruitment_manager` | Administrator | group_hr_recruitment_user, mail.group_mail_template_editor |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `hr_recruitment_survey.hr_recruitment.group_hr_recruitment_interviewer` | - | survey.group_survey_user |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
| `cc1_hr_site.group_site_candidate` | Site candidate | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_hcm_recruitment/models/hr_applicant.py:327 _inverse_partner_email | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hcm_recruitment/models/hr_applicant.py:374 action_makeMeeting | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hcm_recruitment/models/hr_applicant.py:960 _track_template | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_hr_recruitment_sankey/models/hr_applicant.py:59 get_viin_sankey_data | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | cc1_hcm_recruitment/models/hr_applicant.py:49 | Gán thay hàm HrApplicantSkills._update_employee_from_applicant = _update_employee_from_applicant: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:327 _inverse_partner_email | Tham chiếu cứng: cc1_hcm_recruitment.res_partner_type_applicant |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:374 action_makeMeeting | Tham chiếu cứng: hr_recruitment.categ_meet_interview |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1255 message_new | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1255 message_new | Tham chiếu cứng: cc1_hcm_recruitment.utm_source_email |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:797 create_employee_from_applicant | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:384 create_employee_from_applicant | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment/models/hr_applicant.py:10 _get_default_probation_rate | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_sankey/models/hr_applicant.py:59 get_viin_sankey_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_extract/models/hr_applicant.py:120 _get_chatgpt_response | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_recruitment_extract/models/hr_applicant.py:387 extract_resume | Tham chiếu cứng: hr_skills.resume_type_education, hr_skills.resume_type_experience |
| env_ref | Trung bình | cc1_hr_recruitment_extract/models/hr_applicant.py:8 extract_resume | Tham chiếu cứng: cc1_hcm_recruitment.resume_type_external_certificate |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1239 _update_info_from_recruitment_email | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_miner/models/hr_applicant.py:37 _get_published_recruitment_request | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_recruitment_survey/models/hr_applicant.py:31 action_send_assessment_survey | Tham chiếu cứng: xb_hr_recruitment_survey.mail_template_assess_applicant_invite |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:513 _get_interview_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:559 _get_applicant_management_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:635 _get_internal_salary_gap_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:869 create_employee_reclassify | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:869 create_employee_reclassify | Tham chiếu cứng: xb_hr_reclassify.hr_reclassify_employee_form_reclassify |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:929 _send_mail_to_applicant | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1084 _check_applicant_overdue | Tham chiếu cứng: cc1_hcm_recruitment.email_template_applicant_remind_approve |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1101 onchange_employee_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1211 custom_report | Chạy quyền hệ thống (7 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1336 _prepare_applicant_vals_copy | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment/models/hr_applicant.py:1336 _prepare_applicant_vals_copy | Tham chiếu cứng: cc1_hcm_recruitment.utm_source_ecosystem |
| sudo | Trung bình | cc1_hcm_recruitment_survey/models/hr_applicant.py:40 _generate_interview_survey | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm_recruitment_survey/models/hr_applicant.py:55 _send_assessment_survey | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hcm_recruitment_survey/models/hr_applicant.py:55 _send_assessment_survey | Tham chiếu cứng: xb_hr_recruitment_survey.mail_template_assess_applicant_invite |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:87 _site_update_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:101 _site_stage_history | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:132 _site_prepare_create_vals | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:172 _site_create_applications | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:188 _site_prepare_other_person_vals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:209 _site_unclaimed_applications | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:238 _site_guest_apply | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_hr_site/models/hr_applicant.py:264 _site_line_defaults | Tham chiếu cứng: resume_line_types[fname] |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:282 _site_skill_values | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:295 _site_line_commands | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:356 _site_candidate_user | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_site/models/hr_applicant.py:360 _site_create_hired_user | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _get_employee_create_vals | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_recruitment, xb_hr_recruitment_skills_resume, cc1_hcm_recruitment, cc1_hr_site); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| todo_debug | Thấp | xb_hr_recruitment_survey/models/hr_applicant.py:31 action_send_assessment_survey | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_applicant.py:10 | Trường salary_offer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary/models/hr_applicant.py:12 | Trường proposed_contracts không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment/models/hr_applicant.py:31 | Trường contract_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_sankey/models/hr_applicant.py:9 | Trường application_status_store không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_extract/models/hr_applicant.py:24 | Trường address không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:170 | Trường status_change không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:191 | Trường access_token không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:202 | Trường skill_computer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:205 | Trường skill_language_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:209 | Trường resume_line_experience_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:212 | Trường resume_line_project_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:215 | Trường resume_line_education_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:218 | Trường resume_line_certificate_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:231 | Trường permanent_district_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:250 | Trường temporary_district_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:265 | Trường reclassify_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:288 | Trường log_workflow_trans_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:290 | Trường other_source không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:291 | Trường cc1_training_courses không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:292 | Trường cc1_driving_force không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:316 | Trường notify_handler_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_applicant.py:320 | Trường document_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment_form/models/hr_applicant.py:7 | Trường relative_emergency_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment_form/models/hr_applicant.py:9 | Trường relative_family_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment_form/models/hr_applicant.py:11 | Trường relative_worked_cc1_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_site/models/hr_applicant.py:13 | Trường is_site không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_site/models/hr_applicant.py:14 | Trường site_parent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_site/models/hr_applicant.py:15 | Trường site_parent_name không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_site/models/hr_applicant.py:16 | Trường site_child_ids không có trên view nào đã quét |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:410 _compute_department | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:416 _compute_user | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:327 _inverse_partner_email | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:915 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:921 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:374 action_makeMeeting | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment_survey/models/hr_applicant.py:79 action_makeMeeting | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:960 _track_template | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_recruitment_miner/models/hr_applicant.py:11 message_new | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:1255 message_new | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:797 create_employee_from_applicant | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_site/models/hr_applicant.py:384 create_employee_from_applicant | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_recruitment/models/hr_applicant.py:61 _get_employee_create_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_recruitment_skills_resume/models/hr_applicant.py:9 _get_employee_create_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment/models/hr_applicant.py:717 _get_employee_create_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_site/models/hr_applicant.py:378 _get_employee_create_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_recruitment_survey/models/hr_applicant.py:56 action_print_survey | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm_recruitment_survey/models/hr_applicant.py:32 action_print_survey | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_recruitment_extract/data/ir_cron_data.xml | Cron Recruitment OCR: Validate CV (1 days) |
| cron | Thông tin | cc1_hcm_recruitment/data/ir_cron_data.xml | Cron HR Applicant: Send Reminder Email for Approval (12 hours) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_website_recruitment
