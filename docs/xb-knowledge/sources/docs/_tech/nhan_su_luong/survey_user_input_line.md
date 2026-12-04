# Hồ sơ kỹ thuật: `survey.user_input.line`

Mô tả: Survey User Input Line for custom matrix  
Loại: model  
Thuộc tính: _description=Survey User Input Line for custom matrix, _rec_name=user_input_id, _order=question_sequence, id

## Số liệu

- Trường: 43 (Xboss 27, chuẩn bị sửa 1)
- Hàm: 8 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| survey | Chuẩn Odoo | define | models/survey_user_input.py:697 |
| xb_survey | Tùy chỉnh Xboss | extend | models/survey_user_input.py:130 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_extra_fields/models/survey.py:612 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_extra_fields_adv/models/survey.py:336 |
| sh_survey_all_in_one | Tùy chỉnh Xboss | extend | sh_survey_matrix_adv/models/survey.py:146 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| User Input | `user_input_id` | Many2one | Chuẩn Odoo | True | - | - | - | survey.user_input | survey:704 | - |
| Survey | `survey_id` | Many2one | Chuẩn Odoo | - | False | - | related `user_input_id.survey_id` | - | survey:705 | - |
| Question | `question_id` | Many2one | Chuẩn Odoo | True | - | - | - | survey.question | survey:706 | - |
| Section | `page_id` | Many2one | Chuẩn Odoo | - | False | - | related `question_id.page_id` | - | survey:707 | - |
| Sequence | `question_sequence` | Integer | Chuẩn Odoo | - | - | - | related `question_id.sequence` | - | survey:708 | - |
| Skipped | `skipped` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:710 | - |
| Answer Type | `answer_type` | Selection | Chuẩn bị ghi đè | - | - | - | - | `text_box` = Free Text; `char_box` = Text; `numerical_box` = Number; `date` = Date; `datetime` = Datetime; `suggestion` = Suggestion | survey:711 | sh_survey_all_in_one, sh_survey_all_in_one |
| Text answer | `value_char_box` | Char | Chuẩn Odoo | - | - | - | - | - | survey:718 | - |
| Numerical answer | `value_numerical_box` | Float | Chuẩn Odoo | - | - | - | - | - | survey:719 | - |
| Date answer | `value_date` | Date | Chuẩn Odoo | - | - | - | - | - | survey:720 | - |
| Datetime answer | `value_datetime` | Datetime | Chuẩn Odoo | - | - | - | - | - | survey:721 | - |
| Free Text answer | `value_text_box` | Text | Chuẩn Odoo | - | - | - | - | - | survey:722 | - |
| Suggested answer | `suggested_answer_id` | Many2one | Chuẩn Odoo | - | - | - | - | survey.question.answer | survey:723 | - |
| Row answer | `matrix_row_id` | Many2one | Chuẩn Odoo | - | - | - | - | survey.question.answer | survey:724 | - |
| Score | `answer_score` | Float | Chuẩn Odoo | - | - | - | - | - | survey:726 | - |
| Correct | `answer_is_correct` | Boolean | Chuẩn Odoo | - | - | - | - | - | survey:727 | - |
| Color | `value_ans_sh_color` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:616 | - |
| E-mail | `value_ans_sh_email` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:617 | - |
| URL | `value_ans_sh_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:618 | - |
| Time | `value_ans_sh_time` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:619 | - |
| Range | `value_ans_sh_range` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:620 | - |
| Week | `value_ans_sh_week` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:621 | - |
| Month | `value_ans_sh_month` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:622 | - |
| Password | `value_ans_sh_password` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:623 | - |
| File | `value_ans_sh_file` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:624 | - |
| File Name | `value_ans_sh_file_fname` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:625 | - |
| Signature | `value_ans_sh_signature` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:626 | - |
| Signature src | `value_ans_sh_signature_src` | Text | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:627 | - |
| Many2one | `value_ans_sh_many2one` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:629 | - |
| Many2many | `value_ans_sh_many2many` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:630 | - |
| - | `value_ans_sh_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:633 | - |
| - | `value_ans_sh_street2` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:634 | - |
| - | `value_ans_sh_zip` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:635 | - |
| - | `value_ans_sh_city` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:636 | - |
| State | `value_ans_sh_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | sh_survey_all_in_one:637 | - |
| Country | `value_ans_sh_country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country | sh_survey_all_in_one:638 | - |
| Address | `value_ans_sh_address` | Text | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:639 | - |
| Identification token | `access_token` | Char | Tùy chỉnh Xboss | - | False | - | related `user_input_id.access_token` | - | sh_survey_all_in_one:657 | - |
| QR Code | `value_ans_sh_qrcode` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:340 | - |
| Barcode | `value_ans_sh_barcode` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:341 | - |
| Latitude | `value_sh_location_latitude` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:343 | - |
| Longitude | `value_sh_location_longitude` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:344 | - |
| Location | `value_ans_sh_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_survey_all_in_one:345 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_token` | related | user_input_id.access_token | - |
| `page_id` | related | question_id.page_id | - |
| `question_sequence` | related | question_id.sequence | - |
| `survey_id` | related | user_input_id.survey_id | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_answer_type_skipped` | skipped, answer_type | A question is either skipped, either answered. Not both. | sh_survey_all_in_one/sh_survey_matrix_adv/models/survey.py:151 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_answer_type_skipped`
Decorator: `api.constrains('skipped', 'answer_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:756 | Không | - | - | - | - | - | A question can either be skipped or answered, not both.; The answer must be in the right type | - |
| 2 | sh_survey_all_in_one | Tùy chỉnh Xboss | sh_survey_matrix_adv/models/survey.py:151 | Không | - | - | - | - | - | A question is either skipped, either answered. Not both. | ghi đè chuẩn |

### `_get_answer_score_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:820 | Không | - | - | - | - | - | Computing score requires a question in arguments. | - |
| 2 | xb_survey | Tùy chỉnh Xboss | models/survey_user_input.py:158 | Có | 8/1 | - | - | - | - | Computing score requires a question in arguments. | ghi đè chuẩn; gọi _apply_speed_score |

### `_apply_speed_score`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_survey | Tùy chỉnh Xboss | models/survey_user_input.py:133 | Không | - | - | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('answer_type', 'value_text_box', 'value_numerical_box', 'value_char_box', 'value_date', 'value_datetime', 'suggested_answer_id.value', 'matrix_row_id.value')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:734 | Không | - | - | - | - | - | - | - |

### `_get_answer_matching_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:798 | Không | - | - | - | - | - | - | gọi _get_answer_value |

### `_get_answer_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:896 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:775 | Có | 1/0 | - | tạo ? | - | - | - | gọi _get_answer_score_values |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/survey_user_input.py:782 | Có | 1/1 | - | - | - | - | - | gọi _get_answer_score_values |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| survey_user_input_line_action | Detailed Answers | tree,form | - | {'search_default_group_by_survey': True, 'search_default_group_by_user_input': True} | survey |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_survey_response_line_form | Detailed Answers | survey_menu_questions | - | survey |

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
| survey_user_input_line_rule_survey_manager | Survey user input line: manager: all | [(1, '=', 1)] | ['group_survey_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | survey |
| survey_user_input_line_rule_survey_user_read | Survey user input line: officer: read all | [(1, '=', 1)] | ['group_survey_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | survey |
| survey_user_input_line_rule_survey_user_cw | Survey user input line: officer: create/write/unlink linked to own survey only | [('user_input_id.survey_id.create_uid', '=', user.id)] | ['group_survey_user'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '1'} | survey |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `(mọi người)` | ---- | survey |
| `base.group_user` | ---- | survey |
| `group_survey_user` | R--- | survey |
| `group_survey_manager` | RWCD | survey |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `survey.group_survey_user` | User | - |
| `survey.group_survey_manager` | Administrator | group_survey_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:627 | Trường value_ans_sh_signature_src không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_survey_all_in_one/sh_survey_extra_fields/models/survey.py:639 | Trường value_ans_sh_address không có trên view nào đã quét |
| overrides_core | Thông tin | sh_survey_all_in_one/sh_survey_matrix_adv/models/survey.py:151 _check_answer_type_skipped | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_survey/models/survey_user_input.py:158 _get_answer_score_values | Ghi đè hàm chuẩn Odoo |
