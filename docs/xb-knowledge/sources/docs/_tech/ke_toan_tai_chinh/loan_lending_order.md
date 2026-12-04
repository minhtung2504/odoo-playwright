# Hồ sơ kỹ thuật: `loan.lending.order`

Mô tả: Lending Loan Contract  
Loại: model  
Kế thừa: `abstract.loan.order`  
Thuộc tính: _description=Lending Loan Contract

## Số liệu

- Trường: 16 (Xboss 16, chuẩn bị sửa 0)
- Hàm: 20 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_lending_order.py:8 |
| xb_loan_history | Tùy chỉnh Xboss | extend | models/loan_lending_order.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursement Plan lines | `disbursement_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.disbursement | xb_loan_management:17 | - |
| Principal Refunds | `refund_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.refund.line | xb_loan_management:21 | - |
| Disbursements Count | `refund_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_refund_lines_count` | - | xb_loan_management:24 | - |
| Interests | `interest_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.interest.line | xb_loan_management:25 | - |
| Interests Count | `interest_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_interest_lines_count` | - | xb_loan_management:28 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_loan_management:30 | - |
| Disbursements & Payments Matches | `disbursement_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.disbursement.payment.match | xb_loan_management:35 | - |
| Refunds & Payments Matches | `refund_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.refund.payment.match | xb_loan_management:38 | - |
| Payments | `payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_loan_management:41 | - |
| Payments Count | `payments_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_count` | - | xb_loan_management:44 | - |
| - | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:47 | - |
| - | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.lending_account_id | - | - | xb_loan_management:48 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.loan_lending_journal_id | - | - | xb_loan_management:51 | - |
| - | `tax_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_tax_ids` (lưu) | - | xb_loan_management:56 | - |
| - | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:60 | - |
| History | `history_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.order.history | xb_loan_history:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | field_default | lambda self: self.env.company.lending_account_id | xb_loan_management |
| `interest_lines_count` | compute | ['interest_line_ids'] | xb_loan_management |
| `journal_id` | field_default | lambda self: self.env.company.loan_lending_journal_id | xb_loan_management |
| `name` | create_override | - | xb_loan_management |
| `payments_count` | compute | ['payment_ids'] | xb_loan_management |
| `refund_lines_count` | compute | ['refund_line_ids'] | xb_loan_management |
| `tax_ids` | compute | ['product_id', 'company_id'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `refund_lines_count` | `_compute_refund_lines_count` | Không | refund_line_ids | xb_loan_management/models/loan_lending_order.py:132 |
| `interest_lines_count` | `_compute_interest_lines_count` | Không | interest_line_ids | xb_loan_management/models/loan_lending_order.py:127 |
| `payments_count` | `_compute_payments_count` | Không | payment_ids | xb_loan_management/models/loan_lending_order.py:137 |
| `tax_ids` | `_compute_tax_ids` | Có | product_id, company_id | xb_loan_management/models/loan_lending_order.py:75 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_loan_amount` | loan_amount, disbursement_line_ids | You must not have the loan amount of the contract less than the total disbursement amount(%s). | xb_loan_management/models/loan_lending_order.py:66 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_loan_amount`
Decorator: `api.constrains('loan_amount', 'disbursement_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:66 | Không | - | - | - | - | - | You must not have the loan amount of the contract less than the total disbursement amount(%s). | - |

### `_compute_interest_lines_count`
Decorator: `api.depends('interest_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:127 | Không | - | interest_lines_count | - | - | - | - | - |

### `_compute_payments_count`
Decorator: `api.depends('payment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:137 | Không | - | payments_count | - | - | - | - | - |

### `_compute_refund_lines_count`
Decorator: `api.depends('refund_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:132 | Không | - | refund_lines_count | - | - | - | - | - |

### `_compute_tax_ids`
Decorator: `api.depends('product_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:75 | Không | - | tax_ids | - | - | - | - | - |

### `_default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:14 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:120 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:155 | Không | - | - | - | - | - | - | - |

### `_get_interest_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:149 | Không | - | - | - | - | - | - | - |

### `_get_interest_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:152 | Không | - | - | - | - | - | - | - |

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:123 | Không | - | - | - | - | - | - | - |

### `_get_invoicing_wizard_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:158 | Không | - | - | - | - | - | - | - |

### `_get_journal_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:62 | Không | - | - | - | - | - | - | - |

### `_get_product_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:108 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:143 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:146 | Không | - | - | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:112 | Không | - | - | - | - | - | - | - |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:161 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_account_payment_form |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_lending_order.py:102 | Có | 1/0 | name | tạo ? | - | - | - | số CT lend.order |

### `prepare_data_loan_order_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_history | Tùy chỉnh Xboss | models/loan_lending_order.py:9 | Có | 0/3 | disbursement_number, lending_disbursement_id, lending_order_id | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_lending_order_action | Contract of Loan Lending | tree,form | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_lending_order | Contracts | loan_lending_order_main_menu | - | xb_loan_management |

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
| rule_loan_lending_order_multi_comp | Loan Lending Order multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| lend.order | Lending Loan Contract Sequence | LLC | 5 | - | xb_loan_management |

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
| env_ref | Trung bình | xb_loan_management/models/loan_lending_order.py:161 action_view_payments | Tham chiếu cứng: account.view_account_payment_form |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:21 | Trường refund_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:24 | Trường refund_lines_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:25 | Trường interest_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:30 | Trường invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:41 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:44 | Trường payments_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:48 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:51 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:56 | Trường tax_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_lending_order.py:60 | Trường payment_term_id không có trên view nào đã quét |
