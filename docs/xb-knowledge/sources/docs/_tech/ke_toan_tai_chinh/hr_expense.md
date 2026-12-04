# Hồ sơ kỹ thuật: `hr.expense`

Mô tả: Expense  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`, `analytic.mixin`  
Thuộc tính: _description=Expense, _order=id, _check_company_auto=True

## Số liệu

- Trường: 92 (Xboss 54, chuẩn bị sửa 15)
- Hàm: 99 (ghi đè hàm chuẩn 18, ghi đè không gọi super 12)
- Nút: 5 (Xboss 0); báo cáo 0; cron 0; record rule 7
- Phát hiện: {'Cao': 16, 'Trung bình': 7, 'Thấp': 32, 'Thông tin': 31}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_expense | Chuẩn Odoo | define | models/hr_expense.py:13 |
| xb_business_trip_management | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/hr_expense.py:136 |
| hotfix_xb_hr_expense | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| job_work_order_expense | Tùy chỉnh Xboss | extend | models/hr_expense.py:8 |
| sale_expense | Chuẩn Odoo | extend | models/hr_expense.py:7 |
| xb_hr_expense_analytic | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_hr_expense_payroll | Tùy chỉnh Xboss | extend | models/hr_expense.py:5 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/hr_expense.py:8 |
| xb_account_description | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_purchase_requisition_request | Tùy chỉnh Xboss | extend | models/hr_expense.py:5 |
| hotfix_xb_approval_28 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_hr_expense_compute_price | Tùy chỉnh Xboss | extend | models/hr_expense.py:10 |
| hotfix_xb_approval_26 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_mpr_employee_advance | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| xb_workflow_request_ipc | Tùy chỉnh Xboss | extend | models/hr_expense.py:3 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/hr_expense.py:16 |
| hotfix_jcs_1 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| hotfix_xb_approval_16 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| hotfix_xb_approval_29 | Tùy chỉnh Xboss | extend | models/hr_expense.py:5 |
| xb_hr_expense_approval | Tùy chỉnh Xboss | extend | models/hr_expense.py:6 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/hr_expense.py:7 |
| hotfix_xb_approval_36 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:70 |
| xb_account_unique_ref | Tùy chỉnh Xboss | extend | models/hr_expense.py:6 |
| hotfix_jva_1 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| hotfix_jva_2 | Tùy chỉnh Xboss | extend | models/hr_expense.py:6 |
| hotfix_xb_approval_37 | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| hrr4_approval | Tùy chỉnh Xboss | extend | models/hr_expense.py:4 |
| hrr4_approval_report | Tùy chỉnh Xboss | extend | models/hr_expense.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Chuẩn Odoo | True | False | - | compute `_compute_name` (lưu) | - | hr_expense:27 | - |
| Bill Date | `date` | Date | Chuẩn bị ghi đè | - | - | fields.Date.context_today | - | - | hr_expense:33 | xb_hr_expense |
| Employee | `employee_id` | Many2one | Chuẩn bị ghi đè | True | False | _default_employee_id | related `sheet_id.employee_id` | hr.employee | hr_expense:34 | cc1_approval |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | hr_expense:44 | - |
| Category | `product_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | product.product | hr_expense:52 | cc1_approval |
| - | `product_description` | Html | Chuẩn Odoo | - | - | - | compute `_compute_product_description` | - | hr_expense:60 | - |
| Unit of Measure | `product_uom_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_uom_id` (lưu) | uom.uom | hr_expense:61 | - |
| UoM Category | `product_uom_category_id` | Many2one | Chuẩn Odoo | - | True | - | related `product_id.uom_id.category_id` | uom.category | hr_expense:68 | - |
| - | `product_has_cost` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_from_product` | - | hr_expense:74 | - |
| Whether tax is defined on a selected product | `product_has_tax` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_from_product` | - | hr_expense:75 | - |
| - | `quantity` | Float | Chuẩn bị ghi đè | True | - | 1 | - | - | hr_expense:76 | cc1_approval |
| Internal Notes | `description` | Text | Chuẩn Odoo | - | - | - | - | - | hr_expense:77 | - |
| Number of Attachments | `nb_attachment` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nb_attachment` | - | hr_expense:79 | - |
| Attachments | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.attachment | hr_expense:80 | - |
| Status | `state` | Selection | Chuẩn Odoo | - | True | draft | compute `_compute_state` (lưu) | `draft` = To Report; `reported` = To Submit; `submitted` = Submitted; `approved` = Approved; `done` = Done; `refused` = Refused | hr_expense:86 | - |
| Expense Report | `sheet_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.expense.sheet | hr_expense:101 | - |
| Approved By | `approved_by` | Many2one | Chuẩn Odoo | - | - | - | related `sheet_id.user_id` | res.users | hr_expense:108 | - |
| Approved On | `approved_on` | Datetime | Chuẩn Odoo | - | - | - | related `sheet_id.approval_date` | - | hr_expense:109 | - |
| - | `duplicate_expense_ids` | Many2many | Chuẩn bị ghi đè | - | - | - | compute `_compute_duplicate_expense_ids` | hr.expense | hr_expense:110 | cc1_approval |
| Tax amount in Currency | `tax_amount_currency` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_total_amount_currency_complex` (lưu) | - | hr_expense:113 | xb_hr_expense_compute_price, cc1_approval, xb_account_adjust |
| Tax amount | `tax_amount` | Monetary | Chuẩn bị ghi đè | - | - | - | compute `_compute_total_amount_complex` (lưu) | - | hr_expense:119 | xb_hr_expense_compute_price |
| Total In Currency | `total_amount_currency` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_total_amount_currency_new` (lưu) | - | hr_expense:125 | xb_hr_expense_compute_price |
| Total Untaxed Amount In Currency | `untaxed_amount_currency` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_total_amount_currency_complex` (lưu) | - | hr_expense:131 | xb_hr_expense_compute_price, cc1_approval, xb_account_adjust |
| Total | `total_amount` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_total_amount_complex` (lưu) | - | hr_expense:136 | xb_hr_expense_compute_price |
| Unit Price | `price_unit` | Float | Chuẩn bị ghi đè | True | False | - | - | - | hr_expense:142 | xb_hr_expense, hotfix_xb_hr_expense, xb_hr_expense_compute_price, cc1_approval |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | False | lambda self: self.env.company.currency_id | compute `_compute_currency_id` (lưu) | res.currency | hr_expense:148 | - |
| Report Company Currency | `company_currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.currency_id` | res.currency | hr_expense:155 | - |
| Is currency_id different from the company_currency_id | `is_multiple_currency` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_multiple_currency` | - | hr_expense:161 | - |
| - | `currency_rate` | Float | Chuẩn Odoo | - | True | - | compute `_compute_currency_rate` | - | hr_expense:165 | - |
| - | `label_currency_rate` | Char | Chuẩn Odoo | - | True | - | compute `_compute_currency_rate` | - | hr_expense:166 | - |
| Paid By | `payment_mode` | Selection | Chuẩn bị ghi đè | - | - | own_account | related `sheet_id.payment_mode` | `own_account` = Employee (to reimburse); `company_account` = Company | hr_expense:169 | xb_business_trip_management, cc1_approval |
| Account | `account_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_account_id` (lưu) | account.account | hr_expense:178 | xb_hr_expense, xb_hr_expense_analytic, xb_hr_expense_employee_advance_request, cc1_approval |
| Included taxes | `tax_ids` | Many2many | Chuẩn bị ghi đè | - | False | - | compute `_compute_tax_ids` (lưu) | account.tax | hr_expense:186 | cc1_approval |
| Accounting Date | `accounting_date` | Date | Chuẩn bị ghi đè | - | False | - | compute `_compute_accounting_date` (lưu) | - | hr_expense:197 | xb_hr_expense |
| Is Editable By Current User | `is_editable` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_editable` | - | hr_expense:205 | - |
| - | `display_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `subtotal` = Subtotal; `detail` = detail | xb_business_trip_management:8 | - |
| Travel request | `employee_travel_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.business.trip.request | xb_business_trip_management:12 | - |
| Type | `trip_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:13 | - |
| Summary | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_business_trip_management:14 | - |
| Paid by department | `paid_by_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_business_trip_management:15 | - |
| Bill Number | `reference` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:16 | xb_hr_expense |
| Estimated Amount | `estimated_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:17 | - |
| Date and time | `datetime` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:18 | - |
| Vendor | `vendor_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | res.partner | xb_hr_expense:139 | - |
| Create Invoice | `to_invoice` | Boolean | Tùy chỉnh Xboss | - | - | - | related `sheet_id.has_invoice` | - | xb_hr_expense:140 | cc1_approval |
| Serial Number | `serial_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense:146 | - |
| Due Date | `due_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense:147 | - |
| Remarks | `remarks` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense:148 | - |
| Move Type | `move_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_type` (lưu) | `in_invoice` = Vendor Bill; `in_refund` = Credit Note; `entry` = Journal Entry | xb_hr_expense:151 | - |
| Project | `expense_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | job_work_order_expense:11 | - |
| Job Order | `expense_task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | job_work_order_expense:15 | - |
| Photo 1 | `expense_img1` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | job_work_order_expense:19 | - |
| Photo 2 | `expense_img2` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | job_work_order_expense:22 | - |
| Photo 3 | `expense_img3` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | job_work_order_expense:25 | - |
| Photo 4 | `expense_img4` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | job_work_order_expense:28 | - |
| Photo 5 | `expense_img5` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | job_work_order_expense:31 | - |
| Customer to Reinvoice | `sale_order_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_sale_order_id` (lưu) | sale.order | sale_expense:10 | - |
| Can be reinvoiced | `can_be_reinvoiced` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_be_reinvoiced` | - | sale_expense:15 | - |
| Reimbursed in Payslip | `reimbursed_in_payslip` | Boolean | Tùy chỉnh Xboss | - | False | False | - | - | xb_hr_expense_payroll:8 | - |
| Payslip | `hr_payslip_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.payslip | xb_hr_expense_payroll:12 | - |
| Approved Amount | `approved_amount` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_approved_amount` (lưu) | - | xb_hr_expense_employee_advance_request:11 | - |
| Bill Amount | `original_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:12 | - |
| Journal Item | `move_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_hr_expense_employee_advance_request:13 | - |
| Original Analytic Accounts | `original_analytic_account_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_original_analytic_account_ids` (lưu) | account.analytic.account | xb_hr_expense_employee_advance_request:14 | hotfix_xb_approval_28 |
| Purchase Order | `purchase_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_hr_expense_employee_advance_request:16 | - |
| - | `workflow_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `sheet_id.workflow_type` | - | xb_hr_expense_employee_advance_request:17 | - |
| Journal Items | `apr_move_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_hr_expense_employee_advance_request:18 | - |
| Journal Items | `move_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_hr_expense_employee_advance_request:20 | - |
| Is Invalid ? | `is_invalid` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:25 | - |
| Is Readonly | `is_readonly` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_readonly` | - | xb_hr_expense_employee_advance_request:26 | - |
| Tax Description | `tax_description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_description:7 | - |
| Blanket Order | `requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition | xb_purchase_requisition_request:8 | - |
| Total Untaxed Amount | `untaxed_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_amount_complex` (lưu) | - | xb_hr_expense_compute_price:19 | - |
| Material Requisition | `material_requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition | xb_mpr_employee_advance:7 | - |
| Job Cost Sheet | `job_cost_sheet_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | xb_mpr_employee_advance:9 | - |
| Job Cost Line | `job_cost_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | xb_mpr_employee_advance:11 | - |
| - | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_analytic_distribution_custom` | - | cc1_approval:36 | hotfix_xb_approval_16 |
| Account Name | `account_name` | Char | Tùy chỉnh Xboss | - | True | - | related `account_id.name` | - | cc1_approval:38 | - |
| Vendor VAT | `vendor_vat` | Char | Tùy chỉnh Xboss | - | True | - | related `vendor_id.vat` | - | cc1_approval:39 | - |
| Vendor Address | `vendor_address` | Char | Tùy chỉnh Xboss | - | True | - | related `vendor_id.contact_address` | - | cc1_approval:40 | - |
| Operation Type | `operation_type` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_operation_type` (lưu) | `retention` = Retention; `recovery` = Recovery | cc1_approval:42 | - |
| Currency Rate | `original_currency_rate` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_original_currency_rate` (lưu) | - | cc1_approval:46 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `sheet_id.department_id` | hr.department | xb_hr_expense_approval:9 | - |
| Sheet Code | `sheet_code` | Char | Tùy chỉnh Xboss | - | - | - | related `sheet_id.code` | - | xb_hr_expense_approval:15 | - |
| Approval Stage | `sheet_workflow_stage_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_sheet_workflow_stage_id` (lưu) | workflow.node | xb_hr_expense_approval:20 | - |
| - | `sheet_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `sheet_id.state` | - | xb_hr_expense_approval:26 | - |
| Is Joint Venture Agreement | `is_joint_venture_agreement` | Boolean | Tùy chỉnh Xboss | - | - | - | related `sheet_id.is_joint_venture_agreement` | - | cc1_joint_venture_agreement:10 | - |
| Paid Amount | `jva_paid_amount` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_jva_paid_amount` (lưu) | - | cc1_joint_venture_agreement:12 | - |
| Joint Venture Agreement Type | `jva_type` | Selection | Tùy chỉnh Xboss | - | - | operation | - | `operation` = Operating Cost; `construction_support` = Construction Support Cost | cc1_joint_venture_agreement:13 | - |
| Remain Amount | `jva_remain_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_remain_amount` (lưu) | - | cc1_joint_venture_agreement:17 | - |
| Group Tax | `group_analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | hrr4_approval:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | compute | ['product_id', 'company_id', 'product_id', 'company_id', 'analytic_distribution'] | xb_hr_expense_analytic |
| `account_name` | related | account_id.name | - |
| `accounting_date` | compute | ['sheet_id.accounting_date'] | xb_hr_expense |
| `analytic_distribution` | compute | ['product_id', 'job_cost_sheet_id', 'job_cost_line_id', 'product_id', 'job_cost_sheet_id', 'job_cost_line_id'] | hotfix_xb_approval_16 |
| `approved_amount` | compute | ['total_amount_currency'] | xb_hr_expense_employee_advance_request |
| `approved_by` | related | sheet_id.user_id | - |
| `approved_on` | related | sheet_id.approval_date | - |
| `can_be_reinvoiced` | compute | ['product_id.expense_policy'] | sale_expense |
| `company_currency_id` | related | company_id.currency_id | - |
| `company_id` | field_default | lambda self: self.env.company | hr_expense |
| `currency_id` | field_default | lambda self: self.env.company.currency_id | hr_expense |
| `currency_id` | compute | ['product_has_cost'] | xb_hr_expense_compute_price |
| `currency_rate` | compute | ['currency_id', 'total_amount_currency', 'date', 'currency_id', 'date'] | xb_hr_expense_compute_price |
| `date` | field_default | fields.Date.context_today | xb_hr_expense |
| `date` | onchange | ['datetime'] | xb_business_trip_management _onchange_trip_datetime |
| `department_id` | related | sheet_id.department_id | - |
| `duplicate_expense_ids` | compute | ['employee_id', 'product_id', 'total_amount_currency', 'employee_id', 'product_id', 'total_amount_currency'] | cc1_approval |
| `employee_id` | field_default | _default_employee_id | cc1_approval |
| `employee_id` | related | sheet_id.employee_id | - |
| `is_editable` | compute | ['sheet_id.is_editable'] | hr_expense |
| `is_invalid` | field_default | - | xb_hr_expense_employee_advance_request |
| `is_joint_venture_agreement` | related | sheet_id.is_joint_venture_agreement | - |
| `is_multiple_currency` | compute | ['currency_id', 'company_currency_id'] | hr_expense |
| `is_readonly` | compute | - | xb_hr_expense_employee_advance_request |
| `jva_paid_amount` | compute | ['total_amount_currency'] | cc1_joint_venture_agreement |
| `jva_remain_amount` | compute | ['total_amount_currency', 'jva_paid_amount'] | cc1_joint_venture_agreement |
| `jva_type` | field_default | operation | cc1_joint_venture_agreement |
| `label_currency_rate` | compute | ['currency_id', 'total_amount_currency', 'date', 'currency_id', 'date'] | xb_hr_expense_compute_price |
| `message_main_attachment_checksum` | related | message_main_attachment_id.checksum | - |
| `move_type` | compute | ['total_amount_currency', 'to_invoice', 'total_amount_currency', 'to_invoice', 'jva_type'] | cc1_joint_venture_agreement |
| `name` | compute | ['product_id'] | hr_expense |
| `nb_attachment` | compute | - | hr_expense |
| `operation_type` | compute | ['sheet_id', 'move_line_id', 'move_line_id.journal_id'] | cc1_approval |
| `original_analytic_account_ids` | compute | ['lambda self: self._depends_original_analytic_account_ids()', 'lambda self: self._depends_original_analytic_account_ids()', 'lambda self: self._depends_original_analytic_account_ids()', 'lambda self: | hotfix_jva_1 |
| `original_currency_rate` | compute | ['move_line_id', 'move_line_id.currency_rate', 'move_line_id.move_id.manual_currency_rate_active', 'move_line_id.move_id.manual_currency_rate'] | cc1_approval |
| `payment_mode` | field_default | own_account | cc1_approval |
| `payment_mode` | related | sheet_id.payment_mode | - |
| `product_description` | compute | ['lang', 'product_id'] | hr_expense |
| `product_has_cost` | compute | ['product_id.standard_price'] | xb_hr_expense_compute_price |
| `product_has_tax` | compute | ['product_id.standard_price'] | xb_hr_expense_compute_price |
| `product_id` | onchange | ['trip_method_id'] | xb_business_trip_management _onchange_trip_method_id |
| `product_uom_category_id` | related | product_id.uom_id.category_id | - |
| `product_uom_id` | compute | ['product_id.uom_id'] | hr_expense |
| `quantity` | field_default | 1 | cc1_approval |
| `reimbursed_in_payslip` | field_default | - | xb_hr_expense_payroll |
| `reimbursed_in_payslip` | onchange | ['payment_mode'] | xb_hr_expense_payroll _onchange_payment_mode |
| `sale_order_id` | action_context | active_id | sale_expense hr_expense_action_from_sale_order |
| `sale_order_id` | compute | ['can_be_reinvoiced'] | sale_expense |
| `sheet_code` | related | sheet_id.code | - |
| `sheet_state` | related | sheet_id.state | - |
| `sheet_workflow_stage_id` | compute | ['lambda self: self._depends_sheet_workflow_stage_id()'] | xb_hr_expense_approval |
| `state` | field_default | draft | hr_expense |
| `state` | compute | ['sheet_id', 'sheet_id.account_move_ids', 'sheet_id.state'] | hr_expense |
| `tax_amount` | compute | ['tax_amount_currency', 'untaxed_amount_currency', 'total_amount_currency', 'currency_id'] | xb_hr_expense_compute_price |
| `tax_amount_currency` | compute | ['price_unit', 'quantity', 'tax_ids', 'currency_id'] | xb_hr_expense_approval |
| `tax_ids` | compute | ['product_id', 'company_id'] | hr_expense |
| `to_invoice` | related | sheet_id.has_invoice | - |
| `total_amount` | compute | ['tax_amount_currency', 'untaxed_amount_currency', 'total_amount_currency', 'currency_id'] | xb_hr_expense_compute_price |
| `total_amount_currency` | compute | ['untaxed_amount_currency', 'tax_amount_currency'] | xb_hr_expense_compute_price |
| `untaxed_amount` | compute | ['tax_amount_currency', 'untaxed_amount_currency', 'total_amount_currency', 'currency_id'] | xb_hr_expense_compute_price |
| `untaxed_amount_currency` | compute | ['price_unit', 'quantity', 'tax_ids', 'currency_id'] | xb_hr_expense_approval |
| `vendor_address` | related | vendor_id.contact_address | - |
| `vendor_vat` | related | vendor_id.vat | - |
| `workflow_type` | related | sheet_id.workflow_type | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_trip_method_id` | trip_method_id | product_id | xb_business_trip_management/models/hr_expense.py:22 |
| `_onchange_trip_datetime` | datetime | date | xb_business_trip_management/models/hr_expense.py:26 |
| `_onchange_sale_order_id` | sale_order_id | - | sale_expense/models/hr_expense.py:34 |
| `_onchange_payment_mode` | payment_mode | reimbursed_in_payslip | xb_hr_expense_payroll/models/hr_expense.py:23 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | product_id | hr_expense/models/hr_expense.py:234 |
| `product_description` | `_compute_product_description` | Không | lang, product_id | hr_expense/models/hr_expense.py:229 |
| `product_uom_id` | `_compute_uom_id` | Có | product_id.uom_id | hr_expense/models/hr_expense.py:291 |
| `product_has_cost` | `_compute_from_product` | Không | product_id.standard_price | xb_hr_expense_compute_price/models/hr_expense.py:91 |
| `product_has_tax` | `_compute_from_product` | Không | product_id.standard_price | xb_hr_expense_compute_price/models/hr_expense.py:91 |
| `nb_attachment` | `_compute_nb_attachment` | Không | - | hr_expense/models/hr_expense.py:479 |
| `state` | `_compute_state` | Có | sheet_id, sheet_id.account_move_ids, sheet_id.state | hr_expense/models/hr_expense.py:296 |
| `duplicate_expense_ids` | `_compute_duplicate_expense_ids` | Không | employee_id, product_id, total_amount_currency, employee_id, product_id, total_amount_currency | cc1_approval/models/hr_expense.py:78 |
| `tax_amount_currency` | `_compute_total_amount_currency_complex` | Có | price_unit, quantity, tax_ids, currency_id | xb_hr_expense_approval/models/hr_expense.py:70 |
| `tax_amount` | `_compute_total_amount_complex` | Có | tax_amount_currency, untaxed_amount_currency, total_amount_currency, currency_id | xb_hr_expense_compute_price/models/hr_expense.py:77 |
| `total_amount_currency` | `_compute_total_amount_currency_new` | Có | untaxed_amount_currency, tax_amount_currency | xb_hr_expense_compute_price/models/hr_expense.py:72 |
| `untaxed_amount_currency` | `_compute_total_amount_currency_complex` | Có | price_unit, quantity, tax_ids, currency_id | xb_hr_expense_approval/models/hr_expense.py:70 |
| `total_amount` | `_compute_total_amount_complex` | Có | tax_amount_currency, untaxed_amount_currency, total_amount_currency, currency_id | xb_hr_expense_compute_price/models/hr_expense.py:77 |
| `currency_id` | `_compute_currency_id` | Có | product_has_cost | xb_hr_expense_compute_price/models/hr_expense.py:98 |
| `is_multiple_currency` | `_compute_is_multiple_currency` | Không | currency_id, company_currency_id | hr_expense/models/hr_expense.py:277 |
| `currency_rate` | `_compute_currency_rate` | Không | currency_id, total_amount_currency, date, currency_id, date | xb_hr_expense_compute_price/models/hr_expense.py:26 |
| `label_currency_rate` | `_compute_currency_rate` | Không | currency_id, total_amount_currency, date, currency_id, date | xb_hr_expense_compute_price/models/hr_expense.py:26 |
| `account_id` | `_compute_account_id` | Có | product_id, company_id, product_id, company_id, analytic_distribution | xb_hr_expense_analytic/models/hr_expense.py:11 |
| `tax_ids` | `_compute_tax_ids` | Có | product_id, company_id | hr_expense/models/hr_expense.py:365 |
| `accounting_date` | `_compute_accounting_date` | Có | sheet_id.accounting_date | xb_hr_expense/models/hr_expense.py:171 |
| `is_editable` | `_compute_is_editable` | Không | sheet_id.is_editable | hr_expense/models/hr_expense.py:214 |
| `move_type` | `_compute_move_type` | Có | total_amount_currency, to_invoice, total_amount_currency, to_invoice, jva_type | cc1_joint_venture_agreement/models/hr_expense.py:50 |
| `sale_order_id` | `_compute_sale_order_id` | Có | can_be_reinvoiced | sale_expense/models/hr_expense.py:23 |
| `can_be_reinvoiced` | `_compute_can_be_reinvoiced` | Không | product_id.expense_policy | sale_expense/models/hr_expense.py:18 |
| `approved_amount` | `_compute_approved_amount` | Có | total_amount_currency | xb_hr_expense_employee_advance_request/models/hr_expense.py:61 |
| `original_analytic_account_ids` | `_compute_original_analytic_account_ids` | Có | lambda self: self._depends_original_analytic_account_ids(), lambda self: self._depends_original_analytic_account_ids(), lambda self: self._depends_original_analytic_account_ids(), lambda self: self._d | hotfix_jva_1/models/hr_expense.py:8 |
| `is_readonly` | `_compute_is_readonly` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense.py:28 |
| `untaxed_amount` | `_compute_total_amount_complex` | Có | tax_amount_currency, untaxed_amount_currency, total_amount_currency, currency_id | xb_hr_expense_compute_price/models/hr_expense.py:77 |
| `analytic_distribution` | `_compute_analytic_distribution_custom` | Không | product_id, job_cost_sheet_id, job_cost_line_id, product_id, job_cost_sheet_id, job_cost_line_id | hotfix_xb_approval_16/models/hr_expense.py:10 |
| `operation_type` | `_compute_operation_type` | Có | sheet_id, move_line_id, move_line_id.journal_id | cc1_approval/models/hr_expense.py:63 |
| `original_currency_rate` | `_compute_original_currency_rate` | Có | move_line_id, move_line_id.currency_rate, move_line_id.move_id.manual_currency_rate_active, move_line_id.move_id.manual_currency_rate | cc1_approval/models/hr_expense.py:51 |
| `sheet_workflow_stage_id` | `_compute_sheet_workflow_stage_id` | Có | lambda self: self._depends_sheet_workflow_stage_id() | xb_hr_expense_approval/models/hr_expense.py:38 |
| `jva_paid_amount` | `_compute_jva_paid_amount` | Có | total_amount_currency | cc1_joint_venture_agreement/models/hr_expense.py:20 |
| `jva_remain_amount` | `_compute_jva_remain_amount` | Có | total_amount_currency, jva_paid_amount | cc1_joint_venture_agreement/models/hr_expense.py:25 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payment_mode` | payment_mode | - | hr_expense/models/hr_expense.py:490 |
| `_unlink_except_posted_or_approved` | - | You cannot delete a posted or approved expense. | hr_expense/models/hr_expense.py:562 |
| `_check_expense_payroll_currency` | reimbursed_in_payslip, currency_id, company_id | Could not set Reimbursed in Payslip for the expense '%s [%s]' while its currency differs from the corresponding company's currency. You may need to uncheck the Reimbursed in Payslip first. | xb_hr_expense_payroll/models/hr_expense.py:15 |
| `_check_format_reference` | reference | - | hotfix_jva_1/models/hr_expense.py:16 |
| `_check_jva_remain_amount` | is_joint_venture_agreement, jva_paid_amount, total_amount_currency, jva_remain_amount | The remain amount cannot be negative.; The paid amount cannot be greater than the total amount. | cc1_joint_venture_agreement/models/hr_expense.py:30 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Report | `action_submit_expenses` | object | nb_attachment <= 0 or sheet_id | - | - | hr_expense |
| View Report | `action_view_sheet` | object | not sheet_id or nb_attachment < 1 | - | - | hr_expense |
| Create Report | `action_submit_expenses` | object | nb_attachment >= 1 or sheet_id | - | - | hr_expense |
| View Report | `action_view_sheet` | object | not sheet_id or nb_attachment >= 1 | - | - | hr_expense |
| Split Expense | `action_split_wizard` | object | sheet_id or product_has_cost | - | - | hr_expense |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_misc_move_lines_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:218 | Không | - | account_id, amount_currency, analytic_distribution, price_unit, product_id, quantity, tax_ids, tax_tag_ids | - | - | - | - | gọi _check_bill_is_valid,_convert_to_tax_base_line_dict |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:163 | Có | 1/2 | amount_currency | - | - | - | - | - |
| 3 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense.py:32 | Có | 0/2 | job_cost_id, job_cost_line_id | - | - | - | - | - |
| 4 | hotfix_jcs_1 | Tùy chỉnh Xboss | models/hr_expense.py:13 | Có | 0/2 | job_cost_line_id | - | - | - | - | - |
| 5 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/hr_expense.py:17 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _convert_to_tax_base_line_dict |
| 6 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:44 | Có | 1/0 | - | - | - | - | - | - |
| 7 | hotfix_jva_2 | Tùy chỉnh Xboss | models/hr_expense.py:9 | Có | 1/0 | - | - | - | - | - | - |
| 8 | hotfix_xb_approval_37 | Tùy chỉnh Xboss | models/hr_expense.py:7 | Có | 0/2 | is_storno | - | - | - | - | - |

### `_prepare_move_lines_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:871 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:182 | Có | 0/2 | name, partner_id | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:111 | Có | 1/2 | price_unit, quantity, tax_ids | - | - | - | - | ghi đè chuẩn; gọi _check_bill_is_valid |
| 4 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense.py:14 | Có | 0/3 | job_cost_id, job_cost_line_id | - | - | - | - | ghi đè chuẩn |
| 5 | hotfix_jcs_1 | Tùy chỉnh Xboss | models/hr_expense.py:7 | Có | 0/2 | job_cost_line_id | - | - | - | - | ghi đè chuẩn |
| 6 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense.py:16 | Có | 0/2 | price_subtotal, price_total | - | - | - | - | ghi đè chuẩn; gọi _check_bill_is_valid |
| 7 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:39 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 8 | hrr4_approval | Tùy chỉnh Xboss | models/hr_expense.py:19 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _prepare_group_analytic_move_line_vals |

### `_compute_analytic_distribution`
Decorator: `api.depends('product_id', 'account_id', 'job_cost_sheet_id', 'job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:469 | Không | - | analytic_distribution | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:203 | Có | 1/1 | analytic_distribution | - | - | - | - | ghi đè chuẩn |
| 3 | sale_expense | Chuẩn Odoo | models/hr_expense.py:27 | Có | 0/1 | analytic_distribution | - | - | 2 | - | - |
| 4 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/hr_expense.py:36 | Có | 2/3 | analytic_distribution, ','.join(map(str, sorted(list(map(int, analytic_account_ids))))) | - | - | 1 | - | ghi đè chuẩn |
| 5 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense.py:23 | Có | 1/2 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `_compute_original_analytic_account_ids`
Decorator: `api.depends(lambda self: self._depends_original_analytic_account_ids())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:73 | Không | - | original_analytic_account_ids | - | - | - | - | gọi _depends_original_analytic_account_ids,_get_original_analytic_account_ids |
| 2 | hotfix_xb_approval_28 | Tùy chỉnh Xboss | models/hr_expense.py:20 | Không | - | original_analytic_account_ids | - | - | - | - | gọi _depends_original_analytic_account_ids,_get_original_analytic_account_ids |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:65 | Có | 1/1 | original_analytic_account_ids | - | - | - | - | gọi _depends_original_analytic_account_ids,_get_original_analytic_account_ids |
| 4 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense.py:8 | Có | 1/1 | original_analytic_account_ids | - | - | - | - | gọi _depends_original_analytic_account_ids,_get_original_analytic_account_ids |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:616 | Có | 3/0 | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:125 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense.py:11 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/hr_expense.py:15 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn |

### `_check_format_reference`
Decorator: `api.constrains('reference')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:110 | Không | - | - | - | - | - | Bill Number must be a number. | - |
| 2 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:60 | Có | 1/0 | - | - | - | - | - | - |
| 3 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense.py:16 | Có | 1/0 | - | - | - | - | - | - |

### `_compute_tax_amount`
Decorator: `api.depends('total_amount', 'currency_rate', 'tax_ids', 'is_multiple_currency', 'tax_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:384 | Không | - | tax_amount | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:106 | Không | - | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense.py:13 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_convert_to_tax_base_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:493 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:305 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |
| 3 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:130 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_depends_original_analytic_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:65 | Không | - | - | - | - | - | - | - |
| 2 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense.py:21 | Có | 0/1 | - | - | - | - | - | - |
| 3 | hotfix_xb_approval_28 | Tùy chỉnh Xboss | models/hr_expense.py:11 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:567 | Có | 4/3 | sheet_id, employee_id | - | - | - | You don't have the rights to bypass the validation process of this expense.; You are not authorized to edit this expense report. | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:143 | Có | 0/6 | - | - | - | - | - | ghi đè chuẩn; gọi _get_expenses_to_track,_get_tracked_expense_line_fields,_log_expense_line_tracking |
| 3 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:84 | Có | 0/5 | - | - | - | - | When in submitted status, you may only adjust the tax type or remove non-taxable taxes | ghi đè chuẩn |

### `_check_bill_is_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:214 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:174 | Có | 1/0 | - | - | - | - | - | - |

### `_compute_account_id`
Decorator: `api.depends('product_id', 'company_id', 'analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:426 | Không | - | account_id | - | - | - | - | - |
| 2 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/hr_expense.py:11 | Có | 0/3 | account_id | - | - | 2 | - | ghi đè chuẩn |

### `_compute_analytic_distribution_custom`
Decorator: `api.depends('product_id', 'job_cost_sheet_id', 'job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:73 | Không | - | - | - | - | - | - | gọi _compute_analytic_distribution |
| 2 | hotfix_xb_approval_16 | Tùy chỉnh Xboss | models/hr_expense.py:10 | Không | - | - | - | - | - | - | gọi _compute_analytic_distribution |

### `_compute_currency_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:208 | Không | - | currency_id | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:98 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_currency_rate`
Decorator: `api.depends('currency_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:239 | Không | - | currency_rate, label_currency_rate | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:26 | Không | - | currency_rate, label_currency_rate | - | - | - | - | ghi đè chuẩn |

### `_compute_duplicate_expense_ids`
Decorator: `api.depends('employee_id', 'product_id', 'total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:443 | Không | - | duplicate_expense_ids | - | 1 | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:78 | Không | - | duplicate_expense_ids | - | 1 | - | - | ghi đè chuẩn |

### `_compute_from_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:282 | Không | - | product_has_cost, product_has_tax, quantity | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:91 | Không | - | product_has_cost, product_has_tax | - | - | - | - | ghi đè chuẩn |

### `_compute_move_type`
Decorator: `api.depends('total_amount_currency', 'to_invoice', 'jva_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:161 | Không | - | move_type | - | - | - | - | - |
| 2 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:50 | Có | 1/1 | move_type | - | - | - | - | - |

### `_compute_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:401 | Không | - | price_unit | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:56 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_tax_amount_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:372 | Không | - | tax_amount_currency, untaxed_amount_currency | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:102 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_total_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:336 | Không | - | total_amount | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:114 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_total_amount_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:312 | Không | - | total_amount_currency | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:110 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_total_amount_currency_complex`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:60 | Không | - | tax_amount_currency, untaxed_amount_currency | - | - | - | - | - |
| 2 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:70 | Có | 0/3 | tax_amount_currency, untaxed_amount_currency | - | - | - | - | - |

### `_expense_get_partner_for_total_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:300 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_36 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:73 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_original_analytic_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:83 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_approval_28 | Tùy chỉnh Xboss | models/hr_expense.py:30 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_get_split_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:758 | Không | - | - | - | - | - | - | - |
| 2 | sale_expense | Chuẩn Odoo | models/hr_expense.py:39 | Có | 0/2 | - | - | - | - | - | - |

### `_inverse_total_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:348 | Không | - | currency_rate, price_unit, tax_amount, total_amount_currency | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:118 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_inverse_total_amount_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:319 | Không | - | price_unit | - | - | - | You are not authorized to edit this expense. | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:122 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_onchange_product_has_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:222 | Không | - | quantity | - | - | - | - | - |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:126 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `force_use_expense_ref_and_document_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:152 | Không | - | - | - | - | - | - | gọi is_reimbursement_and_direct_141 |
| 2 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/hr_expense.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `is_reimbursement_and_direct_141`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:210 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:149 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `recompute_original_analytic_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:79 | Không | - | original_analytic_account_ids | - | - | - | - | gọi _get_original_analytic_account_ids,write |
| 2 | hotfix_xb_approval_28 | Tùy chỉnh Xboss | models/hr_expense.py:26 | Không | - | original_analytic_account_ids | - | - | - | - | **ghi đè không super**; gọi _get_original_analytic_account_ids,write |

### `_check_expense_payroll_currency`
Decorator: `api.constrains('reimbursed_in_payslip', 'currency_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense.py:15 | Không | - | - | - | - | - | Could not set Reimbursed in Payslip for the expense '%s [%s]' while its currency differs from the corresponding company's currency. You may need to uncheck the Reimbursed in Payslip first. | - |

### `_check_jva_remain_amount`
Decorator: `api.constrains('is_joint_venture_agreement', 'jva_paid_amount', 'total_amount_currency', 'jva_remain_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:30 | Không | - | - | - | - | - | The remain amount cannot be negative.; The paid amount cannot be greater than the total amount. | - |

### `_check_payment_mode`
Decorator: `api.constrains('payment_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:490 | Không | - | - | - | - | - | - | - |

### `_check_unique_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/hr_expense.py:9 | Không | - | - | - | - | - | - | - |

### `_compute_accounting_date`
Decorator: `api.depends('sheet_id.accounting_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:171 | Không | - | accounting_date | - | - | - | - | - |

### `_compute_approved_amount`
Decorator: `api.depends('total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:61 | Không | - | approved_amount | - | - | - | - | - |

### `_compute_can_be_reinvoiced`
Decorator: `api.depends('product_id.expense_policy')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense.py:18 | Không | - | can_be_reinvoiced | - | - | - | - | - |

### `_compute_employee_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:437 | Không | - | employee_id | - | - | - | - | - |

### `_compute_is_editable`
Decorator: `api.depends('sheet_id.is_editable')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:214 | Không | - | is_editable | - | - | - | - | - |

### `_compute_is_multiple_currency`
Decorator: `api.depends('currency_id', 'company_currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:277 | Không | - | is_multiple_currency | - | - | - | - | - |

### `_compute_is_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:28 | Không | - | is_readonly | - | - | - | - | - |

### `_compute_jva_paid_amount`
Decorator: `api.depends('total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:20 | Không | - | jva_paid_amount | - | - | - | - | - |

### `_compute_jva_remain_amount`
Decorator: `api.depends('total_amount_currency', 'jva_paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense.py:25 | Không | - | jva_remain_amount | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:234 | Không | - | name | - | - | - | - | - |

### `_compute_nb_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:479 | Không | - | nb_attachment | - | - | - | - | - |

### `_compute_operation_type`
Decorator: `api.depends('sheet_id', 'move_line_id', 'move_line_id.journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:63 | Không | - | operation_type | - | - | - | - | - |

### `_compute_original_currency_rate`
Decorator: `api.depends('move_line_id', 'move_line_id.currency_rate', 'move_line_id.move_id.manual_currency_rate_active', 'move_line_id.move_id.manual_currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:51 | Không | - | original_currency_rate | - | - | - | - | - |

### `_compute_product_description`
Decorator: `api.depends_context('lang')`, `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:229 | Không | - | product_description | - | - | - | - | - |

### `_compute_sale_order_id`
Decorator: `api.depends('can_be_reinvoiced')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense.py:23 | Không | - | sale_order_id | - | - | - | - | - |

### `_compute_sheet_workflow_stage_id`
Decorator: `api.depends(lambda self: self._depends_sheet_workflow_stage_id())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:38 | Không | - | sheet_workflow_stage_id | - | - | - | - | gọi _depends_sheet_workflow_stage_id |

### `_compute_state`
Decorator: `api.depends('sheet_id', 'sheet_id.account_move_ids', 'sheet_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:296 | Không | - | state | - | - | - | - | - |

### `_compute_tax_ids`
Decorator: `api.depends('product_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:365 | Không | - | tax_ids | - | - | - | - | - |

### `_compute_total_amount_complex`
Decorator: `api.depends('tax_amount_currency', 'untaxed_amount_currency', 'total_amount_currency', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:77 | Không | - | tax_amount, total_amount, untaxed_amount | - | - | - | - | - |

### `_compute_total_amount_currency_new`
Decorator: `api.depends('untaxed_amount_currency', 'tax_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense.py:72 | Không | - | total_amount_currency | - | - | - | - | - |

### `_compute_uom_id`
Decorator: `api.depends('product_id.uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:291 | Không | - | product_uom_id | - | - | - | - | - |

### `_default_employee_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:21 | Không | - | - | - | - | - | The current user has no related employee. Please, create one. | - |

### `_depends_sheet_workflow_stage_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:31 | Không | - | - | - | - | - | - | - |

### `_fetch_duplicate_supplier_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/hr_expense.py:20 | Không | - | - | - | 3 | - | - | gọi _check_unique_ref |

### `_get_default_expense_sheet_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:659 | Không | - | - | - | - | - | You cannot report twice the same line!; You cannot report the expenses without amount!; You cannot report expenses for different employees in the same report.; You can not create report without catego | - |

### `_get_employee_from_email`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:986 | Không | - | - | - | - | - | - | - |

### `_get_empty_list_mail_alias`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:629 | Không | - | - | - | - | 1 | - | ref hr_expense.mail_alias_expense |

### `_get_expense_line_tracking_title`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:123 | Không | - | - | - | - | - | - | - |

### `_get_expenses_to_track`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:127 | Không | - | - | - | - | - | - | - |

### `_get_tax_ids_amount_sum`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:48 | Không | - | - | - | - | - | - | - |

### `_get_tracked_expense_line_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:115 | Không | - | - | - | - | - | - | - |

### `_get_trip_linked_detail_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/hr_expense.py:32 | Không | - | - | - | - | - | - | - |

### `_inverse_account_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense.py:48 | Không | - | account_id | - | - | - | - | - |

### `_log_expense_line_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense.py:130 | Không | - | - | - | - | - | - | _message_log; gọi _get_expenses_to_track,_get_tracked_expense_line_fields |

### `_needs_product_price_computation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:420 | Không | - | - | - | - | - | - | - |

### `_onchange_payment_mode`
Decorator: `api.onchange('payment_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense.py:23 | Không | - | reimbursed_in_payslip | - | - | - | - | - |

### `_onchange_sale_order_id`
Decorator: `api.onchange('sale_order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense.py:34 | Không | - | - | - | - | - | - | - |

### `_onchange_trip_datetime`
Decorator: `api.onchange('datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/hr_expense.py:26 | Không | - | date | - | - | - | - | - |

### `_onchange_trip_method_id`
Decorator: `api.onchange('trip_method_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/hr_expense.py:22 | Không | - | product_id | - | - | - | - | - |

### `_parse_expense_subject`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:1049 | Không | - | - | - | - | - | - | gọi _parse_price,_parse_product |

### `_parse_price`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:1023 | Không | - | - | - | - | - | - | - |

### `_parse_product`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:1009 | Không | - | - | - | - | - | - | - |

### `_prepare_group_analytic_move_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_approval | Tùy chỉnh Xboss | models/hr_expense.py:14 | Không | - | - | - | - | - | - | - |

### `_prepare_payments_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:799 | Không | - | - | tạo ?; tạo ? | - | - | You need to add a manual payment method on the journal (%s) | gọi _convert_to_tax_base_line_dict |

### `_send_expense_success_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:1069 | Không | - | - | tạo mail.mail | - | 1 | - | message_post |

### `_should_preserve_tax_amount_from_origin`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_approval | Tùy chỉnh Xboss | models/hr_expense.py:52 | Không | - | - | - | - | - | - | gọi _get_tax_ids_amount_sum |

### `_unlink_except_posted_or_approved`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:562 | Không | - | - | - | - | - | You cannot delete a posted or approved expense. | - |

### `_update_to_invoice_status_for_existing_expenses`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense.py:193 | Không | - | to_invoice | - | - | - | - | - |

### `action_approve_duplicates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:750 | Không | - | - | - | - | - | - | message_post |

### `action_get_attachment_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:741 | Không | - | context, domain | - | - | - | - | - |

### `action_split_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:776 | Không | - | - | tạo hr.expense.split; tạo hr.expense.split.wizard | - | - | - | mở hr.expense.split.wizard; gọi _get_split_values |

### `action_submit_expenses`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:727 | Không | - | - | tạo hr.expense.sheet | - | - | You are not authorized to edit this expense. | mở hr.expense.sheet; gọi _get_default_expense_sheet_values |

### `action_view_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:648 | Không | - | - | - | - | - | - | mở hr.expense.sheet |

### `approval_report_get_tax_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_approval_report | Tùy chỉnh Xboss | models/hr_expense.py:13 | Không | - | - | - | - | - | - | - |

### `approval_report_get_total_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_approval_report | Tùy chỉnh Xboss | models/hr_expense.py:18 | Không | - | - | - | - | - | - | - |

### `approval_report_get_untaxed_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_approval_report | Tùy chỉnh Xboss | models/hr_expense.py:8 | Không | - | - | - | - | - | - | - |

### `attach_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:507 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/hr_expense.py:7 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `create_expense_from_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:511 | Không | - | account_id, res_id, res_model | tạo hr.expense | - | - | No attachment was provided; Invalid attachments!; The current user has no related employee, or the related employee does not belong to this company.; You need to have at least one category that can be | mở hr.expense |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:625 | Có | 0/0 | - | - | - | - | - | gọi _get_empty_list_mail_alias |

### `get_expense_dashboard`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:896 | Không | - | - | - | - | - | - | - |

### `get_expenses_to_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:712 | Không | - | - | - | - | - | You have no expense to report | - |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense.py:941 | Có | 2/11 | account_id | - | - | - | - | gọi _get_employee_from_email,_parse_expense_subject,_send_expense_success_mail |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_hr_expense | models/hr_expense.py:132 | `HrExpenseBase` | `write` | `write` | hr.expense |
| xb_hr_expense | models/hr_expense.py:133 | `HrExpenseBase` | `_prepare_payments_vals` | `_prepare_payments_vals` | hr.expense |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_expense_actions_all | Expenses Analysis | graph,pivot,tree,form | - | - | hr_expense |
| hr_expense_actions_my_all | My Expenses | tree,kanban,form,graph,pivot,activity | - | {'search_default_my_expenses': 1} | hr_expense |
| hr_expense_action_from_sale_order | Expenses | tree,form | [('sale_order_id', '=', active_id)] | {'default_sale_order_id': active_id} | sale_expense |
| hr_expense_approve_duplicate_action | Duplicate Documents | tree,form | - | - | xb_hr_expense_employee_advance_request |
| action_approval_expenses | Expenses | tree,form | [('sheet_id', '!=', False), ('move_line_id', '=', False), ('workflow_type', 'in', ['payment', 'reimbursement'])] | {'create': False, 'delete': False, 'disable_toolbar': True, 'skip_tax_validation': False} | xb_hr_expense_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_expense_my_expenses_all | My Expenses | menu_hr_expense_my_expenses | - | hr_expense |
| menu_hr_expense_all_expenses | Expenses Analysis | menu_hr_expense_reports | - | hr_expense |
| menu_approval_overview_expenses | Expenses | xb_approvals.approvals_approval_menu | base.group_user | xb_hr_expense_approval |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_business_trip_details | Business Trip Details | Trip Details: {{ object.employee_travel_request_id.name }} | {{ object.employee_id.user_id.partner_id.email_formatted }} | - | xb_business_trip_management |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_hr_expense_manager | Manager Expense | [(1, '=', 1)] | ['account.group_account_user', 'hr_expense.group_hr_expense_user'] | - | hr_expense |
| ir_rule_hr_expense_approver | Team Approver Expense | ['\|', '\|', '\|', '\|',                 ('employee_id.user_id', '=', user.id),                 ('employee_id.department_id.manager_id.user_id', '=', user.id),                 ('employee_id.parent_id. | ['hr_expense.group_hr_expense_team_approver'] | - | hr_expense |
| ir_rule_hr_expense_employee | Employee Expense | [('employee_id.user_id', '=', user.id), ('state', 'in', ('draft', 'reported'))] | ['base.group_user'] | - | hr_expense |
| ir_rule_hr_expense_employee_not_draft | Employee can't modify expense that is not in draft state | [('employee_id.user_id', '=', user.id), ('state', 'not in', ('draft', 'reported'))] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_expense |
| hr_expense_comp_rule | Expense multi company rule | [('company_id', 'in', company_ids)] | - | - | hr_expense |
| hr_expense_rule_internal_user | Employee - Own Documents Only | ['\|', ('sheet_id.responsible_id', '=', user.id), ('sheet_id.message_partner_ids', 'in', user.partner_id.ids)] | ['base.group_user'] | - | xb_hr_expense |
| hr_payroll_analysis_payroll_officer_rule | Payroll Officer: Reimbursed Expenses in Payslips | [('reimbursed_in_payslip','=',True)] | ['xb_hr_payroll.group_hr_payroll_user'] | - | xb_hr_expense_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | hr_expense |
| `hr_expense.group_hr_expense_team_approver` | RWCD | hr_expense |
| `hr_expense.group_hr_expense_manager` | RWCD | hr_expense |
| `xb_hr_payroll.group_hr_payroll_user` | R--- | xb_hr_expense_payroll |
| `base.group_user` | RWCD | xb_hr_expense_employee_advance_request |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_expense.group_hr_expense_team_approver` | Team Approver | base.group_user |
| `hr_expense.group_hr_expense_user` | All Approver | hr_expense.group_hr_expense_team_approver |
| `hr_expense.group_hr_expense_manager` | Administrator | hr_expense.group_hr_expense_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_expense_compute_price/models/hr_expense.py:126 _onchange_product_has_cost | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_compute_price/models/hr_expense.py:122 _inverse_total_amount_currency | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_compute_price/models/hr_expense.py:118 _inverse_total_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | cc1_approval/models/hr_expense.py:78 _compute_duplicate_expense_ids | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_hr_expense/models/hr_expense.py:305 _convert_to_tax_base_line_dict | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_compute_price/models/hr_expense.py:130 _convert_to_tax_base_line_dict | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_employee_advance_request/models/hr_expense.py:149 is_reimbursement_and_direct_141 | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_29/models/hr_expense.py:17 _prepare_misc_move_lines_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_36/models/hr_expense_sheet.py:73 _expense_get_partner_for_total_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_28/models/hr_expense.py:11 _depends_original_analytic_account_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_28/models/hr_expense.py:26 recompute_original_analytic_account_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_28/models/hr_expense.py:30 _get_original_analytic_account_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_29/models/hr_expense.py:8 force_use_expense_ref_and_document_date | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_unique_ref/models/hr_expense.py:20 _fetch_duplicate_supplier_reference | 3 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | xb_hr_expense/models/hr_expense.py:132 | Gán thay hàm HrExpenseBase.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/hr_expense.py:133 | Gán thay hàm HrExpenseBase._prepare_payments_vals = _prepare_payments_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_hr_expense_analytic/models/hr_expense.py:11 _compute_account_id | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense_analytic/models/hr_expense.py:36 _compute_analytic_distribution | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense.py:83 _get_original_analytic_account_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_28/models/hr_expense.py:30 _get_original_analytic_account_ids | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _prepare_move_lines_vals | 7 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, xb_hr_expense_employee_advance_request, xb_mpr_employee_advance, hotfix_jcs_1, xb_account_adjust, cc1_joint_venture_agreement...); chỉ bản cuối v |
| stacked_overrides | Trung bình | _prepare_misc_move_lines_vals | 8 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, xb_hr_expense_employee_advance_request, xb_mpr_employee_advance, hotfix_jcs_1, hotfix_xb_approval_29, cc1_joint_venture_agreement...); chỉ bản cu |
| stacked_overrides | Trung bình | _compute_original_analytic_account_ids | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_xb_approval_28, cc1_joint_venture_agreement, hotfix_jva_1); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:8 | Trường display_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:12 | Trường employee_travel_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:13 | Trường trip_method_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:14 | Trường parent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:15 | Trường paid_by_department_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:17 | Trường estimated_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense.py:18 | Trường datetime không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense/models/hr_expense.py:148 | Trường remarks không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense/models/hr_expense.py:151 | Trường move_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_payroll/models/hr_expense.py:12 | Trường hr_payslip_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:11 | Trường approved_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:12 | Trường original_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:13 | Trường move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:14 | Trường original_analytic_account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:16 | Trường purchase_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:17 | Trường workflow_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:18 | Trường apr_move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:20 | Trường move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense.py:25 | Trường is_invalid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/models/hr_expense.py:8 | Trường requisition_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_compute_price/models/hr_expense.py:19 | Trường untaxed_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_mpr_employee_advance/models/hr_expense.py:7 | Trường material_requisition_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval/models/hr_expense.py:38 | Trường account_name không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval/models/hr_expense.py:39 | Trường vendor_vat không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval/models/hr_expense.py:40 | Trường vendor_address không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval/models/hr_expense.py:42 | Trường operation_type không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval/models/hr_expense.py:46 | Trường original_currency_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense.py:10 | Trường is_joint_venture_agreement không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense.py:12 | Trường jva_paid_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense.py:13 | Trường jva_type không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense.py:17 | Trường jva_remain_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_approval/models/hr_expense.py:7 | Trường group_analytic_account_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:98 _compute_currency_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:126 _onchange_product_has_cost | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:26 _compute_currency_rate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:91 _compute_from_product | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:110 _compute_total_amount_currency | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:122 _inverse_total_amount_currency | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:114 _compute_total_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:118 _inverse_total_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:102 _compute_tax_amount_currency | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:106 _compute_tax_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/hr_expense.py:13 _compute_tax_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:56 _compute_price_unit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_analytic/models/hr_expense.py:11 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/hr_expense.py:78 _compute_duplicate_expense_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense.py:203 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_analytic/models/hr_expense.py:36 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_mpr_employee_advance/models/hr_expense.py:23 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense.py:305 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_compute_price/models/hr_expense.py:130 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/hr_expense.py:143 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_approval/models/hr_expense.py:84 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense.py:125 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_requisition_request/models/hr_expense.py:11 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_workflow_request_ipc/models/hr_expense.py:15 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense.py:182 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense.py:111 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_mpr_employee_advance/models/hr_expense.py:14 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_jcs_1/models/hr_expense.py:7 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/hr_expense.py:16 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_joint_venture_agreement/models/hr_expense.py:39 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_approval/models/hr_expense.py:19 _prepare_move_lines_vals | Ghi đè hàm chuẩn Odoo |
