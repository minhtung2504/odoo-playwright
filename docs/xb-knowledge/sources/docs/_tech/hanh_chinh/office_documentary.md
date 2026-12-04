# Hồ sơ kỹ thuật: `office.documentary`

Mô tả: Office Documentary  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`  
Thuộc tính: _description=Office Documentary, _check_company_auto=True, _order=start_date desc, id

## Số liệu

- Trường: 67 (Xboss 67, chuẩn bị sửa 0)
- Hàm: 44 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 21 (Xboss 21); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 3, 'Trung bình': 20, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_office | Tùy chỉnh Xboss | define | models/office_documentary.py:10 |
| cc1_document | Tùy chỉnh Xboss | extend | models/office_documentary.py:8 |
| hotfix_golive_ce | Tùy chỉnh Xboss | extend | models/office_documentary.py:28 |
| hrr4_documentary | Tùy chỉnh Xboss | extend | models/office_documentary.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_code` (lưu) | - | xb_office:17 | hrr4_documentary |
| Internal Code | `internal_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:18 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_office:19 | - |
| Receipt Date | `receipt_date` | Date | Tùy chỉnh Xboss | True | - | datetime.today() | - | - | xb_office:20 | - |
| Sent Date | `sent_date` | Date | Tùy chỉnh Xboss | False | - | False | - | - | xb_office:21 | hrr4_documentary |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:22 | - |
| End Date | `stop_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:23 | - |
| Date Issued | `date_issued` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:24 | - |
| Person in Charge | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_office:25 | hrr4_documentary |
| Approver | `approval_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_office:27 | - |
| - | `number_of_copy` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:28 | - |
| - | `summary` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:29 | - |
| - | `number_of_page` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:30 | - |
| - | `priority` | Selection | Tùy chỉnh Xboss | - | - | normal | - | `normal` = Normal; `express` = Express | xb_office:31 | - |
| - | `type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `incoming` = Incoming; `outgoing` = Outgoing; `internal` = Internal | xb_office:35 | cc1_document |
| - | `document_type` | Many2one | Tùy chỉnh Xboss | False | - | - | - | office.documentary.type | xb_office:40 | hrr4_documentary |
| - | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.tag | xb_office:41 | - |
| Workspace | `workspace_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | document.workspace | xb_office:42 | - |
| Root Workspace | `root_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_root_workspace` (lưu) | document.workspace | xb_office:43 | - |
| Storage Location | `location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.location | xb_office:44 | - |
| - | `document_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.document | xb_office:45 | - |
| - | `count_document` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_document` | - | xb_office:46 | - |
| - | `content` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:47 | - |
| - | `sender_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_office:48 | - |
| - | `receive_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `company` = Company; `department` = Department; `team` = Team; `employee` = Employee | xb_office:50 | - |
| - | `receiver_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_office:56 | - |
| - | `receiver_team_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.team | xb_office:57 | - |
| - | `receiver_department_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_office:58 | - |
| - | `receiver_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_office:59 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_office:60 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_office:61 | - |
| - | `date_deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:62 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_office:63 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | draft | - | `draft` = Draft; `submit` = Submit; `approved` = Approved; `refuse` = Refuse; `done` = Done; `cancel` = Cancel | xb_office:67 | - |
| - | `is_responsible` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_responsible` | - | xb_office:83 | - |
| - | `can_refuse` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_refuse` | - | xb_office:84 | - |
| - | `is_documentary_admin` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_documentary_admin` | - | xb_office:85 | - |
| Linked Tasks | `linked_task_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | cc1_document:11 | - |
| Linked Task Count | `linked_task_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_count` (lưu) | - | cc1_document:12 | - |
| Need Attachment When Processing | `need_attachment` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_document:13 | - |
| Analytic/Project | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | cc1_document:14 | - |
| Person in Charge | `linked_task_person` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_person` | - | cc1_document:20 | - |
| Status | `linked_task_status` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_status` | - | cc1_document:24 | - |
| Represent Task Deadline | `linked_represent_task_deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_info` (lưu) | - | cc1_document:29 | - |
| Represent Task Stage | `linked_represent_task_stage_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_info` (lưu) | project.task.type | cc1_document:34 | - |
| Task Attachments | `linked_task_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_task_attachment_ids` | ir.attachment | cc1_document:38 | - |
| Related Incoming Document | `incoming_document_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | office.documentary | hrr4_documentary:10 | - |
| - | `outgoing_document_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | office.documentary | hrr4_documentary:11 | - |
| - | `outgoing_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_outgoing_count` | - | hrr4_documentary:12 | - |
| Related Document Number | `incoming_internal_code` | Char | Tùy chỉnh Xboss | - | - | - | related `incoming_document_id.internal_code` | - | hrr4_documentary:13 | - |
| - | `incoming_code` | Char | Tùy chỉnh Xboss | - | - | - | related `incoming_document_id.code` | - | hrr4_documentary:14 | - |
| Related Document Name | `incoming_name` | Char | Tùy chỉnh Xboss | - | - | - | related `incoming_document_id.name` | - | hrr4_documentary:15 | - |
| Receiver | `receiver_ids_char` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_receiver_ids_char` (lưu) | - | hrr4_documentary:16 | - |
| Sender | `sender_id_char` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sender_id_char` (lưu) | - | hrr4_documentary:17 | - |
| Responsible Person | `responsible_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | hrr4_documentary:19 | - |
| Department | `creator_department_ids` | Many2one | Tùy chỉnh Xboss | - | - | - | related `create_user_id.employee_id.department_id` | hr.department | hrr4_documentary:23 | - |
| Process | `process` | Selection | Tùy chỉnh Xboss | - | True | - | - | `overdue` = Overdue; `need_process` = Need to be processed today; `done` = Done; `cancelled` = Cancelled | hrr4_documentary:25 | - |
| Process Compute | `process_compute` | Selection | Tùy chỉnh Xboss | - | True | - | compute `_compute_process_state` | `overdue` = Overdue; `need_process` = Need to be processed today; `done` = Done; `cancelled` = Cancelled | hrr4_documentary:31 | - |
| Handler | `user_html` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_html` | - | hrr4_documentary:37 | - |
| Date Deadline | `deadline_html` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_html` | - | hrr4_documentary:38 | - |
| Resend | `resend` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hrr4_documentary:39 | - |
| User Job | `user_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `user_id.employee_id.job_id` | - | hrr4_documentary:40 | - |
| Approval Job | `approval_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `approval_id.employee_id.job_id` | - | hrr4_documentary:41 | - |
| Supporters | `involved_handler_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | hrr4_documentary:42 | - |
| Followers | `follow_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | hrr4_documentary:43 | - |
| - | `first_pdf_data` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_first_pdf_data` | - | hrr4_documentary:44 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_office |
| `approval_job_id` | related | approval_id.employee_id.job_id | - |
| `can_refuse` | compute | ['state', 'is_responsible', 'is_documentary_admin'] | xb_office |
| `code` | compute | ['date_issued'] | hrr4_documentary |
| `company_id` | field_default | lambda self: self.env.company | xb_office |
| `count_document` | compute | - | xb_office |
| `create_user_id` | field_default | lambda self: self.env.user.id | xb_office |
| `creator_department_ids` | related | create_user_id.employee_id.department_id | - |
| `deadline_html` | compute | ['user_id', 'process'] | hrr4_documentary |
| `first_pdf_data` | compute | - | hrr4_documentary |
| `incoming_code` | related | incoming_document_id.code | - |
| `incoming_internal_code` | related | incoming_document_id.internal_code | - |
| `incoming_name` | related | incoming_document_id.name | - |
| `is_documentary_admin` | compute | ['user_id', 'uid'] | xb_office |
| `is_responsible` | compute | ['user_id', 'uid', 'user_id', 'approval_id', 'type', 'uid'] | hrr4_documentary |
| `linked_represent_task_deadline` | compute | ['linked_task_ids.stage_id', 'linked_task_ids.date_end'] | cc1_document |
| `linked_represent_task_stage_id` | compute | ['linked_task_ids.stage_id', 'linked_task_ids.date_end'] | cc1_document |
| `linked_task_attachment_ids` | compute | ['linked_task_ids.attachment_ids'] | cc1_document |
| `linked_task_count` | compute | ['linked_task_ids'] | cc1_document |
| `linked_task_person` | compute | - | cc1_document |
| `linked_task_status` | compute | - | cc1_document |
| `office_documentary_id` | button_context | active_id | hrr4_documentary %(action_assign_task_popup)d |
| `outgoing_count` | compute | - | hrr4_documentary |
| `priority` | field_default | normal | xb_office |
| `process_compute` | compute | ['date_deadline'] | hrr4_documentary |
| `receipt_date` | field_default | datetime.today() | xb_office |
| `receiver_ids_char` | compute | ['receiver_ids'] | hrr4_documentary |
| `res_id` | create_override | - | xb_office |
| `root_workspace_id` | compute | ['type', 'type', 'type', 'company_id'] | hotfix_golive_ce |
| `sender_id_char` | compute | ['sender_id'] | hrr4_documentary |
| `sent_date` | field_default | - | hrr4_documentary |
| `state` | field_default | draft | xb_office |
| `type` | action_context | 'internal' | xb_office office_documentary_internal_action |
| `type` | action_context | 'incoming' | xb_office office_documentary_imcoming_action |
| `type` | action_context | 'outgoing' | xb_office office_documentary_outgoing_action |
| `type` | action_context | 'incoming' | cc1_document office_documentary_imcoming_detail_action |
| `type` | action_context | 'company_outgoing' | cc1_document office_documentary_company_outgoing_action |
| `type` | action_context | 'chairman_outgoing' | cc1_document office_documentary_chairman_outgoing_action |
| `user_html` | compute | ['user_id', 'process'] | hrr4_documentary |
| `user_id` | field_default | - | hrr4_documentary |
| `user_job_id` | related | user_id.employee_id.job_id | - |
| `workspace_id` | default_get | - | xb_office |
| `workspace_id` | default_get | - | cc1_document |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `code` | `_compute_code` | Có | date_issued | hrr4_documentary/models/office_documentary.py:151 |
| `root_workspace_id` | `_compute_root_workspace` | Có | type, type, type, company_id | hotfix_golive_ce/models/office_documentary.py:32 |
| `count_document` | `_compute_count_document` | Không | - | xb_office/models/office_documentary.py:151 |
| `is_responsible` | `_compute_is_responsible` | Không | user_id, uid, user_id, approval_id, type, uid | hrr4_documentary/models/office_documentary.py:99 |
| `can_refuse` | `_compute_can_refuse` | Không | state, is_responsible, is_documentary_admin | xb_office/models/office_documentary.py:127 |
| `is_documentary_admin` | `_compute_is_documentary_admin` | Không | user_id, uid | xb_office/models/office_documentary.py:190 |
| `linked_task_count` | `_compute_linked_task_count` | Có | linked_task_ids | cc1_document/models/office_documentary.py:67 |
| `linked_task_person` | `_compute_linked_task_person` | Không | - | cc1_document/models/office_documentary.py:88 |
| `linked_task_status` | `_compute_linked_task_status` | Không | - | cc1_document/models/office_documentary.py:128 |
| `linked_represent_task_deadline` | `_compute_linked_task_info` | Có | linked_task_ids.stage_id, linked_task_ids.date_end | cc1_document/models/office_documentary.py:72 |
| `linked_represent_task_stage_id` | `_compute_linked_task_info` | Có | linked_task_ids.stage_id, linked_task_ids.date_end | cc1_document/models/office_documentary.py:72 |
| `linked_task_attachment_ids` | `_compute_linked_task_attachment_ids` | Không | linked_task_ids.attachment_ids | cc1_document/models/office_documentary.py:84 |
| `outgoing_count` | `_compute_outgoing_count` | Không | - | hrr4_documentary/models/office_documentary.py:176 |
| `receiver_ids_char` | `_compute_receiver_ids_char` | Có | receiver_ids | hrr4_documentary/models/office_documentary.py:167 |
| `sender_id_char` | `_compute_sender_id_char` | Có | sender_id | hrr4_documentary/models/office_documentary.py:172 |
| `process_compute` | `_compute_process_state` | Không | date_deadline | hrr4_documentary/models/office_documentary.py:55 |
| `user_html` | `_compute_user_html` | Không | user_id, process | hrr4_documentary/models/office_documentary.py:86 |
| `deadline_html` | `_compute_user_html` | Không | user_id, process | hrr4_documentary/models/office_documentary.py:86 |
| `first_pdf_data` | `_compute_first_pdf_data` | Không | - | hrr4_documentary/models/office_documentary.py:46 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_unique_code` | code, internal_code | Code %(documentary_code)s code already exists; Code %(documentary_code)s code already exists | xb_office/models/office_documentary.py:88 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Cancel | `action_cancel` | object | state != 'submit' or not is_responsible | - | - | xb_office |
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_office |
| Refuse | `action_refuse` | object | state not in ('submit', 'approved') or not can_refuse | - | - | xb_office |
| Approve | `action_approve` | object | state != 'submit' or (not is_responsible and not is_documentary_admin) | - | - | xb_office |
| Mark as Done | `action_done` | object | state not in ('draft', 'approved') or (type != 'incoming' and state == 'draft') | - | - | xb_office |
| Set to Draft | `action_set_to_draft` | object | state != 'cancel' | - | - | xb_office |
| - | `open_document` | object | count_document == 0 | - | - | xb_office |
| Sent a Task | `action_send_task` | object | linked_task_count > 0 or state not in ('approved', 'done') or (not is_responsible and not is_documentary_admin) | - | - | cc1_document |
| - | `action_open_tasks` | object | - | - | - | cc1_document |
| Sent a Task | `action_send_task` | object | linked_task_count > 0 or state not in ('approved', 'done') or (not is_responsible and not is_documentary_admin) | - | - | hrr4_documentary |
| Create Outgoing Document | `action_create_outgoing_document` | object | type !='incoming' or not id | - | - | hrr4_documentary |
| Assign Task | `%(action_assign_task_popup)d` | action | 1 | - | - | hrr4_documentary |
| - | `action_view_outgoing_documents` | object | type != 'incoming' or not outgoing_count | - | - | hrr4_documentary |
| Incoming Document | `action_view_incoming_documents` | object | type != 'outgoing' or not incoming_document_id or not id | - | - | hrr4_documentary |
| Submit | `action_submit` | object | state != 'draft' | - | - | hrr4_documentary |
| Gửi Email | `action_send_email` | object | state in ('done', 'draft') or resend or type == 'incoming' | - | - | hrr4_documentary |
| Gửi Lại Email | `action_send_email` | object | state == 'done' or not resend | - | Bạn có chắc muốn gửi lại email không? | hrr4_documentary |
| Mark as Done | `action_done` | object | state not in ('approved', 'submit') | - | - | hrr4_documentary |
| Set to Draft | `action_set_to_draft` | object | state not in ('submit', 'refuse', 'cancel') | - | - | hrr4_documentary |
| - | `open_document` | object | count_document == 0 | - | - | hrr4_documentary |
| - | `action_open_tasks` | object | - | - | - | hrr4_documentary |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_root_workspace`
Decorator: `api.depends('type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:133 | Không | - | root_workspace_id | - | - | - | - | ref xb_office.document_workspace_incoming_documentary,xb_office.document_workspace_internal_documentary,xb_office.document_workspace_outgoing_documentary |
| 2 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:56 | Có | 1/1 | root_workspace_id | - | - | - | - | ref cc1_document.document_workspace_chairman_documentary,cc1_document.document_workspace_company_documentary |
| 3 | hotfix_golive_ce | Tùy chỉnh Xboss | models/office_documentary.py:32 | Không | - | root_workspace_id | - | - | - | - | gọi _default_root_workspace_data |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:262 | Không | - | state | - | - | - | - | mở ir.actions.client; gọi _process_attached_documents |
| 2 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:218 | Có | 5/2 | - | - | - | - | - | - |
| 3 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:254 | Có | 1/0 | sent_date | - | - | - | - | - |

### `_compute_is_responsible`
Decorator: `api.depends('user_id', 'approval_id', 'type')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:184 | Không | - | is_responsible | - | - | - | - | - |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:99 | Có | 0/1 | is_responsible | - | - | - | - | - |

### `_process_attached_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:195 | Không | - | document_ids, res_id, res_model, tag_ids | - | - | 1 | - | message_post |
| 2 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:213 | Có | 0/1 | - | - | - | - | - | gọi _put_documents_to_storage_location |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:254 | Không | - | state | - | - | - | - | gọi clean_scheduled_activities,write |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:250 | Có | 0/1 | receipt_date | - | - | - | - | gọi write |

### `action_open_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:169 | Không | - | - | - | - | - | - | gọi action_send_task |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:241 | Có | 0/2 | - | - | - | - | - | - |

### `action_send_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:151 | Không | - | default_description, default_name, default_office_documentary_id, default_project_id, default_project_type, default_tag_ids | - | - | 2 | - | - |
| 2 | hotfix_golive_ce | Tùy chỉnh Xboss | models/office_documentary.py:48 | Có | 0/8 | - | - | - | 1 | - | - |

### `action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:288 | Không | - | state | - | - | - | - | gọi clean_scheduled_activities,write |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:297 | Có | 0/1 | date_deadline, user_id | - | - | - | - | gọi write |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:244 | Không | - | state | - | - | - | - | activity_schedule; gọi _process_attached_documents,write |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:286 | Không | - | state | - | - | - | - | **ghi đè không super**; activity_schedule; gọi _process_attached_documents,write |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:143 | Có | 0/2 | res_id | tạo ? | - | 1 | - | - |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:117 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:112 | Có | 0/3 | workspace_id | - | - | - | - | ref xb_office.document_workspace_incoming_documentary,xb_office.document_workspace_internal_documentary,xb_office.document_workspace_outgoing_documentary |
| 2 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:43 | Có | 0/3 | workspace_id | - | - | - | - | ref cc1_document.document_workspace_company_documentary,cc1_document.document_workspace_chairman_documentary |

### `_check_unique_code`
Decorator: `api.constrains('code', 'internal_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:88 | Không | - | - | - | - | - | Code %(documentary_code)s code already exists; Code %(documentary_code)s code already exists | - |

### `_compute_can_refuse`
Decorator: `api.depends('state', 'is_responsible', 'is_documentary_admin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:127 | Không | - | can_refuse | - | - | - | - | - |

### `_compute_code`
Decorator: `api.depends('date_issued')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:151 | Không | - | code | - | - | - | - | - |

### `_compute_count_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:151 | Không | - | count_document | - | - | - | - | - |

### `_compute_first_pdf_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:46 | Không | - | first_pdf_data | - | - | - | - | - |

### `_compute_is_documentary_admin`
Decorator: `api.depends('user_id')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:190 | Không | - | is_documentary_admin | - | - | - | - | - |

### `_compute_linked_task_attachment_ids`
Decorator: `api.depends('linked_task_ids.attachment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:84 | Không | - | linked_task_attachment_ids | - | - | - | - | - |

### `_compute_linked_task_count`
Decorator: `api.depends('linked_task_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:67 | Không | - | linked_task_count | - | - | - | - | - |

### `_compute_linked_task_info`
Decorator: `api.depends('linked_task_ids.stage_id', 'linked_task_ids.date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:72 | Không | - | linked_represent_task_deadline, linked_represent_task_stage_id | - | - | - | - | - |

### `_compute_linked_task_person`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:88 | Không | - | linked_task_person | - | - | - | - | - |

### `_compute_linked_task_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:128 | Không | - | linked_task_status | - | - | - | - | - |

### `_compute_outgoing_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:176 | Không | - | outgoing_count | - | - | - | - | - |

### `_compute_process_from_date`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:70 | Không | - | - | - | - | - | - | - |

### `_compute_process_state`
Decorator: `api.depends('date_deadline')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:55 | Không | - | process, process_compute | - | - | 1 | - | gọi _compute_process_from_date |

### `_compute_receiver_ids_char`
Decorator: `api.depends('receiver_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:167 | Không | - | receiver_ids_char | - | - | - | - | - |

### `_compute_sender_id_char`
Decorator: `api.depends('sender_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:172 | Không | - | sender_id_char | - | - | - | - | - |

### `_compute_user_html`
Decorator: `api.depends('user_id', 'process')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:86 | Không | - | deadline_html, user_html | - | - | - | - | - |

### `_default_root_workspace_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_golive_ce | Tùy chỉnh Xboss | models/office_documentary.py:39 | Không | - | - | - | - | - | - | ref xb_office.document_workspace_incoming_documentary,xb_office.document_workspace_internal_documentary,xb_office.document_workspace_outgoing_documentary,cc1_document.document_workspace_chairman_docum |

### `_invite_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:142 | Không | - | - | tạo mail.wizard.invite | - | - | - | - |

### `_load_attachment_from_path`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:182 | Không | - | attachment_ids | tạo ? | - | 1 | - | gọi write |

### `_put_documents_to_storage_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/office_documentary.py:203 | Không | - | - | - | - | 1 | - | - |

### `_send_follow_invitation_to_receivers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:180 | Không | - | - | - | - | 3 | - | gọi _invite_followers |

### `_sync_followers_and_notify`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:108 | Không | - | - | - | - | - | - | gọi _send_follow_invitation_to_receivers |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:284 | Không | - | state | - | - | - | - | gọi clean_scheduled_activities,write |

### `action_create_outgoing_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:207 | Không | - | - | - | - | - | - | mở office.documentary |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:258 | Không | - | state | - | - | - | - | gọi clean_scheduled_activities,write |

### `action_send_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:261 | Không | - | sent_date | - | - | - | - | ref hrr4_documentary.view_send_email_wizard_form; mở send.email.wizard |

### `action_view_incoming_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:221 | Không | - | - | - | - | - | - | mở office.documentary |

### `action_view_outgoing_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:231 | Không | - | - | - | - | - | - | mở office.documentary |

### `clean_scheduled_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:175 | Không | - | - | - | - | - | - | - |

### `open_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:155 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_office | Tùy chỉnh Xboss | models/office_documentary.py:169 | Có | 2/0 | - | - | - | - | You can only remove a draft documentary | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/office_documentary.py:122 | Có | 2/3 | - | - | - | - | - | gọi _send_follow_invitation_to_receivers |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| hotfix_golive_ce | models/office_documentary.py:25 | `CC1_DocumentOfficeDocumentary` | `default_get` | `cc1_document_default_get` | office.documentary |
| hotfix_golive_ce | models/office_documentary.py:26 | `XB_OfficeDocumentary` | `default_get` | `xb_office_default_get` | office.documentary |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| office_documentary_all_action | All Documentary | form | - | {'create': 0, 'write': 0, 'unlink': 0} | xb_office |
| office_documentary_internal_action | Internal Documentary | form | [('type', '=', 'internal')] | {'default_type': 'internal'} | xb_office |
| office_documentary_imcoming_action | Incoming Documentary | form | [('type', '=', 'incoming')] | {'default_type': 'incoming'} | xb_office |
| office_documentary_outgoing_action | Outgoing Documentary | form | [('type', '=', 'outgoing')] | {'default_type': 'outgoing'} | xb_office |
| office_documentary_imcoming_detail_action | Incoming Documentary Details | tree,kanban,form | [('type', '=', 'incoming')] | {'default_type': 'incoming'} | cc1_document |
| office_documentary_company_outgoing_action | Company Outgoing Documentary | form | [('type', '=', 'company_outgoing')] | {'default_type': 'company_outgoing'} | cc1_document |
| office_documentary_chairman_outgoing_action | Chairman Outgoing Documentary | form | [('type', '=', 'chairman_outgoing')] | {'default_type': 'chairman_outgoing'} | cc1_document |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| official_notification_menu | Internal Notification | office_documentary_menu_root | - | xb_office |
| office_document_imcoming_menu | Incoming Documentary | office_documentary_menu_root | - | xb_office |
| office_document_outgoing_menu | Outgoing Documentary | office_documentary_menu_root | - | xb_office |
| office_document_imcoming_detail_menu | Incoming Documentary Details | xb_office.office_documentary_menu_root | - | cc1_document |
| office_document_imcoming_detail_menu | Company Documentary | xb_office.office_documentary_menu_root | - | cc1_document |
| office_document_chairman_detail_menu | Chairman Documentary | xb_office.office_documentary_menu_root | - | cc1_document |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_office_documentary_list | Office Documentary List Report | qweb-html | cc1_document.report_office_documentary_list | - | cc1_document |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| office_documentary_action_done_batch | Mark as Done in Batch | code | xb_office.model_office_documentary | cc1_document |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| office_documentary_rule_multi_company | Office Documentary: Multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_office |
| document_document_rule_user | Document Document: documentary user | ['\|', '\|', ('user_id', '=', user.id), ('create_user_id', '=', user.id), ('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_office |
| document_document_rule_officer | Document Document: documentary officer | [(1, '=', 1)] | ['xb_office.document_group_approval', 'xb_office.document_group_office_user'] | - | xb_office |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_document_base.document_group_user` | RWC- | xb_office |
| `base.group_user` | RWC- | xb_office |
| `xb_document_base.document_group_manager` | RWCD | xb_office |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_document_base.document_group_user` | Officer | base.group_user |
| `xb_document_base.document_group_manager` | Administrator | document_group_user |
| `project.base.group_user` | - | group_project_milestone |
| `xb_office.document_group_office_user` | Documentary Officer | xb_document_base.document_group_view_all_user |
| `xb_office.document_group_approval` | Documentary Approvals | document_group_office_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hrr4_documentary/models/office_documentary.py:286 action_submit | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | hotfix_golive_ce/models/office_documentary.py:25 | Gán thay hàm CC1_DocumentOfficeDocumentary.default_get = cc1_document_default_get: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_golive_ce/models/office_documentary.py:26 | Gán thay hàm XB_OfficeDocumentary.default_get = xb_office_default_get: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | xb_office/models/office_documentary.py:112 default_get | Tham chiếu cứng: xb_office.document_workspace_incoming_documentary, xb_office.document_workspace_internal_documentary, xb_office.document_workspace_outgoing_documentary |
| env_ref | Trung bình | cc1_document/models/office_documentary.py:43 default_get | Tham chiếu cứng: cc1_document.document_workspace_company_documentary, cc1_document.document_workspace_chairman_documentary |
| env_ref | Trung bình | xb_office/models/office_documentary.py:133 _compute_root_workspace | Tham chiếu cứng: xb_office.document_workspace_incoming_documentary, xb_office.document_workspace_internal_documentary, xb_office.document_workspace_outgoing_documentary |
| env_ref | Trung bình | cc1_document/models/office_documentary.py:56 _compute_root_workspace | Tham chiếu cứng: cc1_document.document_workspace_chairman_documentary, cc1_document.document_workspace_company_documentary |
| sudo | Trung bình | xb_office/models/office_documentary.py:143 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_office/models/office_documentary.py:195 _process_attached_documents | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_document/models/office_documentary.py:151 action_send_task | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_golive_ce/models/office_documentary.py:48 action_send_task | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_document/models/office_documentary.py:182 _load_attachment_from_path | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_document/models/office_documentary.py:203 _put_documents_to_storage_location | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | hotfix_golive_ce/models/office_documentary.py:39 _default_root_workspace_data | Tham chiếu cứng: xb_office.document_workspace_incoming_documentary, xb_office.document_workspace_internal_documentary, xb_office.document_workspace_outgoing_documentary, cc1_document.document_workspac |
| sudo | Trung bình | hrr4_documentary/models/office_documentary.py:55 _compute_process_state | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hrr4_documentary/models/office_documentary.py:180 _send_follow_invitation_to_receivers | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | hrr4_documentary/models/office_documentary.py:261 action_send_email | Tham chiếu cứng: hrr4_documentary.view_send_email_wizard_form |
| sensitive_button_no_group | Trung bình | xb_office/views/office_documentary_views.xml office_documentary_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_office/views/office_documentary_views.xml office_documentary_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_office/views/office_documentary_views.xml office_documentary_view_form | Nút Mark as Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_office/views/office_documentary_views.xml office_documentary_view_form | Nút Set to Draft (action_set_to_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hrr4_documentary/views/office_documentary_base.xml office_documentary_view_form_base | Nút Mark as Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hrr4_documentary/views/office_documentary_base.xml office_documentary_view_form_base | Nút Set to Draft (action_set_to_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_office/models/office_documentary.py:29 | Trường summary không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/office_documentary.py:45 | Trường document_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/office_documentary.py:60 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:11 | Trường outgoing_document_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:14 | Trường incoming_code không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:37 | Trường user_html không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:38 | Trường deadline_html không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:40 | Trường user_job_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:41 | Trường approval_job_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/office_documentary.py:44 | Trường first_pdf_data không có trên view nào đã quét |
