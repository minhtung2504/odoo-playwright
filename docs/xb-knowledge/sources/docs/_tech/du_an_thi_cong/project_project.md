# Hồ sơ kỹ thuật: `project.project`

Mô tả: Project  
Loại: model  
Kế thừa: `portal.mixin`, `mail.alias.mixin`, `rating.parent.mixin`, `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Project, _order=sequence, name, id

## Số liệu

- Trường: 160 (Xboss 86, chuẩn bị sửa 4)
- Hàm: 220 (ghi đè hàm chuẩn 5, ghi đè không gọi super 1)
- Nút: 64 (Xboss 54); báo cáo 2; cron 2; record rule 9
- Phát hiện: {'Cao': 2, 'Trung bình': 10, 'Thấp': 12, 'Thông tin': 9}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| project | Chuẩn Odoo | define | models/project_project.py:16 |
| project | Chuẩn Odoo | extend | populate/project.py:24 |
| hr_timesheet | Chuẩn Odoo | extend | models/project_project.py:8 |
| odoo_project_phases | Tùy chỉnh Xboss | extend | models/project.py:6 |
| project_account | Chuẩn Odoo | extend | models/project_project.py:12 |
| project_department | Tùy chỉnh Xboss | extend | models/project.py:16 |
| project_risk_management | Tùy chỉnh Xboss | extend | models/project_project.py:8 |
| project_role | Tùy chỉnh Xboss | extend | models/project_project.py:7 |
| project_sequence | Tùy chỉnh Xboss | extend | models/project_project.py:8 |
| website_construction_project_page | Tùy chỉnh Xboss | extend | models/project.py:8 |
| xb_project | Tùy chỉnh Xboss | extend | models/project.py:7 |
| xb_project_issue | Tùy chỉnh Xboss | extend | models/project_project.py:4 |
| bryntum_gantt | Tùy chỉnh Xboss | extend | models/project_project.py:6 |
| project_purchase | Chuẩn Odoo | extend | models/project_project.py:12 |
| xb_hr_project | Tùy chỉnh Xboss | extend | models/project_project.py:4 |
| xb_hr_timesheet_timer | Tùy chỉnh Xboss | extend | models/project.py:5 |
| xb_project_daily_log | Tùy chỉnh Xboss | extend | models/project_project.py:6 |
| xb_project_task_assign | Tùy chỉnh Xboss | extend | models/project.py:4 |
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | extend | models/project_project.py:6 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/project.py:6 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/project_job_cost.py:6 |
| xb_project_daily_log_qms | Tùy chỉnh Xboss | extend | models/project_project.py:6 |
| construction_contracting_change_order | Tùy chỉnh Xboss | extend | models/project.py:7 |
| construction_maintenance_equipment | Tùy chỉnh Xboss | extend | models/project.py:5 |
| job_costing_dashboard | Tùy chỉnh Xboss | extend | models/project.py:6 |
| job_costing_work_package | Tùy chỉnh Xboss | extend | models/project.py:7 |
| job_inspection | Tùy chỉnh Xboss | extend | models/project.py:6 |
| job_work_order_expense | Tùy chỉnh Xboss | extend | models/project.py:8 |
| job_workorder_website_request | Tùy chỉnh Xboss | extend | models/project_task.py:32 |
| project_meeting_minutes | Tùy chỉnh Xboss | extend | models/project.py:6 |
| transmittals_communication_document | Tùy chỉnh Xboss | extend | models/project.py:5 |
| cc1_project | Tùy chỉnh Xboss | extend | models/project_project.py:11 |
| project_creation_contract_change_order | Tùy chỉnh Xboss | extend | models/project_project.py:6 |
| sale_project | Chuẩn Odoo | extend | models/project.py:14 |
| cc1_project_issue | Tùy chỉnh Xboss | extend | models/project_project.py:3 |
| cc1_project_operation | Tùy chỉnh Xboss | extend | models/project_project.py:3 |
| sale_timesheet | Chuẩn Odoo | extend | models/project.py:14 |
| cc1_mpp_project_import | Tùy chỉnh Xboss | extend | models/project_extension.py:19 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/project.py:5 |
| hotfix_bryntum_gantt_2 | Tùy chỉnh Xboss | extend | models/project_project.py:5 |
| odoo_project_team | Tùy chỉnh Xboss | extend | models/project.py:5 |
| project_request_for_information | Tùy chỉnh Xboss | extend | models/project.py:5 |
| hotfix_cc1_project_operation | Tùy chỉnh Xboss | extend | models/project_project.py:3 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/project_project.py:5 |
| xb_cons_kpi_data | Tùy chỉnh Xboss | extend | models/project_project.py:4 |
| hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | extend | models/project_project.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn bị ghi đè | False | - | - | - | - | project:107 | project_sequence |
| - | `description` | Html | Chuẩn Odoo | - | - | - | - | - | project:108 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | project:109 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | project:111 | - |
| Customer | `partner_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_id` (lưu) | res.partner | project:112 | sale_project, sale_timesheet |
| Company | `company_id` | Many2one | Chuẩn bị ghi đè | - | False | lambda self: self.env.company | compute `_compute_company_id` (lưu) | res.company | project:113 | xb_job_costing_management |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | compute `_compute_currency_id` | res.currency | project:114 | - |
| Analytic Account | `analytic_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.analytic.account | project:115 | hr_timesheet |
| - | `analytic_account_balance` | Monetary | Chuẩn Odoo | - | - | - | related `analytic_account_id.balance` | - | project:121 | - |
| Members | `favorite_user_ids` | Many2many | Chuẩn Odoo | - | - | _get_default_favorite_user_ids | - | res.users | project:123 | - |
| Show Project on Dashboard | `is_favorite` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_favorite` | - | project:127 | - |
| Use Tasks as | `label_tasks` | Char | Chuẩn Odoo | - | - | lambda s: _('Tasks') | - | - | project:129 | - |
| Task Activities | `tasks` | One2many | Chuẩn Odoo | - | - | - | - | project.task | project:131 | - |
| Resource Calendar | `resource_calendar_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_project_resource_calendar_id` (lưu) | resource.calendar | project:132 | cc1_project_operation, hotfix_cc1_project_operation |
| Tasks Stages | `type_ids` | Many2many | Chuẩn Odoo | - | - | - | - | project.task.type | project:134 | - |
| Task Count | `task_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_task_count` | - | project:135 | - |
| Open Task Count | `open_task_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_task_count` | - | project:136 | - |
| Closed Task Count | `closed_task_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_task_count` | - | project:138 | - |
| Tasks | `task_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.task | project:139 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | project:141 | - |
| Project Manager | `user_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.user | - | res.users | project:142 | - |
| - | `alias_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | project:143 | - |
| Visibility | `privacy_visibility` | Selection | Chuẩn Odoo | True | - | portal | - | `followers` = Invited internal users (private); `employees` = All internal users; `portal` = Invited portal users and all internal users (public) | project:145 | - |
| Privacy Visibility Warning | `privacy_visibility_warning` | Char | Chuẩn Odoo | - | - | - | compute `_compute_privacy_visibility_warning` | - | project:163 | - |
| Access Instruction Message | `access_instruction_message` | Char | Chuẩn Odoo | - | - | - | compute `_compute_access_instruction_message` | - | project:164 | - |
| Number of documents attached | `doc_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_attached_docs_count` | - | project:165 | - |
| Start Date | `date_start` | Date | Chuẩn Odoo | - | - | - | - | - | project:166 | - |
| Expiration Date | `date` | Date | Chuẩn Odoo | - | - | - | - | - | project:167 | - |
| Task Dependencies | `allow_task_dependencies` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.user.has_group('project.group_project_task_dependencies') | - | - | project:169 | - |
| Milestones | `allow_milestones` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.user.has_group('project.group_project_milestone') | - | - | project:170 | - |
| Tags | `tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | project.tags | project:171 | - |
| Task Properties | `task_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | project:172 | - |
| Collaborators | `collaborator_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.collaborator | project:175 | - |
| # Collaborators | `collaborator_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_collaborator_count` | - | project:176 | - |
| - | `rating_request_deadline` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_rating_request_deadline` (lưu) | - | project:179 | - |
| Customer Ratings | `rating_active` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.user.has_group('project.group_project_rating') | - | - | project:180 | - |
| Allow Customer Ratings | `allow_rating` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.user.has_group('project.group_project_rating') | compute `_compute_allow_rating` | - | project:181 | - |
| Customer Ratings Status | `rating_status` | Selection | Chuẩn Odoo | True | - | stage | - | `stage` = when reaching a given stage; `periodic` = on a periodic basis | project:182 | - |
| Rating Frequency | `rating_status_period` | Selection | Chuẩn Odoo | True | - | monthly | - | `daily` = Daily; `weekly` = Weekly; `bimonthly` = Twice a Month; `monthly` = Once a Month; `quarterly` = Quarterly; `yearly` = Yearly | project:189 | - |
| Stage | `stage_id` | Many2one | Chuẩn Odoo | - | - | _default_stage_id | - | project.project.stage | project:198 | - |
| - | `update_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.update | project:201 | - |
| Last Update | `last_update_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.update | project:202 | - |
| - | `last_update_status` | Selection | Chuẩn Odoo | True | False | to_define | compute `_compute_last_update_status` (lưu) | `on_track` = On Track; `at_risk` = At Risk; `off_track` = Off Track; `on_hold` = On Hold; `to_define` = Set Status; `done` = Done | project:203 | - |
| - | `last_update_color` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_last_update_color` | - | project:211 | - |
| - | `milestone_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.milestone | project:212 | - |
| - | `milestone_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_milestone_count` | - | project:213 | - |
| - | `milestone_count_reached` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_milestone_reached_count` | - | project:214 | - |
| - | `is_milestone_exceeded` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_milestone_exceeded` | - | project:215 | - |
| Timesheets | `allow_timesheets` | Boolean | Chuẩn Odoo | - | False | True | compute `_compute_allow_timesheets` (lưu) | - | hr_timesheet:11 | - |
| Associated Timesheets | `timesheet_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | hr_timesheet:22 | - |
| - | `timesheet_encode_uom_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_timesheet_encode_uom_id` | uom.uom | hr_timesheet:23 | - |
| - | `total_timesheet_time` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_total_timesheet_time` | - | hr_timesheet:24 | - |
| - | `encode_uom_in_days` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_encode_uom_in_days` | - | hr_timesheet:27 | - |
| Internal Project? | `is_internal_project` | Boolean | Chuẩn bị ghi đè | - | - | - | compute `_compute_is_internal_project` | - | hr_timesheet:28 | cc1_project |
| Remaining Invoiced Time | `remaining_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours` | - | hr_timesheet:29 | - |
| Project in Overtime | `is_project_overtime` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours` | - | hr_timesheet:30 | - |
| Allocated Hours | `allocated_hours` | Float | Chuẩn Odoo | - | - | - | - | - | hr_timesheet:31 | sale_timesheet |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_deparment` (lưu) | hr.department | project_department:19 | xb_hr_project |
| Risk Incident | `task_count_risk` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_task_count` | - | project_risk_management:11 | - |
| Risk Line | `risk_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.risk.line | project_risk_management:19 | - |
| Project Assignments | `assignment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.assignment | project_role:10 | - |
| - | `inherit_assignments` | Boolean | Tùy chỉnh Xboss | - | - | lambda self: self._default_inherit_assignments() | - | - | project_role:16 | - |
| - | `limit_role_to_assignments` | Boolean | Tùy chỉnh Xboss | - | - | lambda self: self._default_limit_role_to_assignments() | - | - | project_role:19 | - |
| - | `sequence_code` | Char | Tùy chỉnh Xboss | - | True | - | - | - | project_sequence:20 | - |
| Image 1 | `image1` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:14 | xb_job_costing_management |
| Category | `project_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.category | website_construction_project_page:17 | xb_job_costing_management |
| Project Floor Plans | `project_floor_plan_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.floor.plan | website_construction_project_page:21 | - |
| Project Location Plan | `project_location_plan_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.location.plan | website_construction_project_page:26 | - |
| Project Images | `project_image_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.image | website_construction_project_page:31 | - |
| Project Images | `project_gallary_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.gallary | website_construction_project_page:36 | - |
| Attachement | `project_brochure_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | website_construction_project_page:41 | - |
| Description | `html_content_one` | Html | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:45 | - |
| Description | `html_content_two` | Html | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:48 | - |
| Description | `html_content_three` | Html | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:51 | - |
| Description | `html_content_four` | Html | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:54 | - |
| Description | `html_content_five` | Html | Tùy chỉnh Xboss | - | - | - | - | - | website_construction_project_page:57 | - |
| Extra Members | `members` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_project:10 | - |
| Issues | `issue_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_count` | - | xb_project_issue:7 | - |
| Issues | `issue_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.issue | xb_project_issue:9 | - |
| Use Issues as | `label_issues` | Char | Tùy chỉnh Xboss | - | - | Issues | - | - | xb_project_issue:11 | - |
| Allow Issues | `use_issues` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_issue:13 | - |
| Issues | `issue_needaction_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_needaction_count` | - | xb_project_issue:15 | - |
| Project Start Date | `project_start_date` | Datetime | Tùy chỉnh Xboss | - | - | datetime.now().replace(hour=0, minute=0, second=0) - timedelta(hours=7) | - | - | bryntum_gantt:9 | - |
| Calendar Exceptions | `calendar_exception_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.calendar.exception | bryntum_gantt:11 | - |
| Auto scheduling | `bryntum_auto_scheduling` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | bryntum_gantt:15 | - |
| User assignment | `bryntum_user_assignment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | bryntum_gantt:16 | - |
| Total Budget (Billion) | `budget` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_budget` (lưu) | - | bryntum_gantt:18 | - |
| # Purchase Orders | `purchase_orders_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_orders_count` | - | project_purchase:15 | - |
| Involving Departments | `associated_department_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_involve_deparment` (lưu) | hr.department | xb_hr_project:13 | - |
| Daily Logs | `daily_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.daily.log | xb_project_daily_log:9 | - |
| Daily Log Template Settings | `daily_log_template_config_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.daily.log.template.config | xb_project_daily_log:14 | - |
| Daily Log Template Configuration | `daily_log_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_daily_log_template` | report.template.config | xb_project_daily_log:20 | - |
| Daily Log Template Configurations | `daily_log_template_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_daily_log_template` (lưu) | report.template.config | xb_project_daily_log:25 | - |
| Daily Log Count | `daily_log_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_daily_log_count` | - | xb_project_daily_log:31 | - |
| Auto Generate Daily Log | `auto_generate_daily_log` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_project_daily_log:35 | - |
| Log assignee | `log_assignee` | Selection | Tùy chỉnh Xboss | - | - | supp | - | `supp` = Supporters | xb_project_task_assign:7 | - |
| IPC Count | `custom_ipc_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_ipc_count` | - | ipc_interim_payment_certificates_odoo:15 | - |
| Retention (%) | `custom_retention_percent` | Float | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:22 | - |
| - | `job_cost_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_jobcost_count` | - | odoo_job_costing_management:17 | - |
| - | `job_cost_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.costing | odoo_job_costing_management:21 | - |
| Types of Construction | `type_of_construction` | Selection | Tùy chỉnh Xboss | - | - | - | - | `agricultural` = Agricultural; `residential` = Residential; `commercial` = Commercial; `institutional` = Institutional; `industrial` = Industrial; `heavy_civil` = Heavy civil; `environmental` = Enviro | odoo_job_costing_management:9 | - |
| Location | `location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | odoo_job_costing_management:20 | - |
| Notes Id | `notes_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:24 | - |
| Notes | `notes_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_notes_count` | - | odoo_job_costing_management:31 | - |
| Material Tracking Sheets | `material_receipt_sheet_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_material_receipt_sheet_count` | - | xb_project_daily_log_qms:9 | - |
| Maintenance Request | `custom_maintenance_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | construction_maintenance_equipment:8 | - |
| - | `maintenance_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_maintenance_request_count` | - | construction_maintenance_equipment:21 | - |
| - | `maintenance_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | construction_maintenance_equipment:25 | - |
| Code | `custom_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | job_workorder_website_request:35 | - |
| - | `meeting_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_meeting` | - | project_meeting_minutes:17 | - |
| Transmittal Documents | `transmittion_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | transmittal.document | transmittals_communication_document:8 | - |
| Transmittal Document Count | `transmittal_document_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_transmittal_documents` | - | transmittals_communication_document:13 | - |
| Created Sequence | `stage_sequence_create` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | cc1_project:14 | - |
| Project Type | `project_type` | Selection | Tùy chỉnh Xboss | - | - | project_task | - | `other_task` = Other Task; `project_task` = Project Task | cc1_project:17 | - |
| Due Warning | `due_warning` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:22 | - |
| Text Error | `text_error` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_error_tasks` | - | cc1_project:23 | - |
| Apply Default Task Analytic From Project? | `apply_default_task_analytic_from_project` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project:26 | - |
| Customer Contracts | `custom_customer_contractor_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | sale.order | project_creation_contract_change_order:20 | - |
| Appendices | `custom_appendices_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | construction.change.order | project_creation_contract_change_order:26 | - |
| Customer Contracts Count | `customer_contractor_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_customer_contractor_count` | - | project_creation_contract_change_order:32 | - |
| Appendices Count | `custom_appendices_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_appendices_count` | - | project_creation_contract_change_order:36 | - |
| Billable | `allow_billable` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale_project:29 | - |
| Sales Order Item | `sale_line_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_sale_line_id` (lưu) | sale.order.line | sale_project:30 | - |
| Sales Order | `sale_order_id` | Many2one | Chuẩn Odoo | - | - | - | related `sale_line_id.order_id` | - | sale_project:37 | - |
| Has SO to Invoice | `has_any_so_to_invoice` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_any_so_to_invoice` | - | sale_project:38 | - |
| - | `sale_order_line_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_count` | - | sale_project:39 | - |
| - | `sale_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_count` | - | sale_project:40 | - |
| Has a SO with an invoice status of No | `has_any_so_with_nothing_to_invoice` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_any_so_with_nothing_to_invoice` | - | sale_project:41 | - |
| - | `invoice_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_invoice_count` | - | sale_project:42 | - |
| - | `vendor_bill_count` | Integer | Chuẩn Odoo | - | - | - | related `analytic_account_id.vendor_bill_count` | - | sale_project:43 | - |
| - | `display_sales_stat_buttons` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_sales_stat_buttons` | - | sale_project:45 | - |
| Issue Sequence Rule | `issue_sequence_rule_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('cc1_project_issue.sequence_project_issue_default_number', raise_if_not_found=False) | - | ir.sequence | cc1_project_issue:6 | - |
| Manage with Gantt? | `is_manage_with_gantt` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_project_operation:6 | - |
| Pricing | `pricing_type` | Selection | Chuẩn Odoo | - | - | task_rate | compute `_compute_pricing_type` | `task_rate` = Task rate; `fixed_rate` = Project rate; `employee_rate` = Employee rate | sale_timesheet:30 | - |
| Sale line/Employee map | `sale_line_employee_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.sale.line.employee.map | sale_timesheet:38 | - |
| - | `billable_percentage` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_billable_percentage` | - | sale_timesheet:42 | - |
| Timesheet Product | `timesheet_product_id` | Many2one | Chuẩn Odoo | - | False | _default_timesheet_product_id | compute `_compute_timesheet_product_id` (lưu) | product.product | sale_timesheet:45 | - |
| - | `warning_employee_rate` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_warning_employee_rate` | - | sale_timesheet:56 | - |
| - | `billing_type` | Selection | Chuẩn Odoo | True | False | not_billable | compute `_compute_billing_type` (lưu) | `not_billable` = not billable; `manually` = billed manually | sale_timesheet:60 | - |
| Product | `product_id_construction` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | construction_contracting_issue_tracking:8 | - |
| Price / Rate (Company Currency) | `price_rate` | Float | Tùy chỉnh Xboss | - | - | lambda self: '0' | - | - | construction_contracting_issue_tracking:13 | - |
| Project Team | `project_team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.team.custom | odoo_project_team:18 | - |
| Site Engineer / Supervisor | `project_engineer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:23 | - |
| Store Officers | `store_officer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:28 | - |
| Security Guards | `security_guard_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:34 | - |
| Team Members | `team_member_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_project_team:40 | - |
| Product | `rfi_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | project_request_for_information:8 | - |
| Price / Rate (Company Currency) | `rfi_price_rate` | Float | Tùy chỉnh Xboss | - | - | lambda self: '0' | - | - | project_request_for_information:12 | - |
| - | `construction_doc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_construction_doc_count` | - | xb_job_costing_management:18 | - |
| Business Unit | `business_unit_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.analytic.account | xb_job_costing_management:20 | - |
| - | `business_unit_domain` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_business_unit_domain` | - | xb_job_costing_management:21 | - |
| Department Analytic Account | `department_analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_job_costing_management:23 | - |
| - | `department_domain` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_domain` | - | xb_job_costing_management:24 | - |
| - | `job_order_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_order_count` | - | xb_job_costing_management:25 | - |
| - | `subcontractor_joborder_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_subcontractor_joborder_count` | - | xb_job_costing_management:26 | - |
| Subcontractor Contracts | `subcontractor_contract_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_job_costing_management:28 | - |
| Project Code | `project_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:29 | - |
| Department | `project_department` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:31 | - |
| - | `partner_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_job_costing_management:32 | - |
| Responsible Management | `responsible_management_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_cons_kpi_data:8 | hotfix_xb_website_cons_kpi_dashboard_2 |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_instruction_message` | compute | ['privacy_visibility'] | project |
| `access_mode` | button_context | 'read' | project %(project.project_share_wizard_action)d |
| `access_mode` | button_context | 'edit' | project %(project.project_share_wizard_action)d |
| `active` | field_default | True | project |
| `allow_billable` | action_context | 0 | project open_create_project |
| `allow_milestones` | field_default | lambda self: self.env.user.has_group('project.group_project_milestone') | project |
| `allow_rating` | field_default | lambda self: self.env.user.has_group('project.group_project_rating') | project |
| `allow_rating` | compute | ['uid'] | project |
| `allow_task_dependencies` | field_default | lambda self: self.env.user.has_group('project.group_project_task_dependencies') | project |
| `allow_timesheets` | field_default | True | hr_timesheet |
| `allow_timesheets` | compute | ['analytic_account_id'] | hr_timesheet |
| `analytic_account_balance` | related | analytic_account_id.balance | - |
| `analytic_account_id` | create_override | - | hr_timesheet |
| `analytic_account_id` | button_context | analytic_account_id | xb_job_costing_management action_view_sos |
| `associated_department_ids` | compute | ['timesheet_ids.employee_id'] | xb_hr_project |
| `auto_generate_daily_log` | field_default | - | xb_project_daily_log |
| `billable_percentage` | compute | ['analytic_account_id', 'timesheet_ids'] | sale_timesheet |
| `billing_type` | field_default | not_billable | sale_timesheet |
| `billing_type` | compute | ['allow_billable', 'allow_timesheets'] | sale_timesheet |
| `bryntum_auto_scheduling` | field_default | - | bryntum_gantt |
| `bryntum_auto_scheduling` | onchange | ['is_manage_with_gantt'] | cc1_project_operation _onchange_is_manage_with_gantt |
| `bryntum_user_assignment` | field_default | - | bryntum_gantt |
| `budget` | compute | ['tasks.budget'] | bryntum_gantt |
| `business_unit_domain` | compute | ['name'] | xb_job_costing_management |
| `closed_task_count` | compute | - | project |
| `collaborator_count` | compute | ['collaborator_ids', 'privacy_visibility'] | project |
| `company_id` | field_default | lambda self: self.env.company | xb_job_costing_management |
| `company_id` | create_override | - | project |
| `company_id` | compute | ['analytic_account_id.company_id', 'partner_id.company_id'] | project |
| `construction_doc_count` | compute | - | xb_job_costing_management |
| `currency_id` | compute | ['company', 'company_id'] | project |
| `custom_appendices_count` | field_default | - | project_creation_contract_change_order |
| `custom_appendices_count` | compute | - | project_creation_contract_change_order |
| `custom_ipc_count` | field_default | - | ipc_interim_payment_certificates_odoo |
| `custom_ipc_count` | compute | - | ipc_interim_payment_certificates_odoo |
| `customer_contractor_count` | compute | ['custom_customer_contractor_ids'] | project_creation_contract_change_order |
| `daily_log_count` | compute | - | xb_project_daily_log |
| `daily_log_template_id` | compute | ['daily_log_template_config_ids.report_template_id'] | xb_project_daily_log |
| `daily_log_template_ids` | compute | ['daily_log_template_config_ids.report_template_id'] | xb_project_daily_log |
| `department_domain` | compute | ['name'] | xb_job_costing_management |
| `department_id` | compute | ['user_id'] | xb_hr_project |
| `display_sales_stat_buttons` | compute | ['allow_billable', 'partner_id'] | sale_project |
| `doc_count` | compute | - | project |
| `encode_uom_in_days` | compute | - | hr_timesheet |
| `favorite_user_ids` | field_default | _get_default_favorite_user_ids | project |
| `has_any_so_to_invoice` | compute | ['sale_order_id.invoice_status', 'tasks.sale_order_id.invoice_status'] | sale_project |
| `has_any_so_with_nothing_to_invoice` | compute | ['sale_order_id.invoice_status', 'tasks.sale_order_id.invoice_status'] | sale_project |
| `inherit_assignments` | field_default | lambda self: self._default_inherit_assignments() | project_role |
| `invoice_count` | compute | - | sale_project |
| `is_favorite` | compute | - | project |
| `is_internal_project` | compute | ['company_id'] | hr_timesheet |
| `is_milestone_exceeded` | compute | ['milestone_ids', 'milestone_ids.is_reached', 'milestone_ids.deadline', 'allow_milestones'] | project |
| `is_project_overtime` | compute | ['allow_timesheets', 'timesheet_ids'] | hr_timesheet |
| `issue_count` | compute | - | xb_project_issue |
| `issue_needaction_count` | compute | - | xb_project_issue |
| `issue_sequence_rule_id` | field_default | lambda self: self.env.ref('cc1_project_issue.sequence_project_issue_default_number', raise_if_not_found=False) | cc1_project_issue |
| `job_cost_count` | compute | - | odoo_job_costing_management |
| `job_order_count` | compute | ['task_ids', 'task_ids.is_job_order'] | xb_job_costing_management |
| `label_issues` | field_default | Issues | xb_project_issue |
| `label_tasks` | field_default | lambda s: _('Tasks') | project |
| `label_tasks` | create_override | - | project |
| `last_update_color` | compute | ['last_update_status'] | project |
| `last_update_status` | field_default | to_define | project |
| `last_update_status` | compute | ['last_update_id.status'] | project |
| `limit_role_to_assignments` | field_default | lambda self: self._default_limit_role_to_assignments() | project_role |
| `log_assignee` | field_default | supp | xb_project_task_assign |
| `maintenance_request_count` | compute | - | construction_maintenance_equipment |
| `material_receipt_sheet_count` | compute | - | xb_project_daily_log_qms |
| `meeting_count` | compute | - | project_meeting_minutes |
| `milestone_count` | compute | ['milestone_ids'] | project |
| `milestone_count_reached` | compute | ['milestone_ids.is_reached'] | project |
| `name` | create_override | - | project_sequence |
| `notes_count` | compute | - | odoo_job_costing_management |
| `open_task_count` | compute | - | project |
| `partner_id` | button_context | partner_id | sale_project action_view_sos |
| `partner_id` | button_context | partner_id | sale_project action_view_sos |
| `partner_id` | button_context | partner_id | xb_job_costing_management action_view_sos |
| `partner_id` | compute | ['allow_billable', 'partner_id.company_id', 'sale_line_id'] | sale_timesheet |
| `price_rate` | field_default | lambda self: '0' | construction_contracting_issue_tracking |
| `pricing_type` | field_default | task_rate | sale_timesheet |
| `pricing_type` | compute | ['sale_line_id', 'sale_line_employee_ids', 'allow_billable'] | sale_timesheet |
| `privacy_visibility` | field_default | portal | project |
| `privacy_visibility_warning` | compute | ['privacy_visibility'] | project |
| `project_engineer_id` | onchange | ['project_team_id'] | odoo_project_team onchange_project_team |
| `project_id` | button_context | active_id | odoo_project_phases action_show_phases |
| `project_id` | button_context | id | sale_project action_view_sos |
| `project_id` | button_context | id | sale_project action_view_sos |
| `project_id` | button_context | active_id | cc1_mpp_project_import cc1_mpp_project_import.action_import_wizard |
| `project_id` | button_context | id | xb_job_costing_management action_view_sos |
| `project_start_date` | field_default | datetime.now().replace(hour=0, minute=0, second=0) - timedelta(hours=7) | bryntum_gantt |
| `project_type` | field_default | project_task | cc1_project |
| `purchase_orders_count` | compute | ['analytic_account_id'] | project_purchase |
| `rating_active` | field_default | lambda self: self.env.user.has_group('project.group_project_rating') | project |
| `rating_request_deadline` | compute | ['rating_status', 'rating_status_period'] | project |
| `rating_status` | field_default | stage | project |
| `rating_status_period` | field_default | monthly | project |
| `remaining_hours` | compute | ['allow_timesheets', 'timesheet_ids'] | hr_timesheet |
| `resource_calendar_id` | compute | ['company_id', 'company_id'] | hotfix_cc1_project_operation |
| `rfi_price_rate` | field_default | lambda self: '0' | project_request_for_information |
| `rfi_price_rate` | onchange | ['partner_id'] | project_request_for_information onchange_partner_id |
| `rfi_product_id` | onchange | ['partner_id'] | project_request_for_information onchange_partner_id |
| `sale_line_id` | compute | ['partner_id', 'partner_id'] | sale_timesheet |
| `sale_order_count` | compute | ['sale_order_id', 'task_ids.sale_order_id', 'sale_line_employee_ids.sale_line_id', 'allow_billable'] | sale_timesheet |
| `sale_order_id` | related | sale_line_id.order_id | - |
| `sale_order_line_count` | compute | ['sale_order_id', 'task_ids.sale_order_id', 'sale_line_employee_ids.sale_line_id', 'allow_billable'] | sale_timesheet |
| `security_guard_ids` | onchange | ['project_team_id'] | odoo_project_team onchange_project_team |
| `sequence` | field_default | 10 | project |
| `sequence_code` | create_override | - | project_sequence |
| `stage_id` | field_default | _default_stage_id | project |
| `stage_id` | create_override | - | project |
| `stage_id` | onchange | ['company_id'] | project _onchange_company_id |
| `stage_sequence_create` | field_default | 1 | cc1_project |
| `store_officer_ids` | onchange | ['project_team_id'] | odoo_project_team onchange_project_team |
| `subcontractor_joborder_count` | compute | ['task_ids', 'task_ids.is_subcontractor_joborder'] | xb_job_costing_management |
| `task_count` | compute | - | project |
| `task_count_risk` | compute | - | project_risk_management |
| `team_member_ids` | onchange | ['project_team_id'] | odoo_project_team onchange_project_team |
| `text_error` | compute | ['task_ids', 'task_ids.text_error'] | cc1_project |
| `timesheet_encode_uom_id` | compute | ['company_id', 'company_id.timesheet_encode_uom_id', 'company'] | hr_timesheet |
| `timesheet_product_id` | field_default | _default_timesheet_product_id | sale_timesheet |
| `timesheet_product_id` | default_get | - | sale_timesheet |
| `timesheet_product_id` | compute | ['allow_timesheets', 'allow_billable'] | sale_timesheet |
| `total_timesheet_time` | compute | ['timesheet_ids', 'timesheet_encode_uom_id'] | hr_timesheet |
| `transmittal_document_count` | compute | ['transmittion_ids'] | transmittals_communication_document |
| `user_id` | field_default | lambda self: self.env.user | project |
| `user_id` | onchange | ['project_team_id'] | odoo_project_team onchange_project_team |
| `vendor_bill_count` | related | analytic_account_id.vendor_bill_count | - |
| `warning_employee_rate` | compute | ['pricing_type', 'allow_timesheets', 'allow_billable', 'sale_line_employee_ids', 'sale_line_employee_ids.employee_id'] | sale_timesheet |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_company_id` | company_id | stage_id | project/models/project_project.py:222 |
| `_onchange_planned_date` | date_start, date | - | project/models/project_project.py:416 |
| `_onchange_is_manage_with_gantt` | is_manage_with_gantt | bryntum_auto_scheduling | cc1_project_operation/models/project_project.py:17 |
| `onchange_partner_id` | partner_id | rfi_price_rate, rfi_product_id | project_request_for_information/models/project.py:19 |
| `onchange_project_team` | project_team_id | project_engineer_id, security_guard_ids, store_officer_ids, team_member_ids, user_id | odoo_project_team/models/project.py:9 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `partner_id` | `_compute_partner_id` | Có | allow_billable, partner_id.company_id, sale_line_id | sale_timesheet/models/project.py:177 |
| `company_id` | `_compute_company_id` | Có | analytic_account_id.company_id, partner_id.company_id | project/models/project_project.py:247 |
| `currency_id` | `_compute_currency_id` | Không | company, company_id | project/models/project_project.py:325 |
| `is_favorite` | `_compute_is_favorite` | Không | - | project/models/project_project.py:84 |
| `resource_calendar_id` | `_compute_project_resource_calendar_id` | Có | company_id, company_id | hotfix_cc1_project_operation/models/project_project.py:10 |
| `task_count` | `_compute_task_count` | Không | - | project/models/project_project.py:54 |
| `open_task_count` | `_compute_task_count` | Không | - | project/models/project_project.py:54 |
| `closed_task_count` | `_compute_task_count` | Không | - | project/models/project_project.py:54 |
| `privacy_visibility_warning` | `_compute_privacy_visibility_warning` | Không | privacy_visibility | project/models/project_project.py:364 |
| `access_instruction_message` | `_compute_access_instruction_message` | Không | privacy_visibility | project/models/project_project.py:376 |
| `doc_count` | `_compute_attached_docs_count` | Không | - | project/models/project_project.py:24 |
| `collaborator_count` | `_compute_collaborator_count` | Không | collaborator_ids, privacy_visibility | project/models/project_project.py:352 |
| `rating_request_deadline` | `_compute_rating_request_deadline` | Có | rating_status, rating_status_period | project/models/project_project.py:279 |
| `allow_rating` | `_compute_allow_rating` | Không | uid | project/models/project_project.py:243 |
| `last_update_status` | `_compute_last_update_status` | Có | last_update_id.status | project/models/project_project.py:285 |
| `last_update_color` | `_compute_last_update_color` | Không | last_update_status | project/models/project_project.py:290 |
| `milestone_count` | `_compute_milestone_count` | Không | milestone_ids | project/models/project_project.py:295 |
| `milestone_count_reached` | `_compute_milestone_reached_count` | Không | milestone_ids.is_reached | project/models/project_project.py:302 |
| `is_milestone_exceeded` | `_compute_is_milestone_exceeded` | Không | milestone_ids, milestone_ids.is_reached, milestone_ids.deadline, allow_milestones | project/models/project_project.py:313 |
| `allow_timesheets` | `_compute_allow_timesheets` | Có | analytic_account_id | hr_timesheet/models/project_project.py:43 |
| `timesheet_encode_uom_id` | `_compute_timesheet_encode_uom_id` | Không | company_id, company_id.timesheet_encode_uom_id, company | hr_timesheet/models/project_project.py:38 |
| `total_timesheet_time` | `_compute_total_timesheet_time` | Không | timesheet_ids, timesheet_encode_uom_id | hr_timesheet/models/project_project.py:126 |
| `encode_uom_in_days` | `_compute_encode_uom_in_days` | Không | - | hr_timesheet/models/project_project.py:33 |
| `is_internal_project` | `_compute_is_internal_project` | Không | company_id | hr_timesheet/models/project_project.py:48 |
| `remaining_hours` | `_compute_remaining_hours` | Không | allow_timesheets, timesheet_ids | hr_timesheet/models/project_project.py:85 |
| `is_project_overtime` | `_compute_remaining_hours` | Không | allow_timesheets, timesheet_ids | hr_timesheet/models/project_project.py:85 |
| `department_id` | `_compute_deparment` | Có | user_id | xb_hr_project/models/project_project.py:26 |
| `task_count_risk` | `_task_count` | Không | - | project_risk_management/models/project_project.py:14 |
| `issue_count` | `_compute_issue_count` | Không | - | xb_project_issue/models/project_project.py:18 |
| `issue_needaction_count` | `_compute_issue_needaction_count` | Không | - | xb_project_issue/models/project_project.py:26 |
| `budget` | `_compute_budget` | Có | tasks.budget | bryntum_gantt/models/project_project.py:26 |
| `purchase_orders_count` | `_compute_purchase_orders_count` | Không | analytic_account_id | project_purchase/models/project_project.py:18 |
| `associated_department_ids` | `_compute_involve_deparment` | Có | timesheet_ids.employee_id | xb_hr_project/models/project_project.py:31 |
| `daily_log_template_id` | `_compute_daily_log_template` | Không | daily_log_template_config_ids.report_template_id | xb_project_daily_log/models/project_project.py:43 |
| `daily_log_template_ids` | `_compute_daily_log_template` | Có | daily_log_template_config_ids.report_template_id | xb_project_daily_log/models/project_project.py:43 |
| `daily_log_count` | `_compute_daily_log_count` | Không | - | xb_project_daily_log/models/project_project.py:50 |
| `custom_ipc_count` | `_compute_ipc_count` | Không | - | ipc_interim_payment_certificates_odoo/models/project_project.py:10 |
| `job_cost_count` | `_compute_jobcost_count` | Không | - | odoo_job_costing_management/models/project.py:10 |
| `notes_count` | `_compute_notes_count` | Không | - | odoo_job_costing_management/models/project_job_cost.py:38 |
| `material_receipt_sheet_count` | `_compute_material_receipt_sheet_count` | Không | - | xb_project_daily_log_qms/models/project_project.py:14 |
| `maintenance_request_count` | `_compute_maintenance_request_count` | Không | - | construction_maintenance_equipment/models/project.py:14 |
| `meeting_count` | `_compute_meeting` | Không | - | project_meeting_minutes/models/project.py:11 |
| `transmittal_document_count` | `_compute_transmittal_documents` | Không | transmittion_ids | transmittals_communication_document/models/project.py:20 |
| `text_error` | `_compute_error_tasks` | Không | task_ids, task_ids.text_error | cc1_project/models/project_project.py:42 |
| `customer_contractor_count` | `_compute_customer_contractor_count` | Không | custom_customer_contractor_ids | project_creation_contract_change_order/models/project_project.py:10 |
| `custom_appendices_count` | `_compute_appendices_count` | Không | - | project_creation_contract_change_order/models/project_project.py:15 |
| `sale_line_id` | `_compute_sale_line_id` | Có | partner_id, partner_id | sale_timesheet/models/project.py:188 |
| `has_any_so_to_invoice` | `_compute_has_any_so_to_invoice` | Không | sale_order_id.invoice_status, tasks.sale_order_id.invoice_status | sale_project/models/project.py:94 |
| `sale_order_line_count` | `_compute_sale_order_count` | Không | sale_order_id, task_ids.sale_order_id, sale_line_employee_ids.sale_line_id, allow_billable | sale_timesheet/models/project.py:202 |
| `sale_order_count` | `_compute_sale_order_count` | Không | sale_order_id, task_ids.sale_order_id, sale_line_employee_ids.sale_line_id, allow_billable | sale_timesheet/models/project.py:202 |
| `has_any_so_with_nothing_to_invoice` | `_compute_has_any_so_with_nothing_to_invoice` | Không | sale_order_id.invoice_status, tasks.sale_order_id.invoice_status | sale_project/models/project.py:282 |
| `invoice_count` | `_compute_invoice_count` | Không | - | sale_project/models/project.py:114 |
| `display_sales_stat_buttons` | `_compute_display_sales_stat_buttons` | Không | allow_billable, partner_id | sale_project/models/project.py:138 |
| `pricing_type` | `_compute_pricing_type` | Không | sale_line_id, sale_line_employee_ids, allow_billable | sale_timesheet/models/project.py:81 |
| `billable_percentage` | `_compute_billable_percentage` | Không | analytic_account_id, timesheet_ids | sale_timesheet/models/project.py:136 |
| `timesheet_product_id` | `_compute_timesheet_product_id` | Có | allow_timesheets, allow_billable | sale_timesheet/models/project.py:151 |
| `warning_employee_rate` | `_compute_warning_employee_rate` | Không | pricing_type, allow_timesheets, allow_billable, sale_line_employee_ids, sale_line_employee_ids.employee_id | sale_timesheet/models/project.py:160 |
| `billing_type` | `_compute_billing_type` | Có | allow_billable, allow_timesheets | sale_timesheet/models/project.py:210 |
| `construction_doc_count` | `_compute_construction_doc_count` | Không | - | xb_job_costing_management/models/project_project.py:66 |
| `business_unit_domain` | `_compute_business_unit_domain` | Không | name | xb_job_costing_management/models/project_project.py:45 |
| `department_domain` | `_compute_department_domain` | Không | name | xb_job_costing_management/models/project_project.py:59 |
| `job_order_count` | `_compute_job_order_count` | Không | task_ids, task_ids.is_job_order | xb_job_costing_management/models/project_project.py:35 |
| `subcontractor_joborder_count` | `_compute_subcontractor_joborder_count` | Không | task_ids, task_ids.is_subcontractor_joborder | xb_job_costing_management/models/project_project.py:40 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ensure_stage_has_same_company` | stage_id | - | project/models/project_project.py:640 |
| `_check_allow_timesheet` | allow_timesheets, analytic_account_id | You cannot use timesheets without an analytic account. | hr_timesheet/models/project_project.py:120 |
| `_unlink_except_contains_entries` | - | - | hr_timesheet/models/project_project.py:186 |
| `_check_sale_line_type` | sale_line_id | You cannot link a billable project to a sales order item that is not a service.; You cannot link a billable project to a sales order item that comes from an expense or a vendor bill. | sale_timesheet/models/project.py:214 |
| SQL `project_date_greater` | check(date >= date_start) | The project's start date must be before its end date. | project/models/project_project.py:16 |
| SQL `name_required` | CHECK(name IS NOT NULL) | Project name is required | project_sequence/models/project_project.py:8 |
| SQL `sequence_code_unique` | UNIQUE(sequence_code) | Sequence code must be unique | project_sequence/models/project_project.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Share Read-only | `%(project.project_share_wizard_action)d` | action | privacy_visibility != 'portal' | project.group_project_manager | - | project |
| Share Editable | `%(project.project_share_wizard_action)d` | action | privacy_visibility != 'portal' | project.group_project_manager | - | project |
| - | `action_view_tasks` | object | - | - | - | project |
| - | `project_update_all_action` | object | - | project.group_project_user | - | project |
| - | `%(project.project_collaborator_action)d` | action | privacy_visibility != 'portal' | project.group_project_manager | - | project |
| Set a Rating Email Template on Stages | `%(project.open_task_type_form_domain)d` | action | - | - | - | project |
| View Tasks | `action_view_tasks` | object | - | - | - | project |
| Create project | `action_view_tasks` | object | - | - | - | project |
| Phases | `action_show_phases` | object | - | - | - | odoo_project_phases |
| Create Incident | `%(action_project_project_task_incident)d` | action | - | - | - | project_risk_management |
| - | `action_view_task` | object | - | - | - | project_risk_management |
| Assignments | `%(project_assignment_view_project_action)d` | action | - | - | - | project_role |
| - | `action_view_issues` | object | use_issues == False | - | - | xb_project_issue |
| - | `action_view_daily_logs` | object | - | xb_project_daily_log.group_daily_log_creator | - | xb_project_daily_log |
| - | `show_ipc_construction` | object | - | - | - | ipc_interim_payment_certificates_odoo |
| - | `project_to_jobcost_action` | object | - | - | - | odoo_job_costing_management |
| - | `view_notes` | object | - | - | - | odoo_job_costing_management |
| - | `action_view_work_tests` | object | - | xb_quality_work_acceptance.group_work_user | - | xb_project_daily_log_qms |
| - | `action_view_material_receipt_sheets` | object | - | xb_quality_material_acceptance.group_material_user | - | xb_project_daily_log_qms |
| Change Orders | `show_changeorder` | object | - | - | - | construction_contracting_change_order |
| - | `action_projectmaintenance_request_count` | object | - | - | - | construction_maintenance_equipment |
| - | `action_open_document` | object | - | - | - | job_costing_dashboard |
| - | `action_create_cost_sheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_cost_sheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_hr_timesheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_vendor_invoice` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_po` | object | - | - | - | job_costing_dashboard |
| - | `action_create_job_order` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_materials` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_overheads` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_labours` | object | - | - | - | job_costing_dashboard |
| - | `action_open_document` | object | - | - | - | job_costing_dashboard |
| - | `action_create_cost_sheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_cost_sheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_hr_timesheet` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_vendor_invoice` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders_po` | object | - | - | - | job_costing_dashboard |
| - | `action_create_job_order` | object | - | - | - | job_costing_dashboard |
| - | `action_open_job_orders` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_materials` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_overheads` | object | - | - | - | job_costing_dashboard |
| - | `action_open_sheet_labours` | object | - | - | - | job_costing_dashboard |
| Packages | `custom_action_project_package` | object | - | - | - | job_costing_work_package |
| Inspection | `show_inspection` | object | - | - | - | job_inspection |
| Expenses | `action_expense_view` | object | - | - | - | job_work_order_expense |
| Expense Sheets | `action_expense_sheets_view` | object | - | - | - | job_work_order_expense |
| - | `show_jobcost_event` | object | - | - | - | project_meeting_minutes |
| - | `action_transmittal_documents` | object | - | - | - | transmittals_communication_document |
| - | `action_open_customer_contract_custom` | object | - | - | - | project_creation_contract_change_order |
| - | `show_changeorder` | object | - | - | - | project_creation_contract_change_order |
| - | `action_view_sos` | object | not display_sales_stat_buttons or sale_order_count == 0 | sales_team.group_sale_salesman_all_leads | - | sale_project |
| - | `action_view_sos` | object | not display_sales_stat_buttons or sale_order_count != 0 | sales_team.group_sale_salesman_all_leads | - | sale_project |
| Import MPP | `cc1_mpp_project_import.action_import_wizard` | action | - | - | - | cc1_mpp_project_import |
| Issues | `action_open_project_construction_ticket` | object | - | - | - | construction_contracting_issue_tracking |
| Request Information | `action_view_rfi_request` | object | - | - | - | project_request_for_information |
| - | `action_view_sos` | object | not display_sales_stat_buttons | sales_team.group_sale_salesman_all_leads | - | xb_job_costing_management |
| - | `action_open_cost_sheet` | object | - | - | - | xb_job_costing_management |
| - | `action_open_job_orders` | object | - | - | - | xb_job_costing_management |
| - | `action_open_subcontractor_job` | object | - | - | - | xb_job_costing_management |
| - | `show_ipc_construction` | object | - | - | - | xb_job_costing_management |
| Set a Rating Email Template on Stages | `%(project.open_task_type_form_domain)d` | action | - | - | - | xb_job_costing_management |
| - | `action_create_cost_sheet` | object | - | - | - | xb_job_costing_management |
| - | `action_create_job_order` | object | - | - | - | xb_job_costing_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:516 | Có | 9/4 | access_token, active, date, date_start, name, stage_id | tạo project.update; ghi project.task | - | - | - | gọi _change_privacy_visibility |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:162 | Có | 1/0 | - | - | - | - | - | - |
| 3 | project_sequence | Tùy chỉnh Xboss | models/project_project.py:85 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi _sync_analytic_account_name |
| 4 | xb_project_issue | Tùy chỉnh Xboss | models/project_project.py:36 | Có | 0/2 | active | - | - | - | - | ghi đè chuẩn |
| 5 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | models/project.py:8 | Có | 1/0 | - | - | - | 1 | The project '%s' can only be archived without having any working-in-progress (WIP) timesheet.  Please end all the WIP timesheets first. | ghi đè chuẩn |
| 6 | sale_project | Chuẩn Odoo | models/project.py:166 | Có | 0/2 | - | - | - | - | - | gọi _ensure_sale_order_linked |
| 7 | sale_timesheet | Chuẩn Odoo | models/project.py:221 | Có | 0/2 | so_line | - | - | - | - | - |

### `_get_profitability_labels`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:853 | Không | - | - | - | - | - | - | - |
| 2 | project_account | Chuẩn Odoo | models/project_project.py:85 | Có | 0/0 | - | - | - | - | - | - |
| 3 | project_purchase | Chuẩn Odoo | models/project_project.py:129 | Có | 0/2 | - | - | - | - | - | - |
| 4 | sale_project | Chuẩn Odoo | models/project.py:485 | Có | 0/0 | - | - | - | - | - | - |
| 5 | sale_timesheet | Chuẩn Odoo | models/project.py:383 | Có | 0/0 | - | - | - | - | - | - |

### `_get_profitability_sequence_per_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:856 | Không | - | - | - | - | - | - | - |
| 2 | project_account | Chuẩn Odoo | models/project_project.py:93 | Có | 0/0 | - | - | - | - | - | - |
| 3 | project_purchase | Chuẩn Odoo | models/project_project.py:134 | Có | 0/2 | - | - | - | - | - | - |
| 4 | sale_project | Chuẩn Odoo | models/project.py:495 | Có | 0/0 | - | - | - | - | - | - |
| 5 | sale_timesheet | Chuẩn Odoo | models/project.py:395 | Có | 0/0 | - | - | - | - | - | - |

### `action_profitability_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:815 | Không | - | - | - | - | - | - | - |
| 2 | project_account | Chuẩn Odoo | models/project_project.py:101 | Có | 2/0 | - | - | - | - | - | - |
| 3 | project_purchase | Chuẩn Odoo | models/project_project.py:76 | Có | 1/0 | - | - | - | - | - | - |
| 4 | sale_project | Chuẩn Odoo | models/project.py:236 | Có | 3/0 | - | - | - | - | - | - |
| 5 | sale_timesheet | Chuẩn Odoo | models/project.py:301 | Có | 2/0 | - | - | - | - | - | ref sale_timesheet.view_hr_timesheet_line_graph_invoice_employee; gọi action_billable_time_button |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:485 | Có | 3/1 | company_id, label_tasks, stage_id | tạo ? | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:149 | Có | 2/0 | analytic_account_id | tạo ? | - | - | - | gọi _create_analytic_account_from_values,default_get |
| 3 | project_role | Tùy chỉnh Xboss | models/project_project.py:57 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _project_role_create_assignment_values |
| 4 | project_sequence | Tùy chỉnh Xboss | models/project_project.py:68 | Có | 1/2 | name, sequence_code | tạo ? | - | - | - | ghi đè chuẩn; số CT project.sequence |
| 5 | sale_project | Chuẩn Odoo | models/project.py:155 | Có | 0/3 | - | tạo ? | - | - | - | - |

### `_get_profitability_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:879 | Không | - | - | - | - | - | - | gọi _get_items_from_aal |
| 2 | project_purchase | Chuẩn Odoo | models/project_project.py:139 | Có | 0/2 | - | - | 1 | 2 | - | gọi _get_already_included_profitability_invoice_line_ids,_get_costs_items_from_purchase,_get_profitability_sequence_per_invoice_type |
| 3 | sale_project | Chuẩn Odoo | models/project.py:734 | Có | 0/9 | - | - | - | 1 | - | gọi _add_invoice_items,_add_purchase_items,_get_revenues_items_from_sol |
| 4 | sale_timesheet | Chuẩn Odoo | models/project.py:534 | Có | 0/0 | - | - | - | - | - | gọi _get_profitability_items_from_aal |

### `_get_stat_buttons`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:894 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:221 | Có | 0/10 | - | - | - | - | - | ref uom.product_uom_hour |
| 3 | project_purchase | Chuẩn Odoo | models/project_project.py:105 | Có | 0/2 | - | - | - | 1 | - | - |
| 4 | sale_project | Chuẩn Odoo | models/project.py:756 | Có | 0/5 | - | - | - | 3 | - | - |

### `action_view_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:752 | Không | - | active_test, create | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:289 | Có | 0/2 | - | - | - | - | - | - |
| 3 | sale_project | Chuẩn Odoo | models/project.py:819 | Có | 1/2 | - | tạo project.milestone | - | - | - | gọi _get_hide_partner |
| 4 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:108 | Có | 1/2 | view_mode, views | - | - | - | - | ghi đè chuẩn |

### `_get_profitability_aal_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:876 | Không | - | - | - | - | - | - | - |
| 2 | project_purchase | Chuẩn Odoo | models/project_project.py:120 | Có | 0/0 | - | - | - | - | - | - |
| 3 | sale_timesheet | Chuẩn Odoo | models/project.py:407 | Có | 1/0 | - | - | - | - | - | gọi _fetch_sale_order_item_ids |

### `action_project_sharing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:727 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:295 | Có | 0/2 | - | - | - | - | - | - |
| 3 | sale_project | Chuẩn Odoo | models/project.py:864 | Có | 0/2 | hide_partner, sale_show_partner_name | - | - | - | - | gọi _get_hide_partner |

### `get_panel_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:826 | Không | - | - | - | - | - | - | gọi _get_milestones,_get_profitability_labels,_get_profitability_sequence_per_invoice_type,_get_stat_buttons,_get_user_values,_show_profitability |
| 2 | sale_project | Chuẩn Odoo | models/project.py:426 | Có | 0/1 | - | - | - | - | - | gọi _get_sale_items |
| 3 | sale_timesheet | Chuẩn Odoo | models/project.py:331 | Có | 0/1 | - | - | - | - | - | - |

### `_add_purchase_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_account | Chuẩn Odoo | models/project_project.py:15 | Không | - | - | - | - | - | - | gọi _get_add_purchase_items_domain,_get_costs_items_from_purchase |
| 2 | project_purchase | Chuẩn Odoo | models/project_project.py:126 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_compute_display_name`
Decorator: `api.depends('sequence_code', 'name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:172 | Có | 0/2 | - | - | - | - | - | - |
| 2 | project_sequence | Tùy chỉnh Xboss | models/project_project.py:39 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |

### `_compute_partner_id`
Decorator: `api.depends('sale_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:54 | Không | - | partner_id | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:177 | Có | 2/0 | partner_id | - | - | - | - | - |

### `_compute_project_resource_calendar_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_operation | Tùy chỉnh Xboss | models/project_project.py:11 | Không | - | resource_calendar_id | - | - | - | - | - |
| 2 | hotfix_cc1_project_operation | Tùy chỉnh Xboss | models/project_project.py:10 | Không | - | resource_calendar_id | - | - | - | - | - |

### `_compute_sale_line_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:61 | Không | - | sale_line_id | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:188 | Có | 0/1 | sale_line_id | - | - | - | - | - |

### `_compute_sale_order_count`
Decorator: `api.depends('sale_line_employee_ids.sale_line_id', 'allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:105 | Không | - | sale_order_count, sale_order_line_count | - | - | 1 | - | gọi _fetch_sale_order_items_per_project_id |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:202 | Có | 1/3 | sale_order_count, sale_order_line_count | - | - | - | - | - |

### `_get_domain_aal_with_no_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_account | Chuẩn Odoo | models/project_project.py:130 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:518 | Có | 0/0 | - | - | - | - | - | - |

### `_get_hide_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:958 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:810 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_items_from_aal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:882 | Không | - | - | - | - | - | - | - |
| 2 | project_account | Chuẩn Odoo | models/project_project.py:135 | Không | - | - | - | - | 1 | - | **ghi đè không super**; gọi _get_action_for_profitability_section,_get_domain_aal_with_no_move_line,_get_profitability_sequence_per_invoice_type |

### `_get_projects_to_make_billable_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:986 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:813 | Có | 0/0 | - | - | - | - | - | - |

### `_get_sale_order_items_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:368 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:338 | Có | 1/14 | - | - | - | - | - | - |

### `_get_service_policy_to_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:505 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:525 | Có | 0/0 | - | - | - | - | - | - |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:78 | Có | 0/2 | - | - | - | - | - | ref uom.product_uom_day |
| 2 | sale_timesheet | Chuẩn Odoo | models/project.py:73 | Có | 0/2 | - | - | - | - | - | ref uom.product_uom_day |

### `_map_tasks_default_valeus`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:420 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:48 | Có | 0/2 | sale_line_id | - | - | - | - | - |

### `_show_profitability`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:869 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:478 | Có | 1/0 | - | - | - | - | - | - |

### `_show_profitability_helper`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:873 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/project.py:482 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_create_job_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:106 | Không | - | default_project_id | - | - | - | - | mở project.task |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:103 | Có | 0/2 | views | - | - | - | - | ref project.view_task_form2 |

### `action_get_list_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:789 | Không | - | - | - | - | - | - | ref project.project_milestone_view_tree; mở project.milestone |
| 2 | sale_project | Chuẩn Odoo | models/project.py:230 | Có | 0/2 | - | - | - | - | - | ref sale_project.project_milestone_view_tree |

### `action_open_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:166 | Không | - | - | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:96 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_construction_attachments_ids |

### `action_project_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:719 | Không | - | - | - | - | - | - | - |
| 2 | hr_timesheet | Chuẩn Odoo | models/project_project.py:212 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:458 | Có | 3/4 | milestone_ids | - | - | - | - | gọi map_tasks |
| 2 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:40 | Có | 1/6 | - | tạo ?; tạo ? | - | - | - | ghi đè chuẩn |

### `get_calendars`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:75 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_bryntum_gantt_2 | Tùy chỉnh Xboss | models/project_project.py:9 | Có | 0/2 | - | - | - | - | - | - |

### `onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/project.py:21 | Không | - | price_rate, product_id_construction | - | - | - | - | - |
| 2 | project_request_for_information | Tùy chỉnh Xboss | models/project.py:19 | Không | - | rfi_price_rate, rfi_product_id | - | - | - | - | - |

### `show_action_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project | Tùy chỉnh Xboss | models/project.py:36 | Không | - | - | - | - | - | - | ref project.act_project_project_2_project_task_all |
| 2 | cc1_project | Tùy chỉnh Xboss | models/project_project.py:50 | Có | 1/8 | - | - | - | - | - | - |

### `show_changeorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/project.py:11 | Không | - | domain | - | - | - | - | - |
| 2 | project_creation_contract_change_order | Tùy chỉnh Xboss | models/project_project.py:54 | Có | 1/2 | context | - | - | - | - | - |

### `_add_collaborators`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:1042 | Không | - | collaborator_ids | tạo ? | - | - | - | gọi write |

### `_add_invoice_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:717 | Không | - | - | - | - | 1 | - | gọi _get_profitability_sale_order_items_domain,_get_revenues_items_from_invoices |

### `_alias_get_creation_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:631 | Có | 0/3 | alias_defaults, alias_model_id, project_id | - | - | - | - | - |

### `_change_privacy_visibility`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:1010 | Không | - | - | - | - | - | - | - |

### `_check_allow_timesheet`
Decorator: `api.constrains('allow_timesheets', 'analytic_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:120 | Không | - | - | - | - | - | You cannot use timesheets without an analytic account. | - |

### `_check_project_sharing_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:1034 | Không | - | - | - | - | 1 | - | - |

### `_check_sale_line_type`
Decorator: `api.constrains('sale_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:214 | Không | - | - | - | - | - | You cannot link a billable project to a sales order item that is not a service.; You cannot link a billable project to a sales order item that comes from an expense or a vendor bill. | - |

### `_compute_access_instruction_message`
Decorator: `api.depends('privacy_visibility')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:376 | Không | - | access_instruction_message | - | - | - | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:231 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_access_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:236 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_allow_rating`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:243 | Không | - | allow_rating | - | - | - | - | - |

### `_compute_allow_timesheets`
Decorator: `api.depends('analytic_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:43 | Không | - | allow_timesheets | - | - | - | - | - |

### `_compute_appendices_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_creation_contract_change_order | Tùy chỉnh Xboss | models/project_project.py:15 | Không | - | custom_appendices_count | - | - | - | - | - |

### `_compute_attached_docs_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:24 | Không | - | doc_count | - | 1 | - | - | - |

### `_compute_billable_percentage`
Decorator: `api.depends('analytic_account_id', 'timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:136 | Không | - | billable_percentage | - | - | - | - | - |

### `_compute_billing_type`
Decorator: `api.depends('allow_billable', 'allow_timesheets')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:210 | Không | - | - | - | - | - | - | - |

### `_compute_budget`
Decorator: `api.depends('tasks.budget')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:26 | Không | - | budget | - | - | - | - | - |

### `_compute_business_unit_domain`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:45 | Không | - | business_unit_domain | - | - | 1 | - | - |

### `_compute_collaborator_count`
Decorator: `api.depends('collaborator_ids', 'privacy_visibility')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:352 | Không | - | collaborator_count | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('analytic_account_id.company_id', 'partner_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:247 | Không | - | company_id | - | - | - | - | - |

### `_compute_construction_doc_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:66 | Không | - | construction_doc_count | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends_context('company')`, `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:325 | Không | - | currency_id | - | - | - | - | - |

### `_compute_customer_contractor_count`
Decorator: `api.depends('custom_customer_contractor_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_creation_contract_change_order | Tùy chỉnh Xboss | models/project_project.py:10 | Không | - | customer_contractor_count | - | - | - | - | - |

### `_compute_daily_log_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log | Tùy chỉnh Xboss | models/project_project.py:50 | Không | - | daily_log_count | - | - | - | - | - |

### `_compute_daily_log_template`
Decorator: `api.depends('daily_log_template_config_ids.report_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log | Tùy chỉnh Xboss | models/project_project.py:43 | Không | - | daily_log_template_id, daily_log_template_ids | - | - | - | - | - |

### `_compute_deparment`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_project.py:26 | Không | - | department_id | - | - | - | - | - |

### `_compute_department_domain`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:59 | Không | - | department_domain | - | - | - | - | - |

### `_compute_display_sales_stat_buttons`
Decorator: `api.depends('allow_billable', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:138 | Không | - | display_sales_stat_buttons | - | - | - | - | - |

### `_compute_encode_uom_in_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:33 | Không | - | encode_uom_in_days | - | - | - | - | ref uom.product_uom_day |

### `_compute_error_tasks`
Decorator: `api.depends('task_ids', 'task_ids.text_error')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project | Tùy chỉnh Xboss | models/project_project.py:42 | Không | - | text_error | - | - | - | - | - |

### `_compute_has_any_so_to_invoice`
Decorator: `api.depends('sale_order_id.invoice_status', 'tasks.sale_order_id.invoice_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:94 | Không | - | has_any_so_to_invoice | - | - | - | - | gọi _get_projects_for_invoice_status |

### `_compute_has_any_so_with_nothing_to_invoice`
Decorator: `api.depends('sale_order_id.invoice_status', 'tasks.sale_order_id.invoice_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:282 | Không | - | has_any_so_with_nothing_to_invoice | - | - | - | - | gọi _get_projects_for_invoice_status |

### `_compute_invoice_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:114 | Không | - | invoice_count | - | 1 | - | - | - |

### `_compute_involve_deparment`
Decorator: `api.depends('timesheet_ids.employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_project | Tùy chỉnh Xboss | models/project_project.py:31 | Không | - | associated_department_ids | - | - | - | - | - |

### `_compute_ipc_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/project_project.py:10 | Không | - | custom_ipc_count | - | - | - | - | - |

### `_compute_is_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:84 | Không | - | is_favorite | - | - | - | - | - |

### `_compute_is_internal_project`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:48 | Không | - | is_internal_project | - | - | - | - | - |

### `_compute_is_milestone_exceeded`
Decorator: `api.depends('milestone_ids', 'milestone_ids.is_reached', 'milestone_ids.deadline', 'allow_milestones')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:313 | Không | - | is_milestone_exceeded | - | - | - | - | - |

### `_compute_issue_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_project.py:18 | Không | - | issue_count | - | - | - | - | - |

### `_compute_issue_needaction_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_project.py:26 | Không | - | issue_needaction_count | - | - | - | - | - |

### `_compute_job_order_count`
Decorator: `api.depends('task_ids', 'task_ids.is_job_order')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:35 | Không | - | job_order_count | - | - | - | - | - |

### `_compute_jobcost_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project.py:10 | Không | - | job_cost_count | - | - | - | - | - |

### `_compute_last_update_color`
Decorator: `api.depends('last_update_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:290 | Không | - | last_update_color | - | - | - | - | - |

### `_compute_last_update_status`
Decorator: `api.depends('last_update_id.status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:285 | Không | - | last_update_status | - | - | - | - | - |

### `_compute_maintenance_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_maintenance_equipment | Tùy chỉnh Xboss | models/project.py:14 | Không | - | maintenance_request_count | - | - | - | - | - |

### `_compute_material_receipt_sheet_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log_qms | Tùy chỉnh Xboss | models/project_project.py:14 | Không | - | material_receipt_sheet_count | - | - | - | - | - |

### `_compute_meeting`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/project.py:11 | Không | - | meeting_count | - | - | - | - | - |

### `_compute_milestone_count`
Decorator: `api.depends('milestone_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:295 | Không | - | milestone_count | - | - | - | - | - |

### `_compute_milestone_reached_count`
Decorator: `api.depends('milestone_ids.is_reached')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:302 | Không | - | milestone_count_reached | - | - | - | - | - |

### `_compute_notes_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project_job_cost.py:38 | Không | - | notes_count | - | - | - | - | - |

### `_compute_pricing_type`
Decorator: `api.depends('sale_line_id', 'sale_line_employee_ids', 'allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:81 | Không | - | pricing_type | - | - | - | - | - |

### `_compute_privacy_visibility_warning`
Decorator: `api.depends('privacy_visibility')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:364 | Không | - | privacy_visibility_warning | - | - | - | - | - |

### `_compute_purchase_orders_count`
Decorator: `api.depends('analytic_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_purchase | Chuẩn Odoo | models/project_project.py:18 | Không | - | purchase_orders_count | - | 1 | - | - | - |

### `_compute_rating_request_deadline`
Decorator: `api.depends('rating_status', 'rating_status_period')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:279 | Không | - | rating_request_deadline | - | - | - | - | - |

### `_compute_remaining_hours`
Decorator: `api.depends('allow_timesheets', 'timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:85 | Không | - | is_project_overtime, remaining_hours | - | - | - | - | - |

### `_compute_resource_calendar_id`
Decorator: `api.depends_context('company')`, `api.depends('company_id', 'company_id.resource_calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:257 | Không | - | resource_calendar_id | - | - | - | - | - |

### `_compute_subcontractor_joborder_count`
Decorator: `api.depends('task_ids', 'task_ids.is_subcontractor_joborder')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:40 | Không | - | subcontractor_joborder_count | - | - | - | - | - |

### `_compute_task_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:54 | Không | - | closed_task_count, open_task_count, task_count | - | - | - | - | - |

### `_compute_timesheet_encode_uom_id`
Decorator: `api.depends('company_id', 'company_id.timesheet_encode_uom_id')`, `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:38 | Không | - | timesheet_encode_uom_id | - | - | - | - | - |

### `_compute_timesheet_product_id`
Decorator: `api.depends('allow_timesheets', 'allow_billable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:151 | Không | - | timesheet_product_id | - | - | - | - | ref sale_timesheet.time_product |

### `_compute_total_timesheet_time`
Decorator: `api.depends('timesheet_ids', 'timesheet_encode_uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:126 | Không | - | total_timesheet_time | - | - | - | - | - |

### `_compute_transmittal_documents`
Decorator: `api.depends('transmittion_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | transmittals_communication_document | Tùy chỉnh Xboss | models/project.py:20 | Không | - | transmittal_document_count | - | - | - | - | - |

### `_compute_warning_employee_rate`
Decorator: `api.depends('pricing_type', 'allow_timesheets', 'allow_billable', 'sale_line_employee_ids', 'sale_line_employee_ids.employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:160 | Không | - | warning_employee_rate | - | - | - | - | - |

### `_convert_project_uom_to_timesheet_encode_uom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:207 | Không | - | - | - | - | - | - | - |

### `_create_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:978 | Không | - | analytic_account_id | - | - | - | - | gọi _create_analytic_account_from_values |

### `_create_analytic_account_from_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:962 | Không | - | - | tạo account.analytic.account | - | 1 | - | - |

### `_default_inherit_assignments`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_project.py:24 | Không | - | - | - | - | - | - | - |

### `_default_limit_role_to_assignments`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_project.py:31 | Không | - | - | - | - | - | - | - |

### `_default_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:74 | Không | - | - | - | - | - | - | - |

### `_default_timesheet_product_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:27 | Không | - | - | - | - | - | - | ref sale_timesheet.time_product |

### `_domain_sale_line_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:17 | Không | - | - | - | - | - | - | - |

### `_ensure_sale_order_linked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:142 | Không | - | - | - | - | 1 | - | - |

### `_ensure_stage_has_same_company`
Decorator: `api.constrains('stage_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:640 | Không | - | - | - | - | - | - | - |

### `_fetch_sale_order_item_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:352 | Không | - | - | - | 1 | - | - | gọi _get_sale_order_items_query |

### `_fetch_sale_order_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:349 | Không | - | - | - | - | - | - | gọi _fetch_sale_order_item_ids |

### `_fetch_sale_order_items_per_project_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:336 | Không | - | - | - | 1 | - | - | gọi _fetch_sale_order_items,_get_sale_order_items_query |

### `_get_action_for_profitability_section`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_account | Chuẩn Odoo | models/project_project.py:78 | Không | - | - | - | - | - | - | - |

### `_get_add_purchase_items_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_account | Chuẩn Odoo | models/project_project.py:20 | Không | - | - | - | - | - | - | gọi _get_already_included_profitability_invoice_line_ids |

### `_get_already_included_profitability_invoice_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:859 | Không | - | - | - | - | - | - | - |

### `_get_construction_attachments_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:70 | Không | - | - | - | - | - | - | - |

### `_get_costs_items_from_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_account | Chuẩn Odoo | models/project_project.py:29 | Không | - | - | - | 1 | 2 | - | gọi _get_action_for_profitability_section,_get_profitability_sequence_per_invoice_type |

### `_get_default_favorite_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:100 | Không | - | - | - | - | - | - | - |

### `_get_milestones`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:888 | Không | - | - | - | - | - | - | - |

### `_get_profitability_items_from_aal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:414 | Không | - | action | - | - | 2 | - | gọi _get_profitability_sequence_per_invoice_type |

### `_get_profitability_sale_order_items_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:512 | Không | - | - | - | - | - | - | - |

### `_get_projects_for_invoice_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:69 | Không | - | - | - | 1 | - | - | - |

### `_get_revenues_items_from_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:638 | Không | - | ml_type | - | 1 | 1 | - | gọi _get_action_for_profitability_section,_get_profitability_sequence_per_invoice_type,_get_revenues_items_from_invoices_domain |

### `_get_revenues_items_from_invoices_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:624 | Không | - | - | - | - | - | - | gọi _get_already_included_profitability_invoice_line_ids |

### `_get_revenues_items_from_sol`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:525 | Không | - | - | - | - | 2 | - | gọi _get_profitability_sale_order_items_domain,_get_profitability_sequence_per_invoice_type,_get_service_policy_to_invoice_type |

### `_get_sale_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:471 | Không | - | - | - | - | 1 | - | gọi _get_sale_items_domain,get_sale_items_data |

### `_get_sale_items_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:454 | Không | - | - | - | - | 2 | - | - |

### `_get_sale_order_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:365 | Không | - | - | - | - | - | - | gọi _fetch_sale_order_items |

### `_get_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:362 | Không | - | - | - | - | - | - | gọi _get_sale_order_items |

### `_get_user_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:864 | Không | - | - | - | - | - | - | - |

### `_get_view_cache_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:71 | Có | 0/1 | - | - | - | - | - | - |

### `_init_data_analytic_account`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:182 | Không | - | - | - | - | - | - | - |

### `_inverse_allow_task_dependencies`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:385 | Không | - | - | - | - | - | - | - |

### `_inverse_company_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:261 | Không | - | company_id | - | - | - | The project and the associated partner must be linked to the same company.; The project's company cannot be changed if its analytic account has analytic lines or if more than one project is linked to  | - |

### `_inverse_is_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:88 | Không | - | favorite_user_ids | - | - | 1 | - | - |

### `_mail_get_message_subtypes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:675 | Có | 0/3 | - | - | - | - | - | ref project.mt_project_task_rating,project.mt_project_task_waiting |

### `_message_auto_subscribe_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project | Tùy chỉnh Xboss | models/project.py:13 | Có | 0/2 | - | - | - | 1 | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:685 | Có | 0/5 | - | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:222 | Không | - | stage_id | - | - | - | - | - |

### `_onchange_is_manage_with_gantt`
Decorator: `api.onchange('is_manage_with_gantt')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_operation | Tùy chỉnh Xboss | models/project_project.py:17 | Không | - | bryntum_auto_scheduling | - | - | - | - | - |

### `_onchange_planned_date`
Decorator: `api.onchange('date_start', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:416 | Không | - | - | - | - | - | - | - |

### `_order_field_to_sql`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:603 | Có | 1/0 | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | populate/project.py:29 | Không | - | - | - | - | - | - | - |

### `_project_role_create_assignment_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_project.py:37 | Không | - | inherit_assignments, limit_role_to_assignments | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:104 | Không | - | - | - | - | - | - | - |

### `_search_is_favorite`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:79 | Không | - | - | - | - | - | Operation not supported | - |

### `_search_is_internal_project`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:53 | Không | - | - | - | - | - | Invalid value: %s; Invalid operator: %s | - |

### `_search_is_milestone_exceeded`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:331 | Không | - | - | - | - | - | Invalid value: %s; Invalid operator: %s | - |

### `_search_is_project_overtime`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:97 | Không | - | - | - | - | - | Invalid value: %s; Invalid operator: %s | - |

### `_search_pricing_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:92 | Không | - | - | - | - | - | Operation not supported; Value does not exist in the pricing type | - |

### `_send_rating_all`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:995 | Không | - | - | - | - | - | - | - |

### `_sync_analytic_account_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_sequence | Tùy chỉnh Xboss | models/project_project.py:31 | Không | - | - | - | - | - | - | - |

### `_task_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_risk_management | Tùy chỉnh Xboss | models/project_project.py:14 | Không | - | task_count_risk | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:669 | Có | 2/0 | - | - | - | - | - | ref project.mt_project_stage_change |

### `_track_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:658 | Có | 0/3 | stage_id | - | - | - | - | - |

### `_unlink_except_contains_entries`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:186 | Không | - | - | - | - | - | - | ref hr_timesheet.timesheet_action_project |

### `_update_timesheets_sale_line_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:229 | Không | - | - | - | - | 1 | - | - |

### `action_billable_time_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:288 | Không | - | context, domain | - | - | - | - | - |

### `action_create_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:85 | Không | - | default_project_id | - | - | - | - | mở job.costing |

### `action_create_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:292 | Không | - | - | - | - | - | - | - |

### `action_expense_sheets_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_work_order_expense | Tùy chỉnh Xboss | models/project.py:21 | Không | - | - | - | - | - | - | - |

### `action_expense_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_work_order_expense | Tùy chỉnh Xboss | models/project.py:12 | Không | - | - | - | - | - | - | - |

### `action_kanban_view_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_project.py:57 | Không | - | - | - | - | - | - | gọi action_view_issues,action_view_tasks |

### `action_make_billable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:274 | Không | - | - | - | - | - | - | mở project.create.sale.order |

### `action_open_construction_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:78 | Không | - | - | - | - | - | - | - |

### `action_open_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:28 | Không | - | - | - | - | - | - | - |

### `action_open_customer_contract_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_creation_contract_change_order | Tùy chỉnh Xboss | models/project_project.py:44 | Không | - | - | - | - | - | - | - |

### `action_open_job_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:10 | Không | - | - | - | - | - | - | - |

### `action_open_job_orders_hr_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:141 | Không | - | - | - | - | - | - | - |

### `action_open_job_orders_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:128 | Không | - | - | - | - | - | - | - |

### `action_open_job_orders_vendor_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:150 | Không | - | - | - | - | - | - | - |

### `action_open_project_construction_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/project.py:27 | Không | - | - | - | - | - | - | - |

### `action_open_project_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:303 | Không | - | - | - | 1 | - | - | - |

### `action_open_project_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_purchase | Chuẩn Odoo | models/project_project.py:49 | Không | - | - | - | 1 | - | - | - |

### `action_open_project_vendor_bills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:836 | Không | - | - | - | 1 | - | - | - |

### `action_open_purchase_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:87 | Không | - | - | - | - | - | - | - |

### `action_open_sheet_labours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:57 | Không | - | - | - | - | - | - | - |

### `action_open_sheet_materials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:42 | Không | - | - | - | - | - | - | - |

### `action_open_sheet_overheads`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_dashboard | Tùy chỉnh Xboss | models/project.py:71 | Không | - | - | - | - | - | - | - |

### `action_open_subcontractor_job`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/project_project.py:118 | Không | - | - | - | - | - | - | - |

### `action_project_task_burndown_chart_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:702 | Không | - | stage_name_and_sequence_per_id | - | - | - | - | - |

### `action_projectmaintenance_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_maintenance_equipment | Tùy chỉnh Xboss | models/project.py:31 | Không | - | - | - | - | - | - | - |

### `action_show_phases`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_project_phases | Tùy chỉnh Xboss | models/project.py:11 | Không | - | domain | - | - | - | - | - |

### `action_transmittal_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | transmittals_communication_document | Tùy chỉnh Xboss | models/project.py:25 | Không | - | - | - | - | - | - | - |

### `action_view_all_rating`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:764 | Không | - | res_id, view_mode, views | - | - | - | - | - |

### `action_view_daily_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log | Tùy chỉnh Xboss | models/project_project.py:54 | Không | - | - | - | - | - | - | - |

### `action_view_issues`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/project_project.py:45 | Không | - | active_test, create | - | - | - | - | - |

### `action_view_material_receipt_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log_qms | Tùy chỉnh Xboss | models/project_project.py:22 | Không | - | - | - | - | - | - | - |

### `action_view_rfi_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/project.py:25 | Không | - | - | - | - | - | - | - |

### `action_view_sols`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:172 | Không | - | domain, views | - | - | - | - | ref sale_project.sale_order_line_view_form_editable,sale_project.view_order_line_tree_with_create,sale_project.sale_order_line_view_form_editable; gọi _fetch_sale_order_items |

### `action_view_sos`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:202 | Không | - | domain, res_id, views | - | - | 1 | - | gọi _fetch_sale_order_items |

### `action_view_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_risk_management | Tùy chỉnh Xboss | models/project_project.py:26 | Không | - | - | - | - | - | - | - |

### `action_view_tasks_analysis`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:781 | Không | - | - | - | - | - | - | - |

### `action_view_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:249 | Không | - | - | - | - | - | - | mở account.analytic.line |

### `action_view_work_tests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_daily_log_qms | Tùy chỉnh Xboss | models/project_project.py:34 | Không | - | - | - | - | - | - | - |

### `custom_action_project_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project.py:11 | Không | - | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/project.py:18 | Có | 0/2 | timesheet_product_id | - | - | - | - | ref sale_timesheet.time_product |

### `get_bryntum_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:131 | Không | - | - | - | - | 2 | - | - |

### `get_create_edit_project_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/project_project.py:204 | Không | - | - | - | - | - | - | - |

### `get_default_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:127 | Không | - | - | - | - | - | - | - |

### `get_last_update_or_default`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:818 | Không | - | - | - | - | - | - | - |

### `get_milestones`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:848 | Không | - | - | - | - | - | - | gọi _get_milestones |

### `get_project_calendar_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bryntum_gantt | Tùy chỉnh Xboss | models/project_project.py:35 | Không | - | - | - | - | - | - | - |

### `get_sale_items_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/project.py:433 | Không | - | - | - | - | 2 | - | gọi _get_sale_items_domain |

### `google_map_img`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website_construction_project_page | Tùy chỉnh Xboss | models/project.py:63 | Không | - | - | - | - | 1 | - | - |

### `google_map_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website_construction_project_page | Tùy chỉnh Xboss | models/project.py:68 | Không | - | - | - | - | 1 | - | - |

### `import_mpp_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_mpp_project_import | Tùy chỉnh Xboss | models/project_extension.py:22 | Không | - | linked_ids | tạo ? | - | 1 | - | - |

### `map_tasks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:430 | Không | - | display_in_project, project_id, tasks | - | - | - | - | gọi _map_tasks_default_valeus |

### `message_subscribe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:613 | Có | 0/2 | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:477 | Có | 0/2 | - | tạo project.task.type | - | 1 | - | - |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_sequence | Tùy chỉnh Xboss | models/project_project.py:59 | Có | 1/0 | - | - | - | - | - | - |

### `onchange_project_team`
Decorator: `api.onchange('project_team_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_project_team | Tùy chỉnh Xboss | models/project.py:9 | Không | - | project_engineer_id, security_guard_ids, store_officer_ids, team_member_ids, user_id | - | - | - | - | - |

### `project_to_jobcost_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project.py:27 | Không | - | - | - | - | - | - | - |

### `project_update_all_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:722 | Không | - | - | - | - | - | - | - |

### `show_inspection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_inspection | Tùy chỉnh Xboss | models/project.py:10 | Không | - | context, domain | - | - | - | - | - |

### `show_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/project_project.py:26 | Không | - | domain | - | - | - | - | - |

### `show_jobcost_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/project.py:23 | Không | - | domain | - | - | - | - | - |

### `toggle_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:740 | Không | - | favorite_user_ids | - | - | 1 | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/project_project.py:590 | Có | 3/3 | - | - | - | - | - | - |

### `view_notes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/project_job_cost.py:43 | Không | - | domain | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| hotfix_cc1_project_operation | models/project_importer.py:124 | `ProjectProjectImport` | `import_mpp_tasks` | `import_mpp_tasks` | project.project |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| open_create_project | Create a Project | form | - | {"default_allow_billable": 0} | project |
| open_view_project_all | Projects | kanban,tree,form | [] | - | project |
| open_view_project_all_group_stage | Projects | kanban,tree,form,calendar,activity | [] | {} | project |
| open_view_project_all_config | Projects | tree,kanban,form | [] | {} | project |
| open_view_project_all_config_group_stage | Projects | tree,kanban,form,calendar,activity | [] | {} | project |
| open_view_project_job_all_config | Projects | kanban,form | [] | {} | odoo_job_costing_management |
| job_cost_sheet_dashboard_action | Project Dashboard | kanban,form | [] | - | job_costing_dashboard |
| job_cost_sheet_dashboard_action | Project Dashboard | kanban,form | [] | - | job_costing_dashboard |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_projects | Projects | - | - | project |
| menu_projects_group_stage | Projects | - | project.group_project_stages | project |
| menu_projects_config_group_stage | Projects | - | project.group_project_stages | project |
| menu_projects_config | Projects | - | - | project |
| menu_project_submenu_add | Projects | project_risk_management.menu_risk_projects_tasks | - | project_risk_management |
| menu_job_projects | Projects | menu_job_cost_project | - | odoo_job_costing_management |
| job_cost_sheet_dashboard_menu | Dashboard | odoo_job_costing_management.menu_job_managmt | - | job_costing_dashboard |
| odoo_job_costing_management.menu_job_projects | Projects | odoo_job_costing_management.menu_job_cost_project | - | job_costing_dashboard |
| job_cost_sheet_dashboard_menu | Dashboard | odoo_job_costing_management.menu_job_managmt | - | job_costing_dashboard |
| odoo_job_costing_management.menu_job_projects | Projects | odoo_job_costing_management.menu_job_cost_project | - | job_costing_dashboard |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| timesheet_report_project | Timesheets | qweb-pdf | hr_timesheet.report_timesheet_project | - | hr_timesheet |
| project_report | Project Report | qweb-pdf | odoo_job_costing_management.project_report_id | - | odoo_job_costing_management |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_rating_project | Project: Send rating | None days | - | model._send_rating_all() | project |
| ir_cron_auto_generate_daily_logs | Project Daily Log: Auto Generate Daily Logs | 1 days | - | today = (datetime.datetime.now() + datetime.timedelta(hours=7)).date() projects = model.search([('auto_generate_daily_log', '=', True)]) if projects:     existing = env['project.daily.log'].search([   | xb_project_daily_log |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| project_done_email_template | Project: Project Completed | Project status - {{ object.name }} | - | {{ object.partner_id.id }} | project |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| project_comp_rule | Project: multi-company | [('company_id', 'in', company_ids + [False])] | - | - | project |
| project_project_manager_rule | Project: project manager: see all | [(1, '=', 1)] | ['project.group_project_manager'] | - | project |
| project_public_members_rule | Project: employees: following required for follower-only projects | ['\|',                                         ('privacy_visibility', '!=', 'followers'),                                         ('message_partner_ids', 'in', [user.partner_id.id])                    | ['base.group_user'] | - | project |
| project_project_rule_portal | Project: portal users: portal and following | [             '&',                 ('privacy_visibility', '=', 'portal'),                 ('message_partner_ids', 'child_of', [user.partner_id.commercial_partner_id.id]),         ] | ['base.group_portal'] | - | project |
| project_team_members | Rule for Client and employee Access | ['\|',('user_id', '=', user.id),('members', 'in', [user.id])] | ['project.group_project_user'] | - | xb_project |
| bryntum_gantt_project_by_company | Project: project multi-company | [('company_id', 'in', company_ids + [False])] | - | - | bryntum_gantt |
| project_user_rule | User Rule | ['\|',('user_id', '=',user.id),('members', 'in',[user.id])] | ['project.group_project_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_project |
| project_manager_rule | Manager Rule | [(1, '=', 1)] | ['project.group_project_manager'] | {'read': 'True'} | cc1_project |
| project_administrator_rule | Administrator Rule | [(1, '=', 1)] | ['cc1_project.group_project_administrator'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_project |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | R--- | project |
| `project.group_project_manager` | RWCD | project |
| `base.group_user` | R--- | project |
| `base.group_portal` | R--- | project |
| `hr_timesheet.group_hr_timesheet_user` | R--- | hr_timesheet |
| `project.group_project_user` | RWC- | bryntum_gantt |
| `project.group_project_manager` | R--- | cc1_project |
| `cc1_project.group_project_administrator` | RWCD | cc1_project |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `hr_timesheet.group_hr_timesheet_user` | User: own timesheets only | base.group_user |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `cc1_project.group_project_administrator` | Administrator | base.group_user |
| `sale_timesheet.base.group_user` | - | uom.group_uom |
| `xb_cons_kpi_data.project.group_project_manager` | - | group_kpi_board_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_job_costing_management/models/project_project.py:96 action_open_document | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | hotfix_cc1_project_operation/models/project_importer.py:124 | Gán thay hàm ProjectProjectImport.import_mpp_tasks = import_mpp_tasks: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_hr_timesheet_timer/models/project.py:8 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | project_sequence/models/project_project.py:39 _compute_display_name | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | website_construction_project_page/models/project.py:63 google_map_img | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | website_construction_project_page/models/project.py:68 google_map_link | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_project/models/project.py:13 _message_auto_subscribe_followers | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_project/models/project.py:36 show_action_tasks | Tham chiếu cứng: project.act_project_project_2_project_task_all |
| sudo | Trung bình | bryntum_gantt/models/project_project.py:131 get_bryntum_values | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_job_costing_management/models/project_project.py:103 action_create_job_order | Tham chiếu cứng: project.view_task_form2 |
| sudo | Trung bình | cc1_mpp_project_import/models/project_extension.py:22 import_mpp_tasks | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_job_costing_management/models/project_project.py:45 _compute_business_unit_domain | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_project_issue/models/project_project.py:9 | Trường issue_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_project.py:11 | Trường calendar_exception_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | bryntum_gantt/models/project_project.py:18 | Trường budget không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_daily_log/models/project_project.py:9 | Trường daily_log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_daily_log/models/project_project.py:14 | Trường daily_log_template_config_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_daily_log/models/project_project.py:20 | Trường daily_log_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_daily_log/models/project_project.py:35 | Trường auto_generate_daily_log không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/project.py:21 | Trường job_cost_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/project_job_cost.py:24 | Trường notes_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | construction_maintenance_equipment/models/project.py:8 | Trường custom_maintenance_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | construction_maintenance_equipment/models/project.py:25 | Trường maintenance_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | transmittals_communication_document/models/project.py:8 | Trường transmittion_ids không có trên view nào đã quét |
| overrides_core | Thông tin | bryntum_gantt/models/project_project.py:40 copy | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | project_role/models/project_project.py:57 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | project_sequence/models/project_project.py:68 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | project_sequence/models/project_project.py:85 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project_issue/models/project_project.py:36 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_timesheet_timer/models/project.py:8 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/project_project.py:108 action_view_tasks | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | project_sequence/models/project_project.py:39 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_project_daily_log/data/ir_cron_data.xml | Cron Project Daily Log: Auto Generate Daily Logs (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: xb_quality_material_acceptance, xb_quality_work_acceptance
