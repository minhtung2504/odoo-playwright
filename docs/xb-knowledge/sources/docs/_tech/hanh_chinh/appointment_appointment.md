# Hồ sơ kỹ thuật: `appointment.appointment`

Mô tả: Appointment  
Loại: model  
Kế thừa: `portal.mixin`, `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Appointment, _order=appointment_date desc, id desc, _check_company_auto=True, _rec_names_search=['name', 'partner_id']

## Số liệu

- Trường: 22 (Xboss 22, chuẩn bị sửa 0)
- Hàm: 34 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 6
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_appointment | Tùy chỉnh Xboss | define | models/appointment_appointment.py:8 |
| xb_appointment_website | Tùy chỉnh Xboss | extend | models/appointment_appointment.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference | `name` | Char | Tùy chỉnh Xboss | True | True | lambda self: _('New') | - | - | xb_appointment:17 | - |
| Appointment Type | `appointment_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | appointment.type | xb_appointment:18 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_appointment:20 | - |
| - | `partner_phone` | Char | Tùy chỉnh Xboss | - | - | - | related `partner_id.phone` | - | xb_appointment:23 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user | - | res.users | xb_appointment:24 | - |
| Team | `team_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_team_id` (lưu) | appointment.team | xb_appointment:28 | - |
| Attendees | `partner_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_appointment:31 | - |
| Booking Date | `appointment_date` | Datetime | Tùy chỉnh Xboss | True | - | fields.Datetime.now | - | - | xb_appointment:33 | - |
| Start Time | `start_time` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_appointment:35 | - |
| End Time | `end_time` | Datetime | Tùy chỉnh Xboss | True | False | - | compute `_compute_end_time` (lưu) | - | xb_appointment:36 | - |
| Duration | `duration` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_duration` (lưu) | - | xb_appointment:37 | - |
| Duration display | `duration_display` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration_display` | - | xb_appointment:38 | - |
| Meetings | `meeting_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | calendar.event | xb_appointment:39 | - |
| Reminders | `alarm_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_alarm_ids` (lưu) | calendar.alarm | xb_appointment:40 | - |
| Meeting Location | `meeting_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_appointment:41 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_appointment:42 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_appointment:43 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | calendar.event.type | xb_appointment:44 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `draft` = Draft; `confirm` = Confirmed; `done` = Done; `cancel` = Cancelled | xb_appointment:45 | - |
| Message Warning Duplicate | `overlap_warning_msg` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_overlap_warning_msg` (lưu) | - | xb_appointment:53 | - |
| Hatched | `is_hatched` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_hatched` | - | xb_appointment:56 | - |
| Striked | `is_striked` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_hatched` | - | xb_appointment:57 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `alarm_ids` | compute | ['appointment_type_id'] | xb_appointment |
| `appointment_date` | field_default | fields.Datetime.now | xb_appointment |
| `company_id` | field_default | lambda self: self.env.company | xb_appointment |
| `duration` | compute | ['start_time', 'end_time'] | xb_appointment |
| `duration_display` | compute | ['duration'] | xb_appointment |
| `end_time` | compute | ['start_time', 'duration'] | xb_appointment |
| `is_hatched` | compute | ['state'] | xb_appointment |
| `is_striked` | compute | ['state'] | xb_appointment |
| `name` | field_default | lambda self: _('New') | xb_appointment |
| `name` | create_override | - | xb_appointment |
| `overlap_warning_msg` | compute | ['start_time', 'end_time', 'user_id'] | xb_appointment |
| `partner_ids` | onchange | ['partner_id', 'user_id'] | xb_appointment _onchange_attendees |
| `partner_phone` | related | partner_id.phone | - |
| `state` | field_default | draft | xb_appointment |
| `team_id` | compute | ['appointment_type_id'] | xb_appointment |
| `user_id` | field_default | lambda self: self.env.user | xb_appointment |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_attendees` | partner_id, user_id | partner_ids | xb_appointment/models/appointment_appointment.py:127 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `team_id` | `_compute_team_id` | Có | appointment_type_id | xb_appointment/models/appointment_appointment.py:90 |
| `end_time` | `_compute_end_time` | Có | start_time, duration | xb_appointment/models/appointment_appointment.py:103 |
| `duration` | `_compute_duration` | Có | start_time, end_time | xb_appointment/models/appointment_appointment.py:95 |
| `duration_display` | `_compute_duration_display` | Không | duration | xb_appointment/models/appointment_appointment.py:112 |
| `alarm_ids` | `_compute_alarm_ids` | Có | appointment_type_id | xb_appointment/models/appointment_appointment.py:117 |
| `overlap_warning_msg` | `_compute_overlap_warning_msg` | Có | start_time, end_time, user_id | xb_appointment/models/appointment_appointment.py:71 |
| `is_hatched` | `_compute_is_hatched` | Không | state | xb_appointment/models/appointment_appointment.py:84 |
| `is_striked` | `_compute_is_hatched` | Không | state | xb_appointment/models/appointment_appointment.py:84 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_start_end_dates` | start_time, end_time | The start date cannot be later than the end date. | xb_appointment/models/appointment_appointment.py:60 |
| `_unlink_except_state` | - | You cannot delete appointment '%s'. You must set it to draft before. | xb_appointment/models/appointment_appointment.py:167 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_appointment |
| Done | `action_done` | object | state != 'confirm' | - | - | xb_appointment |
| Reset to Draft | `action_draft` | object | state != 'cancel' | xb_appointment.appointment_group_admin | - | xb_appointment |
| Cancel | `action_wizard_cancel` | object | state not in ('draft', 'confirm') | - | - | xb_appointment |
| Reset to Draft | `action_draft` | object | state not in ('done', 'confirm') | xb_appointment.appointment_group_admin | - | xb_appointment |
| Meetings | `action_open_meeting` | object | - | - | - | xb_appointment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_add_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:223 | Không | - | - | - | - | - | - | - |

### `_check_start_end_dates`
Decorator: `api.constrains('start_time', 'end_time')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:60 | Không | - | - | - | - | - | The start date cannot be later than the end date. | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:121 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_alarm_ids`
Decorator: `api.depends('appointment_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:117 | Không | - | alarm_ids | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'partner_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:66 | Không | - | - | - | - | - | - | - |

### `_compute_duration`
Decorator: `api.depends('start_time', 'end_time')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:95 | Không | - | duration | - | - | - | - | - |

### `_compute_duration_display`
Decorator: `api.depends('duration')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:112 | Không | - | duration_display | - | - | - | - | - |

### `_compute_end_time`
Decorator: `api.depends('start_time', 'duration')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:103 | Không | - | end_time | - | - | - | - | - |

### `_compute_is_hatched`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:84 | Không | - | is_hatched, is_striked | - | - | - | - | - |

### `_compute_overlap_warning_msg`
Decorator: `api.depends('start_time', 'end_time', 'user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:71 | Không | - | overlap_warning_msg | - | - | - | - | - |

### `_compute_team_id`
Decorator: `api.depends('appointment_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:90 | Không | - | team_id | - | - | - | - | - |

### `_get_portal_appointment_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:337 | Không | - | - | - | - | - | - | - |

### `_get_portal_groupby_mapping`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:309 | Không | - | - | - | - | - | - | - |

### `_get_portal_return_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:330 | Không | - | - | - | - | - | - | ref xb_appointment.appointment_appointment_action |

### `_get_portal_search_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:319 | Không | - | - | - | - | - | - | - |

### `_get_portal_searchbar_filters`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:275 | Không | - | - | - | - | - | - | - |

### `_get_portal_searchbar_groupby`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:286 | Không | - | - | - | - | - | - | - |

### `_get_portal_searchbar_inputs`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:297 | Không | - | - | - | - | - | - | - |

### `_get_portal_searchbar_sortings`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:264 | Không | - | - | - | - | - | - | - |

### `_message_auto_subscribe_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:137 | Có | 0/3 | - | - | - | 1 | - | - |

### `_onchange_attendees`
Decorator: `api.onchange('partner_id', 'user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:127 | Không | - | partner_ids | - | - | - | - | - |

### `_prepare_appointment_values_from_website`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment_website | Tùy chỉnh Xboss | models/appointment_appointment.py:11 | Không | - | - | - | - | - | - | - |

### `_prepare_domain_for_portal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:257 | Không | - | - | - | - | - | - | - |

### `_prepare_meeting_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:228 | Không | - | - | - | - | - | - | - |

### `_remove_meeting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:250 | Không | - | - | - | - | - | - | - |

### `_unlink_except_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:167 | Không | - | - | - | - | - | You cannot delete appointment '%s'. You must set it to draft before. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:209 | Không | - | state | - | - | - | - | gọi _remove_meeting,write |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:177 | Không | - | state | tạo calendar.event | - | - | - | gọi _prepare_meeting_values,write |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:186 | Không | - | state | - | - | - | - | gọi write |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:173 | Không | - | state | - | - | - | - | gọi _remove_meeting,write |

### `action_open_meeting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:213 | Không | - | - | - | - | - | - | - |

### `action_wizard_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:189 | Không | - | - | - | - | - | - | ref xb_appointment.mail_template_appointment_cancellation,xb_appointment.appointment_cancel_form_view; mở appointment.cancel |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:146 | Có | 1/2 | name | tạo ? | - | - | - | số CT appointment.appointment |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_appointment | Tùy chỉnh Xboss | models/appointment_appointment.py:160 | Có | 0/2 | - | - | - | - | - | gọi _add_followers |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| appointment_appointment_action | Appointments | calendar,tree,form,kanban,activity | - | {'search_default_ftr_state_draft': 1, 'search_default_ftr_state_confirm': 1} | xb_appointment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| appointment_appointment_menu | - | appointment_root_menu | - | xb_appointment |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_appointment_cancellation | Appointment: Appointment Cancellation | [{{ object.company_id.name }}] [Alert] Your Appointment {{ object.name }} is canceled | - | {{ object.partner_id.id }} | xb_appointment |
| appointment_mail_template_confirmation | Appointment Creation | The appointment {{object.appointment_type_id.name}} has been successfully booked | - | {{object.partner_id.id}} | xb_appointment_website |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| appointment_appointment_comp_rule | Appointment multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_appointment |
| appointment_rule_portal | Portal Personal Appointment | [('message_partner_ids','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | xb_appointment |
| appointment_personal_rule | Appointment Personal | [('create_uid','=',user.id)] | ['appointment_group_user_own'] | - | xb_appointment |
| appointment_responsible_rule | Appointment Responsible | [('user_id','=',user.id)] | ['appointment_group_user_own'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'False'} | xb_appointment |
| appointment_follower_rule | Appointment Follower | [('message_partner_ids','in',[user.partner_id.id])] | ['appointment_group_user_own'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_appointment |
| appointment_all_rule | Appointment All | [(1,'=',1)] | ['appointment_group_user_all'] | - | xb_appointment |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| appointment.appointment | Appointment | APM | 5 | - | xb_appointment |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_portal` | R--- | xb_appointment |
| `appointment_group_user_own` | RWCD | xb_appointment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `xb_appointment.appointment_group_user_own` | User: Own Documents Only | base.group_user |
| `xb_appointment.appointment_group_user_all` | User:  All Documents | appointment_group_user_own |
| `website.base.group_portal` | - | website.website_page_controller_expose |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_appointment/models/appointment_appointment.py:137 _message_auto_subscribe_followers | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_appointment/models/appointment_appointment.py:189 action_wizard_cancel | Tham chiếu cứng: xb_appointment.mail_template_appointment_cancellation, xb_appointment.appointment_cancel_form_view |
| env_ref | Trung bình | xb_appointment/models/appointment_appointment.py:330 _get_portal_return_action | Tham chiếu cứng: xb_appointment.appointment_appointment_action |
| sensitive_button_no_group | Trung bình | xb_appointment/views/appointment_appointment_views.xml appointment_appointment_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_appointment/views/appointment_appointment_views.xml appointment_appointment_view_form | Nút Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_appointment/views/appointment_appointment_views.xml appointment_appointment_view_form | Nút Cancel (action_wizard_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_appointment/models/appointment_appointment.py:38 | Trường duration_display không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_appointment/models/appointment_appointment.py:39 | Trường meeting_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_appointment/models/appointment_appointment.py:41 | Trường meeting_location không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:177), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: calendar.event
- Hàm phụ được gọi: _prepare_meeting_values; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_wizard_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:189), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Meetings

- Điểm vào: Meetings (hàm action_open_meeting)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:213), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:173), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _remove_meeting; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:186), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_appointment (models/appointment_appointment.py:146), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
