# Hồ sơ kỹ thuật: `helpdesk.ticket`

Mô tả: Helpdesk Ticket  
Loại: model  
Kế thừa: `portal.mixin`, `rating.mixin`, `mail.thread`, `mail.activity.mixin`, `mail.tracking.duration.mixin`, `html.field.history.mixin`  
Thuộc tính: _description=Helpdesk Ticket, _order=priority_level desc, id desc

## Số liệu

- Trường: 41 (Xboss 41, chuẩn bị sửa 0)
- Hàm: 39 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 1; record rule 6
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 4, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_helpdesk | Tùy chỉnh Xboss | define | models/helpdesk_ticket.py:24 |
| cc1_helpdesk | Tùy chỉnh Xboss | extend | models/helpdesk_ticket.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Subject | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_helpdesk:51 | - |
| Description Hint | `description_hint` | Text | Tùy chỉnh Xboss | - | - | - | related `ticket_type_id.description` | - | xb_helpdesk:52 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_helpdesk:53 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_helpdesk:54 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_helpdesk:55 | - |
| - | `allowed_type_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `team_id.ticket_type_ids` | - | xb_helpdesk:56 | - |
| Ticket Type | `ticket_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | helpdesk.ticket.type | xb_helpdesk:57 | - |
| Attachments | `attachment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_helpdesk:64 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | helpdesk.tag | xb_helpdesk:65 | - |
| Assigned To | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_helpdesk:66 | - |
| Helpdesk Team | `team_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company.default_helpdesk_team_id | - | helpdesk.team | xb_helpdesk:68 | - |
| Priority | `priority_level` | Selection | Tùy chỉnh Xboss | - | - | 0 | - | `0` = None Priority; `1` = Low Priority; `2` = High Priority; `3` = Urgent | xb_helpdesk:75 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_helpdesk:81 | - |
| Email | `email_from` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_email_from` (lưu) | - | xb_helpdesk:82 | - |
| Formatted Email | `email_formatted` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_email_formatted` | - | xb_helpdesk:85 | - |
| Contact Name | `contact_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_helpdesk:86 | - |
| Send Notification Email | `send_notification_email` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_helpdesk:87 | - |
| Stage | `stage_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | helpdesk.stage | xb_helpdesk:89 | - |
| Kanban State | `kanban_state` | Selection | Tùy chỉnh Xboss | - | - | normal | - | `normal` = Grey; `done` = Green; `blocked` = Red | xb_helpdesk:93 | - |
| Assign Date | `assign_date` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_assign_date` (lưu) | - | xb_helpdesk:98 | - |
| Close Date | `close_date` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_close_date` (lưu) | - | xb_helpdesk:102 | - |
| Assigning Duration | `assign_duration` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_assign_duration` (lưu) | - | xb_helpdesk:107 | - |
| Resolving Duration | `resolved_duration` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_resolved_duration` (lưu) | - | xb_helpdesk:111 | - |
| Ticket Life | `ticket_life` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_ticket_life` (lưu) | - | xb_helpdesk:115 | - |
| Color Index | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_helpdesk:117 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `team_id.company_id` | res.company | xb_helpdesk:118 | - |
| Customer Ratings | `rating_status` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_customer_ratings` (lưu) | `stage` = Rating when changing stage; `periodic` = Periodical Rating; `no` = No rating | xb_helpdesk:119 | - |
| Rating Frequency | `rating_status_period` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_customer_ratings` (lưu) | `daily` = Daily; `weekly` = Weekly; `bimonthly` = Twice a Month; `monthly` = Once a Month; `quarterly` = Quarterly; `yearly` = Yearly | xb_helpdesk:128 | - |
| Rating visible publicly | `portal_show_rating` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_customer_ratings` (lưu) | - | xb_helpdesk:136 | - |
| Kanban Blocked Explanation | `legend_blocked` | Char | Tùy chỉnh Xboss | - | True | - | related `stage_id.legend_blocked` | - | xb_helpdesk:138 | - |
| Kanban Valid Explanation | `legend_done` | Char | Tùy chỉnh Xboss | - | True | - | related `stage_id.legend_done` | - | xb_helpdesk:139 | - |
| Kanban Ongoing Explanation | `legend_normal` | Char | Tùy chỉnh Xboss | - | True | - | related `stage_id.legend_normal` | - | xb_helpdesk:140 | - |
| Kanban State Label | `kanban_state_label` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_state_label` | - | xb_helpdesk:141 | - |
| SLAs | `sla_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_sla_ids` (lưu) | helpdesk.sla | xb_helpdesk:143 | - |
| SLA Status | `sla_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_sla_line_ids` (lưu) | helpdesk.sla.line | xb_helpdesk:144 | - |
| Properties | `ticket_properties` | Properties | Tùy chỉnh Xboss | - | - | - | - | - | xb_helpdesk:146 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | cc1_helpdesk:9 | - |
| Phone | `phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_helpdesk:10 | - |
| Deadline | `deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_helpdesk:11 | - |
| Planned Date | `planned_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_helpdesk:12 | - |
| Emails to Followers | `email_followers` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_helpdesk:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_helpdesk |
| `allowed_type_ids` | related | team_id.ticket_type_ids | - |
| `assign_date` | compute | ['user_id'] | xb_helpdesk |
| `assign_duration` | compute | ['assign_date'] | xb_helpdesk |
| `close_date` | compute | ['stage_id'] | xb_helpdesk |
| `company_id` | related | team_id.company_id | - |
| `company_id` | default_get | - | xb_helpdesk |
| `department_id` | create_override | - | cc1_helpdesk |
| `description_hint` | related | ticket_type_id.description | - |
| `email_formatted` | compute | ['contact_name', 'email_from'] | xb_helpdesk |
| `email_from` | onchange | ['partner_id'] | xb_helpdesk _onchange_partner_id |
| `email_from` | compute | ['partner_id'] | xb_helpdesk |
| `kanban_state` | field_default | normal | xb_helpdesk |
| `kanban_state_label` | compute | ['stage_id', 'kanban_state'] | xb_helpdesk |
| `legend_blocked` | related | stage_id.legend_blocked | - |
| `legend_done` | related | stage_id.legend_done | - |
| `legend_normal` | related | stage_id.legend_normal | - |
| `phone` | create_override | - | cc1_helpdesk |
| `portal_show_rating` | compute | ['team_id'] | xb_helpdesk |
| `priority_level` | field_default | 0 | xb_helpdesk |
| `rating_status` | compute | ['team_id'] | xb_helpdesk |
| `rating_status_period` | compute | ['team_id'] | xb_helpdesk |
| `resolved_duration` | compute | ['assign_date', 'close_date'] | xb_helpdesk |
| `send_notification_email` | field_default | - | xb_helpdesk |
| `sequence` | field_default | 10 | xb_helpdesk |
| `sla_ids` | compute | ['team_id', 'tag_ids', 'priority_level', 'ticket_type_id', 'team_id.sla_ids.minimum_priority', 'team_id.sla_ids.ticket_type_ids', 'team_id.sla_ids.tag_ids'] | xb_helpdesk |
| `sla_line_ids` | compute | ['sla_ids'] | xb_helpdesk |
| `stage_id` | default_get | - | xb_helpdesk |
| `stage_id` | create_override | - | xb_helpdesk |
| `stage_id` | onchange | ['team_id'] | xb_helpdesk _onchange_team_id |
| `team_id` | field_default | lambda self: self.env.company.default_helpdesk_team_id | xb_helpdesk |
| `team_id` | default_get | - | xb_helpdesk |
| `team_id` | action_context | active_id | xb_helpdesk ticket_priority_kanban_view_from_team_kanban_action |
| `ticket_life` | compute | ['close_date'] | xb_helpdesk |
| `user_id` | default_get | - | xb_helpdesk |
| `user_id` | create_override | - | xb_helpdesk |
| `user_id` | onchange | ['team_id'] | xb_helpdesk _onchange_team_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_partner_id` | partner_id | email_from | xb_helpdesk/models/helpdesk_ticket.py:287 |
| `_onchange_team_id` | team_id | stage_id, user_id | xb_helpdesk/models/helpdesk_ticket.py:294 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `email_from` | `_compute_email_from` | Có | partner_id | xb_helpdesk/models/helpdesk_ticket.py:176 |
| `email_formatted` | `_compute_email_formatted` | Không | contact_name, email_from | xb_helpdesk/models/helpdesk_ticket.py:184 |
| `assign_date` | `_compute_assign_date` | Có | user_id | xb_helpdesk/models/helpdesk_ticket.py:202 |
| `close_date` | `_compute_close_date` | Có | stage_id | xb_helpdesk/models/helpdesk_ticket.py:193 |
| `assign_duration` | `_compute_assign_duration` | Có | assign_date | xb_helpdesk/models/helpdesk_ticket.py:211 |
| `resolved_duration` | `_compute_resolved_duration` | Có | assign_date, close_date | xb_helpdesk/models/helpdesk_ticket.py:219 |
| `ticket_life` | `_compute_ticket_life` | Có | close_date | xb_helpdesk/models/helpdesk_ticket.py:227 |
| `rating_status` | `_compute_customer_ratings` | Có | team_id | xb_helpdesk/models/helpdesk_ticket.py:270 |
| `rating_status_period` | `_compute_customer_ratings` | Có | team_id | xb_helpdesk/models/helpdesk_ticket.py:270 |
| `portal_show_rating` | `_compute_customer_ratings` | Có | team_id | xb_helpdesk/models/helpdesk_ticket.py:270 |
| `kanban_state_label` | `_compute_kanban_state_label` | Không | stage_id, kanban_state | xb_helpdesk/models/helpdesk_ticket.py:260 |
| `sla_ids` | `_compute_sla_ids` | Có | team_id, tag_ids, priority_level, ticket_type_id, team_id.sla_ids.minimum_priority, team_id.sla_ids.ticket_type_ids, team_id.sla_ids.tag_ids | xb_helpdesk/models/helpdesk_ticket.py:235 |
| `sla_line_ids` | `_compute_sla_line_ids` | Có | sla_ids | xb_helpdesk/models/helpdesk_ticket.py:247 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_ticket_type_id` | ticket_type_id, team_id | The ticket type '%s' is not available for the team '%s'. Please change the type or adjust the team settings. | xb_helpdesk/models/helpdesk_ticket.py:167 |
| `_check_constrains_stage_id` | stage_id | You do not have the right set to Cancelled for Ticket '%s', only the Team Leader can do this. | xb_helpdesk/models/helpdesk_ticket.py:277 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_view_all_rating` | object | not rating_count | xb_helpdesk.group_helpdesk_rating | - | xb_helpdesk |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:301 | Có | 3/2 | stage_id, user_id | tạo ? | - | - | - | - |
| 2 | cc1_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:18 | Có | 1/2 | department_id, phone | tạo ? | - | - | - | - |

### `_add_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:433 | Không | - | - | - | - | 1 | - | message_notify |

### `_check_constrains_stage_id`
Decorator: `api.constrains('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:277 | Không | - | - | - | - | - | You do not have the right set to Cancelled for Ticket '%s', only the Team Leader can do this. | ref xb_helpdesk.helpdesk_stage_cancelled |

### `_check_ticket_type_id`
Decorator: `api.constrains('ticket_type_id', 'team_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:167 | Không | - | - | - | - | - | The ticket type '%s' is not available for the team '%s'. Please change the type or adjust the team settings. | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:254 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_assign_date`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:202 | Không | - | assign_date | - | - | - | - | - |

### `_compute_assign_duration`
Decorator: `api.depends('assign_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:211 | Không | - | assign_duration | - | - | - | - | - |

### `_compute_close_date`
Decorator: `api.depends('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:193 | Không | - | close_date | - | - | - | - | - |

### `_compute_customer_ratings`
Decorator: `api.depends('team_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:270 | Không | - | portal_show_rating, rating_status, rating_status_period | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:379 | Không | - | - | - | - | - | - | - |

### `_compute_email_formatted`
Decorator: `api.depends('contact_name', 'email_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:184 | Không | - | email_formatted | - | - | - | - | - |

### `_compute_email_from`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:176 | Không | - | email_from | - | - | - | - | - |

### `_compute_kanban_state_label`
Decorator: `api.depends('stage_id', 'kanban_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:260 | Không | - | kanban_state_label | - | - | - | - | - |

### `_compute_resolved_duration`
Decorator: `api.depends('assign_date', 'close_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:219 | Không | - | resolved_duration | - | - | - | - | - |

### `_compute_sla_ids`
Decorator: `api.depends('team_id', 'tag_ids', 'priority_level', 'ticket_type_id', 'team_id.sla_ids.minimum_priority', 'team_id.sla_ids.ticket_type_ids', 'team_id.sla_ids.tag_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:235 | Không | - | sla_ids | - | - | - | - | - |

### `_compute_sla_line_ids`
Decorator: `api.depends('sla_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:247 | Không | - | sla_line_ids | - | - | - | - | - |

### `_compute_ticket_life`
Decorator: `api.depends('close_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:227 | Không | - | ticket_life | - | - | - | - | - |

### `_cron_send_rating_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:428 | Không | - | - | - | - | - | - | - |

### `_expand_group_stage`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:44 | Không | - | - | - | - | - | - | - |

### `_get_versioned_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:40 | Không | - | - | - | - | - | - | - |

### `_message_track_post_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:517 | Có | 1/0 | - | - | - | - | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:287 | Không | - | email_from | - | - | - | - | - |

### `_onchange_team_id`
Decorator: `api.onchange('team_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:294 | Không | - | stage_id, user_id | - | - | - | - | - |

### `_prepare_dashboard_ticket_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:523 | Không | - | - | - | - | - | - | - |

### `_rating_get_parent_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:394 | Không | - | - | - | - | - | - | - |

### `_send_ticket_rating_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:421 | Không | - | - | - | - | - | - | gọi get_lang |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:452 | Có | 2/0 | - | - | - | - | - | ref xb_helpdesk.mt_ticket_blocked,xb_helpdesk.mt_ticket_ready,xb_helpdesk.mt_ticket_stage |

### `_track_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:405 | Có | 0/3 | stage_id | - | - | - | - | - |

### `action_view_all_rating`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:360 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:387 | Có | 2/0 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:149 | Có | 0/3 | company_id, stage_id, team_id, user_id | - | - | - | - | - |

### `get_lang`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:416 | Không | - | - | - | - | - | - | - |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:482 | Có | 0/2 | contact_name, description, email_from, name, partner_id | - | - | - | - | - |

### `message_post`
Decorator: `api.returns('mail.message', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:463 | Có | 5/0 | - | - | - | - | - | message_post |

### `prepare_partner_to_mail_template_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:398 | Không | - | - | - | - | - | - | - |

### `rating_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:514 | Có | 0/0 | - | - | - | - | - | - |

### `retrieve_dashboard`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:535 | Không | - | all_high_priority, all_low_priority, all_priority, all_urgent_priority, month_average_rating_tickets, month_closed_tickets, today_average_rating_tickets, today_closed_tickets, week_average_rating_tick | - | - | - | - | gọi _prepare_dashboard_ticket_domain |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:356 | Có | 0/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/helpdesk_ticket.py:317 | Có | 4/3 | kanban_state, user_id | - | - | 2 | - | gọi _add_followers |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| ticket_priority_kanban_view_from_team_kanban_action | Tickets Priority | kanban,tree,form,pivot,calendar,graph | [('team_id', '=', active_id)] | {'default_team_id': active_id,} | xb_helpdesk |
| my_tickets_action | My Tickets | kanban,tree,form,pivot,calendar,graph | - | {'search_default_ftr_myticket': 1, 'search_default_ftr_assigned_to_me': 1} | xb_helpdesk |
| all_tickets_action | All Tickets | kanban,tree,form,pivot,calendar,graph | - | - | xb_helpdesk |
| ticket_action_dashboard_list | My Tickets | kanban,tree,form,pivot,calendar,graph | - | - | xb_helpdesk |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| my_tickets_menu | My Tickets | xb_helpdesk.ticket_menu | - | xb_helpdesk |
| all_tickets_menu | All Tickets | xb_helpdesk.ticket_menu | xb_helpdesk.group_helpdesk_admin | xb_helpdesk |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_rating_ticket | Ticket: Send rating | None days | - | model._cron_send_rating_ticket() | xb_helpdesk |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_helpdesk_ticket_new | Ticket: New | Ticket {{object.name or 'n/a' }} (#{{object.id}}) | - | {{object.partner_id.id if object.partner_id.email and object.send_notification_email else ''}} | xb_helpdesk |
| email_template_helpdesk_ticket_assigned | Ticket: Assigned | Ticket {{object.name or 'n/a' }} (#{{object.id}}) | {{(object.email_from if not object.sudo().partner_id.email or object.sudo().partner_id.email != object.email_from else '')}} | {{object.prepare_partner_to_mail_template_data()}} | xb_helpdesk |
| email_template_helpdesk_ticket_resolved | Ticket: Resolved | Ticket {{object.name or 'n/a' }} (#{{object.id}}) | {{(object.email_from if not object.sudo().partner_id.email or object.sudo().partner_id.email != object.email_from else '')}} | {{object.prepare_partner_to_mail_template_data()}} | xb_helpdesk |
| email_template_helpdesk_ticket_cancelled | Ticket: Cancelled | Ticket (Ref {{object.name or 'n/a' }}) | {{(object.email_from if not object.sudo().partner_id.email or object.sudo().partner_id.email != object.email_from else '')}} | {{object.prepare_partner_to_mail_template_data()}} | xb_helpdesk |
| rating_ticket_email_template | Ticket: Rating Request | {{object.company_id.name}}: Satisfaction Survey | {{(object.email_from if not object.sudo().partner_id.email or object.sudo().partner_id.email != object.email_from else '') }} | {{object.prepare_partner_to_mail_template_data()}} | xb_helpdesk |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| helpdesk_ticket_company_rule | Ticket: Multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_helpdesk |
| helpdesk_ticket_all | Ticket: Manager users: all tickets | [(1, '=', 1)] | ['xb_helpdesk.group_helpdesk_admin'] | - | xb_helpdesk |
| helpdesk_ticket_rule_portal | Ticket: Portal users: create/read only (created) | ['\|', 				('create_uid', '=', user.id), 				('partner_id', '=', user.partner_id.id)] | ['base.group_portal'] | {'write': 'False', 'unlink': 'False'} | xb_helpdesk |
| helpdesk_ticket_employee_assigned_rule | Ticket: Employee users: create/read/write | ['\|','\|', 				('create_uid', '=', user.id), 				('user_id', '=', user.id), 				('message_partner_ids', 'in', [user.partner_id.id]), 				] | ['base.group_user'] | {'write': 'True', 'unlink': 'False'} | xb_helpdesk |
| helpdesk_ticket_employee_deleted_rule | Ticket: Employee users: unlink (created) | [('create_uid', '=', user.id)] | ['base.group_user'] | {'read': 'False', 'write': 'False', 'create': 'False', 'unlink': 'True'} | xb_helpdesk |
| helpdesk_ticket_company_rule | Ticket: Team leader: Read helpdesk by team | [('team_id.team_leader_id', '=', user.id)] | ['xb_helpdesk.group_helpdesk_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_helpdesk |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_portal` | R-C- | xb_helpdesk |
| `base.group_user` | RWCD | xb_helpdesk |
| `xb_helpdesk.group_helpdesk_user` | RWCD | xb_helpdesk |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_helpdesk.group_helpdesk_user` | User | base.group_user |
| `xb_helpdesk.group_helpdesk_admin` | Administrator | group_helpdesk_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_helpdesk/models/helpdesk_ticket.py:277 _check_constrains_stage_id | Tham chiếu cứng: xb_helpdesk.helpdesk_stage_cancelled |
| sudo | Trung bình | xb_helpdesk/models/helpdesk_ticket.py:317 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_helpdesk/models/helpdesk_ticket.py:433 _add_followers | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_helpdesk/models/helpdesk_ticket.py:452 _track_subtype | Tham chiếu cứng: xb_helpdesk.mt_ticket_blocked, xb_helpdesk.mt_ticket_ready, xb_helpdesk.mt_ticket_stage |
| field_not_on_view | Thấp | xb_helpdesk/models/helpdesk_ticket.py:64 | Trường attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_helpdesk/models/helpdesk_ticket.py:141 | Trường kanban_state_label không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_helpdesk/models/helpdesk_ticket.py:143 | Trường sla_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_helpdesk/models/helpdesk_ticket.py:15 | Trường email_followers không có trên view nào đã quét |
| cron | Thông tin | xb_helpdesk/data/rating_cron.xml | Cron Ticket: Send rating (None days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_view_all_rating

- Điểm vào: action_view_all_rating (hàm action_view_all_rating)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_helpdesk (models/helpdesk_ticket.py:360), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_helpdesk (models/helpdesk_ticket.py:301), Tùy chỉnh Xboss, gọi super
  2. cc1_helpdesk (models/helpdesk_ticket.py:18), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
