# Hồ sơ kỹ thuật: `hr.appraisal`

Mô tả: Employee Appraisal  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee Appraisal, _order=state desc, id desc, _rec_name=employee_id

## Số liệu

- Trường: 80 (Xboss 80, chuẩn bị sửa 0)
- Hàm: 75 (ghi đè hàm chuẩn 0, ghi đè không gọi super 12)
- Nút: 12 (Xboss 12); báo cáo 2; cron 0; record rule 6
- Phát hiện: {'Cao': 13, 'Trung bình': 36, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_appraisal | Tùy chỉnh Xboss | define | models/hr_appraisal.py:13 |
| xb_hr_appraisal_skills | Tùy chỉnh Xboss | extend | models/hr_skills.py:7 |
| xb_hr_appraisal_survey | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:4 |
| cc1_appraisal_survey_base | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:4 |
| cc1_hr_evaluation | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:4 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:15 |
| cc1_pa_kpi | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:4 |
| cc1_pa_survey | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:8 |
| cc1_pa_kpi_toppion | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:6 |
| hotfix_cc1_pa_kpi_toppion | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:6 |
| hotfix_cc1_pa_kpi_toppion_2 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:6 |
| hotfix_cc1_pa_kpi_toppion_7 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |
| hotfix_cc1_pa_kpi_toppion_8 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |
| hotfix_cc1_pa_kpi_toppion_3 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:6 |
| hotfix_cc1_pa_kpi_toppion_9 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:12 |
| hotfix_cc1_pa_kpi_toppion_10 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |
| hotfix_cc1_pa_kpi_toppion_4 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |
| hotfix_cc1_pa_kpi_toppion_5 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |
| hotfix_cc1_pa_kpi_toppion_6 | Tùy chỉnh Xboss | extend | models/hr_appraisal.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_appraisal:29 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | _get_default_employee | - | hr.employee | xb_hr_appraisal:30 | - |
| Employee User | `employee_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.user_id` | res.users | xb_hr_appraisal:33 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id` | res.company | xb_hr_appraisal:34 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_id` (lưu) | hr.department | xb_hr_appraisal:35 | - |
| - | `image_128` | Image | Tùy chỉnh Xboss | - | - | - | related `employee_id.image_128` | - | xb_hr_appraisal:37 | - |
| - | `image_1920` | Image | Tùy chỉnh Xboss | - | - | - | related `employee_id.image_1920` | - | xb_hr_appraisal:38 | - |
| - | `avatar_128` | Image | Tùy chỉnh Xboss | - | - | - | related `employee_id.avatar_128` | - | xb_hr_appraisal:39 | - |
| - | `avatar_1920` | Image | Tùy chỉnh Xboss | - | - | - | related `employee_id.avatar_1920` | - | xb_hr_appraisal:40 | - |
| - | `last_appraisal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.last_appraisal_id` | hr.appraisal | xb_hr_appraisal:41 | - |
| - | `last_appraisal_date` | Date | Tùy chỉnh Xboss | - | - | - | related `employee_id.last_appraisal_date` | - | xb_hr_appraisal:42 | - |
| - | `employee_appraisal_count` | Integer | Tùy chỉnh Xboss | - | - | - | related `employee_id.appraisal_count` | - | xb_hr_appraisal:43 | - |
| - | `uncomplete_goals_count` | Integer | Tùy chỉnh Xboss | - | - | - | related `employee_id.uncomplete_goals_count` | - | xb_hr_appraisal:44 | - |
| - | `employee_feedback_template` | Html | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.appraisal_employee_feedback_template | compute `_compute_feedback_templates` | - | xb_hr_appraisal:45 | - |
| - | `manager_feedback_template` | Html | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.appraisal_manager_feedback_template | compute `_compute_feedback_templates` | - | xb_hr_appraisal:46 | - |
| Appraisal Date | `date_close` | Date | Tùy chỉnh Xboss | True | - | lambda self: datetime.date.today() + relativedelta(months=+1) | - | - | xb_hr_appraisal:48 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | - | new | - | `new` = To Confirm; `pending` = Pending; `submitted` = Submitted; `confirmed` = Confirmed; `done` = Done; `cancel` = Cancelled | xb_hr_appraisal:51 | cc1_pa |
| - | `manager_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_appraisal:58 | - |
| Manager Users | `manager_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_manager_rights` | res.users | xb_hr_appraisal:62 | - |
| Meetings | `meeting_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | calendar.event | xb_hr_appraisal:63 | - |
| Meeting Count | `meeting_count_display` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_meeting_count` | - | xb_hr_appraisal:64 | - |
| Final Interview | `date_final_interview` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_final_interview` | - | xb_hr_appraisal:65 | - |
| - | `is_manager` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_manager_rights` | - | xb_hr_appraisal:66 | - |
| - | `employee_autocomplete_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_manager_rights` | hr.employee | xb_hr_appraisal:67 | - |
| Waiting Feedback from Employee/Managers | `waiting_feedback` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_waiting_feedback` | - | xb_hr_appraisal:68 | - |
| - | `employee_feedback` | Html | Tùy chỉnh Xboss | - | False | - | compute `_compute_employee_feedback` (lưu) | - | xb_hr_appraisal:70 | - |
| - | `show_employee_feedback_full` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_employee_feedback_full` | - | xb_hr_appraisal:71 | - |
| - | `manager_feedback` | Html | Tùy chỉnh Xboss | - | False | - | compute `_compute_manager_feedback` (lưu) | - | xb_hr_appraisal:72 | - |
| - | `show_manager_feedback_full` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_manager_feedback_full` | - | xb_hr_appraisal:73 | - |
| Employee Feedback Published | `employee_feedback_published` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_appraisal:74 | - |
| Manager Feedback Published | `manager_feedback_published` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_appraisal:75 | - |
| - | `can_see_employee_publish` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_buttons_display` | - | xb_hr_appraisal:76 | - |
| - | `can_see_manager_publish` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_buttons_display` | - | xb_hr_appraisal:77 | - |
| Final Rating | `assessment_note` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal.note | xb_hr_appraisal:78 | - |
| Private Note | `note` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:79 | - |
| - | `appraisal_plan_posted` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:80 | - |
| Properties | `appraisal_properties` | Properties | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:81 | - |
| Skills | `skill_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal.skill | xb_hr_appraisal_skills:10 | cc1_pa |
| Asked Feedback | `employee_feedback_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_appraisal_survey:7 | - |
| - | `survey_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | survey.survey | xb_hr_appraisal_survey:8 | - |
| - | `completed_survey_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_completed_survey_count` | - | xb_hr_appraisal_survey:9 | - |
| - | `total_survey_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_survey_count` | - | xb_hr_appraisal_survey:10 | - |
| - | `employee_assessment_note_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_assessment_note_result` (lưu) | hr.appraisal.note | cc1_appraisal_survey_base:7 | - |
| - | `assessment_note_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_assessment_note_result` (lưu) | hr.appraisal.note | cc1_appraisal_survey_base:8 | - |
| Indicator Period From | `indicator_date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_evaluation:7 | - |
| Indicator Period To | `indicator_date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_evaluation:8 | - |
| - | `indicator_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_indicator_score` (lưu) | - | cc1_hr_evaluation:9 | - |
| - | `self_indicator_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_self_indicator_score` (lưu) | - | cc1_hr_evaluation:10 | - |
| Has Indicator | `has_indicator` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | cc1_hr_evaluation:11 | - |
| - | `kpi_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_kpi_score` (lưu) | - | cc1_pa:18 | - |
| - | `capacity_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_capacity_score` (lưu) | - | cc1_pa:19 | - |
| - | `pa_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pa_score` (lưu) | - | cc1_pa:20 | - |
| - | `employee_kpi_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_kpi_score` (lưu) | - | cc1_pa:21 | - |
| - | `employee_capacity_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_capacity_score` (lưu) | - | cc1_pa:22 | - |
| - | `employee_pa_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_pa_score` (lưu) | - | cc1_pa:23 | - |
| Indirect Manager | `indirect_manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_indirect_manager_id` (lưu) | hr.employee | cc1_pa:24 | - |
| Is Indirect Manager | `is_indirect_manager` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_indirect_manager` | - | cc1_pa:25 | - |
| - | `kpi_assessment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | kpi.result | cc1_pa:26 | - |
| - | `key_capacity_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.skill | cc1_pa:27 | - |
| Roadmap  | `proposed_roadmap` | Selection | Tùy chỉnh Xboss | - | - | continue_current | - | `continue_current` = Continue working in the current position; `current_position_new_dept` = Working in the current position but changing to a different Department/Division; `same_level_new_position`  | cc1_pa:28 | - |
| - | `proposed_job_position` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:49 | - |
| - | `proposed_department` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:50 | - |
| - | `proposed_job_change_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:51 | - |
| - | `proposed_content` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:52 | - |
| - | `proposed_manager_content` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:53 | - |
| - | `solution_manager` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:54 | - |
| - | `deadline_direct_manager` | Date | Tùy chỉnh Xboss | True | - | - | - | - | cc1_pa:55 | - |
| - | `deadline_indirect_manager` | Date | Tùy chỉnh Xboss | True | - | - | - | - | cc1_pa:56 | - |
| - | `is_processing` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_processing` | - | cc1_pa:57 | - |
| Technical Skills | `technical_skill_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal.skill | cc1_pa:60 | - |
| - | `self_technical_skill_pass_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_technical_skill_pass_count` (lưu) | - | cc1_pa:61 | - |
| - | `self_technical_skill_need_improve_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_technical_skill_pass_count` (lưu) | - | cc1_pa:62 | - |
| - | `self_technical_skill_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_technical_skill_pass_count` (lưu) | - | cc1_pa:63 | - |
| - | `technical_skill_pass_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_technical_skill_pass_count` (lưu) | - | cc1_pa:64 | - |
| - | `technical_skill_need_improve_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_technical_skill_pass_count` (lưu) | - | cc1_pa:65 | - |
| - | `technical_skill_score` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_technical_skill_pass_count` (lưu) | - | cc1_pa:66 | - |
| - | `has_kpi_assessment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_kpi_assessment` | - | cc1_pa:68 | - |
| - | `has_capacity_assessment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_capacity_assessment` | - | cc1_pa:69 | - |
| - | `employee_feedback_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_feedback_text` | - | cc1_pa_survey:11 | - |
| - | `manager_feedback_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_manager_feedback_text` | - | cc1_pa_survey:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_appraisal |
| `assessment_note_id` | compute | ['pa_score', 'technical_skill_score'] | cc1_pa |
| `avatar_128` | related | employee_id.avatar_128 | - |
| `avatar_1920` | related | employee_id.avatar_1920 | - |
| `can_see_employee_publish` | compute | ['uid', 'employee_id', 'manager_ids'] | xb_hr_appraisal |
| `can_see_manager_publish` | compute | ['uid', 'employee_id', 'manager_ids'] | xb_hr_appraisal |
| `capacity_score` | compute | ['skill_ids.self_assessment_level_id', 'skill_ids.skill_level_id'] | cc1_pa |
| `company_id` | related | employee_id.company_id | - |
| `completed_survey_count` | compute | ['survey_ids', 'survey_ids.user_input_ids.state'] | xb_hr_appraisal_survey |
| `date_close` | field_default | lambda self: datetime.date.today() + relativedelta(months=+1) | xb_hr_appraisal |
| `date_final_interview` | compute | ['uid', 'meeting_ids.start'] | xb_hr_appraisal |
| `department_id` | action_context | active_id | xb_hr_appraisal hr_appraisal_action_from_department |
| `department_id` | onchange | ['employee_id'] | xb_hr_appraisal _onchange_employee_id |
| `department_id` | compute | ['employee_id'] | xb_hr_appraisal |
| `employee_appraisal_count` | related | employee_id.appraisal_count | - |
| `employee_assessment_note_id` | compute | ['employee_pa_score', 'self_technical_skill_score'] | cc1_pa |
| `employee_autocomplete_ids` | compute | ['uid', 'manager_ids', 'employee_id', 'employee_id.parent_id'] | xb_hr_appraisal |
| `employee_capacity_score` | compute | ['skill_ids.self_assessment_level_id', 'skill_ids.skill_level_id'] | cc1_pa |
| `employee_feedback` | compute | ['department_id'] | xb_hr_appraisal |
| `employee_feedback_published` | field_default | True | xb_hr_appraisal |
| `employee_feedback_template` | field_default | lambda self: self.env.company.appraisal_employee_feedback_template | xb_hr_appraisal |
| `employee_feedback_template` | compute | ['department_id', 'company_id'] | xb_hr_appraisal |
| `employee_feedback_text` | compute | ['employee_feedback'] | cc1_pa_survey |
| `employee_id` | field_default | _get_default_employee | xb_hr_appraisal |
| `employee_id` | action_context | active_id | xb_hr_appraisal open_view_hr_appraisal_tree2 |
| `employee_kpi_score` | compute | ['kpi_assessment_ids.total_score', 'kpi_assessment_ids.total_score_employee'] | cc1_pa |
| `employee_pa_score` | compute | ['kpi_score', 'capacity_score', 'employee_kpi_score', 'employee_capacity_score'] | cc1_pa |
| `employee_user_id` | related | employee_id.user_id | - |
| `has_capacity_assessment` | compute | ['skill_ids'] | cc1_pa |
| `has_kpi_assessment` | compute | ['kpi_assessment_ids'] | cc1_pa |
| `image_128` | related | employee_id.image_128 | - |
| `image_1920` | related | employee_id.image_1920 | - |
| `indicator_score` | compute | ['survey_ids.user_input_ids.scoring_percentage', 'survey_ids.user_input_ids.state', 'survey_ids.user_input_ids.partner_id', 'survey_ids.user_id', 'employee_id.user_id', 'manager_ids.user_id'] | cc1_hr_evaluation |
| `indirect_manager_id` | compute | ['manager_ids'] | cc1_pa |
| `is_indirect_manager` | compute | ['manager_ids'] | cc1_pa |
| `is_manager` | compute | ['uid', 'manager_ids', 'employee_id', 'employee_id.parent_id'] | xb_hr_appraisal |
| `is_processing` | compute | - | cc1_pa |
| `kpi_score` | compute | ['kpi_assessment_ids.total_score', 'kpi_assessment_ids.total_score_employee'] | cc1_pa |
| `last_appraisal_date` | related | employee_id.last_appraisal_date | - |
| `last_appraisal_date` | create_override | - | xb_hr_appraisal |
| `last_appraisal_id` | related | employee_id.last_appraisal_id | - |
| `last_appraisal_id` | create_override | - | xb_hr_appraisal |
| `manager_feedback` | compute | ['department_id'] | xb_hr_appraisal |
| `manager_feedback_published` | field_default | True | xb_hr_appraisal |
| `manager_feedback_template` | field_default | lambda self: self.env.company.appraisal_manager_feedback_template | xb_hr_appraisal |
| `manager_feedback_template` | compute | ['department_id', 'company_id'] | xb_hr_appraisal |
| `manager_feedback_text` | compute | ['manager_feedback'] | cc1_pa_survey |
| `manager_ids` | onchange | ['employee_id'] | xb_hr_appraisal _onchange_employee_id |
| `manager_user_ids` | compute | ['uid', 'manager_ids', 'employee_id', 'employee_id.parent_id'] | xb_hr_appraisal |
| `meeting_count_display` | compute | ['lang', 'meeting_ids'] | xb_hr_appraisal |
| `pa_score` | compute | ['kpi_score', 'capacity_score', 'employee_kpi_score', 'employee_capacity_score'] | cc1_pa |
| `proposed_roadmap` | field_default | continue_current | cc1_pa |
| `self_indicator_score` | compute | ['survey_ids.user_input_ids.scoring_percentage', 'survey_ids.user_input_ids.state', 'survey_ids.user_input_ids.partner_id', 'survey_ids.user_id', 'employee_id.user_id'] | cc1_hr_evaluation |
| `self_technical_skill_need_improve_count` | compute | ['technical_skill_ids.self_assessment_level_id', 'technical_skill_ids.self_level_progress', 'technical_skill_ids.self_skill_score', 'technical_skill_ids.self_mark_skill_pass'] | cc1_pa |
| `self_technical_skill_pass_count` | compute | ['technical_skill_ids.self_assessment_level_id', 'technical_skill_ids.self_level_progress', 'technical_skill_ids.self_skill_score', 'technical_skill_ids.self_mark_skill_pass'] | cc1_pa |
| `self_technical_skill_score` | compute | ['technical_skill_ids.self_assessment_level_id', 'technical_skill_ids.self_level_progress', 'technical_skill_ids.self_skill_score', 'technical_skill_ids.self_mark_skill_pass'] | cc1_pa |
| `show_employee_feedback_full` | compute | ['uid', 'employee_id', 'employee_feedback_published'] | xb_hr_appraisal |
| `show_manager_feedback_full` | compute | ['uid', 'manager_ids', 'manager_feedback_published'] | xb_hr_appraisal |
| `state` | field_default | new | cc1_pa |
| `technical_skill_need_improve_count` | compute | ['technical_skill_ids.skill_level_id', 'technical_skill_ids.manager_level_progress', 'technical_skill_ids.manager_skill_score', 'technical_skill_ids.manager_mark_skill_pass'] | cc1_pa |
| `technical_skill_pass_count` | compute | ['technical_skill_ids.skill_level_id', 'technical_skill_ids.manager_level_progress', 'technical_skill_ids.manager_skill_score', 'technical_skill_ids.manager_mark_skill_pass'] | cc1_pa |
| `technical_skill_score` | compute | ['technical_skill_ids.skill_level_id', 'technical_skill_ids.manager_level_progress', 'technical_skill_ids.manager_skill_score', 'technical_skill_ids.manager_mark_skill_pass'] | cc1_pa |
| `total_survey_count` | compute | ['survey_ids'] | xb_hr_appraisal_survey |
| `uncomplete_goals_count` | related | employee_id.uncomplete_goals_count | - |
| `waiting_feedback` | compute | ['employee_feedback_published', 'manager_feedback_published'] | xb_hr_appraisal |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_employee_id` | employee_id | department_id, manager_ids | xb_hr_appraisal/models/hr_appraisal.py:202 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `department_id` | `_compute_department_id` | Có | employee_id | xb_hr_appraisal/models/hr_appraisal.py:84 |
| `employee_feedback_template` | `_compute_feedback_templates` | Không | department_id, company_id | xb_hr_appraisal/models/hr_appraisal.py:155 |
| `manager_feedback_template` | `_compute_feedback_templates` | Không | department_id, company_id | xb_hr_appraisal/models/hr_appraisal.py:155 |
| `manager_user_ids` | `_compute_user_manager_rights` | Không | uid, manager_ids, employee_id, employee_id.parent_id | xb_hr_appraisal/models/hr_appraisal.py:112 |
| `meeting_count_display` | `_compute_meeting_count` | Không | lang, meeting_ids | xb_hr_appraisal/models/hr_appraisal.py:185 |
| `date_final_interview` | `_compute_final_interview` | Không | uid, meeting_ids.start | xb_hr_appraisal/models/hr_appraisal.py:169 |
| `is_manager` | `_compute_user_manager_rights` | Không | uid, manager_ids, employee_id, employee_id.parent_id | xb_hr_appraisal/models/hr_appraisal.py:112 |
| `employee_autocomplete_ids` | `_compute_user_manager_rights` | Không | uid, manager_ids, employee_id, employee_id.parent_id | xb_hr_appraisal/models/hr_appraisal.py:112 |
| `waiting_feedback` | `_compute_waiting_feedback` | Không | employee_feedback_published, manager_feedback_published | xb_hr_appraisal/models/hr_appraisal.py:163 |
| `employee_feedback` | `_compute_employee_feedback` | Có | department_id | xb_hr_appraisal/models/hr_appraisal.py:135 |
| `show_employee_feedback_full` | `_compute_show_employee_feedback_full` | Không | uid, employee_id, employee_feedback_published | xb_hr_appraisal/models/hr_appraisal.py:122 |
| `manager_feedback` | `_compute_manager_feedback` | Có | department_id | xb_hr_appraisal/models/hr_appraisal.py:145 |
| `show_manager_feedback_full` | `_compute_show_manager_feedback_full` | Không | uid, manager_ids, manager_feedback_published | xb_hr_appraisal/models/hr_appraisal.py:129 |
| `can_see_employee_publish` | `_compute_buttons_display` | Không | uid, employee_id, manager_ids | xb_hr_appraisal/models/hr_appraisal.py:93 |
| `can_see_manager_publish` | `_compute_buttons_display` | Không | uid, employee_id, manager_ids | xb_hr_appraisal/models/hr_appraisal.py:93 |
| `completed_survey_count` | `_compute_completed_survey_count` | Không | survey_ids, survey_ids.user_input_ids.state | xb_hr_appraisal_survey/models/hr_appraisal.py:13 |
| `total_survey_count` | `_compute_total_survey_count` | Không | survey_ids | xb_hr_appraisal_survey/models/hr_appraisal.py:24 |
| `employee_assessment_note_id` | `_compute_employee_assessment_note_result` | Có | employee_pa_score, self_technical_skill_score | cc1_pa/models/hr_appraisal.py:140 |
| `assessment_note_id` | `_compute_assessment_note_result` | Có | pa_score, technical_skill_score | cc1_pa/models/hr_appraisal.py:150 |
| `indicator_score` | `_compute_indicator_score` | Có | survey_ids.user_input_ids.scoring_percentage, survey_ids.user_input_ids.state, survey_ids.user_input_ids.partner_id, survey_ids.user_id, employee_id.user_id, manager_ids.user_id | cc1_hr_evaluation/models/hr_appraisal.py:43 |
| `self_indicator_score` | `_compute_self_indicator_score` | Có | survey_ids.user_input_ids.scoring_percentage, survey_ids.user_input_ids.state, survey_ids.user_input_ids.partner_id, survey_ids.user_id, employee_id.user_id | cc1_hr_evaluation/models/hr_appraisal.py:20 |
| `kpi_score` | `_compute_kpi_score` | Có | kpi_assessment_ids.total_score, kpi_assessment_ids.total_score_employee | cc1_pa/models/hr_appraisal.py:118 |
| `capacity_score` | `_compute_capacity_score` | Có | skill_ids.self_assessment_level_id, skill_ids.skill_level_id | cc1_pa/models/hr_appraisal.py:104 |
| `pa_score` | `_compute_pa_score` | Có | kpi_score, capacity_score, employee_kpi_score, employee_capacity_score | cc1_pa/models/hr_appraisal.py:129 |
| `employee_kpi_score` | `_compute_kpi_score` | Có | kpi_assessment_ids.total_score, kpi_assessment_ids.total_score_employee | cc1_pa/models/hr_appraisal.py:118 |
| `employee_capacity_score` | `_compute_capacity_score` | Có | skill_ids.self_assessment_level_id, skill_ids.skill_level_id | cc1_pa/models/hr_appraisal.py:104 |
| `employee_pa_score` | `_compute_pa_score` | Có | kpi_score, capacity_score, employee_kpi_score, employee_capacity_score | cc1_pa/models/hr_appraisal.py:129 |
| `indirect_manager_id` | `_compute_indirect_manager_id` | Có | manager_ids | cc1_pa/models/hr_appraisal.py:236 |
| `is_indirect_manager` | `_compute_is_indirect_manager` | Không | manager_ids | cc1_pa/models/hr_appraisal.py:248 |
| `is_processing` | `_compute_is_processing` | Không | - | cc1_pa/models/hr_appraisal.py:134 |
| `self_technical_skill_pass_count` | `_compute_employee_technical_skill_pass_count` | Có | technical_skill_ids.self_assessment_level_id, technical_skill_ids.self_level_progress, technical_skill_ids.self_skill_score, technical_skill_ids.self_mark_skill_pass | cc1_pa/models/hr_appraisal.py:72 |
| `self_technical_skill_need_improve_count` | `_compute_employee_technical_skill_pass_count` | Có | technical_skill_ids.self_assessment_level_id, technical_skill_ids.self_level_progress, technical_skill_ids.self_skill_score, technical_skill_ids.self_mark_skill_pass | cc1_pa/models/hr_appraisal.py:72 |
| `self_technical_skill_score` | `_compute_employee_technical_skill_pass_count` | Có | technical_skill_ids.self_assessment_level_id, technical_skill_ids.self_level_progress, technical_skill_ids.self_skill_score, technical_skill_ids.self_mark_skill_pass | cc1_pa/models/hr_appraisal.py:72 |
| `technical_skill_pass_count` | `_compute_technical_skill_pass_count` | Có | technical_skill_ids.skill_level_id, technical_skill_ids.manager_level_progress, technical_skill_ids.manager_skill_score, technical_skill_ids.manager_mark_skill_pass | cc1_pa/models/hr_appraisal.py:88 |
| `technical_skill_need_improve_count` | `_compute_technical_skill_pass_count` | Có | technical_skill_ids.skill_level_id, technical_skill_ids.manager_level_progress, technical_skill_ids.manager_skill_score, technical_skill_ids.manager_mark_skill_pass | cc1_pa/models/hr_appraisal.py:88 |
| `technical_skill_score` | `_compute_technical_skill_pass_count` | Có | technical_skill_ids.skill_level_id, technical_skill_ids.manager_level_progress, technical_skill_ids.manager_skill_score, technical_skill_ids.manager_mark_skill_pass | cc1_pa/models/hr_appraisal.py:88 |
| `has_kpi_assessment` | `_compute_has_kpi_assessment` | Không | kpi_assessment_ids | cc1_pa/models/hr_appraisal.py:160 |
| `has_capacity_assessment` | `_compute_has_capacity_assessment` | Không | skill_ids | cc1_pa/models/hr_appraisal.py:165 |
| `employee_feedback_text` | `_compute_employee_feedback_text` | Không | employee_feedback | cc1_pa_survey/models/hr_appraisal.py:15 |
| `manager_feedback_text` | `_compute_manager_feedback_text` | Không | manager_feedback | cc1_pa_survey/models/hr_appraisal.py:20 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_if_new_or_cancel` | - | You cannot delete appraisal which is not in draft or canceled state | xb_hr_appraisal/models/hr_appraisal.py:402 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'new' or 'uid' not in manager_user_ids and employee_user_id != uid and not is_manager | - | - | xb_hr_appraisal |
| Mark as Done | `action_done` | object | state != 'pending' or 'uid' not in manager_user_ids and not is_manager | - | - | xb_hr_appraisal |
| Send by email | `action_send_appraisal_request` | object | state != 'new' | - | - | xb_hr_appraisal |
| Cancel | `action_cancel` | object | state != 'pending' or 'uid' not in manager_user_ids and not is_manager | - | - | xb_hr_appraisal |
| Reopen | `action_back` | object | state != 'done' and state != 'cancel' or 'uid' not in manager_user_ids and not is_manager | - | - | xb_hr_appraisal |
| - | `action_open_goals` | object | - | - | - | xb_hr_appraisal |
| - | `action_open_employee_appraisals` | object | employee_appraisal_count < 2 or not employee_id | hr.group_hr_user | - | xb_hr_appraisal |
| - | `action_calendar_event` | object | - | - | - | xb_hr_appraisal |
| Ask Feedback | `action_ask_feedback` | object | state != 'pending' | - | - | xb_hr_appraisal_survey |
| - | `action_open_survey_inputs` | object | not employee_feedback_ids or 'uid' not in manager_user_ids and not is_manager | - | - | xb_hr_appraisal_survey |
| Start performance appraisal | `open_appraisal_survey` | object | is_processing == False | - | - | cc1_pa |
| Return | `action_return` | object | state not in ('confirmed', 'submitted') or (state == 'confirmed' and not is_indirect_manager) or (state == 'submitted' and not is_manager) | - | Are you sure? The appraisal will be returned to the previous step. | cc1_pa |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_data_kpi_toppion`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa_kpi_toppion | Tùy chỉnh Xboss | models/hr_appraisal.py:19 | Không | - | actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 2 | hotfix_cc1_pa_kpi_toppion | Tùy chỉnh Xboss | models/hr_appraisal.py:9 | Không | - | actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 3 | hotfix_cc1_pa_kpi_toppion_2 | Tùy chỉnh Xboss | models/hr_appraisal.py:9 | Không | - | - | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 4 | hotfix_cc1_pa_kpi_toppion_7 | Tùy chỉnh Xboss | models/hr_appraisal.py:14 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 5 | hotfix_cc1_pa_kpi_toppion_8 | Tùy chỉnh Xboss | models/hr_appraisal.py:14 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 6 | hotfix_cc1_pa_kpi_toppion_3 | Tùy chỉnh Xboss | models/hr_appraisal.py:9 | Không | - | - | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 7 | hotfix_cc1_pa_kpi_toppion_9 | Tùy chỉnh Xboss | models/hr_appraisal.py:15 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 8 | hotfix_cc1_pa_kpi_toppion_10 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 9 | hotfix_cc1_pa_kpi_toppion_4 | Tùy chỉnh Xboss | models/hr_appraisal.py:13 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 10 | hotfix_cc1_pa_kpi_toppion_5 | Tùy chỉnh Xboss | models/hr_appraisal.py:13 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| 11 | hotfix_cc1_pa_kpi_toppion_6 | Tùy chỉnh Xboss | models/hr_appraisal.py:14 | Không | - | DEPARTMENT_ID, EMPLOYEE_ID, actual_value, actual_value_my_self, target_value | - | - | - | Employee has no KPI data in Toppion | **ghi đè không super**; ref cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request,cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |

### `_get_data_kpi_assessment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa_kpi | Tùy chỉnh Xboss | models/hr_appraisal.py:7 | Không | - | - | - | - | - | No KPI Assessment found | - |
| 2 | cc1_pa_kpi_toppion | Tùy chỉnh Xboss | models/hr_appraisal.py:9 | Có | 0/4 | is_synced_from_toppion | - | - | - | - | gọi _get_data_kpi_toppion |
| 3 | hotfix_cc1_pa_kpi_toppion_7 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Có | 0/2 | - | - | - | - | - | gọi _get_data_kpi_toppion |
| 4 | hotfix_cc1_pa_kpi_toppion_8 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Có | 0/2 | - | - | - | - | - | gọi _get_data_kpi_toppion |
| 5 | hotfix_cc1_pa_kpi_toppion_4 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Có | 0/2 | - | - | - | - | - | gọi _get_data_kpi_toppion |
| 6 | hotfix_cc1_pa_kpi_toppion_5 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Có | 0/2 | - | - | - | - | - | gọi _get_data_kpi_toppion |
| 7 | hotfix_cc1_pa_kpi_toppion_6 | Tùy chỉnh Xboss | models/hr_appraisal.py:8 | Có | 0/2 | - | - | - | - | - | gọi _get_data_kpi_toppion |

### `_compute_assessment_note_result`
Decorator: `api.depends('pa_score', 'technical_skill_score')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_appraisal_survey_base | Tùy chỉnh Xboss | models/hr_appraisal.py:23 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_evaluation | Tùy chỉnh Xboss | models/hr_appraisal.py:67 | Có | 0/1 | assessment_note_id | - | - | - | - | gọi _get_assessment_note_domain |
| 3 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:150 | Có | 0/1 | assessment_note_id | - | - | - | - | gọi _get_assessment_note_domain |

### `_compute_employee_assessment_note_result`
Decorator: `api.depends('employee_pa_score', 'self_technical_skill_score')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_appraisal_survey_base | Tùy chỉnh Xboss | models/hr_appraisal.py:20 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_evaluation | Tùy chỉnh Xboss | models/hr_appraisal.py:61 | Có | 0/1 | employee_assessment_note_id | - | - | - | - | gọi _get_assessment_note_domain |
| 3 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:140 | Có | 0/1 | employee_assessment_note_id | - | - | - | - | gọi _get_assessment_note_domain |

### `_copy_skills_when_confirmed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_skills | Tùy chỉnh Xboss | models/hr_skills.py:55 | Không | - | - | tạo hr.appraisal.skill | - | 1 | - | - |
| 2 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:252 | Không | - | key_capacity_ids, previous_skill_level_id, skill_level_id | tạo hr.appraisal.skill | - | 1 | - | **ghi đè không super**; ref cc1_pa.hr_core_competencies,cc1_pa.hr_leadership_competencies,cc1_pa.hr_professional_competencies |
| 3 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:30 | Có | 0/0 | - | - | - | - | - | - |

### `_get_data_kpis`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:313 | Không | - | line_ids | tạo kpi.result | - | 1 | - | - |
| 2 | cc1_pa_kpi | Tùy chỉnh Xboss | models/hr_appraisal.py:13 | Không | - | line_ids, total_score, total_score_employee, weight | tạo kpi.result | - | 1 | - | **ghi đè không super** |
| 3 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:36 | Có | 0/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:295 | Có | 10/3 | date_close, employee_feedback_published, last_appraisal_date, last_appraisal_id, manager_feedback_published | - | - | 1 | - | activity_feedback,activity_unlink,message_notify,message_post; gọi _appraisal_plan_post,_check_access,_sync_meeting_attendees,mapped |
| 2 | xb_hr_appraisal_skills | Tùy chỉnh Xboss | models/hr_skills.py:12 | Có | 2/1 | - | tạo hr.employee.skill | - | 2 | - | message_post |
| 3 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:229 | Có | 1/0 | - | - | - | - | - | - |

### `_load_technical_skill_from_job`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:299 | Không | - | technical_skill_ids | - | - | - | - | - |
| 2 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:42 | Có | 0/0 | - | - | - | - | - | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:465 | Không | - | state | - | - | - | - | - |
| 2 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:390 | Có | 0/1 | - | - | - | - | - | activity_feedback |

### `_appraisal_plan_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:343 | Không | - | appraisal_plan_posted | - | - | 2 | - | ref base.partner_root; _message_log |

### `_check_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:286 | Không | - | - | - | - | - | The manager feedback cannot be changed by an employee.; The employee feedback cannot be changed by managers. | - |

### `_clear_appraisal_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:364 | Không | - | - | - | - | 1 | - | - |

### `_compute_buttons_display`
Decorator: `api.depends_context('uid')`, `api.depends('employee_id', 'manager_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:93 | Không | - | can_see_employee_publish, can_see_manager_publish | - | - | - | - | - |

### `_compute_capacity_score`
Decorator: `api.depends('skill_ids.self_assessment_level_id', 'skill_ids.skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:104 | Không | - | capacity_score, employee_capacity_score | - | - | - | - | - |

### `_compute_completed_survey_count`
Decorator: `api.depends('survey_ids', 'survey_ids.user_input_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:13 | Không | - | completed_survey_count | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:84 | Không | - | department_id | - | - | - | - | - |

### `_compute_employee_feedback`
Decorator: `api.depends('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:135 | Không | - | employee_feedback | - | - | - | - | - |

### `_compute_employee_feedback_text`
Decorator: `api.depends('employee_feedback')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:15 | Không | - | employee_feedback_text | - | - | - | - | - |

### `_compute_employee_technical_skill_pass_count`
Decorator: `api.depends('technical_skill_ids.self_assessment_level_id', 'technical_skill_ids.self_level_progress', 'technical_skill_ids.self_skill_score', 'technical_skill_ids.self_mark_skill_pass')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:72 | Không | - | self_technical_skill_need_improve_count, self_technical_skill_pass_count, self_technical_skill_score | - | - | - | - | - |

### `_compute_feedback_templates`
Decorator: `api.depends('department_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:155 | Không | - | employee_feedback_template, manager_feedback_template | - | - | - | - | - |

### `_compute_final_interview`
Decorator: `api.depends_context('uid')`, `api.depends('meeting_ids.start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:169 | Không | - | date_final_interview | - | - | - | - | - |

### `_compute_has_capacity_assessment`
Decorator: `api.depends('skill_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:165 | Không | - | has_capacity_assessment | - | - | - | - | - |

### `_compute_has_kpi_assessment`
Decorator: `api.depends('kpi_assessment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:160 | Không | - | has_kpi_assessment | - | - | - | - | - |

### `_compute_indicator_score`
Decorator: `api.depends('survey_ids.user_input_ids.scoring_percentage', 'survey_ids.user_input_ids.state', 'survey_ids.user_input_ids.partner_id', 'survey_ids.user_id', 'employee_id.user_id', 'manager_ids.user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_evaluation | Tùy chỉnh Xboss | models/hr_appraisal.py:43 | Không | - | indicator_score | - | - | 1 | - | - |

### `_compute_indirect_manager_id`
Decorator: `api.depends('manager_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:236 | Không | - | indirect_manager_id | - | - | - | - | - |

### `_compute_is_indirect_manager`
Decorator: `api.depends('manager_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:248 | Không | - | is_indirect_manager | - | - | - | - | - |

### `_compute_is_processing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:134 | Không | - | is_processing | - | - | 1 | - | - |

### `_compute_kpi_score`
Decorator: `api.depends('kpi_assessment_ids.total_score', 'kpi_assessment_ids.total_score_employee')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:118 | Không | - | employee_kpi_score, kpi_score | - | - | - | - | - |

### `_compute_manager_feedback`
Decorator: `api.depends('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:145 | Không | - | manager_feedback | - | - | - | - | - |

### `_compute_manager_feedback_text`
Decorator: `api.depends('manager_feedback')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:20 | Không | - | manager_feedback_text | - | - | - | - | - |

### `_compute_meeting_count`
Decorator: `api.depends_context('lang')`, `api.depends('meeting_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:185 | Không | - | meeting_count_display | - | - | - | - | - |

### `_compute_pa_score`
Decorator: `api.depends('kpi_score', 'capacity_score', 'employee_kpi_score', 'employee_capacity_score')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:129 | Không | - | employee_pa_score, pa_score | - | - | - | - | - |

### `_compute_self_indicator_score`
Decorator: `api.depends('survey_ids.user_input_ids.scoring_percentage', 'survey_ids.user_input_ids.state', 'survey_ids.user_input_ids.partner_id', 'survey_ids.user_id', 'employee_id.user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_evaluation | Tùy chỉnh Xboss | models/hr_appraisal.py:20 | Không | - | self_indicator_score | - | - | 1 | - | - |

### `_compute_show_employee_feedback_full`
Decorator: `api.depends_context('uid')`, `api.depends('employee_id', 'employee_feedback_published')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:122 | Không | - | show_employee_feedback_full | - | - | - | - | - |

### `_compute_show_manager_feedback_full`
Decorator: `api.depends_context('uid')`, `api.depends('manager_ids', 'manager_feedback_published')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:129 | Không | - | show_manager_feedback_full | - | - | - | - | - |

### `_compute_technical_skill_pass_count`
Decorator: `api.depends('technical_skill_ids.skill_level_id', 'technical_skill_ids.manager_level_progress', 'technical_skill_ids.manager_skill_score', 'technical_skill_ids.manager_mark_skill_pass')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:88 | Không | - | technical_skill_need_improve_count, technical_skill_pass_count, technical_skill_score | - | - | - | - | - |

### `_compute_total_survey_count`
Decorator: `api.depends('survey_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:24 | Không | - | total_survey_count | - | - | - | - | - |

### `_compute_user_manager_rights`
Decorator: `api.depends_context('uid')`, `api.depends('manager_ids', 'employee_id', 'employee_id.parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:112 | Không | - | employee_autocomplete_ids, is_manager, manager_user_ids | - | - | - | - | - |

### `_compute_waiting_feedback`
Decorator: `api.depends('employee_feedback_published', 'manager_feedback_published')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:163 | Không | - | waiting_feedback | - | - | - | - | - |

### `_confirm_appraisal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:226 | Không | - | manager_feedback_published, state | - | - | - | - | gọi write |

### `_generate_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:355 | Không | - | - | - | - | - | - | activity_schedule |

### `_get_assessment_note_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_appraisal_survey_base | Tùy chỉnh Xboss | models/hr_appraisal.py:10 | Không | - | - | - | - | - | - | - |

### `_get_default_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:21 | Không | - | - | - | - | - | - | - |

### `_group_expand_states`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:198 | Không | - | - | - | - | - | - | - |

### `_onchange_employee_id`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:202 | Không | - | department_id, manager_ids | - | - | 1 | - | - |

### `_proceed_next_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:179 | Không | - | - | - | - | - | - | activity_feedback; gọi _confirm_appraisal,_schedule_appraisal_activity,_send_appraisal_feedback_request,_submit_appraisal |

### `_read_group_check_field_access_rights`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:429 | Có | 0/1 | - | - | - | - | Such grouping is not allowed. | - |

### `_reset_appraisal_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:359 | Không | - | - | ghi survey.user_input | - | 1 | - | - |

### `_return_to_pending`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:376 | Không | - | state | - | - | - | - | activity_feedback; gọi _clear_appraisal_feedback,_reset_appraisal_feedback,_schedule_appraisal_activity,write |

### `_return_to_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:369 | Không | - | state | - | - | - | - | activity_feedback; gọi _reset_appraisal_feedback,_schedule_appraisal_activity,write |

### `_schedule_appraisal_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:204 | Không | - | - | - | - | - | - | activity_schedule |

### `_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:440 | Có | 2/0 | - | - | - | - | - | gọi _check_access |

### `_send_appraisal_feedback_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:210 | Không | - | - | tạo appraisal.ask.feedback | - | 1 | - | - |

### `_submit_appraisal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:223 | Không | - | employee_feedback_published, state | - | - | - | - | gọi write |

### `_sync_meeting_attendees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:388 | Không | - | partner_ids | - | - | - | - | - |

### `_unlink_if_new_or_cancel`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:402 | Không | - | - | - | - | - | You cannot delete appraisal which is not in draft or canceled state | - |

### `action_ask_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:34 | Không | - | - | - | - | - | - | mở appraisal.ask.feedback |

### `action_back`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:468 | Không | - | state | - | - | - | - | - |

### `action_calendar_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:450 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:266 | Không | - | state | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:462 | Không | - | state | - | - | - | - | - |

### `action_open_all_survey_inputs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:57 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_open_employee_appraisals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:471 | Không | - | - | - | - | - | - | ref xb_hr_appraisal.hr_appraisal_view_tree_orderby_create_date; mở hr.appraisal |

### `action_open_goals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:487 | Không | - | - | - | - | - | - | mở hr.appraisal.goal |

### `action_open_survey_inputs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:44 | Không | - | - | - | - | - | - | ref xb_hr_appraisal_survey.hr_appraisal_survey_user_input_view_tree; mở survey.user_input |

### `action_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:383 | Không | - | - | - | - | - | - | - |

### `action_send_appraisal_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:499 | Không | - | - | - | - | - | - | mở request.appraisal |

### `compute_score`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa_survey | Tùy chỉnh Xboss | models/hr_appraisal.py:24 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:270 | Có | 0/6 | last_appraisal_date, last_appraisal_id | tạo ? | - | 1 | - | - |

### `filtered_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:445 | Có | 2/0 | - | - | - | - | - | gọi _check_access |

### `mapped`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:434 | Có | 1/0 | - | - | - | - | - | gọi _check_access |

### `open_appraisal_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_appraisal.py:169 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `read`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:406 | Có | 5/3 | - | - | - | - | - | - |

### `send_appraisal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:214 | Không | - | - | tạo mail.mail | - | 2 | - | activity_schedule |

### `subscribe_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal.py:209 | Không | - | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| hotfix_cc1_pa_kpi_toppion_9 | models/hr_appraisal.py:10 | `HrAppraisalToppion` | `_get_data_kpi_assessment` | `_get_data_kpi_assessment` | hr.appraisal |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| open_view_hr_appraisal_tree | Appraisals | kanban,tree,gantt,calendar,form,activity | - | {} | xb_hr_appraisal |
| open_view_hr_appraisal_tree2 | Appraisal | kanban,tree,form,activity | - | {"search_default_employee_id": [active_id], "default_employee_id": active_id}} | xb_hr_appraisal |
| hr_appraisal_action | Appraisal | kanban,tree,form,activity | [('employee_id.user_id', '=', uid)] | {'search_default_my_appraisals': 1} | xb_hr_appraisal |
| hr_appraisal_action_my | My Appraisals | kanban,tree,form,activity | - | {'search_default_my_appraisals': 1} | xb_hr_appraisal |
| hr_appraisal_action_from_department | Appraisal to start | tree,form | [('state', 'in', ['new', 'pending'])] | {                 'searchpanel_default_department_id': active_id,                 'default_department_id': active_id,             } | xb_hr_appraisal |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_open_view_hr_appraisal_tree | Appraisals | menu_hr_appraisal_root | base.group_user | xb_hr_appraisal |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_print_pa_progress_report | PA Progress Report | controller | pa_progress_report | - | cc1_pa |
| action_report_print_pa_result_summary | PA Result Summary | controller | pa_result_summary | - | cc1_pa |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_appraisal_confirm | HR: Appraisal Confirmation | {{ object.employee_id.name }}: Appraisal Confirmed | - | - | xb_hr_appraisal |
| mail_template_appraisal_request | HR: Manager appraisal request | Appraisal Requested | - | - | xb_hr_appraisal |
| mail_template_appraisal_request_from_employee | HR: Employee Appraisal Request | {{ hasattr(object, 'name') and object.name or '' }} requests an Appraisal | - | - | xb_hr_appraisal |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_appraisal_all_rule | All Appraisal | [(1, '=', 1)] | ['xb_hr_appraisal.group_hr_appraisal_user'] | - | xb_hr_appraisal |
| hr_appraisal_emp_rule | Employee Appraisal | ['\|', ('employee_id.user_id', '=', user.id), ('manager_ids', 'in', user.employee_id.ids)] | ['base.group_user'] | - | xb_hr_appraisal |
| hr_appraisal_implicit_rule | Employee Appraisal historically implicit | ['\|', ('employee_id.user_id', '=', user.id), ('manager_ids', 'in', user.employee_id.ids)] | ['base.group_user'] | - | xb_hr_appraisal |
| hr_appraisal_rule_base_user | Employee Appraisal: read todo | [                 '\|',                 ('employee_id.user_id', '=', user.id),                 ('manager_ids.user_id', 'in', user.ids),             ] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_appraisal |
| hr_appraisal_comp_rule | Appraisal multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_hr_appraisal |
| hr_appraisal_emp_rule_indirect_manager | Employee Appraisal: Indirect_manager | [('indirect_manager_id', 'in', user.employee_id.ids)] | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'False'} | cc1_pa |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_appraisal.group_hr_appraisal_user` | RWCD | xb_hr_appraisal |
| `base.group_user` | RWC- | xb_hr_appraisal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_user` | Officer: Access all appraisals | hr.group_hr_user |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_pa/models/hr_appraisal.py:252 _copy_skills_when_confirmed | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_pa_kpi/models/hr_appraisal.py:13 _get_data_kpis | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion/models/hr_appraisal.py:9 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_2/models/hr_appraisal.py:9 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_7/models/hr_appraisal.py:14 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_8/models/hr_appraisal.py:14 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_3/models/hr_appraisal.py:9 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_9/models/hr_appraisal.py:15 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_10/models/hr_appraisal.py:8 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_4/models/hr_appraisal.py:13 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_5/models/hr_appraisal.py:13 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pa_kpi_toppion_6/models/hr_appraisal.py:14 _get_data_kpi_toppion | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | hotfix_cc1_pa_kpi_toppion_9/models/hr_appraisal.py:10 | Gán thay hàm HrAppraisalToppion._get_data_kpi_assessment = _get_data_kpi_assessment: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:202 _onchange_employee_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:214 send_appraisal | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:270 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:295 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal_skills/models/hr_skills.py:12 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:343 _appraisal_plan_post | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:343 _appraisal_plan_post | Tham chiếu cứng: base.partner_root |
| env_ref | Trung bình | xb_hr_appraisal/models/hr_appraisal.py:471 action_open_employee_appraisals | Tham chiếu cứng: xb_hr_appraisal.hr_appraisal_view_tree_orderby_create_date |
| sudo | Trung bình | xb_hr_appraisal_skills/models/hr_skills.py:55 _copy_skills_when_confirmed | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:252 _copy_skills_when_confirmed | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_pa/models/hr_appraisal.py:252 _copy_skills_when_confirmed | Tham chiếu cứng: cc1_pa.hr_core_competencies, cc1_pa.hr_leadership_competencies, cc1_pa.hr_professional_competencies |
| env_ref | Trung bình | xb_hr_appraisal_survey/models/hr_appraisal.py:44 action_open_survey_inputs | Tham chiếu cứng: xb_hr_appraisal_survey.hr_appraisal_survey_user_input_view_tree |
| sudo | Trung bình | cc1_hr_evaluation/models/hr_appraisal.py:20 _compute_self_indicator_score | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_evaluation/models/hr_appraisal.py:43 _compute_indicator_score | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:134 _compute_is_processing | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:210 _send_appraisal_feedback_request | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:313 _get_data_kpis | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa_kpi/models/hr_appraisal.py:13 _get_data_kpis | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:359 _reset_appraisal_feedback | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pa/models/hr_appraisal.py:364 _clear_appraisal_feedback | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_pa_kpi_toppion/models/hr_appraisal.py:19 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion/models/hr_appraisal.py:9 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_2/models/hr_appraisal.py:9 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_7/models/hr_appraisal.py:14 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_8/models/hr_appraisal.py:14 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_3/models/hr_appraisal.py:9 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_9/models/hr_appraisal.py:15 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_10/models/hr_appraisal.py:8 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_4/models/hr_appraisal.py:13 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_5/models/hr_appraisal.py:13 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| env_ref | Trung bình | hotfix_cc1_pa_kpi_toppion_6/models/hr_appraisal.py:14 _get_data_kpi_toppion | Tham chiếu cứng: cc1_pa_kpi_toppion.toppion_hub_kpi_get_access_token_request, cc1_pa_kpi_toppion.toppion_hub_kpi_dashboard_request |
| stacked_overrides | Trung bình | _get_data_kpi_assessment | 7 module Xboss lần lượt ghi đè hàm này (cc1_pa_kpi, cc1_pa_kpi_toppion, hotfix_cc1_pa_kpi_toppion_7, hotfix_cc1_pa_kpi_toppion_8, hotfix_cc1_pa_kpi_toppion_4, hotfix_cc1_pa_kpi_toppion_5...); chỉ bản  |
| stacked_overrides | Trung bình | _get_data_kpi_toppion | 11 module Xboss lần lượt ghi đè hàm này (cc1_pa_kpi_toppion, hotfix_cc1_pa_kpi_toppion, hotfix_cc1_pa_kpi_toppion_2, hotfix_cc1_pa_kpi_toppion_7, hotfix_cc1_pa_kpi_toppion_8, hotfix_cc1_pa_kpi_toppion |
| sensitive_button_no_group | Trung bình | xb_hr_appraisal/views/hr_appraisal_views.xml view_hr_appraisal_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_appraisal/views/hr_appraisal_views.xml view_hr_appraisal_form | Nút Mark as Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_appraisal/views/hr_appraisal_views.xml view_hr_appraisal_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal.py:37 | Trường image_128 không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal.py:40 | Trường avatar_1920 không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal.py:41 | Trường last_appraisal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal.py:42 | Trường last_appraisal_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal.py:80 | Trường appraisal_plan_posted không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal_survey/models/hr_appraisal.py:8 | Trường survey_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_evaluation/models/hr_appraisal.py:7 | Trường indicator_date_from không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_evaluation/models/hr_appraisal.py:8 | Trường indicator_date_to không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa_survey/models/hr_appraisal.py:11 | Trường employee_feedback_text không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa_survey/models/hr_appraisal.py:12 | Trường manager_feedback_text không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_kpi_scorecard, oris_hub

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Mark as Done

- Điểm vào: Mark as Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal (models/hr_appraisal.py:465), Tùy chỉnh Xboss, không gọi super
  2. cc1_pa (models/hr_appraisal.py:390), Tùy chỉnh Xboss, gọi super
- Trường được gán: state
- Tác động phụ: activity_feedback
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal (models/hr_appraisal.py:462), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal (models/hr_appraisal.py:266), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reopen

- Điểm vào: Reopen (hàm action_back)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal (models/hr_appraisal.py:468), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Start performance appraisal

- Điểm vào: Start performance appraisal (hàm open_appraisal_survey)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_pa (models/hr_appraisal.py:169), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Send by email

- Điểm vào: Send by email (hàm action_send_appraisal_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal (models/hr_appraisal.py:499), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Return

- Điểm vào: Return (hàm action_return)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_pa (models/hr_appraisal.py:383), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_survey_inputs

- Điểm vào: action_open_survey_inputs (hàm action_open_survey_inputs)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_appraisal_survey (models/hr_appraisal.py:44), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
