# Hồ sơ kỹ thuật: `account.payment.allocation.line`

Mô tả: Account Payment Allocation Line  
Loại: model  
Thuộc tính: _description=Account Payment Allocation Line

## Số liệu

- Trường: 27 (Xboss 27, chuẩn bị sửa 0)
- Hàm: 30 (ghi đè hàm chuẩn 0, ghi đè không gọi super 5)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 5, 'Trung bình': 5, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | define | models/account_payment_allocation_line.py:6 |
| hotfix_approval_apr_receivable | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:5 |
| hotfix_xb_approval_31 | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:4 |
| hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:4 |
| xb_hr_expense_payment_widget | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:7 |
| xb_purchase_requisition_request | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:5 |
| hotfix_approval_payment_widget_10 | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:7 |
| hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:5 |
| hotfix_xb_approval_60 | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:7 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:6 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:6 |
| hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:5 |
| hotfix_xb_approval_63 | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:6 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/account_payment_allocation_line.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Expense Report | `sheet_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.expense.sheet | xb_hr_expense_employee_advance_request:10 | - |
| Employee Advance | `advance_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.advance | xb_hr_expense_employee_advance_request:11 | - |
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_hr_expense_employee_advance_request:13 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_hr_expense_employee_advance_request:14 | - |
| Vendor | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_expense_employee_advance_request:16 | - |
| Payment Method | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_hr_expense_employee_advance_request:17 | - |
| Scheduled Payment Date | `payment_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:18 | - |
| Payment Amount | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:19 | - |
| Memo | `communication` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:20 | - |
| Internal Notes | `comment` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:21 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_hr_expense_employee_advance_request:23 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_hr_expense_employee_advance_request:24 | - |
| Payment State | `payment_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_state` | `draft` = Draft; `partial` = Partial; `posted` = Posted; `cancel` = Cancel | xb_hr_expense_employee_advance_request:26 | xb_account_approval_loan |
| Actual Payment Date | `actual_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_date` | - | xb_hr_expense_employee_advance_request:32 | - |
| Is Ready Payment | `is_ready` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_ready` (lưu) | - | xb_hr_expense_employee_advance_request:34 | - |
| Remaining Amount | `residual_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_residual_amount` (lưu) | - | xb_hr_expense_employee_advance_request:35 | - |
| Is Create Payment | `is_create_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_create_payment` | - | xb_hr_expense_employee_advance_request:36 | hotfix_xb_approval_60 |
| Move Line | `move_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_hr_expense_payment_widget:10 | - |
| To Reconcile | `to_reconcile` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_reconcile` | - | xb_hr_expense_payment_widget:11 | - |
| Is Existed Payment | `is_existed_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_payment_widget:12 | - |
| Promissory Note | `loan_note_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | re.loan.note | xb_account_approval_loan:9 | - |
| Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | re.loan.note.disbursement | xb_account_approval_loan:15 | - |
| Disbursement date | `disbursement_date` | Date | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.date` | - | xb_account_approval_loan:21 | - |
| Created Document Type | `created_document_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_created_document` | `payment` = Outgoing Payment; `disbursement` = Disbursement | xb_account_approval_loan:25 | - |
| Created Document | `created_document_label` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_created_document` | - | xb_account_approval_loan:35 | - |
| Can Create Disbursement | `is_create_disbursement` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_create_disbursement` | - | xb_account_approval_loan:40 | - |
| Has Unlinked Disbursement | `has_unlinked_disbursement` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_unlinked_disbursement` | - | xb_account_approval_loan:45 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `actual_date` | compute | ['payment_ids.state', 'payment_ids.date', 'payment_ids.state', 'payment_ids.date'] | xb_hr_expense_payment_widget |
| `created_document_label` | compute | ['loan_note_id', 'disbursement_id', 'disbursement_id.state', 'payment_ids', 'payment_ids.state', 'payment_id', 'payment_id.state'] | xb_account_approval_loan |
| `created_document_type` | compute | ['loan_note_id', 'disbursement_id', 'disbursement_id.state', 'payment_ids', 'payment_ids.state', 'payment_id', 'payment_id.state'] | xb_account_approval_loan |
| `disbursement_date` | related | disbursement_id.date | - |
| `has_unlinked_disbursement` | compute | ['loan_note_id'] | xb_account_approval_loan |
| `is_create_disbursement` | compute | - | xb_account_approval_loan |
| `is_create_payment` | compute | - | xb_account_approval_loan |
| `is_ready` | compute | ['sheet_id', 'advance_id', 'sheet_id.is_ready_payment', 'advance_id.is_ready_payment'] | xb_hr_expense_employee_advance_request |
| `payment_state` | compute | ['payment_ids', 'payment_ids.state', 'payment_id', 'residual_amount', 'disbursement_id', 'disbursement_id.state', 'move_line_id', 'move_line_id.parent_state', 'is_existed_payment'] | xb_account_approval_loan |
| `residual_amount` | compute | ['amount', 'payment_ids.amount', 'payment_ids.state', 'amount', 'payment_ids.amount', 'payment_ids.state', 'move_line_id', 'amount', 'payment_ids.amount', 'payment_ids.state'] | hotfix_approval_payment_widget_2 |
| `to_reconcile` | compute | - | hotfix_approval_payment_widget_2 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `payment_state` | `_compute_payment_state` | Không | payment_ids, payment_ids.state, payment_id, residual_amount, disbursement_id, disbursement_id.state, move_line_id, move_line_id.parent_state, is_existed_payment | xb_account_approval_loan/models/account_payment_allocation_line.py:81 |
| `actual_date` | `_compute_actual_date` | Không | payment_ids.state, payment_ids.date, payment_ids.state, payment_ids.date | xb_hr_expense_payment_widget/models/account_payment_allocation_line.py:28 |
| `is_ready` | `_compute_is_ready` | Có | sheet_id, advance_id, sheet_id.is_ready_payment, advance_id.is_ready_payment | xb_hr_expense_employee_advance_request/models/account_payment_allocation_line.py:90 |
| `residual_amount` | `_compute_residual_amount` | Có | amount, payment_ids.amount, payment_ids.state, amount, payment_ids.amount, payment_ids.state, move_line_id, amount, payment_ids.amount, payment_ids.state | hotfix_approval_payment_widget_2/models/account_payment_allocation_line.py:27 |
| `is_create_payment` | `_compute_is_create_payment` | Không | - | xb_account_approval_loan/models/account_payment_allocation_line.py:98 |
| `to_reconcile` | `_compute_to_reconcile` | Không | - | hotfix_approval_payment_widget_2/models/account_payment_allocation_line.py:20 |
| `created_document_type` | `_compute_created_document` | Không | loan_note_id, disbursement_id, disbursement_id.state, payment_ids, payment_ids.state, payment_id, payment_id.state | xb_account_approval_loan/models/account_payment_allocation_line.py:59 |
| `created_document_label` | `_compute_created_document` | Không | loan_note_id, disbursement_id, disbursement_id.state, payment_ids, payment_ids.state, payment_id, payment_id.state | xb_account_approval_loan/models/account_payment_allocation_line.py:59 |
| `is_create_disbursement` | `_compute_is_create_disbursement` | Không | - | xb_account_approval_loan/models/account_payment_allocation_line.py:105 |
| `has_unlinked_disbursement` | `_compute_has_unlinked_disbursement` | Không | loan_note_id | xb_account_approval_loan/models/account_payment_allocation_line.py:138 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Payment | `create_payment` | object | not is_create_payment | - | - | xb_hr_expense_employee_advance_request |
| Create Disbursement | `action_create_disbursement` | object | not is_create_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |
| Add Disbursement | `action_add_disbursement` | object | not is_create_disbursement or not has_unlinked_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_allocate_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:174 | Không | - | payment_id, active_ids, comment, expense_sheet_id, partner_type, payment_ids, payment_reference | tạo ?; tạo register.payment.wizard; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment.counterpart; tạo account.payment.counte | - | - | - | gọi _create_payment,_get_expense_line_ids,amount_to_payment,get_resource_id |
| 2 | hotfix_approval_apr_receivable | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:8 | Có | 3/0 | payment_id, expense_sheet_id, partner_type, payment_ids | tạo account.payment; tạo account.payment.counterpart; tạo account.payment.counterpart | - | - | - | gọi _get_expense_line_ids,amount_to_payment,get_resource_id |
| 3 | hotfix_xb_approval_31 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:8 | Không | - | payment_id, active_ids, comment, expense_sheet_id, partner_type, payment_ids, payment_reference | tạo ?; tạo register.payment.wizard; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment; tạo account.payment.counterpart; tạo account.payment.counte | - | - | - | **ghi đè không super**; gọi _create_payment,_get_expense_line_ids,amount_to_payment,get_resource_id |
| 4 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:8 | Có | 3/0 | payment_id, comment, expense_sheet_id, payment_ids, payment_reference | tạo purchase.requisition.payment.wizard | - | - | - | gọi amount_to_payment,get_resource_id |
| 5 | cc1_approval | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:16 | Có | 3/0 | payment_id, expense_sheet_id, partner_type, payment_ids | tạo account.payment; tạo account.payment; tạo account.payment.counterpart; tạo account.payment.counterpart; tạo account.payment.counterpart; tạo account.payment.counterpart; tạo account.payment.counte | - | - | - | gọi _get_new_expense_line_ids,amount_to_payment,get_resource_id |

### `_compute_is_create_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:42 | Không | - | is_create_payment | - | - | - | - | gọi _get_to_create_payment |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:14 | Có | 0/1 | is_create_payment | - | - | - | - | - |
| 3 | hotfix_xb_approval_60 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:18 | Không | - | is_create_payment | - | - | - | - | gọi _get_to_create_payment |
| 4 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:98 | Có | 0/1 | is_create_payment | - | - | - | - | - |

### `_compute_payment_state`
Decorator: `api.depends('payment_ids', 'payment_ids.state', 'payment_id', 'residual_amount', 'disbursement_id', 'disbursement_id.state', 'move_line_id', 'move_line_id.parent_state', 'is_existed_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:64 | Không | - | payment_state | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:33 | Có | 0/1 | payment_state | - | - | - | - | - |
| 3 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:81 | Có | 0/1 | payment_state | - | - | 1 | - | - |

### `_compute_residual_amount`
Decorator: `api.depends('amount', 'payment_ids.amount', 'payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:82 | Không | - | residual_amount | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:22 | Có | 0/1 | residual_amount | - | - | - | - | - |
| 3 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:27 | Không | - | residual_amount | - | - | - | - | - |

### `_get_to_create_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:38 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:14 | Có | 1/2 | - | - | - | - | - | - |
| 3 | hotfix_xb_approval_60 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:12 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:64 | Không | - | - | - | - | - | Please check that the accounts payable is not matched !; Please manual reconcile the payment %s !; Please check that the accounts payable is not matched ! | gọi get_resource_id,get_src_journal_items |
| 2 | hotfix_approval_payment_widget_10 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:11 | Không | - | - | - | - | - | Please check that the accounts payable is not matched !; Please manual reconcile the payment %s !; Please check that the accounts payable is not matched ! | **ghi đè không super**; gọi get_resource_id,get_src_journal_items |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:10 | Có | 1/2 | - | - | - | - | Please check that the accounts payable is not matched ! | gọi get_resource_id,get_src_journal_items |

### `create_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:111 | Không | - | beneficiary_bank_id, beneficiary_id, ref | - | - | - | - | gọi _allocate_payments,_get_to_create_payment,get_resource_id |
| 2 | hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:7 | Có | 0/2 | beneficiary_bank_id, beneficiary_id | - | - | - | - | gọi get_resource_id |
| 3 | hotfix_xb_approval_63 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:10 | Không | - | beneficiary_bank_id, beneficiary_id, ref | - | - | - | - | **ghi đè không super**; gọi _allocate_payments,get_resource_id |

### `_compute_actual_date`
Decorator: `api.depends('payment_ids.state', 'payment_ids.date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:99 | Không | - | actual_date | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:28 | Có | 0/1 | actual_date | - | - | - | - | - |

### `_compute_to_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:46 | Không | - | to_reconcile | - | - | - | - | gọi get_src_journal_items |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:20 | Có | 1/1 | to_reconcile | - | - | - | - | - |

### `action_remove_existed_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:89 | Không | - | - | - | - | - | - | gọi get_resource_id |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi get_resource_id |

### `amount_to_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:140 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:152 | Có | 2/0 | - | - | - | - | - | - |

### `_check_can_attach_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:180 | Không | - | - | - | - | - | A disbursement has already been created for this allocation line: %s; Select a Promissory Note on the allocation line before adding a disbursement. | - |

### `_compute_created_document`
Decorator: `api.depends('loan_note_id', 'disbursement_id', 'disbursement_id.state', 'payment_ids', 'payment_ids.state', 'payment_id', 'payment_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:59 | Không | - | created_document_label, created_document_type | - | - | 1 | - | - |

### `_compute_has_unlinked_disbursement`
Decorator: `api.depends('loan_note_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:138 | Không | - | has_unlinked_disbursement | - | - | - | - | - |

### `_compute_is_create_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:105 | Không | - | is_create_disbursement | - | - | 1 | - | - |

### `_compute_is_ready`
Decorator: `api.depends('sheet_id', 'advance_id', 'sheet_id.is_ready_payment', 'advance_id.is_ready_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:90 | Không | - | is_ready | - | - | - | - | gọi get_resource_id |

### `_create_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:151 | Không | - | amount, partner_id, partner_type | - | - | - | - | gọi amount_to_payment,get_resource_id |

### `_get_disbursement_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:268 | Không | - | - | - | - | - | - | gọi get_resource_id |

### `_get_expense_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:143 | Không | - | - | - | - | - | - | gọi get_resource_id |

### `_get_new_expense_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:9 | Không | - | - | - | - | - | - | - |

### `_get_project_from_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:167 | Không | - | - | - | - | - | - | gọi _get_request_project_analytics |

### `_get_reconcile_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:192 | Không | - | - | - | - | - | - | gọi _get_expense_line_ids |

### `_get_request_project_analytics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:159 | Không | - | - | - | - | - | - | gọi get_resource_id |

### `_link_existing_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:278 | Không | - | disbursement_id | - | - | - | A disbursement has already been created for this allocation line: %s; Disbursement %s does not belong to the promissory note on this allocation line.; Disbursement %s does not have the same payee as t | gọi _get_disbursement_partner |

### `action_add_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:253 | Không | - | - | - | - | - | - | mở link.loan.disbursement.wizard; gọi _check_can_attach_disbursement |

### `action_create_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:220 | Không | - | - | - | - | - | No payment request linked to this allocation line. | mở re.loan.note.disbursement; gọi _check_can_attach_disbursement,_get_project_from_request,get_resource_id |

### `action_open_created_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:317 | Không | - | res_id, views | - | - | - | No document has been created for this allocation line yet. | - |

### `action_open_mapping_payment_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:8 | Không | - | - | - | - | - | You are not allowed to map allocation payments. | mở approval.support.mapping.payment.wizard |

### `get_resource_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:104 | Không | - | - | - | - | - | - | - |

### `get_src_journal_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/account_payment_allocation_line.py:38 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

không có

## Menu

không có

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_hr_expense_employee_advance_request |
| `re_loan.group_loan_user` | R--- | xb_account_approval_loan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_approval_60/models/account_payment_allocation_line.py:12 _get_to_create_payment | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_63/models/account_payment_allocation_line.py:10 create_payment | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_31/models/account_payment_allocation_line.py:8 _allocate_payments | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_10/models/account_payment_allocation_line.py:11 action_reconcile | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/account_payment_allocation_line.py:8 action_remove_existed_payment | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_account_approval_loan/models/account_payment_allocation_line.py:81 _compute_payment_state | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_approval_loan/models/account_payment_allocation_line.py:59 _compute_created_document | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_approval_loan/models/account_payment_allocation_line.py:105 _compute_is_create_disbursement | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _compute_is_create_payment | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_approval_payment_widget_2, hotfix_xb_approval_60, xb_account_approval_loan); chỉ bản cuối và các tầng nó gọi supe |
| stacked_overrides | Trung bình | _allocate_payments | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_approval_apr_receivable, hotfix_xb_approval_31, xb_purchase_requisition_request, cc1_approval); chỉ bản cuối và c |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/account_payment_allocation_line.py:111 create_payment | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | hotfix_xb_approval_63/models/account_payment_allocation_line.py:10 create_payment | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_payment_allocation_line.py:34 | Trường is_ready không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Create Payment

- Điểm vào: Create Payment (hàm create_payment)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/account_payment_allocation_line.py:111), Tùy chỉnh Xboss, không gọi super
  2. hotfix_payment_alternative_beneficiary (models/account_payment_allocation_line.py:7), Tùy chỉnh Xboss, gọi super
  3. hotfix_xb_approval_63 (models/account_payment_allocation_line.py:10), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Hàm phụ được gọi: _allocate_payments; _get_to_create_payment; get_resource_id
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Disbursement

- Điểm vào: Create Disbursement (hàm action_create_disbursement)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_approval_loan (models/account_payment_allocation_line.py:220), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: No payment request linked to this allocation line.
- Hàm phụ được gọi: _check_can_attach_disbursement; _get_project_from_request; get_resource_id
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Add Disbursement

- Điểm vào: Add Disbursement (hàm action_add_disbursement)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_approval_loan (models/account_payment_allocation_line.py:253), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _check_can_attach_disbursement
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
