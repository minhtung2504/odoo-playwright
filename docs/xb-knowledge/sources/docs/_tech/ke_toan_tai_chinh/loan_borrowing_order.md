# Hồ sơ kỹ thuật: `loan.borrowing.order`

Mô tả: Borrowing Loan Contract  
Loại: model  
Kế thừa: `abstract.loan.order`  
Thuộc tính: _description=Borrowing Loan Contract

## Số liệu

- Trường: 17 (Xboss 17, chuẩn bị sửa 0)
- Hàm: 20 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_borrowing_order.py:6 |
| xb_loan_history | Tùy chỉnh Xboss | extend | models/loan_borrowing_order.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursements | `disbursement_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.disbursement | xb_loan_management:15 | - |
| Principal Refunds | `refund_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.refund.line | xb_loan_management:19 | - |
| - | `refund_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_refund_lines_count` | - | xb_loan_management:22 | - |
| Interests | `interest_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.interest.line | xb_loan_management:23 | - |
| Interests Count | `interest_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_interest_lines_count` | - | xb_loan_management:26 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_loan_management:28 | - |
| Disbursements & Payments Matches | `disbursement_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.disbursement.payment.match | xb_loan_management:33 | - |
| Refunds & Payments Matches | `refund_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.refund.payment.match | xb_loan_management:36 | - |
| Payments | `payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_loan_management:39 | - |
| Payments Count | `payments_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_count` | - | xb_loan_management:42 | - |
| - | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:47 | - |
| - | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.borrowing_account_id | - | - | xb_loan_management:48 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.loan_borrowing_journal_id | - | - | xb_loan_management:52 | - |
| - | `tax_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_tax_ids` (lưu) | - | xb_loan_management:58 | - |
| Billing Status | `invoice_state` | Selection | Tùy chỉnh Xboss | - | - | - | - | `nothing_to_invoice` = Nothing To Bill; `to_invoice` = To Bill; `fully_invoiced` = Fully Billed | xb_loan_management:62 | - |
| - | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:66 | - |
| History | `history_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.order.history | xb_loan_history:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | field_default | lambda self: self.env.company.borrowing_account_id | xb_loan_management |
| `interest_lines_count` | compute | ['interest_line_ids'] | xb_loan_management |
| `journal_id` | field_default | lambda self: self.env.company.loan_borrowing_journal_id | xb_loan_management |
| `name` | create_override | - | xb_loan_management |
| `payments_count` | compute | ['payment_ids'] | xb_loan_management |
| `refund_lines_count` | compute | ['refund_line_ids'] | xb_loan_management |
| `tax_ids` | compute | ['product_id', 'company_id'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `refund_lines_count` | `_compute_refund_lines_count` | Không | refund_line_ids | xb_loan_management/models/loan_borrowing_order.py:117 |
| `interest_lines_count` | `_compute_interest_lines_count` | Không | interest_line_ids | xb_loan_management/models/loan_borrowing_order.py:112 |
| `payments_count` | `_compute_payments_count` | Không | payment_ids | xb_loan_management/models/loan_borrowing_order.py:122 |
| `tax_ids` | `_compute_tax_ids` | Có | product_id, company_id | xb_loan_management/models/loan_borrowing_order.py:82 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_loan_amount` | loan_amount, disbursement_line_ids | You must not have the loan amount of the contract less than the total disbursement amount(%s). | xb_loan_management/models/loan_borrowing_order.py:72 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_loan_amount`
Decorator: `api.constrains('loan_amount', 'disbursement_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:72 | Không | - | - | - | - | - | You must not have the loan amount of the contract less than the total disbursement amount(%s). | - |

### `_compute_interest_lines_count`
Decorator: `api.depends('interest_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:112 | Không | - | interest_lines_count | - | - | - | - | - |

### `_compute_payments_count`
Decorator: `api.depends('payment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:122 | Không | - | payments_count | - | - | - | - | - |

### `_compute_refund_lines_count`
Decorator: `api.depends('refund_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:117 | Không | - | refund_lines_count | - | - | - | - | - |

### `_compute_tax_ids`
Decorator: `api.depends('product_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:82 | Không | - | tax_ids | - | - | - | - | - |

### `_default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:12 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:105 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:144 | Không | - | - | - | - | - | - | - |

### `_get_interest_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:138 | Không | - | - | - | - | - | - | - |

### `_get_interest_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:141 | Không | - | - | - | - | - | - | - |

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:108 | Không | - | - | - | - | - | - | - |

### `_get_invoicing_wizard_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:147 | Không | - | - | - | - | - | - | - |

### `_get_journal_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:68 | Không | - | - | - | - | - | - | - |

### `_get_product_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:128 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:132 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:135 | Không | - | - | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:97 | Không | - | - | - | - | - | - | - |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:150 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_account_payment_form |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrowing_order.py:91 | Có | 1/0 | name | tạo ? | - | - | - | số CT borrow.order |

### `prepare_data_loan_order_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_history | Tùy chỉnh Xboss | models/loan_borrowing_order.py:9 | Có | 0/3 | borrowing_disbursement_id, borrowing_order_id, disbursement_number | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_borrowing_order_action | Loan Borrowing Contracts | tree,form | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_borrowing_order | Contracts | loan_borrowing_order_main_menu | - | xb_loan_management |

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
| rule_loan_borrowing_order_multi_comp | Loan Borrowing Order multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| borrow.order | Borrowing Loan Contract Sequence | BLC | 5 | - | xb_loan_management |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_user` | R--- | xb_loan_management |
| `xb_loan_management.group_loan_management_user` | RWCD | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_loan_management.group_loan_management_user` | User | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_loan_management/models/loan_borrowing_order.py:150 action_view_payments | Tham chiếu cứng: account.view_account_payment_form |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:19 | Trường refund_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:22 | Trường refund_lines_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:23 | Trường interest_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:28 | Trường invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:39 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:42 | Trường payments_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:48 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:52 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:58 | Trường tax_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrowing_order.py:66 | Trường payment_term_id không có trên view nào đã quét |
