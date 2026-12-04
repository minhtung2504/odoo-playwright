# Hồ sơ kỹ thuật: `project.progress.report`

Loại: model  
Kế thừa: `portal.mixin`, `mail.thread`, `mail.activity.mixin`, `format.address.mixin`  

## Số liệu

- Trường: 21 (Xboss 21, chuẩn bị sửa 0)
- Hàm: 16 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 4 (Xboss 4); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 1, 'Trung bình': 2, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_job_deliverable | Tùy chỉnh Xboss | define | models/project_progress_report.py:7 |
| hotfix_xb_job_deliverable | Tùy chỉnh Xboss | extend | models/project_progress_report.py:4 |
| job_deliverable_portal | Tùy chỉnh Xboss | extend | models/project_progress_report.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | get_default_name | - | - | xb_job_deliverable:13 | - |
| Job Order/Subcontractor Job | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_job_deliverable:14 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_project_id` (lưu) | project.project | xb_job_deliverable:15 | hotfix_xb_job_deliverable |
| Type | `progress_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `customer` = Customer; `vendor` = Vendor | xb_job_deliverable:16 | - |
| Sales Contract | `sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | xb_job_deliverable:17 | - |
| Is Subcontractor Job Order | `is_subcontractor_joborder` | Boolean | Tùy chỉnh Xboss | - | - | - | related `task_id.is_subcontractor_joborder` | - | xb_job_deliverable:18 | - |
| Subcontractor's Contract | `purchase_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_job_deliverable:19 | - |
| Week Start Date | `week_start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_deliverable:20 | - |
| Week End Date | `week_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_deliverable:21 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `submit` = Submitted; `approve` = Approved; `reject` = Rejected | xb_job_deliverable:22 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | xb_job_deliverable:28 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | False | False | - | compute `_compute_company_id` (lưu) | res.company | xb_job_deliverable:34 | - |
| - | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.contract_ref_no` | - | xb_job_deliverable:42 | - |
| Task Deliverables | `task_deliverable_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | task.deliverable.custom | xb_job_deliverable:56 | - |
| Total Executed Value | `total_executed_value` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_executed_value` (lưu) | - | xb_job_deliverable:57 | - |
| - | `total_previous_cumulative_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_amounts` | - | xb_job_deliverable:59 | - |
| - | `total_current_cumulative_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_amounts` | - | xb_job_deliverable:60 | - |
| - | `total_remaining_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_amounts` | - | xb_job_deliverable:61 | - |
| Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_deliverable:62 | - |
| Customer/Vendor | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.partner_id` | res.partner | xb_job_deliverable:63 | job_deliverable_portal |
| Progress Report Approver | `progress_approval_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.progress_approval_user_id` | res.users | xb_job_deliverable:64 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | compute | ['purchase_order_id.company_id', 'sale_order_id.company_id', 'project_id.company_id'] | xb_job_deliverable |
| `contract_ref_no` | related | purchase_order_id.contract_ref_no | - |
| `currency_id` | compute | ['sale_order_id.currency_id', 'purchase_order_id.currency_id'] | xb_job_deliverable |
| `is_subcontractor_joborder` | related | task_id.is_subcontractor_joborder | - |
| `name` | field_default | get_default_name | xb_job_deliverable |
| `partner_id` | related | purchase_order_id.partner_id | - |
| `progress_approval_user_id` | related | purchase_order_id.progress_approval_user_id | - |
| `progress_type` | action_context | 'customer' | xb_job_deliverable job_order_project_progress_report_action |
| `progress_type` | action_context | 'vendor' | xb_job_deliverable subcontractor_job_project_progress_report_action |
| `progress_type` | action_context | 'customer' | xb_job_deliverable action_progress_report_ab |
| `progress_type` | action_context | 'vendor' | xb_job_deliverable action_progress_report_bb |
| `project_id` | compute | ['task_id.project_id', 'purchase_order_id.contract_project_id', 'sale_order_id.contract_project_id'] | hotfix_xb_job_deliverable |
| `state` | field_default | draft | xb_job_deliverable |
| `task_deliverable_ids` | onchange | ['sale_order_id', 'purchase_order_id', 'week_start_date', 'week_end_date'] | xb_job_deliverable onchange_sale_order_id |
| `total_current_cumulative_amount` | compute | ['task_deliverable_ids.previous_cumulative_amount', 'task_deliverable_ids.current_cumulative_amount', 'task_deliverable_ids.remaining_amount', 'task_deliverable_ids.display_type'] | xb_job_deliverable |
| `total_executed_value` | compute | ['task_deliverable_ids.executed_value', 'task_deliverable_ids.display_type'] | xb_job_deliverable |
| `total_previous_cumulative_amount` | compute | ['task_deliverable_ids.previous_cumulative_amount', 'task_deliverable_ids.current_cumulative_amount', 'task_deliverable_ids.remaining_amount', 'task_deliverable_ids.display_type'] | xb_job_deliverable |
| `total_remaining_amount` | compute | ['task_deliverable_ids.previous_cumulative_amount', 'task_deliverable_ids.current_cumulative_amount', 'task_deliverable_ids.remaining_amount', 'task_deliverable_ids.display_type'] | xb_job_deliverable |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_sale_order_id` | sale_order_id, purchase_order_id, week_start_date, week_end_date | task_deliverable_ids | xb_job_deliverable/models/project_progress_report.py:73 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `project_id` | `_compute_project_id` | Có | task_id.project_id, purchase_order_id.contract_project_id, sale_order_id.contract_project_id | hotfix_xb_job_deliverable/models/project_progress_report.py:11 |
| `currency_id` | `_compute_currency_id` | Có | sale_order_id.currency_id, purchase_order_id.currency_id | xb_job_deliverable/models/project_progress_report.py:101 |
| `company_id` | `_compute_company_id` | Có | purchase_order_id.company_id, sale_order_id.company_id, project_id.company_id | xb_job_deliverable/models/project_progress_report.py:45 |
| `total_executed_value` | `_compute_total_executed_value` | Có | task_deliverable_ids.executed_value, task_deliverable_ids.display_type | xb_job_deliverable/models/project_progress_report.py:79 |
| `total_previous_cumulative_amount` | `_compute_total_amounts` | Không | task_deliverable_ids.previous_cumulative_amount, task_deliverable_ids.current_cumulative_amount, task_deliverable_ids.remaining_amount, task_deliverable_ids.display_type | xb_job_deliverable/models/project_progress_report.py:88 |
| `total_current_cumulative_amount` | `_compute_total_amounts` | Không | task_deliverable_ids.previous_cumulative_amount, task_deliverable_ids.current_cumulative_amount, task_deliverable_ids.remaining_amount, task_deliverable_ids.display_type | xb_job_deliverable/models/project_progress_report.py:88 |
| `total_remaining_amount` | `_compute_total_amounts` | Không | task_deliverable_ids.previous_cumulative_amount, task_deliverable_ids.current_cumulative_amount, task_deliverable_ids.remaining_amount, task_deliverable_ids.display_type | xb_job_deliverable/models/project_progress_report.py:88 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_week_start_date_and_week_end_date` | week_start_date, week_end_date | Week start date must be before week end date. | xb_job_deliverable/models/project_progress_report.py:67 |
| `_unlink_except_draft` | - | You cannot delete Project Progress Reports that are not in Draft state. | xb_job_deliverable/models/project_progress_report.py:210 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_job_deliverable |
| Approve | `action_approve` | object | state != 'submit' | - | - | xb_job_deliverable |
| Reject | `action_reject` | object | state == 'reject' | - | - | xb_job_deliverable |
| Draft | `action_draft` | object | state != 'reject' | - | - | xb_job_deliverable |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_week_start_date_and_week_end_date`
Decorator: `api.constrains('week_start_date', 'week_end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:67 | Không | - | - | - | - | - | Week start date must be before week end date. | - |

### `_compute_company_id`
Decorator: `api.depends('purchase_order_id.company_id', 'sale_order_id.company_id', 'project_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:45 | Không | - | company_id | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('sale_order_id.currency_id', 'purchase_order_id.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:101 | Không | - | currency_id | - | - | - | - | - |

### `_compute_project_id`
Decorator: `api.depends('task_id.project_id', 'purchase_order_id.contract_project_id', 'sale_order_id.contract_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:11 | Không | - | project_id | - | - | - | - | - |

### `_compute_total_amounts`
Decorator: `api.depends('task_deliverable_ids.previous_cumulative_amount', 'task_deliverable_ids.current_cumulative_amount', 'task_deliverable_ids.remaining_amount', 'task_deliverable_ids.display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:88 | Không | - | total_current_cumulative_amount, total_previous_cumulative_amount, total_remaining_amount | - | - | - | - | - |

### `_compute_total_executed_value`
Decorator: `api.depends('task_deliverable_ids.executed_value', 'task_deliverable_ids.display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:79 | Không | - | total_executed_value | - | - | - | - | - |

### `_unlink_except_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:210 | Không | - | - | - | - | - | You cannot delete Project Progress Reports that are not in Draft state. | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:197 | Không | - | state | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:205 | Không | - | state | - | - | - | - | - |

### `action_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:201 | Không | - | state | - | - | - | - | - |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:193 | Không | - | state | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:216 | Không | - | - | - | - | - | You cannot duplicate a progress report. | **ghi đè không super** |

### `fetch_task_deliverable_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:111 | Không | - | task_deliverable_ids | tạo task.deliverable.custom | - | - | - | gọi prepare_task_deliverable_values |

### `get_default_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:10 | Không | - | - | - | - | - | - | - |

### `onchange_sale_order_id`
Decorator: `api.onchange('sale_order_id', 'purchase_order_id', 'week_start_date', 'week_end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:73 | Không | - | task_deliverable_ids | - | - | - | - | gọi prepare_task_deliverable_values |

### `prepare_task_deliverable_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/project_progress_report.py:116 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| job_order_project_progress_report_action | Project Progress Report | tree,form | - | {'default_progress_type': 'customer'} | xb_job_deliverable |
| subcontractor_job_project_progress_report_action | Project Progress Report | tree,form | - | {'default_progress_type': 'vendor'} | xb_job_deliverable |
| action_progress_report_ab | Progress Report AB | tree,form | [('progress_type', '=', 'customer')] | {'default_progress_type': 'customer', 'search_default_groupby_sale_order': 1} | xb_job_deliverable |
| action_progress_report_bb | Progress Report BB' | tree,form | [('progress_type', '=', 'vendor')] | {'default_progress_type': 'vendor', 'search_default_groupby_purchase_order': 1} | xb_job_deliverable |

## Menu

không có

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_portal_submit_progress_report | Portal Submit Progress Report Action | code | - | job_deliverable_portal |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| project_progress_report_company_rule | Project Progress Report multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_job_deliverable |
| project_progress_report_project_user_rule | Project Progress Report: project members | ['\|', '\|', '\|', '\|', '\|', '\|',                 ('project_id.user_id', '=', user.id),                 ('project_id.members', 'in', [user.id]),                 ('purchase_order_id.contract_project | ['project.group_project_user'] | - | xb_job_deliverable |
| project_progress_report_project_manager_rule | Project Progress Report: all (project administrators) | [(1, '=', 1)] | ['project.group_project_manager'] | - | xb_job_deliverable |
| project_progress_report_custom_portal_rule | Project Progress Report | [('partner_id','child_of',[user.partner_id.commercial_partner_id.id])] | ['base.group_portal'] | - | job_deliverable_portal |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | xb_job_deliverable |
| `base.group_portal` | RWC- | job_deliverable_portal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_job_deliverable/models/project_progress_report.py:216 copy | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sensitive_button_no_group | Trung bình | xb_job_deliverable/views/project_progress_report_views.xml project_progress_report_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_deliverable/views/project_progress_report_views.xml project_progress_report_form | Nút Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_job_deliverable/models/project_progress_report.py:28 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/project_progress_report.py:34 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/project_progress_report.py:42 | Trường contract_ref_no không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/project_progress_report.py:64 | Trường progress_approval_user_id không có trên view nào đã quét |
