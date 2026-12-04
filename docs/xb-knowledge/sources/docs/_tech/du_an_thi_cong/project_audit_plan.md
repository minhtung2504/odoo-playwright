# Hồ sơ kỹ thuật: `project.audit.plan`

Mô tả: Audit Plan  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Audit Plan, _order=start_date desc, id desc

## Số liệu

- Trường: 24 (Xboss 24, chuẩn bị sửa 0)
- Hàm: 40 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 1; record rule 5
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 5, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_project_audit | Tùy chỉnh Xboss | define | models/project_audit_plan.py:51 |
| hotfix_xb_project_audit | Tùy chỉnh Xboss | extend | models/project_audit_plan.py:8 |
| hotfix_xb_project_audit_edit_view | Tùy chỉnh Xboss | extend | models/project_audit_plan.py:4 |
| xb_project_audit_dashboard | Tùy chỉnh Xboss | extend | models/project_audit_plan.py:64 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | - | compute `_compute_state` (lưu) | `draft` = Draft; `submitted` = Submitted; `approved` = Approved; `rejected` = Rejected; `cancelled` = Cancelled | xb_project_audit:57 | - |
| Reference | `name` | Char | Tùy chỉnh Xboss | True | True | lambda self: _('New') | - | - | xb_project_audit:72 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | xb_project_audit:79 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_project_audit:86 | - |
| Departments | `department_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_ids` (lưu) | hr.department | xb_project_audit:91 | - |
| Evaluation Department | `audit_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.audit.department | xb_project_audit:101 | - |
| Auditor | `auditor_ids` | Many2many | Tùy chỉnh Xboss | True | - | lambda self: self.env.user | - | res.users | xb_project_audit:107 | - |
| BOD Representative | `bod_representative_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_project_audit:117 | - |
| - | `bod_representative_ids_domain` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_bod_representative_ids_domain` | - | xb_project_audit:125 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_project_audit:128 | - |
| End Date | `end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_audit:133 | - |
| Audit Start Date | `audit_start_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_audit_dates` (lưu) | - | xb_project_audit:137 | - |
| Audit End Date | `audit_end_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_audit_dates` (lưu) | - | xb_project_audit:142 | - |
| Project Category | `project_category_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `project_id.project_category_id` | project.category | xb_project_audit:147 | - |
| Audit Type | `audit_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.audit.type | xb_project_audit:154 | - |
| Status | `stage_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.audit.plan.stage | xb_project_audit:160 | - |
| Audits | `audit_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.audit | xb_project_audit:168 | - |
| Document Attachments | `attachment_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.audit.plan.attachment | xb_project_audit:174 | - |
| Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_project_audit:180 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_project_audit:181 | - |
| Progress | `progress` | Selection | Tùy chỉnh Xboss | - | True | - | compute `_compute_progress_and_color` | `late` = Behind Schedule; `not_due` = Not Yet Due; `in_progress` = In Progress; `done` = Completed | xb_project_audit:186 | - |
| Progress Color | `progress_color` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_progress_and_color` | - | xb_project_audit:197 | - |
| Upcoming Reminder Sent | `reminder_upcoming_sent` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_project_audit:202 | - |
| Overdue Reminder Sent | `reminder_overdue_sent` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_project_audit:207 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `audit_end_date` | compute | ['audit_ids.start_date', 'audit_ids.end_date'] | xb_project_audit |
| `audit_start_date` | compute | ['audit_ids.start_date', 'audit_ids.end_date'] | xb_project_audit |
| `audit_type_id` | default_get | - | xb_project_audit |
| `auditor_ids` | field_default | lambda self: self.env.user | xb_project_audit |
| `bod_representative_ids` | onchange | ['project_id'] | xb_project_audit _onchange_project_id_autofill |
| `bod_representative_ids_domain` | compute | ['project_id.user_id', 'project_id.members'] | xb_project_audit |
| `company_id` | field_default | lambda self: self.env.company | xb_project_audit |
| `department_ids` | compute | ['auditor_ids'] | xb_project_audit |
| `name` | field_default | lambda self: _('New') | xb_project_audit |
| `name` | create_override | - | xb_project_audit |
| `progress` | compute | ['start_date', 'end_date', 'audit_end_date'] | xb_project_audit |
| `progress_color` | compute | ['start_date', 'end_date', 'audit_end_date'] | xb_project_audit |
| `project_category_id` | related | project_id.project_category_id | - |
| `reminder_overdue_sent` | field_default | - | xb_project_audit |
| `reminder_upcoming_sent` | field_default | - | xb_project_audit |
| `stage_id` | default_get | - | xb_project_audit |
| `state` | compute | ['stage_id', 'stage_id.related_state'] | xb_project_audit |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_project_id_autofill` | project_id | bod_representative_ids | xb_project_audit/models/project_audit_plan.py:281 |
| `_onchange_start_date_check` | start_date, company_id | - | hotfix_xb_project_audit/models/project_audit_plan.py:12 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `state` | `_compute_state` | Có | stage_id, stage_id.related_state | xb_project_audit/models/project_audit_plan.py:254 |
| `department_ids` | `_compute_department_ids` | Có | auditor_ids | xb_project_audit/models/project_audit_plan.py:266 |
| `bod_representative_ids_domain` | `_compute_bod_representative_ids_domain` | Không | project_id.user_id, project_id.members | xb_project_audit/models/project_audit_plan.py:271 |
| `audit_start_date` | `_compute_audit_dates` | Có | audit_ids.start_date, audit_ids.end_date | xb_project_audit/models/project_audit_plan.py:245 |
| `audit_end_date` | `_compute_audit_dates` | Có | audit_ids.start_date, audit_ids.end_date | xb_project_audit/models/project_audit_plan.py:245 |
| `progress` | `_compute_progress_and_color` | Không | start_date, end_date, audit_end_date | xb_project_audit/models/project_audit_plan.py:221 |
| `progress_color` | `_compute_progress_and_color` | Không | start_date, end_date, audit_end_date | xb_project_audit/models/project_audit_plan.py:221 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_dates` | start_date, end_date | End date cannot be before start date. | xb_project_audit/models/project_audit_plan.py:334 |
| `_check_start_date_not_past` | start_date, company_id | f"{_('Invalid Start Date')}\n\n{plan._start_date_not_past_message()}" | hotfix_xb_project_audit/models/project_audit_plan.py:26 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Execute Audit | `action_execute_audit` | object | - | - | - | xb_project_audit |
| Open Audit | `action_open_audit` | object | - | - | - | xb_project_audit |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_start_date_not_past`
Decorator: `api.constrains('start_date', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:340 | Không | - | - | - | - | - | %s  %s | - |
| 2 | hotfix_xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:26 | Không | - | - | - | - | - | f"{_('Invalid Start Date')}\n\n{plan._start_date_not_past_message()}" | - |

### `_create_audit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:363 | Không | - | - | tạo project.audit | - | 1 | - | gọi _prepare_audit_vals |
| 2 | hotfix_xb_project_audit_edit_view | Tùy chỉnh Xboss | models/project_audit_plan.py:7 | Có | 3/0 | - | - | - | 1 | - | - |

### `_onchange_start_date_check`
Decorator: `api.onchange('start_date', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:294 | Không | - | - | - | - | - | - | gọi _start_date_not_past_message |
| 2 | hotfix_xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:12 | Không | - | - | - | - | - | - | gọi _start_date_not_past_message |

### `_check_dates`
Decorator: `api.constrains('start_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:334 | Không | - | - | - | - | - | End date cannot be before start date. | - |

### `_compute_audit_dates`
Decorator: `api.depends('audit_ids.start_date', 'audit_ids.end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:245 | Không | - | audit_end_date, audit_start_date | - | - | - | - | - |

### `_compute_bod_representative_ids_domain`
Decorator: `api.depends('project_id.user_id', 'project_id.members')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:271 | Không | - | bod_representative_ids_domain | - | - | - | - | - |

### `_compute_department_ids`
Decorator: `api.depends('auditor_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:266 | Không | - | department_ids | - | - | - | - | - |

### `_compute_progress_and_color`
Decorator: `api.depends('start_date', 'end_date', 'audit_end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:221 | Không | - | progress, progress_color | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('stage_id', 'stage_id.related_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:254 | Không | - | state | - | - | - | - | - |

### `_count_plans_in_year`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:78 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain |

### `_cron_audit_plan_reminders`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:400 | Không | - | reminder_overdue_sent, reminder_upcoming_sent | - | - | - | - | - |

### `_dashboard_company_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:68 | Không | - | - | - | - | - | - | - |

### `_get_ncr_dashboard_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:460 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain,_ncr_bucket_for,_ncr_build_stacked,_ncr_named_rows,_ncr_stage_bucket_map,_ncr_status_rows |

### `_get_onsite_dashboard_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:287 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain,_group_counts_to_rows,_onsite_line_year_domain |

### `_get_progress`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:228 | Không | - | - | - | - | - | - | - |

### `_group_counts_to_rows`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:240 | Không | - | - | - | - | - | - | - |

### `_ncr_bucket_for`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:375 | Không | - | - | - | - | - | - | - |

### `_ncr_build_stacked`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:421 | Không | - | - | - | - | - | - | - |

### `_ncr_named_rows`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:403 | Không | - | - | - | - | - | - | - |

### `_ncr_stage_bucket_map`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:366 | Không | - | - | - | - | - | - | ref xmlid |

### `_ncr_status_rows`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:386 | Không | - | - | - | - | - | - | - |

### `_ncr_year_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:343 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain |

### `_onchange_project_id_autofill`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:281 | Không | - | bod_representative_ids | - | - | - | - | - |

### `_onsite_line_year_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:228 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain |

### `_prepare_audit_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:352 | Không | - | - | - | - | - | - | - |

### `_project_code`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:531 | Không | - | - | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:262 | Không | - | - | - | - | - | - | - |

### `_schedule_creator_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:388 | Không | - | - | - | - | - | - | activity_schedule |

### `_serialize_audit_row`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:584 | Không | - | - | - | - | - | - | gọi _project_code |

### `_serialize_plan_row`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:567 | Không | - | - | - | - | - | - | gọi _project_code |

### `_start_date_not_past_message`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:287 | Không | - | - | - | - | - | - | - |

### `_text_search_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:546 | Không | - | - | - | - | - | - | - |

### `_year_date_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:539 | Không | - | - | - | - | - | - | - |

### `action_execute_audit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:380 | Không | - | - | - | - | - | - | gọi _create_audit |

### `action_open_audit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:374 | Không | - | - | - | - | - | - | - |

### `action_submit_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:685 | Không | - | stage_id | - | - | - | Pending approval stage was not found.; Select draft audit plans to submit for approval. | ref xb_project_audit.stage_audit_plan_pending |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:308 | Có | 1/0 | name | tạo ? | - | - | - | số CT project.audit.plan |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit | Tùy chỉnh Xboss | models/project_audit_plan.py:317 | Có | 0/3 | audit_type_id, stage_id | - | - | - | - | - |

### `get_dashboard_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:92 | Không | - | - | - | - | - | - | gọi _count_plans_in_year,_dashboard_company_domain,_get_ncr_dashboard_data,_get_onsite_dashboard_data |

### `get_plan_result_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_audit_dashboard | Tùy chỉnh Xboss | models/project_audit_plan.py:612 | Không | - | - | - | - | - | - | gọi _dashboard_company_domain,_serialize_audit_row,_serialize_plan_row,_text_search_domain,_year_date_domain |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_audit_plan | Audit Plans | kanban,tree,form,calendar | - | - | xb_project_audit |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_xb_audit_plan | Audit Plans | xb_project_audit.menu_xb_audit_root | - | xb_project_audit |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_audit_plan_reminders | Project Audit: Plan upcoming / overdue reminders | 1 days | - | model._cron_audit_plan_reminders() | xb_project_audit |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_project_audit_plan_company | Project Audit Plan: multi-company | [('project_id.company_id', 'in', company_ids + [False])] | - | - | xb_project_audit |
| rule_project_audit_plan_manager | Project Audit Plan: Project Manager | [(1, '=', 1)] | ['project.group_project_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_project_audit |
| rule_project_audit_plan_user_access | Project Audit Plan: User Access | ['\|', '\|', '\|', ('create_uid', '=', user.id), ('auditor_ids', 'in', [user.id]), ('bod_representative_ids', 'in', [user.id]), ('project_id.user_id', '=', user.id)] | ['project.group_project_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_project_audit |
| rule_project_audit_plan_member_viewer | viewer | [('project_id.members', 'in', [user.id])] | ['project.group_project_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_project_audit |
| project_audit_plan_rule_multi_comp | Project Audit Plan: multi-company rule | [('company_id', 'in', company_ids + [False])] | - | - | xb_project_audit |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| project.audit.plan | Audit Plan | AP | 5 | - | xb_project_audit |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWC- | xb_project_audit |
| `project.group_project_manager` | RWCD | xb_project_audit |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_project_audit/models/project_audit_plan.py:363 _create_audit | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_project_audit_edit_view/models/project_audit_plan.py:7 _create_audit | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_project_audit_dashboard/models/project_audit_plan.py:366 _ncr_stage_bucket_map | Tham chiếu cứng: xmlid |
| env_ref | Trung bình | xb_project_audit_dashboard/models/project_audit_plan.py:685 action_submit_for_approval | Tham chiếu cứng: xb_project_audit.stage_audit_plan_pending |
| field_not_on_view | Thấp | xb_project_audit/models/project_audit_plan.py:86 | Trường department_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_audit/models/project_audit_plan.py:101 | Trường audit_department_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_audit/models/project_audit_plan.py:168 | Trường audit_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_audit/models/project_audit_plan.py:202 | Trường reminder_upcoming_sent không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_audit/models/project_audit_plan.py:207 | Trường reminder_overdue_sent không có trên view nào đã quét |
| cron | Thông tin | xb_project_audit/data/ir_cron_data.xml | Cron Project Audit: Plan upcoming / overdue reminders (1 days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Open Audit

- Điểm vào: Open Audit (hàm action_open_audit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_audit (models/project_audit_plan.py:374), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Execute Audit

- Điểm vào: Execute Audit (hàm action_execute_audit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_audit (models/project_audit_plan.py:380), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _create_audit
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_project_audit (models/project_audit_plan.py:308), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
