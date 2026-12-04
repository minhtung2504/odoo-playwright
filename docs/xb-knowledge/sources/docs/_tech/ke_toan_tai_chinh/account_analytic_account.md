# Hồ sơ kỹ thuật: `account.analytic.account`

Mô tả: Analytic Account  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Analytic Account, _order=plan_id, name asc, _check_company_auto=True, _rec_names_search=['name', 'code']

## Số liệu

- Trường: 32 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 27 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 6 (Xboss 1); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| analytic | Chuẩn Odoo | define | models/analytic_account.py:11 |
| analytic | Chuẩn Odoo | extend | populate/analytic_account.py:5 |
| account | Chuẩn Odoo | extend | models/account_analytic_account.py:7 |
| project | Chuẩn Odoo | extend | models/account_analytic_account.py:8 |
| hr_expense | Chuẩn Odoo | extend | models/analytic.py:27 |
| odoo_customer_progress_billing | Tùy chỉnh Xboss | extend | models/analytic_account.py:5 |
| purchase | Chuẩn Odoo | extend | models/analytic_account.py:7 |
| stock_account | Chuẩn Odoo | extend | models/analytic_account.py:33 |
| xb_account_budget | Tùy chỉnh Xboss | extend | models/account_analytic_account.py:4 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/account_analytic_account.py:5 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_analytic_account.py:5 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/account_analytic_account.py:4 |
| cc1_project_issue | Tùy chỉnh Xboss | extend | models/account_analytic_account.py:4 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/analytic_account.py:6 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/analytic_account.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Analytic Account | `name` | Char | Chuẩn Odoo | True | - | - | - | - | analytic:20 | - |
| Reference | `code` | Char | Chuẩn Odoo | - | - | - | - | - | analytic:27 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | analytic:32 | - |
| Plan | `plan_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.analytic.plan | analytic:38 | - |
| Root Plan | `root_plan_id` | Many2one | Chuẩn Odoo | - | - | - | related `plan_id.root_id` | account.analytic.plan | analytic:43 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | related `plan_id.color` | - | analytic:49 | - |
| Analytic Lines | `line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | analytic:54 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | analytic:60 | - |
| Customer | `partner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | analytic:67 | - |
| Balance | `balance` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_debit_credit_balance` | - | analytic:75 | - |
| Debit | `debit` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_debit_credit_balance` | - | analytic:79 | account |
| Credit | `credit` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_debit_credit_balance` | - | analytic:83 | account |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.currency_id` | - | analytic:88 | - |
| Invoice Count | `invoice_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_invoice_count` | - | account:10 | - |
| Vendor Bill Count | `vendor_bill_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_vendor_bill_count` | - | account:14 | - |
| Projects | `project_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.project | project:12 | - |
| Project Count | `project_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_project_count` | - | project:13 | - |
| Total Progress Billing | `total_progress_account` | Float | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_progress_billing:8 | - |
| Purchase Order Count | `purchase_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_order_count` | - | purchase:10 | - |
| Budget Lines | `crossovered_budget_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_crossovered_budget_line_ids` | crossovered.budget.line | xb_account_budget:7 | - |
| - | `budget_planned_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_crossovered_budget_line_ids` | - | xb_account_budget:9 | - |
| - | `budget_practical_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_crossovered_budget_line_ids` | - | xb_account_budget:10 | - |
| HR Departments | `department_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_account:8 | - |
| HR Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_id` (lưu) | hr.department | xb_hr_account:11 | - |
| Replacement Analytic Plan | `replacement_plan_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | cc1_frm:7 | - |
| Issue Transfer Limit Employee Level | `issue_transfer_limit_employee_level` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | cc1_project_issue:7 | - |
| Timesheet Custom | `timesheet_custom_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.line | construction_contracting_issue_tracking:46 | - |
| Prepaid Hours | `prepared_hours_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.prepared.purchase.hours | construction_contracting_issue_tracking:51 | - |
| Total Purchase Hours | `total_purchase_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `compute_total_purchase_hours` (lưu) | - | construction_contracting_issue_tracking:57 | - |
| Total Consumed Hours | `total_consumed_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `compute_total_consumed_hours` (lưu) | - | construction_contracting_issue_tracking:63 | - |
| Remaining Hours | `remaining_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `compute_total_remaining_hours` (lưu) | - | construction_contracting_issue_tracking:69 | - |
| Job Cost Group | `job_cost_group_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.group | xb_job_costing_management:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | analytic |
| `balance` | compute | ['line_ids.amount'] | analytic |
| `budget_planned_amount` | compute | - | xb_account_budget |
| `budget_practical_amount` | compute | - | xb_account_budget |
| `color` | related | plan_id.color | - |
| `company_id` | field_default | lambda self: self.env.company | analytic |
| `credit` | compute | ['line_ids.amount'] | analytic |
| `crossovered_budget_line_ids` | compute | - | xb_account_budget |
| `currency_id` | related | company_id.currency_id | - |
| `debit` | compute | ['line_ids.amount'] | analytic |
| `department_id` | compute | ['department_ids'] | xb_hr_account |
| `invoice_count` | compute | ['line_ids'] | account |
| `issue_transfer_limit_employee_level` | field_default | 1 | cc1_project_issue |
| `project_count` | compute | ['project_ids'] | project |
| `purchase_order_count` | compute | ['line_ids'] | purchase |
| `remaining_hours` | compute | ['total_purchase_hours', 'total_consumed_hours'] | construction_contracting_issue_tracking |
| `root_plan_id` | related | plan_id.root_id | - |
| `total_consumed_hours` | compute | ['line_ids'] | construction_contracting_issue_tracking |
| `total_purchase_hours` | compute | ['prepared_hours_ids.purchased_hours'] | construction_contracting_issue_tracking |
| `vendor_bill_count` | compute | ['line_ids'] | account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `balance` | `_compute_debit_credit_balance` | Không | line_ids.amount | analytic/models/analytic_account.py:139 |
| `debit` | `_compute_debit_credit_balance` | Không | line_ids.amount | analytic/models/analytic_account.py:139 |
| `credit` | `_compute_debit_credit_balance` | Không | line_ids.amount | analytic/models/analytic_account.py:139 |
| `invoice_count` | `_compute_invoice_count` | Không | line_ids | account/models/account_analytic_account.py:23 |
| `vendor_bill_count` | `_compute_vendor_bill_count` | Không | line_ids | account/models/account_analytic_account.py:53 |
| `project_count` | `_compute_project_count` | Không | project_ids | project/models/account_analytic_account.py:16 |
| `purchase_order_count` | `_compute_purchase_order_count` | Không | line_ids | purchase/models/analytic_account.py:13 |
| `crossovered_budget_line_ids` | `_compute_crossovered_budget_line_ids` | Không | - | xb_account_budget/models/account_analytic_account.py:12 |
| `budget_planned_amount` | `_compute_crossovered_budget_line_ids` | Không | - | xb_account_budget/models/account_analytic_account.py:12 |
| `budget_practical_amount` | `_compute_crossovered_budget_line_ids` | Không | - | xb_account_budget/models/account_analytic_account.py:12 |
| `department_id` | `_compute_department_id` | Có | department_ids | xb_hr_account/models/account_analytic_account.py:24 |
| `total_purchase_hours` | `compute_total_purchase_hours` | Có | prepared_hours_ids.purchased_hours | construction_contracting_issue_tracking/models/analytic_account.py:11 |
| `total_consumed_hours` | `compute_total_consumed_hours` | Có | line_ids | construction_contracting_issue_tracking/models/analytic_account.py:29 |
| `remaining_hours` | `compute_total_remaining_hours` | Có | total_purchase_hours, total_consumed_hours | construction_contracting_issue_tracking/models/analytic_account.py:40 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_company_consistency` | company_id | You can't set a different company on your analytic account since there are some analytic items linked to it. | analytic/models/analytic_account.py:94 |
| `_unlink_except_existing_tasks` | - | Please remove existing tasks in the project linked to the accounts you want to delete. | project/models/account_analytic_account.py:23 |
| `_unlink_except_account_in_analytic_distribution` | - | You cannot delete an analytic account that is used in an expense. | hr_expense/models/analytic.py:31 |
| `_unlink_except_account_in_loan_order` | - | You cannot delete an analytic account that is used in a Loan Borrowing Order.; You cannot delete an analytic account that is used in a Loan Lending Order. | xb_loan_management/models/account_analytic_account.py:9 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(account_analytic_line_action)d` | action | - | - | - | analytic |
| - | `action_view_invoice` | object | invoice_count == 0 | - | - | account |
| - | `action_view_vendor_bill` | object | vendor_bill_count == 0 | - | - | account |
| - | `action_view_projects` | object | project_count == 0 | - | - | project |
| - | `action_view_purchase_orders` | object | purchase_order_count == 0 | purchase.group_purchase_user | - | purchase |
| - | `%(action_account_analytic_account_crossovered_budget_line)d` | action | - | - | - | xb_account_budget |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:210 | Có | 1/0 | - | - | - | - | - | gọi _update_accounts_in_analytic_lines |
| 2 | xb_hr_account | Tùy chỉnh Xboss | models/account_analytic_account.py:15 | Có | 1/0 | - | - | - | - | You may not be able to change the name of the account '%s' while it links to the HR department '%s' | ghi đè chuẩn |

### `_check_company_consistency`
Decorator: `api.constrains('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:94 | Không | - | - | - | - | 1 | You can't set a different company on your analytic account since there are some analytic items linked to it. | - |

### `_compute_crossovered_budget_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/account_analytic_account.py:12 | Không | - | budget_planned_amount, budget_practical_amount, crossovered_budget_line_ids | - | - | - | - | - |

### `_compute_debit_credit_balance`
Decorator: `api.depends('line_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:139 | Không | - | balance, credit, debit | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('department_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/account_analytic_account.py:24 | Không | - | department_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('code', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:103 | Không | - | - | - | - | - | - | - |

### `_compute_invoice_count`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_analytic_account.py:23 | Không | - | invoice_count | - | 1 | - | - | - |

### `_compute_project_count`
Decorator: `api.depends('project_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/account_analytic_account.py:16 | Không | - | project_count | - | - | - | - | - |

### `_compute_purchase_order_count`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/analytic_account.py:13 | Không | - | purchase_order_count | - | - | - | - | - |

### `_compute_vendor_bill_count`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_analytic_account.py:53 | Không | - | vendor_bill_count | - | 1 | - | - | - |

### `_perform_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/analytic_account.py:36 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | populate/analytic_account.py:13 | Không | - | - | - | - | - | - | gọi _search_or_create_plan |

### `_read_group`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:118 | Có | 1/5 | - | - | - | - | - | - |

### `_search_crossovered_budget_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/account_analytic_account.py:39 | Không | - | - | - | - | - | - | - |

### `_search_or_create_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | populate/analytic_account.py:25 | Không | - | - | tạo account.analytic.plan | - | - | - | - |

### `_unlink_except_account_in_analytic_distribution`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/analytic.py:31 | Không | - | - | - | 1 | - | You cannot delete an analytic account that is used in an expense. | - |

### `_unlink_except_account_in_loan_order`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/account_analytic_account.py:9 | Không | - | - | - | 2 | - | You cannot delete an analytic account that is used in a Loan Borrowing Order.; You cannot delete an analytic account that is used in a Loan Lending Order. | - |

### `_unlink_except_existing_tasks`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/account_analytic_account.py:23 | Không | - | - | - | - | - | Please remove existing tasks in the project linked to the accounts you want to delete. | - |

### `_update_accounts_in_analytic_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:178 | Không | - | - | - | 1 | 1 | - | ref analytic.view_account_analytic_line_tree |

### `action_view_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_analytic_account.py:82 | Không | - | - | - | 1 | - | - | - |

### `action_view_projects`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/account_analytic_account.py:29 | Không | - | res_id, views | - | - | - | - | ref project.view_project_kanban |

### `action_view_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/analytic_account.py:19 | Không | - | res_id, view_mode | - | - | - | - | - |

### `action_view_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_analytic_account.py:105 | Không | - | - | - | 1 | - | - | - |

### `compute_total_consumed_hours`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/analytic_account.py:29 | Không | - | total_consumed_hours | - | - | - | - | - |

### `compute_total_purchase_hours`
Decorator: `api.depends('prepared_hours_ids.purchased_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/analytic_account.py:11 | Không | - | total_purchase_hours | - | - | - | - | - |

### `compute_total_remaining_hours`
Decorator: `api.depends('total_purchase_hours', 'total_consumed_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/analytic_account.py:40 | Không | - | remaining_hours | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_account.py:112 | Có | 2/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_analytic_account_form | Chart of Analytic Accounts | tree,kanban,form | - | {'search_default_active':1} | analytic |
| action_account_analytic_account_form | Analytic Accounts | tree,kanban,form | - | {'search_default_active':1} | analytic |
| action_account_analytic_account_tree_view_projects | Projects | tree | - | {'create': False, 'edit': False, 'delete': False} | xb_hr_expense_employee_advance_request |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| account_analytic_def_account | - | - | analytic.group_analytic_accounting | account |
| menu_jobcosting_construction_anlytic_accounts | Analytic Accounts | menu_jobcosting_construction_account | - | construction_contracting_issue_tracking |
| menu_construction_anlytic_accounts | Analytic Accounts | menu_construction_account | - | construction_contracting_issue_tracking |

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
| analytic_comp_rule | Analytic multi company rule | ['\|',('company_id','=',False),('company_id', 'parent_of', company_ids)] | - | - | analytic |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_analytic_accounting` | RWCD | analytic |
| `base.group_user` | R--- | account |
| `account.group_account_user` | RWCD | account |
| `project.group_project_user` | R--- | project |
| `project.group_project_manager` | RWCD | project |
| `hr_timesheet.group_hr_timesheet_user` | RW-- | hr_timesheet |
| `sales_team.group_sale_salesman` | RWC- | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `analytic.group_analytic_accounting` | Analytic Accounting | - |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_timesheet.group_hr_timesheet_user` | User: own timesheets only | base.group_user |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_loan_management/models/account_analytic_account.py:9 _unlink_except_account_in_loan_order | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_account_budget/models/account_analytic_account.py:7 | Trường crossovered_budget_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/account_analytic_account.py:10 | Trường budget_practical_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_issue/models/account_analytic_account.py:7 | Trường issue_transfer_limit_employee_level không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_account/models/account_analytic_account.py:15 write | Ghi đè hàm chuẩn Odoo |
