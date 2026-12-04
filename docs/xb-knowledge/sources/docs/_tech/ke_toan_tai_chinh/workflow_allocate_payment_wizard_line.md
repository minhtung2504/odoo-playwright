# Hồ sơ kỹ thuật: `workflow.allocate.payment.wizard.line`

Mô tả: Workflow Allocated Payment Line  
Loại: transient  
Thuộc tính: _description=Workflow Allocated Payment Line

## Số liệu

- Trường: 15 (Xboss 15, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 15, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | define | wizard/workflow_allocate_payment_wizard.py:141 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | wizard/workflow_allocate_payment_wizard.py:63 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Allocate Payments Wizard | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | workflow.allocate.payment.wizard | xb_hr_expense_employee_advance_request:145 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `wizard_id.company_id` | res.company | xb_hr_expense_employee_advance_request:146 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `wizard_id.currency_id` | res.currency | xb_hr_expense_employee_advance_request:147 | - |
| Allocated Payment | `allocation_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_employee_advance_request:148 | - |
| Payment Date | `payment_date` | Date | Tùy chỉnh Xboss | False | - | lambda self: fields.Date.today() | - | - | xb_hr_expense_employee_advance_request:149 | - |
| Payment Amount | `amount` | Monetary | Tùy chỉnh Xboss | False | - | - | - | - | xb_hr_expense_employee_advance_request:150 | - |
| Partners | `partner_ids` | Many2many | Tùy chỉnh Xboss | False | - | - | - | res.partner | xb_hr_expense_employee_advance_request:151 | - |
| Payment Method | `journal_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | account.journal | xb_hr_expense_employee_advance_request:152 | - |
| Memo | `communication` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:153 | - |
| Internal Notes | `comment` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:154 | - |
| Vendor | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_expense_employee_advance_request:155 | - |
| Payment Amount (Foreign Currency) | `amount_currency` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:157 | - |
| Foreign Currency | `journal_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `journal_id.currency_id` | res.currency | xb_hr_expense_employee_advance_request:158 | - |
| - | `is_loan_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | related `journal_id.is_loan_journal` | - | xb_account_approval_loan:66 | - |
| Promissory Note | `loan_note_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | re.loan.note | xb_account_approval_loan:69 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | wizard_id.company_id | - |
| `currency_id` | related | wizard_id.currency_id | - |
| `is_loan_journal` | related | journal_id.is_loan_journal | - |
| `journal_currency_id` | related | journal_id.currency_id | - |
| `loan_note_id` | onchange | ['journal_id'] | xb_account_approval_loan _onchange_journal_id_loan_note |
| `payment_date` | field_default | lambda self: fields.Date.today() | xb_hr_expense_employee_advance_request |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_journal_id_loan_note` | journal_id | loan_note_id | xb_account_approval_loan/wizard/workflow_allocate_payment_wizard.py:83 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_onchange_journal_id_loan_note`
Decorator: `api.onchange('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | wizard/workflow_allocate_payment_wizard.py:83 | Không | - | loan_note_id | - | - | - | - | - |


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

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:145 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:146 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:147 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:148 | Trường allocation_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:149 | Trường payment_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:150 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:151 | Trường partner_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:152 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:153 | Trường communication không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:154 | Trường comment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:155 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:157 | Trường amount_currency không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_allocate_payment_wizard.py:158 | Trường journal_currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_approval_loan/wizard/workflow_allocate_payment_wizard.py:66 | Trường is_loan_journal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_approval_loan/wizard/workflow_allocate_payment_wizard.py:69 | Trường loan_note_id không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier
