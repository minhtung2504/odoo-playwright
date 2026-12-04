# Hồ sơ kỹ thuật: `employee.advance`

Mô tả: Employee Advance  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `attachment.download.mixin`, `analytic.mixin`, `expense.request.mixin`, `workflow.mixin`, `cc1.approval.report.mixin`  
Thuộc tính: _order=date desc, id, _description=Employee Advance

## Số liệu

- Trường: 48 (Xboss 48, chuẩn bị sửa 0)
- Hàm: 82 (ghi đè hàm chuẩn 0, ghi đè không gọi super 9)
- Nút: 21 (Xboss 21); báo cáo 1; cron 0; record rule 5
- Phát hiện: {'Cao': 10, 'Trung bình': 14, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_employee_advance | Tùy chỉnh Xboss | define | models/employee_advance.py:5 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/employee_advance.py:9 |
| cc1_approval_report | Tùy chỉnh Xboss | extend | models/employee_advance.py:5 |
| xb_hr_expense_payment_widget | Tùy chỉnh Xboss | extend | models/employee_advance.py:7 |
| xb_workflow_attachment_watermark | Tùy chỉnh Xboss | extend | models/employee_advance.py:4 |
| hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | extend | models/employee_advance.py:6 |
| hotfix_approval_payment_widget_5 | Tùy chỉnh Xboss | extend | models/employee_advance.py:4 |
| hotfix_approval_payment_widget_8 | Tùy chỉnh Xboss | extend | models/employee_advance.py:6 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/employee_advance.py:5 |
| hotfix_approval_payment_widget_3 | Tùy chỉnh Xboss | extend | models/employee_advance.py:6 |
| xb_mpr_employee_advance | Tùy chỉnh Xboss | extend | models/employee_advance.py:6 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/employee_advance.py:4 |
| hotfix_xb_workflow_attachment_watermark_2 | Tùy chỉnh Xboss | extend | models/enable_watermark.py:12 |
| hotfix_xb_approval_53 | Tùy chỉnh Xboss | extend | models/employee_advance.py:6 |
| hrr4_approval | Tùy chỉnh Xboss | extend | models/employee_advance.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | `name` | Char | Tùy chỉnh Xboss | - | True | / | - | - | xb_hr_employee_advance:42 | - |
| Requested Date | `date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_hr_employee_advance:43 | - |
| Requestor | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | _get_default_employee | - | hr.employee | xb_hr_employee_advance:44 | - |
| Job Position | `job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_and_department` (lưu) | hr.job | xb_hr_employee_advance:46 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_job_and_department` (lưu) | hr.department | xb_hr_employee_advance:48 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_hr_employee_advance:50 | - |
| Employee Advance Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | False | - | _get_default_journal | - | account.journal | xb_hr_employee_advance:51 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_currency` (lưu) | res.currency | xb_hr_employee_advance:54 | - |
| Advance Lines | `lines` | One2many | Tùy chỉnh Xboss | - | False | - | - | employee.advance.line | xb_hr_employee_advance:58 | - |
| - | `check_account_advance_employee` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_check_account_advance_employee` | - | xb_hr_employee_advance:60 | - |
| Payments | `payment_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.payment | xb_hr_employee_advance:66 | - |
| Payment Status | `payment_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_state` (lưu) | `not_paid` = Not Paid; `partial` = Partially Paid; `paid` = Paid; `done` = Reconciled | xb_hr_employee_advance:67 | - |
| Has Outstanding Payments | `has_outstanding_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_outstanding_payment` | - | xb_hr_employee_advance:74 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = To Submit; `pending` = Submitted; `approved` = Approved; `refused` = Refused; `done` = Done; `cancel` = Cancelled | xb_hr_employee_advance:80 | - |
| Total Amount | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | xb_hr_employee_advance:90 | - |
| Total Approved Amount | `approved_amount` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_approved_amount` (lưu) | - | xb_hr_employee_advance:92 | - |
| Balance | `balance` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_balance` (lưu) | - | xb_hr_employee_advance:94 | - |
| Document Count | `documents_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_ids` | - | xb_hr_employee_advance:99 | - |
| Responsible | `responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_employee_advance:100 | - |
| Reconcile Amount | `to_reconcile_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_reconcile_amount` (lưu) | - | xb_hr_employee_advance:101 | xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2 |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_employee_advance:102 | - |
| Date Return | `date_return` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:13 | - |
| Is Editable By Current User | `is_editable` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_editable` | - | xb_hr_expense_employee_advance_request:14 | - |
| Payments Count | `payments_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_count` | - | xb_hr_expense_employee_advance_request:15 | - |
| Payment Reference | `payment_ref` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_ref` | - | xb_hr_expense_employee_advance_request:16 | - |
| Main Attachments | `main_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_additional_attachment_ids` | ir.attachment | xb_hr_expense_employee_advance_request:18 | - |
| Additional Attachments | `additional_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_additional_attachment_ids` | ir.attachment | xb_hr_expense_employee_advance_request:19 | - |
| Allocated Payments | `allocation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_employee_advance_request:20 | - |
| Analytic Accounts | `project_analytic_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_project_analytic_ids` (lưu) | account.analytic.account | xb_hr_expense_employee_advance_request:21 | - |
| Expense Advance Lines | `expense_advance_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense.advance.line | xb_hr_expense_employee_advance_request:24 | - |
| Reimbursement Count | `reimbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_reimbursement_count` | - | xb_hr_expense_employee_advance_request:25 | - |
| Reimbursements | `reimbursement_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_reimbursement_ids` | hr.expense.sheet | xb_hr_expense_employee_advance_request:26 | - |
| - | `outstanding_credits_debits_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | xb_hr_expense_payment_widget:11 | hotfix_approval_payment_widget_2 |
| - | `has_outstanding` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | xb_hr_expense_payment_widget:16 | hotfix_approval_payment_widget_2 |
| - | `payments_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_reconciled_info` | - | xb_hr_expense_payment_widget:20 | hotfix_approval_payment_widget_2 |
| Residual Amount | `amount_residual` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_residual` (lưu) | - | xb_hr_expense_payment_widget:25 | hotfix_approval_payment_widget_2 |
| Is Payment Order Created | `is_payment_order_created` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_approval_payment_widget_5:7 | - |
| Loan Disbursements | `disbursement_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | re.loan.note.disbursement | xb_account_approval_loan:8 | - |
| - | `loan_disbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_loan_disbursement_count` | - | xb_account_approval_loan:11 | - |
| - | `workflow_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.type` | - | xb_mpr_employee_advance:9 | - |
| Material Purchase Requisition | `material_requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition | xb_mpr_employee_advance:10 | - |
| Auto-complete | `auto_material_requisition_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | material.purchase.requisition | xb_mpr_employee_advance:11 | - |
| - | `available_material_requisition_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_material_requisition_ids` | material.purchase.requisition | xb_mpr_employee_advance:12 | - |
| Material Purchase Requisition Count | `mpr_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_mpr_count` | - | xb_mpr_employee_advance:13 | - |
| Job Sheet Count | `job_sheet_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_sheet_count` | - | xb_mpr_employee_advance:14 | - |
| Job Cost Line Count | `job_cost_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_line_count` | - | xb_mpr_employee_advance:15 | - |
| Contract Due Date | `contract_due_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | hrr4_approval:7 | - |
| Subcontractor Job | `subcontractor_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | hrr4_approval:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_employee_advance |
| `additional_attachment_ids` | compute | - | xb_hr_expense_employee_advance_request |
| `amount` | compute | ['lines.amount'] | xb_hr_employee_advance |
| `amount_residual` | compute | ['approved_amount', 'payment_ids.state', 'payment_ids.amount', 'allocation_line_ids.payment_ids.state', 'allocation_line_ids.amount', 'approved_amount', 'payment_ids.state', 'payment_ids.amount', 'all | hotfix_approval_payment_widget_2 |
| `approved_amount` | compute | ['lines.approved_amount'] | xb_hr_employee_advance |
| `auto_material_requisition_id` | onchange | ['auto_material_requisition_id'] | xb_mpr_employee_advance _onchange_auto_material_requisition_id |
| `available_material_requisition_ids` | compute | ['partner_id', 'company_id', 'currency_id'] | xb_mpr_employee_advance |
| `balance` | compute | ['approved_amount', 'payment_ids', 'payment_ids.amount', 'payment_ids.state'] | xb_hr_employee_advance |
| `check_account_advance_employee` | compute | ['employee_id'] | xb_hr_employee_advance |
| `company_id` | field_default | lambda self: self.env.company | xb_hr_employee_advance |
| `currency_id` | compute | ['company_id', 'employee_id'] | xb_hr_employee_advance |
| `date` | field_default | fields.Date.today | xb_hr_employee_advance |
| `department_id` | compute | ['employee_id'] | xb_hr_employee_advance |
| `documents_count` | compute | - | xb_hr_employee_advance |
| `emp_advance_id` | button_context | id | xb_hr_employee_advance %(employee_advance_payment_action)d |
| `employee_id` | field_default | _get_default_employee | xb_hr_employee_advance |
| `has_outstanding` | compute | - | hotfix_approval_payment_widget_3 |
| `has_outstanding_payment` | compute | ['payment_ids', 'payment_ids.state'] | xb_hr_employee_advance |
| `is_editable` | compute | ['payment_state'] | xb_hr_expense_employee_advance_request |
| `job_cost_line_count` | compute | ['lines.job_cost_line_id'] | xb_mpr_employee_advance |
| `job_id` | compute | ['employee_id'] | xb_hr_employee_advance |
| `job_sheet_count` | compute | ['lines.job_cost_sheet_id'] | xb_mpr_employee_advance |
| `journal_id` | field_default | _get_default_journal | xb_hr_employee_advance |
| `loan_disbursement_count` | compute | ['disbursement_ids'] | xb_account_approval_loan |
| `main_attachment_ids` | compute | - | xb_hr_expense_employee_advance_request |
| `mpr_count` | compute | ['material_requisition_id'] | xb_mpr_employee_advance |
| `name` | field_default | / | xb_hr_employee_advance |
| `outstanding_credits_debits_widget` | compute | - | hotfix_approval_payment_widget_3 |
| `payment_ref` | compute | ['payment_ids', 'payment_ids.name'] | xb_hr_expense_employee_advance_request |
| `payment_state` | compute | ['balance', 'amount', 'state', 'has_outstanding_payment', 'payment_ids.line_ids', 'payment_ids.line_ids.reconciled'] | xb_hr_employee_advance |
| `payments_count` | compute | ['payment_ids'] | xb_hr_expense_employee_advance_request |
| `payments_widget` | compute | ['approved_amount', 'approved_amount'] | hotfix_approval_payment_widget_2 |
| `project_analytic_ids` | compute | ['lines.analytic_distribution'] | xb_hr_expense_employee_advance_request |
| `reimbursement_count` | compute | - | xb_hr_expense_employee_advance_request |
| `reimbursement_ids` | compute | - | xb_hr_expense_employee_advance_request |
| `state` | field_default | draft | xb_hr_employee_advance |
| `to_reconcile_amount` | compute | ['payment_ids', 'payment_ids.state', 'payment_ids.amount', 'payment_ids.currency_id', 'payment_ids.line_ids', 'payment_ids.line_ids.amount_residual', 'currency_id'] | xb_hr_employee_advance |
| `workflow_type` | related | expense_workflow_id.type | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_employee_id` | employee_id | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:55 |
| `_onchange_partner_id` | employee_id, partner_id, mode_payment | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:61 |
| `_onchange_auto_material_requisition_id` | auto_material_requisition_id | auto_material_requisition_id | xb_mpr_employee_advance/models/employee_advance.py:83 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `job_id` | `_compute_job_and_department` | Có | employee_id | xb_hr_employee_advance/models/employee_advance.py:171 |
| `department_id` | `_compute_job_and_department` | Có | employee_id | xb_hr_employee_advance/models/employee_advance.py:171 |
| `currency_id` | `_compute_currency` | Có | company_id, employee_id | xb_hr_employee_advance/models/employee_advance.py:166 |
| `check_account_advance_employee` | `_compute_check_account_advance_employee` | Không | employee_id | xb_hr_employee_advance/models/employee_advance.py:177 |
| `payment_state` | `_compute_payment_state` | Có | balance, amount, state, has_outstanding_payment, payment_ids.line_ids, payment_ids.line_ids.reconciled | xb_hr_employee_advance/models/employee_advance.py:198 |
| `has_outstanding_payment` | `_compute_has_outstanding_payment` | Không | payment_ids, payment_ids.state | xb_hr_employee_advance/models/employee_advance.py:215 |
| `amount` | `_compute_amount` | Có | lines.amount | xb_hr_employee_advance/models/employee_advance.py:183 |
| `approved_amount` | `_compute_approved_amount` | Có | lines.approved_amount | xb_hr_employee_advance/models/employee_advance.py:188 |
| `balance` | `_compute_balance` | Có | approved_amount, payment_ids, payment_ids.amount, payment_ids.state | xb_hr_employee_advance/models/employee_advance.py:193 |
| `documents_count` | `_compute_document_ids` | Không | - | xb_hr_employee_advance/models/employee_advance.py:145 |
| `to_reconcile_amount` | `_compute_to_reconcile_amount` | Có | payment_ids, payment_ids.state, payment_ids.amount, payment_ids.currency_id, payment_ids.line_ids, payment_ids.line_ids.amount_residual, currency_id | xb_hr_employee_advance/models/employee_advance.py:139 |
| `is_editable` | `_compute_is_editable` | Không | payment_state | xb_hr_expense_employee_advance_request/models/employee_advance.py:104 |
| `payments_count` | `_compute_payments_count` | Không | payment_ids | xb_hr_expense_employee_advance_request/models/employee_advance.py:88 |
| `payment_ref` | `_compute_payment_ref` | Không | payment_ids, payment_ids.name | xb_hr_expense_employee_advance_request/models/employee_advance.py:83 |
| `main_attachment_ids` | `_compute_additional_attachment_ids` | Không | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:77 |
| `additional_attachment_ids` | `_compute_additional_attachment_ids` | Không | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:77 |
| `project_analytic_ids` | `_compute_project_analytic_ids` | Có | lines.analytic_distribution | xb_hr_expense_employee_advance_request/models/employee_advance.py:69 |
| `reimbursement_count` | `_compute_reimbursement_count` | Không | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:35 |
| `reimbursement_ids` | `_compute_reimbursement_ids` | Không | - | xb_hr_expense_employee_advance_request/models/employee_advance.py:28 |
| `outstanding_credits_debits_widget` | `_compute_payments_widget_to_reconcile_info` | Không | - | hotfix_approval_payment_widget_3/models/employee_advance.py:9 |
| `has_outstanding` | `_compute_payments_widget_to_reconcile_info` | Không | - | hotfix_approval_payment_widget_3/models/employee_advance.py:9 |
| `payments_widget` | `_compute_payments_widget_reconciled_info` | Không | approved_amount, approved_amount | hotfix_approval_payment_widget_2/models/employee_advance.py:127 |
| `amount_residual` | `_compute_amount_residual` | Có | approved_amount, payment_ids.state, payment_ids.amount, allocation_line_ids.payment_ids.state, allocation_line_ids.amount, approved_amount, payment_ids.state, payment_ids.amount, allocation_line_ids.p | hotfix_approval_payment_widget_2/models/employee_advance.py:48 |
| `loan_disbursement_count` | `_compute_loan_disbursement_count` | Không | disbursement_ids | xb_account_approval_loan/models/employee_advance.py:16 |
| `available_material_requisition_ids` | `_compute_available_material_requisition_ids` | Không | partner_id, company_id, currency_id | xb_mpr_employee_advance/models/employee_advance.py:71 |
| `mpr_count` | `_compute_mpr_count` | Không | material_requisition_id | xb_mpr_employee_advance/models/employee_advance.py:28 |
| `job_sheet_count` | `_compute_job_sheet_count` | Không | lines.job_cost_sheet_id | xb_mpr_employee_advance/models/employee_advance.py:23 |
| `job_cost_line_count` | `_compute_job_cost_line_count` | Không | lines.job_cost_line_id | xb_mpr_employee_advance/models/employee_advance.py:18 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_employee_id` | employee_id | The employee '%s' you've selected has no Work Contact specified. Please specify one for this employee first. | xb_hr_employee_advance/models/employee_advance.py:159 |
| `_check_unique_name_cross_models` | name | The code '%s' already exists in the system. Please check again.; The code '%s' already exists in Expense. Please check again. | xb_hr_expense_employee_advance_request/models/employee_advance.py:259 |
| `_unlink_except_number_generated` | - | You cannot delete this document because a document number has already been generated. Please archive it instead of deleting. | cc1_approval/models/employee_advance.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Pay | `%(employee_advance_payment_action)d` | action | state not in ('validate', 'done') or balance == 0 | xb_hr_employee_advance.group_employee_advance_user,account.group_account_user | - | xb_hr_employee_advance |
| - | `action_open_attachments` | object | documents_count == 0 | - | - | xb_hr_employee_advance |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_hr_employee_advance |
| - | `action_view_payments` | object | - | xb_hr_employee_advance.group_employee_advance_user,account.group_account_user | - | xb_hr_expense_employee_advance_request |
| - | `action_view_reimbursements` | object | reimbursement_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| Create Payment | `create_payment` | object | not is_create_payment | - | - | xb_hr_expense_employee_advance_request |
| Export List Attachment Files | `action_open_download_attachment` | object | - | - | - | xb_hr_expense_employee_advance_request |
| Download ZIP File | `action_open_download_attachment` | object | - | - | - | xb_hr_expense_employee_advance_request |
| Adjust Approved Amount | `action_adjust_approved_amount` | object | not is_display_adjust_amount_button | xb_hr_expense_employee_advance_request.group_approval_adjust_amount | - | xb_hr_expense_employee_advance_request |
| Allocate Payments | `action_allocate_payment` | object | not is_display_allocation_payment_button | xb_hr_expense_employee_advance_request.group_approval_allocation_payments | - | xb_hr_expense_employee_advance_request |
| Create Payment | `action_quick_create_payment` | object | not is_display_create_payment_button | account.group_account_invoice,account.group_account_readonly | - | xb_hr_expense_employee_advance_request |
| - | `action_view_project_analytics` | object | - | - | - | xb_hr_expense_employee_advance_request |
| Remove | `action_remove_existed_payment` | object | not is_existed_payment or payment_state != 'draft' | - | - | xb_hr_expense_payment_widget |
| Reconcile | `set_workflow_close` | object | not is_display_close_adv_req_button | - | - | xb_hr_expense_payment_widget |
| Remove | `action_remove_existed_payment` | object | not is_existed_payment or payment_state != 'draft' | - | - | hotfix_approval_payment_widget_2 |
| - | `action_view_loan_disbursements` | object | loan_disbursement_count == 0 | re_loan.group_loan_user | - | xb_account_approval_loan |
| Create Disbursement | `action_create_disbursement` | object | not is_create_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |
| Add Disbursement | `action_add_disbursement` | object | not is_create_disbursement or not has_unlinked_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |
| - | `action_open_job_cost_sheet` | object | job_sheet_count == 0 | - | - | xb_mpr_employee_advance |
| - | `action_open_job_cost_lines` | object | job_cost_line_count == 0 | - | - | xb_mpr_employee_advance |
| - | `action_open_material_purchase_requisition` | object | mpr_count == 0 | - | - | xb_mpr_employee_advance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_payments_widget_to_reconcile_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:53 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:52 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | - | - | - |
| 3 | hotfix_approval_payment_widget_5 | Tùy chỉnh Xboss | models/employee_advance.py:10 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | - | - | - |
| 4 | hotfix_approval_payment_widget_3 | Tùy chỉnh Xboss | models/employee_advance.py:9 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | - | - | - |

### `_get_allowed_amount_to_allocate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:226 | Không | - | - | - | - | - | - | gọi _get_payment_amount |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:277 | Có | 0/2 | - | - | - | - | - | - |
| 3 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:248 | Có | 0/2 | - | - | - | - | - | - |
| 4 | xb_account_approval_loan | Tùy chỉnh Xboss | models/employee_advance.py:20 | Có | 0/1 | - | - | - | - | - | - |

### `js_assign_outstanding_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:221 | Không | - | amount, comment, employee_advance_id, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the advance. | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:203 | Không | - | comment, employee_advance_id, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the advance. | **ghi đè không super** |
| 3 | hotfix_approval_payment_widget_8 | Tùy chỉnh Xboss | models/employee_advance.py:10 | Không | - | comment, employee_advance_id, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the advance. | **ghi đè không super** |
| 4 | hotfix_xb_approval_53 | Tùy chỉnh Xboss | models/employee_advance.py:10 | Không | - | comment, employee_advance_id, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the advance. | **ghi đè không super** |

### `_get_advance_paid_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:30 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:29 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | hotfix_approval_payment_widget_8 | Tùy chỉnh Xboss | models/employee_advance.py:43 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_compute_amount_residual`
Decorator: `api.depends('approved_amount', 'payment_ids.state', 'payment_ids.amount', 'allocation_line_ids.payment_ids.state', 'allocation_line_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:49 | Không | - | amount_residual | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:48 | Không | - | amount_residual | - | - | - | - | - |

### `_compute_payments_widget_reconciled_info`
Decorator: `api.depends('approved_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:137 | Không | - | payments_widget | - | - | 1 | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:127 | Không | - | payments_widget | - | - | 1 | - | - |

### `_generate_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:222 | Không | - | - | - | - | - | - | số CT employee.advance |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:237 | Có | 1/0 | - | - | - | - | - | - |

### `_get_all_reconciled_advance_partials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:207 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:189 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_allocation_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:282 | Có | 0/2 | - | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:253 | Có | 0/2 | - | - | - | - | - | - |

### `_get_attachment_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:235 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:132 | Có | 1/0 | - | - | - | - | - | - |

### `_is_enable_watermark_attachment_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_attachment_watermark | Tùy chỉnh Xboss | models/employee_advance.py:7 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_workflow_attachment_watermark_2 | Tùy chỉnh Xboss | models/enable_watermark.py:15 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `js_remove_outstanding_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/employee_advance.py:265 | Không | - | employee_advance_id | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/employee_advance.py:236 | Không | - | employee_advance_id | - | - | - | - | **ghi đè không super** |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:112 | Không | - | - | - | - | - | - | - |
| 2 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:117 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_approval_report_get_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/employee_advance.py:9 | Không | - | - | - | - | - | - | - |

### `_check_employee_id`
Decorator: `api.constrains('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:159 | Không | - | - | - | - | 1 | The employee '%s' you've selected has no Work Contact specified. Please specify one for this employee first. | - |

### `_check_material_requisition_in_other_employee_advances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:107 | Không | - | - | - | - | - | Your selected requisition already added in another request: {} (Request ID: {}) | - |

### `_check_material_requisition_not_in_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:102 | Không | - | - | - | - | - | - | - |

### `_check_payment_deadline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:247 | Không | - | - | - | - | 1 | The payment deadline must be greater than the minimum payment cycle days (%s days) from today. | - |

### `_check_unique_name_cross_models`
Decorator: `api.constrains('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:259 | Không | - | - | - | - | 2 | The code '%s' already exists in the system. Please check again.; The code '%s' already exists in Expense. Please check again. | - |

### `_compute_additional_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:77 | Không | - | additional_attachment_ids, main_attachment_ids | - | - | - | - | gọi _get_additional_attachment_ids,_get_attachment_ids |

### `_compute_amount`
Decorator: `api.depends('lines.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:183 | Không | - | amount | - | - | - | - | - |

### `_compute_approved_amount`
Decorator: `api.depends('lines.approved_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:188 | Không | - | approved_amount | - | - | - | - | - |

### `_compute_available_material_requisition_ids`
Decorator: `api.depends('partner_id', 'company_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:71 | Không | - | available_material_requisition_ids | - | - | - | - | gọi _load_material_requisition_domain |

### `_compute_balance`
Decorator: `api.depends('approved_amount', 'payment_ids', 'payment_ids.amount', 'payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:193 | Không | - | balance | - | - | - | - | - |

### `_compute_check_account_advance_employee`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:177 | Không | - | check_account_advance_employee | - | - | - | - | - |

### `_compute_currency`
Decorator: `api.depends('company_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:166 | Không | - | currency_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'label')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:232 | Không | - | - | - | - | - | - | - |

### `_compute_document_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:145 | Không | - | documents_count | - | - | - | - | gọi _get_additional_attachment_ids,_get_attachment_ids |

### `_compute_has_outstanding_payment`
Decorator: `api.depends('payment_ids', 'payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:215 | Không | - | has_outstanding_payment | - | - | - | - | - |

### `_compute_is_editable`
Decorator: `api.depends('payment_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:104 | Không | - | is_editable | - | - | - | - | - |

### `_compute_job_and_department`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:171 | Không | - | department_id, job_id | - | - | - | - | - |

### `_compute_job_cost_line_count`
Decorator: `api.depends('lines.job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:18 | Không | - | job_cost_line_count | - | - | - | - | - |

### `_compute_job_sheet_count`
Decorator: `api.depends('lines.job_cost_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:23 | Không | - | job_sheet_count | - | - | - | - | - |

### `_compute_loan_disbursement_count`
Decorator: `api.depends('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/employee_advance.py:16 | Không | - | loan_disbursement_count | - | - | - | - | - |

### `_compute_mpr_count`
Decorator: `api.depends('material_requisition_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:28 | Không | - | mpr_count | - | - | - | - | - |

### `_compute_payment_ref`
Decorator: `api.depends('payment_ids', 'payment_ids.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:83 | Không | - | payment_ref | - | - | - | - | - |

### `_compute_payment_state`
Decorator: `api.depends('balance', 'amount', 'state', 'has_outstanding_payment', 'payment_ids.line_ids', 'payment_ids.line_ids.reconciled')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:198 | Không | - | payment_state | - | - | - | - | - |

### `_compute_payments_count`
Decorator: `api.depends('payment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:88 | Không | - | payments_count | - | - | - | - | - |

### `_compute_project_analytic_ids`
Decorator: `api.depends('lines.analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:69 | Không | - | project_analytic_ids | - | - | - | - | - |

### `_compute_reimbursement_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:35 | Không | - | reimbursement_count | - | - | - | - | - |

### `_compute_reimbursement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:28 | Không | - | reimbursement_ids | - | - | - | - | - |

### `_compute_to_reconcile_amount`
Decorator: `api.depends('payment_ids', 'payment_ids.state', 'payment_ids.amount', 'payment_ids.currency_id', 'payment_ids.line_ids', 'payment_ids.line_ids.amount_residual', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:139 | Không | - | to_reconcile_amount | - | - | - | - | - |

### `_filter_role_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:279 | Có | 0/2 | - | - | - | - | - | - |

### `_get_additional_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:127 | Có | 0/2 | - | - | - | - | - | - |

### `_get_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:111 | Có | 0/3 | - | - | - | - | - | - |

### `_get_default_employee`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:12 | Không | - | - | - | - | 1 | - | - |

### `_get_default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:35 | Không | - | - | - | - | 1 | - | - |

### `_get_default_payment_amount_by_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:203 | Không | - | - | - | - | - | - | - |

### `_get_employee_id_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:25 | Không | - | - | - | - | - | - | - |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:262 | Có | 0/1 | - | - | - | - | - | gọi _get_attachment_ids |

### `_get_payment_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:206 | Không | - | - | - | - | - | - | - |

### `_get_reference_document_from_source`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:96 | Không | - | - | - | - | - | - | - |

### `_get_workflow_signing_date_pattern`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/employee_advance.py:23 | Không | - | - | - | - | - | - | - |

### `_load_material_requisition_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:53 | Không | - | - | - | - | - | - | - |

### `_onchange_auto_material_requisition_id`
Decorator: `api.onchange('auto_material_requisition_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:83 | Không | - | auto_material_requisition_id | - | - | - | - | gọi _check_material_requisition_in_other_employee_advances,_check_material_requisition_not_in_employee_advance,_get_reference_document_from_source |

### `_onchange_employee_id`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:55 | Không | - | - | - | - | 1 | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('employee_id', 'partner_id', 'mode_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:61 | Không | - | - | - | - | - | - | - |

### `_search_reimbursement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:32 | Không | - | - | - | - | - | - | - |

### `_unlink_except_number_generated`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/employee_advance.py:8 | Không | - | - | - | - | - | You cannot delete this document because a document number has already been generated. Please archive it instead of deleting. | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:108 | Không | - | - | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:124 | Không | - | state | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:133 | Không | - | state | - | - | - | - | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:130 | Không | - | state | - | - | - | - | - |

### `action_open_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:242 | Không | - | - | - | - | - | - | ref xb_hr_employee_advance.ir_attachment_view_search_inherit_employee_advance,xb_hr_employee_advance.ir_attachment_employee_advance_list_view; mở ir.attachment; gọi _get_attachment_domain |

### `action_open_job_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:39 | Không | - | - | - | - | - | - | - |

### `action_open_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:32 | Không | - | - | - | - | - | - | - |

### `action_open_material_purchase_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:46 | Không | - | - | - | - | - | - | - |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:127 | Không | - | state | - | - | - | - | - |

### `action_register_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:266 | Không | - | - | - | - | - | - | - |

### `action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:121 | Không | - | state | - | - | - | - | - |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:104 | Không | - | state | - | - | - | - | gọi _validate_analytic_distribution |

### `action_view_loan_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/employee_advance.py:25 | Không | - | res_id, views | - | - | - | - | - |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:92 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_account_payment_form |

### `action_view_project_analytics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:285 | Không | - | - | - | - | - | - | - |

### `action_view_reimbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:39 | Không | - | - | - | - | - | - | ref hr_expense.view_hr_expense_sheet_form |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/employee_advance.py:228 | Có | 0/2 | name | tạo ? | - | - | - | - |

### `get_report_zip_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:276 | Không | - | - | - | - | - | - | - |

### `get_view_action_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/employee_advance.py:12 | Không | - | - | - | - | - | - | - |

### `get_views`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/employee_advance.py:16 | Có | 0/2 | - | - | - | - | - | - |

### `is_multiple_vendors`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:244 | Không | - | - | - | - | - | - | - |

### `workflow_button_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:268 | Có | 2/0 | - | - | - | - | - | gọi _check_payment_deadline |

### `workflow_button_wizard_action_prepare_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/employee_advance.py:153 | Có | 0/4 | default_amount_to_payment, default_communication, default_company_id, default_currency_id, default_hide_invalid_invoice, default_line_ids | - | - | - | - | gọi _get_allocation_line_ids,_get_allowed_amount_to_allocate |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| just_workflow_engine | models/base.py:340 | `BM` | `workflow_button_action` | `workflow_button_action` | - |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| employee_advance_action_request | Employee Advance | kanban,tree,form | - | - | xb_hr_employee_advance |
| employee_advance_action_analysis | Employee Advance Analysis | pivot,graph | - | {} | xb_hr_employee_advance |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| employee_advance_menu_request | Advances | employee_advance_menu | - | xb_hr_employee_advance |
| employee_advance_menu_report | Reports | employee_advance_menu_root | xb_hr_employee_advance.group_employee_advance_admin | xb_hr_employee_advance |
| employee_advance_menu_request | Advances | xb_hr_expense.menu_finance_advance_expense_rfp | - | xb_hr_expense_employee_advance_request |
| xb_hr_employee_advance.employee_advance_menu_report | Advance Reports | hr_expense.menu_hr_expense_reports | xb_hr_employee_advance.group_employee_advance_admin | xb_hr_expense_employee_advance_request |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| advance_request_report | BM.01TT - Advance Request Report | qweb-pdf | cc1_approval_report.template_advance_request_report | - | cc1_approval_report |

## Cron

không có

## Hành động tự động

| id | name | trigger | domain | module |
|---|---|---|---|---|
| base_automation_employee_advance | Create Activity: Pay Advance | on_create_or_write | [("state", "=", "validate")] | xb_hr_employee_advance |

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| base_automation_action_activity | Create activity: Payment Advance | next_activity | - | xb_hr_employee_advance |
| action_download_zip_attachment | Download ZIP File | code | xb_hr_employee_advance.model_employee_advance | xb_hr_employee_advance |
| action_print_attachment_report | Export List Attachment Files | code | xb_hr_employee_advance.model_employee_advance | xb_hr_employee_advance |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| employee_advance_rule_internal_user | Employee - Own Documents Only | ['\|', '\|', ('employee_id.user_id', '=', user.id), ('responsible_id', '=', user.id), ('message_partner_ids', 'in', user.partner_id.ids)] | ['base.group_user'] | - | xb_hr_employee_advance |
| employee_advance_rule_user | Employee Advance User | [(1,'=',1)] | ['xb_hr_employee_advance.group_employee_advance_user'] | - | xb_hr_employee_advance |
| employee_advance_rule_account_user | Employee Advance - Account User | [(1,'=',1)] | ['account.group_account_user'] | - | xb_hr_employee_advance |
| employee_advance_rule_multicompany | Multi-company rule on each employee advance | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_employee_advance |
| ir_rule_employee_advance_loan_user_read | Loan user: read loan-linked employee advances | ['\|',              ('disbursement_ids', '!=', False),              ('allocation_line_ids.loan_note_id', '!=', False)] | ['re_loan.group_loan_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_account_approval_loan |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_hr_employee_advance |
| `re_loan.group_loan_user` | R--- | xb_account_approval_loan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_hr_employee_advance.group_employee_advance_user` | User | base.group_user |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_mpr_employee_advance/models/employee_advance.py:117 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/employee_advance.py:29 _get_advance_paid_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_8/models/employee_advance.py:43 _get_advance_paid_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/employee_advance.py:189 _get_all_reconciled_advance_partials | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/employee_advance.py:203 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_8/models/employee_advance.py:10 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_53/models/employee_advance.py:10 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/employee_advance.py:236 js_remove_outstanding_partial | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_workflow_attachment_watermark_2/models/enable_watermark.py:15 _is_enable_watermark_attachment_view | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | just_workflow_engine/models/base.py:340 | Gán thay hàm BM.workflow_button_action = workflow_button_action: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| sudo | Trung bình | xb_hr_employee_advance/models/employee_advance.py:12 _get_default_employee | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_advance/models/employee_advance.py:35 _get_default_journal | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_advance/models/employee_advance.py:159 _check_employee_id | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_employee_advance/models/employee_advance.py:242 action_open_attachments | Tham chiếu cứng: xb_hr_employee_advance.ir_attachment_view_search_inherit_employee_advance, xb_hr_employee_advance.ir_attachment_employee_advance_list_view |
| env_ref | Trung bình | xb_hr_expense_employee_advance_request/models/employee_advance.py:39 action_view_reimbursements | Tham chiếu cứng: hr_expense.view_hr_expense_sheet_form |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/employee_advance.py:55 _onchange_employee_id | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_expense_employee_advance_request/models/employee_advance.py:92 action_view_payments | Tham chiếu cứng: account.view_account_payment_form |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/employee_advance.py:247 _check_payment_deadline | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/employee_advance.py:259 _check_unique_name_cross_models | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense_payment_widget/models/employee_advance.py:137 _compute_payments_widget_reconciled_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_2/models/employee_advance.py:127 _compute_payments_widget_reconciled_info | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _get_allowed_amount_to_allocate | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2, xb_account_approval_loan); chỉ bản cuối và các tầng nó g |
| stacked_overrides | Trung bình | _compute_payments_widget_to_reconcile_info | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2, hotfix_approval_payment_widget_5, hotfix_approval_payment_widget_3); chỉ bản cuối và các tầng nó |
| stacked_overrides | Trung bình | js_assign_outstanding_line | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2, hotfix_approval_payment_widget_8, hotfix_xb_approval_53); chỉ bản cuối và các tầng nó gọi super  |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance.py:101 | Trường to_reconcile_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/employee_advance.py:14 | Trường is_editable không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/employee_advance.py:16 | Trường payment_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/employee_advance.py:24 | Trường expense_advance_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/employee_advance.py:26 | Trường reimbursement_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_payment_widget/models/employee_advance.py:16 | Trường has_outstanding không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_approval_loan/models/employee_advance.py:8 | Trường disbursement_ids không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### update_analytic_distribution

- Điểm vào: update_analytic_distribution (hàm update_analytic_distribution)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_advance (models/employee_advance.py:112), Tùy chỉnh Xboss, không gọi super
  2. xb_mpr_employee_advance (models/employee_advance.py:117), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_reimbursements

- Điểm vào: action_view_reimbursements (hàm action_view_reimbursements)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/employee_advance.py:39), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_project_analytics

- Điểm vào: action_view_project_analytics (hàm action_view_project_analytics)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/employee_advance.py:285), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_payments

- Điểm vào: action_view_payments (hàm action_view_payments)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/employee_advance.py:92), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_loan_disbursements

- Điểm vào: action_view_loan_disbursements (hàm action_view_loan_disbursements)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_approval_loan (models/employee_advance.py:25), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_material_purchase_requisition

- Điểm vào: action_open_material_purchase_requisition (hàm action_open_material_purchase_requisition)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_mpr_employee_advance (models/employee_advance.py:46), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_job_cost_sheet

- Điểm vào: action_open_job_cost_sheet (hàm action_open_job_cost_sheet)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_mpr_employee_advance (models/employee_advance.py:32), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_job_cost_lines

- Điểm vào: action_open_job_cost_lines (hàm action_open_job_cost_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_mpr_employee_advance (models/employee_advance.py:39), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
