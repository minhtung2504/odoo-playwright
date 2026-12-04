# Hồ sơ kỹ thuật: `project.issue`

Mô tả: Project Issue  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Project Issue, _order=priority desc, create_date desc, _check_company_auto=True

## Số liệu

- Trường: 79 (Xboss 79, chuẩn bị sửa 0)
- Hàm: 69 (ghi đè hàm chuẩn 0, ghi đè không gọi super 2)
- Nút: 7 (Xboss 7); báo cáo 0; cron 0; record rule 6
- Phát hiện: {'Cao': 3, 'Trung bình': 13, 'Thấp': 31, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_project_issue | Tùy chỉnh Xboss | define | models/project_issue.py:9 |
| xb_project_issue_next_stage | Tùy chỉnh Xboss | extend | models/project_issue.py:5 |
| xb_project_issue_stage_state | Tùy chỉnh Xboss | extend | models/project_issue.py:4 |
| cc1_project | Tùy chỉnh Xboss | extend | models/project_issue.py:5 |
| cc1_project_issue | Tùy chỉnh Xboss | extend | models/_project_issue_checklist.py:29 |
| cc1_project_issue | Tùy chỉnh Xboss | extend | models/project_issue.py:12 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Issue | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_project_issue:17 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_project_issue:18 | - |
| Days since creation date | `days_since_creation` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_inactivity_days` | - | xb_project_issue:19 | - |
| Deadline | `date_deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:21 | cc1_project_issue |
| Contact | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_project_issue:22 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user.company_id.id | - | res.company | xb_project_issue:24 | cc1_project |
| Private Note | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:25 | - |
| Kanban State | `kanban_state` | Selection | Tùy chỉnh Xboss | True | - | normal | - | `normal` = Normal; `blocked` = Blocked; `done` = Ready for next stage | xb_project_issue:26 | - |
| Email | `email_from` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:32 | - |
| Watchers Emails | `email_cc` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:34 | - |
| Assigned Date | `date_open` | Datetime | Tùy chỉnh Xboss | - | False | fields.Datetime.now() | - | - | xb_project_issue:36 | cc1_project |
| Closed Date | `date_closed` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:38 | - |
| Date | `date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:40 | - |
| Last Stage Update | `date_last_stage_update` | Datetime | Tùy chỉnh Xboss | - | - | fields.Datetime.now | - | - | xb_project_issue:41 | - |
| Channel | `channel` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:43 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.tags | xb_project_issue:44 | - |
| Priority | `priority` | Selection | Tùy chỉnh Xboss | - | - | 0 | - | `0` = Low; `1` = Normal | xb_project_issue:45 | - |
| Stage | `stage_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.task.type | xb_project_issue:47 | cc1_project, cc1_project_issue |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_project_issue:50 | - |
| Duration | `duration` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:56 | - |
| Original Task | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_project_issue:57 | - |
| Count Issue Solving Tasks | `count_issue_solving_task` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_issue_solving_task` | - | xb_project_issue:59 | - |
| Issue Solving Tasks | `task_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_project_issue:61 | - |
| Assign Date | `day_open` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_day` (lưu) | - | xb_project_issue:63 | - |
| Close Date | `day_close` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_day` (lưu) | - | xb_project_issue:65 | - |
| Receiver | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | res.users | xb_project_issue:68 | cc1_project, cc1_project_issue |
| Working Hours to assign the Issue | `working_hours_open` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_day` (lưu) | - | xb_project_issue:70 | - |
| Working Hours to close the Issue | `working_hours_close` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_day` (lưu) | - | xb_project_issue:72 | - |
| Days since last action | `inactivity_days` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_inactivity_days` | - | xb_project_issue:74 | - |
| Color Index | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:76 | - |
| User Email | `user_email` | Char | Tùy chỉnh Xboss | - | True | - | related `user_id.email` | - | xb_project_issue:77 | - |
| Last Action | `date_action_last` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:79 | - |
| Next Action Date | `date_action_next` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_action_next` | - | xb_project_issue:80 | - |
| Raised by | `creator_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda o: o.env.user.partner_id.id | - | res.partner | xb_project_issue_next_stage:8 | cc1_project |
| Solvers | `solver_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_project:10 | - |
| Can see next stage | `can_see_next_stage` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_see_next_stage` | - | cc1_project:14 | - |
| Done / Total | `display_solving` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_solving_issue` | - | cc1_project:16 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attachment_ids` | ir.attachment | cc1_project:18 | - |
| Orther Attachments | `other_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attachment_ids` | ir.attachment | cc1_project:19 | - |
| - | `has_checklist_task_instance_ids` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_checklist_task_instances` | - | cc1_project_issue:34 | - |
| - | `checklist_task_instance_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_checklist_task_instances` | checklist.task.instance | cc1_project_issue:36 | - |
| Checklist progress rate | `checklist_progress_rate` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_task_checklist_progress_rate` | - | cc1_project_issue:38 | - |
| Checklists Readonly | `checklist_readonly` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_checklist_readonly` | - | cc1_project_issue:40 | - |
| Quantity Done | `qty_done` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_qty` | - | cc1_project_issue:42 | - |
| Quantity Total | `qty_total` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_qty` | - | cc1_project_issue:43 | - |
| Starting Date | `date_start` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:20 | - |
| Ending Date | `date_end` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:21 | - |
| Is Closed Stage | `rel_stage_closed` | Boolean | Tùy chỉnh Xboss | - | - | - | related `stage_id.is_closed` | - | cc1_project_issue:24 | - |
| Stage State | `stage_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `stage_id.state` | `lambda self: self._get_states()` | cc1_project_issue:30 | - |
| Project | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | cc1_project_issue:32 | - |
| - | `proposal` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:34 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:35 | - |
| - | `assigned_by_leader` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:36 | - |
| Approver | `approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_project_issue:37 | - |
| Resolve Approver | `resolve_approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_project_issue:38 | - |
| - | `can_transfer_to_task` | Boolean | Tùy chỉnh Xboss | - | - | - | related `stage_id.issue_can_transfer_to_task` | - | cc1_project_issue:40 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.issue.category | cc1_project_issue:42 | - |
| Report To | `report_to_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_project_issue:43 | - |
| Parent Issue | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.issue | cc1_project_issue:45 | - |
| Progress Checklist | `progress_checklist` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress_checklist` | - | cc1_project_issue:46 | - |
| Allow Next Stage User | `allow_next_stage_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_next_stage_user` | res.users | cc1_project_issue:48 | - |
| Allow Next Stage User | `allow_next_stage_user` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_next_stage_user` | - | cc1_project_issue:56 | - |
| Move stage by approver only | `move_stage_by_approver_only` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_next_stage_user` | - | cc1_project_issue:58 | - |
| Is Error | `is_error` | Boolean | Tùy chỉnh Xboss | - | - | False | compute `_compute_error` | - | cc1_project_issue:60 | - |
| Text Error | `text_error` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_error` | - | cc1_project_issue:62 | - |
| Is Done | `is_done` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_stage_state` (lưu) | - | cc1_project_issue:64 | - |
| Is Readonly Basic Info | `is_readonly_basic_info` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_stage_state` (lưu) | - | cc1_project_issue:66 | - |
| Readonly Done Date | `is_readonly_done_date` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_readonly_done_date` | - | cc1_project_issue:69 | - |
| - | `parent_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:71 | - |
| Level | `level_tree` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_level_tree` | - | cc1_project_issue:72 | - |
| Due Warning | `due_warning` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_due_warning` | `soon_due` = Soon Due; `overdue` = OverDue | cc1_project_issue:73 | - |
| Remaning Duration | `remaining_duration` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_remaing_duration` | - | cc1_project_issue:75 | - |
| - | `_domain_partner_as_internal_user` | Char | Tùy chỉnh Xboss | - | - | - | compute `_get_domain_partner_as_internal_user` (lưu) | - | cc1_project_issue:77 | - |
| - | `is_internal_project` | Boolean | Tùy chỉnh Xboss | - | - | - | related `project_id.is_internal_project` | - | cc1_project_issue:79 | - |
| - | `transferred_task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | cc1_project_issue:81 | - |
| Supporters | `supporter_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_project_issue:84 | - |
| Done Date | `date_finished` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_issue:87 | - |
| Team | `team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task.team | cc1_project_issue:90 | - |
| Overdue | `is_late` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_late` | - | cc1_project_issue:92 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `_domain_partner_as_internal_user` | compute | ['is_internal_project'] | cc1_project_issue |
| `active` | field_default | True | xb_project_issue |
| `allow_next_stage_user` | compute | ['create_uid', 'user_id', 'creator_id', 'creator_id.user_ids', 'stage_id'] | cc1_project_issue |
| `allow_next_stage_user_ids` | compute | ['create_uid', 'user_id', 'creator_id', 'creator_id.user_ids', 'stage_id'] | cc1_project_issue |
| `approver_id` | onchange | ['creator_id'] | cc1_project_issue _onchange_issue_creator_approver |
| `attachment_ids` | compute | - | cc1_project |
| `can_see_next_stage` | compute | ['user_id', 'solver_ids', 'create_uid', 'creator_id'] | cc1_project |
| `can_transfer_to_task` | related | stage_id.issue_can_transfer_to_task | - |
| `checklist_progress_rate` | compute | ['checklist_task_instance_ids', 'checklist_task_instance_ids.complete'] | cc1_project_issue |
| `checklist_readonly` | compute | - | cc1_project_issue |
| `checklist_task_instance_ids` | compute | ['task_checklists', 'task_checklists.name'] | cc1_project_issue |
| `company_id` | field_default | lambda self: self.env.user.company_id.id | cc1_project |
| `company_id` | default_get | - | xb_project_issue |
| `count_issue_solving_task` | compute | ['task_ids', 'task_ids.project_issue_id'] | xb_project_issue |
| `creator_id` | field_default | lambda o: o.env.user.partner_id.id | cc1_project |
| `date_action_next` | compute | ['activity_ids', 'activity_ids.date_deadline'] | xb_project_issue |
| `date_last_stage_update` | field_default | fields.Datetime.now | xb_project_issue |
| `date_open` | field_default | fields.Datetime.now() | cc1_project |
| `date_open` | create_override | - | xb_project_issue |
| `day_close` | compute | ['create_date', 'date_closed', 'date_open'] | xb_project_issue |
| `day_open` | compute | ['create_date', 'date_closed', 'date_open'] | xb_project_issue |
| `days_since_creation` | compute | ['create_date', 'date_action_last', 'date_last_stage_update'] | xb_project_issue |
| `display_solving` | compute | - | cc1_project_issue |
| `due_warning` | compute | ['date_deadline', 'date_finished'] | cc1_project_issue |
| `email_from` | onchange | ['partner_id'] | xb_project_issue _onchange_partner_id |
| `email_from` | onchange | ['project_id'] | xb_project_issue _onchange_project_id |
| `has_checklist_task_instance_ids` | compute | ['task_checklists', 'task_checklists.name'] | cc1_project_issue |
| `inactivity_days` | compute | ['create_date', 'date_action_last', 'date_last_stage_update'] | xb_project_issue |
| `is_done` | compute | ['stage_id', 'stage_id.state'] | cc1_project_issue |
| `is_error` | field_default | - | cc1_project_issue |
| `is_error` | compute | ['user_id', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished'] | cc1_project_issue |
| `is_internal_project` | related | project_id.is_internal_project | - |
| `is_late` | compute | ['date_deadline'] | cc1_project_issue |
| `is_readonly_basic_info` | compute | ['stage_id', 'stage_id.state'] | cc1_project_issue |
| `is_readonly_done_date` | compute | ['create_uid'] | cc1_project_issue |
| `kanban_state` | field_default | normal | xb_project_issue |
| `level_tree` | compute | ['parent_id'] | cc1_project_issue |
| `mail_create_nolog` | create_override | - | xb_project_issue |
| `move_stage_by_approver_only` | compute | ['create_uid', 'user_id', 'creator_id', 'creator_id.user_ids', 'stage_id'] | cc1_project_issue |
| `other_attachment_ids` | compute | - | cc1_project |
| `partner_id` | onchange | ['project_id'] | xb_project_issue _onchange_project_id |
| `priority` | field_default | 0 | xb_project_issue |
| `progress_checklist` | compute | - | cc1_project_issue |
| `project_id` | action_context | active_id | xb_project_issue act_project_project_2_project_issue_all |
| `qty_done` | compute | ['checklist_task_instance_ids', 'checklist_task_instance_ids.complete'] | cc1_project_issue |
| `qty_total` | compute | ['checklist_task_instance_ids', 'checklist_task_instance_ids.complete'] | cc1_project_issue |
| `rel_stage_closed` | related | stage_id.is_closed | - |
| `remaining_duration` | compute | ['date_deadline', 'date_finished'] | cc1_project_issue |
| `resolve_approver_id` | onchange | ['user_id'] | cc1_project_issue _onchange_issue_user_approver |
| `stage_id` | default_get | - | xb_project_issue |
| `stage_id` | default_get | - | cc1_project_issue |
| `stage_id` | onchange | ['project_id'] | xb_project_issue _onchange_project_id |
| `stage_state` | related | stage_id.state | - |
| `text_error` | compute | ['user_id', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished'] | cc1_project_issue |
| `user_email` | related | user_id.email | - |
| `user_id` | field_default | - | cc1_project_issue |
| `user_id` | onchange | ['task_id'] | cc1_project _onchange_task_id |
| `user_id` | onchange | ['team_id'] | cc1_project_issue _onchange_issue_project |
| `working_hours_close` | compute | ['create_date', 'date_closed', 'date_open'] | xb_project_issue |
| `working_hours_open` | compute | ['create_date', 'date_closed', 'date_open'] | xb_project_issue |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_partner_id` | partner_id | email_from | xb_project_issue/models/project_issue.py:164 |
| `_onchange_project_id` | project_id | email_from, partner_id, stage_id | xb_project_issue/models/project_issue.py:168 |
| `_onchange_task_id` | task_id | user_id | cc1_project/models/project_issue.py:35 |
| `_onchange_issue_project` | team_id | user_id | cc1_project_issue/models/project_issue.py:159 |
| `_onchange_issue_user_approver` | user_id | resolve_approver_id | cc1_project_issue/models/project_issue.py:370 |
| `_onchange_issue_creator_approver` | creator_id | approver_id | cc1_project_issue/models/project_issue.py:376 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `days_since_creation` | `_compute_inactivity_days` | Không | create_date, date_action_last, date_last_stage_update | xb_project_issue/models/project_issue.py:138 |
| `count_issue_solving_task` | `_compute_count_issue_solving_task` | Không | task_ids, task_ids.project_issue_id | xb_project_issue/models/project_issue.py:100 |
| `day_open` | `_compute_day` | Có | create_date, date_closed, date_open | xb_project_issue/models/project_issue.py:117 |
| `day_close` | `_compute_day` | Có | create_date, date_closed, date_open | xb_project_issue/models/project_issue.py:117 |
| `working_hours_open` | `_compute_day` | Có | create_date, date_closed, date_open | xb_project_issue/models/project_issue.py:117 |
| `working_hours_close` | `_compute_day` | Có | create_date, date_closed, date_open | xb_project_issue/models/project_issue.py:117 |
| `inactivity_days` | `_compute_inactivity_days` | Không | create_date, date_action_last, date_last_stage_update | xb_project_issue/models/project_issue.py:138 |
| `date_action_next` | `_compute_date_action_next` | Không | activity_ids, activity_ids.date_deadline | xb_project_issue/models/project_issue.py:156 |
| `can_see_next_stage` | `_compute_can_see_next_stage` | Không | user_id, solver_ids, create_uid, creator_id | cc1_project/models/project_issue.py:39 |
| `display_solving` | `_compute_solving_issue` | Không | - | cc1_project_issue/models/project_issue.py:147 |
| `attachment_ids` | `_compute_attachment_ids` | Không | - | cc1_project/models/project_issue.py:21 |
| `other_attachment_ids` | `_compute_attachment_ids` | Không | - | cc1_project/models/project_issue.py:21 |
| `has_checklist_task_instance_ids` | `_compute_checklist_task_instances` | Không | task_checklists, task_checklists.name | cc1_project_issue/models/_project_issue_checklist.py:64 |
| `checklist_task_instance_ids` | `_compute_checklist_task_instances` | Không | task_checklists, task_checklists.name | cc1_project_issue/models/_project_issue_checklist.py:64 |
| `checklist_progress_rate` | `_compute_task_checklist_progress_rate` | Không | checklist_task_instance_ids, checklist_task_instance_ids.complete | cc1_project_issue/models/_project_issue_checklist.py:85 |
| `checklist_readonly` | `_compute_checklist_readonly` | Không | - | cc1_project_issue/models/_project_issue_checklist.py:45 |
| `qty_done` | `_compute_qty` | Không | checklist_task_instance_ids, checklist_task_instance_ids.complete | cc1_project_issue/models/_project_issue_checklist.py:79 |
| `qty_total` | `_compute_qty` | Không | checklist_task_instance_ids, checklist_task_instance_ids.complete | cc1_project_issue/models/_project_issue_checklist.py:79 |
| `progress_checklist` | `_compute_progress_checklist` | Không | - | cc1_project_issue/models/project_issue.py:347 |
| `allow_next_stage_user_ids` | `_compute_allow_next_stage_user` | Không | create_uid, user_id, creator_id, creator_id.user_ids, stage_id | cc1_project_issue/models/project_issue.py:382 |
| `allow_next_stage_user` | `_compute_allow_next_stage_user` | Không | create_uid, user_id, creator_id, creator_id.user_ids, stage_id | cc1_project_issue/models/project_issue.py:382 |
| `move_stage_by_approver_only` | `_compute_allow_next_stage_user` | Không | create_uid, user_id, creator_id, creator_id.user_ids, stage_id | cc1_project_issue/models/project_issue.py:382 |
| `is_error` | `_compute_error` | Không | user_id, team_id, team_id.member_ids, date_start, date_end, date_deadline, date_finished | cc1_project_issue/models/project_issue.py:324 |
| `text_error` | `_compute_error` | Không | user_id, team_id, team_id.member_ids, date_start, date_end, date_deadline, date_finished | cc1_project_issue/models/project_issue.py:324 |
| `is_done` | `_compute_issue_stage_state` | Có | stage_id, stage_id.state | cc1_project_issue/models/project_issue.py:306 |
| `is_readonly_basic_info` | `_compute_issue_stage_state` | Có | stage_id, stage_id.state | cc1_project_issue/models/project_issue.py:306 |
| `is_readonly_done_date` | `_compute_readonly_done_date` | Không | create_uid | cc1_project_issue/models/project_issue.py:312 |
| `level_tree` | `_compute_level_tree` | Không | parent_id | cc1_project_issue/models/project_issue.py:318 |
| `due_warning` | `_compute_due_warning` | Không | date_deadline, date_finished | cc1_project_issue/models/project_issue.py:296 |
| `remaining_duration` | `_compute_remaing_duration` | Không | date_deadline, date_finished | cc1_project_issue/models/project_issue.py:222 |
| `_domain_partner_as_internal_user` | `_get_domain_partner_as_internal_user` | Có | is_internal_project | cc1_project_issue/models/project_issue.py:211 |
| `is_late` | `_compute_issue_late` | Không | date_deadline | cc1_project_issue/models/project_issue.py:128 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_done_cancel_issue_solving_task` | stage_id | Please check all issue solving tasks which must be done, cancel! | xb_project_issue_stage_state/models/project_issue.py:8 |
| `_check_task_stage_id` | stage_id | Need to move task solving issue to Review, Completed or Cancel status; Need to move task solving issue to Completed or Cancel status | cc1_project/models/project_issue.py:47 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_show_issue_solving_task` | object | - | xb_project_issue.group_issue_solving_tasks | - | xb_project_issue |
| Next Stage | `open_next_stage` | object | - | - | - | xb_project_issue_next_stage |
| Transfer to task | `action_generate_multi_level_control_task` | object | task_id != False or can_transfer_to_task == False | - | - | cc1_project_issue |
| Next Stage | `issue_move_next_stage` | object | is_done == True or move_stage_by_approver_only == True or allow_next_stage_user == False | - | - | cc1_project_issue |
| Approve | `approve_to_next_stage` | object | move_stage_by_approver_only == False or allow_next_stage_user == False | - | - | cc1_project_issue |
| Refuse | `refuse_to_previous_stage` | object | move_stage_by_approver_only == False or allow_next_stage_user == False | - | - | cc1_project_issue |
| - | `open_tasks` | object | - | - | - | cc1_project_issue |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `set_next_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue_next_stage | Tùy chỉnh Xboss | models/project_issue.py:10 | Không | - | - | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:66 | Có | 0/0 | - | - | - | - | - | - |
| 3 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:465 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_compute_solving_issue`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:28 | Không | - | display_solving | - | - | - | - | - |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:147 | Không | - | display_solving | - | - | - | - | - |

### `_onchange_issue_project`
Decorator: `api.onchange('team_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:155 | Không | - | analytic_account_id | - | - | - | - | - |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:159 | Không | - | user_id | - | - | - | - | - |

### `_onchange_task_id`
Decorator: `api.onchange('task_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:181 | Không | - | user_id | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:35 | Không | - | user_id | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:105 | Không | - | - | - | - | - | - | - |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:138 | Không | - | - | - | - | - | - | **ghi đè không super**; ref cc1_project_issue.project_project_issue |

### `action_show_issue_solving_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:394 | Không | - | - | - | - | - | - | ref project.act_project_project_2_project_task_all |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:59 | Có | 0/2 | create | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:192 | Có | 3/0 | date_open, mail_create_nolog | tạo ? | - | - | - | gọi update_date_closed |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:164 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:84 | Có | 0/5 | company_id, stage_id | - | - | - | - | gọi stage_find |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:98 | Có | 0/4 | stage_id | - | - | - | - | ref cc1_project_issue.project_project_issue |

### `get_next_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue_next_stage | Tùy chỉnh Xboss | models/project_issue.py:15 | Không | - | - | - | - | - | - | gọi set_next_stage_id |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:533 | Có | 2/0 | - | - | - | - | - | - |

### `unlink`
Decorator: `api.multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:406 | Có | 1/0 | - | - | - | - | You can not delete records which have issue solving tasks - '%s'. Please delete or archive theme! | - |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:135 | Có | 1/0 | - | - | - | - | - | - |

### `update_date_closed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:229 | Không | - | - | - | - | - | - | - |
| 2 | xb_project_issue_stage_state | Tùy chỉnh Xboss | models/project_issue.py:15 | Có | 0/3 | date_closed | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:205 | Có | 2/0 | date_last_stage_update, date_open, kanban_state | - | - | - | - | gọi update_date_closed |
| 2 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:181 | Có | 0/2 | - | - | - | - | - | gọi _add_followers |

### `_add_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:186 | Không | - | - | - | - | 2 | - | - |

### `_checkRule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:49 | Không | - | - | - | - | - | - | - |

### `_check_done_cancel_issue_solving_task`
Decorator: `api.constrains('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue_stage_state | Tùy chỉnh Xboss | models/project_issue.py:8 | Không | - | - | - | - | - | Please check all issue solving tasks which must be done, cancel! | - |

### `_check_task_stage_id`
Decorator: `api.constrains('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:47 | Không | - | - | - | - | - | Need to move task solving issue to Review, Completed or Cancel status; Need to move task solving issue to Completed or Cancel status | - |

### `_compute_allow_next_stage_user`
Decorator: `api.depends('create_uid', 'user_id', 'creator_id', 'creator_id.user_ids', 'stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:382 | Không | - | allow_next_stage_user, allow_next_stage_user_ids, move_stage_by_approver_only | - | - | - | - | gọi _get_issue_approver |

### `_compute_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:21 | Không | - | attachment_ids, other_attachment_ids | - | - | - | - | - |

### `_compute_can_see_next_stage`
Decorator: `api.depends('user_id', 'solver_ids', 'create_uid', 'creator_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_issue.py:39 | Không | - | can_see_next_stage | - | - | - | - | - |

### `_compute_checklist_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:45 | Không | - | checklist_readonly | - | - | - | - | gọi checkRuleChecklist |

### `_compute_checklist_task_instances`
Decorator: `api.depends('task_checklists', 'task_checklists.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:64 | Không | - | checklist_task_instance_ids, has_checklist_task_instance_ids | - | - | - | - | - |

### `_compute_count_issue_solving_task`
Decorator: `api.depends('task_ids', 'task_ids.project_issue_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:100 | Không | - | count_issue_solving_task | - | - | - | - | - |

### `_compute_date_action_next`
Decorator: `api.depends('activity_ids', 'activity_ids.date_deadline')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:156 | Không | - | date_action_next | - | - | - | - | - |

### `_compute_day`
Decorator: `api.depends('create_date', 'date_closed', 'date_open')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:117 | Không | - | day_close, day_open, working_hours_close, working_hours_open | - | - | - | - | - |

### `_compute_due_warning`
Decorator: `api.depends('date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:296 | Không | - | due_warning | - | - | - | - | - |

### `_compute_error`
Decorator: `api.depends('user_id', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:324 | Không | - | is_error, text_error | - | - | - | - | - |

### `_compute_inactivity_days`
Decorator: `api.depends('create_date', 'date_action_last', 'date_last_stage_update')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:138 | Không | - | days_since_creation, inactivity_days | - | - | - | - | - |

### `_compute_issue_late`
Decorator: `api.depends('date_deadline')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:128 | Không | - | is_late | - | - | - | - | - |

### `_compute_issue_stage_state`
Decorator: `api.depends('stage_id', 'stage_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:306 | Không | - | is_done, is_readonly_basic_info | - | - | - | - | - |

### `_compute_level_tree`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:318 | Không | - | level_tree | - | - | - | - | - |

### `_compute_progress_checklist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:347 | Không | - | progress_checklist | - | - | - | - | - |

### `_compute_qty`
Decorator: `api.depends('checklist_task_instance_ids', 'checklist_task_instance_ids.complete')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:79 | Không | - | qty_done, qty_total | - | - | - | - | - |

### `_compute_readonly_done_date`
Decorator: `api.depends('create_uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:312 | Không | - | is_readonly_done_date | - | - | - | - | - |

### `_compute_remaing_duration`
Decorator: `api.depends('date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:222 | Không | - | remaining_duration | - | - | - | - | - |

### `_compute_task_checklist_progress_rate`
Decorator: `api.depends('checklist_task_instance_ids', 'checklist_task_instance_ids.complete')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:85 | Không | - | checklist_progress_rate | - | - | - | - | - |

### `_get_data_to_create_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:433 | Không | - | - | - | - | - | - | - |

### `_get_domain_partner_as_internal_user`
Decorator: `api.depends('is_internal_project')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:211 | Không | - | _domain_partner_as_internal_user | - | - | 1 | - | - |

### `_get_issue_approver`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:352 | Không | - | - | - | - | - | - | - |

### `_get_multi_level_control_task_receivers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:450 | Không | - | - | - | - | - | - | - |

### `_get_stage_id_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:16 | Không | - | - | - | - | - | - | ref cc1_project_issue.project_project_issue |

### `_message_get_suggested_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:315 | Có | 0/2 | - | - | - | - | - | nuốt lỗi |

### `_notify_by_email_get_headers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:379 | Có | 0/3 | - | - | - | - | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:273 | Có | 0/7 | - | - | - | - | - | ref project.group_project_user,xb_project_issue.project_issue_entry_act0 |

### `_onchange_issue_creator_approver`
Decorator: `api.onchange('creator_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:376 | Không | - | approver_id | - | - | - | - | gọi _get_issue_approver |

### `_onchange_issue_user_approver`
Decorator: `api.onchange('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:370 | Không | - | resolve_approver_id | - | - | - | - | gọi _get_issue_approver |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:164 | Không | - | email_from | - | - | - | - | - |

### `_onchange_project_id`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:168 | Không | - | email_from, partner_id, stage_id | - | - | - | - | gọi stage_find |

### `_search_due_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:242 | Không | - | - | - | - | - | - | - |

### `_search_issue_is_late`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:107 | Không | - | - | - | 1 | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:259 | Có | 2/0 | - | - | - | - | - | ref xb_project_issue.mt_issue_blocked,xb_project_issue.mt_issue_ready,xb_project_issue.mt_issue_new,xb_project_issue.mt_issue_new,xb_project_issue.mt_issue_stage |

### `_track_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:251 | Có | 1/2 | stage_id | - | - | - | - | - |

### `_update_issue_code_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:171 | Không | - | code | - | - | - | - | số CT project.issue; gọi write |

### `action_add_checklist`
Decorator: `api.multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:111 | Không | - | default_issue_id, default_name | - | - | - | - | - |

### `action_generate_multi_level_control_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:484 | Không | - | transferred_task_id | tạo ? | - | 1 | Receiver is missing, can not transfer issue to tasks | gọi _get_data_to_create_task,_get_multi_level_control_task_receivers,write |

### `action_show_checklist`
Decorator: `api.multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:90 | Không | - | - | - | - | - | - | - |

### `approve_to_next_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:539 | Không | - | - | - | - | - | You are not allow to approve this issue | gọi issue_move_next_stage,open_next_stage |

### `checkRuleChecklist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/_project_issue_checklist.py:56 | Không | - | - | - | - | - | - | gọi _checkRule |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:185 | Có | 2/0 | - | - | - | - | - | - |

### `email_split`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:330 | Không | - | - | - | - | - | - | - |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:218 | Có | 0/0 | - | - | - | - | - | - |

### `get_reverse_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:471 | Không | - | - | - | - | - | - | - |

### `issue_move_next_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:546 | Không | - | stage_id | - | - | - | - | gọi get_next_stage_id,open_next_stage,write |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:338 | Có | 4/4 | - | - | - | - | - | - |

### `message_post`
Decorator: `api.returns('mail.message', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:367 | Có | 1/2 | date_action_last | - | - | 1 | - | message_post |

### `message_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:358 | Có | 3/0 | - | - | - | - | - | gọi email_split |

### `open_next_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue_next_stage | Tùy chỉnh Xboss | models/project_issue.py:27 | Không | - | - | - | - | - | - | ref xb_project_issue_next_stage.issue_assign_to_next_stage_view; mở issue.next.stage; gọi get_next_stage_id |

### `open_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:508 | Không | - | active_id, active_ids, default_analytic_account_id, default_project_id, default_project_issue_id, search_default_project_id | - | - | - | - | - |

### `refuse_to_previous_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_issue.py:524 | Không | - | default_is_refuse, default_new_stage_id | - | - | - | - | gọi get_reverse_stage_id,open_next_stage |

### `stage_find`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_issue.py:235 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_project_project_2_project_issue_all | Issues | kanban,tree,form,calendar,graph,pivot,activity | - | {             'active_model': 'project.project',             'search_default_project_id': [active_id],             'default_project_id': active_id,         } | xb_project_issue |
| action_view_issues | Issues | kanban,tree,form,calendar,graph,activity | - | - | xb_project_issue |
| project_issue_entry_act0 | Issues | kanban,tree,calendar,form,pivot,graph,activity | - | {'search_default_my_issues': 1, 'create': False} | xb_project_issue |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_project_issue_track | All Issues | project.menu_main_pm | - | xb_project_issue |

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
| issue_project_manager_rule | Project/Issue: project manager: see all | [(1, '=', 1)] | ['project.group_project_manager'] | - | xb_project_issue |
| issue_user_rule | Project/Issue: employees: no need to follow or (following project or following issue) | ['\|',                                             ('project_id.privacy_visibility', '!=', 'followers'),                                             '\|',                                               | ['base.group_user'] | - | xb_project_issue |
| project_issue_comp_rule | Project Issue Multi Company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_project_issue |
| project_user_can_see_issue | Issue User Rule | ['\|','\|','\|','\|',('solver_ids','in',[user.id]),('user_id','=',user.id),('creator_id.user_ids', 'in', [user.id]),('message_partner_ids', 'in', [user.partner_id.id]),('project_id.members', 'in', [us | ['project.group_project_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_issue_user_handle | Issue User Handle Rule | ['\|', '\|', '\|', ('user_id','=',user.id), ('creator_id.user_ids', 'in', [user.id]), ('approver_id', '=', user.id), ('resolve_approver_id', '=', user.id)] | ['project.group_project_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'False'} | cc1_project_issue |
| issue_user_rule_unlink | Project/Issue: normal user can only remove self create issue | [('create_uid', '=', user.id)] | ['base.group_user'] | {'read': 'False', 'write': 'False', 'create': 'False', 'unlink': 'True'} | cc1_project_issue |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| project.issue | Project issue default sequence | ISSUE/%(y)s. | 4 | True | cc1_project_issue |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | xb_project_issue |
| `base.group_portal` | R--- | xb_project_issue |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_project_issue/models/project_issue.py:138 _read_group_stage_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_project_issue/models/project_issue.py:465 set_next_stage_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | cc1_project_issue/models/project_issue.py:107 _search_issue_is_late | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | cc1_project_issue/models/project_issue.py:98 default_get | Tham chiếu cứng: cc1_project_issue.project_project_issue |
| env_ref | Trung bình | cc1_project_issue/models/project_issue.py:138 _read_group_stage_ids | Tham chiếu cứng: cc1_project_issue.project_project_issue |
| env_ref | Trung bình | xb_project_issue/models/project_issue.py:259 _track_subtype | Tham chiếu cứng: xb_project_issue.mt_issue_blocked, xb_project_issue.mt_issue_ready, xb_project_issue.mt_issue_new, xb_project_issue.mt_issue_new, xb_project_issue.mt_issue_stage |
| env_ref | Trung bình | xb_project_issue/models/project_issue.py:273 _notify_get_recipients_groups | Tham chiếu cứng: project.group_project_user, xb_project_issue.project_issue_entry_act0 |
| silent_except | Trung bình | xb_project_issue/models/project_issue.py:315 _message_get_suggested_recipients | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_project_issue/models/project_issue.py:367 message_post | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_project_issue/models/project_issue.py:394 action_show_issue_solving_task | Tham chiếu cứng: project.act_project_project_2_project_task_all |
| env_ref | Trung bình | xb_project_issue_next_stage/models/project_issue.py:27 open_next_stage | Tham chiếu cứng: xb_project_issue_next_stage.issue_assign_to_next_stage_view |
| env_ref | Trung bình | cc1_project_issue/models/project_issue.py:16 _get_stage_id_domain | Tham chiếu cứng: cc1_project_issue.project_project_issue |
| sudo | Trung bình | cc1_project_issue/models/project_issue.py:186 _add_followers | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_project_issue/models/project_issue.py:211 _get_domain_partner_as_internal_user | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_project_issue/models/project_issue.py:484 action_generate_multi_level_control_task | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | cc1_project_issue/views/project_issue_views.xml project_issue_inherit_view_form | Nút Approve (approve_to_next_stage) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:34 | Trường email_cc không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:40 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:41 | Trường date_last_stage_update không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:43 | Trường channel không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:56 | Trường duration không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:61 | Trường task_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:79 | Trường date_action_last không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/project_issue.py:80 | Trường date_action_next không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:34 | Trường has_checklist_task_instance_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:36 | Trường checklist_task_instance_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:38 | Trường checklist_progress_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:40 | Trường checklist_readonly không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:42 | Trường qty_done không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/_project_issue_checklist.py:43 | Trường qty_total không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:20 | Trường date_start không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:21 | Trường date_end không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:24 | Trường rel_stage_closed không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:45 | Trường parent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:46 | Trường progress_checklist không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:48 | Trường allow_next_stage_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:60 | Trường is_error không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:62 | Trường text_error không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:69 | Trường is_readonly_done_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:71 | Trường parent_path không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:72 | Trường level_tree không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:73 | Trường due_warning không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:75 | Trường remaining_duration không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:79 | Trường is_internal_project không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:81 | Trường transferred_task_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:84 | Trường supporter_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/project_issue.py:92 | Trường is_late không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_show_issue_solving_task

- Điểm vào: action_show_issue_solving_task (hàm action_show_issue_solving_task)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_issue (models/project_issue.py:394), Tùy chỉnh Xboss, không gọi super
  2. cc1_project (models/project_issue.py:59), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm approve_to_next_stage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_project_issue (models/project_issue.py:539), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You are not allow to approve this issue
- Hàm phụ được gọi: issue_move_next_stage; open_next_stage
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Transfer to task

- Điểm vào: Transfer to task (hàm action_generate_multi_level_control_task)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_project_issue (models/project_issue.py:484), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Receiver is missing, can not transfer issue to tasks
- Hàm phụ được gọi: _get_data_to_create_task; _get_multi_level_control_task_receivers; write
- Chạy quyền hệ thống (sudo) ở: cc1_project_issue:484
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Refuse

- Điểm vào: Refuse (hàm refuse_to_previous_stage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_project_issue (models/project_issue.py:524), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: get_reverse_stage_id; open_next_stage
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### open_tasks

- Điểm vào: open_tasks (hàm open_tasks)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_project_issue (models/project_issue.py:508), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Next Stage

- Điểm vào: Next Stage (hàm open_next_stage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_issue_next_stage (models/project_issue.py:27), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: get_next_stage_id
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Next Stage

- Điểm vào: Next Stage (hàm issue_move_next_stage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_project_issue (models/project_issue.py:546), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: get_next_stage_id; open_next_stage; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_issue (models/project_issue.py:192), Tùy chỉnh Xboss, gọi super
  2. cc1_project_issue (models/project_issue.py:164), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: update_date_closed
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
