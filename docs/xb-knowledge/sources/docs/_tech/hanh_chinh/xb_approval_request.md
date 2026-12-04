# Hồ sơ kỹ thuật: `xb.approval.request`

Mô tả: Approval Request  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `xb.approval.multi.company.mixin`  
Thuộc tính: _description=Approval Request, _order=create_date desc, _check_company_auto=True

## Số liệu

- Trường: 69 (Xboss 69, chuẩn bị sửa 0)
- Hàm: 403 (ghi đè hàm chuẩn 0, ghi đè không gọi super 9)
- Nút: 12 (Xboss 12); báo cáo 1; cron 2; record rule 4
- Phát hiện: {'Cao': 9, 'Trung bình': 99, 'Thấp': 16, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_approval_document | Tùy chỉnh Xboss | define | models/approval_request.py:75 |
| xb_approval_document | Tùy chỉnh Xboss | extend | models/approval_request_document.py:288 |
| xb_approval_document | Tùy chỉnh Xboss | extend | models/approval_request_return.py:11 |
| xb_approval_document | Tùy chỉnh Xboss | extend | models/approval_request_workflow_mode.py:7 |
| hotfix_xb_approval_document | Tùy chỉnh Xboss | extend | models/approval_request.py:8 |
| xb_approval_document_notify | Tùy chỉnh Xboss | extend | models/approval_request.py:4 |
| xb_approval_document_notify | Tùy chỉnh Xboss | extend | models/approval_request_workflow_notify.py:4 |
| xb_approval_document_qr_hash_data | Tùy chỉnh Xboss | extend | models/approval_request.py:4 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request.py:31 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request_append_step.py:4 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request_build_steps.py:6 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request_return.py:4 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request_workflow_mode.py:4 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/approval_request_workflow_return.py:4 |
| xb_approval_document_report | Tùy chỉnh Xboss | extend | models/report_pdf_preview.py:88 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_approval_document:82 | - |
| Shared companies | `allow_company_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_approval_document:89 | - |
| Security companies | `security_company_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_security_company_ids` (lưu) | res.company | xb_approval_document:99 | - |
| Shared company names | `allow_company_names` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_company_names` | - | xb_approval_document:109 | - |
| Participant users | `participant_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_participant_user_ids` (lưu) | res.users | xb_approval_document:114 | - |
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_approval_document:129 | - |
| - | `code` | Char | Tùy chỉnh Xboss | - | - | New | - | - | xb_approval_document:130 | - |
| Document reference | `document_ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approval_document:131 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.tag | xb_approval_document:138 | - |
| - | `type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | xb.approval.type | xb_approval_document:146 | - |
| Type allows Add Step | `type_allow_insert_step` | Boolean | Tùy chỉnh Xboss | - | - | - | related `type_id.allow_insert_step` | - | xb_approval_document:165 | - |
| Type allows primary file preview | `type_allow_preview_primary_file` | Boolean | Tùy chỉnh Xboss | - | - | - | related `type_id.allow_preview_primary_file` | - | xb_approval_document:177 | - |
| Type allows Change Assignees | `type_allow_change_assignee_on_request` | Boolean | Tùy chỉnh Xboss | - | - | - | related `type_id.allow_change_assignee_on_request` | - | xb_approval_document:182 | - |
| - | `request_user_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user | - | res.users | xb_approval_document:194 | - |
| Requester department | `requester_department_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.department | xb_approval_document:201 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `running` = Running; `confirmed` = Confirmed; `signing` = Waiting for signature; `done` = Done; `cancelled` = Canceled | xb_approval_document:213 | - |
| PDF Document | `document_attachment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_approval_document:228 | - |
| Upload PDF | `pdf_upload` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_approval_document:238 | - |
| Upload PDF filename | `pdf_upload_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approval_document:249 | - |
| Steps | `step_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.request.step | xb_approval_document:253 | - |
| - | `current_step_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | xb.approval.request.step | xb_approval_document:254 | - |
| Current actor | `current_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_approval_document:255 | - |
| QR Code | `qr_code_image` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | xb_approval_document:263 | - |
| - | `share_token` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_approval_document:270 | - |
| - | `share_expire_at` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_approval_document:271 | - |
| - | `share_url` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_share_url` | - | xb_approval_document:276 | - |
| - | `comment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.comment | xb_approval_document:277 | - |
| - | `audit_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.audit.log | xb_approval_document:278 | - |
| Step origin | `step_origin` | Selection | Tùy chỉnh Xboss | - | True | - | - | `from_type` = From workflow; `custom` = Custom on request | xb_approval_document:279 | - |
| - | `runtime_step_name` | Char | Tùy chỉnh Xboss | - | - | Extra review | - | - | xb_approval_document:289 | - |
| Runtime Step User | `runtime_step_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_approval_document:290 | - |
| Runtime Step SLA (Hours) | `runtime_step_sla_hours` | Float | Tùy chỉnh Xboss | - | - | 24.0 | - | - | xb_approval_document:293 | - |
| Confirmation assignee (request) | `confirmation_assignee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_approval_document:297 | - |
| Signing assignee (request) | `sign_assignee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_approval_document:303 | - |
| After all steps (frozen at submit) | `post_approval_flow_snapshot` | Selection | Tùy chỉnh Xboss | - | True | - | - | `none` = End when all steps complete (legacy); `auto_to_sign` = After all steps, go to signing (choose signer); `manual_to_confirm` = After all steps, require confirmation, then go to signing | xb_approval_document:309 | - |
| Assignee user domain | `assignee_user_domain` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_assignee_user_domain` | - | xb_approval_document:326 | - |
| SLA calendar (frozen) | `sla_calendar_id_snapshot` | Many2one | Tùy chỉnh Xboss | - | True | - | - | resource.calendar | xb_approval_document:611 | - |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_color` | - | xb_approval_document:618 | - |
| Summary | `kanban_subtitle` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_subtitle` | - | xb_approval_document:622 | - |
| Kanban Step Items | `kanban_step_items` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_items` | - | xb_approval_document:626 | - |
| Kanban Prior Round Steps | `kanban_prior_step_groups` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_items` | - | xb_approval_document:630 | - |
| Kanban Prior Steps (expand) | `kanban_prior_steps_expand` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_items` | - | xb_approval_document:634 | - |
| Kanban lifecycle round | `kanban_lifecycle_round_number` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_items` | - | xb_approval_document:638 | - |
| Kanban show prior rounds | `kanban_show_prior_rounds` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_items` | - | xb_approval_document:642 | - |
| Kanban current step overdue | `kanban_step_overdue` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_overdue` | - | xb_approval_document:646 | - |
| Kanban overdue ribbon | `kanban_step_overdue_label` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_step_overdue` | - | xb_approval_document:650 | - |
| Kanban Tag Items | `kanban_tag_items` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_kanban_tag_items` | - | xb_approval_document:654 | - |
| - | `comment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_comment_count` | - | xb_approval_document:658 | - |
| - | `category_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `type_id.category_id` | xb.approval.category | xb_approval_document:659 | - |
| PDF Preview | `document_datas` | Binary | Tùy chỉnh Xboss | - | True | - | related `document_attachment_id.datas` | - | xb_approval_document:665 | - |
| User can cancel | `user_can_cancel` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_can_cancel` | - | xb_approval_document:670 | - |
| - | `can_submit_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:674 | - |
| - | `can_share_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:675 | - |
| - | `can_add_step_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:676 | - |
| - | `can_return_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:677 | - |
| - | `can_open_document_registry_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:678 | - |
| - | `can_preview_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:679 | - |
| - | `can_print_ui` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ui_permissions` | - | xb_approval_document:680 | - |
| Form PDF iframe URL | `form_pdf_iframe_url` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_form_pdf_iframe_url` | - | xb_approval_document:681 | - |
| Document registry | `document_registry_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.request.document | xb_approval_document:291 | - |
| - | `document_registry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_registry_count` | - | xb_approval_document:296 | - |
| Primary document | `primary_document_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_primary_document_id` (lưu) | xb.approval.request.document | xb_approval_document:299 | - |
| Primary preview URL | `primary_preview_url` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_primary_preview_url` | - | xb_approval_document:305 | - |
| Type allows return | `type_allow_return` | Boolean | Tùy chỉnh Xboss | - | True | - | related `type_id.allow_return` | - | xb_approval_document:14 | - |
| Type return officers | `type_return_allowed_user_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | related `type_id.return_allowed_user_ids` | res.users | xb_approval_document:20 | - |
| Lifecycle rounds | `lifecycle_round_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.lifecycle.round | xb_approval_document:27 | - |
| Current lifecycle round | `current_lifecycle_round_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | xb.approval.lifecycle.round | xb_approval_document:32 | - |
| Return events | `return_event_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.approval.return.event | xb_approval_document:38 | - |
| Workflow mode (frozen) | `workflow_mode_snapshot` | Selection | Tùy chỉnh Xboss | - | True | - | - | `consultation` = Request opinion; `approval` = Formal approval | xb_approval_document:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allow_company_ids` | onchange | ['type_id'] | xb_approval_document _onchange_type_id_snapshot_multi_company |
| `allow_company_names` | compute | ['allow_company_ids', 'allow_company_ids.name'] | xb_approval_document |
| `assignee_user_domain` | compute | ['is_multi_company', 'company_id', 'allow_company_ids', 'security_company_ids'] | xb_approval_document |
| `can_add_step_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_open_document_registry_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_preview_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_print_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_return_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_share_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `can_submit_ui` | compute | ['uid', 'state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_retu | xb_approval_document |
| `category_id` | related | type_id.category_id | - |
| `code` | field_default | New | xb_approval_document |
| `code` | create_override | - | xb_approval_document |
| `color` | compute | ['type_id', 'type_id.color'] | xb_approval_document |
| `comment_count` | compute | ['comment_ids'] | xb_approval_document |
| `company_id` | field_default | lambda self: self.env.company | xb_approval_document |
| `company_id` | create_override | - | xb_approval_document |
| `company_id` | onchange | ['type_id'] | xb_approval_document _onchange_type_id_snapshot_multi_company |
| `document_attachment_id` | create_override | - | xb_approval_document |
| `document_datas` | related | document_attachment_id.datas | - |
| `document_registry_count` | compute | ['document_registry_ids'] | xb_approval_document |
| `form_pdf_iframe_url` | compute | ['uid', 'primary_preview_url', 'primary_document_id', 'primary_document_id.attachment_id', 'document_registry_ids', 'document_registry_ids.is_primary', 'type_allow_preview_primary_file'] | xb_approval_document |
| `kanban_lifecycle_round_number` | compute | ['state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'ste | xb_approval_document |
| `kanban_prior_step_groups` | compute | ['state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'ste | xb_approval_document |
| `kanban_prior_steps_expand` | compute | ['state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'ste | xb_approval_document |
| `kanban_show_prior_rounds` | compute | ['state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'ste | xb_approval_document |
| `kanban_step_items` | compute | ['state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'ste | xb_approval_document |
| `kanban_step_overdue` | compute | ['state', 'current_step_id', 'current_step_id.state', 'current_step_id.deadline', 'current_step_id.user_skipped', 'comment_ids', 'comment_ids.step_id'] | xb_approval_document |
| `kanban_step_overdue_label` | compute | ['state', 'current_step_id', 'current_step_id.state', 'current_step_id.deadline', 'current_step_id.user_skipped', 'comment_ids', 'comment_ids.step_id'] | xb_approval_document |
| `kanban_subtitle` | compute | ['type_id', 'state', 'current_step_id', 'current_step_id.name', 'current_step_id.deadline'] | xb_approval_document |
| `kanban_tag_items` | compute | ['tag_ids', 'tag_ids.name', 'tag_ids.display_name', 'tag_ids.color', 'tag_ids.company_id', 'tag_ids.category_id', 'tag_ids.category_id.name', 'tag_ids.category_id.active', 'company_id'] | xb_approval_document |
| `participant_user_ids` | compute | ['request_user_id', 'step_ids', 'step_ids.user_id', 'step_ids.user_skipped', 'step_ids.state', 'step_ids.step_origin_type', 'confirmation_assignee_id', 'sign_assignee_id', 'type_id', 'type_id.step_ids | xb_approval_document |
| `pdf_upload` | create_override | - | xb_approval_document |
| `pdf_upload_filename` | create_override | - | xb_approval_document |
| `primary_document_id` | compute | ['document_registry_ids', 'document_registry_ids.is_primary'] | xb_approval_document |
| `primary_preview_url` | compute | ['document_attachment_id', 'comment_ids', 'comment_ids.attachment_ids', 'primary_document_id', 'primary_document_id.attachment_id', 'document_registry_ids', 'document_registry_ids.is_primary', 'docume | xb_approval_document |
| `request_user_id` | field_default | lambda self: self.env.user | xb_approval_document |
| `runtime_step_name` | field_default | Extra review | xb_approval_document |
| `runtime_step_sla_hours` | field_default | 24.0 | xb_approval_document |
| `security_company_ids` | compute | ['company_id', 'allow_company_ids', 'is_multi_company'] | xb_approval_document |
| `share_url` | compute | ['share_token'] | xb_approval_document |
| `state` | field_default | draft | xb_approval_document |
| `type_allow_change_assignee_on_request` | related | type_id.allow_change_assignee_on_request | - |
| `type_allow_insert_step` | related | type_id.allow_insert_step | - |
| `type_allow_preview_primary_file` | related | type_id.allow_preview_primary_file | - |
| `type_allow_return` | related | type_id.allow_return | - |
| `type_return_allowed_user_ids` | related | type_id.return_allowed_user_ids | - |
| `user_can_cancel` | compute | ['uid', 'state', 'request_user_id', 'current_user_id'] | xb_approval_document |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_type_id_snapshot_multi_company` | type_id | allow_company_ids, company_id | xb_approval_document/models/approval_request.py:462 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `security_company_ids` | `_compute_security_company_ids` | Có | company_id, allow_company_ids, is_multi_company | xb_approval_document/models/approval_request.py:332 |
| `allow_company_names` | `_compute_allow_company_names` | Không | allow_company_ids, allow_company_ids.name | xb_approval_document/models/approval_request.py:352 |
| `participant_user_ids` | `_compute_participant_user_ids` | Có | request_user_id, step_ids, step_ids.user_id, step_ids.user_skipped, step_ids.state, step_ids.step_origin_type, confirmation_assignee_id, sign_assignee_id, type_id, type_id.step_ids, type_id.step_ids.u | xb_approval_document/models/approval_request.py:381 |
| `share_url` | `_compute_share_url` | Không | share_token | xb_approval_document/models/approval_request.py:2577 |
| `assignee_user_domain` | `_compute_assignee_user_domain` | Không | is_multi_company, company_id, allow_company_ids, security_company_ids | xb_approval_document/models/approval_request.py:347 |
| `color` | `_compute_kanban_color` | Không | type_id, type_id.color | xb_approval_document/models/approval_request.py:750 |
| `kanban_subtitle` | `_compute_kanban_subtitle` | Không | type_id, state, current_step_id, current_step_id.name, current_step_id.deadline | xb_approval_document/models/approval_request.py:762 |
| `kanban_step_items` | `_compute_kanban_step_items` | Không | state, workflow_mode_snapshot, current_lifecycle_round_id, current_lifecycle_round_id.round_number, current_step_id, step_ids, step_ids.name, step_ids.sequence, step_ids.state, step_ids.deadline, step | xb_approval_document/models/approval_request.py:2284 |
| `kanban_prior_step_groups` | `_compute_kanban_step_items` | Không | state, workflow_mode_snapshot, current_lifecycle_round_id, current_lifecycle_round_id.round_number, current_step_id, step_ids, step_ids.name, step_ids.sequence, step_ids.state, step_ids.deadline, step | xb_approval_document/models/approval_request.py:2284 |
| `kanban_prior_steps_expand` | `_compute_kanban_step_items` | Không | state, workflow_mode_snapshot, current_lifecycle_round_id, current_lifecycle_round_id.round_number, current_step_id, step_ids, step_ids.name, step_ids.sequence, step_ids.state, step_ids.deadline, step | xb_approval_document/models/approval_request.py:2284 |
| `kanban_lifecycle_round_number` | `_compute_kanban_step_items` | Không | state, workflow_mode_snapshot, current_lifecycle_round_id, current_lifecycle_round_id.round_number, current_step_id, step_ids, step_ids.name, step_ids.sequence, step_ids.state, step_ids.deadline, step | xb_approval_document/models/approval_request.py:2284 |
| `kanban_show_prior_rounds` | `_compute_kanban_step_items` | Không | state, workflow_mode_snapshot, current_lifecycle_round_id, current_lifecycle_round_id.round_number, current_step_id, step_ids, step_ids.name, step_ids.sequence, step_ids.state, step_ids.deadline, step | xb_approval_document/models/approval_request.py:2284 |
| `kanban_step_overdue` | `_compute_kanban_step_overdue` | Không | state, current_step_id, current_step_id.state, current_step_id.deadline, current_step_id.user_skipped, comment_ids, comment_ids.step_id | xb_approval_document/models/approval_request.py:2361 |
| `kanban_step_overdue_label` | `_compute_kanban_step_overdue` | Không | state, current_step_id, current_step_id.state, current_step_id.deadline, current_step_id.user_skipped, comment_ids, comment_ids.step_id | xb_approval_document/models/approval_request.py:2361 |
| `kanban_tag_items` | `_compute_kanban_tag_items` | Không | tag_ids, tag_ids.name, tag_ids.display_name, tag_ids.color, tag_ids.company_id, tag_ids.category_id, tag_ids.category_id.name, tag_ids.category_id.active, company_id | xb_approval_document/models/approval_request.py:2151 |
| `comment_count` | `_compute_comment_count` | Không | comment_ids | xb_approval_document/models/approval_request.py:788 |
| `user_can_cancel` | `_compute_user_can_cancel` | Không | uid, state, request_user_id, current_user_id | xb_approval_document/models/approval_request.py:694 |
| `can_submit_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_share_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_add_step_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_return_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_open_document_registry_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_preview_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `can_print_ui` | `_compute_ui_permissions` | Không | uid, state, request_user_id, document_attachment_id, primary_preview_url, primary_document_id, type_allow_insert_step, type_allow_preview_primary_file, type_allow_return, type_return_allowed_user_ids, | xb_approval_document/models/approval_request.py:733 |
| `form_pdf_iframe_url` | `_compute_form_pdf_iframe_url` | Không | uid, primary_preview_url, primary_document_id, primary_document_id.attachment_id, document_registry_ids, document_registry_ids.is_primary, type_allow_preview_primary_file | xb_approval_document/models/approval_request.py:707 |
| `document_registry_count` | `_compute_document_registry_count` | Không | document_registry_ids | xb_approval_document/models/approval_request_document.py:312 |
| `primary_document_id` | `_compute_primary_document_id` | Có | document_registry_ids, document_registry_ids.is_primary | xb_approval_document/models/approval_request_document.py:317 |
| `primary_preview_url` | `_compute_primary_preview_url` | Không | document_attachment_id, comment_ids, comment_ids.attachment_ids, primary_document_id, primary_document_id.attachment_id, document_registry_ids, document_registry_ids.is_primary, document_registry_ids. | xb_approval_document/models/approval_request_document.py:396 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_request_post_flow_assignees_in_scope` | confirmation_assignee_id, sign_assignee_id, post_approval_flow_snapshot, type_id | - | xb_approval_document/models/approval_request.py:597 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | not can_submit_ui | - | - | xb_approval_document |
| Preview | `action_open_preview` | object | not can_preview_ui | - | - | xb_approval_document |
| Documents | `action_open_document_registry` | object | not can_open_document_registry_ui | - | - | xb_approval_document |
| Move to Next Step | `action_move_next` | object | 1 | - | - | xb_approval_document |
| Add step | `action_open_add_end_step_wizard` | object | not can_add_step_ui | - | - | xb_approval_document |
| Change assignees | `action_open_change_assignee_wizard` | object | state not in ('running', 'confirmed') or not type_allow_change_assignee_on_request | xb_approval_document.group_xb_approval_user | - | xb_approval_document |
| Return | `action_open_return_wizard` | object | not can_return_ui | xb_approval_document.group_xb_approval_user | - | xb_approval_document |
| Cancel | `action_cancel` | object | state in ('done', 'cancelled') or not user_can_cancel | - | - | xb_approval_document |
| Share Link | `action_generate_share_link` | object | not can_share_ui | - | - | xb_approval_document |
| Cancel Share Link | `action_disable_share_link` | object | not can_share_ui or not share_token | - | - | xb_approval_document |
| Skip | `action_user_skip_from_step_list` | object | not is_current_active_step | xb_approval_document.group_xb_approval_admin | - | xb_approval_document |
| Print Summary PDF | `action_open_summary_print_options_wizard` | object | not can_print_ui | - | - | xb_approval_document_report |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_report_step_status_presentation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1777 | Không | - | - | - | - | - | - | gọi _get_report_step_state_label,_has_comment_on_step,_report_pdf_safe_text |
| 2 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:774 | Có | 0/4 | - | - | - | - | - | gọi _pipeline_archive_chip_fields |
| 3 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:351 | Có | 2/0 | - | - | - | - | - | gọi _get_report_pipeline_aligned_presentation,_is_approval_workflow |

### `_get_report_transcript_timeline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1859 | Không | - | - | - | - | 1 | - | gọi _append_report_transcript_post_flow_milestones,_archive_step_phase_key,_build_report_assignee_change_row,_get_report_confirm_sign_phase_body,_get_report_line_datetime,_get_report_phase_assignee_ch |
| 2 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:770 | Có | 0/1 | - | - | - | - | - | gọi _merge_report_return_events_preserving_order |
| 3 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:65 | Có | 0/1 | - | - | - | - | - | gọi _xb_report_fold_assignee_changes_into_milestones |

### `_append_step_at_end`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3515 | Không | - | sequence | tạo xb.approval.request.step | - | - | Only a running request can add a new step.; This request type does not allow adding steps while running.; You do not have permission to add steps.; Please select an assignee for the new step.; The new | gọi _activate_next_step,_can_add_end_step_by_user,_check_insert_step_number,_log_action,_reopen_from_confirmed_to_running_for_add_step |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_append_step.py:7 | Có | 0/2 | - | - | - | - | - | gọi _is_approval_workflow |

### `_build_steps_from_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3596 | Không | - | - | tạo xb.approval.request.step | - | - | Please define at least %(count)s custom step(s).; Each custom step must have an assignee.; Each custom step SLA must be greater than zero. | gọi _activate_created_steps,_assign_steps_to_current_round,_get_max_step_sequence_on_request,_get_post_approval_flow_snapshot_value,_open_lifecycle_round,_snapshot_workflow_extensions_on_submit |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_build_steps.py:9 | Có | 0/1 | - | - | - | - | - | gọi _xb_apply_custom_line_show_on_report |

### `_build_steps_from_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3675 | Không | - | - | tạo xb.approval.request.step | - | - | Approval type has no configured step.; Cannot resolve assignee for step %s | gọi _activate_created_steps,_assign_steps_to_current_round,_get_max_step_sequence_on_request,_get_post_approval_flow_snapshot_value,_get_request_type_sudo,_open_lifecycle_round |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_build_steps.py:13 | Có | 0/1 | - | - | - | - | - | gọi _xb_apply_type_step_show_on_report |

### `_clone_reexecute_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:375 | Không | - | - | tạo xb.approval.request.step | - | - | - | - |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_return.py:7 | Có | 0/2 | - | - | - | - | - | - |

### `_clone_th2_reexecute_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:226 | Không | - | - | tạo ? | - | - | - | gọi _get_type_step_sequence_offset |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_workflow_return.py:7 | Có | 0/4 | - | - | - | - | - | - |

### `_from_confirmed_to_signing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3868 | Không | - | current_step_id, current_user_id, state | - | - | - | Please configure a signing assignee on the approval type. | gọi _effective_sign_assignee,_log_action |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:666 | Có | 3/2 | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_mark_user_approval_activities_done,_schedule_phase_activity |

### `_generate_qr_code_image_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2399 | Không | - | - | - | - | - | - | gọi _get_report_qr_payload_value |
| 2 | xb_approval_document_qr_hash_data | Tùy chỉnh Xboss | models/approval_request.py:7 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_report_approval_decision_rows`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:383 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow,_get_report_author_company_label,_get_report_confirm_sign_phase_presentation,_get_report_line_datetime |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:36 | Có | 0/7 | - | - | - | - | - | gọi _is_approval_workflow,_xb_report_visible_approval_step_ids |

### `_get_report_user_avatar_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2518 | Không | - | - | - | - | 1 | - | gọi _report_binary_b64_to_data_uri |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:347 | Có | 0/3 | - | - | - | - | - | gọi _get_report_default_user_avatar_data_uri,_xb_report_data_uri_is_raster_wrapping_svg |

### `_get_step_pipeline_waves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1448 | Không | - | - | - | - | - | - | gọi _append_post_flow_pipeline_pseudo_items,_get_step_pipeline_items |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:43 | Có | 0/3 | - | - | - | 1 | - | - |

### `_mark_all_approval_activities_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4176 | Không | - | - | - | - | - | - | gọi _mark_steps_activities_done |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:114 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _mark_all_request_activities_done |

### `_mark_step_activity_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4184 | Không | - | - | - | - | 1 | - | ref mail.mail_activity_data_todo |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:104 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _close_mention_guest_activities_for_step,_mark_user_approval_activities_done |

### `_notify_comment_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:557 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_resolve_comment_email_recipients,_send_workflow_template_mail |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:7 | Có | 1/0 | - | - | - | - | - | - |

### `_notify_step_reminder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4125 | Không | - | - | tạo mail.activity | - | 1 | - | ref mail.mail_activity_data_todo; message_post |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:614 | Không | - | - | tạo mail.activity | - | 2 | - | **ghi đè không super**; ref xb_approval_document_notify.mail_activity_data_approval_sla_reminder,mail.mail_activity_data_todo; message_post; gọi _notify_sla_reminder_email,_request_activity_domain |

### `_on_all_approval_steps_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3829 | Không | - | current_step_id, current_user_id, state | - | - | - | Please configure a signing assignee on the approval type.; Please configure a confirmation assignee on the approval type. | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow,_log_action |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:644 | Có | 2/1 | - | - | - | - | - | gọi _close_completed_step_activities,_effective_confirmation_assignee,_effective_sign_assignee,_mark_all_request_activities_done,_notify_complete_email,_schedule_phase_activity |

### `_pipeline_archive_chip_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1444 | Không | - | - | - | - | - | - | - |
| 2 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:668 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_schedule_return_rework_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:422 | Không | - | - | tạo mail.activity | - | 1 | - | ref mail.mail_activity_data_todo |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:680 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_schedule_step_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4141 | Không | - | - | tạo mail.activity | - | 2 | - | ref mail.mail_activity_data_todo |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:605 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _create_your_turn_activity,_notify_your_turn_email,_unlink_user_your_turn_activities |

### `_xb_bytes_look_like_pdf`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2703 | Không | - | - | - | - | - | - | - |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:438 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_xb_prepare_comment_attachment_for_fileviewer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4757 | Không | - | - | - | - | 2 | - | gọi _xb_guess_mimetype,_xb_is_office_like |
| 2 | hotfix_xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:11 | Không | - | - | - | - | 2 | - | **ghi đè không super**; gọi _xb_guess_mimetype,_xb_is_office_like |

### `action_approve_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:116 | Không | - | - | - | - | - | This action is only available for formal approval workflows.; This action is only available while the approval is in progress.; Your current step is not in progress. | gọi _activate_next_step,_get_user_active_approval_step,_is_approval_workflow |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:105 | Có | 2/1 | - | - | - | - | - | gọi _get_type_notify_flag,_get_user_active_approval_step,_is_approval_workflow,_notify_workflow_agree_email |

### `action_move_next`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3138 | Không | - | current_step_id, current_user_id, state | - | - | - | Only current assignee can perform this action.; Only current assignee can perform this action.; Your current step is not in progress.; Please add a comment before agreeing with comment. | gọi _activate_next_step,_from_confirmed_to_signing,_get_user_running_step,_is_active_phase_assignee,_is_approval_workflow,_log_action |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:684 | Có | 2/2 | - | - | - | - | - | gọi _mark_user_approval_activities_done,_notify_complete_email |

### `execute_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:463 | Không | - | archived_step_ids, current_lifecycle_round_id, current_step_id, current_user_id, new_lifecycle_round_id, re_execute_step_ids, return_event_id, state | tạo xb.approval.return.event; tạo xb.approval.lifecycle.round; tạo xb.approval.comment | - | 4 | The return wizard is only available from the confirmation or signing phase. During approval steps, use disagree and return to a previous step.; Return is not available in the current request state.; A | gọi _activate_created_steps,_allocate_return_pipeline_sequences,_clone_archive_phase_step,_clone_reexecute_step,_collect_reexecute_source_steps,_effective_confirmation_assignee |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:696 | Có | 3/2 | - | - | - | - | - | gọi _mark_all_request_activities_done,_notify_return_confirm_sign_email |

### `execute_step_disagree_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:556 | Không | - | current_step_id, current_user_id, state | - | - | - | - | gọi _log_action,_mark_all_approval_activities_done,_mark_steps_activities_done,_record_step_disagree_reason |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:141 | Có | 1/1 | - | - | - | - | - | gọi _notify_workflow_cancel_email |

### `execute_step_disagree_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:268 | Không | - | - | - | - | - | You may not return to the selected step.; No steps are available to supersede. | gọi _activate_next_step,_clone_th2_reexecute_steps,_collect_th2_supersede_steps,_get_actor_step_return_targets,_log_action,_mark_steps_superseded |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:134 | Có | 1/1 | - | - | - | - | - | gọi _notify_workflow_disagree_return_to_step_email |

### `execute_step_disagree_return_to_requester`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:290 | Không | - | current_step_id, current_user_id, state | - | - | - | This request has no requester to return to. | gọi _close_lifecycle_round,_log_action,_mark_all_approval_activities_done,_mark_steps_superseded,_open_lifecycle_round,_record_step_disagree_reason |
| 2 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:126 | Có | 1/2 | - | - | - | - | - | gọi _notify_workflow_return_to_requester_email,_schedule_requester_rework_activity |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2838 | Có | 9/4 | company_id | - | - | 3 | Direct state changes are not allowed.; Shared companies on a request can only be changed while the request is in draft. | gọi _check_type_group_permission,_ensure_request_upload_attachment_owned,_is_admin,_process_pdf_upload,_sync_document_attachment_to_request,_xb_snapshot_multi_company_vals |
| 2 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:369 | Có | 2/2 | - | - | - | 1 | - | gọi _ensure_approval_summary_attachment |

### `_action_download_documents_zip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:648 | Không | - | - | tạo ir.attachment | - | 1 | Cannot read file contents for %s. | mở ir.actions.act_url; gọi _xb_document_zip_entry_name,_xb_safe_fs_basename |

### `_action_open_step_decision_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:146 | Không | - | - | - | - | - | Decision wizard is only available for formal approval workflows.; Decision is only available while the approval is in progress.; Your current step is not in progress. | mở xb.approval.wizard.step.disagree; gọi _get_user_active_approval_step,_is_approval_workflow |

### `_activate_created_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3651 | Không | - | current_step_id, current_user_id, deadline, state | - | - | - | - | gọi _compute_sla_deadline,_schedule_step_activity |

### `_activate_next_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3779 | Không | - | current_step_id, current_user_id, deadline, state | - | - | - | - | gọi _compute_sla_deadline,_log_action,_on_all_approval_steps_done,_schedule_step_activity |

### `_allocate_return_pipeline_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:277 | Không | - | - | - | - | - | - | gọi _approval_pipeline_sequence_base |

### `_allow_comment_primary_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4890 | Không | - | - | - | - | - | - | gọi _can_change_primary_document,_get_request_type_sudo |

### `_allow_preview_primary_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4896 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_allow_share_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3341 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_append_post_flow_pipeline_pseudo_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1286 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow,_has_preview_phase_comment,_has_return_archive_for_role,_pipeline_phase_assignee_swapped |

### `_append_report_transcript_post_flow_milestones`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1214 | Không | - | - | - | - | - | - | gọi _build_report_assignee_change_row,_build_report_transcript_post_flow_milestone_row,_get_report_forward_phase_assignee_change_logs,_get_report_forward_phase_comments,_get_report_line_datetime,_repo |

### `_approval_activity_type_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:24 | Không | - | - | - | - | - | - | ref xmlid |

### `_approval_pipeline_sequence_base`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:265 | Không | - | - | - | - | - | - | - |

### `_approval_summary_attachment_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:409 | Không | - | - | - | - | - | - | - |

### `_archive_step_phase_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1610 | Không | - | - | - | - | - | - | - |

### `_assign_steps_to_current_round`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:62 | Không | - | lifecycle_round_id | - | - | - | - | - |

### `_attachment_preview_for_comment_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4639 | Không | - | - | - | - | - | - | - |

### `_build_report_assignee_change_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1656 | Không | - | - | - | - | - | - | gọi _get_report_change_datetime,_get_report_user_avatar_data_uri,_get_report_user_avatar_initial,_report_pdf_safe_text |

### `_build_report_transcript_post_flow_milestone_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1161 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_report_confirm_sign_milestone_badge,_get_report_confirm_sign_phase_body,_get_report_confirm_sign_phase_presentation,_get_report_post_ |

### `_can_act_on_current_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4868 | Không | - | - | - | - | - | - | gọi _is_admin |

### `_can_add_end_step_by_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3321 | Không | - | - | - | - | - | - | gọi _is_admin,_is_approval_user |

### `_can_change_primary_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4886 | Không | - | - | - | - | - | - | - |

### `_can_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5029 | Không | - | - | - | - | - | - | gọi _get_mention_guest_comment_steps,_get_request_type_sudo,_is_active_phase_assignee,_is_admin,_is_approval_user |

### `_can_manage_share_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3356 | Không | - | - | - | - | - | - | gọi _allow_share_request,_is_admin,_is_approval_user |

### `_can_submit_by_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3244 | Không | - | - | - | - | - | - | - |

### `_check_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:525 | Có | 2/5 | - | - | - | 1 | %(record)s: %(field)s '%(user)s' must be allowed to access at least one company in the workflow scope (%(companies)s). | - |

### `_check_insert_step_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3481 | Không | - | - | - | - | - | All existing steps are processed or running; a step can only be added at the end (Step No. %s).; Step No. must be between 1 and %s.; Step %(no)s "%(name)s" is %(state)s, so a new step cannot be added  | - |

### `_check_request_post_flow_assignees_in_scope`
Decorator: `api.constrains('confirmation_assignee_id', 'sign_assignee_id', 'post_approval_flow_snapshot', 'type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:597 | Không | - | - | - | - | - | - | gọi _get_frozen_post_approval_flow |

### `_check_type_group_permission`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5101 | Không | - | - | - | - | 1 | Approval type '%s' is closed/cancelled and cannot accept new requests.; You do not have permission to use approval type '%s'. | gọi _is_admin |

### `_clone_archive_phase_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:340 | Không | - | - | tạo xb.approval.request.step | - | - | - | gọi _phase_assignee_snapshot_at_return |

### `_close_all_mention_guest_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:139 | Không | - | - | - | - | - | - | gọi _collect_mention_activities_from_comments,_feedback_request_activities |

### `_close_completed_step_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:212 | Không | - | - | - | - | - | - | gọi _mark_step_activity_done |

### `_close_lifecycle_round`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:264 | Không | - | state | - | - | 1 | - | - |

### `_close_mention_guest_activities_for_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:130 | Không | - | - | - | - | - | - | gọi _collect_mention_activities_from_comments,_feedback_request_activities |

### `_collect_mention_activities_from_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:118 | Không | - | - | - | - | 1 | - | - |

### `_collect_preview_access_blockers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3271 | Không | - | - | - | - | - | - | gọi _draft_was_returned_to_requester,_last_return_to_requester_user |

### `_collect_reexecute_source_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:150 | Không | - | - | - | - | - | - | gọi _get_round_rework_candidate_steps,_step_matches_rework_type_filters |

### `_collect_submit_blockers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2940 | Không | - | - | - | - | - | - | gọi _can_submit_by_user,_document_attachment_is_allowed_pdf,_effective_confirmation_assignee,_effective_sign_assignee,_get_request_type_sudo,_resolve_step_user |

### `_collect_th2_supersede_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:199 | Không | - | - | - | - | - | - | gọi _expand_steps_with_parallel_peers |

### `_collect_user_approval_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:59 | Không | - | - | - | - | 2 | - | ref mail.mail_activity_data_todo; gọi _approval_activity_type_ids,_find_request_activities,_request_activity_domain |

### `_comment_is_editable_in_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5050 | Không | - | - | - | - | - | - | gọi _get_mention_guest_comment_steps,_get_request_type_sudo,_get_user_running_step,_is_admin |

### `_compute_allow_company_names`
Decorator: `api.depends('allow_company_ids', 'allow_company_ids.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:352 | Không | - | allow_company_names | - | - | 1 | - | gọi _xb_company_label |

### `_compute_assignee_user_domain`
Decorator: `api.depends('is_multi_company', 'company_id', 'allow_company_ids', 'security_company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:347 | Không | - | assignee_user_domain | - | - | - | - | - |

### `_compute_comment_count`
Decorator: `api.depends('comment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:788 | Không | - | comment_count | - | - | - | - | - |

### `_compute_document_registry_count`
Decorator: `api.depends('document_registry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:312 | Không | - | document_registry_count | - | - | - | - | - |

### `_compute_form_pdf_iframe_url`
Decorator: `api.depends_context('uid')`, `api.depends('primary_preview_url', 'primary_document_id', 'primary_document_id.attachment_id', 'document_registry_ids', 'document_registry_ids.is_primary', 'type_allow_preview_primary_file')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:707 | Không | - | form_pdf_iframe_url | - | - | - | - | gọi _allow_preview_primary_file |

### `_compute_kanban_color`
Decorator: `api.depends('type_id', 'type_id.color')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:750 | Không | - | color | - | - | - | - | - |

### `_compute_kanban_step_items`
Decorator: `api.depends('state', 'workflow_mode_snapshot', 'current_lifecycle_round_id', 'current_lifecycle_round_id.round_number', 'current_step_id', 'step_ids', 'step_ids.name', 'step_ids.sequence', 'step_ids.state', 'step_ids.deadline', 'step_ids.user_id', 'step_ids.user_skipped', 'step_ids.completion_type', 'step_ids.lifecycle_round_id', 'step_ids.step_origin_type', 'step_ids.step_role', 'return_event_ids', 'comment_ids', 'comment_ids.step_id', 'post_approval_flow_snapshot', 'request_user_id', 'type_id.post_approval_flow', 'type_id.confirmation_assignee_id', 'type_id.sign_assignee_id', 'confirmation_assignee_id', 'sign_assignee_id', 'audit_log_ids', 'audit_log_ids.action')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2284 | Không | - | kanban_lifecycle_round_number, kanban_prior_step_groups, kanban_prior_steps_expand, kanban_show_prior_rounds, kanban_step_items | - | - | - | - | gọi _compute_kanban_step_items_approval,_get_step_pipeline_waves,_is_approval_workflow,_kanban_item_from_pipeline_raw |

### `_compute_kanban_step_items_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2227 | Không | - | kanban_lifecycle_round_number, kanban_prior_step_groups, kanban_prior_steps_expand, kanban_show_prior_rounds, kanban_step_items | - | - | - | - | gọi _kanban_item_from_step_record,_sorted_pipeline_steps |

### `_compute_kanban_step_overdue`
Decorator: `api.depends('state', 'current_step_id', 'current_step_id.state', 'current_step_id.deadline', 'current_step_id.user_skipped', 'comment_ids', 'comment_ids.step_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2361 | Không | - | kanban_step_overdue, kanban_step_overdue_label | - | - | - | - | gọi _has_comment_on_step |

### `_compute_kanban_subtitle`
Decorator: `api.depends('type_id', 'state', 'current_step_id', 'current_step_id.name', 'current_step_id.deadline')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:762 | Không | - | kanban_subtitle | - | - | - | - | - |

### `_compute_kanban_tag_items`
Decorator: `api.depends('tag_ids', 'tag_ids.name', 'tag_ids.display_name', 'tag_ids.color', 'tag_ids.company_id', 'tag_ids.category_id', 'tag_ids.category_id.name', 'tag_ids.category_id.active', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2151 | Không | - | kanban_tag_items | - | - | - | - | gọi _serialize_tag_items_for_company |

### `_compute_participant_user_ids`
Decorator: `api.depends('request_user_id', 'step_ids', 'step_ids.user_id', 'step_ids.user_skipped', 'step_ids.state', 'step_ids.step_origin_type', 'confirmation_assignee_id', 'sign_assignee_id', 'type_id', 'type_id.step_ids', 'type_id.step_ids.user_id', 'type_id.step_ids.employee_id', 'type_id.step_ids.department_employee_id', 'type_id.step_ids.job_employee_id', 'type_id.step_ids.assignee_mode', 'type_id.confirmation_assignee_id', 'type_id.sign_assignee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:381 | Không | - | participant_user_ids | - | - | 2 | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_resolve_step_user,_step_is_ignored_for_participants |

### `_compute_primary_document_id`
Decorator: `api.depends('document_registry_ids', 'document_registry_ids.is_primary')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:317 | Không | - | primary_document_id | - | - | - | - | - |

### `_compute_primary_preview_url`
Decorator: `api.depends('document_attachment_id', 'comment_ids', 'comment_ids.attachment_ids', 'primary_document_id', 'primary_document_id.attachment_id', 'document_registry_ids', 'document_registry_ids.is_primary', 'document_registry_ids.attachment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:396 | Không | - | primary_preview_url | - | - | - | - | gọi _resolve_primary_preview_url |

### `_compute_security_company_ids`
Decorator: `api.depends('company_id', 'allow_company_ids', 'is_multi_company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:332 | Không | - | security_company_ids | - | - | 1 | - | - |

### `_compute_share_url`
Decorator: `api.depends('share_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2577 | Không | - | share_url | - | - | 1 | - | - |

### `_compute_sla_deadline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3915 | Không | - | - | - | - | - | - | gọi _get_effective_sla_calendar |

### `_compute_ui_permissions`
Decorator: `api.depends_context('uid')`, `api.depends('state', 'request_user_id', 'document_attachment_id', 'primary_preview_url', 'primary_document_id', 'type_allow_insert_step', 'type_allow_preview_primary_file', 'type_allow_return', 'type_return_allowed_user_ids', 'type_id.allow_return', 'type_id.return_allowed_user_ids', 'type_id.allow_share_request', 'post_approval_flow_snapshot', 'document_registry_ids', 'document_registry_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:733 | Không | - | can_add_step_ui, can_open_document_registry_ui, can_preview_ui, can_print_ui, can_return_ui, can_share_ui, can_submit_ui | - | - | - | - | gọi _can_add_end_step_by_user,_can_manage_share_link,_can_submit_by_user,_user_can_execute_return,_user_can_print_summary |

### `_compute_user_can_cancel`
Decorator: `api.depends_context('uid')`, `api.depends('state', 'request_user_id', 'current_user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:694 | Không | - | user_can_cancel | - | - | - | - | gọi _get_user_can_cancel |

### `_create_your_turn_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:166 | Không | - | - | tạo mail.activity | - | 1 | - | gọi _get_your_turn_activity_type |

### `_document_attachment_is_allowed_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2711 | Không | - | - | - | - | - | - | gọi _xb_bytes_look_like_pdf,_xb_pdf_magic_probe_from_attachment |

### `_draft_was_returned_to_requester`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3251 | Không | - | - | - | - | - | - | - |

### `_effective_confirmation_assignee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4043 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_effective_sign_assignee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4048 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_ensure_approval_summary_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:480 | Không | - | - | tạo ir.attachment | - | 2 | - | ref report_ref; gọi _approval_summary_attachment_filename,_find_approval_summary_attachment |

### `_ensure_current_actor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3591 | Không | - | - | - | - | - | Only current step assignee can perform this action. | - |

### `_ensure_request_upload_attachment_owned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2595 | Có | 0/0 | document_attachment_id | - | - | 1 | - | - |

### `_eval_assignee_python_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3752 | Không | - | - | - | - | 1 | - | - |

### `_exclude_cc_from_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:262 | Không | - | - | - | - | - | - | gọi _normalized_email_set |

### `_expand_steps_with_parallel_peers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:85 | Không | - | - | - | - | - | - | - |

### `_feedback_request_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:55 | Không | - | - | - | - | - | - | - |

### `_filter_mention_users_for_comment_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4977 | Không | - | - | - | - | - | - | gọi _get_all_pipeline_participant_user_ids,_get_open_lifecycle_participant_user_ids |

### `_finalize_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3086 | Không | - | - | - | - | - | Invalid step source for submit. | gọi _build_steps_from_custom,_build_steps_from_type,_generate_qr_code_image_value,_get_request_type_sudo,_log_action,_prepare_submit_validations |

### `_find_approval_summary_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:467 | Không | - | - | - | - | 1 | - | - |

### `_find_request_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:49 | Không | - | - | - | - | 1 | - | gọi _request_activity_domain |

### `_format_step_sla_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:139 | Không | - | - | - | - | - | - | - |

### `_format_user_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:229 | Không | - | - | - | - | - | - | gọi _get_user_email_raw |

### `_get_actor_step_return_targets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:101 | Không | - | - | - | - | - | - | gọi _is_approval_workflow |

### `_get_all_approval_assignee_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:369 | Không | - | - | - | - | - | - | - |

### `_get_all_comment_mentioned_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:379 | Không | - | - | - | - | - | - | - |

### `_get_all_pipeline_participant_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3974 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_open_lifecycle_participant_user_ids,_step_is_ignored_for_participants |

### `_get_approval_summary_layout_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:260 | Không | - | - | - | - | 1 | - | - |

### `_get_approval_summary_print_metrics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:91 | Không | - | - | - | - | - | - | ref xb_approval_document_report.paperformat_xb_approval_summary |

### `_get_available_tags_for_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4488 | Không | - | - | - | - | - | - | - |

### `_get_can_add_end_step_in_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4606 | Không | - | - | - | - | - | - | gọi _can_add_end_step_by_user |

### `_get_can_open_change_assignee_in_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4614 | Không | - | - | - | - | - | - | gọi _is_approval_user |

### `_get_can_open_document_registry_in_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4593 | Không | - | - | - | - | - | - | - |

### `_get_can_return_in_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:86 | Không | - | - | - | - | - | - | gọi _user_can_execute_return |

### `_get_can_skip_in_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4597 | Không | - | - | - | - | - | - | gọi _is_admin |

### `_get_comment_allowed_extension_set`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:412 | Không | - | - | - | - | - | - | - |

### `_get_comment_attachment_max_bytes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:420 | Không | - | - | - | - | - | - | - |

### `_get_comment_attachment_max_mb`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:416 | Không | - | - | - | - | - | - | - |

### `_get_comment_notify_scope`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:16 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_get_comment_target_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5006 | Không | - | - | - | - | - | - | gọi _get_mention_guest_target_step,_get_request_type_sudo,_get_requester_comment_target_step,_get_user_running_step,_is_admin |

### `_get_complete_email_cc_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:307 | Không | - | - | - | - | - | - | gọi _get_user_email_raw,_get_workflow_related_user_ids |

### `_get_effective_sla_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3911 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_get_frozen_post_approval_flow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:870 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo,_infer_post_approval_flow_from_history |

### `_get_frozen_workflow_mode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:21 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_get_max_step_sequence_on_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:50 | Không | - | - | - | - | - | - | - |

### `_get_mention_candidate_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3989 | Không | - | - | - | - | 2 | - | gọi _get_open_lifecycle_participant_user_ids,_get_request_type_sudo |

### `_get_mention_guest_comment_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4928 | Không | - | - | - | - | - | - | gọi _is_mentioned_guest_comment_enabled |

### `_get_mention_guest_target_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4944 | Không | - | - | - | - | - | - | gọi _get_mention_guest_comment_steps |

### `_get_open_lifecycle_participant_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3954 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_step_is_ignored_for_participants |

### `_get_post_approval_flow_snapshot_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:42 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_get_post_flow_sequence_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:271 | Không | - | - | - | - | - | - | gọi _approval_pipeline_sequence_base |

### `_get_preview_mail_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4015 | Không | - | - | - | - | - | - | ref xb_approval_document.action_xb_approval_request |

### `_get_preview_overlay_blockers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3309 | Không | - | - | - | - | - | - | gọi _can_submit_by_user,_collect_preview_access_blockers,_collect_submit_blockers |

### `_get_primary_preview_revision_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:759 | Không | - | - | - | - | - | - | - |

### `_get_primary_preview_url_for_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:372 | Không | - | - | - | - | - | - | gọi _resolve_primary_preview_url,_xb_needs_registry_sync_for_preview |

### `_get_reminder_thresholds`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4109 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_get_report_author_company_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1521 | Không | - | - | - | - | - | - | gọi _xb_company_label |

### `_get_report_change_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1564 | Không | - | - | - | - | - | - | - |

### `_get_report_comment_row_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1512 | Không | - | - | - | - | - | - | gọi _report_pdf_safe_text |

### `_get_report_company_address_one_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2541 | Không | - | - | - | - | 1 | - | - |

### `_get_report_company_phone_email_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2564 | Không | - | - | - | - | 1 | - | gọi _report_pdf_safe_text |

### `_get_report_confirm_sign_milestone_badge`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:993 | Không | - | - | - | - | - | - | gọi _phase_had_return_archive |

### `_get_report_confirm_sign_phase_body`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1093 | Không | - | - | - | - | - | - | - |

### `_get_report_confirm_sign_phase_presentation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1020 | Không | - | - | - | - | - | - | - |

### `_get_report_default_person_avatar_png_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2490 | Không | - | - | - | - | - | - | gọi _get_report_default_person_avatar_svg_data_uri |

### `_get_report_default_person_avatar_svg_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2478 | Không | - | - | - | - | - | - | - |

### `_get_report_default_user_avatar_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:300 | Không | - | - | - | - | - | - | gọi _get_report_default_person_avatar_png_data_uri |

### `_get_report_document_preview_payload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:193 | Không | - | - | - | - | 1 | - | nuốt lỗi; gọi _get_report_document_seamless_band_geometry,_get_report_preview_raster_scale,_get_report_preview_render_dpi,_get_report_source_attachment,_xb_bytes_look_like_pdf,_xb_pdf_preview_payload_ |

### `_get_report_document_seamless_band_geometry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:168 | Không | - | - | - | - | - | - | gọi _get_approval_summary_print_metrics,_get_source_preview_story_h_mm |

### `_get_report_exec_summary_state_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1721 | Không | - | - | - | - | - | - | gọi _report_pdf_safe_text |

### `_get_report_forward_phase_assignee_change_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1626 | Không | - | - | - | - | - | - | gọi _get_report_phase_assignee_change_logs,_has_return_archive_for_role |

### `_get_report_forward_phase_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1006 | Không | - | - | - | - | - | - | - |

### `_get_report_line_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1539 | Không | - | - | - | - | - | - | - |

### `_get_report_phase_assignee_change_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1600 | Không | - | - | - | - | - | - | - |

### `_get_report_pipeline_aligned_presentation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:358 | Không | - | - | - | - | - | - | gọi _get_report_step_status_presentation,_pipeline_display_pipe_key,_pipeline_status_key,_report_pdf_safe_text |

### `_get_report_post_flow_phase_line_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1142 | Không | - | - | - | - | - | - | gọi _get_report_line_datetime |

### `_get_report_preview_fill_ratio`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1148 | Không | - | - | - | - | - | - | gọi _get_report_document_seamless_band_geometry |

### `_get_report_preview_raster_scale`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:460 | Không | - | - | - | - | 1 | - | - |

### `_get_report_preview_render_dpi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:517 | Không | - | - | - | - | 1 | - | - |

### `_get_report_printed_at_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:221 | Không | - | - | - | - | - | - | - |

### `_get_report_qr_code_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2429 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _generate_qr_code_image_value |

### `_get_report_qr_image_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2472 | Không | - | - | - | - | 1 | - | gọi _report_binary_b64_to_data_uri |

### `_get_report_qr_payload_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2381 | Không | - | - | - | - | - | - | gọi _get_report_source_attachment |

### `_get_report_return_archive_row_badge_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1074 | Không | - | - | - | - | - | - | gọi _pipeline_archive_chip_fields,_report_milestone_badge_layout_fields |

### `_get_report_return_to_requester_event_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:325 | Không | - | - | - | - | - | - | gọi _get_report_line_datetime,_report_pdf_safe_text |

### `_get_report_source_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:405 | Không | - | - | - | - | - | - | - |

### `_get_report_step_assignee_change_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1589 | Không | - | - | - | - | - | - | - |

### `_get_report_step_line_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1528 | Không | - | - | - | - | - | - | gọi _get_report_line_datetime |

### `_get_report_step_state_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1498 | Không | - | - | - | - | - | - | - |

### `_get_report_step_timeline_gutter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1619 | Không | - | - | - | - | - | - | gọi _archive_step_phase_key |

### `_get_report_summary_body_style`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:230 | Không | - | - | - | - | - | - | - |

### `_get_report_summary_extra_classes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:245 | Không | - | - | - | - | - | - | gọi _xb_report_wizard_option |

### `_get_report_timeline_icon_data_uri`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2537 | Không | - | - | - | - | - | - | - |

### `_get_report_transcript_status_banner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1753 | Không | - | - | - | - | - | - | gọi _report_pdf_safe_text |

### `_get_report_unplaced_assignee_change_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1639 | Không | - | - | - | - | - | - | - |

### `_get_report_user_avatar_initial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2508 | Không | - | - | - | - | 1 | - | - |

### `_get_request_type_sudo`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4029 | Không | - | - | - | - | 1 | - | - |

### `_get_requester_comment_target_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4900 | Không | - | - | - | - | - | - | gọi _is_admin |

### `_get_return_email_cc_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:316 | Không | - | - | - | - | - | - | gọi _get_user_email_raw,_get_workflow_related_user_ids |

### `_get_round_approval_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:94 | Không | - | - | - | - | - | - | - |

### `_get_round_rework_candidate_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:102 | Không | - | - | - | - | - | - | - |

### `_get_share_summary_print_wizard_opts`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:420 | Không | - | - | - | - | - | - | - |

### `_get_sla_remaining_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3925 | Không | - | - | - | - | - | - | gọi _get_effective_sla_calendar |

### `_get_source_preview_story_h_mm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:136 | Không | - | - | - | - | - | - | gọi _get_approval_summary_print_metrics |

### `_get_step_pipeline_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1387 | Không | - | - | - | - | - | - | gọi _has_comment_on_step,_pipeline_archive_chip_fields,_pipeline_status_key,_pipeline_step_assignee_swapped,_pipeline_step_is_current,_sorted_pipeline_steps |

### `_get_type_notify_flag`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:11 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_get_type_step_sequence_offset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:54 | Không | - | - | - | - | - | - | - |

### `_get_user_active_approval_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4872 | Không | - | - | - | - | - | - | gọi _get_user_running_step |

### `_get_user_can_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3375 | Không | - | - | - | - | - | - | gọi _get_open_lifecycle_participant_user_ids,_is_admin,_is_mention_guest_only |

### `_get_user_email_raw`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:224 | Không | - | - | - | - | - | - | - |

### `_get_user_running_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3820 | Không | - | - | - | - | - | - | - |

### `_get_workflow_email_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:278 | Không | - | - | - | - | - | - | gọi _format_user_email |

### `_get_workflow_event_trigger_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:12 | Không | - | - | - | - | - | - | - |

### `_get_workflow_related_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:289 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_all_pipeline_participant_user_ids,_step_is_ignored_for_participants |

### `_get_your_turn_activity_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:146 | Không | - | - | - | - | - | - | ref xb_approval_document_notify.mail_activity_data_approval_your_turn,mail.mail_activity_data_todo |

### `_group_expand_state`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:688 | Không | - | - | - | - | - | - | - |

### `_has_active_phase_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5093 | Không | - | - | - | - | - | - | - |

### `_has_comment_on_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:792 | Không | - | - | - | - | - | - | - |

### `_has_current_user_commented_current_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5078 | Không | - | - | - | - | - | - | gọi _get_user_running_step |

### `_has_preview_phase_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:885 | Không | - | - | - | - | - | - | - |

### `_has_return_archive_for_role`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:975 | Không | - | - | - | - | - | - | - |

### `_infer_post_approval_flow_from_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:856 | Không | - | - | - | - | - | - | - |

### `_is_active_phase_assignee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1256 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee |

### `_is_admin`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2937 | Không | - | - | - | - | - | - | - |

### `_is_approval_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3224 | Không | - | - | - | - | - | - | - |

### `_is_approval_workflow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:31 | Không | - | - | - | - | - | - | gọi _get_frozen_workflow_mode |

### `_is_consultation_workflow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:27 | Không | - | - | - | - | - | - | gọi _get_frozen_workflow_mode |

### `_is_mention_guest_only`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4989 | Không | - | - | - | - | - | - | gọi _get_mention_guest_comment_steps,_get_request_type_sudo,_is_admin |

### `_is_mentioned_guest_comment_enabled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4920 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_is_preview_phase_actor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1268 | Không | - | - | - | - | - | - | gọi _is_active_phase_assignee |

### `_is_public_share_accessible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3345 | Không | - | - | - | - | - | - | gọi _allow_share_request |

### `_join_emails`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:245 | Không | - | - | - | - | - | - | gọi _plain_email_address |

### `_kanban_item_from_pipeline_raw`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2189 | Không | - | - | - | - | - | - | gọi _pipeline_display_pipe_key |

### `_kanban_item_from_step_record`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2155 | Không | - | - | - | - | - | - | gọi _pipeline_display_pipe_key,_pipeline_status_key,_pipeline_step_is_current |

### `_last_return_to_requester_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3263 | Không | - | - | - | - | - | - | - |

### `_log_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3888 | Không | - | key | tạo xb.approval.audit.log | - | 1 | - | - |

### `_mark_all_request_activities_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:86 | Không | - | - | - | - | 1 | - | ref mail.mail_activity_data_todo; gọi _approval_activity_type_ids,_close_all_mention_guest_activities,_feedback_request_activities,_find_request_activities,_request_activity_domain |

### `_mark_steps_activities_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4167 | Không | - | - | - | - | - | - | gọi _mark_step_activity_done |

### `_mark_steps_superseded`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:59 | Không | - | completed_at, completion_type, deadline | - | - | - | - | gọi _mark_steps_activities_done |

### `_mark_user_approval_activities_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:80 | Không | - | - | - | - | - | - | gọi _collect_user_approval_activities,_feedback_request_activities |

### `_merge_report_return_events_preserving_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:740 | Không | - | - | - | - | - | - | gọi _get_report_line_datetime,_get_report_user_avatar_data_uri,_get_report_user_avatar_initial,_report_insert_index_for_return_event,_sanitize_report_timeline_rows_for_pdf |

### `_message_post_share_link_disabled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4219 | Không | - | - | - | - | - | - | message_post |

### `_message_post_share_link_enabled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4205 | Không | - | - | - | - | - | - | message_post |

### `_migrate_phase_comments_to_archive_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:397 | Không | - | flow_phase, step_id | - | - | - | - | - |

### `_next_step_sequence_block`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:260 | Không | - | - | - | - | - | - | - |

### `_normalized_email_set`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:257 | Không | - | - | - | - | - | - | - |

### `_notify_complete_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:583 | Không | - | - | - | - | - | - | gọi _format_user_email,_get_complete_email_cc_users,_get_type_notify_flag,_get_workflow_email_from,_join_emails,_send_workflow_template_mail |

### `_notify_phase_your_turn_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:196 | Không | - | - | - | - | - | - | gọi _format_user_email,_get_type_notify_flag,_send_workflow_template_mail |

### `_notify_return_confirm_sign_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:516 | Không | - | - | - | - | - | - | gọi _send_return_wizard_email |

### `_notify_return_rework_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:439 | Không | - | - | - | - | - | - | message_post; gọi _schedule_return_rework_activity |

### `_notify_sla_reminder_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:480 | Không | - | - | - | - | - | - | gọi _format_user_email,_get_type_notify_flag,_send_workflow_template_mail |

### `_notify_workflow_agree_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:22 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_get_workflow_event_trigger_comment,_is_approval_workflow,_resolve_formal_approval_to_requester_email_recipients,_send_workflow_template_mail |

### `_notify_workflow_cancel_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:81 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_is_approval_workflow,_resolve_formal_approval_to_requester_email_recipients,_send_workflow_template_mail |

### `_notify_workflow_disagree_return_to_step_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:524 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_is_approval_workflow,_resolve_workflow_return_to_step_email_recipients,_send_workflow_template_mail |

### `_notify_workflow_return_to_requester_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request_workflow_notify.py:56 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_is_approval_workflow,_resolve_formal_approval_to_requester_email_recipients,_send_workflow_template_mail |

### `_notify_your_turn_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:464 | Không | - | - | - | - | - | - | gọi _format_user_email,_get_type_notify_flag,_send_workflow_template_mail |

### `_onchange_type_id_snapshot_multi_company`
Decorator: `api.onchange('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:462 | Không | - | allow_company_ids, company_id | - | - | 1 | - | gọi _xb_snapshot_multi_company_vals |

### `_open_lifecycle_round`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:48 | Không | - | current_lifecycle_round_id | tạo xb.approval.lifecycle.round | - | 1 | - | - |

### `_open_round_has_incomplete_reexecute`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:655 | Không | - | - | - | - | - | - | - |

### `_phase_assignee_snapshot_at_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:299 | Không | - | - | - | - | - | - | gọi _get_request_type_sudo |

### `_phase_assignee_swapped`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:890 | Không | - | - | - | - | - | - | gọi _get_report_phase_assignee_change_logs,_get_request_type_sudo |

### `_phase_assignee_swapped_in_round`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:905 | Không | - | - | - | - | - | - | - |

### `_phase_had_return_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:983 | Không | - | - | - | - | - | - | gọi _pipeline_archive_chip_fields |

### `_pipeline_display_pipe_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:844 | Không | - | - | - | - | - | - | - |

### `_pipeline_phase_assignee_swapped`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1241 | Không | - | - | - | - | - | - | gọi _phase_assignee_swapped,_phase_assignee_swapped_in_round |

### `_pipeline_pseudo_reset_after_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1236 | Không | - | - | - | - | - | - | gọi _open_round_has_incomplete_reexecute |

### `_pipeline_status_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:811 | Không | - | - | - | - | - | - | gọi _has_comment_on_step |

### `_pipeline_step_assignee_swapped`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1429 | Không | - | - | - | - | - | - | - |

### `_pipeline_step_is_current`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:798 | Không | - | - | - | - | - | - | - |

### `_pipeline_step_segment_rank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:928 | Không | - | - | - | - | - | - | - |

### `_pipeline_step_sort_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:960 | Không | - | - | - | - | - | - | gọi _pipeline_step_segment_rank |

### `_plain_email_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:239 | Không | - | - | - | - | - | - | gọi _get_user_email_raw |

### `_prepare_submit_validations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3045 | Không | - | mimetype | - | - | 1 | Only draft requests can be submitted.; Only the request creator can submit this request.; -; Please upload a PDF before submit.; Only PDF document is allowed. | gọi _can_submit_by_user,_check_type_group_permission,_collect_submit_blockers,_document_attachment_is_allowed_pdf,_get_request_type_sudo |

### `_preview_primary_attachment_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:424 | Không | - | - | - | - | - | - | - |

### `_preview_primary_document_changed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:432 | Không | - | - | - | - | - | - | gọi _preview_primary_attachment_id |

### `_process_pdf_upload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2625 | Không | - | - | tạo ir.attachment | - | 1 | You can only upload a local PDF while the request is in draft.; This request already has a PDF document attached. Remove it before uploading another one.; Please choose a PDF file before saving.; Only | - |

### `_record_step_disagree_reason`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:181 | Không | - | - | tạo xb.approval.comment | - | - | A reason is required. | - |

### `_render_share_approval_summary_html`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:443 | Không | - | - | - | - | 1 | - | ref xb_approval_document_report.action_report_xb_approval_summary; gọi _get_share_summary_print_wizard_opts |

### `_reopen_from_confirmed_to_running_for_add_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3465 | Không | - | current_step_id, current_user_id, state | - | - | - | - | gọi _log_action |

### `_report_binary_b64_to_data_uri`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2443 | Không | - | - | - | - | - | - | - |

### `_report_end_of_step_block_index`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2102 | Không | - | - | - | - | - | - | - |

### `_report_find_step_milestone_index`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2096 | Không | - | - | - | - | - | - | - |

### `_report_insert_index_for_return_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:700 | Không | - | - | - | - | - | - | - |

### `_report_is_return_reason_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1852 | Không | - | - | - | - | - | - | - |

### `_report_milestone_badge_layout_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1050 | Không | - | - | - | - | - | - | - |

### `_report_pdf_safe_text`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1707 | Không | - | - | - | - | - | - | - |

### `_report_post_flow_forward_milestone_visible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1101 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow,_has_return_archive_for_role,_pipeline_pseudo_reset_after_return,_should_show_post_flow_pseudo_steps |

### `_report_transcript_has_forward_post_flow_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1129 | Không | - | - | - | - | - | - | - |

### `_request_activity_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:36 | Không | - | - | - | - | - | - | - |

### `_reschedule_assignee_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:727 | Không | - | - | - | - | - | - | gọi _mark_user_approval_activities_done,_schedule_phase_activity,_schedule_step_activity |

### `_resolve_comment_email_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:401 | Không | - | - | - | - | - | - | gọi _exclude_cc_from_to,_filter_mention_users_for_comment_email,_format_user_email,_get_all_pipeline_participant_user_ids,_get_comment_notify_scope,_get_open_lifecycle_participant_user_ids |

### `_resolve_formal_approval_to_requester_email_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:384 | Không | - | - | - | - | - | - | gọi _exclude_cc_from_to,_format_user_email,_get_all_approval_assignee_user_ids,_get_all_comment_mentioned_user_ids,_get_user_email_raw,_join_emails |

### `_resolve_primary_preview_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:356 | Không | - | - | - | - | 1 | - | gọi _xb_attachment_belongs_to_request,_xb_attachment_preview_url,_xb_sync_document_registry |

### `_resolve_return_email_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:436 | Không | - | - | - | - | - | - | gọi _format_user_email,_get_return_email_cc_users,_join_emails |

### `_resolve_step_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3728 | Không | - | - | - | - | 4 | - | gọi _eval_assignee_python_rule |

### `_resolve_workflow_return_to_step_email_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:445 | Không | - | - | - | - | - | - | gọi _exclude_cc_from_to,_format_user_email,_get_all_comment_mentioned_user_ids,_get_user_email_raw,_get_workflow_related_user_ids,_join_emails |

### `_return_plan_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:241 | Không | - | - | - | - | - | - | gọi _format_step_sla_display |

### `_return_plan_line_from_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:253 | Không | - | - | - | - | - | - | gọi _return_plan_line |

### `_sanitize_report_timeline_rows_for_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1729 | Không | - | - | - | - | - | - | gọi _report_pdf_safe_text |

### `_schedule_phase_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:184 | Không | - | - | - | - | - | - | gọi _create_your_turn_activity,_notify_phase_your_turn_email,_unlink_user_your_turn_activities |

### `_schedule_requester_rework_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:549 | Có | 3/0 | - | - | - | - | - | - |

### `_send_return_wizard_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:493 | Không | - | - | - | - | - | - | gọi _get_type_notify_flag,_get_workflow_email_from,_resolve_return_email_recipients,_send_workflow_template_mail |

### `_send_workflow_template_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:332 | Không | - | - | - | - | - | - | ref template_xmlid; send_mail; gọi _exclude_cc_from_to,_get_preview_mail_url,_get_workflow_email_from |

### `_serialize_preview_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4833 | Không | - | - | - | - | - | - | gọi _attachment_preview_for_comment_dict,_can_comment,_comment_is_editable_in_context,_xb_company_label |

### `_serialize_preview_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:730 | Không | - | - | - | - | 2 | - | gọi _xb_attachment_preview_url,_xb_sync_document_registry |

### `_serialize_tag_items_for_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2118 | Không | - | - | - | - | - | - | - |

### `_shift_steps_after_actor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:212 | Không | - | sequence | - | - | - | - | - |

### `_should_show_post_flow_pseudo_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:636 | Không | - | - | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow |

### `_snapshot_workflow_extensions_on_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3937 | Không | - | sla_calendar_id_snapshot | - | - | - | - | gọi _get_request_type_sudo |

### `_snapshot_workflow_mode_on_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:35 | Không | - | workflow_mode_snapshot | - | - | - | - | gọi _get_request_type_sudo |

### `_sorted_pipeline_steps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:939 | Không | - | - | - | - | - | - | gọi _pipeline_step_segment_rank |

### `_step_is_done_for_rework_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:112 | Không | - | - | - | - | - | - | gọi _step_is_timeout_closed |

### `_step_is_extra_for_rework_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:123 | Không | - | - | - | - | - | - | - |

### `_step_is_ignored_for_participants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3945 | Không | - | - | - | - | - | - | - |

### `_step_is_skip_for_rework_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:120 | Không | - | - | - | - | - | - | - |

### `_step_is_timeout_closed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:109 | Không | - | - | - | - | - | - | - |

### `_step_matches_rework_type_filters`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:126 | Không | - | - | - | - | - | - | gọi _step_is_done_for_rework_filter,_step_is_extra_for_rework_filter,_step_is_skip_for_rework_filter,_step_is_timeout_closed |

### `_subscribe_mentioned_users_from_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4966 | Không | - | - | - | - | - | - | gọi _is_mentioned_guest_comment_enabled |

### `_sync_current_user_id_to_phase_assignee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4294 | Không | - | current_user_id | - | - | - | - | gọi _effective_confirmation_assignee,_effective_sign_assignee |

### `_sync_document_attachment_to_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2585 | Không | - | res_id, res_model | - | - | 1 | - | - |

### `_trim_pdf_preview_whitespace_png`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1114 | Không | - | - | - | - | - | - | - |

### `_unlink_user_your_turn_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_notify | Tùy chỉnh Xboss | models/approval_request.py:155 | Không | - | - | - | - | 1 | - | gọi _get_your_turn_activity_type,_request_activity_domain |

### `_user_can_delete_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2907 | Không | - | - | - | - | - | - | - |

### `_user_can_execute_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:74 | Không | - | - | - | - | - | - | gọi _get_frozen_post_approval_flow,_get_request_type_sudo |

### `_user_can_print_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3227 | Không | - | - | - | - | - | - | - |

### `_validate_comment_upload_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:438 | Không | - | - | - | - | - | Workflow type '%s' has no comment attachment extensions configured. Set them on the Customization tab of the approval type.; File type '%(ext)s' is not allowed for comment attachments on this workflow | gọi _get_comment_allowed_extension_set |

### `_xb_allow_company_ids_from_command`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:440 | Không | - | - | - | - | - | - | - |

### `_xb_apply_custom_line_show_on_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_build_steps.py:17 | Không | - | - | - | - | - | - | - |

### `_xb_apply_type_step_show_on_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_build_steps.py:34 | Không | - | - | - | - | - | - | - |

### `_xb_attachment_belongs_to_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:334 | Không | - | - | - | - | 2 | - | - |

### `_xb_attachment_preview_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:705 | Không | - | - | - | - | 1 | - | nuốt lỗi; gọi _xb_bytes_look_like_pdf,_xb_is_office_like,_xb_pdf_magic_probe_from_attachment,_xb_prepare_comment_attachment_for_fileviewer |

### `_xb_blocker_user_outside_security_scope`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:476 | Không | - | - | - | - | 1 | - | - |

### `_xb_build_preview_image_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1096 | Không | - | - | - | - | - | - | - |

### `_xb_company_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:1700 | Không | - | - | - | - | 1 | - | gọi _report_pdf_safe_text |

### `_xb_convert_office_to_pdf_bytes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4708 | Không | - | - | - | - | - | Cannot convert an empty file to PDF.; Office preview requires LibreOffice server-side conversion (commands `libreoffice` or `soffice` in PATH).; PDF conversion did not produce an output file. Install  | gọi _xb_find_libreoffice_executable,_xb_safe_fs_basename |

### `_xb_document_zip_entry_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:683 | Không | - | - | - | - | - | - | gọi _xb_safe_fs_basename |

### `_xb_ensure_primary_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:525 | Không | - | is_primary | - | - | - | - | - |

### `_xb_extend_strip_end_through_tail_margin`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:765 | Không | - | - | - | - | - | - | - |

### `_xb_extend_whitespace_only_strip_end`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:799 | Không | - | - | - | - | - | - | - |

### `_xb_find_libreoffice_executable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4701 | Không | - | - | - | - | - | - | - |

### `_xb_guess_mimetype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4694 | Không | - | - | - | - | - | - | - |

### `_xb_is_office_like`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4661 | Không | - | - | - | - | - | - | - |

### `_xb_mark_attachment_primary_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:552 | Không | - | is_primary, primary_set_date, primary_set_user_id, version_name | - | - | - | Primary document cannot be changed while the request is waiting for signature or completed. | gọi _can_change_primary_document,_xb_sync_document_registry |

### `_xb_merge_y_intervals`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:597 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_xb_needs_registry_sync_for_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:322 | Không | - | - | - | - | - | - | - |

### `_xb_next_ink_top_after_y`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:783 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_xb_page_get_pixmap_hi_qual`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1077 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_xb_pdf_magic_probe_from_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2681 | Không | - | - | - | - | 1 | - | - |

### `_xb_pdf_next_seamless_strip_end_y`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:820 | Không | - | - | - | - | - | - | - |

### `_xb_pdf_page_content_clip_rect`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:535 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_xb_pdf_page_seamless_ink_y_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:624 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _xb_merge_y_intervals |

### `_xb_pdf_preview_payload_legacy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1010 | Không | - | - | - | - | - | - | gọi _trim_pdf_preview_whitespace_png,_xb_build_preview_image_entry,_xb_pdf_page_content_clip_rect,_xb_render_pixmap_with_zoom_fallback |

### `_xb_pdf_preview_payload_seamless`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:883 | Không | - | - | - | - | - | - | gọi _xb_build_preview_image_entry,_xb_extend_strip_end_through_tail_margin,_xb_extend_whitespace_only_strip_end,_xb_pdf_next_seamless_strip_end_y,_xb_pdf_page_content_clip_rect,_xb_pdf_page_seamless_i |

### `_xb_prepare_requester_department_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2760 | Không | - | - | - | - | - | - | gọi _xb_requester_department_from_user |

### `_xb_read_attachment_pdf_bytes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:408 | Không | - | - | - | - | 1 | - | - |

### `_xb_render_pixmap_with_zoom_fallback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:1064 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _xb_page_get_pixmap_hi_qual |

### `_xb_report_approval_step_visible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:7 | Không | - | - | - | - | - | - | gọi _is_approval_workflow |

### `_xb_report_data_uri_is_raster_wrapping_svg`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:275 | Không | - | - | - | - | - | - | - |

### `_xb_report_fold_assignee_changes_into_milestones`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:79 | Không | - | - | - | - | 1 | - | - |

### `_xb_report_source_document_preview_payload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:443 | Không | - | - | - | - | - | - | gọi _get_report_document_preview_payload,_xb_report_wizard_opts |

### `_xb_report_visible_approval_step_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:20 | Không | - | - | - | - | - | - | gọi _sorted_pipeline_steps,_xb_report_approval_step_visible |

### `_xb_report_wizard_option`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:255 | Không | - | - | - | - | - | - | - |

### `_xb_report_wizard_opts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:365 | Không | - | - | - | - | - | - | - |

### `_xb_request_code_should_allocate`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2730 | Không | - | - | - | - | - | - | - |

### `_xb_requester_department_from_user`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2749 | Không | - | - | - | - | - | - | - |

### `_xb_resolve_company_for_new_request_code`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2736 | Không | - | - | - | - | 1 | - | - |

### `_xb_resolve_source_preview_page_window`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:369 | Không | - | - | - | - | - | - | gọi _xb_report_wizard_opts |

### `_xb_safe_fs_basename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4653 | Không | - | - | - | - | - | - | - |

### `_xb_seamless_page_top_target_step_pt`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:498 | Không | - | - | - | - | - | - | - |

### `_xb_security_domain_for_user`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:579 | Không | - | - | - | - | - | - | - |

### `_xb_snapshot_multi_company_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:409 | Không | - | - | - | - | 1 | - | - |

### `_xb_sync_document_registry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:462 | Không | - | - | tạo ? | - | 1 | - | gọi _ensure_request_upload_attachment_owned,_sync_document_attachment_to_request,_xb_ensure_primary_document |

### `_xb_vertical_whitespace_gaps`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:729 | Không | - | - | - | - | - | - | - |

### `_xb_write_allow_company_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:417 | Không | - | allow_company_ids | - | - | 3 | Shared companies on the request must match the workflow configuration and cannot be expanded manually. | gọi _xb_allow_company_ids_from_command |

### `_xb_y_range_overlaps_ink`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/report_pdf_preview.py:750 | Không | - | - | - | - | - | - | - |

### `action_add_preview_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5436 | Không | - | attachment_ids, flow_phase, mentioned_user_ids, step_id | tạo xb.approval.comment; tạo ir.attachment | - | 1 | You can only comment in your active step before its deadline.; Enter a comment or attach at least one file.; Attachment '%(name)s' exceeds %(max)s MB limit.; Invalid attachment payload for '%s'.; Mark | gọi _allow_comment_primary_attachment,_can_comment,_get_comment_attachment_max_bytes,_get_comment_attachment_max_mb,_get_comment_target_step,_validate_comment_upload_filename |

### `action_add_runtime_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3422 | Không | - | - | - | - | - | - | gọi action_open_add_end_step_wizard |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3123 | Không | - | current_step_id, current_user_id, state | - | - | - | You do not have permission to cancel this request in its current state. | gọi _get_user_can_cancel,_log_action |

### `action_delete_preview_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5595 | Không | - | - | - | - | - | Comments on completed or cancelled requests cannot be modified.; Comment not found.; You can only delete your own comment.; You can no longer delete this comment in the current context. | gọi _can_comment,_comment_is_editable_in_context,_preview_primary_attachment_id,_preview_primary_document_changed,_xb_sync_document_registry |

### `action_disable_share_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4249 | Không | - | share_expire_at, share_token | - | - | - | Only requester or approval users can manage share link. | gọi _can_manage_share_link,_message_post_share_link_disabled,write |

### `action_disagree_no_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3182 | Không | - | - | - | - | - | This action is only available while the approval is in progress.; Your current step is not in progress.; You already commented on this step. Use "Disagree and proceed with comment" instead. | gọi _activate_next_step,_get_user_active_approval_step,_is_approval_workflow,_log_action,action_open_step_disagree_wizard |

### `action_disagree_with_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3204 | Không | - | - | - | - | - | This action is only available while the approval is in progress.; Your current step is not in progress.; Please add a comment before disagreeing and proceeding. | gọi _activate_next_step,_get_user_active_approval_step,_is_approval_workflow,_log_action,action_open_step_disagree_wizard |

### `action_download_all_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:626 | Không | - | - | - | - | - | No documents available to download. | mở ir.actions.act_url; gọi _action_download_documents_zip,_xb_sync_document_registry |

### `action_generate_share_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4230 | Không | - | - | - | - | - | Only requester or approval users can manage share link.; Please attach a PDF before creating a share link. | mở xb.approval.wizard.share.link; gọi _can_manage_share_link |

### `action_open_add_end_step_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3402 | Không | - | - | - | - | - | You can only add a step while the request is in progress or in confirmation.; This process does not allow adding steps in the current state.; You do not have permission to add steps. | mở xb.approval.wizard.add.end.step; gọi _can_add_end_step_by_user |

### `action_open_change_assignee_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3426 | Không | - | - | - | - | - | You can only change assignees while the request is still in progress.; This workflow does not allow changing assignees on its requests.; You do not have permission to change assignees on this request. | mở xb.approval.wizard.change.assignee; gọi _is_approval_user |

### `action_open_dashboard_list`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5251 | Không | - | - | - | - | - | - | ref xb_approval_document.view_xb_approval_request_tree,xb_approval_document.view_xb_approval_request_form,xb_approval_document.view_xb_approval_request_kanban,xb_approval_document.view_xb_approval_req |

### `action_open_document_registry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:583 | Không | - | - | - | - | - | - | ref xb_approval_document.view_xb_approval_request_document_kanban,xb_approval_document.view_xb_approval_request_document_search; gọi _xb_sync_document_registry |

### `action_open_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4270 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `action_open_request_create_from_attachment`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5305 | Không | - | mimetype, res_id, res_model | tạo ? | - | 2 | Uploaded file not found.; Only PDF is allowed.; No approval type is available for your user. Please contact administrator.; You no longer have permission for the selected process. | gọi create |

### `action_open_request_settings_form`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4280 | Không | - | - | - | - | - | - | mở xb.approval.request |

### `action_open_return_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:792 | Không | - | - | - | - | - | You do not have permission to return this request. | mở xb.approval.wizard.return; gọi _user_can_execute_return |

### `action_open_step_ack_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:177 | Không | - | - | - | - | - | - | gọi _action_open_step_decision_wizard |

### `action_open_step_agree_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:173 | Không | - | - | - | - | - | - | gọi _action_open_step_decision_wizard |

### `action_open_step_disagree_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_workflow_mode.py:143 | Không | - | - | - | - | - | - | gọi _action_open_step_decision_wizard |

### `action_open_submit_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3073 | Không | - | - | - | - | - | - | mở xb.approval.wizard.submit.request; gọi _prepare_submit_validations |

### `action_open_summary_print_options_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:180 | Không | - | - | tạo xb.approval.summary.print.wizard | - | - | No primary document is set for this request. Open Documents and set a primary document before printing the summary PDF. | ref xb_approval_document_report.view_xb_approval_summary_print_wizard_form; gọi _xb_sync_document_registry |

### `action_print_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_request.py:175 | Không | - | - | - | - | - | - | ref xb_approval_document_report.action_report_xb_approval_summary |

### `action_read_no_further_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3167 | Không | - | - | - | - | - | This action is only available while the approval is in progress.; Your current step is not in progress. | gọi _activate_next_step,_get_user_running_step,_is_approval_workflow,action_approve_step |

### `action_refuse_current_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4258 | Không | - | current_step_id, current_user_id, state, user_skipped | - | - | - | Only running request can be refused. | gọi _ensure_current_actor,_is_admin,_log_action |

### `action_set_primary_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:537 | Không | - | is_primary | - | - | - | Primary document cannot be changed while the request is waiting for signature or completed.; Document not found on this request. | gọi _can_change_primary_document |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3064 | Không | - | - | - | - | - | - | gọi _finalize_submit,_get_request_type_sudo,_prepare_submit_validations,action_open_submit_wizard |

### `action_update_preview_comment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5506 | Không | - | attachment_ids, content | tạo ir.attachment | - | 2 | Comments on completed or cancelled requests cannot be modified.; Comment not found.; You can only edit your own comment.; You can no longer edit this comment in the current context.; Marking a comment | gọi _allow_comment_primary_attachment,_can_comment,_comment_is_editable_in_context,_get_comment_attachment_max_bytes,_get_comment_attachment_max_mb,_preview_primary_attachment_id |

### `action_user_skip_current_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:3563 | Không | - | current_step_id, current_user_id, state, user_skipped | - | - | - | You do not have permission to skip steps. | gọi _activate_next_step,_get_can_skip_in_preview,_is_admin,_log_action,_mark_step_activity_done |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2775 | Có | 4/5 | code, company_id, document_attachment_id, pdf_upload, pdf_upload_filename | tạo ? | - | 3 | Direct state changes are not allowed. | gọi _check_type_group_permission,_is_admin,_process_pdf_upload,_xb_prepare_requester_department_vals,_xb_request_code_should_allocate,_xb_resolve_company_for_new_request_code |

### `cron_auto_timeout_step`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4054 | Không | - | completion_type, state | - | - | - | - | - |

### `cron_sla_multi_reminder`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4090 | Không | - | - | - | - | - | - | - |

### `get_mention_candidates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4001 | Không | - | - | - | - | 1 | - | gọi _get_mention_candidate_user_ids |

### `get_personal_dashboard_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5123 | Không | - | - | - | - | 1 | - | gọi _xb_company_label |

### `get_preview_comment_edit_flags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5408 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _can_comment,_comment_is_editable_in_context |

### `get_preview_comments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5341 | Không | - | - | - | - | - | - | gọi _serialize_preview_comments |

### `get_preview_comments_page`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5345 | Không | - | - | - | - | - | - | gọi _serialize_preview_comments |

### `get_preview_document_panel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_document.py:776 | Không | - | - | - | - | - | - | gọi _get_can_open_document_registry_in_preview,_get_primary_preview_revision_token,_resolve_primary_preview_url,_serialize_preview_documents,_xb_sync_document_registry |

### `get_preview_payload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4310 | Không | - | - | - | - | - | - | gọi _allow_comment_primary_attachment,_allow_preview_primary_file,_allow_share_request,_can_comment,_can_manage_share_link,_can_submit_by_user |

### `get_preview_step_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:5367 | Không | - | - | - | - | - | - | gọi get_preview_payload |

### `prepare_preview_comment_attachments_for_fileviewer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4802 | Không | - | - | - | - | 1 | Request not found.; Comment not found.; You do not have access to this request. | gọi _xb_prepare_comment_attachment_for_fileviewer |

### `preview_return_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request_return.py:180 | Không | - | - | - | - | - | - | gọi _collect_reexecute_source_steps,_effective_confirmation_assignee,_effective_sign_assignee,_get_frozen_post_approval_flow,_return_plan_line,_return_plan_line_from_step |

### `replace_draft_pdf_from_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4511 | Không | - | document_attachment_id, pdf_upload, pdf_upload_filename | - | - | - | Only draft requests can replace the PDF from preview.; You are not allowed to edit this request. | gọi _can_submit_by_user,_process_pdf_upload,get_preview_payload,write |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:2917 | Có | 4/0 | - | - | - | - | Only draft approval requests can be deleted. Requests not in draft: %s; You can only delete your own draft approval requests. Not allowed: %s | gọi _user_can_delete_request |

### `write_preview_draft_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/approval_request.py:4546 | Không | - | - | - | - | - | Only draft requests can be edited from preview.; You are not allowed to edit this request.; Request name is required.; One or more tags are not available for this company. | gọi _can_submit_by_user,_get_available_tags_for_preview,get_preview_payload,write |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_approval_request | Approval Requests | kanban,tree,form | - | {'create': 0, 'search_default_my_requests': 1} | xb_approval_document |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_xb_approval_request | Requests | - | - | xb_approval_document |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_xb_approval_summary | Approval Summary | qweb-html | xb_approval_document_report.report_xb_approval_summary | paperformat_xb_approval_summary | xb_approval_document_report |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_xb_approval_timeout | XB Approval Timeout Auto Move | 5 minutes | True | model.cron_auto_timeout_step() | xb_approval_document |
| ir_cron_xb_approval_sla_reminder | XB Approval SLA Multi Reminder | 10 minutes | True | model.cron_sla_multi_reminder() | xb_approval_document |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_approval_your_turn | Approval: Your turn | Your turn: {{ object.name }}{{ ' (assignee changed)' if ctx.get('assignee_changed') else '' }} | - | - | xb_approval_document_notify |
| mail_template_approval_sla_reminder | Approval: SLA reminder | SLA reminder: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_return_confirm_sign | Approval: Return from confirm/sign | Return from confirm/sign: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_return_running | Approval: Return during steps | Return during approval: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_comment | Approval: New comment | New comment: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_complete | Approval: Completed | Completed: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_agree | Approval: Agree / opinion | Agreed: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_return_requester | Approval: Returned to requester | Returned for rework: {{ object.name }} | - | - | xb_approval_document_notify |
| mail_template_approval_cancel | Approval: Cancelled (disagree) | Cancelled: {{ object.name }} | - | - | xb_approval_document_notify |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_xb_approval_request_own_or_assignee | Approval Request: own or assignee | ['\|', '\|', '\|', '\|', '\|', ('request_user_id', '=', user.id), ('current_user_id', '=', user.id), ('step_ids.user_id', '=', user.id), ('comment_ids.user_id', '=', user.id), ('message_follower_ids.p | ['base.group_user', 'xb_approval_document.group_xb_approval_user'] | - | xb_approval_document |
| rule_xb_approval_request_direct_report | Approval Request: HR manager subordinates | ['\|', ('request_user_id.employee_ids.parent_id.user_id', '=', user.id), ('request_user_id.employee_ids', 'child_of', user.employee_id.ids)] | ['base.group_user', 'xb_approval_document.group_xb_approval_user'] | - | xb_approval_document |
| rule_xb_approval_request_department_peers | Approval Request: department tree requesters | [('requester_department_id', 'child_of', user.employee_id.department_id.ids)] | ['base.group_user', 'xb_approval_document.group_xb_approval_user'] | - | xb_approval_document |
| rule_xb_approval_request_manager_all | Approval Request: admin all | [(1, '=', 1)] | ['xb_approval_document.group_xb_approval_admin'] | - | xb_approval_document |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_approval_document.group_xb_approval_user` | RWCD | xb_approval_document |
| `xb_approval_document.group_xb_approval_admin` | RWCD | xb_approval_document |
| `base.group_user` | RWCD | xb_approval_document |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_approval_document.group_xb_approval_user` | Approval Document User | - |
| `xb_approval_document.group_xb_approval_admin` | Approval Document Admin | xb_approval_document.group_xb_approval_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_approval_document/models/approval_request_return.py:668 _pipeline_archive_chip_fields | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_qr_hash_data/models/approval_request.py:7 _generate_qr_code_image_value | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_report/models/report_pdf_preview.py:438 _xb_bytes_look_like_pdf | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_notify/models/approval_request.py:614 _notify_step_reminder | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_notify/models/approval_request.py:605 _schedule_step_activity | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_notify/models/approval_request.py:114 _mark_all_approval_activities_done | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_notify/models/approval_request.py:104 _mark_step_activity_done | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_document/models/approval_request.py:11 _xb_prepare_comment_attachment_for_fileviewer | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_approval_document_notify/models/approval_request.py:680 _schedule_return_rework_activity | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:332 _compute_security_company_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:352 _compute_allow_company_names | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:381 _compute_participant_user_ids | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:409 _xb_snapshot_multi_company_vals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:417 _xb_write_allow_company_ids | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:462 _onchange_type_id_snapshot_multi_company | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:476 _xb_blocker_user_outside_security_scope | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:525 _check_company | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:43 _get_step_pipeline_waves | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:1700 _xb_company_label | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:1859 _get_report_transcript_timeline | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_approval_document/models/approval_request.py:2429 _get_report_qr_code_value | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2472 _get_report_qr_image_data_uri | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2508 _get_report_user_avatar_initial | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2518 _get_report_user_avatar_data_uri | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2541 _get_report_company_address_one_line | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2564 _get_report_company_phone_email_line | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2577 _compute_share_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2585 _sync_document_attachment_to_request | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2595 _ensure_request_upload_attachment_owned | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2625 _process_pdf_upload | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2681 _xb_pdf_magic_probe_from_attachment | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2736 _xb_resolve_company_for_new_request_code | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2775 create | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:2838 write | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:369 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:3045 _prepare_submit_validations | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:3728 _resolve_step_user | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:3752 _eval_assignee_python_rule | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:3888 _log_action | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:3989 _get_mention_candidate_user_ids | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4001 get_mention_candidates | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request.py:4015 _get_preview_mail_url | Tham chiếu cứng: xb_approval_document.action_xb_approval_request |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4029 _get_request_type_sudo | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_approval_document/models/approval_request.py:4109 _get_reminder_thresholds | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4125 _notify_step_reminder | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request.py:4125 _notify_step_reminder | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:614 _notify_step_reminder | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:614 _notify_step_reminder | Tham chiếu cứng: xb_approval_document_notify.mail_activity_data_approval_sla_reminder, mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4141 _schedule_step_activity | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request.py:4141 _schedule_step_activity | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4184 _mark_step_activity_done | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request.py:4184 _mark_step_activity_done | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4757 _xb_prepare_comment_attachment_for_fileviewer | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_document/models/approval_request.py:11 _xb_prepare_comment_attachment_for_fileviewer | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:4802 prepare_preview_comment_attachments_for_fileviewer | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:5101 _check_type_group_permission | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:5123 get_personal_dashboard_data | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request.py:5251 action_open_dashboard_list | Tham chiếu cứng: xb_approval_document.view_xb_approval_request_tree, xb_approval_document.view_xb_approval_request_form, xb_approval_document.view_xb_approval_request_kanban, xb_approval_document.view |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:5305 action_open_request_create_from_attachment | Chạy quyền hệ thống (2 chỗ) |
| silent_except | Trung bình | xb_approval_document/models/approval_request.py:5408 get_preview_comment_edit_flags | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:5436 action_add_preview_comment | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request.py:5506 action_update_preview_comment | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:334 _xb_attachment_belongs_to_request | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:356 _resolve_primary_preview_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:462 _xb_sync_document_registry | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request_document.py:583 action_open_document_registry | Tham chiếu cứng: xb_approval_document.view_xb_approval_request_document_kanban, xb_approval_document.view_xb_approval_request_document_search |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:648 _action_download_documents_zip | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:705 _xb_attachment_preview_url | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_approval_document/models/approval_request_document.py:705 _xb_attachment_preview_url | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_approval_document/models/approval_request_document.py:730 _serialize_preview_documents | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_return.py:48 _open_lifecycle_round | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_return.py:422 _schedule_return_rework_activity | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document/models/approval_request_return.py:422 _schedule_return_rework_activity | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document/models/approval_request_return.py:463 execute_return | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_approval_document/models/approval_request_workflow_mode.py:264 _close_lifecycle_round | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:24 _approval_activity_type_ids | Tham chiếu cứng: xmlid |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:49 _find_request_activities | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:59 _collect_user_approval_activities | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:59 _collect_user_approval_activities | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:86 _mark_all_request_activities_done | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:86 _mark_all_request_activities_done | Tham chiếu cứng: mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:118 _collect_mention_activities_from_comments | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:146 _get_your_turn_activity_type | Tham chiếu cứng: xb_approval_document_notify.mail_activity_data_approval_your_turn, mail.mail_activity_data_todo |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:155 _unlink_user_your_turn_activities | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_notify/models/approval_request.py:166 _create_your_turn_activity | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_notify/models/approval_request.py:332 _send_workflow_template_mail | Tham chiếu cứng: template_xmlid |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:79 _xb_report_fold_assignee_changes_into_milestones | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_report/models/approval_request.py:175 action_print_summary | Tham chiếu cứng: xb_approval_document_report.action_report_xb_approval_summary |
| env_ref | Trung bình | xb_approval_document_report/models/approval_request.py:180 action_open_summary_print_options_wizard | Tham chiếu cứng: xb_approval_document_report.view_xb_approval_summary_print_wizard_form |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:260 _get_approval_summary_layout_ref | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:443 _render_share_approval_summary_html | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approval_document_report/models/approval_request.py:443 _render_share_approval_summary_html | Tham chiếu cứng: xb_approval_document_report.action_report_xb_approval_summary |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:467 _find_approval_summary_attachment | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/approval_request.py:480 _ensure_approval_summary_attachment | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approval_document_report/models/approval_request.py:480 _ensure_approval_summary_attachment | Tham chiếu cứng: report_ref |
| env_ref | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:91 _get_approval_summary_print_metrics | Tham chiếu cứng: xb_approval_document_report.paperformat_xb_approval_summary |
| sudo | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:193 _get_report_document_preview_payload | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:193 _get_report_document_preview_payload | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:408 _xb_read_attachment_pdf_bytes | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:460 _get_report_preview_raster_scale | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:517 _get_report_preview_render_dpi | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:535 _xb_pdf_page_content_clip_rect | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:597 _xb_merge_y_intervals | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:624 _xb_pdf_page_seamless_ink_y_intervals | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:783 _xb_next_ink_top_after_y | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:1064 _xb_render_pixmap_with_zoom_fallback | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_approval_document_report/models/report_pdf_preview.py:1077 _xb_page_get_pixmap_hi_qual | Bắt lỗi rồi bỏ qua im lặng |
| sensitive_button_no_group | Trung bình | xb_approval_document/views/approval_request_views.xml view_xb_approval_request_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:99 | Trường security_company_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:114 | Trường participant_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:177 | Trường type_allow_preview_primary_file không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:289 | Trường runtime_step_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:290 | Trường runtime_step_user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:293 | Trường runtime_step_sla_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:309 | Trường post_approval_flow_snapshot không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:326 | Trường assignee_user_domain không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:611 | Trường sla_calendar_id_snapshot không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:618 | Trường color không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:622 | Trường kanban_subtitle không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request.py:665 | Trường document_datas không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request_return.py:14 | Trường type_allow_return không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request_return.py:20 | Trường type_return_allowed_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request_return.py:27 | Trường lifecycle_round_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_document/models/approval_request_return.py:38 | Trường return_event_ids không có trên view nào đã quét |
| cron | Thông tin | xb_approval_document/data/ir_cron_data.xml | Cron XB Approval Timeout Auto Move (5 minutes) |
| cron | Thông tin | xb_approval_document/data/ir_cron_data.xml | Cron XB Approval SLA Multi Reminder (10 minutes) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Move to Next Step

- Điểm vào: Move to Next Step (hàm action_move_next)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:3138), Tùy chỉnh Xboss, không gọi super
  2. xb_approval_document_notify (models/approval_request.py:684), Tùy chỉnh Xboss, gọi super
- Báo lỗi: Only current assignee can perform this action.; Your current step is not in progress.; Please add a comment before agreeing with comment.
- Hàm phụ được gọi: _activate_next_step; _from_confirmed_to_signing; _get_user_running_step; _is_active_phase_assignee; _is_approval_workflow; _log_action; action_approve_step; _mark_user_approval_activities_done; _notify_complete_email
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Print Summary PDF

- Điểm vào: Print Summary PDF (hàm action_open_summary_print_options_wizard)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document_report (models/approval_request.py:180), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: xb.approval.summary.print.wizard
- Báo lỗi: No primary document is set for this request. Open Documents and set a primary document before printing the summary PDF.
- Hàm phụ được gọi: _xb_sync_document_registry
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Return

- Điểm vào: Return (hàm action_open_return_wizard)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request_return.py:792), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You do not have permission to return this request.
- Hàm phụ được gọi: _user_can_execute_return
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Change assignees

- Điểm vào: Change assignees (hàm action_open_change_assignee_wizard)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:3426), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only change assignees while the request is still in progress.; This workflow does not allow changing assignees on its requests.; You do not have permission to change assignees on this request.
- Hàm phụ được gọi: _is_approval_user
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Add step

- Điểm vào: Add step (hàm action_open_add_end_step_wizard)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:3402), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only add a step while the request is in progress or in confirmation.; This process does not allow adding steps in the current state.; You do not have permission to add steps.
- Hàm phụ được gọi: _can_add_end_step_by_user
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Share Link

- Điểm vào: Share Link (hàm action_generate_share_link)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:4230), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Only requester or approval users can manage share link.; Please attach a PDF before creating a share link.
- Hàm phụ được gọi: _can_manage_share_link
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel Share Link

- Điểm vào: Cancel Share Link (hàm action_disable_share_link)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:4249), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Only requester or approval users can manage share link.
- Hàm phụ được gọi: _can_manage_share_link; _message_post_share_link_disabled; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approval_document (models/approval_request.py:3123), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You do not have permission to cancel this request in its current state.
- Hàm phụ được gọi: _get_user_can_cancel; _log_action
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
