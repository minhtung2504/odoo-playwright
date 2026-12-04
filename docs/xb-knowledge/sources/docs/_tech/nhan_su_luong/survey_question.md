# Hồ sơ kỹ thuật: `survey.question`

Mô tả: Inherit Survey Question for extra fields  
Loại: model  
Thuộc tính: _description=Inherit Survey Question for extra fields, _rec_name=title, _order=sequence,id

## Số liệu

- Trường: 91 (Xboss 44, chuẩn bị sửa 4)
- Hàm: 52 (ghi đè hàm chuẩn 4, ghi đè không gọi super 5)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 5
- Phát hiện: {'Cao': 5, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 5}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| survey | Chuẩn Odoo | define | models/survey_question.py:15 |
| xb_survey | Tùy chỉnh Xboss | extend | models/survey_question.py:5 |
| cc1_appraisal_survey_base | Tùy chỉnh Xboss | extend | models/survey_question.py:4 |
| cc1_survey | Tùy chỉnh Xboss | extend | models/survey_question.py:3 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_extra_fields/models/survey.py:13 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_extra_fields_adv/models/survey.py:18 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_matrix_adv/models/survey.py:8 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survmate_theme/models/survey.py:7 |
| cc1_hr_evaluation | Tùy chỉnh Xboss | extend | models/survey_question.py:4 |
| cc1_pa_survey | Tùy chỉnh Xboss | extend | models/survey_question.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Title | `title` | Char | Chuẩn bị ghi đè | True | - | - | - | - | survey:51 | cc1_survey |
| Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | survey:52 | - |
| Placeholder | `question_placeholder` | Char | Chuẩn Odoo | - | False | - | compute `_compute_question_placeholder` (lưu) | - | survey:55 | - |
| Background Image | `background_image` | Image | Chuẩn Odoo | - | False | - | compute `_compute_background_image` (lưu) | - | survey:56 | - |
| Background Url | `background_image_url` | Char | Chuẩn Odoo | - | - | - | compute `_compute_background_image_url` | - | survey:57 | - |
| Survey | `survey_id` | Many2one | Chuẩn Odoo | - | - | - | - | survey.survey | survey:58 | - |
| Scoring Type | `scoring_type` | Selection | Chuẩn Odoo | - | True | - | related `survey_id.scoring_type` | - | survey:59 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | survey:60 | - |
| Is a page? | `is_page` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:62 | - |
| Questions | `question_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_compute_question_ids` | survey.question | survey:63 | - |
| - | `questions_selection` | Selection | Chuẩn Odoo | - | True | - | related `survey_id.questions_selection` | - | survey:64 | - |
| # Questions Randomly Picked | `random_questions_count` | Integer | Chuẩn Odoo | - | - | 1 | - | - | survey:67 | - |
| Page | `page_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_page_id` (lưu) | survey.question | survey:71 | - |
| Question Type | `question_type` | Selection | Chuẩn bị ghi đè | - | False | - | compute `_compute_question_type` (lưu) | `simple_choice` = Multiple choice: only one answer; `multiple_choice` = Multiple choice: multiple answers allowed; `text_box` = Multiple Lines Text Box; `char_box` = Single Line Text Box; `numerical_b | survey:72 | sh_survey_all_in_one, sh_survey_all_in_one |
| Scored | `is_scored_question` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_is_scored_question` (lưu) | - | survey:82 | - |
| Correct numerical answer | `answer_numerical_box` | Float | Chuẩn Odoo | - | - | - | - | - | survey:87 | - |
| Correct date answer | `answer_date` | Date | Chuẩn Odoo | - | - | - | - | - | survey:88 | - |
| Correct datetime answer | `answer_datetime` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:89 | - |
| Score | `answer_score` | Float | Chuẩn Odoo | - | - | - | - | - | survey:90 | - |
| Save as user email | `save_as_email` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_save_as_email` (lưu) | - | survey:92 | - |
| Save as user nickname | `save_as_nickname` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_save_as_nickname` (lưu) | - | survey:95 | - |
| Types of answers | `suggested_answer_ids` | One2many | Chuẩn Odoo | - | - | - | - | survey.question.answer | survey:99 | - |
| Matrix Type | `matrix_subtype` | Selection | Chuẩn bị ghi đè | - | - | simple | - | `simple` = One choice per row; `multiple` = Multiple choices per row | survey:103 | sh_survey_all_in_one |
| Matrix Rows | `matrix_row_ids` | One2many | Chuẩn bị ghi đè | - | - | - | compute `_compute_matrix_row_and_section_ids` | survey.question.answer | survey:106 | xb_survey |
| The question is limited in time | `is_time_limited` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:110 | - |
| Time limit (seconds) | `time_limit` | Integer | Chuẩn Odoo | - | - | - | - | - | survey:112 | - |
| Show Comments Field | `comments_allowed` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:114 | - |
| Comment Message | `comments_message` | Char | Chuẩn Odoo | - | - | - | - | - | survey:115 | - |
| Comment is an answer | `comment_count_as_answer` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:116 | - |
| Validate entry | `validation_required` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_validation_required` (lưu) | - | survey:118 | - |
| Input must be an email | `validation_email` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:119 | - |
| Minimum Text Length | `validation_length_min` | Integer | Chuẩn Odoo | - | - | 0 | - | - | survey:120 | - |
| Maximum Text Length | `validation_length_max` | Integer | Chuẩn Odoo | - | - | 0 | - | - | survey:121 | - |
| Minimum value | `validation_min_float_value` | Float | Chuẩn Odoo | - | - | 0.0 | - | - | survey:122 | - |
| Maximum value | `validation_max_float_value` | Float | Chuẩn Odoo | - | - | 0.0 | - | - | survey:123 | - |
| Minimum Date | `validation_min_date` | Date | Chuẩn Odoo | - | - | - | - | - | survey:124 | - |
| Maximum Date | `validation_max_date` | Date | Chuẩn Odoo | - | - | - | - | - | survey:125 | - |
| Minimum Datetime | `validation_min_datetime` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:126 | - |
| Maximum Datetime | `validation_max_datetime` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:127 | - |
| Validation Error | `validation_error_msg` | Char | Chuẩn Odoo | - | - | - | - | - | survey:128 | - |
| Mandatory Answer | `constr_mandatory` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:129 | - |
| Error message | `constr_error_msg` | Char | Chuẩn Odoo | - | - | - | - | - | survey:130 | - |
| Answers | `user_input_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | survey.user_input.line | survey:132 | - |
| Triggering Questions | `triggering_question_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_triggering_question_ids` | survey.question | survey:137 | - |
| Allowed Triggering Questions | `allowed_triggering_question_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_allowed_triggering_question_ids` | survey.question | survey:141 | - |
| Is misplaced? | `is_placed_before_trigger` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_allowed_triggering_question_ids` | - | survey:143 | - |
| Triggering Answers | `triggering_answer_ids` | Many2many | Chuẩn Odoo | - | False | - | - | survey.question.answer | survey:146 | - |
| Score Weight | `score_weight` | Float | Tùy chỉnh Xboss | - | - | 1.0 | - | - | xb_survey:8 | - |
| Matrix Scoring Method | `matrix_scoring_method` | Selection | Tùy chỉnh Xboss | - | - | sum | - | `sum` = Sum; `avg` = Average | xb_survey:11 | - |
| Matrix Sections and Rows | `matrix_row_and_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | survey.question.answer | xb_survey:15 | - |
| - | `matrix_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_matrix_row_and_section_ids` | survey.question.answer | xb_survey:19 | - |
| Matrix Question Label | `matrix_question_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_survey:20 | - |
| Matrix Choices Label | `matrix_choices_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_survey:21 | - |
| - | `is_pa` | Boolean | Tùy chỉnh Xboss | - | - | - | related `survey_id.is_pa` | - | cc1_appraisal_survey_base:7 | - |
| Appraisal Page Mode | `pa_page_mode` | Selection | Tùy chỉnh Xboss | True | - | default | - | `default` = Default | cc1_appraisal_survey_base:8 | cc1_hr_evaluation, cc1_pa_survey |
| Minimum Time | `validation_sh_time_min` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:43 | - |
| Maximum Time | `validation_sh_time_max` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:44 | - |
| Time Step | `validation_sh_time_step` | Integer | Tùy chỉnh Xboss | - | - | 60 | - | - | sh_survey_all_in_one:45 | - |
| Minimum Range | `validation_sh_range_min` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:47 | - |
| Maximum Range | `validation_sh_range_max` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:48 | - |
| Range Step | `validation_sh_range_step` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:49 | - |
| Minimum Week | `validation_sh_week_min` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:51 | - |
| Maximum Week | `validation_sh_week_max` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:52 | - |
| Week Step | `validation_sh_week_step` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | sh_survey_all_in_one:53 | - |
| Minimum Month | `validation_sh_month_min` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:55 | - |
| Maximum Month | `validation_sh_month_max` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:56 | - |
| Month Step | `validation_sh_month_step` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | sh_survey_all_in_one:57 | - |
| Password Minimum Length | `validation_sh_password_minlen` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:59 | - |
| Password Maximum Length | `validation_sh_password_maxlen` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:60 | - |
| Input must be in specified pattern | `validation_is_sh_textbox_pattern` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:63 | - |
| Textbox Pattern | `validation_sh_textbox_pattern` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:65 | - |
| Textbox Placeholder | `validation_sh_textbox_placeholder` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:66 | - |
| Model  | `que_sh_many2one_model_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.model | sh_survey_all_in_one:68 | - |
| Model | `que_sh_many2many_model_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.model | sh_survey_all_in_one:70 | - |
| Show Street Field? | `sh_is_show_street` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:73 | - |
| Show Street2 Field? | `sh_is_show_street2` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:74 | - |
| Show Zip Field? | `sh_is_show_zip` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:75 | - |
| Show City Field? | `sh_is_show_city` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:76 | - |
| Show State Field? | `sh_is_show_state_id` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:77 | - |
| Show Country Field? | `sh_is_show_country_id` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:78 | - |
| Street Label | `sh_is_show_street_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:81 | - |
| Street 2 Label | `sh_is_show_street2_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:85 | - |
| Zip Label | `sh_is_show_zip_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:89 | - |
| City Label | `sh_is_show_city_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:93 | - |
| Country Label | `sh_is_show_country_id_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:97 | - |
| State Label | `sh_is_show_state_id_label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:101 | - |
| Grid | `sh_survmate_theme_grid_type` | Selection | Tùy chỉnh Xboss | True | - | 12 | - | `1` = 1; `2` = 2; `3` = 3; `4` = 4; `5` = 5; `6` = 6; `7` = 7; `8` = 8; `9` = 9; `10` = 10; `11` = 11; `12` = 12 | sh_survey_all_in_one:10 | - |
| Indicator | `indicator_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | kpi.indicator | cc1_hr_evaluation:11 | - |
| Target Value | `target_value` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_evaluation:12 | - |
| Max Value | `max_value` | Float | Tùy chỉnh Xboss | - | - | 120 | - | - | cc1_hr_evaluation:13 | - |
| Skill Description Help Display Mode | `pa_skill_help_display_mode` | Selection | Tùy chỉnh Xboss | - | - | default | - | `default` = Default; `incorporate` = Incorporate; `advanced` = Advanced; `synthetic` = Synthetic | cc1_pa_survey:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allowed_triggering_question_ids` | compute | ['survey_id', 'survey_id.question_ids', 'triggering_answer_ids'] | survey |
| `background_image` | compute | ['is_page'] | survey |
| `background_image_url` | compute | ['survey_id.access_token', 'background_image', 'page_id', 'survey_id.background_image_url'] | survey |
| `is_pa` | related | survey_id.is_pa | - |
| `is_placed_before_trigger` | compute | ['survey_id', 'survey_id.question_ids', 'triggering_answer_ids'] | survey |
| `is_scored_question` | compute | ['question_type', 'scoring_type', 'answer_date', 'answer_datetime', 'answer_numerical_box', 'suggested_answer_ids.is_correct'] | survey |
| `matrix_row_ids` | compute | ['matrix_row_and_section_ids'] | xb_survey |
| `matrix_scoring_method` | field_default | sum | xb_survey |
| `matrix_section_ids` | compute | ['matrix_row_and_section_ids'] | xb_survey |
| `matrix_subtype` | field_default | simple | sh_survey_all_in_one |
| `max_value` | field_default | 120 | cc1_hr_evaluation |
| `pa_page_mode` | field_default | default | cc1_pa_survey |
| `pa_skill_help_display_mode` | field_default | default | cc1_pa_survey |
| `page_id` | compute | ['survey_id.question_and_page_ids.is_page', 'survey_id.question_and_page_ids.sequence'] | survey |
| `question_ids` | compute | ['survey_id.question_and_page_ids.is_page', 'survey_id.question_and_page_ids.sequence'] | survey |
| `question_placeholder` | compute | ['question_type'] | survey |
| `question_type` | compute | ['is_page'] | survey |
| `questions_selection` | related | survey_id.questions_selection | - |
| `random_questions_count` | field_default | 1 | survey |
| `save_as_email` | compute | ['question_type', 'validation_email'] | survey |
| `save_as_nickname` | compute | ['question_type'] | survey |
| `score_weight` | field_default | 1.0 | xb_survey |
| `scoring_type` | related | survey_id.scoring_type | - |
| `sequence` | field_default | 10 | survey |
| `sh_survmate_theme_grid_type` | field_default | 12 | sh_survey_all_in_one |
| `triggering_question_ids` | compute | ['triggering_answer_ids'] | survey |
| `validation_email` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_length_max` | field_default | - | survey |
| `validation_length_max` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_length_min` | field_default | - | survey |
| `validation_length_min` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_max_date` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_max_datetime` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_max_float_value` | field_default | - | survey |
| `validation_max_float_value` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_min_date` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_min_datetime` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_min_float_value` | field_default | - | survey |
| `validation_min_float_value` | onchange | ['question_type', 'validation_required'] | survey _onchange_validation_parameters |
| `validation_required` | compute | ['question_type'] | survey |
| `validation_sh_month_step` | field_default | 1 | sh_survey_all_in_one |
| `validation_sh_time_step` | field_default | 60 | sh_survey_all_in_one |
| `validation_sh_week_step` | field_default | 1 | sh_survey_all_in_one |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_validation_parameters` | question_type, validation_required | validation_email, validation_length_max, validation_length_min, validation_max_date, validation_max_datetime, validation_max_float_value, validation_min_date, validation_min_datetime, validation_min_f | survey/models/survey_question.py:349 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `question_placeholder` | `_compute_question_placeholder` | Có | question_type | survey/models/survey_question.py:188 |
| `background_image` | `_compute_background_image` | Có | is_page | survey/models/survey_question.py:195 |
| `background_image_url` | `_compute_background_image_url` | Không | survey_id.access_token, background_image, page_id, survey_id.background_image_url | survey/models/survey_question.py:201 |
| `question_ids` | `_compute_question_ids` | Không | survey_id.question_and_page_ids.is_page, survey_id.question_and_page_ids.sequence | survey/models/survey_question.py:229 |
| `page_id` | `_compute_page_id` | Có | survey_id.question_and_page_ids.is_page, survey_id.question_and_page_ids.sequence | survey/models/survey_question.py:247 |
| `question_type` | `_compute_question_type` | Có | is_page | survey/models/survey_question.py:223 |
| `is_scored_question` | `_compute_is_scored_question` | Có | question_type, scoring_type, answer_date, answer_datetime, answer_numerical_box, suggested_answer_ids.is_correct | survey/models/survey_question.py:325 |
| `save_as_email` | `_compute_save_as_email` | Có | question_type, validation_email | survey/models/survey_question.py:262 |
| `save_as_nickname` | `_compute_save_as_nickname` | Có | question_type | survey/models/survey_question.py:268 |
| `matrix_row_ids` | `_compute_matrix_row_and_section_ids` | Không | matrix_row_and_section_ids | xb_survey/models/survey_question.py:24 |
| `validation_required` | `_compute_validation_required` | Có | question_type | survey/models/survey_question.py:274 |
| `triggering_question_ids` | `_compute_triggering_question_ids` | Không | triggering_answer_ids | survey/models/survey_question.py:320 |
| `allowed_triggering_question_ids` | `_compute_allowed_triggering_question_ids` | Không | survey_id, survey_id.question_ids, triggering_answer_ids | survey/models/survey_question.py:280 |
| `is_placed_before_trigger` | `_compute_allowed_triggering_question_ids` | Không | survey_id, survey_id.question_ids, triggering_answer_ids | survey/models/survey_question.py:280 |
| `matrix_section_ids` | `_compute_matrix_row_and_section_ids` | Không | matrix_row_and_section_ids | xb_survey/models/survey_question.py:24 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_question_type_for_pages` | is_page | Question type should be empty for these pages: %s | survey/models/survey_question.py:178 |
| `_unlink_except_live_sessions_in_progress` | - | You cannot delete questions from surveys "%(survey_names)s" while live sessions are in progress. | survey/models/survey_question.py:379 |
| SQL `positive_len_min` | CHECK (validation_length_min >= 0) | A length must be positive! | survey/models/survey_question.py:15 |
| SQL `positive_len_max` | CHECK (validation_length_max >= 0) | A length must be positive! | survey/models/survey_question.py:15 |
| SQL `validation_length` | CHECK (validation_length_min <= validation_length_max) | Max length cannot be smaller than min length! | survey/models/survey_question.py:15 |
| SQL `validation_float` | CHECK (validation_min_float_value <= validation_max_float_value) | Max value cannot be smaller than min value! | survey/models/survey_question.py:15 |
| SQL `validation_date` | CHECK (validation_min_date <= validation_max_date) | Max date cannot be smaller than min date! | survey/models/survey_question.py:15 |
| SQL `validation_datetime` | CHECK (validation_min_datetime <= validation_max_datetime) | Max datetime cannot be smaller than min datetime! | survey/models/survey_question.py:15 |
| SQL `positive_answer_score` | CHECK (answer_score >= 0) | An answer score for a non-multiple choice question cannot be negative! | survey/models/survey_question.py:15 |
| SQL `scored_datetime_have_answers` | CHECK (is_scored_question != True OR question_type != 'datetime' OR answer_datetime is not null) | All "Is a scored question = True" and "Question Type: Datetime" questions need an answer | survey/models/survey_question.py:15 |
| SQL `scored_date_have_answers` | CHECK (is_scored_question != True OR question_type != 'date' OR answer_date is not null) | All "Is a scored question = True" and "Question Type: Date" questions need an answer | survey/models/survey_question.py:15 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `save_choices` | object | question_type != 'matrix' or scoring_type == 'no_scoring' | - | - | xb_survey |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `validate_question`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:391 | Không | - | - | - | - | - | - | gọi _validate_char_box,_validate_choice,_validate_date,_validate_matrix,_validate_numerical_box |
| 2 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:125 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _validate_char_box,_validate_choice,_validate_date,_validate_matrix,_validate_numerical_box,validate_que_sh_address |
| 3 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields_adv/models/survey.py:32 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _validate_char_box,_validate_choice,_validate_date,_validate_matrix,_validate_numerical_box,validate_que_sh_address |

### `_get_stats_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:566 | Không | - | - | - | - | - | - | gọi _get_stats_data_answers,_get_stats_graph_data_matrix |
| 2 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:28 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _get_stats_data_answers,_get_stats_graph_data_matrix |

### `_get_stats_summary_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:634 | Không | - | - | - | - | - | - | gọi _get_stats_summary_data_choice,_get_stats_summary_data_numerical,_get_stats_summary_data_scored |
| 2 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:17 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _get_stats_summary_data_choice,_get_stats_summary_data_numerical,_get_stats_summary_data_scored |

### `_validate_matrix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:496 | Không | - | - | - | - | - | - | gọi _are_valid_answers |
| 2 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields_adv/models/survey.py:124 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_are_valid_answers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:506 | Không | - | - | - | - | - | - | - |

### `_check_question_type_for_pages`
Decorator: `api.constrains('is_page')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:178 | Không | - | - | - | - | - | Question type should be empty for these pages: %s | - |

### `_compute_allowed_triggering_question_ids`
Decorator: `api.depends('survey_id', 'survey_id.question_ids', 'triggering_answer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:280 | Không | - | allowed_triggering_question_ids, is_placed_before_trigger | - | 1 | - | - | - |

### `_compute_background_image`
Decorator: `api.depends('is_page')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:195 | Không | - | background_image | - | - | - | - | - |

### `_compute_background_image_url`
Decorator: `api.depends('survey_id.access_token', 'background_image', 'page_id', 'survey_id.background_image_url')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:201 | Không | - | background_image_url | - | - | - | - | - |

### `_compute_is_scored_question`
Decorator: `api.depends('question_type', 'scoring_type', 'answer_date', 'answer_datetime', 'answer_numerical_box', 'suggested_answer_ids.is_correct')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:325 | Không | - | is_scored_question | - | - | - | - | - |

### `_compute_matrix_row_and_section_ids`
Decorator: `api.depends('matrix_row_and_section_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey | Tùy chỉnh Xboss | models/survey_question.py:24 | Không | - | matrix_row_ids, matrix_section_ids | - | - | - | - | - |

### `_compute_page_id`
Decorator: `api.depends('survey_id.question_and_page_ids.is_page', 'survey_id.question_and_page_ids.sequence')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:247 | Không | - | page_id | - | - | - | - | - |

### `_compute_question_ids`
Decorator: `api.depends('survey_id.question_and_page_ids.is_page', 'survey_id.question_and_page_ids.sequence')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:229 | Không | - | question_ids | - | - | - | - | - |

### `_compute_question_placeholder`
Decorator: `api.depends('question_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:188 | Không | - | question_placeholder | - | - | - | - | - |

### `_compute_question_type`
Decorator: `api.depends('is_page')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:223 | Không | - | question_type | - | - | - | - | - |

### `_compute_save_as_email`
Decorator: `api.depends('question_type', 'validation_email')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:262 | Không | - | save_as_email | - | - | - | - | - |

### `_compute_save_as_nickname`
Decorator: `api.depends('question_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:268 | Không | - | save_as_nickname | - | - | - | - | - |

### `_compute_triggering_question_ids`
Decorator: `api.depends('triggering_answer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:320 | Không | - | triggering_question_ids | - | - | - | - | - |

### `_compute_validation_required`
Decorator: `api.depends('question_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:274 | Không | - | validation_required | - | - | - | - | - |

### `_get_correct_answers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:684 | Không | - | - | - | - | - | - | - |

### `_get_stats_data_answers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:576 | Không | - | - | - | - | - | - | - |

### `_get_stats_graph_data_matrix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:606 | Không | - | - | - | - | - | - | - |

### `_get_stats_summary_data_choice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:645 | Không | - | - | - | - | - | - | - |

### `_get_stats_summary_data_numerical`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:663 | Không | - | - | - | - | - | - | - |

### `_get_stats_summary_data_scored`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:672 | Không | - | - | - | - | - | - | - |

### `_index`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:514 | Không | - | - | - | - | - | - | - |

### `_onchange_validation_parameters`
Decorator: `api.onchange('question_type', 'validation_required')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:349 | Không | - | validation_email, validation_length_max, validation_length_min, validation_max_date, validation_max_datetime, validation_max_float_value, validation_min_date, validation_min_datetime, validation_min_f | - | - | - | - | - |

### `_prepare_statistics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:526 | Không | - | - | - | - | - | - | - |

### `_set_matrix_row_and_section_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey | Tùy chỉnh Xboss | models/survey_question.py:29 | Không | - | matrix_row_and_section_ids | - | - | - | - | - |

### `_unlink_except_live_sessions_in_progress`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:379 | Không | - | - | - | - | - | You cannot delete questions from surveys "%(survey_names)s" while live sessions are in progress. | - |

### `_validate_char_box`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:423 | Không | - | - | - | - | - | - | - |

### `_validate_choice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:474 | Không | - | - | - | - | - | - | gọi _are_valid_answers |

### `_validate_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:450 | Không | - | - | - | - | - | - | - |

### `_validate_numerical_box`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:437 | Không | - | - | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_question.py:367 | Có | 1/2 | triggering_answer_ids | - | - | - | - | - |

### `save_choices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey | Tùy chỉnh Xboss | models/survey_question.py:34 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:312 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_barcode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields_adv/models/survey.py:110 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:187 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:196 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:278 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields_adv/models/survey.py:118 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_many2many`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:304 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_many2one`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:295 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:253 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_password`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:262 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_qrcode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields_adv/models/survey.py:101 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_range`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:235 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_signature`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:287 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_time`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:214 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:205 | Không | - | - | - | - | - | - | - |

### `validate_que_sh_week`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_extra_fields/models/survey.py:244 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_survey_question_form | Questions | tree,form | [('is_page', '=', False)] | {'search_default_group_by_page': True, 'show_survey_field': True} | survey |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_survey_question_form1 | Questions | survey_menu_questions | - | survey |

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
| survey_question_rule_survey_manager | Survey question: manager: all | [(1, '=', 1)] | ['group_survey_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | survey |
| survey_question_rule_survey_user_read | Survey question: officer: read all | [(1, '=', 1)] | ['group_survey_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | survey |
| survey_question_rule_survey_user_cw | Survey question: officer: create/write/unlink linked to own survey only | [('survey_id.create_uid', '=', user.id)] | ['group_survey_user'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '1'} | survey |
| survey_question_rule_appraisal_manager | Survey question: appraisal manager: all | [('survey_id.survey_type', '=', 'appraisal')] | ['xb_hr_appraisal.group_hr_appraisal_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_hr_appraisal_survey |
| survey_question_rule_appraisal_simple_manager | Survey question: manager: all | [('survey_id.survey_type', '=', 'appraisal')] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_appraisal_survey |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `(mọi người)` | ---- | survey |
| `base.group_user` | ---- | survey |
| `group_survey_user` | RWCD | survey |
| `group_survey_manager` | RWCD | survey |
| `xb_hr_appraisal.group_hr_appraisal_manager` | RWCD | xb_hr_appraisal_survey |
| `base.group_user` | R--- | xb_hr_appraisal_survey |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `survey.group_survey_user` | User | - |
| `survey.group_survey_manager` | Administrator | group_survey_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_manager` | Administrator | xb_hr_appraisal.group_hr_appraisal_user |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:125 validate_question | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | sh_survey_all_in_one/sh_survey_extra_fields_adv/models/survey.py:32 validate_question | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | sh_survey_all_in_one/sh_survey_extra_fields_adv/models/survey.py:124 _validate_matrix | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:28 _get_stats_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:17 _get_stats_summary_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | xb_survey/models/survey_question.py:15 | Trường matrix_row_and_section_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_survey/models/survey_question.py:19 | Trường matrix_section_ids không có trên view nào đã quét |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:125 validate_question | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_extra_fields_adv/models/survey.py:32 validate_question | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_extra_fields_adv/models/survey.py:124 _validate_matrix | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:28 _get_stats_data | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:17 _get_stats_summary_data | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### save_choices

- Điểm vào: save_choices (hàm save_choices)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_survey (models/survey_question.py:34), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
