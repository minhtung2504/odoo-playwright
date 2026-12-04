# Hồ sơ kỹ thuật: `crossovered.budget`

Mô tả: Budget  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Budget

## Số liệu

- Trường: 19 (Xboss 19, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 11 (Xboss 11); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 10, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_budget | Tùy chỉnh Xboss | define | models/crossovered_budget.py:9 |
| job_costing_budget_contracting | Tùy chỉnh Xboss | extend | models/crossovered_budget.py:6 |
| xb_account_budget_job_costing | Tùy chỉnh Xboss | extend | models/crossovered_budget.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Budget Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_budget:14 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_account_budget:15 | - |
| Start Date | `date_from` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_budget:16 | - |
| End Date | `date_to` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_budget:17 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | draft | - | `draft` = Draft; `confirm` = Confirmed; `revised` = Revised; `validate` = Validated; `done` = Done; `cancel` = Cancelled | xb_account_budget:18 | - |
| Budget Lines | `crossovered_budget_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | crossovered.budget.line | xb_account_budget:26 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_account_budget:30 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_account_budget:31 | - |
| Posted Journal Items Only | `posted_items_only` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_budget:32 | - |
| Planned Amount | `planned_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_planned_amount` | - | xb_account_budget:38 | - |
| Actual Amount | `practical_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_practical_amount` | - | xb_account_budget:43 | - |
| Theoretical Amount | `theoretical_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_theoretical_amount` | - | xb_account_budget:48 | - |
| Actual vs Planned % | `practical_planned_pct` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_practical_planned_pct` | - | xb_account_budget:53 | - |
| Actual vs Theoretical % | `practical_theoretical_pct` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_practical_theoretical_pct` | - | xb_account_budget:59 | - |
| Budget Type | `budget_type` | Selection | Tùy chỉnh Xboss | True | - | expense | - | `revenue` = Revenue; `expense` = Expense; `both` = Both | xb_account_budget:65 | - |
| Revision Of | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | crossovered.budget | xb_account_budget:75 | - |
| Revisions | `children_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | crossovered.budget | xb_account_budget:80 | - |
| Alert Threshold (%) | `alert_threshold` | Float | Tùy chỉnh Xboss | - | - | 0.9 | - | - | xb_account_budget:85 | - |
| Job Cost Sheet | `custom_costsheet_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | job.costing | xb_account_budget_job_costing:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `alert_threshold` | field_default | 0.9 | xb_account_budget |
| `budget_type` | field_default | expense | xb_account_budget |
| `company_id` | field_default | lambda self: self.env.company | xb_account_budget |
| `currency_id` | related | company_id.currency_id | - |
| `planned_amount` | compute | ['crossovered_budget_line_ids.planned_amount'] | xb_account_budget |
| `practical_amount` | compute | ['crossovered_budget_line_ids.practical_amount'] | xb_account_budget |
| `practical_planned_pct` | compute | ['crossovered_budget_line_ids.planned_amount'] | xb_account_budget |
| `practical_theoretical_pct` | compute | ['crossovered_budget_line_ids.theoretical_amount'] | xb_account_budget |
| `state` | field_default | draft | xb_account_budget |
| `theoretical_amount` | compute | ['crossovered_budget_line_ids.theoretical_amount'] | xb_account_budget |
| `user_id` | field_default | lambda self: self.env.user | xb_account_budget |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `planned_amount` | `_compute_planned_amount` | Không | crossovered_budget_line_ids.planned_amount | xb_account_budget/models/crossovered_budget.py:91 |
| `practical_amount` | `_compute_practical_amount` | Không | crossovered_budget_line_ids.practical_amount | xb_account_budget/models/crossovered_budget.py:105 |
| `theoretical_amount` | `_compute_theoretical_amount` | Không | crossovered_budget_line_ids.theoretical_amount | xb_account_budget/models/crossovered_budget.py:119 |
| `practical_planned_pct` | `_compute_practical_planned_pct` | Không | crossovered_budget_line_ids.planned_amount | xb_account_budget/models/crossovered_budget.py:133 |
| `practical_theoretical_pct` | `_compute_practical_theoretical_pct` | Không | crossovered_budget_line_ids.theoretical_amount | xb_account_budget/models/crossovered_budget.py:147 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_draft` | - | You may not be able to delete a budget when its status is not Draft. | xb_account_budget/models/crossovered_budget.py:161 |
| `_check_parent_id` | parent_id | You cannot create recursive revision of budget. | xb_account_budget/models/crossovered_budget.py:222 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_budget_confirm` | object | state != 'draft' | - | - | xb_account_budget |
| Approve | `action_budget_validate` | object | state != 'confirm' | - | - | xb_account_budget |
| Revise | `create_revised_budget` | object | state != 'validate' | - | - | xb_account_budget |
| Done | `action_budget_done` | object | state != 'validate' | - | - | xb_account_budget |
| Reset to Draft | `action_budget_draft` | object | state != 'cancel' | - | - | xb_account_budget |
| Cancel Budget | `action_budget_cancel` | object | state not in ('confirm', 'validate', 'done') | - | - | xb_account_budget |
| Entries... | `action_open_budget_entries` | object | - | - | - | xb_account_budget |
| Generate | `%(xb_account_budget.budget_split_wizard_action)d` | action | - | - | - | xb_account_budget |
| Budget Lines | `action_open_budget_lines` | object | - | analytic.group_analytic_accounting | - | xb_account_budget |
| Cost Sheet | `show_costsheet_custom` | object | - | - | - | xb_account_budget_job_costing |
| Cost Sheet Lines | `show_costsheet_line_custom` | object | - | - | - | xb_account_budget_job_costing |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_parent_id`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:222 | Không | - | - | - | - | - | You cannot create recursive revision of budget. | - |

### `_compute_planned_amount`
Decorator: `api.depends('crossovered_budget_line_ids.planned_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:91 | Không | - | planned_amount | - | - | 1 | - | - |

### `_compute_practical_amount`
Decorator: `api.depends('crossovered_budget_line_ids.practical_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:105 | Không | - | practical_amount | - | - | 1 | - | - |

### `_compute_practical_planned_pct`
Decorator: `api.depends('crossovered_budget_line_ids.planned_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:133 | Không | - | practical_planned_pct | - | - | 1 | - | - |

### `_compute_practical_theoretical_pct`
Decorator: `api.depends('crossovered_budget_line_ids.theoretical_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:147 | Không | - | practical_theoretical_pct | - | - | 1 | - | - |

### `_compute_theoretical_amount`
Decorator: `api.depends('crossovered_budget_line_ids.theoretical_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:119 | Không | - | theoretical_amount | - | - | 1 | - | - |

### `_get_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:183 | Có | 0/2 | - | - | - | - | - | - |

### `_unlink_except_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:161 | Không | - | - | - | - | - | You may not be able to delete a budget when its status is not Draft. | - |

### `action_budget_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:177 | Không | - | state | - | - | - | - | - |

### `action_budget_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:166 | Không | - | state | - | - | - | - | - |

### `action_budget_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:180 | Không | - | state | - | - | - | - | - |

### `action_budget_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:169 | Không | - | state | - | - | - | - | - |

### `action_budget_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:172 | Không | - | state | - | - | - | - | - |

### `action_open_budget_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:227 | Không | - | - | - | - | - | - | mở crossovered.budget.line |

### `create_revised_budget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/crossovered_budget.py:208 | Không | - | - | - | - | - | - | message_post |

### `show_costsheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_budget_contracting | Tùy chỉnh Xboss | models/crossovered_budget.py:10 | Không | - | domain | - | - | - | - | - |

### `show_costsheet_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/crossovered_budget.py:16 | Không | - | domain | - | - | - | - | - |

### `show_costsheet_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_budget_contracting | Tùy chỉnh Xboss | models/crossovered_budget.py:23 | Không | - | domain | - | - | - | - | - |

### `show_costsheet_line_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/crossovered_budget.py:26 | Không | - | domain | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_crossovered_budget_view | Budgets | tree,kanban,form | - | - | xb_account_budget |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_act_crossovered_budget_view | Budgets | account_budget_menu | xb_account_budget.group_budget_user_own | xb_account_budget |
| menu_budget_projects_custom | Project Budgets | odoo_job_costing_management.menu_job_cost_project | project.group_project_manager | job_costing_budget_contracting |
| menu_xb_budget_projects_custom | Project Budgets | odoo_job_costing_management.menu_job_cost_project | project.group_project_manager | xb_account_budget_job_costing |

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
| budget_comp_rule | Budget multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_account_budget |
| crossovered_budget_personal_rule | Budget: Personal | [('user_id', 'in', [user.id])] | ['xb_account_budget.group_budget_user_own'] | - | xb_account_budget |
| crossovered_budget_see_all | Budget: All | [(1,'=',1)] | ['group_budget_user'] | - | xb_account_budget |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | xb_account_budget |
| `group_budget_user_own` | RWCD | xb_account_budget |
| `group_budget_admin` | RWCD | xb_account_budget |
| `account.group_account_manager` | RWCD | xb_account_budget |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_budget.group_budget_user_own` | User - Own budget | analytic.group_analytic_accounting |
| `xb_account_budget.group_budget_user` | User | xb_account_budget.group_budget_user_own |
| `xb_account_budget.group_budget_admin` | Administrator | group_budget_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_account_budget/models/crossovered_budget.py:91 _compute_planned_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_budget/models/crossovered_budget.py:105 _compute_practical_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_budget/models/crossovered_budget.py:119 _compute_theoretical_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_budget/models/crossovered_budget.py:133 _compute_practical_planned_pct | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_budget/models/crossovered_budget.py:147 _compute_practical_theoretical_pct | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_account_budget/views/crossovered_budget_views.xml crossovered_budget_view_form | Nút Confirm (action_budget_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_budget/views/crossovered_budget_views.xml crossovered_budget_view_form | Nút Approve (action_budget_validate) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_budget/views/crossovered_budget_views.xml crossovered_budget_view_form | Nút Done (action_budget_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_budget/views/crossovered_budget_views.xml crossovered_budget_view_form | Nút Reset to Draft (action_budget_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_budget/views/crossovered_budget_views.xml crossovered_budget_view_form | Nút Cancel Budget (action_budget_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_account_budget/models/crossovered_budget.py:43 | Trường practical_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/crossovered_budget.py:48 | Trường theoretical_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/crossovered_budget.py:53 | Trường practical_planned_pct không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/crossovered_budget.py:59 | Trường practical_theoretical_pct không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/crossovered_budget.py:80 | Trường children_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Approve

- Điểm vào: Approve (hàm action_budget_validate)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:172), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cost Sheet Lines

- Điểm vào: Cost Sheet Lines (hàm show_costsheet_line_custom)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget_job_costing (models/crossovered_budget.py:26), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cost Sheet

- Điểm vào: Cost Sheet (hàm show_costsheet_custom)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget_job_costing (models/crossovered_budget.py:16), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Revise

- Điểm vào: Revise (hàm create_revised_budget)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:208), Tùy chỉnh Xboss, không gọi super
- Tác động phụ: message_post
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Budget Lines

- Điểm vào: Budget Lines (hàm action_open_budget_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:227), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_budget_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:169), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_budget_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:180), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_budget_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_budget (models/crossovered_budget.py:166), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
