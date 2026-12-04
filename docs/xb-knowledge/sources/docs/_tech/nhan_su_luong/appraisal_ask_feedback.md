# Hồ sơ kỹ thuật: `appraisal.ask.feedback`

Mô tả: Ask Feedback for Appraisal  
Loại: transient  
Kế thừa: `mail.composer.mixin`  
Thuộc tính: _description=Ask Feedback for Appraisal

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_appraisal_survey | Tùy chỉnh Xboss | define | wizard/appraisal_ask_feedback.py:16 |
| cc1_hr_evaluation | Tùy chỉnh Xboss | extend | models/appraisal_ask_feedback.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `appraisal_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.context.get('active_id', None) | - | hr.appraisal | xb_hr_appraisal_survey:29 | - |
| Appraisal Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `appraisal_id.employee_id` | - | xb_hr_appraisal_survey:30 | - |
| - | `template_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('xb_hr_appraisal_survey.mail_template_appraisal_ask_feedback', raise_if_not_found=False) | - | - | xb_hr_appraisal_survey:31 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_hr_appraisal_survey:33 | - |
| Author | `author_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.partner_id.id | - | res.partner | xb_hr_appraisal_survey:36 | - |
| - | `survey_template_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | survey.survey | xb_hr_appraisal_survey:40 | - |
| Recipients | `employee_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_hr_appraisal_survey:41 | - |
| Answer Deadline | `deadline` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_deadline` (lưu) | - | xb_hr_appraisal_survey:43 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `appraisal_id` | field_default | lambda self: self.env.context.get('active_id', None) | xb_hr_appraisal_survey |
| `attachment_ids` | onchange | ['template_id'] | xb_hr_appraisal_survey _onchange_template_id |
| `author_id` | field_default | lambda self: self.env.user.partner_id.id | xb_hr_appraisal_survey |
| `deadline` | compute | ['appraisal_id.date_close'] | xb_hr_appraisal_survey |
| `employee_id` | related | appraisal_id.employee_id | - |
| `employee_ids` | onchange | ['appraisal_id'] | xb_hr_appraisal_survey _onchange_appraisal_id |
| `employee_ids` | onchange | ['employee_ids'] | xb_hr_appraisal_survey _onchange_employee_ids |
| `survey_template_id` | default_get | - | xb_hr_appraisal_survey |
| `template_id` | field_default | lambda self: self.env.ref('xb_hr_appraisal_survey.mail_template_appraisal_ask_feedback', raise_if_not_found=False) | xb_hr_appraisal_survey |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_appraisal_id` | appraisal_id | employee_ids | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:51 |
| `_onchange_employee_ids` | employee_ids | employee_ids | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:81 |
| `_onchange_template_id` | template_id | attachment_ids | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:95 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `deadline` | `_compute_deadline` | Có | appraisal_id.date_close | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:75 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send | `action_send` | object | - | - | - | xb_hr_appraisal_survey |
| Save as new template | `action_save_as_template` | object | - | - | - | xb_hr_appraisal_survey |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_survey_anwers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:98 | Không | - | - | - | - | 1 | - | - |
| 2 | cc1_hr_evaluation | Tùy chỉnh Xboss | models/appraisal_ask_feedback.py:12 | Có | 0/8 | - | tạo ? | - | 1 | - | - |

### `_compute_body`
Decorator: `api.depends('template_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:67 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_deadline`
Decorator: `api.depends('appraisal_id.date_close')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:75 | Không | - | deadline | - | - | - | - | - |

### `_compute_render_model`
Decorator: `api.depends('survey_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:47 | Không | - | - | - | - | - | - | - |

### `_compute_subject`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:56 | Không | - | - | - | - | 1 | - | - |

### `_onchange_appraisal_id`
Decorator: `api.onchange('appraisal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:51 | Không | - | employee_ids | - | - | - | - | - |

### `_onchange_employee_ids`
Decorator: `api.onchange('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:81 | Không | - | employee_ids | - | - | - | - | - |

### `_onchange_template_id`
Decorator: `api.onchange('template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:95 | Không | - | attachment_ids | - | - | - | - | - |

### `_send_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:136 | Không | - | - | tạo mail.mail | - | 2 | - | - |

### `action_save_as_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:196 | Không | - | attachment_ids, res_id, res_model, template_id | tạo mail.template | - | 1 | - | mở mail.template |

### `action_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:172 | Không | - | appraisal_id, deadline | - | - | 2 | - | activity_schedule; mở ir.actions.act_window_close; gọi _prepare_survey_anwers,_send_mail |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | wizard/appraisal_ask_feedback.py:22 | Có | 0/3 | survey_template_id | - | - | - | - | - |


## Action mở màn hình

không có

## Menu

không có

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWC- | xb_hr_appraisal_survey |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `project.base.group_user` | - | group_project_milestone |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:56 _compute_subject | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:98 _prepare_survey_anwers | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_evaluation/models/appraisal_ask_feedback.py:12 _prepare_survey_anwers | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:136 _send_mail | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:172 action_send | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_appraisal_survey/wizard/appraisal_ask_feedback.py:196 action_save_as_template | Chạy quyền hệ thống (1 chỗ) |
