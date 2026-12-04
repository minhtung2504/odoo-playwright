# Hồ sơ kỹ thuật: `survey.survey`

Mô tả: Survey  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Survey, _order=create_date DESC, _rec_name=title

## Số liệu

- Trường: 72 (Xboss 20, chuẩn bị sửa 3)
- Hàm: 77 (ghi đè hàm chuẩn 5, ghi đè không gọi super 0)
- Nút: 34 (Xboss 14); báo cáo 1; cron 0; record rule 7
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 4, 'Thông tin': 6}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_cc1_tender | Tùy chỉnh Xboss | extend | models/survey.py:4 |
| survey | Chuẩn Odoo | define | models/survey_survey.py:17 |
| survey | Chuẩn Odoo | extend | models/survey_survey_template.py:9 |
| xb_survey | Tùy chỉnh Xboss | extend | models/survey_survey.py:5 |
| xb_hr_appraisal_survey | Tùy chỉnh Xboss | extend | models/survey.py:4 |
| xb_survey_jobtest | Tùy chỉnh Xboss | extend | models/jobtest_survey.py:8 |
| cc1_appraisal_survey_base | Tùy chỉnh Xboss | extend | models/survey_survey.py:4 |
| cc1_survey | Tùy chỉnh Xboss | extend | models/survey_survey.py:11 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survmate_theme/models/survey.py:26 |
| cc1_survey_sop | Tùy chỉnh Xboss | extend | models/survey_survey.py:5 |
| project_request_for_information | Tùy chỉnh Xboss | extend | models/survey.py:7 |
| cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | extend | models/survey_survey.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Survey Type | `survey_type` | Selection | Chuẩn bị ghi đè | True | - | custom | - | `survey` = Survey; `live_session` = Live session; `assessment` = Assessment; `custom` = Custom | survey:60 | xb_hr_appraisal_survey, xb_survey_jobtest |
| Survey Title | `title` | Char | Chuẩn bị ghi đè | True | - | - | - | - | survey:67 | cc1_survey |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | survey:68 | - |
| Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | survey:69 | - |
| End Message | `description_done` | Html | Chuẩn Odoo | - | - | - | - | - | survey:72 | - |
| Background Image | `background_image` | Image | Chuẩn Odoo | - | - | - | - | - | survey:75 | - |
| Background Url | `background_image_url` | Char | Chuẩn Odoo | - | - | - | compute `_compute_background_image_url` | - | survey:76 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | survey:77 | - |
| Responsible | `user_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.user | - | res.users | survey:78 | - |
| Sections and Questions | `question_and_page_ids` | One2many | Chuẩn Odoo | - | - | - | - | survey.question | survey:83 | - |
| Pages | `page_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_compute_page_and_question_ids` | survey.question | survey:84 | - |
| Questions | `question_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_compute_page_and_question_ids` | survey.question | survey:85 | - |
| # Questions | `question_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_page_and_question_ids` | - | survey:86 | - |
| Pagination | `questions_layout` | Selection | Chuẩn Odoo | True | - | page_per_question | - | `page_per_question` = One page per question; `page_per_section` = One page per section; `one_page` = One page with all the questions | survey:87 | - |
| Question Selection | `questions_selection` | Selection | Chuẩn Odoo | True | - | all | - | `all` = All questions; `random` = Randomized per Section | survey:92 | - |
| Display Progress as | `progression_mode` | Selection | Chuẩn Odoo | - | - | percent | - | `percent` = Percentage left; `number` = Number | survey:97 | - |
| User responses | `user_input_ids` | One2many | Chuẩn bị ghi đè | - | True | - | - | survey.user_input | survey:102 | cc1_survey_sop |
| Access Mode | `access_mode` | Selection | Chuẩn Odoo | True | - | public | - | `public` = Anyone with the link; `token` = Invited people only | survey:104 | - |
| Access Token | `access_token` | Char | Chuẩn Odoo | - | - | lambda self: self._get_default_access_token() | - | - | survey:108 | - |
| Require Login | `users_login_required` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:109 | - |
| Users can go back | `users_can_go_back` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:110 | - |
| Users can signup | `users_can_signup` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_users_can_signup` | - | survey:111 | - |
| Registered | `answer_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_survey_statistic` | - | survey:113 | - |
| Attempts | `answer_done_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_survey_statistic` | - | survey:114 | - |
| Avg Score (%) | `answer_score_avg` | Float | Chuẩn Odoo | - | - | - | compute `_compute_survey_statistic` | - | survey:115 | - |
| Average Duration | `answer_duration_avg` | Float | Chuẩn Odoo | - | - | - | compute `_compute_answer_duration_avg` | - | survey:116 | - |
| Success | `success_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_survey_statistic` | - | survey:117 | - |
| Success Ratio (%) | `success_ratio` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_survey_statistic` | - | survey:118 | - |
| Scoring | `scoring_type` | Selection | Chuẩn Odoo | True | False | - | compute `_compute_scoring_type` (lưu) | `no_scoring` = No scoring; `scoring_with_answers_after_page` = Scoring with answers after each page; `scoring_with_answers` = Scoring with answers at the end; `scoring_without_answers` = Scoring witho | survey:120 | - |
| Required Score (%) | `scoring_success_min` | Float | Chuẩn Odoo | - | - | 80.0 | - | - | survey:126 | - |
| Maximum obtainable score | `scoring_max_obtainable` | Float | Chuẩn Odoo | - | - | - | compute `_compute_scoring_max_obtainable` | - | survey:127 | - |
| Limited number of attempts | `is_attempts_limited` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_is_attempts_limited` (lưu) | - | survey:129 | - |
| Number of attempts | `attempts_limit` | Integer | Chuẩn Odoo | - | - | 1 | - | - | survey:131 | - |
| The survey is limited in time | `is_time_limited` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:132 | - |
| Time limit (minutes) | `time_limit` | Float | Chuẩn Odoo | - | - | 10 | - | - | survey:133 | - |
| Is a Certification | `certification` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_certification` (lưu) | - | survey:135 | - |
| Certified Email Template | `certification_mail_template_id` | Many2one | Chuẩn Odoo | - | - | - | - | mail.template | survey:137 | - |
| Certification template | `certification_report_layout` | Selection | Chuẩn Odoo | - | - | modern_purple | - | `modern_purple` = Modern Purple; `modern_blue` = Modern Blue; `modern_gold` = Modern Gold; `classic_purple` = Classic Purple; `classic_blue` = Classic Blue; `classic_gold` = Classic Gold | survey:141 | - |
| Give Badge | `certification_give_badge` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_certification_give_badge` (lưu) | - | survey:154 | - |
| Certification Badge | `certification_badge_id` | Many2one | Chuẩn Odoo | - | - | - | - | gamification.badge | survey:156 | - |
| Certification Badge  | `certification_badge_id_dummy` | Many2one | Chuẩn Odoo | - | - | - | related `certification_badge_id` | - | survey:157 | - |
| Session State | `session_state` | Selection | Chuẩn Odoo | - | - | - | - | `ready` = Ready; `in_progress` = In Progress | survey:159 | - |
| Session Code | `session_code` | Char | Chuẩn Odoo | - | - | lambda self: self._get_default_session_code() | - | - | survey:163 | - |
| Session Link | `session_link` | Char | Chuẩn Odoo | - | - | - | compute `_compute_session_link` | - | survey:165 | - |
| Current Question | `session_question_id` | Many2one | Chuẩn Odoo | - | - | - | - | survey.question | survey:167 | - |
| Current Session Start Time | `session_start_time` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:169 | - |
| Current Question Start Time | `session_question_start_time` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:170 | - |
| Answers Count | `session_answer_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_session_answer_count` | - | survey:172 | - |
| Question Answers Count | `session_question_answer_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_session_question_answer_count` | - | survey:173 | - |
| Show Session Leaderboard | `session_show_leaderboard` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_session_show_leaderboard` | - | survey:175 | - |
| Reward quick answers | `session_speed_rating` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:177 | - |
| Contains conditional questions | `has_conditional_questions` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_conditional_questions` | - | survey:179 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | survey.category | xb_survey:8 | - |
| Scoring Method | `scoring_method` | Selection | Tùy chỉnh Xboss | - | - | sum | - | `sum` = Sum; `avg` = Average | xb_survey:10 | - |
| Jobtest Package | `jobtest_package_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | jobtest.package | xb_survey_jobtest:12 | - |
| - | `is_pa` | Boolean | Tùy chỉnh Xboss | - | - | - | related `category_id.is_pa` | - | cc1_appraisal_survey_base:7 | - |
| Evaluations | `evaluation_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal.note | cc1_appraisal_survey_base:8 | - |
| - | `is_survey_feedback` | Boolean | Tùy chỉnh Xboss | - | - | - | related `category_id.is_survey_feedback` | - | cc1_survey:15 | - |
| Feedback Code | `feedback_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_survey:17 | - |
| Deadline | `date_deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_survey:18 | - |
| Date Start | `date_start` | Datetime | Tùy chỉnh Xboss | - | - | lambda self: fields.Datetime.now() | - | - | cc1_survey:19 | - |
| Date End | `date_finished` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_survey:21 | - |
| QR Code Value Report | `qr_code_value_report` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_qr_code_value_report` | - | cc1_survey:23 | - |
| Survmate Theme | `sh_survmate_settings_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sh.survmate.settings | sh_survey_all_in_one:29 | - |
| Is Fixed Timer Position? | `sh_is_time_fixed` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:33 | - |
| Survey Size | `xb_survey_size` | Selection | Tùy chỉnh Xboss | - | - | small | - | `small` = Small; `medium` = Medium; `large` = Large | sh_survey_all_in_one:34 | - |
| - | `is_survey_sop` | Boolean | Tùy chỉnh Xboss | - | - | - | related `category_id.is_survey_sop` | - | cc1_survey_sop:8 | - |
| - | `department_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.department | cc1_survey_sop:9 | - |
| Request for Information | `rfi_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | request.information | project_request_for_information:10 | - |
| Is Recruit Assessment | `is_recruit_assessment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_hcm_recruitment_survey:7 | - |
| Assessment Fail Answer | `assessment_fail_anwser_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | survey.question.answer | cc1_hcm_recruitment_survey:8 | - |
| Assessment Pass Answer | `assessment_pass_anwser_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | survey.question.answer | cc1_hcm_recruitment_survey:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_mode` | field_default | public | survey |
| `access_token` | field_default | lambda self: self._get_default_access_token() | survey |
| `active` | field_default | True | survey |
| `answer_count` | compute | ['user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success'] | survey |
| `answer_done_count` | compute | ['user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success'] | survey |
| `answer_duration_avg` | compute | ['user_input_ids.survey_id', 'user_input_ids.start_datetime', 'user_input_ids.end_datetime'] | survey |
| `answer_score_avg` | compute | ['user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success'] | survey |
| `attempts_limit` | field_default | 1 | survey |
| `background_image_url` | compute | ['background_image', 'access_token'] | survey |
| `certification` | compute | ['scoring_type'] | survey |
| `certification_badge_id_dummy` | related | certification_badge_id | - |
| `certification_give_badge` | compute | ['users_login_required', 'certification'] | survey |
| `certification_report_layout` | field_default | modern_purple | survey |
| `color` | field_default | - | survey |
| `date_start` | field_default | lambda self: fields.Datetime.now() | cc1_survey |
| `has_conditional_questions` | compute | ['question_and_page_ids.triggering_answer_ids'] | survey |
| `is_attempts_limited` | compute | ['question_and_page_ids.triggering_answer_ids', 'users_login_required', 'access_mode'] | survey |
| `is_pa` | related | category_id.is_pa | - |
| `is_recruit_assessment` | field_default | - | cc1_hcm_recruitment_survey |
| `is_survey_feedback` | related | category_id.is_survey_feedback | - |
| `is_survey_sop` | related | category_id.is_survey_sop | - |
| `page_ids` | compute | ['question_and_page_ids'] | survey |
| `progression_mode` | field_default | percent | survey |
| `qr_code_value_report` | compute | - | cc1_survey |
| `question_and_page_ids` | onchange | ['survey_type'] | xb_survey_jobtest _onchange_survey_type |
| `question_count` | compute | ['question_and_page_ids'] | survey |
| `question_ids` | compute | ['question_and_page_ids'] | survey |
| `questions_layout` | field_default | page_per_question | survey |
| `questions_layout` | onchange | ['survey_type'] | xb_survey_jobtest _onchange_survey_type |
| `questions_selection` | field_default | all | survey |
| `scoring_max_obtainable` | compute | ['question_and_page_ids', 'question_and_page_ids.suggested_answer_ids', 'question_and_page_ids.suggested_answer_ids.answer_score'] | survey |
| `scoring_method` | field_default | sum | xb_survey |
| `scoring_success_min` | field_default | 80.0 | survey |
| `scoring_type` | onchange | ['survey_type'] | xb_survey_jobtest _onchange_survey_type |
| `scoring_type` | compute | ['certification'] | survey |
| `session_answer_count` | compute | ['session_start_time', 'user_input_ids'] | survey |
| `session_code` | field_default | lambda self: self._get_default_session_code() | survey |
| `session_link` | compute | ['session_code'] | survey |
| `session_question_answer_count` | compute | ['session_question_id', 'session_start_time', 'user_input_ids.user_input_line_ids'] | survey |
| `session_show_leaderboard` | compute | ['scoring_type', 'question_and_page_ids.save_as_nickname'] | survey |
| `success_count` | compute | ['user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success'] | survey |
| `success_ratio` | compute | ['user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success'] | survey |
| `survey_type` | field_default | custom | xb_survey_jobtest |
| `survey_type` | action_context | 'appraisal' | xb_hr_appraisal_survey survey_survey_action_appraisal |
| `time_limit` | field_default | 10 | survey |
| `title` | default_get | - | survey |
| `user_id` | field_default | lambda self: self.env.user | survey |
| `users_can_signup` | compute | - | survey |
| `xb_survey_size` | field_default | small | sh_survey_all_in_one |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_survey_type` | survey_type | question_and_page_ids, questions_layout, scoring_type | xb_survey_jobtest/models/jobtest_survey.py:15 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `background_image_url` | `_compute_background_image_url` | Không | background_image, access_token | survey/models/survey_survey.py:196 |
| `page_ids` | `_compute_page_and_question_ids` | Không | question_and_page_ids | survey/models/survey_survey.py:267 |
| `question_ids` | `_compute_page_and_question_ids` | Không | question_and_page_ids | survey/models/survey_survey.py:267 |
| `question_count` | `_compute_page_and_question_ids` | Không | question_and_page_ids | survey/models/survey_survey.py:267 |
| `users_can_signup` | `_compute_users_can_signup` | Không | - | survey/models/survey_survey.py:214 |
| `answer_count` | `_compute_survey_statistic` | Không | user_input_ids.state, user_input_ids.test_entry, user_input_ids.scoring_percentage, user_input_ids.scoring_success | survey/models/survey_survey.py:220 |
| `answer_done_count` | `_compute_survey_statistic` | Không | user_input_ids.state, user_input_ids.test_entry, user_input_ids.scoring_percentage, user_input_ids.scoring_success | survey/models/survey_survey.py:220 |
| `answer_score_avg` | `_compute_survey_statistic` | Không | user_input_ids.state, user_input_ids.test_entry, user_input_ids.scoring_percentage, user_input_ids.scoring_success | survey/models/survey_survey.py:220 |
| `answer_duration_avg` | `_compute_answer_duration_avg` | Không | user_input_ids.survey_id, user_input_ids.start_datetime, user_input_ids.end_datetime | survey/models/survey_survey.py:247 |
| `success_count` | `_compute_survey_statistic` | Không | user_input_ids.state, user_input_ids.test_entry, user_input_ids.scoring_percentage, user_input_ids.scoring_success | survey/models/survey_survey.py:220 |
| `success_ratio` | `_compute_survey_statistic` | Không | user_input_ids.state, user_input_ids.test_entry, user_input_ids.scoring_percentage, user_input_ids.scoring_success | survey/models/survey_survey.py:220 |
| `scoring_type` | `_compute_scoring_type` | Có | certification | survey/models/survey_survey.py:350 |
| `scoring_max_obtainable` | `_compute_scoring_max_obtainable` | Không | question_and_page_ids, question_and_page_ids.suggested_answer_ids, question_and_page_ids.suggested_answer_ids.answer_score | survey/models/survey_survey.py:206 |
| `is_attempts_limited` | `_compute_is_attempts_limited` | Có | question_and_page_ids.triggering_answer_ids, users_login_required, access_mode | survey/models/survey_survey.py:274 |
| `certification` | `_compute_certification` | Có | scoring_type | survey/models/survey_survey.py:336 |
| `certification_give_badge` | `_compute_certification_give_badge` | Có | users_login_required, certification | survey/models/survey_survey.py:342 |
| `session_link` | `_compute_session_link` | Không | session_code | survey/models/survey_survey.py:313 |
| `session_answer_count` | `_compute_session_answer_count` | Không | session_start_time, user_input_ids | survey/models/survey_survey.py:282 |
| `session_question_answer_count` | `_compute_session_question_answer_count` | Không | session_question_id, session_start_time, user_input_ids.user_input_line_ids | survey/models/survey_survey.py:298 |
| `session_show_leaderboard` | `_compute_session_show_leaderboard` | Không | scoring_type, question_and_page_ids.save_as_nickname | survey/models/survey_survey.py:325 |
| `has_conditional_questions` | `_compute_has_conditional_questions` | Không | question_and_page_ids.triggering_answer_ids | survey/models/survey_survey.py:331 |
| `qr_code_value_report` | `_compute_qr_code_value_report` | Không | - | cc1_survey/models/survey_survey.py:26 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_scoring_after_page_availability` | scoring_type, users_can_go_back | Combining roaming and "Scoring with answers after each page" is not possible; please update the following surveys: - %(survey_names)s | survey/models/survey_survey.py:384 |
| `_check_scoring_method` | scoring_method, session_speed_rating | Average scoring method is not compatible with the session speed rating feature. | xb_survey/models/survey_survey.py:16 |
| `_check_jobtest_scoring_type` | survey_type, scoring_type | Jobtest surveys can only have scoring with answers or without answers. | xb_survey_jobtest/models/jobtest_survey.py:22 |
| `_check_jobtest_questions_layout` | survey_type, questions_layout | Jobtest surveys can only have one page. | xb_survey_jobtest/models/jobtest_survey.py:28 |
| `_check_jobtest_questions` | survey_type, question_and_page_ids | You cannot add questions to a Jobtest survey. | xb_survey_jobtest/models/jobtest_survey.py:34 |
| SQL `access_token_unique` | unique(access_token) | Access token should be unique | survey/models/survey_survey.py:17 |
| SQL `session_code_unique` | unique(session_code) | Session code should be unique | survey/models/survey_survey.py:17 |
| SQL `certification_check` | CHECK( scoring_type!='no_scoring' OR certification=False ) | You can only create certifications for surveys that have a scoring mechanism. | survey/models/survey_survey.py:17 |
| SQL `scoring_success_min_check` | CHECK( scoring_success_min IS NULL OR (scoring_success_min>=0 AND scoring_success_min<=100) ) | The percentage of success has to be defined between 0 and 100. | survey/models/survey_survey.py:17 |
| SQL `time_limit_check` | CHECK( (is_time_limited=False) OR (time_limit is not null AND time_limit > 0) ) | The time limit needs to be a positive number if the survey is time limited. | survey/models/survey_survey.py:17 |
| SQL `attempts_limit_check` | CHECK( (is_attempts_limited=False) OR (attempts_limit is not null AND attempts_limit > 0) ) | The attempts limit needs to be a positive number if the survey has a limited number of attempts. | survey/models/survey_survey.py:17 |
| SQL `badge_uniq` | unique (certification_badge_id) | The badge for each survey should be unique! | survey/models/survey_survey.py:17 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Share | `action_send_survey` | object | not active | - | - | survey |
| See results | `action_result_survey` | object | answer_done_count <= 0 | - | - | survey |
| Create Live Session | `action_start_session` | object | session_state or not active or certification or survey_type in ('survey', 'assessment') | - | - | survey |
| Open Session Manager | `action_open_session_manager` | object | not session_state | - | - | survey |
| Close Live Session | `action_end_session` | object | session_state not in ['ready', 'in_progress'] | - | - | survey |
| Test | `action_test_survey` | object | not active or not question_ids | - | - | survey |
| Reopen | `action_unarchive` | object | active | - | - | survey |
| Print | `action_print_survey` | object | not active | - | - | survey |
| Close | `action_archive` | object | not active | - | - | survey |
| - | `action_survey_user_input` | object | access_mode == 'public' | - | - | survey |
| - | `action_survey_user_input_certified` | object | not certification | - | - | survey |
| - | `action_survey_user_input_completed` | object | - | - | - | survey |
| - | `copy` | object | - | - | - | survey |
| Preview | `action_survey_preview_certification_template` | object | - | - | - | survey |
| - | `certification` | button | not certification | - | - | survey |
| Share | `action_send_survey` | object | not active | - | - | survey |
| Test | `action_test_survey` | object | not active | - | - | survey |
| See results | `action_result_survey` | object | not active | - | - | survey |
| Start Live Session | `action_start_session` | object | session_state or certification or not active | - | - | survey |
| End Live Session | `action_end_session` | object | session_state not in ['ready', 'in_progress'] or not active | - | - | survey |
| - | `action_send_survey` | - | - | - | - | xb_hr_appraisal_survey |
| - | `action_start_session` | - | - | - | - | xb_hr_appraisal_survey |
| - | `action_archive` | - | - | - | - | xb_hr_appraisal_survey |
| - | `action_send_survey` | - | - | - | - | xb_hr_appraisal_survey |
| - | `action_start_session` | - | - | - | - | xb_hr_appraisal_survey |
| Print Feedback | `action_open_report_survey_feedback` | object | not is_survey_feedback | - | - | cc1_survey |
| Share | `action_send_survey` | object | not active | - | - | cc1_survey_sop |
| See results | `action_result_survey` | object | answer_done_count <= 0 | - | - | cc1_survey_sop |
| Test | `action_test_survey` | object | not active or not question_ids | - | - | cc1_survey_sop |
| Reopen | `action_unarchive` | object | active | - | - | cc1_survey_sop |
| Print | `action_open_report_survey_feedback` | object | not id | - | - | cc1_survey_sop |
| Close | `action_archive` | object | not active | - | - | cc1_survey_sop |
| - | `action_survey_user_input` | object | access_mode == 'public' | - | - | cc1_survey_sop |
| - | `action_survey_user_input_completed` | object | - | - | - | cc1_survey_sop |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_send_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:981 | Không | - | - | - | - | - | - | ref survey.mail_template_user_input_invite; mở survey.invite; gọi check_validity |
| 2 | cc1_survey | Tùy chỉnh Xboss | models/survey_survey.py:40 | Có | 0/2 | default_deadline | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_survey_sop | Tùy chỉnh Xboss | models/survey_survey.py:41 | Có | 0/2 | default_partner_ids | - | - | - | - | ghi đè chuẩn |

### `_onchange_survey_type`
Decorator: `api.onchange('survey_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:359 | Không | - | access_mode, certification, is_attempts_limited, is_time_limited, progression_mode, questions_layout, questions_selection, scoring_type, users_can_go_back | - | - | - | - | gọi write |
| 2 | xb_survey_jobtest | Tùy chỉnh Xboss | models/jobtest_survey.py:15 | Không | - | question_and_page_ids, questions_layout, scoring_type | - | - | - | - | ghi đè chuẩn |

### `action_survey_user_input`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1061 | Không | - | search_default_survey_id | - | - | - | - | - |
| 2 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/survey.py:25 | Có | 0/2 | domain | - | - | - | - | ghi đè chuẩn |

### `action_survey_user_input_completed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1045 | Không | - | search_default_completed, search_default_survey_id | - | - | - | - | - |
| 2 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/survey.py:17 | Có | 0/2 | domain | - | - | - | - | ghi đè chuẩn |

### `check_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:961 | Không | - | - | - | - | - | You cannot send an invitation for a survey that has no questions.; A scored survey needs at least one question that gives points. Please check answers and their scores.; You cannot send invitations fo | - |
| 2 | xb_survey_jobtest | Tùy chỉnh Xboss | models/jobtest_survey.py:39 | Có | 0/0 | - | - | - | - | You cannot send invitations for closed surveys. | ghi đè chuẩn |

### `_can_go_back`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:566 | Không | - | - | - | - | - | - | - |

### `_check_answer_creation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:518 | Không | - | - | - | - | - | Creating test token is not allowed for you.; Creating token for closed/archived surveys is not allowed.; Creating token for anybody else than employees is not allowed for internal surveys.; No attempt | gọi _has_attempts_left |

### `_check_jobtest_questions`
Decorator: `api.constrains('survey_type', 'question_and_page_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey_jobtest | Tùy chỉnh Xboss | models/jobtest_survey.py:34 | Không | - | - | - | - | - | You cannot add questions to a Jobtest survey. | - |

### `_check_jobtest_questions_layout`
Decorator: `api.constrains('survey_type', 'questions_layout')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey_jobtest | Tùy chỉnh Xboss | models/jobtest_survey.py:28 | Không | - | - | - | - | - | Jobtest surveys can only have one page. | - |

### `_check_jobtest_scoring_type`
Decorator: `api.constrains('survey_type', 'scoring_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey_jobtest | Tùy chỉnh Xboss | models/jobtest_survey.py:22 | Không | - | - | - | - | - | Jobtest surveys can only have scoring with answers or without answers. | - |

### `_check_scoring_after_page_availability`
Decorator: `api.constrains('scoring_type', 'users_can_go_back')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:384 | Không | - | - | - | - | - | Combining roaming and "Scoring with answers after each page" is not possible; please update the following surveys: - %(survey_names)s | - |

### `_check_scoring_method`
Decorator: `api.constrains('scoring_method', 'session_speed_rating')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey | Tùy chỉnh Xboss | models/survey_survey.py:16 | Không | - | - | - | - | - | Average scoring method is not compatible with the session speed rating feature. | - |

### `_compute_answer_duration_avg`
Decorator: `api.depends('user_input_ids.survey_id', 'user_input_ids.start_datetime', 'user_input_ids.end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:247 | Không | - | answer_duration_avg | - | 1 | - | - | - |

### `_compute_background_image_url`
Decorator: `api.depends('background_image', 'access_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:196 | Không | - | background_image_url | - | - | - | - | - |

### `_compute_certification`
Decorator: `api.depends('scoring_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:336 | Không | - | certification | - | - | - | - | - |

### `_compute_certification_give_badge`
Decorator: `api.depends('users_login_required', 'certification')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:342 | Không | - | certification_give_badge | - | - | - | - | - |

### `_compute_has_conditional_questions`
Decorator: `api.depends('question_and_page_ids.triggering_answer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:331 | Không | - | has_conditional_questions | - | - | - | - | - |

### `_compute_is_attempts_limited`
Decorator: `api.depends('question_and_page_ids.triggering_answer_ids', 'users_login_required', 'access_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:274 | Không | - | is_attempts_limited | - | - | - | - | - |

### `_compute_page_and_question_ids`
Decorator: `api.depends('question_and_page_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:267 | Không | - | page_ids, question_count, question_ids | - | - | - | - | - |

### `_compute_qr_code_value_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_survey | Tùy chỉnh Xboss | models/survey_survey.py:26 | Không | - | qr_code_value_report | - | - | - | - | gọi _get_link_action_open_report_survey_feedback |

### `_compute_scoring_max_obtainable`
Decorator: `api.depends('question_and_page_ids', 'question_and_page_ids.suggested_answer_ids', 'question_and_page_ids.suggested_answer_ids.answer_score')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:206 | Không | - | scoring_max_obtainable | - | - | - | - | - |

### `_compute_scoring_type`
Decorator: `api.depends('certification')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:350 | Không | - | scoring_type | - | - | - | - | - |

### `_compute_session_answer_count`
Decorator: `api.depends('session_start_time', 'user_input_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:282 | Không | - | session_answer_count | - | - | - | - | - |

### `_compute_session_link`
Decorator: `api.depends('session_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:313 | Không | - | session_link | - | - | - | - | - |

### `_compute_session_question_answer_count`
Decorator: `api.depends('session_question_id', 'session_start_time', 'user_input_ids.user_input_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:298 | Không | - | session_question_answer_count | - | - | - | - | - |

### `_compute_session_show_leaderboard`
Decorator: `api.depends('scoring_type', 'question_and_page_ids.save_as_nickname')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:325 | Không | - | session_show_leaderboard | - | - | - | - | - |

### `_compute_survey_statistic`
Decorator: `api.depends('user_input_ids.state', 'user_input_ids.test_entry', 'user_input_ids.scoring_percentage', 'user_input_ids.scoring_success')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:220 | Không | - | - | - | - | - | - | - |

### `_compute_users_can_signup`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:214 | Không | - | users_can_signup | - | - | 1 | - | - |

### `_create_answer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:455 | Không | - | start_datetime, state | tạo ? | - | - | - | - |

### `_create_certification_badge_trigger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1167 | Không | - | - | tạo gamification.goal.definition; tạo gamification.challenge; tạo gamification.challenge.line | - | - | Certification Badge is not configured for the survey %(survey_name)s | ref survey.model_survey_user_input,survey.field_survey_user_input__partner_id; gọi _prepare_challenge_category |

### `_get_conditional_maps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:827 | Không | - | - | - | - | - | - | - |

### `_get_contractor_rating_answer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_cc1_tender | Tùy chỉnh Xboss | models/survey.py:7 | Không | - | - | - | - | - | - | - |

### `_get_default_access_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:26 | Không | - | - | - | - | - | - | - |

### `_get_default_session_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:29 | Không | - | - | - | - | 1 | - | - |

### `_get_link_action_open_report_survey_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_survey | Tùy chỉnh Xboss | models/survey_survey.py:47 | Không | - | - | - | - | - | - | ref cc1_survey.action_report_survey_feedback |

### `_get_next_page_or_question`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:668 | Không | - | - | - | - | - | - | - |

### `_get_number_of_attempts_lefts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:598 | Không | - | - | - | - | - | - | - |

### `_get_pages_and_questions_to_show`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:639 | Không | - | - | - | - | - | - | - |

### `_get_pages_or_questions`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:623 | Không | - | - | - | - | - | - | gọi _get_pages_and_questions_to_show |

### `_get_session_most_voted_answers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:863 | Không | - | - | - | - | - | - | gọi _prepare_user_input_predefined_questions |

### `_get_session_next_question`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:852 | Không | - | - | - | - | - | - | gọi _get_next_page_or_question,_get_session_most_voted_answers |

### `_get_survey_questions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:781 | Không | - | - | - | - | 2 | Page id is needed for question layout 'page_per_section'; Question id is needed for question layout 'page_per_question' | - |

### `_handle_certification_badges`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1201 | Không | - | - | - | - | - | - | - |

### `_has_attempts_left`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:590 | Không | - | - | - | - | - | - | gọi _get_number_of_attempts_lefts |

### `_is_first_page_or_question`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:735 | Không | - | - | - | - | - | - | - |

### `_is_last_page_or_question`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:746 | Không | - | - | - | - | - | - | gọi _get_pages_or_questions |

### `_prepare_challenge_category`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1164 | Không | - | - | - | - | - | - | - |

### `_prepare_leaderboard_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:903 | Không | - | leaderboard_position, max_question_score, question_score, scoring_total, updated_score | - | - | - | - | - |

### `_prepare_statistics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1128 | Không | - | - | - | - | 2 | - | - |

### `_prepare_user_input_predefined_questions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:540 | Không | - | - | - | - | - | - | - |

### `_session_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:842 | Không | - | session_state | - | - | 2 | - | - |

### `action_create_survey_sop`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_survey_sop | Tùy chỉnh Xboss | models/survey_survey.py:12 | Không | - | - | - | - | 2 | You cannot create an SOP survey, please contact the administrator for assistance! | ref cc1_survey_sop.survey_survey_sop_view_form; mở survey.survey |

### `action_end_session`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1103 | Không | - | session_state, state | - | - | 2 | Only survey users can manage sessions. | - |

### `action_load_sample_assessment`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey_template.py:85 | Không | - | certification_mail_template_id | tạo survey.survey | - | - | - | ref survey.mail_template_certification |

### `action_load_sample_custom`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey_template.py:253 | Không | - | - | tạo survey.survey | - | - | - | - |

### `action_load_sample_live_session`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey_template.py:179 | Không | - | - | tạo survey.survey | - | - | - | - |

### `action_load_sample_survey`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey_template.py:22 | Không | - | - | tạo survey.survey | - | - | - | - |

### `action_open_all_survey_inputs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/survey.py:9 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_open_report_survey_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_survey | Tùy chỉnh Xboss | models/survey_survey.py:52 | Không | - | - | - | - | - | - | ref cc1_survey.action_report_survey_feedback |

### `action_open_session_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1093 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_print_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1014 | Không | - | - | - | - | - | - | mở ir.actions.act_url; gọi get_print_url |

### `action_result_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1025 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_show_sample`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey_template.py:259 | Không | - | - | - | - | - | - | ref survey.survey_survey_view_form |

### `action_start_session`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1076 | Không | - | questions_layout, session_question_id, session_start_time, session_state | - | - | 1 | Only survey users can manage sessions. | gọi action_open_session_manager |

### `action_start_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1003 | Không | - | - | - | - | - | - | mở ir.actions.act_url; gọi get_start_url |

### `action_survey_preview_certification_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1068 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_survey_user_input_certified`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1053 | Không | - | search_default_scoring_success, search_default_survey_id | - | - | - | - | - |

### `action_test_survey`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1035 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:410 | Có | 1/5 | - | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:440 | Có | 2/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:397 | Có | 0/2 | - | tạo ? | - | 1 | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:51 | Có | 0/2 | title | - | - | - | - | - |

### `get_print_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1121 | Không | - | - | - | - | - | - | - |

### `get_start_short_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1117 | Không | - | - | - | - | - | - | - |

### `get_start_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:1114 | Không | - | - | - | - | - | - | - |

### `toggle_active`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:445 | Có | 0/3 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_survey.py:403 | Có | 0/2 | - | - | - | 1 | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_survey_form | Surveys | kanban,tree,form,activity | - | - | survey |
| survey_survey_action_appraisal | 360 Feedback | kanban,tree,activity,form | [('survey_type', '=', 'appraisal')] | {'default_survey_type': 'appraisal'} | xb_hr_appraisal_survey |
| action_survey_sop_form | Surveys | kanban,tree,form | [('is_survey_sop', '=', True)] | {'create': False} | cc1_survey_sop |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_survey_form | Surveys | menu_surveys | - | survey |
| menu_hr_appraisal_surveys | 360 Feedback | xb_hr_appraisal.menu_hr_appraisal_configuration | xb_hr_appraisal.group_hr_appraisal_manager | xb_hr_appraisal_survey |
| menu_survey_sop_form | Surveys | cc1_survey_sop.survey_sop_menu | - | cc1_survey_sop |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_survey_feedback | Contribution Feedback Confirmation Report | qweb-html | cc1_survey.report_survey_feedback | - | cc1_survey |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_create_survey_sop | Create survey SOP | code | - | cc1_survey_sop |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| survey_survey_rule_survey_manager | Survey: manager: all | [(1, '=', 1)] | ['group_survey_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | survey |
| survey_survey_rule_survey_user_read | Survey: officer: read all | [(1, '=', 1)] | ['group_survey_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | survey |
| survey_survey_rule_survey_user_cwu | Survey: officer: create/write/unlink own only | [('create_uid', '=', user.id)] | ['group_survey_user'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '1'} | survey |
| survey_survey_rule_appraisal_manager | Survey survey: appraisal manager: all | [('survey_type', '=', 'appraisal')] | ['xb_hr_appraisal.group_hr_appraisal_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_appraisal_survey |
| survey_survey_rule_survey_sop_manager_read | SOP Survey: manager: read all | [('is_survey_sop', '=', True)] | ['group_survey_sop_manager'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | cc1_survey_sop |
| survey_survey_rule_survey_sop_manager_cwu | SOP Survey: manager: create/write/unlink own only | [('create_uid', '=', user.id)] | ['group_survey_sop_manager'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '1'} | cc1_survey_sop |
| survey_user_input_rule_for_recruitment_manager | Survey Rule for Recruitment Manager | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_manager'] | - | xb_hr_recruitment_survey |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `(mọi người)` | ---- | survey |
| `base.group_user` | ---- | survey |
| `group_survey_user` | RWCD | survey |
| `group_survey_manager` | RWCD | survey |
| `base.group_user` | R--- | xb_hr_appraisal_survey |
| `xb_hr_appraisal.group_hr_appraisal_manager` | RWCD | xb_hr_appraisal_survey |
| `group_survey_sop_manager` | RWCD | cc1_survey_sop |
| `hr_recruitment.group_hr_recruitment_manager` | RWCD | xb_hr_recruitment_survey |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `survey.group_survey_user` | User | - |
| `survey.group_survey_manager` | Administrator | group_survey_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_manager` | Administrator | xb_hr_appraisal.group_hr_appraisal_user |
| `hr_recruitment.group_hr_recruitment_manager` | Administrator | group_hr_recruitment_user, mail.group_mail_template_editor |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `cc1_survey_sop.group_survey_sop_manager` | SOP Manager | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | cc1_survey/models/survey_survey.py:47 _get_link_action_open_report_survey_feedback | Tham chiếu cứng: cc1_survey.action_report_survey_feedback |
| env_ref | Trung bình | cc1_survey/models/survey_survey.py:52 action_open_report_survey_feedback | Tham chiếu cứng: cc1_survey.action_report_survey_feedback |
| sudo | Trung bình | cc1_survey_sop/models/survey_survey.py:12 action_create_survey_sop | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_survey_sop/models/survey_survey.py:12 action_create_survey_sop | Tham chiếu cứng: cc1_survey_sop.survey_survey_sop_view_form |
| field_not_on_view | Thấp | cc1_appraisal_survey_base/models/survey_survey.py:7 | Trường is_pa không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_appraisal_survey_base/models/survey_survey.py:8 | Trường evaluation_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_survey/models/survey_survey.py:23 | Trường qr_code_value_report không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_survey_sop/models/survey_survey.py:8 | Trường is_survey_sop không có trên view nào đã quét |
| overrides_core | Thông tin | xb_survey_jobtest/models/jobtest_survey.py:15 _onchange_survey_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_survey_jobtest/models/jobtest_survey.py:39 check_validity | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_survey/models/survey_survey.py:40 action_send_survey | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_survey_sop/models/survey_survey.py:41 action_send_survey | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_appraisal_survey/models/survey.py:17 action_survey_user_input_completed | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_appraisal_survey/models/survey.py:25 action_survey_user_input | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_tender

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Share

- Điểm vào: Share (hàm action_send_survey)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:981), Chuẩn Odoo, không gọi super
  2. cc1_survey (models/survey_survey.py:40), Tùy chỉnh Xboss, gọi super
  3. cc1_survey_sop (models/survey_survey.py:41), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: check_validity
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_survey_user_input_completed

- Điểm vào: action_survey_user_input_completed (hàm action_survey_user_input_completed)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:1045), Chuẩn Odoo, không gọi super
  2. xb_hr_appraisal_survey (models/survey.py:17), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_survey_user_input

- Điểm vào: action_survey_user_input (hàm action_survey_user_input)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:1061), Chuẩn Odoo, không gọi super
  2. xb_hr_appraisal_survey (models/survey.py:25), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Print Feedback

- Điểm vào: Print Feedback (hàm action_open_report_survey_feedback)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_survey (models/survey_survey.py:52), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Live Session

- Điểm vào: Create Live Session (hàm action_start_session)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:1076), Chuẩn Odoo, không gọi super
- Báo lỗi: Only survey users can manage sessions.
- Hàm phụ được gọi: action_open_session_manager
- Chạy quyền hệ thống (sudo) ở: survey:1076
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Close Live Session

- Điểm vào: Close Live Session (hàm action_end_session)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:1103), Chuẩn Odoo, không gọi super
- Báo lỗi: Only survey users can manage sessions.
- Chạy quyền hệ thống (sudo) ở: survey:1103
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### copy

- Điểm vào: copy (hàm copy)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:410), Chuẩn Odoo, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Test

- Điểm vào: Test (hàm action_test_survey)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. survey (models/survey_survey.py:1035), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
