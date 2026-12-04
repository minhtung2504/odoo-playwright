# Hồ sơ kỹ thuật: `project.task`

Mô tả: Task  
Loại: model  
Kế thừa: `portal.mixin`, `mail.thread.cc`, `mail.activity.mixin`, `rating.mixin`, `mail.tracking.duration.mixin`  
Thuộc tính: _description=Task, _order=priority desc, sequence, date_deadline asc, id desc, _parent_store=True

## Số liệu

- Trường: 286 (Xboss 204, chuẩn bị sửa 7)
- Hàm: 325 (ghi đè hàm chuẩn 15, ghi đè không gọi super 4)
- Nút: 92 (Xboss 80); báo cáo 5; cron 1; record rule 13
- Phát hiện: {'Cao': 8, 'Trung bình': 33, 'Thấp': 50, 'Thông tin': 28}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| project | Chuẩn Odoo | define | models/project_task.py:66 |
| project | Chuẩn Odoo | extend | populate/project.py:57 |
| concept_recurring_task_gen | Tùy chỉnh Xboss | extend | models/project_task.py:8 |
| hr_timesheet | Chuẩn Odoo | extend | models/project_task.py:24 |
| odoo_project_phases | Tùy chỉnh Xboss | extend | models/task.py:6 |
| project_department | Tùy chỉnh Xboss | extend | models/project.py:6 |
| project_risk_management | Tùy chỉnh Xboss | extend | models/project_project.py:35 |
| xb_project | Tùy chỉnh Xboss | extend | models/project.py:50 |
| xb_project_issue | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| xb_task_checklist | Tùy chỉnh Xboss | extend | models/project_task.py:4 |
| bryntum_gantt | Tùy chỉnh Xboss | extend | models/project_task.py:52 |
| bryntum_gantt | Tùy chỉnh Xboss | extend | models/project_task.py:18 |
| bryntum_gantt | Tùy chỉnh Xboss | extend | models/project_task.py:38 |
| xb_hr_project | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| xb_hr_timesheet_timer | Tùy chỉnh Xboss | extend | models/project_task.py:8 |
| xb_project_task_assign | Tùy chỉnh Xboss | extend | models/project_task.py:4 |
| xb_project_task_team | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| asset_mro_maintenance_management | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| machine_repair_management | Tùy chỉnh Xboss | extend | models/ticket_task.py:7 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/note.py:7 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/project.py:37 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/task.py:84 |
| xb_project_stage_state | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| construction_contracting_change_order | Tùy chỉnh Xboss | extend | models/project_task.py:7 |
| construction_contracting_repair | Tùy chỉnh Xboss | extend | models/project.py:5 |
| construction_maintenance_equipment | Tùy chỉnh Xboss | extend | models/project.py:38 |
| construction_waste_management | Tùy chỉnh Xboss | extend | models/project.py:5 |
| import_bridge_adv_axis | Tùy chỉnh Xboss | extend | models/product.py:41 |
| job_costing_contracting_document | Tùy chỉnh Xboss | extend | models/project.py:6 |
| job_costing_work_package | Tùy chỉnh Xboss | extend | models/project.py:19 |
| job_drawing_construction_contracting | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| job_drawing_image_contracting | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| job_equipments_maintenance_request | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| job_inspection | Tùy chỉnh Xboss | extend | models/job_order.py:6 |
| job_order_card_instruction | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| job_order_material_consumption | Tùy chỉnh Xboss | extend | models/project_task.py:8 |
| job_order_subcontracting | Tùy chỉnh Xboss | extend | models/project_task.py:12 |
| job_work_order_expense | Tùy chỉnh Xboss | extend | models/task.py:8 |
| job_workorder_website_request | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| project_meeting_minutes | Tùy chỉnh Xboss | extend | models/task.py:6 |
| transmittals_communication_document | Tùy chỉnh Xboss | extend | models/project.py:33 |
| cc1_project | Tùy chỉnh Xboss | extend | models/project_task.py:48 |
| sale_project | Chuẩn Odoo | extend | models/project.py:872 |
| cc1_document | Tùy chỉnh Xboss | extend | models/project_task.py:4 |
| cc1_project_issue | Tùy chỉnh Xboss | extend | models/project_task.py:4 |
| cc1_project_operation | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| cc1_project_task_report | Tùy chỉnh Xboss | extend | models/project_task.py:13 |
| cc1_project_task_template | Tùy chỉnh Xboss | extend | models/project_task.py:3 |
| job_order_subcontracting_extend | Tùy chỉnh Xboss | extend | models/project_task.py:56 |
| sale_timesheet | Chuẩn Odoo | extend | models/project.py:541 |
| cc1_mpp_project_import | Tùy chỉnh Xboss | extend | models/project_extension.py:146 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/ticket_task.py:5 |
| hotfix_bryntum_gantt_2 | Tùy chỉnh Xboss | extend | models/project_task.py:4 |
| hrr4_documentary | Tùy chỉnh Xboss | extend | models/project_task.py:39 |
| odoo_project_team | Tùy chỉnh Xboss | extend | models/project.py:47 |
| project_request_for_information | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| subcontractor_job_orders_sheet_link | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| job_issue_capture_photo | Tùy chỉnh Xboss | extend | models/project_task.py:6 |
| subcontractor_cost_lines | Tùy chỉnh Xboss | extend | models/project_task.py:5 |
| job_order_contract_lines | Tùy chỉnh Xboss | extend | models/project_task.py:7 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/project_task.py:119 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/project_task.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Chuẩn bị ghi đè | - | - | True | - | - | project:126 | xb_project |
| Title | `name` | Char | Chuẩn Odoo | True | - | - | - | - | project:127 | - |
| Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | project:128 | - |
| Priority | `priority` | Selection | Chuẩn Odoo | - | - | 0 | - | `0` = Low; `1` = High | project:129 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | project:133 | - |
| Stage | `stage_id` | Many2one | Chuẩn Odoo | - | False | _get_default_stage_id | compute `_compute_stage_id` (lưu) | project.task.type | project:134 | - |
| Tags | `tag_ids` | Many2many | Chuẩn bị ghi đè | - | - | - | - | project.tags | project:138 | xb_project |
| State | `state` | Selection | Chuẩn Odoo | True | False | 01_in_progress | compute `_compute_state` (lưu) | `[('01_in_progress', 'In Progress'), ('02_changes_requested', 'Changes Requested'), ('03_approved', 'Approved'), *CLOSED_STATES.items(), ('04_waiting_normal', 'Waiting')]` | project:140 | - |
| Ending Date | `date_end` | Datetime | Chuẩn bị ghi đè | - | - | - | - | - | project:150 | cc1_project, hrr4_documentary |
| Assigning Date | `date_assign` | Datetime | Chuẩn Odoo | - | True | - | - | - | project:151 | - |
| Deadline | `date_deadline` | Datetime | Chuẩn bị ghi đè | False | - | - | compute `_compute_date_deadline` (lưu) | - | project:153 | xb_project, cc1_project |
| Last Stage Update | `date_last_stage_update` | Datetime | Chuẩn Odoo | - | True | - | - | - | project:155 | - |
| Project | `project_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.project | project:162 | hr_timesheet |
| - | `display_in_project` | Boolean | Chuẩn Odoo | - | True | True | - | - | project:163 | - |
| Properties | `task_properties` | Properties | Chuẩn Odoo | - | - | - | - | - | project:164 | - |
| Allocated Time | `allocated_hours` | Float | Chuẩn Odoo | - | - | - | - | - | project:165 | - |
| Sub-tasks Allocated Time | `subtask_allocated_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_subtask_allocated_hours` | - | project:166 | - |
| Responsible Person | `user_ids` | Many2many | Chuẩn bị ghi đè | - | - | _default_user_ids | - | res.users | project:169 | hrr4_documentary |
| - | `portal_user_names` | Char | Chuẩn Odoo | - | - | - | compute `_compute_portal_user_names` | - | project:172 | - |
| Personal Stages | `personal_stage_type_ids` | Many2many | Chuẩn Odoo | - | - | - | - | project.task.type | project:175 | - |
| Personal Stage State | `personal_stage_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_personal_stage_id` | project.task.stage.personal | project:179 | - |
| Personal Stage | `personal_stage_type_id` | Many2one | Chuẩn Odoo | - | - | _default_personal_stage_type_id | compute `_compute_personal_stage_type_id` | project.task.type | project:184 | - |
| Customer | `partner_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_id` (lưu) | res.partner | project:188 | - |
| - | `email_cc` | Char | Chuẩn Odoo | - | - | - | - | - | project:191 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | False | _default_company_id | compute `_compute_company_id` (lưu) | res.company | project:192 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | project:193 | - |
| Project Rating Status | `rating_active` | Boolean | Chuẩn Odoo | - | - | - | related `project_id.rating_active` | - | project:194 | - |
| Main Attachments | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_compute_attachment_ids` | ir.attachment | project:195 | - |
| Cover Image | `displayed_image_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.attachment | project:198 | - |
| Parent Task | `parent_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | project.task | project:200 | concept_recurring_task_gen |
| Sub-tasks | `child_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.task | project:201 | - |
| Sub-task Count | `subtask_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_subtask_count` | - | project:202 | - |
| Closed Sub-tasks Count | `closed_subtask_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_subtask_count` | - | project:203 | - |
| Project Visibility | `project_privacy_visibility` | Selection | Chuẩn Odoo | - | - | - | related `project_id.privacy_visibility` | - | project:204 | - |
| Working Hours to Assign | `working_hours_open` | Float | Chuẩn Odoo | - | - | - | compute `_compute_elapsed` (lưu) | - | project:206 | - |
| Working Hours to Close | `working_hours_close` | Float | Chuẩn Odoo | - | - | - | compute `_compute_elapsed` (lưu) | - | project:207 | - |
| Working Days to Assign | `working_days_open` | Float | Chuẩn Odoo | - | - | - | compute `_compute_elapsed` (lưu) | - | project:208 | - |
| Working Days to Close | `working_days_close` | Float | Chuẩn Odoo | - | - | - | compute `_compute_elapsed` (lưu) | - | project:209 | - |
| - | `website_message_ids` | One2many | Chuẩn Odoo | - | - | - | - | - | project:211 | - |
| - | `allow_milestones` | Boolean | Chuẩn Odoo | - | - | - | related `project_id.allow_milestones` | - | project:212 | - |
| Milestone | `milestone_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_milestone_id` (lưu) | project.milestone | project:213 | - |
| - | `has_late_and_unreached_milestone` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_late_and_unreached_milestone` | - | project:224 | - |
| - | `allow_task_dependencies` | Boolean | Chuẩn Odoo | - | - | - | related `project_id.allow_task_dependencies` | - | project:229 | - |
| Blocked By | `depend_on_ids` | Many2many | Chuẩn Odoo | - | - | - | - | project.task | project:231 | - |
| Block | `dependent_ids` | Many2many | Chuẩn Odoo | - | - | - | - | project.task | project:234 | - |
| Dependent Tasks | `dependent_tasks_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_dependent_tasks_count` | - | project:237 | - |
| - | `display_parent_task_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_parent_task_button` | - | project:240 | - |
| Recurrent | `recurring_task` | Boolean | Chuẩn Odoo | - | - | - | - | - | project:243 | - |
| Tasks in Recurrence | `recurring_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_recurring_count` | - | project:244 | - |
| - | `recurrence_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.task.recurrence | project:245 | - |
| Repeat Every | `repeat_interval` | Integer | Chuẩn Odoo | - | False | 1 | compute `_compute_repeat` | - | project:246 | - |
| - | `repeat_unit` | Selection | Chuẩn Odoo | - | False | week | compute `_compute_repeat` | `day` = Days; `week` = Weeks; `month` = Months; `year` = Years | project:247 | - |
| Until | `repeat_type` | Selection | Chuẩn Odoo | - | False | forever | compute `_compute_repeat` | `forever` = Forever; `until` = Until | project:253 | - |
| End Date | `repeat_until` | Date | Chuẩn Odoo | - | False | - | compute `_compute_repeat` | - | project:257 | - |
| - | `analytic_account_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_analytic_account_id` (lưu) | account.analytic.account | project:260 | xb_project |
| Recurrent | `is_recurrent` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | concept_recurring_task_gen:12 | - |
| Start Date | `recurrence_start_date` | Date | Tùy chỉnh Xboss | - | - | fields.Date.context_today | - | - | concept_recurring_task_gen:13 | - |
| Repeat Every | `recurrence_interval` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | concept_recurring_task_gen:14 | - |
| Unit | `recurrence_unit` | Selection | Tùy chỉnh Xboss | True | - | weeks | - | `days` = Days; `weeks` = Weeks; `months` = Months; `years` = Years | concept_recurring_task_gen:15 | - |
| Sun | `recurs_on_sun` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:19 | - |
| Mon | `recurs_on_mon` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:20 | - |
| Tue | `recurs_on_tue` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:21 | - |
| Wed | `recurs_on_wed` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:22 | - |
| Thu | `recurs_on_thu` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:23 | - |
| Fri | `recurs_on_fri` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:24 | - |
| Sat | `recurs_on_sat` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:25 | - |
| Until | `recurrence_end_type` | Selection | Tùy chỉnh Xboss | - | - | forever | - | `forever` = Forever; `until` = Until | concept_recurring_task_gen:26 | - |
| End Date | `recurrence_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | concept_recurring_task_gen:30 | - |
| Last Recurrence | `last_recurrence_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | concept_recurring_task_gen:31 | - |
| Upcoming Dates | `recurrence_preview` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_recurrence_preview` | - | concept_recurring_task_gen:32 | - |
| Active Analytic Account | `analytic_account_active` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_analytic_account_active` | - | hr_timesheet:29 | - |
| Allow timesheets | `allow_timesheets` | Boolean | Chuẩn Odoo | - | True | - | compute `_compute_allow_timesheets` | - | hr_timesheet:30 | - |
| Remaining Hours | `remaining_hours` | Float | Chuẩn Odoo | - | True | - | compute `_compute_remaining_hours` (lưu) | - | hr_timesheet:35 | - |
| - | `remaining_hours_percentage` | Float | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours_percentage` | - | hr_timesheet:36 | - |
| Hours Spent | `effective_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_effective_hours` (lưu) | - | hr_timesheet:37 | - |
| Total Hours | `total_hours_spent` | Float | Chuẩn Odoo | - | - | - | compute `_compute_total_hours_spent` (lưu) | - | hr_timesheet:38 | - |
| Progress | `progress` | Float | Chuẩn Odoo | - | - | - | compute `_compute_progress_hours` (lưu) | - | hr_timesheet:39 | - |
| - | `overtime` | Float | Chuẩn Odoo | - | - | - | compute `_compute_progress_hours` (lưu) | - | hr_timesheet:40 | - |
| Hours Spent on Sub-Tasks | `subtask_effective_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_subtask_effective_hours` (lưu) | - | hr_timesheet:41 | - |
| Timesheets | `timesheet_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | hr_timesheet:42 | - |
| - | `encode_uom_in_days` | Boolean | Chuẩn Odoo | - | - | lambda self: self._uom_in_days() | compute `_compute_encode_uom_in_days` | - | hr_timesheet:43 | - |
| Project Phase | `project_phase_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.phase | odoo_project_phases:9 | - |
| Project Department | `project_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `project_id.department_id` | - | project_department:9 | - |
| Task | `task_count_risk` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_task_count` | - | project_risk_management:38 | - |
| Task Risk Line | `risk_task_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.risk.line | project_risk_management:45 | - |
| Task Incident? | `is_task_incident` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | project_risk_management:51 | - |
| Risk Line | `risk_task_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task.risk.line | project_risk_management:56 | - |
| Incident Photo | `image` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | project_risk_management:60 | - |
| Original Task | `risk_parent_task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | project_risk_management:63 | - |
| Assigned By | `creator_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda o: o.env.user.partner_id | - | res.partner | xb_project:53 | cc1_project, hrr4_documentary |
| - | `members` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_members` | res.users | xb_project:54 | - |
| - | `user_ids_domain` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_ids_domain` | - | xb_project:56 | - |
| Actual Finished Date | `date_finished` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_project:58 | hrr4_documentary |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_project:59 | - |
| Collaborator | `supporter_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_project:60 | hrr4_documentary |
| Privacy | `privacy_visibility` | Selection | Tùy chỉnh Xboss | - | - | - | related `project_id.privacy_visibility` | - | xb_project:62 | - |
| Project Issue | `project_issue_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.issue | xb_project_issue:8 | - |
| Allow Issues | `use_issues` | Boolean | Tùy chỉnh Xboss | - | - | - | related `project_id.use_issues` | - | xb_project_issue:10 | - |
| Count Issues | `count_project_issues` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_project_issues` | - | xb_project_issue:12 | - |
| - | `checklist_progress` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_checklist_progress` (lưu) | - | xb_task_checklist:7 | - |
| Checklists | `checklist_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | checklist.checklist | xb_task_checklist:8 | - |
| Task Checklist Items | `checklist_task_item_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | task.checklist.item | xb_task_checklist:13 | - |
| Duration (days) | `duration` | Integer | Tùy chỉnh Xboss | - | - | -1 | - | - | bryntum_gantt:55 | - |
| Duration Unit | `duration_unit` | Char | Tùy chỉnh Xboss | - | - | d | - | - | bryntum_gantt:56 | - |
| Done % | `percent_done` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | bryntum_gantt:58 | - |
| Parent Index | `parent_index` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | bryntum_gantt:59 | - |
| Assigned resources | `assigned_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | bryntum_gantt:61 | - |
| Assignments | `assigned_resources` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.assignment | bryntum_gantt:62 | - |
| Baselines | `baselines` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.baseline | bryntum_gantt:65 | - |
| Segments | `segments` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.segment | bryntum_gantt:69 | - |
| Effort (hours) | `effort` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | bryntum_gantt:73 | - |
| Budget (Billion) | `budget` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | bryntum_gantt:74 | - |
| Gantt Calendar Ids | `gantt_calendar_flex` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_gantt_calendar_flex` (lưu) | - | bryntum_gantt:76 | - |
| Linked | `linked_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.linked | bryntum_gantt:77 | - |
| Scheduling Mode | `scheduling_mode` | Selection | Tùy chỉnh Xboss | - | - | - | - | `Normal` = Normal; `FixedDuration` = Fixed Duration; `FixedEffort` = Fixed Effort; `FixedUnits` = Fixed Units | bryntum_gantt:80 | - |
| Constraint Type | `constraint_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `muststarton` = Must start on; `mustfinishon` = Must finish on; `startnoearlierthan` = Start no earlier than; `startnolaterthan` = Start no later than; `finishnoearlierthan` = Finish no earlier than;  | bryntum_gantt:86 | - |
| Constraint Date | `constraint_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:96 | - |
| Effort Driven | `effort_driven` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | bryntum_gantt:97 | - |
| Manually Scheduled | `manually_scheduled` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | bryntum_gantt:98 | - |
| Rollup | `bryntum_rollup` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | bryntum_gantt:99 | - |
| WBS Value | `wbs_value` | Char | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:100 | - |
| - | `is_nearly_dateline` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_over_date` | - | bryntum_gantt:101 | - |
| - | `is_over_dateline` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_over_date` | - | bryntum_gantt:102 | - |
| - | `is_slipped_vs_baseline` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_slipped_vs_baseline` (lưu) | - | bryntum_gantt:103 | - |
| KPI Type | `kpi_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `Deadline` = Deadline; `Quantity` = Quantity; `Other` = Other | bryntum_gantt:104 | - |
| KPI Description | `kpi_description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:109 | - |
| Result Description | `result_description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:110 | - |
| Miscellaneous | `miscellaneous` | Selection | Tùy chỉnh Xboss | - | - | NotStartedYet | - | `NotStartedYet` = Not Started Yet; `InProgress` = In Progress; `Completed` = Completed; `Early` = Early; `OnTime` = On Time; `Late` = Late | bryntum_gantt:111 | - |
| Owner | `owner` | Char | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:119 | - |
| Participant | `participant` | Char | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:120 | - |
| Project Closed | `project_closed` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | bryntum_gantt:121 | - |
| Is Project? | `is_project` | Boolean | Tùy chỉnh Xboss | - | True | False | - | - | bryntum_gantt:122 | odoo_job_costing_management |
| Start date | `planned_date_begin` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:21 | - |
| - | `planned_date_begin_formatted` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_planned_date_begin` | - | bryntum_gantt:22 | - |
| End date | `planned_date_end` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | bryntum_gantt:23 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `project_id.department_id` | - | xb_hr_project:9 | - |
| Assigned Employees | `assign_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_assign_employee_ids` | hr.employee | xb_hr_project:10 | - |
| Associated Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_ids` | hr.employee | xb_hr_project:13 | - |
| Involving Employees | `involving_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_involving_employee_ids` | hr.employee | xb_hr_project:16 | - |
| Associated Departments | `associated_department_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_involving_department` | hr.department | xb_hr_project:23 | - |
| Timesheet Log In Progress | `timesheet_wip` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_timesheet_wip` | - | xb_hr_timesheet_timer:12 | - |
| Start moment | `start_moment` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_start_moment` | - | xb_hr_timesheet_timer:16 | - |
| Is login user doing | `is_login_user_doing` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_login_user_is_doing` | - | xb_hr_timesheet_timer:17 | - |
| Team | `team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task.team | xb_project_task_team:8 | - |
| Maintenance Request | `maintenance_request_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | maintenance.request | asset_mro_maintenance_management:8 | job_equipments_maintenance_request |
| Machine Repair Ticket | `machine_ticket_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | machine.repair.support | machine_repair_management:16 | - |
| Type | `task_type` | Selection | Tùy chỉnh Xboss | - | True | - | - | `diagnosys` = Diagnosys; `work_order` = Work Order | machine_repair_management:22 | - |
| Repair Estimation Lines | `repair_estimation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | repair.estimation.lines | machine_repair_management:30 | - |
| Construction Project | `custom_note_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | odoo_job_costing_management:18 | - |
| Task / Job Order | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:22 | - |
| Is Job Order? | `is_task` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:26 | - |
| - | `job_cost_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_jobcost_count` | - | odoo_job_costing_management:47 | - |
| - | `job_cost_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.costing | odoo_job_costing_management:51 | - |
| Stock Pickings | `picking_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition | odoo_job_costing_management:104 | - |
| - | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_stock_picking_moves` (lưu) | material.purchase.requisition.line | odoo_job_costing_management:109 | - |
| Material Plannings | `material_plan_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.plan | odoo_job_costing_management:114 | - |
| Consumed Materials | `consumed_material_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | consumed.material | odoo_job_costing_management:119 | - |
| # of Stock Moves | `stock_moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `total_stock_moves_count` (lưu) | - | odoo_job_costing_management:124 | - |
| Project Parent Task | `parent_task_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.task | odoo_job_costing_management:129 | - |
| Child Tasks | `child_task_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:134 | - |
| Notes Id | `notes_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:139 | - |
| Notes | `notes_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_notes_count` | - | odoo_job_costing_management:145 | - |
| Job Number | `job_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:149 | - |
| Finished Status | `finished_status` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_finished_status` (lưu) | `common.FINISHED_STATUS` | xb_project_stage_state:8 | - |
| Is Closed | `is_closed` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_closed` (lưu) | - | xb_project_stage_state:9 | - |
| Maintenance Request | `custom_maintenance_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | construction_maintenance_equipment:41 | - |
| Maintenance Request Count | `maintenance_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_maintenance_request_count` | - | construction_maintenance_equipment:54 | job_equipments_maintenance_request |
| - | `maintenance_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | construction_maintenance_equipment:58 | - |
| Waste Management | `waste_management_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.waste.management | construction_waste_management:8 | - |
| Partner Name | `partner_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:44 | - |
| Color | `extra_color` | Char | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:45 | - |
| Boolean | `extra_bool` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:46 | - |
| Amount | `extra_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:47 | - |
| Notes | `extra_notes` | Char | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:48 | - |
| Number of documents attached | `doc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `compute_attached_document` | - | job_costing_contracting_document:9 | - |
| Google Drawing Link | `google_drawing_link_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | google.drawing.link | job_drawing_construction_contracting:9 | - |
| Contracting Drawing | `contracting_drawing_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | contracting.drawing | job_drawing_image_contracting:9 | - |
| Maintenance Equipment | `maintenance_equipment_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | maintenance.equipment | job_equipments_maintenance_request:9 | - |
| Maintenance Equipments | `custom_maintenance_equipment_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | maintenance.equipment | job_equipments_maintenance_request:15 | - |
| Maintenance Equipment Count | `maintenance_equipment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_maintenance_equipment_count` | - | job_equipments_maintenance_request:22 | - |
| Custom Maintenance Request | `custom_maintenance_request_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | maintenance.request | job_equipments_maintenance_request:33 | - |
| - | `job_insp_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.order.inspection | job_inspection:9 | - |
| Instructions | `instruction_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.instruction | job_order_card_instruction:9 | - |
| Move Ids | `stock_move_id` | One2many | Tùy chỉnh Xboss | - | True | - | - | stock.move | job_order_material_consumption:12 | - |
| Material Plan | `purchaseorder_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | custom.contract.po.line | job_order_subcontracting:15 | - |
| Subcontractor Joborder | `subcontractor_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | job_order_subcontracting:20 | - |
| Subcontractor | `custom_contractor_partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | job_order_subcontracting:24 | - |
| Subcontractor Job order | `is_subcontractor_joborder` | Boolean | Tùy chỉnh Xboss | - | True | False | - | - | job_order_subcontracting:29 | - |
| Website Customer | `job_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | job_workorder_website_request:8 | - |
| Website Customer Name | `job_partner_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | job_workorder_website_request:12 | - |
| Website Customer Email | `job_partner_email` | Char | Tùy chỉnh Xboss | - | - | - | - | - | job_workorder_website_request:15 | - |
| Website Customer Phone | `job_partner_phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | job_workorder_website_request:18 | - |
| Job Order Category | `job_category` | Selection | Tùy chỉnh Xboss | - | - | - | - | `new_request` = New Request; `maintenance` = Maintenance; `repair` = Repair; `technical` = Technical; `other` = Other | job_workorder_website_request:21 | - |
| - | `meeting_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_meeting` | - | project_meeting_minutes:17 | - |
| Transmittal Documents | `transmittion_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | transmittal.document | transmittals_communication_document:36 | - |
| Transmittal Document Count | `transmittal_document_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_transmittal_documents` | - | transmittals_communication_document:41 | - |
| Starting Date | `date_start` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:53 | - |
| is_closed_stage | `rel_stage_closed` | Boolean | Tùy chỉnh Xboss | - | - | - | related `stage_id.is_closed` | - | cc1_project:55 | - |
| Report To | `report_to_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_project:60 | - |
| Progress Checklist | `progress_checklist` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress_checklist` | - | cc1_project:63 | - |
| Task Type | `project_type` | Selection | Tùy chỉnh Xboss | - | - | project_task | - | `other_task` = Other Task; `project_task` = Project Task | cc1_project:65 | - |
| Allow Next Stage User | `allow_next_stage_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_next_stage_user_ids` (lưu) | res.users | cc1_project:69 | - |
| Allow Next Stage User | `allow_next_stage_user` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_next_stage_user` | - | cc1_project:76 | - |
| State Readonly | `is_state_readonly` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_state_readonly` | - | cc1_project:78 | - |
| Readonly Done Date | `is_readonly_done_date` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_readonly_done_date` | - | cc1_project:80 | - |
| Sub-task Done Count | `subtask_done_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_subtask_done_count` | - | cc1_project:82 | - |
| Issues | `issue_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.issue | cc1_project:84 | - |
| Done Issues | `count_done_issues` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_count_project_issues` | - | cc1_project:85 | - |
| Display issue | `display_issue` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_issue` | - | cc1_project:87 | - |
| Is Error | `is_error` | Boolean | Tùy chỉnh Xboss | - | - | False | compute `_compute_error` | - | cc1_project:90 | - |
| Text Error | `text_error` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_error` | - | cc1_project:92 | - |
| - | `parent_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:95 | - |
| Level | `level_tree` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_level_tree` | - | cc1_project:96 | - |
| Due Warning | `due_warning` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_due_warning` | `soon_due` = Soon Due; `overdue` = OverDue | cc1_project:97 | - |
| Overdue | `is_late` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:99 | - |
| Remaning Duration | `remaining_duration` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_remaing_duration` | - | cc1_project:100 | - |
| Orther Attachments | `other_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attachment_ids` | ir.attachment | cc1_project:102 | - |
| - | `_domain_partner_as_internal_user` | Char | Tùy chỉnh Xboss | - | - | - | compute `_get_domain_partner_as_internal_user` (lưu) | - | cc1_project:104 | - |
| - | `is_internal_project` | Boolean | Tùy chỉnh Xboss | - | - | - | related `project_id.is_internal_project` | - | cc1_project:106 | - |
| WBS Number | `wbs_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:110 | - |
| WBS Sort Key | `wbs_sort_key` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_wbs_sort_key` (lưu) | - | cc1_project:111 | - |
| - | `mail_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `stage_id.mail_template_id` | mail.template | cc1_project:114 | - |
| Sales Order | `sale_order_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_id` (lưu) | sale.order | sale_project:886 | sale_timesheet |
| Sales Order Item | `sale_line_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_sale_line` (lưu) | sale.order.line | sale_project:887 | - |
| Project's sale order | `project_sale_order_id` | Many2one | Chuẩn Odoo | - | - | - | related `project_id.sale_order_id` | sale.order | sale_project:895 | - |
| To invoice | `task_to_invoice` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_task_to_invoice` | - | sale_project:896 | - |
| - | `allow_billable` | Boolean | Chuẩn Odoo | - | - | - | related `project_id.allow_billable` | - | sale_project:897 | - |
| Display Sales Order | `display_sale_order_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_sale_order_button` | - | sale_project:900 | - |
| Documentary | `office_documentary_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | office.documentary | cc1_document:7 | - |
| Documentary Code | `office_documentary_code` | Char | Tùy chỉnh Xboss | - | - | - | related `office_documentary_id.code` | - | cc1_document:8 | - |
| Need Attachment When Processing | `office_documentary_need_attachment` | Boolean | Tùy chỉnh Xboss | - | False | - | related `office_documentary_id.need_attachment` | - | cc1_document:9 | - |
| - | `is_manage_with_gantt` | Boolean | Tùy chỉnh Xboss | - | - | - | related `project_id.is_manage_with_gantt` | - | cc1_project_operation:8 | - |
| Successors | `successor_linked_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task.linked | cc1_project_operation:10 | - |
| Planned Duration (days) | `planned_duration_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_planned_duration_days` | - | cc1_project_operation:11 | - |
| Report Fields Config | `report_fields_config` | Json | Tùy chỉnh Xboss | - | - | _default_report_fields_config | - | - | cc1_project_task_report:16 | - |
| Is Report Task | `is_report_task` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_project_task_report:20 | - |
| Is Template Task | `is_template_task` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_project_task_template:6 | - |
| Duty | `duty_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job.duty | cc1_project_task_template:7 | - |
| Subcontracting Job Cost Sheet | `custom_subcontracting_job_costsheet_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | job_order_subcontracting_extend:59 | - |
| Subcontracting Job Cost Sheet Lines | `custom_subcontracting_job_costsheet_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | job_order_subcontracting_extend:64 | - |
| Task Deliverables | `custom_task_deliverable_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | task.deliverable.custom | job_order_subcontracting_extend:69 | - |
| Sale Order Analytic Account | `so_analytic_account_id` | Many2one | Chuẩn Odoo | - | - | - | related `sale_order_id.analytic_account_id` | - | sale_timesheet:554 | - |
| - | `pricing_type` | Selection | Chuẩn Odoo | - | - | - | related `project_id.pricing_type` | - | sale_timesheet:555 | - |
| Is Project map empty | `is_project_map_empty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_project_map_empty` | - | sale_timesheet:556 | - |
| - | `has_multi_sol` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_multi_sol` | - | sale_timesheet:557 | - |
| - | `timesheet_product_id` | Many2one | Chuẩn Odoo | - | - | - | related `project_id.timesheet_product_id` | - | sale_timesheet:558 | - |
| Remaining Hours on SO | `remaining_hours_so` | Float | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours_so` | - | sale_timesheet:559 | - |
| - | `remaining_hours_available` | Boolean | Chuẩn Odoo | - | - | - | related `sale_line_id.remaining_hours_available` | - | sale_timesheet:560 | - |
| - | `mpp_id` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | cc1_mpp_project_import:149 | - |
| Price / Rate (Company Currency) | `price_rate` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | construction_contracting_issue_tracking:8 | - |
| Product | `product_id_construction` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | construction_contracting_issue_tracking:15 | - |
| Construction Issue | `construction_ticket_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | construction.ticket | construction_contracting_issue_tracking:8 | - |
| Documentary Internal Code | `office_documentary_internal_code` | Char | Tùy chỉnh Xboss | - | - | - | related `office_documentary_id.internal_code` | - | hrr4_documentary:43 | - |
| Documentary Name | `office_documentary_name` | Char | Tùy chỉnh Xboss | - | - | - | related `office_documentary_id.name` | - | hrr4_documentary:44 | - |
| Department | `documentary_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_id` (lưu) | hr.department | hrr4_documentary:46 | - |
| Assignment Parent | `assignment_parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | hrr4_documentary:47 | - |
| Assignments | `assignment_child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | hrr4_documentary:48 | - |
| Project Team | `project_team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.team.custom | odoo_project_team:60 | - |
| Site Engineer / Supervisor | `project_engineer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:65 | - |
| Store Officers | `store_officer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:70 | - |
| Security Guards | `security_guard_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:76 | - |
| Team Members | `team_member_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:82 | - |
| Price / Rate (Company Currency) | `rfi_price_rate` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | project_request_for_information:8 | - |
| Product | `rfi_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | project_request_for_information:13 | - |
| Request for Information | `rfi_request_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | request.information | project_request_for_information:17 | - |
| Select Subcontractor Hours Spent for Job Cost Line | `custom_workhours_spent_source` | Selection | Tùy chỉnh Xboss | - | - | based_on_job_order | - | `based_on_job_order` = Based on Job Orders; `based_on_deliverable_lines` = Based on Deliverable Lines | subcontractor_job_orders_sheet_link:8 | - |
| Capture Photos | `capture_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | job_issue_capture_photo:9 | - |
| Subcontractor Job Number | `custom_subcontractor_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | subcontractor_cost_lines:8 | - |
| Sales Contract | `custom_sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | job_order_contract_lines:10 | xb_job_costing_management |
| Customer Contract Lines | `custom_contract_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | custom.contract.lines | job_order_contract_lines:15 | - |
| Is Job Order | `is_job_order` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_job_costing_management:123 | - |
| Subcontractor Contract | `subcontractor_contract_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_job_costing_management:124 | - |
| Subcontractor Contract | `subcontractor_contract_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_subcontractor_contract_id` (lưu) | purchase.order | xb_job_costing_management:125 | - |
| Job Cost Sheet | `job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | xb_job_costing_management:129 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | res.currency | xb_job_costing_management:131 | - |
| Contract Value | `contract_value` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:134 | - |
| Tax Amount | `tax_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:135 | - |
| Total Amount Including Tax | `total_amount_including_tax` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_amount_including_tax` (lưu) | - | xb_job_costing_management:136 | - |
| Blanket Orders | `blanket_order_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition | xb_job_costing_management:140 | - |
| Blanket Orders | `blanket_order_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_blanket_order_count` | - | xb_job_costing_management:141 | - |
| Material Requisitions | `material_requisition_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_material_requisition_count` | - | xb_job_costing_management:143 | - |
| Material Plan Opening Date | `material_plan_opening_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:148 | - |
| Task Deliverable | `task_deliverable_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_task_deliverable_count` | - | xb_job_deliverable:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `_domain_partner_as_internal_user` | compute | ['is_internal_project'] | cc1_project |
| `active` | field_default | True | xb_project |
| `active` | create_override | - | cc1_project_task_template |
| `allow_billable` | related | project_id.allow_billable | - |
| `allow_milestones` | related | project_id.allow_milestones | - |
| `allow_next_stage_user` | compute | ['uid', 'allow_next_stage_user_ids'] | cc1_project |
| `allow_next_stage_user_ids` | compute | ['create_uid', 'user_ids', 'creator_id', 'creator_id.user_ids'] | cc1_project |
| `allow_task_dependencies` | related | project_id.allow_task_dependencies | - |
| `allow_timesheets` | compute | ['project_id.allow_timesheets'] | hr_timesheet |
| `analytic_account_active` | compute | ['analytic_account_id.active', 'project_id.analytic_account_id.active', 'so_analytic_account_id.active'] | sale_timesheet |
| `analytic_account_id` | default_get | - | project |
| `analytic_account_id` | compute | ['project_id.analytic_account_id', 'project_id.analytic_account_id', 'project_id.apply_default_task_analytic_from_project'] | cc1_project |
| `assign_employee_ids` | compute | ['user_ids.employee_ids', 'company_id'] | xb_hr_project |
| `associated_department_ids` | compute | ['involving_employee_ids'] | xb_hr_project |
| `attachment_ids` | compute | - | cc1_project |
| `blanket_order_count` | compute | ['blanket_order_ids'] | xb_job_costing_management |
| `bryntum_rollup` | field_default | - | bryntum_gantt |
| `budget` | field_default | - | bryntum_gantt |
| `checklist_progress` | compute | ['checklist_task_item_ids.state', 'checklist_task_item_ids'] | xb_task_checklist |
| `closed_subtask_count` | compute | ['child_ids'] | project |
| `company_id` | field_default | _default_company_id | project |
| `company_id` | default_get | - | project |
| `company_id` | create_override | - | project |
| `company_id` | compute | ['project_id.company_id', 'parent_id.company_id'] | project |
| `constraint_date` | onchange | ['constraint_type'] | bryntum_gantt _onchange_constraint_type |
| `count_done_issues` | compute | - | cc1_project |
| `count_project_issues` | compute | - | cc1_project |
| `creator_id` | field_default | lambda o: o.env.user.partner_id | hrr4_documentary |
| `creator_id` | default_get | - | cc1_project |
| `currency_id` | related | company_id.currency_id | - |
| `custom_note_project_id` | onchange | ['task_id'] | odoo_job_costing_management onchange_task |
| `custom_subcontracting_job_costsheet_id` | onchange | ['project_id'] | xb_job_costing_management _onchange_project_id |
| `custom_subcontracting_job_costsheet_line_ids` | onchange | ['project_id'] | xb_job_costing_management _onchange_project_id |
| `custom_workhours_spent_source` | field_default | based_on_job_order | subcontractor_job_orders_sheet_link |
| `date_assign` | create_override | - | project |
| `date_deadline` | compute | ['date_end'] | cc1_project |
| `date_finished` | onchange | ['date_finished'] | xb_project_stage_state _onchange_checkdate_finished |
| `date_last_stage_update` | create_override | - | project |
| `department_id` | related | project_id.department_id | - |
| `dependent_tasks_count` | compute | ['dependent_ids'] | project |
| `display_in_project` | field_default | True | project |
| `display_in_project` | create_override | - | project |
| `display_issue` | compute | ['count_done_issues', 'count_done_issues'] | cc1_project |
| `display_name` | compute | ['hr_timesheet_display_remaining_hours'] | hr_timesheet |
| `display_parent_task_button` | compute | - | project |
| `display_sale_order_button` | compute | ['sale_order_id'] | sale_project |
| `doc_count` | compute | - | job_costing_contracting_document |
| `documentary_department_id` | compute | ['user_ids'] | hrr4_documentary |
| `due_warning` | compute | ['date_deadline', 'date_finished'] | cc1_project |
| `duration` | field_default | -1 | bryntum_gantt |
| `duration_unit` | field_default | d | bryntum_gantt |
| `effective_hours` | compute | ['timesheet_ids.unit_amount'] | hr_timesheet |
| `effort` | field_default | - | bryntum_gantt |
| `effort_driven` | field_default | - | bryntum_gantt |
| `employee_ids` | compute | ['timesheet_ids'] | xb_hr_project |
| `encode_uom_in_days` | field_default | lambda self: self._uom_in_days() | hr_timesheet |
| `encode_uom_in_days` | compute | - | hr_timesheet |
| `finished_status` | compute | ['stage_id', 'stage_id.state', 'date_deadline', 'date_finished'] | xb_project_stage_state |
| `gantt_calendar_flex` | compute | ['project_id', 'project_id', 'project_id.resource_calendar_id'] | hotfix_bryntum_gantt_2 |
| `has_late_and_unreached_milestone` | compute | - | project |
| `has_multi_sol` | compute | ['timesheet_ids'] | sale_timesheet |
| `involving_employee_ids` | compute | ['employee_ids', 'assign_employee_ids'] | xb_hr_project |
| `is_closed` | compute | ['stage_id', 'stage_id.state'] | xb_project_stage_state |
| `is_error` | field_default | - | cc1_project |
| `is_error` | compute | ['user_ids', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished'] | cc1_project |
| `is_internal_project` | related | project_id.is_internal_project | - |
| `is_job_order` | field_default | - | xb_job_costing_management |
| `is_login_user_doing` | compute | - | xb_hr_timesheet_timer |
| `is_manage_with_gantt` | related | project_id.is_manage_with_gantt | - |
| `is_nearly_dateline` | compute | ['percent_done', 'planned_date_end'] | bryntum_gantt |
| `is_over_dateline` | compute | ['percent_done', 'planned_date_end'] | bryntum_gantt |
| `is_project` | field_default | - | odoo_job_costing_management |
| `is_project` | action_context | True | odoo_job_costing_management action_project_note_note |
| `is_project_map_empty` | compute | ['project_id.sale_line_employee_ids'] | sale_timesheet |
| `is_readonly_done_date` | compute | ['create_uid'] | cc1_project |
| `is_recurrent` | field_default | - | concept_recurring_task_gen |
| `is_recurrent` | create_override | - | concept_recurring_task_gen |
| `is_recurrent` | onchange | ['recurring_task'] | concept_recurring_task_gen _onchange_recurring_task |
| `is_report_task` | field_default | - | cc1_project_task_report |
| `is_report_task` | create_override | - | cc1_project_task_report |
| `is_slipped_vs_baseline` | compute | ['planned_date_end', 'baselines.planned_date_begin', 'baselines.planned_date_end'] | bryntum_gantt |
| `is_state_readonly` | compute | ['uid', 'user_ids', 'project_id', 'project_id.user_id'] | cc1_project |
| `is_subcontractor_joborder` | field_default | - | job_order_subcontracting |
| `is_subcontractor_joborder` | action_context | True | job_order_subcontracting action_subcontractor_job |
| `is_task` | action_context | True | odoo_job_costing_management action_task_note_note |
| `is_task_incident` | field_default | - | project_risk_management |
| `is_task_incident` | action_context | True | project_risk_management action_project_task_incident |
| `is_template_task` | field_default | - | cc1_project_task_template |
| `is_template_task` | create_override | - | cc1_project_task_template |
| `is_template_task` | action_context | True | cc1_project_task_template project_task_template_action |
| `job_cost_count` | compute | - | xb_job_costing_management |
| `job_number` | create_override | - | odoo_job_costing_management |
| `level_tree` | compute | ['parent_id'] | cc1_project |
| `mail_template_id` | related | stage_id.mail_template_id | - |
| `maintenance_equipment_count` | compute | ['custom_maintenance_equipment_ids'] | job_equipments_maintenance_request |
| `maintenance_request_count` | compute | ['custom_maintenance_request_ids'] | job_equipments_maintenance_request |
| `manually_scheduled` | field_default | - | bryntum_gantt |
| `material_requisition_count` | compute | ['picking_ids'] | xb_job_costing_management |
| `meeting_count` | compute | - | project_meeting_minutes |
| `members` | compute | ['project_id.members', 'project_id.members', 'team_id.member_ids'] | xb_project_task_team |
| `milestone_id` | action_context | active_id | project action_view_task_from_milestone |
| `milestone_id` | button_context | milestone_id | project %(project_task_action_sub_task)d |
| `milestone_id` | compute | ['project_id'] | project |
| `miscellaneous` | field_default | NotStartedYet | bryntum_gantt |
| `miscellaneous` | onchange | ['date_finished', 'planned_date_end'] | bryntum_gantt _onchange_miscellaneous |
| `move_ids` | compute | ['picking_ids.requisition_line_ids'] | odoo_job_costing_management |
| `name` | create_override | - | project |
| `name` | button_context | name | job_order_subcontracting %(action_job_order_subcontractor)d |
| `notes_count` | compute | - | odoo_job_costing_management |
| `office_documentary_code` | related | office_documentary_id.code | - |
| `office_documentary_internal_code` | related | office_documentary_id.internal_code | - |
| `office_documentary_name` | related | office_documentary_id.name | - |
| `office_documentary_need_attachment` | related | office_documentary_id.need_attachment | - |
| `other_attachment_ids` | compute | - | cc1_project |
| `overtime` | compute | ['effective_hours', 'subtask_effective_hours', 'allocated_hours'] | hr_timesheet |
| `parent_id` | action_context | active_id | project project_sharing_project_task_action_sub_task |
| `parent_id` | action_context | active_id | project project_task_action_sub_task |
| `parent_index` | field_default | - | bryntum_gantt |
| `partner_id` | default_get | - | project |
| `partner_id` | button_context | partner_id | construction_contracting_repair %(repair_request_action)d |
| `partner_id` | button_context | custom_contractor_partner_id | job_order_subcontracting %(action_subcontractor_purchase_order)d |
| `partner_id` | onchange | ['project_id'] | xb_job_costing_management _onchange_project_id |
| `partner_id` | onchange | ['sale_line_id'] | sale_project _onchange_partner_id |
| `partner_id` | compute | ['parent_id.partner_id', 'project_id', 'allow_billable'] | sale_project |
| `percent_done` | field_default | - | bryntum_gantt |
| `personal_stage_id` | compute | ['uid', 'user_ids'] | project |
| `personal_stage_type_id` | field_default | _default_personal_stage_type_id | project |
| `personal_stage_type_id` | create_override | - | project |
| `personal_stage_type_id` | compute | ['personal_stage_id'] | project |
| `planned_date_begin_formatted` | compute | ['planned_date_begin'] | bryntum_gantt |
| `planned_duration_days` | compute | ['planned_date_begin', 'planned_date_end'] | cc1_project_operation |
| `portal_user_names` | compute | ['user_ids'] | project |
| `price_rate` | field_default | - | construction_contracting_issue_tracking |
| `pricing_type` | related | project_id.pricing_type | - |
| `priority` | field_default | 0 | project |
| `privacy_visibility` | related | project_id.privacy_visibility | - |
| `progress` | compute | ['effective_hours', 'subtask_effective_hours', 'allocated_hours'] | hr_timesheet |
| `progress_checklist` | compute | - | cc1_project |
| `project_department_id` | related | project_id.department_id | - |
| `project_id` | create_override | - | project |
| `project_id` | create_override | - | hrr4_documentary |
| `project_id` | action_context | active_id | project act_project_project_2_project_task_all |
| `project_id` | button_context | project_id | project action_project_sharing_open_subtasks |
| `project_id` | button_context | project_id | job_order_link_cost_sheet %(action_create_edit_job_costsheet)d |
| `project_id` | onchange | ['company_id'] | project _onchange_task_company |
| `project_id` | onchange | ['project_type'] | cc1_project onchange_project_type |
| `project_privacy_visibility` | related | project_id.privacy_visibility | - |
| `project_sale_order_id` | related | project_id.sale_order_id | - |
| `project_type` | field_default | project_task | cc1_project |
| `project_type` | action_context | 'project_task' | cc1_project action_view_project_task |
| `project_type` | onchange | ['project_type'] | cc1_project onchange_project_type |
| `rating_active` | related | project_id.rating_active | - |
| `recurrence_end_type` | field_default | forever | concept_recurring_task_gen |
| `recurrence_id` | create_override | - | project |
| `recurrence_interval` | field_default | 1 | concept_recurring_task_gen |
| `recurrence_preview` | compute | ['is_recurrent', 'recurrence_interval', 'recurrence_unit', 'recurrence_start_date', 'recurs_on_sun', 'recurs_on_mon', 'recurs_on_tue', 'recurs_on_wed', 'recurs_on_thu', 'recurs_on_fri', 'recurs_on_sat | concept_recurring_task_gen |
| `recurrence_start_date` | field_default | fields.Date.context_today | concept_recurring_task_gen |
| `recurrence_unit` | field_default | weeks | concept_recurring_task_gen |
| `recurring_count` | compute | ['recurrence_id'] | project |
| `rel_stage_closed` | related | stage_id.is_closed | - |
| `remaining_duration` | compute | ['date_deadline', 'date_finished'] | cc1_project |
| `remaining_hours` | compute | ['effective_hours', 'subtask_effective_hours', 'allocated_hours'] | hr_timesheet |
| `remaining_hours_available` | related | sale_line_id.remaining_hours_available | - |
| `remaining_hours_percentage` | compute | ['allocated_hours', 'remaining_hours'] | hr_timesheet |
| `remaining_hours_so` | compute | ['sale_line_id', 'timesheet_ids', 'timesheet_ids.unit_amount'] | sale_timesheet |
| `repeat_interval` | field_default | 1 | project |
| `repeat_interval` | compute | ['recurring_task'] | project |
| `repeat_type` | field_default | forever | project |
| `repeat_type` | compute | ['recurring_task'] | project |
| `repeat_unit` | field_default | week | project |
| `repeat_unit` | compute | ['recurring_task'] | project |
| `repeat_until` | default_get | - | project |
| `repeat_until` | compute | ['recurring_task'] | project |
| `report_fields_config` | field_default | _default_report_fields_config | cc1_project_task_report |
| `rfi_price_rate` | field_default | - | project_request_for_information |
| `rfi_price_rate` | onchange | ['project_id'] | project_request_for_information _onchange_custom_project |
| `rfi_product_id` | onchange | ['project_id'] | project_request_for_information _onchange_custom_project |
| `sale_line_id` | compute | ['partner_id', 'sale_line_id.order_partner_id', 'parent_id.sale_line_id', 'project_id.sale_line_id', 'milestone_id.sale_line_id', 'allow_billable', 'partner_id', 'sale_line_id.order_partner_id', 'pare | sale_timesheet |
| `sale_order_id` | compute | ['sale_line_id', 'project_id', 'partner_id.commercial_partner_id', 'allow_billable'] | sale_project |
| `sequence` | field_default | 10 | project |
| `so_analytic_account_id` | related | sale_order_id.analytic_account_id | - |
| `stage_id` | field_default | _get_default_stage_id | project |
| `stage_id` | create_override | - | project |
| `stage_id` | compute | ['project_id'] | project |
| `start_moment` | compute | ['all_wip_timesheet'] | xb_hr_timesheet_timer |
| `state` | field_default | 01_in_progress | project |
| `state` | compute | ['stage_id', 'depend_on_ids.state'] | project |
| `stock_moves_count` | compute | - | odoo_job_costing_management |
| `subcontractor_contract_id` | compute | ['subcontractor_contract_ids'] | xb_job_costing_management |
| `subtask_allocated_hours` | compute | ['child_ids.allocated_hours'] | project |
| `subtask_count` | compute | ['child_ids'] | project |
| `subtask_done_count` | compute | ['child_ids'] | cc1_project |
| `subtask_effective_hours` | compute | ['child_ids.effective_hours', 'child_ids.subtask_effective_hours'] | hr_timesheet |
| `task_count_risk` | compute | - | project_risk_management |
| `task_deliverable_count` | compute | - | xb_job_deliverable |
| `task_to_invoice` | compute | ['sale_order_id.invoice_status', 'sale_order_id.order_line'] | sale_project |
| `task_type` | action_context | 'diagnosys' | machine_repair_management action_view_task_diagnosis |
| `task_type` | action_context | 'work_order' | machine_repair_management action_view_task_workorder |
| `text_error` | compute | ['user_ids', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished'] | cc1_project |
| `timesheet_product_id` | related | project_id.timesheet_product_id | - |
| `timesheet_wip` | compute | - | xb_hr_timesheet_timer |
| `total_amount_including_tax` | compute | ['contract_value', 'tax_amount'] | xb_job_costing_management |
| `total_hours_spent` | compute | ['effective_hours', 'subtask_effective_hours'] | hr_timesheet |
| `transmittal_document_count` | compute | ['transmittion_ids'] | transmittals_communication_document |
| `use_issues` | related | project_id.use_issues | - |
| `user_ids` | field_default | _default_user_ids | hrr4_documentary |
| `user_ids` | default_get | - | project |
| `user_ids` | create_override | - | project |
| `user_ids` | create_override | - | cc1_project_task_template |
| `user_ids` | action_context | [(4 | project action_view_my_task |
| `user_ids` | action_context | [(4 | project action_view_all_task |
| `user_ids` | action_context | [(6 | project act_res_users_2_project_task_opened |
| `user_ids` | action_context | False | cc1_document task_action_forward_by_documentary |
| `user_ids` | button_context | [(6 | project action_project_sharing_open_subtasks |
| `user_ids` | button_context | user_ids | project %(project_task_action_sub_task)d |
| `user_ids_domain` | compute | ['uid', 'members'] | xb_project |
| `wbs_sort_key` | compute | ['wbs_number'] | cc1_project |
| `working_days_close` | compute | ['create_date', 'date_end', 'date_assign'] | project |
| `working_days_open` | compute | ['create_date', 'date_end', 'date_assign'] | project |
| `working_hours_close` | compute | ['create_date', 'date_end', 'date_assign'] | project |
| `working_hours_open` | compute | ['create_date', 'date_end', 'date_assign'] | project |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_project_id` | project_id | custom_subcontracting_job_costsheet_id, custom_subcontracting_job_costsheet_line_ids, partner_id | xb_job_costing_management/models/project_task.py:184 |
| `_onchange_task_company` | company_id | project_id | project/models/project_task.py:537 |
| `_onchange_recurring_task` | recurring_task | is_recurrent | concept_recurring_task_gen/models/project_task.py:45 |
| `_onchange_checklist_items` | checklist_ids | - | xb_task_checklist/models/project_task.py:21 |
| `_onchange_miscellaneous` | date_finished, planned_date_end | miscellaneous | bryntum_gantt/models/project_task.py:198 |
| `_onchange_constraint_type` | constraint_type | constraint_date | bryntum_gantt/models/project_task.py:299 |
| `onchange_task` | task_id | custom_note_project_id | odoo_job_costing_management/models/note.py:12 |
| `_onchange_checkdate_finished` | date_finished | date_finished | xb_project_stage_state/models/project_task.py:52 |
| `onchange_project_type` | project_type | project_id, project_type | cc1_project/models/project_task.py:315 |
| `_onchange_partner_id` | sale_line_id | partner_id | sale_project/models/project.py:1076 |
| `_onchange_custom_project` | project_id | rfi_price_rate, rfi_product_id | project_request_for_information/models/project_task.py:25 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `stage_id` | `_compute_stage_id` | Có | project_id | project/models/project_task.py:549 |
| `state` | `_compute_state` | Có | stage_id, depend_on_ids.state | project/models/project_task.py:301 |
| `date_deadline` | `_compute_date_deadline` | Có | date_end | cc1_project/models/project_task.py:348 |
| `subtask_allocated_hours` | `_compute_subtask_allocated_hours` | Không | child_ids.allocated_hours | project/models/project_task.py:519 |
| `portal_user_names` | `_compute_portal_user_names` | Không | user_ids | project/models/project_task.py:559 |
| `personal_stage_id` | `_compute_personal_stage_id` | Không | uid, user_ids | project/models/project_task.py:345 |
| `personal_stage_type_id` | `_compute_personal_stage_type_id` | Không | personal_stage_id | project/models/project_task.py:353 |
| `partner_id` | `_compute_partner_id` | Có | parent_id.partner_id, project_id, allow_billable | sale_project/models/project.py:939 |
| `company_id` | `_compute_company_id` | Có | project_id.company_id, parent_id.company_id | project/models/project_task.py:542 |
| `attachment_ids` | `_compute_attachment_ids` | Không | - | cc1_project/models/project_task.py:225 |
| `subtask_count` | `_compute_subtask_count` | Không | child_ids | project/models/project_task.py:524 |
| `closed_subtask_count` | `_compute_subtask_count` | Không | child_ids | project/models/project_task.py:524 |
| `working_hours_open` | `_compute_elapsed` | Có | create_date, date_end, date_assign | project/models/project_task.py:479 |
| `working_hours_close` | `_compute_elapsed` | Có | create_date, date_end, date_assign | project/models/project_task.py:479 |
| `working_days_open` | `_compute_elapsed` | Có | create_date, date_end, date_assign | project/models/project_task.py:479 |
| `working_days_close` | `_compute_elapsed` | Có | create_date, date_end, date_assign | project/models/project_task.py:479 |
| `milestone_id` | `_compute_milestone_id` | Có | project_id | project/models/project_task.py:1265 |
| `has_late_and_unreached_milestone` | `_compute_has_late_and_unreached_milestone` | Không | - | project/models/project_task.py:1270 |
| `dependent_tasks_count` | `_compute_dependent_tasks_count` | Không | dependent_ids | project/models/project_task.py:449 |
| `display_parent_task_button` | `_compute_display_parent_task_button` | Không | - | project/models/project_task.py:589 |
| `recurring_count` | `_compute_recurring_count` | Không | recurrence_id | project/models/project_task.py:440 |
| `repeat_interval` | `_compute_repeat` | Không | recurring_task | project/models/project_task.py:421 |
| `repeat_unit` | `_compute_repeat` | Không | recurring_task | project/models/project_task.py:421 |
| `repeat_type` | `_compute_repeat` | Không | recurring_task | project/models/project_task.py:421 |
| `repeat_until` | `_compute_repeat` | Không | recurring_task | project/models/project_task.py:421 |
| `analytic_account_id` | `_compute_analytic_account_id` | Có | project_id.analytic_account_id, project_id.analytic_account_id, project_id.apply_default_task_analytic_from_project | cc1_project/models/project_task.py:131 |
| `display_name` | `_compute_display_name` | Không | hr_timesheet_display_remaining_hours | hr_timesheet/models/project_task.py:206 |
| `recurrence_preview` | `_compute_recurrence_preview` | Không | is_recurrent, recurrence_interval, recurrence_unit, recurrence_start_date, recurs_on_sun, recurs_on_mon, recurs_on_tue, recurs_on_wed, recurs_on_thu, recurs_on_fri, recurs_on_sat, recurrence_end_type, | concept_recurring_task_gen/models/project_task.py:144 |
| `analytic_account_active` | `_compute_analytic_account_active` | Không | analytic_account_id.active, project_id.analytic_account_id.active, so_analytic_account_id.active | sale_timesheet/models/project.py:594 |
| `allow_timesheets` | `_compute_allow_timesheets` | Không | project_id.allow_timesheets | hr_timesheet/models/project_task.py:68 |
| `remaining_hours` | `_compute_remaining_hours` | Có | effective_hours, subtask_effective_hours, allocated_hours | hr_timesheet/models/project_task.py:127 |
| `remaining_hours_percentage` | `_compute_remaining_hours_percentage` | Không | allocated_hours, remaining_hours | hr_timesheet/models/project_task.py:107 |
| `effective_hours` | `_compute_effective_hours` | Có | timesheet_ids.unit_amount | hr_timesheet/models/project_task.py:85 |
| `total_hours_spent` | `_compute_total_hours_spent` | Có | effective_hours, subtask_effective_hours | hr_timesheet/models/project_task.py:135 |
| `progress` | `_compute_progress_hours` | Có | effective_hours, subtask_effective_hours, allocated_hours | hr_timesheet/models/project_task.py:96 |
| `overtime` | `_compute_progress_hours` | Có | effective_hours, subtask_effective_hours, allocated_hours | hr_timesheet/models/project_task.py:96 |
| `subtask_effective_hours` | `_compute_subtask_effective_hours` | Có | child_ids.effective_hours, child_ids.subtask_effective_hours | hr_timesheet/models/project_task.py:140 |
| `encode_uom_in_days` | `_compute_encode_uom_in_days` | Không | - | hr_timesheet/models/project_task.py:64 |
| `task_count_risk` | `_task_count` | Không | - | project_risk_management/models/project_project.py:41 |
| `members` | `_compute_members` | Không | project_id.members, project_id.members, team_id.member_ids | xb_project_task_team/models/project_task.py:11 |
| `user_ids_domain` | `_compute_user_ids_domain` | Không | uid, members | xb_project/models/project.py:71 |
| `count_project_issues` | `_compute_count_project_issues` | Không | - | cc1_project/models/project_task.py:287 |
| `checklist_progress` | `_compute_checklist_progress` | Có | checklist_task_item_ids.state, checklist_task_item_ids | xb_task_checklist/models/project_task.py:42 |
| `gantt_calendar_flex` | `_compute_gantt_calendar_flex` | Có | project_id, project_id, project_id.resource_calendar_id | hotfix_bryntum_gantt_2/models/project_task.py:8 |
| `is_nearly_dateline` | `_compute_over_date` | Không | percent_done, planned_date_end | bryntum_gantt/models/project_task.py:157 |
| `is_over_dateline` | `_compute_over_date` | Không | percent_done, planned_date_end | bryntum_gantt/models/project_task.py:157 |
| `is_slipped_vs_baseline` | `_compute_slipped_vs_baseline` | Có | planned_date_end, baselines.planned_date_begin, baselines.planned_date_end | bryntum_gantt/models/project_task.py:182 |
| `planned_date_begin_formatted` | `_compute_planned_date_begin` | Không | planned_date_begin | bryntum_gantt/models/project_task.py:33 |
| `assign_employee_ids` | `_compute_assign_employee_ids` | Không | user_ids.employee_ids, company_id | xb_hr_project/models/project_task.py:28 |
| `employee_ids` | `_compute_employee_ids` | Không | timesheet_ids | xb_hr_project/models/project_task.py:33 |
| `involving_employee_ids` | `_compute_involving_employee_ids` | Không | employee_ids, assign_employee_ids | xb_hr_project/models/project_task.py:50 |
| `associated_department_ids` | `_compute_involving_department` | Không | involving_employee_ids | xb_hr_project/models/project_task.py:55 |
| `timesheet_wip` | `_compute_timesheet_wip` | Không | - | xb_hr_timesheet_timer/models/project_task.py:38 |
| `start_moment` | `_compute_start_moment` | Không | all_wip_timesheet | xb_hr_timesheet_timer/models/project_task.py:79 |
| `is_login_user_doing` | `_compute_login_user_is_doing` | Không | - | xb_hr_timesheet_timer/models/project_task.py:52 |
| `job_cost_count` | `_compute_jobcost_count` | Không | - | xb_job_costing_management/models/project_task.py:175 |
| `move_ids` | `_compute_stock_picking_moves` | Có | picking_ids.requisition_line_ids | odoo_job_costing_management/models/task.py:89 |
| `stock_moves_count` | `total_stock_moves_count` | Có | - | odoo_job_costing_management/models/task.py:96 |
| `notes_count` | `_compute_notes_count` | Không | - | odoo_job_costing_management/models/task.py:100 |
| `finished_status` | `_compute_finished_status` | Có | stage_id, stage_id.state, date_deadline, date_finished | xb_project_stage_state/models/project_task.py:34 |
| `is_closed` | `_compute_is_closed` | Có | stage_id, stage_id.state | xb_project_stage_state/models/project_task.py:47 |
| `maintenance_request_count` | `_compute_maintenance_request_count` | Không | custom_maintenance_request_ids | job_equipments_maintenance_request/models/project_task.py:62 |
| `doc_count` | `compute_attached_document` | Không | - | job_costing_contracting_document/models/project.py:15 |
| `maintenance_equipment_count` | `_compute_maintenance_equipment_count` | Không | custom_maintenance_equipment_ids | job_equipments_maintenance_request/models/project_task.py:48 |
| `meeting_count` | `_compute_meeting` | Không | - | project_meeting_minutes/models/task.py:11 |
| `transmittal_document_count` | `_compute_transmittal_documents` | Không | transmittion_ids | transmittals_communication_document/models/project.py:48 |
| `progress_checklist` | `_compute_progress_checklist` | Không | - | cc1_project/models/project_task.py:341 |
| `allow_next_stage_user_ids` | `_compute_allow_next_stage_user_ids` | Có | create_uid, user_ids, creator_id, creator_id.user_ids | cc1_project/models/project_task.py:377 |
| `allow_next_stage_user` | `_compute_allow_next_stage_user` | Không | uid, allow_next_stage_user_ids | cc1_project/models/project_task.py:412 |
| `is_state_readonly` | `_compute_is_state_readonly` | Không | uid, user_ids, project_id, project_id.user_id | cc1_project/models/project_task.py:402 |
| `is_readonly_done_date` | `_compute_readonly_done_date` | Không | create_uid | cc1_project/models/project_task.py:418 |
| `subtask_done_count` | `_compute_subtask_done_count` | Không | child_ids | cc1_project/models/project_task.py:426 |
| `count_done_issues` | `_compute_count_project_issues` | Không | - | cc1_project/models/project_task.py:287 |
| `display_issue` | `_compute_display_issue` | Không | count_done_issues, count_done_issues | cc1_project/models/project_task.py:309 |
| `is_error` | `_compute_error` | Không | user_ids, team_id, team_id.member_ids, date_start, date_end, date_deadline, date_finished | cc1_project/models/project_task.py:264 |
| `text_error` | `_compute_error` | Không | user_ids, team_id, team_id.member_ids, date_start, date_end, date_deadline, date_finished | cc1_project/models/project_task.py:264 |
| `level_tree` | `_compute_level_tree` | Không | parent_id | cc1_project/models/project_task.py:258 |
| `due_warning` | `_compute_due_warning` | Không | date_deadline, date_finished | cc1_project/models/project_task.py:204 |
| `remaining_duration` | `_compute_remaing_duration` | Không | date_deadline, date_finished | cc1_project/models/project_task.py:237 |
| `other_attachment_ids` | `_compute_attachment_ids` | Không | - | cc1_project/models/project_task.py:225 |
| `_domain_partner_as_internal_user` | `_get_domain_partner_as_internal_user` | Có | is_internal_project | cc1_project/models/project_task.py:137 |
| `wbs_sort_key` | `_compute_wbs_sort_key` | Có | wbs_number | cc1_project/models/project_task.py:601 |
| `sale_order_id` | `_compute_sale_order_id` | Có | sale_line_id, project_id, partner_id.commercial_partner_id, allow_billable | sale_project/models/project.py:918 |
| `sale_line_id` | `_compute_sale_line` | Có | partner_id, sale_line_id.order_partner_id, parent_id.sale_line_id, project_id.sale_line_id, milestone_id.sale_line_id, allow_billable, partner_id, sale_line_id.order_partner_id, parent_id.sale_line_id | sale_timesheet/models/project.py:600 |
| `task_to_invoice` | `_compute_task_to_invoice` | Không | sale_order_id.invoice_status, sale_order_id.order_line | sale_project/models/project.py:1055 |
| `display_sale_order_button` | `_compute_display_sale_order_button` | Không | sale_order_id | sale_project/models/project.py:965 |
| `planned_duration_days` | `_compute_planned_duration_days` | Không | planned_date_begin, planned_date_end | cc1_project_operation/models/project_task.py:14 |
| `is_project_map_empty` | `_compute_is_project_map_empty` | Không | project_id.sale_line_employee_ids | sale_timesheet/models/project.py:607 |
| `has_multi_sol` | `_compute_has_multi_sol` | Không | timesheet_ids | sale_timesheet/models/project.py:612 |
| `remaining_hours_so` | `_compute_remaining_hours_so` | Không | sale_line_id, timesheet_ids, timesheet_ids.unit_amount | sale_timesheet/models/project.py:570 |
| `documentary_department_id` | `_compute_department_id` | Có | user_ids | hrr4_documentary/models/project_task.py:54 |
| `subcontractor_contract_id` | `_compute_subcontractor_contract_id` | Có | subcontractor_contract_ids | xb_job_costing_management/models/project_task.py:166 |
| `total_amount_including_tax` | `_compute_total_amount_including_tax` | Có | contract_value, tax_amount | xb_job_costing_management/models/project_task.py:151 |
| `blanket_order_count` | `_compute_blanket_order_count` | Không | blanket_order_ids | xb_job_costing_management/models/project_task.py:156 |
| `material_requisition_count` | `_compute_material_requisition_count` | Không | picking_ids | xb_job_costing_management/models/project_task.py:161 |
| `task_deliverable_count` | `_compute_task_deliverable_count` | Không | - | xb_job_deliverable/models/project_task.py:11 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ensure_company_consistency_with_partner` | company_id, partner_id | The task and the associated partner must be linked to the same company. | project/models/project_task.py:281 |
| `_check_no_cyclic_dependencies` | depend_on_ids | Two tasks cannot depend on each other. | project/models/project_task.py:407 |
| `_check_parent_id` | parent_id | - | bryntum_gantt/models/project_task.py:231 |
| `_check_recurrence_interval` | recurrence_interval | The recurrence interval must be 1 or greater. | concept_recurring_task_gen/models/project_task.py:133 |
| `_check_project_root` | project_id | This task cannot be private because there are some timesheets linked to it. | hr_timesheet/models/project_task.py:56 |
| `_unlink_except_contains_entries` | - | - | hr_timesheet/models/project_task.py:243 |
| `_check_date_end` | date_finished, planned_date_begin | The start date must be anterior to the complete date. | bryntum_gantt/models/project_task.py:225 |
| `_check_task_stage_id` | stage_id | Need to move sub-tasks to Review, Completed or Cancel status; Need to move issues to Review, Completed or Cancel status | cc1_project/models/project_task.py:294 |
| `_check_sale_line_type` | sale_line_id | You cannot link the order item %(order_id)s - %(product_id)s to this task because it is a re-invoiced expense. | sale_project/models/project.py:977 |
| SQL `recurring_task_has_no_parent` | CHECK (NOT (recurring_task IS TRUE AND parent_id IS NOT NULL)) | A subtask cannot be recurrent. | project/models/project_task.py:66 |
| SQL `private_task_has_no_parent` | CHECK (NOT (project_id IS NULL AND parent_id IS NOT NULL)) | A private task cannot have a parent. | project/models/project_task.py:66 |
| SQL `planned_dates_check` | CHECK ((planned_date_begin <= planned_date_end)) | The planned start date must be prior to the planned end date. | bryntum_gantt/models/project_task.py:18 |
| SQL `date_finished_check` | CHECK ((planned_date_begin <= date_finished)) | The planned start date must be prior to the completed date. | bryntum_gantt/models/project_task.py:18 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_project_sharing_view_parent_task` | object | not display_parent_task_button | - | - | project |
| - | `action_project_sharing_open_subtasks` | object | not id or subtask_count == 0 | - | - | project |
| View Task | `action_open_task` | object | project_id != context.get('active_id') | - | - | project |
| - | `action_open_ratings` | object | rating_count == 0 or not rating_active | project.group_project_rating | - | project |
| - | `action_open_parent_task` | object | not parent_id | - | - | project |
| - | `action_recurring_tasks` | object | not active or not recurrence_id | project.group_project_recurring_tasks | - | project |
| - | `%(project_task_action_sub_task)d` | action | not id or subtask_count == 0 | - | - | project |
| - | `action_dependent_tasks` | object | dependent_tasks_count == 0 | project.group_project_task_dependencies | - | project |
| - | `action_view_subtask_timesheet` | object | subtask_effective_hours == 0.0 | - | - | hr_timesheet |
| - | `action_view_subtask_timesheet` | object | subtask_effective_hours == 0.0 | - | - | hr_timesheet |
| Create Incident | `%(action_task_incident)d` | action | - | - | - | project_risk_management |
| - | `action_view_task` | object | - | - | - | project_risk_management |
| - | `action_show_project_issue` | object | use_issues == False | - | - | xb_project_issue |
| Complete | `mark_completed` | object | state == 'done' | - | - | xb_task_checklist |
| To Do | `reset_stage` | object | state == 'todo' | - | - | xb_task_checklist |
| Log Timesheet | `action_start` | object | not allow_timesheets or is_login_user_doing | - | - | xb_hr_timesheet_timer |
| Stop Timesheet Log | `action_stop` | object | not allow_timesheets or not is_login_user_doing | - | - | xb_hr_timesheet_timer |
| Next Stage | `open_next_stage` | object | - | - | - | xb_project_task_assign |
| Create Quotation | `create_quotation` | object | task_type != 'diagnosys' | machine_repair_management.group_machine_repair_manager | - | machine_repair_management |
| Quotation | `show_quotation` | object | task_type != 'diagnosys' | - | - | machine_repair_management |
| - | `task_to_jobcost_action` | object | - | - | - | odoo_job_costing_management |
| Stock Moves | `view_stock_moves` | object | - | - | - | odoo_job_costing_management |
| - | `view_notes` | object | - | - | - | odoo_job_costing_management |
| Create Subtasks | `%(action_proejct_subtask_user_wizard)d` | action | - | project.group_project_manager | - | odoo_job_costing_management |
| Change order | `show_changeorder` | object | - | - | - | construction_contracting_change_order |
| Create Repair Request | `%(repair_request_action)d` | action | - | - | - | construction_contracting_repair |
| Repair Requests | `view_repair_requests` | object | - | - | - | construction_contracting_repair |
| - | `action_taskmaintenance_request_count` | object | - | - | - | construction_maintenance_equipment |
| Create | `create_stock_scrap` | object | is_waste_created | - | - | construction_waste_management |
| Scraps | `action_open_scrap` | object | - | - | - | construction_waste_management |
| Waste Picking | `action_open_stock_picking` | object | - | - | - | construction_waste_management |
| - | `attachment_projecttree_view` | object | - | - | - | job_costing_contracting_document |
| Packages | `custom_action_task_package` | object | - | - | - | job_costing_work_package |
| Create a Google Drawings | `create_a_google_drawing` | object | - | - | - | job_drawing_construction_contracting |
| Open | `open_google_drawing_document` | object | - | - | - | job_drawing_construction_contracting |
| Open | `open_drawing_document` | object | - | - | - | job_drawing_image_contracting |
| Create Maintenance Equipment | `%(maintenance_equipment_action)d` | action | - | - | - | job_equipments_maintenance_request |
| Create Maintenance Request | `%(maintenance_request_action)d` | action | - | - | - | job_equipments_maintenance_request |
| - | `action_view_maintenance_equipment` | object | maintenance_equipment_count == 0 | - | - | job_equipments_maintenance_request |
| - | `action_view_maintenance_request` | object | maintenance_request_count == 0 | - | - | job_equipments_maintenance_request |
| Inspection | `show_inspection` | object | - | - | - | job_inspection |
| Instructions | `show_instruction` | object | - | - | - | job_order_card_instruction |
| Create / Edit Cost Sheet | `%(action_create_edit_job_costsheet)d` | action | - | - | - | job_order_link_cost_sheet |
| Create Material Requisition | `%(action_material_requisition_wiz_job_order)d` | action | - | - | - | job_order_material_requisition |
| Create Subcontractor Job | `%(action_job_order_subcontractor)d` | action | is_subcontractor_joborder | - | - | job_order_subcontracting |
| Create Purchase Order | `%(action_subcontractor_purchase_order)d` | action | not is_subcontractor_joborder | - | - | job_order_subcontracting |
| Subcontractor Jobs | `show_subcontractor_jobs` | object | is_subcontractor_joborder | - | - | job_order_subcontracting |
| Subcontractor Purchases | `show_purchase_order` | object | not is_subcontractor_joborder | - | - | job_order_subcontracting |
| Expenses | `action_expense_view` | object | - | - | - | job_work_order_expense |
| Expense Sheets | `action_expense_sheets_view` | object | - | - | - | job_work_order_expense |
| - | `show_jobcost_event` | object | - | - | - | project_meeting_minutes |
| - | `action_jobordertransmittal_documents` | object | - | - | - | transmittals_communication_document |
| Next Stage | `open_next_stage` | object | allow_next_stage_user == False | - | - | cc1_project |
| Forward a new task | `show_project_task_forward` | object | context.get('project_task_forward_signal', False) | - | - | cc1_project |
| Resend Email | `action_resend_email` | object | not mail_template_id or not id | - | Are you sure you want to resend the email? | cc1_project |
| - | `action_show_project_issue` | object | use_issues == False | - | - | cc1_project |
| - | `action_subtask` | object | - | - | - | cc1_project |
| - | `%(project.rating_rating_action_task)d` | action | rating_count == 0 | project.group_project_rating | - | cc1_project |
| - | `action_view_subtask_timesheet` | object | subtask_effective_hours == 0.0 | - | - | cc1_project |
| Complete | `mark_completed` | object | state == 'done' | - | - | cc1_project |
| To Do | `reset_stage` | object | state == 'todo' | - | - | cc1_project |
| Forward | `show_project_task_forward` | object | context.get('project_task_forward_signal', False) | - | - | cc1_project |
| - | `action_project_sharing_view_so` | object | not display_sale_order_button | - | - | sale_project |
| - | `action_view_so` | object | not sale_order_id | sales_team.group_sale_salesman | - | sale_project |
| - | `action_open_office_documentary` | object | office_documentary_id == False | - | - | cc1_document |
| Open Report | `action_open_task_report` | object | not is_report_task | - | - | cc1_project_task_report |
| Complete | `mark_completed` | object | state == 'done' | - | - | cc1_project_task_template |
| To Do | `reset_stage` | object | state == 'todo' | - | - | cc1_project_task_template |
| Submit | `action_submit_custom` | object | status in ['submitted','cancelled','approved','rejected'] | - | - | job_order_subcontracting_extend |
| Cancel | `action_cancel_custom` | object | status in ['approved', 'submitted','cancelled','rejected'] | - | - | job_order_subcontracting_extend |
| Approve | `action_approve_custom` | object | status in ['draft', 'approved', 'cancelled', 'rejected'] | - | - | job_order_subcontracting_extend |
| Reject | `action_reject_custom` | object | status in ['draft', 'approved', 'rejected', 'cancelled'] | - | - | job_order_subcontracting_extend |
| Reset to Draft | `action_reset_to_draft_custom` | object | status in ['draft','approved','submitted'] | - | - | job_order_subcontracting_extend |
| Issues | `action_open_construction_task_ticket` | object | - | - | - | construction_contracting_issue_tracking |
| Assign | `action_assign_task` | object | - | - | - | hrr4_documentary |
| Request Information | `action_view_rfi_request` | object | - | - | - | project_request_for_information |
| Fetch Job Cost Lines | `%(fetch_cost_line_wizard_action)d` | action | - | - | - | subcontractor_cost_lines |
| Submit | `action_submit_custom` | object | status in ['submitted','cancelled','approved','rejected'] | - | - | subcontractor_cost_lines |
| Cancel | `action_cancel_custom` | object | status in ['approved', 'submitted','cancelled','rejected'] | - | - | subcontractor_cost_lines |
| Approve | `action_approve_custom` | object | status in ['draft', 'approved', 'cancelled', 'rejected'] | - | - | subcontractor_cost_lines |
| Reject | `action_reject_custom` | object | status in ['draft', 'approved', 'rejected', 'cancelled'] | - | - | subcontractor_cost_lines |
| Reset to Draft | `action_reset_to_draft_custom` | object | status in ['draft','approved','submitted'] | - | - | subcontractor_cost_lines |
| Fetch Customer Contract Lines | `action_fetch_ab_contract_lines` | object | - | - | - | job_order_contract_lines |
| Fetch Job Cost Lines | `action_fetch_job_cost_line` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| Export | `action_export_material_plan` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| Import | `action_open_import_material_plan` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| Create Purchase BO | `action_create_purchase_bo` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| - | `action_open_blanket_order` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| - | `action_open_material_requisition` | object | not is_job_order and not is_subcontractor_joborder | - | - | xb_job_costing_management |
| Create Material Requisition | `action_create_material_requisition` | object | - | - | - | xb_job_costing_management |
| Create Contract | `action_create_subcontractor_contract` | object | not is_subcontractor_joborder or subcontractor_contract_id | - | - | xb_job_costing_management |
| - | `action_open_task_deliverable` | object | - | - | - | xb_job_deliverable |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:924 | Có | 9/8 | company_id, date_assign, date_last_stage_update, display_in_project, name, personal_stage_type_id, project_id, recurrence_id, stage_id, user_ids | tạo ?; tạo project.task.recurrence | - | 1 | - | gọi _ensure_fields_write,_get_portal_sudo_context,_get_portal_sudo_vals,_get_recurrence_fields,_task_message_auto_subscribe_notify,update_date_end |
| 2 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:53 | Có | 1/0 | is_recurrent | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:266 | Có | 0/2 | - | tạo ?; tạo ? | - | - | - | ghi đè chuẩn |
| 4 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:155 | Có | 2/0 | job_number | tạo ? | - | - | - | ghi đè chuẩn; số CT project.task |
| 5 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:525 | Có | 0/4 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 6 | sale_project | Chuẩn Odoo | models/project.py:1000 | Có | 0/3 | - | tạo ? | - | - | - | - |
| 7 | cc1_project_task_report | Tùy chỉnh Xboss | models/project_task.py:33 | Có | 2/0 | is_report_task | tạo ? | - | - | - | ghi đè chuẩn |
| 8 | cc1_project_task_template | Tùy chỉnh Xboss | models/project_task.py:10 | Có | 1/0 | active, is_template_task, user_ids | tạo ? | - | - | - | ghi đè chuẩn |
| 9 | hrr4_documentary | Tùy chỉnh Xboss | models/project_task.py:63 | Có | 2/2 | project_id | tạo ? | - | - | - | ghi đè chuẩn |
| 10 | subcontractor_cost_lines | Tùy chỉnh Xboss | models/project_task.py:20 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _assign_subcontractor_sequence |
| 11 | job_order_contract_lines | Tùy chỉnh Xboss | models/project_task.py:49 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1023 | Có | 16/7 | date_assign, date_last_stage_update, recurrence_id, state, display_in_project, milestone_id, project_id, recurring_task | tạo project.task.recurrence | - | 2 | Sorry. You can't set a task as its parent task.; You can only set a personal stage on a private task. | gọi _ensure_fields_write,_get_portal_sudo_context,_get_portal_sudo_vals,_get_recurrence_fields,_populate_missing_personal_stages,_task_message_auto_subscribe_notify |
| 2 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:59 | Có | 1/0 | is_recurrent | - | - | - | - | ghi đè chuẩn |
| 3 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:252 | Có | 1/2 | percent_done | - | - | - | - | ghi đè chuẩn; gọi assigned_resources_by_vals |
| 4 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:157 | Có | 1/0 | - | - | - | - | The task '%s' can only be archived without having any working-in-progress (WIP) timesheet.  Please end all the WIP timesheets first. | ghi đè chuẩn |
| 5 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:552 | Có | 2/3 | date_deadline | - | - | - | - | ghi đè chuẩn; gọi _generate_wbs_number |
| 6 | sale_project | Chuẩn Odoo | models/project.py:1011 | Có | 0/2 | - | - | - | - | - | gọi _ensure_sale_order_linked |
| 7 | job_order_contract_lines | Tùy chỉnh Xboss | models/project_task.py:55 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _update_sale_order_task_link |

### `SELF_READABLE_FIELDS`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:288 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:52 | Có | 0/0 | - | - | - | - | - | - |
| 3 | job_order_subcontracting | Tùy chỉnh Xboss | models/project_task.py:56 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | sale_project | Chuẩn Odoo | models/project.py:903 | Có | 0/0 | - | - | - | - | - | - |
| 5 | sale_timesheet | Chuẩn Odoo | models/project.py:563 | Có | 0/0 | - | - | - | - | - | - |

### `_onchange_custom_project`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/project_task.py:21 | Không | - | price_rate, product_id_construction | - | - | - | - | - |
| 2 | odoo_project_team | Tùy chỉnh Xboss | models/project.py:51 | Không | - | project_engineer_id, project_team_id, security_guard_ids, store_officer_ids, team_member_ids | - | - | - | - | - |
| 3 | project_request_for_information | Tùy chỉnh Xboss | models/project_task.py:25 | Không | - | rfi_price_rate, rfi_product_id | - | - | - | - | - |

### `action_subtask`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project | Tùy chỉnh Xboss | models/project.py:117 | Không | - | default_name, default_parent_id, default_partner_id, default_project_id, search_default_project_id | - | - | - | - | ref project.project_task_action_sub_task |
| 2 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:187 | Có | 0/2 | default_parent_task_id | - | - | - | - | - |
| 3 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:352 | Có | 0/6 | - | - | - | - | - | - |

### `_check_parent_id`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:464 | Không | - | - | - | - | - | Error! You cannot create a recursive hierarchy of tasks. | - |
| 2 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:231 | Không | - | is_project, kpi_type | - | - | - | - | ghi đè chuẩn |

### `_compute_analytic_account_active`
Decorator: `api.depends('so_analytic_account_id.active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:79 | Không | - | analytic_account_active | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:594 | Có | 0/1 | analytic_account_active | - | - | - | - | - |

### `_compute_analytic_account_id`
Decorator: `api.depends('project_id.analytic_account_id', 'project_id.apply_default_task_analytic_from_project')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:296 | Không | - | analytic_account_id | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:131 | Không | - | analytic_account_id | - | - | - | - | ghi đè chuẩn |

### `_compute_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:472 | Không | - | attachment_ids | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:225 | Không | - | attachment_ids, other_attachment_ids | - | - | - | - | ghi đè chuẩn |

### `_compute_count_project_issues`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_task.py:26 | Không | - | count_project_issues | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:287 | Có | 0/1 | count_done_issues | - | - | - | - | - |

### `_compute_gantt_calendar_flex`
Decorator: `api.depends('project_id', 'project_id.resource_calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:136 | Không | - | gantt_calendar_flex | - | - | - | - | - |
| 2 | hotfix_bryntum_gantt_2 | Tùy chỉnh Xboss | models/project_task.py:8 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_jobcost_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project.py:41 | Không | - | job_cost_count | - | - | - | - | gọi mapped |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:175 | Không | - | job_cost_count | - | - | - | - | - |

### `_compute_maintenance_request_count`
Decorator: `api.depends('custom_maintenance_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_maintenance_equipment | Tùy chỉnh Xboss | models/project.py:47 | Không | - | maintenance_request_count | - | - | - | - | gọi mapped |
| 2 | job_equipments_maintenance_request | Tùy chỉnh Xboss | models/project_task.py:62 | Không | - | maintenance_request_count | - | - | - | - | - |

### `_compute_members`
Decorator: `api.depends('project_id.members', 'team_id.member_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project | Tùy chỉnh Xboss | models/project.py:77 | Không | - | members | - | - | - | - | - |
| 2 | xb_project_task_team | Tùy chỉnh Xboss | models/project_task.py:11 | Có | 0/0 | members | - | - | - | - | - |

### `_compute_partner_id`
Decorator: `api.depends('allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1252 | Không | - | partner_id | - | - | - | - | gọi _get_default_partner_id |
| 2 | sale_project | Chuẩn Odoo | models/project.py:939 | Có | 2/0 | - | - | - | - | - | - |

### `_compute_sale_line`
Decorator: `api.depends('partner_id', 'sale_line_id.order_partner_id', 'parent_id.sale_line_id', 'project_id.sale_line_id', 'allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:945 | Không | - | sale_line_id | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:600 | Có | 0/1 | sale_line_id | - | - | - | - | - |

### `_get_action_view_so_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1021 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:638 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_cannot_start_with_patterns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:612 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:153 | Có | 0/0 | - | - | - | - | - | - |

### `_get_default_partner_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:84 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:544 | Có | 0/2 | - | - | - | 1 | - | - |

### `_get_group_pattern`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:594 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:144 | Có | 0/0 | - | - | - | - | - | - |

### `_get_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:644 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:162 | Có | 0/0 | - | - | - | - | - | - |

### `_get_projects_to_make_billable_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1542 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:1080 | Có | 0/0 | - | - | - | - | - | - |

### `_get_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:201 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:633 | Có | 0/1 | - | - | - | - | - | - |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:231 | Có | 0/3 | - | - | - | 1 | - | ref uom.product_uom_day |
| 2 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:134 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; ref project.view_task_search_form |

### `_get_view_cache_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:756 | Có | 0/1 | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:224 | Có | 0/1 | - | - | - | - | - | - |

### `_message_auto_subscribe_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1346 | Không | - | - | - | - | - | - | nuốt lỗi |
| 2 | xb_project | Tùy chỉnh Xboss | models/project.py:95 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_onchange_project_id`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:321 | Không | - | display_in_project, partner_id, project_id, state, user_ids | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:184 | Có | 0/1 | custom_subcontracting_job_costsheet_id, custom_subcontracting_job_costsheet_line_ids, partner_id | - | - | - | - | ghi đè chuẩn |

### `_prepare_pattern_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:600 | Không | - | - | - | - | - | - | gọi _get_group_pattern |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_task.py:150 | Có | 0/0 | - | - | - | - | - | gọi _get_group_pattern |

### `_rating_get_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1735 | Có | 0/2 | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:1050 | Có | 1/0 | - | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1378 | Có | 3/0 | - | - | - | - | - | ref project.mt_task_stage,mail_message_subtype_per_state[self.state] |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:361 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn; ref project.mt_task_new,cc1_project.mt_task_update,cc1_project.mt_task_update |

### `_track_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1364 | Có | 0/3 | stage_id | - | - | - | - | - |
| 2 | xb_project | Tùy chỉnh Xboss | models/project.py:84 | Có | 0/3 | active | - | - | - | - | ghi đè chuẩn |

### `action_show_project_issue`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_task.py:15 | Không | - | - | - | - | - | - | ref xb_project_issue.project_issue_entry_act0 |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:640 | Có | 0/2 | default_analytic_account_id, default_user_id | - | - | - | - | - |

### `check_current_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:11 | Không | - | - | - | - | - | - | - |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:373 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:667 | Có | 7/5 | milestone_id, depend_on_ids, dependent_ids, state | - | - | - | - | gọi write |
| 2 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:292 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:763 | Có | 0/5 | analytic_account_id, company_id, partner_id, repeat_until, user_ids | - | - | 1 | - | gọi _get_default_partner_id |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:503 | Có | 0/4 | creator_id | - | - | - | - | ghi đè chuẩn; gọi project_task_forward |

### `get_next_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_task_assign | Tùy chỉnh Xboss | models/project_task.py:7 | Không | - | - | - | - | - | - | - |
| 2 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:18 | Có | 1/3 | - | - | - | - | - | gọi check_current_user |

### `open_next_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_task_assign | Tùy chỉnh Xboss | models/project_task.py:21 | Không | - | - | - | - | - | - | ref xb_project_task_assign.task_assign_to_next_stage_view; mở task.next.stage; gọi get_next_stage_id |
| 2 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:27 | Có | 2/0 | - | - | - | - | You can't change next stage for task %s | gọi check_current_user |

### `task_to_jobcost_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project.py:57 | Không | - | - | - | - | - | - | gọi mapped |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:636 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi get_all_related_job_cost |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1189 | Có | 3/0 | - | - | - | - | - | gọi _get_all_subtasks |
| 2 | xb_project_issue | Tùy chỉnh Xboss | models/project_task.py:31 | Có | 1/0 | - | - | - | - | You can not delete records which have issues - '%s'. Please delete or archive theme! | ghi đè chuẩn |

### `update_date_end`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1198 | Không | - | - | - | - | - | - | - |
| 2 | xb_project | Tùy chỉnh Xboss | models/project.py:109 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `view_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:163 | Không | - | domain | - | - | - | - | - |
| 2 | job_order_material_consumption | Tùy chỉnh Xboss | models/project_task.py:20 | Không | - | context, domain | - | - | - | - | **ghi đè không super** |

### `OPEN_STATES`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:316 | Không | - | - | - | - | - | - | - |

### `SELF_WRITABLE_FIELDS`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:292 | Không | - | - | - | - | - | - | - |

### `_action_refresh_assigned_resource`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:124 | Không | - | assigned_resources | tạo ? | - | - | - | - |

### `_apply_filter_department_and_subordinate`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:102 | Không | - | - | - | - | - | - | - |

### `_assign_subcontractor_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | subcontractor_cost_lines | Tùy chỉnh Xboss | models/project_task.py:13 | Không | - | custom_subcontractor_number | - | - | - | - | số CT subcontractor.number.sequence |

### `_blanket_order_vendor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:556 | Không | - | - | - | - | - | - | - |

### `_build_wbs_sort_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:589 | Không | - | - | - | - | - | - | - |

### `_can_parent_task_auto_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_task.py:7 | Không | - | - | - | - | - | - | - |

### `_check_and_auto_done_parent_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_task.py:20 | Không | - | stage_id | - | - | 2 | - | gọi _can_parent_task_auto_done |

### `_check_date_end`
Decorator: `api.constrains('date_finished', 'planned_date_begin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:225 | Không | - | - | - | - | - | The start date must be anterior to the complete date. | - |

### `_check_no_cyclic_dependencies`
Decorator: `api.constrains('depend_on_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:407 | Không | - | - | - | - | - | Two tasks cannot depend on each other. | - |

### `_check_not_allow_log_multi_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:167 | Không | - | - | - | - | 2 | You cannot log another timesheet while you are currently logging on the project '%s'. Please end the current timesheet logging first.; You cannot log another timesheet while you are currently logging  | - |

### `_check_not_allow_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:147 | Không | - | - | - | - | - | You cannot log timesheet on task %s because project %s is configured to not allow to do it. Please edit the project and tick on the 'timesheets' option in order to do timesheet log. | - |

### `_check_project_root`
Decorator: `api.constrains('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:56 | Không | - | - | - | - | 1 | This task cannot be private because there are some timesheets linked to it. | - |

### `_check_recurrence_interval`
Decorator: `api.constrains('recurrence_interval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:133 | Không | - | - | - | - | - | The recurrence interval must be 1 or greater. | - |

### `_check_sale_line_type`
Decorator: `api.constrains('sale_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:977 | Không | - | - | - | - | 1 | You cannot link the order item %(order_id)s - %(product_id)s to this task because it is a re-invoiced expense. | - |

### `_check_task_stage_id`
Decorator: `api.constrains('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:294 | Không | - | - | - | - | - | Need to move sub-tasks to Review, Completed or Cancel status; Need to move issues to Review, Completed or Cancel status | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:507 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_access_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:512 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_allow_next_stage_user`
Decorator: `api.depends_context('uid')`, `api.depends('allow_next_stage_user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:412 | Không | - | allow_next_stage_user | - | - | - | - | - |

### `_compute_allow_next_stage_user_ids`
Decorator: `api.depends('create_uid', 'user_ids', 'creator_id', 'creator_id.user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:377 | Không | - | allow_next_stage_user_ids | - | - | - | - | gọi mapped |

### `_compute_allow_timesheets`
Decorator: `api.depends('project_id.allow_timesheets')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:68 | Không | - | allow_timesheets | - | - | - | - | - |

### `_compute_assign_employee_ids`
Decorator: `api.depends('user_ids.employee_ids', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:28 | Không | - | assign_employee_ids | - | - | - | - | - |

### `_compute_blanket_order_count`
Decorator: `api.depends('blanket_order_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:156 | Không | - | blanket_order_count | - | - | - | - | - |

### `_compute_checklist_progress`
Decorator: `api.depends('checklist_task_item_ids.state', 'checklist_task_item_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_task_checklist | Tùy chỉnh Xboss | models/project_task.py:42 | Không | - | checklist_progress | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('project_id.company_id', 'parent_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:542 | Không | - | company_id | - | - | - | - | - |

### `_compute_date_deadline`
Decorator: `api.depends('date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:348 | Không | - | date_deadline | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/project_task.py:54 | Không | - | documentary_department_id | - | - | - | - | - |

### `_compute_dependent_tasks_count`
Decorator: `api.depends('dependent_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:449 | Không | - | dependent_tasks_count | - | - | - | - | - |

### `_compute_display_issue`
Decorator: `api.depends('count_done_issues', 'count_done_issues')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:309 | Không | - | display_issue | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('hr_timesheet_display_remaining_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:206 | Có | 0/1 | display_name | - | - | - | - | - |

### `_compute_display_parent_task_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:589 | Không | - | display_parent_task_button | - | - | - | - | - |

### `_compute_display_sale_order_button`
Decorator: `api.depends('sale_order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:965 | Không | - | display_sale_order_button | - | - | - | - | - |

### `_compute_due_warning`
Decorator: `api.depends('date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:204 | Không | - | due_warning | - | - | - | - | - |

### `_compute_effective_hours`
Decorator: `api.depends('timesheet_ids.unit_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:85 | Không | - | effective_hours | - | - | - | - | - |

### `_compute_elapsed`
Decorator: `api.depends('create_date', 'date_end', 'date_assign')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:479 | Không | - | working_days_close, working_days_open, working_hours_close, working_hours_open | - | - | - | - | - |

### `_compute_employee_ids`
Decorator: `api.depends('timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:33 | Không | - | employee_ids | - | 1 | - | - | - |

### `_compute_encode_uom_in_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:64 | Không | - | encode_uom_in_days | - | - | - | - | gọi _uom_in_days |

### `_compute_error`
Decorator: `api.depends('user_ids', 'team_id', 'team_id.member_ids', 'date_start', 'date_end', 'date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:264 | Không | - | is_error, text_error | - | - | - | - | - |

### `_compute_finished_status`
Decorator: `api.depends('stage_id', 'stage_id.state', 'date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:34 | Không | - | finished_status | - | - | - | - | - |

### `_compute_has_late_and_unreached_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1270 | Không | - | has_late_and_unreached_milestone | - | - | 1 | - | - |

### `_compute_has_multi_sol`
Decorator: `api.depends('timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:612 | Không | - | has_multi_sol | - | - | - | - | - |

### `_compute_involving_department`
Decorator: `api.depends('involving_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:55 | Không | - | associated_department_ids | - | - | - | - | - |

### `_compute_involving_employee_ids`
Decorator: `api.depends('employee_ids', 'assign_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:50 | Không | - | involving_employee_ids | - | - | - | - | - |

### `_compute_is_closed`
Decorator: `api.depends('stage_id', 'stage_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:47 | Không | - | is_closed | - | - | - | - | - |

### `_compute_is_project_map_empty`
Decorator: `api.depends('project_id.sale_line_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:607 | Không | - | is_project_map_empty | - | - | 1 | - | - |

### `_compute_is_state_readonly`
Decorator: `api.depends_context('uid')`, `api.depends('user_ids', 'project_id', 'project_id.user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:402 | Không | - | is_state_readonly | - | - | - | - | - |

### `_compute_level_tree`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:258 | Không | - | level_tree | - | - | - | - | - |

### `_compute_login_user_is_doing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:52 | Không | - | is_login_user_doing | - | - | - | - | gọi _prepare_employee_timesheet_line_domain |

### `_compute_maintenance_equipment_count`
Decorator: `api.depends('custom_maintenance_equipment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_equipments_maintenance_request | Tùy chỉnh Xboss | models/project_task.py:48 | Không | - | maintenance_equipment_count | - | - | - | - | - |

### `_compute_material_requisition_count`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:161 | Không | - | material_requisition_count | - | - | - | - | - |

### `_compute_meeting`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/task.py:11 | Không | - | meeting_count | - | - | - | - | - |

### `_compute_milestone_id`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1265 | Không | - | milestone_id | - | - | - | - | - |

### `_compute_notes_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:100 | Không | - | notes_count | - | - | - | - | - |

### `_compute_over_date`
Decorator: `api.depends('percent_done', 'planned_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:157 | Không | - | is_nearly_dateline, is_over_dateline | - | - | - | - | - |

### `_compute_personal_stage_id`
Decorator: `api.depends_context('uid')`, `api.depends('user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:345 | Không | - | personal_stage_id | - | - | - | - | - |

### `_compute_personal_stage_type_id`
Decorator: `api.depends('personal_stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:353 | Không | - | personal_stage_type_id | - | - | - | - | - |

### `_compute_planned_date_begin`
Decorator: `api.depends('planned_date_begin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:33 | Không | - | planned_date_begin_formatted | - | - | - | - | - |

### `_compute_planned_duration_days`
Decorator: `api.depends('planned_date_begin', 'planned_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_operation | Tùy chỉnh Xboss | models/project_task.py:14 | Không | - | planned_duration_days | - | - | - | - | - |

### `_compute_portal_user_names`
Decorator: `api.depends('user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:559 | Không | - | portal_user_names | - | - | - | - | - |

### `_compute_progress_checklist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:341 | Không | - | progress_checklist | - | - | - | - | - |

### `_compute_progress_hours`
Decorator: `api.depends('effective_hours', 'subtask_effective_hours', 'allocated_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:96 | Không | - | overtime, progress | - | - | - | - | - |

### `_compute_readonly_done_date`
Decorator: `api.depends('create_uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:418 | Không | - | is_readonly_done_date | - | - | - | - | - |

### `_compute_recurrence_preview`
Decorator: `api.depends('is_recurrent', 'recurrence_interval', 'recurrence_unit', 'recurrence_start_date', 'recurs_on_sun', 'recurs_on_mon', 'recurs_on_tue', 'recurs_on_wed', 'recurs_on_thu', 'recurs_on_fri', 'recurs_on_sat', 'recurrence_end_type', 'recurrence_end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:144 | Không | - | recurrence_preview | - | - | - | - | - |

### `_compute_recurring_count`
Decorator: `api.depends('recurrence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:440 | Không | - | recurring_count | - | - | - | - | - |

### `_compute_remaing_duration`
Decorator: `api.depends('date_deadline', 'date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:237 | Không | - | remaining_duration | - | - | - | - | - |

### `_compute_remaining_hours`
Decorator: `api.depends('effective_hours', 'subtask_effective_hours', 'allocated_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:127 | Không | - | remaining_hours | - | - | - | - | - |

### `_compute_remaining_hours_percentage`
Decorator: `api.depends('allocated_hours', 'remaining_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:107 | Không | - | remaining_hours_percentage | - | - | - | - | - |

### `_compute_remaining_hours_so`
Decorator: `api.depends('sale_line_id', 'timesheet_ids', 'timesheet_ids.unit_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:570 | Không | - | remaining_hours_so | - | - | - | - | ref uom.product_uom_hour |

### `_compute_repeat`
Decorator: `api.depends('recurring_task')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:421 | Không | - | - | - | - | 1 | - | gọi _get_recurrence_fields,default_get |

### `_compute_sale_order_id`
Decorator: `api.depends('sale_line_id', 'project_id', 'partner_id.commercial_partner_id', 'allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:918 | Không | - | sale_order_id | - | - | - | - | - |

### `_compute_slipped_vs_baseline`
Decorator: `api.depends('planned_date_end', 'baselines.planned_date_begin', 'baselines.planned_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:182 | Không | - | is_slipped_vs_baseline | - | - | - | - | - |

### `_compute_stage_id`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:549 | Không | - | stage_id | - | - | - | - | - |

### `_compute_start_moment`
Decorator: `api.depends_context('all_wip_timesheet')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:79 | Không | - | start_moment | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('stage_id', 'depend_on_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:301 | Không | - | state | - | - | - | - | - |

### `_compute_stock_picking_moves`
Decorator: `api.depends('picking_ids.requisition_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:89 | Không | - | move_ids | - | - | - | - | - |

### `_compute_subcontractor_contract_id`
Decorator: `api.depends('subcontractor_contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:166 | Không | - | subcontractor_contract_id | - | - | - | - | - |

### `_compute_subtask_allocated_hours`
Decorator: `api.depends('child_ids.allocated_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:519 | Không | - | subtask_allocated_hours | - | - | - | - | - |

### `_compute_subtask_count`
Decorator: `api.depends('child_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:524 | Không | - | closed_subtask_count, subtask_count | - | - | - | - | - |

### `_compute_subtask_done_count`
Decorator: `api.depends('child_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:426 | Không | - | subtask_done_count | - | - | - | - | - |

### `_compute_subtask_effective_hours`
Decorator: `api.depends('child_ids.effective_hours', 'child_ids.subtask_effective_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:140 | Không | - | subtask_effective_hours | - | - | - | - | - |

### `_compute_task_deliverable_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_task.py:11 | Không | - | task_deliverable_count | - | - | - | - | - |

### `_compute_task_to_invoice`
Decorator: `api.depends('sale_order_id.invoice_status', 'sale_order_id.order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1055 | Không | - | task_to_invoice | - | - | - | - | - |

### `_compute_timesheet_wip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:38 | Không | - | timesheet_wip | - | - | 1 | - | gọi _get_wip_timesheet_line_domain |

### `_compute_total_amount_including_tax`
Decorator: `api.depends('contract_value', 'tax_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:151 | Không | - | total_amount_including_tax | - | - | - | - | - |

### `_compute_total_hours_spent`
Decorator: `api.depends('effective_hours', 'subtask_effective_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:135 | Không | - | total_hours_spent | - | - | - | - | - |

### `_compute_transmittal_documents`
Decorator: `api.depends('transmittion_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | transmittals_communication_document | Tùy chỉnh Xboss | models/project.py:48 | Không | - | transmittal_document_count | - | - | - | - | - |

### `_compute_user_ids_domain`
Decorator: `api.depends_context('uid')`, `api.depends('members')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project | Tùy chỉnh Xboss | models/project.py:71 | Không | - | user_ids_domain | - | - | - | - | - |

### `_compute_wbs_sort_key`
Decorator: `api.depends('wbs_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:601 | Không | - | wbs_sort_key | - | - | - | - | gọi _build_wbs_sort_key |

### `_convert_hours_to_days`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:265 | Không | - | - | - | - | - | - | ref uom.product_uom_hour,uom.product_uom_day |

### `_create_contract_line_from_sale_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_contract_lines | Tùy chỉnh Xboss | models/project_task.py:22 | Không | - | - | - | - | - | - | - |

### `_create_subcontractor_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:200 | Không | - | is_created, product_qty, purchase_order_id, purchase_order_line_id | tạo purchase.order; tạo purchase.order.line | - | - | - | gọi write |

### `_creation_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1375 | Không | - | - | - | - | - | - | ref project.mt_task_new |

### `_cron_generate_recurring_tasks`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:96 | Không | - | last_recurrence_date | tạo ? | - | - | - | gọi create |

### `_default_company_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:108 | Không | - | - | - | - | - | - | - |

### `_default_personal_stage_type_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:99 | Không | - | - | - | - | - | - | - |

### `_default_user_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:104 | Không | - | - | - | - | - | - | - |

### `_domain_sale_line_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:875 | Không | - | - | - | - | - | - | - |

### `_ensure_company_consistency_with_partner`
Decorator: `api.constrains('company_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:281 | Không | - | - | - | - | - | The task and the associated partner must be linked to the same company. | - |

### `_ensure_fields_are_accessible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:813 | Không | - | - | - | - | - | - | - |

### `_ensure_fields_write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:794 | Không | - | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `_ensure_personal_stages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1451 | Không | - | - | tạo ? | - | 1 | - | - |

### `_ensure_portal_user_can_write`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:896 | Không | - | - | - | - | - | You have not write access of %s field. | - |

### `_ensure_sale_order_linked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:987 | Không | - | - | - | - | 1 | - | - |

### `_extract_allocated_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:156 | Không | - | allocated_hours, display_name | - | - | - | - | gọi _get_group_pattern |

### `_extract_priority`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:639 | Không | - | display_name, priority | - | - | - | - | gọi _get_group_pattern |

### `_extract_tags_and_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:615 | Không | - | display_name, tag_ids, user_ids | tạo ? | - | - | - | gọi _get_group_pattern |

### `_generate_wbs_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:538 | Không | - | wbs_number | - | - | - | - | - |

### `_get_all_subtasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1548 | Không | - | - | - | - | - | - | gọi _get_subtask_ids_per_task_id |

### `_get_attachments_search_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:468 | Không | - | - | - | - | - | - | - |

### `_get_default_personal_stage_create_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:366 | Không | - | - | - | - | - | - | - |

### `_get_default_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:91 | Không | - | - | - | - | - | - | gọi stage_find |

### `_get_domain_partner_as_internal_user`
Decorator: `api.depends('is_internal_project')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:137 | Không | - | _domain_partner_as_internal_user | - | - | 1 | - | - |

### `_get_groups_patterns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:607 | Không | - | - | - | - | - | - | gọi _prepare_pattern_groups |

### `_get_last_sol_of_customer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:616 | Không | - | - | - | - | - | - | - |

### `_get_main_responsible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:567 | Không | - | - | - | - | - | - | - |

### `_get_material_plan_export_content`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:283 | Không | - | - | - | - | - | - | gọi _material_plan_product_lines |

### `_get_multi_level_control_task_receivers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:570 | Không | - | - | - | - | - | - | gọi _get_main_responsible |

### `_get_next_recurrence_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:65 | Không | - | - | - | - | - | - | - |

### `_get_portal_sudo_context`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:853 | Không | - | - | - | - | - | - | - |

### `_get_portal_sudo_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:835 | Không | - | - | - | - | - | - | - |

### `_get_recurrence_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:412 | Không | - | - | - | - | - | - | - |

### `_get_recurrence_start_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:41 | Không | - | - | - | - | - | - | - |

### `_get_report_candidate_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_report | Tùy chỉnh Xboss | models/project_task.py:92 | Không | - | - | - | - | - | - | gọi _get_report_period |

### `_get_report_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_report | Tùy chỉnh Xboss | models/project_task.py:77 | Không | - | - | - | - | - | - | - |

### `_get_root_task_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:548 | Không | - | - | - | - | - | - | - |

### `_get_sort_wbs_function`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:605 | Không | - | - | - | - | - | - | - |

### `_get_subtask_ids_per_task_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1551 | Không | - | - | - | 1 | - | - | - |

### `_get_subtasks_recursively`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1589 | Không | - | - | - | - | - | - | - |

### `_get_task_analytic_account_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1771 | Không | - | - | - | - | - | - | - |

### `_get_wip_timesheet_line_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:131 | Không | - | - | - | - | - | - | - |

### `_group_expand_sales_order`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:907 | Không | - | - | - | - | - | - | gọi _search_on_comodel |

### `_import_material_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:380 | Không | - | analytic_distribution, material_task_id, product_id, sequence | tạo material.plan | - | - | The file could not be imported: - %s | gọi _material_plan_job_cost_sheet,_parse_material_plan_rows,_prepare_material_plan_import_vals |

### `_inverse_display_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:650 | Không | - | name | - | - | - | - | - |

### `_inverse_personal_stage_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:357 | Không | - | - | - | - | - | - | - |

### `_inverse_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:337 | Không | - | - | - | - | - | - | - |

### `_inverse_subcontractor_contract_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:170 | Không | - | subcontractor_contract_ids | - | - | - | - | - |

### `_is_recurrence_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:434 | Không | - | - | - | - | - | - | - |

### `_load_records_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:910 | Có | 1/1 | - | - | - | - | - | gọi _get_recurrence_fields,default_get |

### `_mail_get_message_subtypes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1395 | Có | 0/3 | - | - | - | - | - | ref project.mt_task_rating,project.mt_task_waiting |

### `_material_plan_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:271 | Không | - | - | - | - | - | - | - |

### `_material_plan_product_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:279 | Không | - | - | - | - | - | - | - |

### `_message_auto_subscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1341 | Có | 1/0 | - | - | - | - | - | - |

### `_message_get_suggested_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1508 | Có | 0/2 | - | - | - | - | - | - |

### `_message_post_after_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1526 | Có | 2/0 | description, displayed_image_id | - | - | - | - | gọi _creation_subtype |

### `_notify_by_email_get_headers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1516 | Có | 0/3 | - | - | - | - | - | - |

### `_notify_by_email_prepare_rendering_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1300 | Có | 0/2 | - | - | - | - | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1407 | Có | 0/9 | - | - | - | - | - | ref project.group_project_user |

### `_notify_get_reply_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1442 | Có | 3/1 | - | - | - | 1 | - | - |

### `_onchange_checkdate_finished`
Decorator: `api.onchange('date_finished')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_stage_state | Tùy chỉnh Xboss | models/project_task.py:52 | Không | - | date_finished | - | - | - | - | - |

### `_onchange_checklist_items`
Decorator: `api.onchange('checklist_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_task_checklist | Tùy chỉnh Xboss | models/project_task.py:21 | Không | - | checklist_task_item_ids | - | - | - | - | - |

### `_onchange_constraint_type`
Decorator: `api.onchange('constraint_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:299 | Không | - | constraint_date | - | - | - | - | - |

### `_onchange_miscellaneous`
Decorator: `api.onchange('date_finished', 'planned_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:198 | Không | - | miscellaneous | - | - | - | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('sale_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1076 | Không | - | partner_id | - | - | - | - | - |

### `_onchange_recurring_task`
Decorator: `api.onchange('recurring_task')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | concept_recurring_task_gen | Tùy chỉnh Xboss | models/project_task.py:45 | Không | - | is_recurrent | - | - | - | - | - |

### `_onchange_task_company`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:537 | Không | - | project_id | - | - | - | - | - |

### `_parse_material_plan_rows`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:326 | Không | - | - | - | - | - | Please upload a file.; Unsupported file type. Please use the XLSX file produced by Export.; openpyxl is required to import Excel files.; The file is empty.; Missing required columns: %s; The file "%s" | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | populate/project.py:109 | Có | 0/2 | - | - | - | - | - | gọi _populate_set_children_tasks |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | populate/project.py:62 | Không | - | - | - | - | - | - | - |

### `_populate_missing_personal_stages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:377 | Không | - | stage_id | tạo project.task.type | - | 4 | - | - |

### `_populate_set_children_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | populate/project.py:115 | Không | - | parent_id | - | - | - | - | - |

### `_portal_get_parent_hash_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:663 | Không | - | - | - | - | - | - | - |

### `_prepare_blanket_order_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:545 | Không | - | - | - | - | - | - | - |

### `_prepare_blanket_order_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:561 | Không | - | user_id | tạo ? | - | - | - | gọi _blanket_order_vendor,_material_plan_product_lines,_prepare_blanket_order_line_vals |

### `_prepare_employee_timesheet_line_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:111 | Không | - | - | - | - | - | - | - |

### `_prepare_material_plan_import_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:365 | Không | - | custom_material_job_id, product_uom, product_uom_qty, schedule_date | - | - | - | - | - |

### `_rating_apply_get_default_subtype_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1751 | Không | - | - | - | - | - | - | - |

### `_rating_get_operator`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1757 | Không | - | - | - | - | - | - | - |

### `_rating_get_parent_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1754 | Không | - | - | - | - | - | - | - |

### `_read_group_check_field_access_rights`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:867 | Có | 0/1 | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `_read_group_personal_stage_type_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:123 | Không | - | - | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:114 | Không | - | - | - | - | - | - | - |

### `_reorder_for_gantt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:615 | Không | - | - | - | - | - | - | gọi _get_sort_wbs_function |

### `_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:872 | Có | 2/0 | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `_search_allow_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:72 | Không | - | - | - | - | 1 | - | - |

### `_search_assign_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:59 | Không | - | - | - | - | - | - | - |

### `_search_department_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:97 | Không | - | - | - | - | - | - | - |

### `_search_due_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:147 | Không | - | - | - | - | - | - | - |

### `_search_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:71 | Không | - | - | - | - | - | - | - |

### `_search_has_late_and_unreached_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1282 | Không | - | - | - | - | - | The search does not support the %s operator or %s value. | - |

### `_search_involving_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_task.py:84 | Không | - | - | - | - | - | - | - |

### `_search_on_comodel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1204 | Không | - | - | - | - | - | - | - |

### `_search_personal_stage_type_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:362 | Không | - | - | - | - | - | - | - |

### `_search_portal_user_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:576 | Không | - | - | - | - | - | Not Implemented. | - |

### `_search_remaining_hours_percentage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:114 | Không | - | - | - | - | - | This operator %s is not supported in this search method. | - |

### `_search_remaining_hours_so`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:590 | Không | - | - | - | - | - | - | - |

### `_search_task_to_invoice`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1063 | Không | - | - | - | - | - | - | - |

### `_search_timesheet_wip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:19 | Không | - | - | - | - | 1 | Operation not supported | - |

### `_send_mail_to_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:682 | Không | - | - | - | - | - | - | send_mail |

### `_send_task_rating_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1728 | Không | - | - | - | - | - | - | - |

### `_set_stage_on_project_from_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:901 | Không | - | type_ids | - | - | - | - | - |

### `_task_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_risk_management | Tùy chỉnh Xboss | models/project_project.py:41 | Không | - | task_count_risk | - | - | - | - | - |

### `_task_message_auto_subscribe_notify`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1311 | Không | - | - | - | - | 1 | - | message_notify |

### `_unlink_assigned_resources`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:220 | Không | - | - | - | - | - | - | - |

### `_unlink_except_contains_entries`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:243 | Không | - | - | - | - | 1 | - | ref hr_timesheet.timesheet_action_task |

### `_unsubscribe_portal_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1765 | Không | - | - | - | - | - | - | gọi message_unsubscribe |

### `_uom_in_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:61 | Không | - | - | - | - | - | - | ref uom.product_uom_day |

### `_update_sale_order_task_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_contract_lines | Tùy chỉnh Xboss | models/project_task.py:61 | Không | - | - | - | - | - | - | - |

### `action_assign_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_documentary | Tùy chỉnh Xboss | models/project_task.py:76 | Không | - | - | - | - | - | - | - |

### `action_convert_to_subtask`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1704 | Không | - | - | - | - | - | - | ref project.project_task_convert_to_subtask_view_form; mở ir.actions.client,project.task |

### `action_create_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:247 | Không | - | - | - | - | - | Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material. | - |

### `action_create_purchase_bo`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:585 | Không | - | context, res_id, views | tạo purchase.requisition | - | - | There is no material planning line to put on a blanket order.; Can't create a new Blanket Order with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material. | gọi _blanket_order_vendor,_material_plan_product_lines,_prepare_blanket_order_vals |

### `action_create_subcontractor_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:236 | Không | - | - | - | - | - | Please select a subcontractor first. | ref purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase,purchase_subcontractor_contract_odoo.purchase_order_form_inherit_sub_contract; gọi _create_subcontractor_contract |

### `action_dependent_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1662 | Không | - | - | - | - | - | - | - |

### `action_expense_sheets_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_work_order_expense | Tùy chỉnh Xboss | models/task.py:21 | Không | - | - | - | - | - | - | - |

### `action_expense_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_work_order_expense | Tùy chỉnh Xboss | models/task.py:12 | Không | - | - | - | - | - | - | - |

### `action_export_material_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:309 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_fetch_ab_contract_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_contract_lines | Tùy chỉnh Xboss | models/project_task.py:34 | Không | - | - | tạo custom.contract.lines | - | - | Please select a Customer Contract first on the job order. | gọi _create_contract_line_from_sale_line |

### `action_fetch_job_cost_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:193 | Không | - | - | - | - | - | - | - |

### `action_generate_multi_level_control_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:661 | Không | - | parent_id | - | - | 1 | Task already have parent task | gọi _get_multi_level_control_task_receivers,copy,write |

### `action_jobordertransmittal_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | transmittals_communication_document | Tùy chỉnh Xboss | models/project.py:53 | Không | - | - | - | - | - | - | - |

### `action_open_blanket_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:623 | Không | - | context | - | - | - | - | - |

### `action_open_construction_task_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/project_task.py:28 | Không | - | - | - | - | - | - | - |

### `action_open_import_material_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:318 | Không | - | - | - | - | - | - | - |

### `action_open_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:256 | Không | - | context | - | - | - | - | - |

### `action_open_office_documentary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/project_task.py:15 | Không | - | - | - | - | - | - | - |

### `action_open_parent_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1595 | Không | - | - | - | - | - | - | mở project.task |

### `action_open_ratings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1689 | Không | - | - | - | - | - | - | ref project.rating_rating_view_form_project |

### `action_open_scrap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_waste_management | Tùy chỉnh Xboss | models/project.py:16 | Không | - | - | - | - | - | - | - |

### `action_open_stock_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_waste_management | Tùy chỉnh Xboss | models/project.py:24 | Không | - | - | - | - | - | - | - |

### `action_open_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1632 | Không | - | - | - | - | - | - | mở project.task |

### `action_open_task_deliverable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_task.py:20 | Không | - | - | - | - | - | No contract found for this task. | ref xmlid |

### `action_open_task_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_report | Tùy chỉnh Xboss | models/project_task.py:115 | Không | - | - | tạo ? | - | - | - | gọi _get_report_candidate_tasks |

### `action_project_sharing_open_subtasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1646 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_project_sharing_open_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1641 | Không | - | - | - | - | - | - | ref project.project_sharing_project_task_view_form; gọi action_open_task |

### `action_project_sharing_view_parent_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1605 | Không | - | - | - | - | - | - | ref project.project_sharing_project_task_view_search,project.project_sharing_project_task_view_form; mở ir.actions.act_url |

### `action_project_sharing_view_so`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1040 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_recurring_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1679 | Không | - | - | - | - | - | - | mở project.task |

### `action_redirect_to_project_task_form`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1783 | Không | - | - | - | - | - | - | ref project.action_view_my_task; mở ir.actions.act_url |

### `action_resend_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:689 | Không | - | - | - | - | - | No email template found | gọi _send_mail_to_task |

### `action_show_project_issue_2`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:648 | Không | - | create | - | - | - | - | ref cc1_project.project_issue_wizard; gọi action_show_project_issue |

### `action_start`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:194 | Không | - | - | tạo account.analytic.line | - | - | It is not allowed to log timesheet on task in an archived project. Please have the project unarchived first.; It is not allowed to log timesheet on an archived task. Please have the task unarchived fi | gọi _check_not_allow_log_multi_timesheet,_check_not_allow_timesheet |

### `action_stop`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:212 | Không | - | unit_amount | - | - | - | The start date and end date of the timesheet log must be on the same day for the timesheet recording to be stopped. You cannot stop the process now due to this reason.  Please input manually the missi | gọi _get_wip_timesheet_line_domain |

### `action_taskmaintenance_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_maintenance_equipment | Tùy chỉnh Xboss | models/project.py:64 | Không | - | - | - | - | - | - | gọi mapped |

### `action_unlink_recurrence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1700 | Không | - | - | - | - | - | - | - |

### `action_view_maintenance_equipment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_equipments_maintenance_request | Tùy chỉnh Xboss | models/project_task.py:53 | Không | - | - | - | - | - | - | - |

### `action_view_maintenance_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_equipments_maintenance_request | Tùy chỉnh Xboss | models/project_task.py:67 | Không | - | - | - | - | - | - | - |

### `action_view_rfi_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/project_task.py:32 | Không | - | - | - | - | - | - | - |

### `action_view_so`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:1024 | Không | - | - | - | - | - | - | gọi _get_action_view_so_ids |

### `action_view_subtask_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_task.py:165 | Không | - | context, display_name, domain, views | - | - | - | - | ref hr_timesheet.view_hr_timesheet_line_graph_by_employee |

### `action_view_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_risk_management | Tùy chỉnh Xboss | models/project_project.py:70 | Không | - | - | - | - | - | - | - |

### `assigned_resources_by_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:240 | Không | - | - | tạo ? | - | - | - | - |

### `attachment_projecttree_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_contracting_document | Tùy chỉnh Xboss | models/project.py:23 | Không | - | - | - | - | - | - | mở ir.attachment |

### `compute_attached_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_contracting_document | Tùy chỉnh Xboss | models/project.py:15 | Không | - | doc_count | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:889 | Có | 0/2 | - | - | - | - | - | - |

### `create_a_google_drawing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_drawing_construction_contracting | Tùy chỉnh Xboss | models/project_task.py:16 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `create_quotation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | machine_repair_management | Tùy chỉnh Xboss | models/ticket_task.py:47 | Không | - | domain | tạo sale.order; tạo sale.order.line | - | 1 | Please add Estimation detail to create quotation!; Product not defined on Estimation Repair Lines! | - |

### `custom_action_task_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project.py:23 | Không | - | - | - | - | - | - | - |

### `email_split`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1460 | Không | - | - | - | - | - | - | gọi mapped |

### `fields_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:740 | Có | 0/6 | - | - | - | - | - | - |

### `filtered_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:884 | Có | 2/0 | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `gantt_check_access`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:282 | Không | - | - | - | - | - | - | - |

### `get_all_related_job_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_task.py:179 | Không | - | - | - | - | - | - | - |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:697 | Có | 4/0 | - | - | - | - | - | - |

### `get_report_field_config`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_report | Tùy chỉnh Xboss | models/project_task.py:63 | Không | - | - | - | - | - | - | - |

### `get_tz`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:140 | Không | - | - | - | - | - | - | nuốt lỗi |

### `get_unusual_days`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1776 | Không | - | - | - | - | - | - | - |

### `is_blocked_by_dependences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:334 | Không | - | - | - | - | - | - | - |

### `mapped`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:877 | Có | 1/0 | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1467 | Có | 7/4 | - | tạo res.partner | - | - | - | - |

### `message_subscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:395 | Có | 0/1 | - | - | - | 1 | - | - |

### `message_unsubscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project_task.py:188 | Có | 2/0 | - | - | - | 2 | - | - |

### `message_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1501 | Có | 3/0 | - | - | - | - | - | gọi email_split,message_subscribe |

### `onchange_project_type`
Decorator: `api.onchange('project_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:315 | Không | - | project_id, project_type | - | - | - | Not found project with other task type! | - |

### `onchange_task`
Decorator: `api.onchange('task_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/note.py:12 | Không | - | custom_note_project_id | - | - | - | - | - |

### `open_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_task.py:210 | Không | - | - | - | - | - | - | mở project.task |

### `project_issue_task_move_next_stage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_issue | Tùy chỉnh Xboss | models/project_task.py:33 | Không | - | stage_id | - | - | - | - | gọi get_next_stage_id,write |

### `project_task_forward`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:437 | Không | - | creator_id, item, name, parent_id | - | - | - | - | - |

### `project_task_forward_create_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:489 | Không | - | datas, res_id | tạo ir.attachment | - | - | - | - |

### `rating_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1741 | Có | 0/2 | state | - | - | - | - | gọi write |

### `read`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:862 | Có | 1/0 | - | - | - | - | - | gọi _ensure_fields_are_accessible |

### `read_group`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:1791 | Có | 0/1 | - | - | - | - | - | - |

### `show_changeorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/project_task.py:11 | Không | - | domain | - | - | - | - | - |

### `show_inspection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_inspection | Tùy chỉnh Xboss | models/job_order.py:14 | Không | - | - | - | - | - | - | gọi mapped |

### `show_instruction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_card_instruction | Tùy chỉnh Xboss | models/project_task.py:16 | Không | - | domain | - | - | - | - | - |

### `show_jobcost_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/task.py:22 | Không | - | domain | - | - | - | - | - |

### `show_project_task_forward`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_task.py:626 | Không | - | context, project_task_forward_signal, views | - | - | - | - | ref project.view_task_form2,project.action_view_task |

### `show_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_subcontracting | Tùy chỉnh Xboss | models/project_task.py:37 | Không | - | domain | - | - | 1 | - | ref purchase.purchase_rfq |

### `show_quotation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | machine_repair_management | Tùy chỉnh Xboss | models/ticket_task.py:37 | Không | - | domain | - | - | - | - | - |

### `show_subcontractor_jobs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_order_subcontracting | Tùy chỉnh Xboss | models/project_task.py:45 | Không | - | domain | - | - | 1 | - | ref job_order_subcontracting.action_subcontractor_job |

### `stage_find`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_task.py:715 | Không | - | - | - | - | - | - | gọi mapped |

### `total_stock_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:96 | Không | - | stock_moves_count | - | - | - | - | - |

### `view_notes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:178 | Không | - | domain | - | - | - | - | - |

### `view_repair_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_repair | Tùy chỉnh Xboss | models/project.py:9 | Không | - | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_project | models/project_task.py:45 | `Task` | `default_get` | `default_get` | project.task |
| hrr4_documentary | models/project_task.py:36 | `Task` | `default_get` | `default_get` | project.task |
| xb_job_costing_management | models/project_task.py:116 | `odoo_job_costing_management_ProjectTask` | `create` | `create` | project.task |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| project_sharing_project_task_action | Project Sharing | kanban,tree,form | [('project_id', '=', active_id), ('display_in_project', '=', True)] | - | project |
| project_sharing_project_task_action_sub_task | Sub-tasks | tree,kanban,form | [('id', 'child_of', active_id), ('id', '!=', active_id)] | {'default_parent_id': active_id} | project |
| act_project_project_2_project_task_all | Tasks | kanban,tree,form,calendar,pivot,graph,activity | [('project_id', '=', active_id), ('display_in_project', '=', True)] | {                 'active_model': 'project.project',                 'default_project_id': active_id,                 'show_project_update': True,                 'search_default_open_tasks': 1,       | project |
| project_task_action_sub_task | Sub-tasks | tree,kanban,form,calendar,pivot,graph,activity | [('id', 'child_of', active_id), ('id', '!=', active_id)] | {'show_project_update': False, 'default_parent_id': active_id} | project |
| action_view_task | Tasks | kanban,tree,form,calendar,pivot,graph,activity | [('project_id', '!=', False), ('display_in_project', '=', True)] | {'search_default_my_tasks': 1} | project |
| action_view_my_task | My Tasks | kanban,tree,form,calendar,pivot,graph,activity | [('user_ids', 'in', uid)] | {                 'search_default_open_tasks': 1,                 'all_task': 0,                 'default_user_ids': [(4, uid)],             } | project |
| action_view_all_task | All Tasks | tree,kanban,form,calendar,pivot,graph,activity | [('display_in_project', '=', True)] | {'search_default_open_tasks': 1, 'default_user_ids': [(4, uid)]} | project |
| project_task_action_from_partner | Tasks | kanban,tree,form | - | - | project |
| action_view_task_overpassed_draft | Overpassed Tasks | tree,form,calendar,graph,kanban | [('state', 'in', ['01_in_progress', '02_changes_requested', '03_approved', '04_waiting_normal']), ('date_deadline','<',time.strftime('%Y-%m-%d')), ('project_id', '!=', False), ('display_in_project', ' | - | project |
| dblc_proj | Project's tasks | tree,form,calendar,graph,kanban | [('project_id', '=', active_id), ('display_in_project', '=', True)] | {'project_id':active_id} | project |
| action_view_task_from_milestone | Tasks | kanban,tree,calendar,pivot,graph,activity,form | [('milestone_id', '=', active_id)] | {'default_milestone_id': active_id} | project |
| act_res_users_2_project_task_opened | Assigned Tasks | tree,form,calendar,graph | [('project_id', '!=', False), ('display_in_project', '=', True), ('user_ids', 'in', [active_id])] | {'default_user_ids': [(6, 0, [active_id])]} | project |
| action_phase_task_open | Project Task | kanban,tree,form | [('project_phase_id', '=', active_id)] | - | odoo_project_phases |
| action_project_task_incident | Risk Incidents | tree,form,calendar,graph,kanban | [('is_task_incident','=',True)] | {'default_is_task_incident': True} | project_risk_management |
| action_project_all_task_add | Tasks | tree,form,calendar,graph,kanban | [('is_task_incident','=',False)] | - | project_risk_management |
| open_gantt_pro | Gantt View Pro | BryntumGantt | - | - | bryntum_gantt |
| action_view_task_diagnosis | Diagnosys | kanban,tree,form,calendar,pivot,graph | [('task_type', '=', 'diagnosys')] | {'default_task_type': 'diagnosys'} | machine_repair_management |
| action_view_task_workorder | Work Orders | kanban,tree,form,calendar,pivot,graph | [('task_type', '=', 'work_order')] | {'default_task_type': 'work_order'} | machine_repair_management |
| action_view_job_orders | Job Orders | kanban,tree,form,calendar,pivot,graph | - | {'search_default_my_tasks': 1} | odoo_job_costing_management |
| action_project_note_note | Notes | kanban,tree,form | [('is_project','=',True),('user_ids', 'in', [uid]), ('project_id', '=', False), ('parent_id', '=', False)] | {'default_is_project': True} | odoo_job_costing_management |
| action_task_note_note | Notes | kanban,tree,form | [('is_task','=',True),('user_ids', 'in', [uid]), ('project_id', '=', False), ('parent_id', '=', False)] | {'default_is_task': True} | odoo_job_costing_management |
| action_view_task_subtask | Tasks | kanban,tree,form,calendar,pivot,graph | - | - | odoo_job_costing_management |
| action_subcontractor_job | Subcontractor Jobs | kanban,tree,form | [('is_subcontractor_joborder','=', True)] | {'default_is_subcontractor_joborder': True} | job_order_subcontracting |
| action_view_project_task | All Project Tasks | kanban,tree,form,calendar,pivot,graph,activity | [('project_type', '=', 'project_task')] | {'default_project_type': 'project_task','create': False} | cc1_project |
| action_view_my_task | My Tasks | tree,kanban,form,calendar,pivot,graph,activity | - | {'search_default_my_tasks': 1} | cc1_project |
| action_view_my_related_task | My Related Tasks | tree,kanban,form,calendar,pivot,graph,activity | - | {'search_default_my_related_tasks': 1} | cc1_project |
| task_action_forward_by_documentary | Sent a task | form | [] | {'default_user_ids': False} | cc1_document |
| project_task_template_job_form_action | Project Task Template | tree | - | {'create': False, 'edit': False, 'delete': False} | cc1_project_task_template |
| project_task_template_action | Project Task Template | tree,form | [('is_template_task', '=', True), ('active', '=', False)] | {'default_is_template_task': True, 'active_test': False} | cc1_project_task_template |
| action_view_documentary_task | Documentary Tasks | tree,form | [('office_documentary_id', '!=', False)] | {'search_default_my_tasks': 1, 'create': 0} | hrr4_documentary |
| action_assign_task_popup | Assignments | form | - | - | hrr4_documentary |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_project_management_all_tasks | All Tasks | - | - | project |
| menu_risk_managment_submenu_add | Risk Incidents | project_risk_management.menu_risk_type | - | project_risk_management |
| menu_project_submenu_task_add | Tasks | project_risk_management.menu_risk_projects_tasks | - | project_risk_management |
| menu_bryntum_gantt_pro | Gantt View Pro | project.menu_main_pm | project.group_project_user,project.group_project_manager,base.group_user | bryntum_gantt |
| menu_diagnosys_action | Machine Diagnosys | menu_machine_repair_support | - | machine_repair_management |
| menu_workorder_action | Machine WorkOrders | menu_machine_repair_support | - | machine_repair_management |
| menu_job_cost_order | Job Orders | menu_job_cost_orders | - | odoo_job_costing_management |
| notes_job_project_menu | Project Notes | menu_job_cost_project | - | odoo_job_costing_management |
| notes_job_cost_task_menu | Job Notes | menu_job_cost_orders | - | odoo_job_costing_management |
| notes_job_project_menu | Project Notes | menu_job_cost_project | - | odoo_job_costing_management |
| notes_job_cost_task_menu | Job Notes | menu_job_cost_orders | - | odoo_job_costing_management |
| menu_subcontrator_job | Subcontractor Jobs | odoo_job_costing_management.job_cost_sub_contractors | - | job_order_subcontracting |
| menu_project_task_assignment_tasks | Tasks Templates | menu_project_task_assignment_configuration | - | cc1_project_task_template |
| hrr4_documentary_task_menu | To Do | - | - | hrr4_documentary |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| timesheet_report_task | Timesheets | qweb-pdf | hr_timesheet.report_project_task_timesheet | - | hr_timesheet |
| print_note_report | Notes | qweb-pdf | odoo_job_costing_management.note_report_id | - | odoo_job_costing_management |
| task_report | Task Report | qweb-pdf | odoo_job_costing_management.task_report_id | - | odoo_job_costing_management |
| joborder_report | Task Report | qweb-pdf | job_workorder_website_request.joborder_report_id | - | job_workorder_website_request |
| report_action_subcontractor_joborder | Subcontracting Job Order | qweb-pdf | job_order_subcontracting_extend.subcontractor_job_order_report_template_custom | - | job_order_subcontracting_extend |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_generate_recurring_tasks | Project: Generate Recurring Tasks | 1 days | - | model._cron_generate_recurring_tasks() | concept_recurring_task_gen |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_view_my_task | menu view My Tasks | code | - | project |
| action_server_convert_to_subtask | Convert to Task/Sub-Task | code | project.model_project_task | project |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_data_project_task | Project: Request Acknowledgment | Reception of {{ object.name }} | - | - | project |
| rating_project_request_email_template | Project: Task Rating Request | {{ object.project_id.company_id.name or user.env.company.name }}: Satisfaction Survey | - | {{ object._rating_get_partner().id }} | project |
| update_task_email_template | Update Task | ${object.name or 'Task'} has updated | - | ${', '.join(object.message_follower_ids.mapped('partner_id').ids)} | xb_project |
| email_subcontractor_template | Sub Contractor Notification - Send by Email | New Sub Contractor Job: ${object.name} | ${object.partner_id.email} | - | job_order_subcontracting |
| email_subcontractor_template | Sub Contractor Notification - Send by Email | New Sub Contractor Job: {{object.name}} | {{object.partner_id.email}} | - | job_order_subcontracting |
| email_template_job_order_custom | Job Order - Send by Email | {{object.name}} - {{object.job_number}} | {{object.job_partner_email}} | - | job_workorder_website_request |
| email_template_job_order_custom | Job Order - Send by Email | ${object.name} - ${object.job_number} | ${object.job_partner_email} | - | job_workorder_website_request |
| email_template_job_order | Job Order - Send by Email | ${ctx['subject']} - (${ctx['job_number']}) | ${ctx['email']} | - | job_workorder_website_request |
| mau_mail_thong_bao_nhien_vu | Tác vụ: Thông báo nhiệm vụ | [TB] Nhiệm vụ: {{ object.name }} | - | {{ ','.join(filter(None, str(object.sudo().message_partner_ids.filtered('active')))) }} | cc1_project |
| mail_template_task_stage_update | Công việc - Thông báo cập nhật trạng thái | [Thông báo trạng thái] Công việc {{ object.name or '' }} đã cập nhật trạng thái | - | {{ object.user_ids.partner_id.ids }} | cc1_project |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| task_comp_rule | Project/Task: multi-company | [('company_id', 'in', company_ids + [False])] | - | - | project |
| task_visibility_rule | Project/Task: employees: follow required for follower-only projects | [             '\|',                 '&',                     ('project_id', '!=', False),                     '\|',                         ('project_id.privacy_visibility', '!=', 'followers'),        | ['base.group_user'] | - | project |
| project_manager_all_project_tasks_rule | Project/Task: project manager: see all tasks linked to a project or its own tasks | [             '\|', ('project_id', '!=', False),                  ('user_ids', 'in', user.id),         ] | ['project.group_project_manager'] | - | project |
| ir_rule_private_task | Project: See private tasks | [             ('project_id.privacy_visibility', '!=', 'followers'),             '\|', '\|', ('project_id', '!=', False),                       ('parent_id', '!=', False),                  ('user_ids', | ['project.group_project_user'] | - | project |
| project_task_rule_portal | Project/Task: portal users: (portal and following project) or (portal and following task) | [         ('project_id.privacy_visibility', '=', 'portal'),         ('active', '=', True),         '\|',             ('project_id.message_partner_ids', 'child_of', [user.partner_id.commercial_partner_ | ['base.group_portal'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | project |
| project_task_rule_portal_project_sharing | Project/Task: portal users: portal user can edit with project sharing feature | [             ('project_id.privacy_visibility', '=', 'portal'),             ('active', '=', True),             '\|',                 ('project_id.message_partner_ids', 'child_of', [user.partner_id.com | ['base.group_portal'] | {'read': 'False', 'write': 'True', 'create': 'True', 'unlink': 'False'} | project |
| project.task_visibility_rule | Project/Task: employees: follow required for follower-only projects | ['\|','\|','\|',('create_uid', '=', user.id),('user_ids', 'in', [user.id]),('project_id.user_id', '=' , user.id),('message_partner_ids', 'in', [user.partner_id.id]),('project_id.privacy_visibility', ' | ['base.group_user'] | - | xb_project |
| edit_project_member_rule | Edit project member rule | [(1, '=', 1)] | ['cc1_project.group_allow_edit_project_member'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_task_project_user_can_see_task_rule | Project User has can see task | ['\|','\|','\|','\|','\|',('tag_ids.name','=','HDSD'),('report_to_ids.user_ids','in',[user.id]),('user_ids','in',[user.id]),('supporter_ids.user_ids', 'in', [user.id]),('message_partner_ids', 'in', [u | ['project.group_project_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_task_project_user_full_rule_their_task | Project User has full rule in their task | ['\|', ('create_uid','=',user.id),('project_id.user_id', '=',user.id)] | ['project.group_project_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_project |
| project_task_supervisor_can_see_their_task_rule | Supervisor can see task | [('report_to_ids.user_ids','in',[user.id])] | ['cc1_project.group_project_supervisor'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_task_manager_can_see_all_task_rule | Manager can see all task | [(1, '=', 1)] | ['project.group_project_manager'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_task_administrator_rule | Administrator Rule | [(1, '=', 1)] | ['cc1_project.group_project_administrator'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_project |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| subcontractor.number.sequence | subcontractor.number.sequence | SUBCONTRACTOR/JOB/ | 5 | - | subcontractor_cost_lines |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | project |
| `base.group_user` | R--- | project |
| `base.group_portal` | R--- | project |
| `project.group_project_user` | RWC- | bryntum_gantt |
| `base.group_user` | RWC- | asset_mro_maintenance_management |
| `project.group_project_user` | RW-- | cc1_project |
| `project.group_project_manager` | RWCD | cc1_project |
| `cc1_project.group_project_supervisor` | RWC- | cc1_project |
| `cc1_project.group_project_administrator` | RWCD | cc1_project |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `mrp.base.group_user` | - | mrp.group_mrp_routings |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `cc1_project.group_project_supervisor` | Supervisor | base.group_user |
| `cc1_project.group_project_administrator` | Administrator | base.group_user |
| `cc1_project.group_allow_edit_project_member` | Allow Edit Project Members | - |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_project/models/project.py:109 update_date_end | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_hr_project/models/project_task.py:33 _compute_employee_ids | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_job_costing_management/models/project_task.py:636 task_to_jobcost_action | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | job_order_material_consumption/models/project_task.py:20 view_stock_moves | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_project/models/project_task.py:373 check_current_user | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | cc1_project/models/project_task.py:45 | Gán thay hàm Task.default_get = default_get: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hrr4_documentary/models/project_task.py:36 | Gán thay hàm Task.default_get = default_get: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_job_costing_management/models/project_task.py:116 | Gán thay hàm odoo_job_costing_management_ProjectTask.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | cc1_project/models/project_task.py:361 _track_subtype | Tham chiếu cứng: project.mt_task_new, cc1_project.mt_task_update, cc1_project.mt_task_update |
| env_ref | Trung bình | xb_hr_project/models/project_task.py:134 _get_view | Tham chiếu cứng: project.view_task_search_form |
| env_ref | Trung bình | xb_project/models/project.py:117 action_subtask | Tham chiếu cứng: project.project_task_action_sub_task |
| env_ref | Trung bình | xb_project_issue/models/project_task.py:15 action_show_project_issue | Tham chiếu cứng: xb_project_issue.project_issue_entry_act0 |
| silent_except | Trung bình | bryntum_gantt/models/project_task.py:140 get_tz | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_hr_timesheet_timer/models/project_task.py:19 _search_timesheet_wip | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_timer/models/project_task.py:38 _compute_timesheet_wip | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_timer/models/project_task.py:167 _check_not_allow_log_multi_timesheet | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_timer/models/project_task.py:188 message_unsubscribe | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_project_task_assign/models/project_task.py:21 open_next_stage | Tham chiếu cứng: xb_project_task_assign.task_assign_to_next_stage_view |
| sudo | Trung bình | machine_repair_management/models/ticket_task.py:47 create_quotation | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | job_order_subcontracting/models/project_task.py:37 show_purchase_order | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | job_order_subcontracting/models/project_task.py:37 show_purchase_order | Tham chiếu cứng: purchase.purchase_rfq |
| sudo | Trung bình | job_order_subcontracting/models/project_task.py:45 show_subcontractor_jobs | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | job_order_subcontracting/models/project_task.py:45 show_subcontractor_jobs | Tham chiếu cứng: job_order_subcontracting.action_subcontractor_job |
| sudo | Trung bình | cc1_project/models/project_task.py:137 _get_domain_partner_as_internal_user | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_project/models/project_task.py:626 show_project_task_forward | Tham chiếu cứng: project.view_task_form2, project.action_view_task |
| env_ref | Trung bình | cc1_project/models/project_task.py:648 action_show_project_issue_2 | Tham chiếu cứng: cc1_project.project_issue_wizard |
| sudo | Trung bình | cc1_project/models/project_task.py:661 action_generate_multi_level_control_task | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_project_issue/models/project_task.py:20 _check_and_auto_done_parent_task | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_job_costing_management/models/project_task.py:236 action_create_subcontractor_contract | Tham chiếu cứng: purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase, purchase_subcontractor_contract_odoo.purchase_order_form_inherit_sub_contract |
| env_ref | Trung bình | xb_job_deliverable/models/project_task.py:20 action_open_task_deliverable | Tham chiếu cứng: xmlid |
| stacked_overrides | Trung bình | create | 9 module Xboss lần lượt ghi đè hàm này (concept_recurring_task_gen, bryntum_gantt, odoo_job_costing_management, cc1_project, cc1_project_task_report, cc1_project_task_template...); chỉ bản cuối và các |
| stacked_overrides | Trung bình | write | 5 module Xboss lần lượt ghi đè hàm này (concept_recurring_task_gen, bryntum_gantt, xb_hr_timesheet_timer, cc1_project, job_order_contract_lines); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| sensitive_button_no_group | Trung bình | xb_task_checklist/views/project_task_views.xml project_task_progress_notebook | Nút To Do (reset_stage) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_project/views/cc1_project_task_view.xml cc1_all_in_one_project_task_form_view | Nút To Do (reset_stage) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_project_task_template/views/project_task_template_view.xml project_task_template_form_view | Nút To Do (reset_stage) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_order_subcontracting_extend/views/project_task_view.xml view_task_form2_inherit_subcontracting_jobcost_sheet_custom | Nút Cancel (action_cancel_custom) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_order_subcontracting_extend/views/project_task_view.xml view_task_form2_inherit_subcontracting_jobcost_sheet_custom | Nút Approve (action_approve_custom) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_order_subcontracting_extend/views/project_task_view.xml view_task_form2_inherit_subcontracting_jobcost_sheet_custom | Nút Reset to Draft (action_reset_to_draft_custom) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | subcontractor_cost_lines/views/project_task_inherited_view.xml custom_task_deliverable_add_field_inherited_view | Nút Cancel (action_cancel_custom) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | subcontractor_cost_lines/views/project_task_inherited_view.xml custom_task_deliverable_add_field_inherited_view | Nút Approve (action_approve_custom) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | subcontractor_cost_lines/views/project_task_inherited_view.xml custom_task_deliverable_add_field_inherited_view | Nút Reset to Draft (action_reset_to_draft_custom) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | concept_recurring_task_gen/models/project_task.py:31 | Trường last_recurrence_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project/models/project.py:59 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:55 | Trường duration không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:56 | Trường duration_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:59 | Trường parent_index không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:62 | Trường assigned_resources không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:65 | Trường baselines không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:69 | Trường segments không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:73 | Trường effort không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:74 | Trường budget không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:76 | Trường gantt_calendar_flex không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:80 | Trường scheduling_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:86 | Trường constraint_type không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:96 | Trường constraint_date không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:97 | Trường effort_driven không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:98 | Trường manually_scheduled không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:99 | Trường bryntum_rollup không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:100 | Trường wbs_value không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:101 | Trường is_nearly_dateline không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:102 | Trường is_over_dateline không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:103 | Trường is_slipped_vs_baseline không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:104 | Trường kpi_type không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:109 | Trường kpi_description không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:110 | Trường result_description không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:111 | Trường miscellaneous không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:119 | Trường owner không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:120 | Trường participant không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:121 | Trường project_closed không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_task.py:22 | Trường planned_date_begin_formatted không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/project.py:51 | Trường job_cost_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:109 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:124 | Trường stock_moves_count không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:139 | Trường notes_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_stage_state/models/project_task.py:8 | Trường finished_status không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_stage_state/models/project_task.py:9 | Trường is_closed không có trên view nào đã quét |
| field_not_on_view | Thấp | construction_maintenance_equipment/models/project.py:41 | Trường custom_maintenance_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | construction_maintenance_equipment/models/project.py:58 | Trường maintenance_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | job_equipments_maintenance_request/models/project_task.py:9 | Trường maintenance_equipment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | job_inspection/models/job_order.py:9 | Trường job_insp_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | job_order_subcontracting/models/project_task.py:20 | Trường subcontractor_id không có trên view nào đã quét |
| field_not_on_view | Thấp | transmittals_communication_document/models/project.py:36 | Trường transmittion_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:84 | Trường issue_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:90 | Trường is_error không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:92 | Trường text_error không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:95 | Trường parent_path không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:99 | Trường is_late không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project/models/project_task.py:111 | Trường wbs_sort_key không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_task_template/models/project_task.py:7 | Trường duty_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_mpp_project_import/models/project_extension.py:149 | Trường mpp_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/project_task.py:140 | Trường blanket_order_ids không có trên view nào đã quét |
| overrides_core | Thông tin | job_order_subcontracting/models/project_task.py:56 SELF_READABLE_FIELDS | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:131 _compute_analytic_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/project_task.py:184 _onchange_project_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | bryntum_gantt/models/project_task.py:231 _check_parent_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:225 _compute_attachment_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | bryntum_gantt/models/project_task.py:292 copy | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:503 default_get | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | concept_recurring_task_gen/models/project_task.py:53 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | bryntum_gantt/models/project_task.py:266 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | odoo_job_costing_management/models/task.py:155 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:525 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project_task_report/models/project_task.py:33 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project_task_template/models/project_task.py:10 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_documentary/models/project_task.py:63 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | subcontractor_cost_lines/models/project_task.py:20 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | job_order_contract_lines/models/project_task.py:49 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | concept_recurring_task_gen/models/project_task.py:59 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | bryntum_gantt/models/project_task.py:252 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_timesheet_timer/models/project_task.py:157 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:552 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | job_order_contract_lines/models/project_task.py:55 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project_issue/models/project_task.py:31 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project/models/project.py:109 update_date_end | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project/models/project.py:95 _message_auto_subscribe_followers | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project/models/project.py:84 _track_template | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/project_task.py:361 _track_subtype | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_project/models/project_task.py:134 _get_view | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | concept_recurring_task_gen/data/ir_cron_data.xml | Cron Project: Generate Recurring Tasks (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: xb_web_list_rowspan

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_subtask

- Điểm vào: action_subtask (hàm action_subtask)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project (models/project.py:117), Tùy chỉnh Xboss, không gọi super
  2. odoo_job_costing_management (models/task.py:187), Tùy chỉnh Xboss, gọi super
  3. cc1_project (models/project_task.py:352), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. project (models/project_task.py:924), Chuẩn Odoo, gọi super
  2. concept_recurring_task_gen (models/project_task.py:53), Tùy chỉnh Xboss, gọi super
  3. bryntum_gantt (models/project_task.py:266), Tùy chỉnh Xboss, gọi super
  4. odoo_job_costing_management (models/task.py:155), Tùy chỉnh Xboss, gọi super
  5. cc1_project (models/project_task.py:525), Tùy chỉnh Xboss, gọi super
  6. sale_project (models/project.py:1000), Chuẩn Odoo, gọi super
  7. cc1_project_task_report (models/project_task.py:33), Tùy chỉnh Xboss, gọi super
  8. cc1_project_task_template (models/project_task.py:10), Tùy chỉnh Xboss, gọi super
  9. hrr4_documentary (models/project_task.py:63), Tùy chỉnh Xboss, gọi super
  10. subcontractor_cost_lines (models/project_task.py:20), Tùy chỉnh Xboss, gọi super
  11. job_order_contract_lines (models/project_task.py:49), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: project.task.recurrence
- Hàm phụ được gọi: _ensure_fields_write; _get_portal_sudo_context; _get_portal_sudo_vals; _get_recurrence_fields; _task_message_auto_subscribe_notify; update_date_end; _assign_subcontractor_sequence
- Chạy quyền hệ thống (sudo) ở: project:924
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Next Stage

- Điểm vào: Next Stage (hàm open_next_stage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_task_assign (models/project_task.py:21), Tùy chỉnh Xboss, không gọi super
  2. xb_project_stage_state (models/project_task.py:27), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You can't change next stage for task %s
- Hàm phụ được gọi: get_next_stage_id; check_current_user
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Stock Moves

- Điểm vào: Stock Moves (hàm view_stock_moves)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/task.py:163), Tùy chỉnh Xboss, không gọi super
  2. job_order_material_consumption (models/project_task.py:20), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### task_to_jobcost_action

- Điểm vào: task_to_jobcost_action (hàm task_to_jobcost_action)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/project.py:57), Tùy chỉnh Xboss, không gọi super
  2. xb_job_costing_management (models/project_task.py:636), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Hàm phụ được gọi: mapped; get_all_related_job_cost
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_show_project_issue

- Điểm vào: action_show_project_issue (hàm action_show_project_issue)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_issue (models/project_task.py:15), Tùy chỉnh Xboss, không gọi super
  2. cc1_project (models/project_task.py:640), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Quotation

- Điểm vào: Create Quotation (hàm create_quotation)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. machine_repair_management (models/ticket_task.py:47), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: sale.order; sale.order.line
- Báo lỗi: Please add Estimation detail to create quotation!; Product not defined on Estimation Repair Lines!
- Chạy quyền hệ thống (sudo) ở: machine_repair_management:47
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Stop Timesheet Log

- Điểm vào: Stop Timesheet Log (hàm action_stop)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_timesheet_timer (models/project_task.py:212), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: The start date and end date of the timesheet log must be on the same day for the timesheet recording to be stopped. You cannot stop the process now due to this reason.

Please input manually the missing timesheet (start / end) on each corresponding day in order to stop it.
- Hàm phụ được gọi: _get_wip_timesheet_line_domain
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
