# Hồ sơ kỹ thuật: `abstract.loan.order`

Mô tả: Abstract Loan Order  
Loại: abstract  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `analytic.mixin`, `cost.center.mixin`  
Thuộc tính: _description=Abstract Loan Order, _order=date_confirmed desc, date_end desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 45 (Xboss 45, chuẩn bị sửa 0)
- Hàm: 62 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 13 (Xboss 13); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 8, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_order.py:11 |
| xb_bu_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_order.py:3 |
| xb_cc_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_order.py:4 |
| xb_loan_history | Tùy chỉnh Xboss | extend | models/abstract_loan_order.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Fiscal Position | `fiscal_position_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_fiscal_position_id` (lưu) | account.fiscal.position | xb_loan_management:26 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `confirmed` = Confirmed; `done` = Done; `cancelled` = Canceled | xb_loan_management:35 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | True | / | - | - | xb_loan_management:41 | - |
| Loan Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_loan_management:45 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company.currency_id | compute `_compute_currency` (lưu) | res.currency | xb_loan_management:47 | - |
| Loan Amount | `loan_amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:50 | - |
| Confirmation Date | `date_confirmed` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_loan_management:51 | - |
| Contract End | `date_end` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_end` (lưu) | - | xb_loan_management:54 | - |
| Loan Duration | `loan_duration` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_loan_duration` (lưu) | - | xb_loan_management:60 | - |
| Contract No. | `contract_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:65 | - |
| Disbursement Method | `disbursement_method` | Selection | Tùy chỉnh Xboss | True | - | number | - | `number` = By Number; `end` = By End Date; `upon_request` = Upon Request | xb_loan_management:66 | - |
| Start Date | `disbursement_start_date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_disbursement_start_date` (lưu) | - | xb_loan_management:79 | - |
| Disbursements Number | `disbursement_method_number` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_loan_management:84 | - |
| Disbursement Period Months | `disbursement_method_period` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_loan_management:86 | - |
| End Date | `disbursement_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:88 | - |
| Refund Method | `principal_refund_method` | Selection | Tùy chỉnh Xboss | True | - | end_contract | - | `end_contract` = By End of contract; `number` = By Number | xb_loan_management:91 | - |
| Refund Start Date | `principal_refund_start_date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_principal_refund_start_date` (lưu) | - | xb_loan_management:99 | - |
| Refund Numbers | `principal_refund_method_number` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_loan_management:103 | - |
| Refund Period Months | `principal_refund_method_period` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_loan_management:104 | - |
| Interest Rate Type | `interest_rate_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.interest.rate.type | xb_loan_management:105 | - |
| Expired Loan's Interest Rate Type | `expiry_interest_rate_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.interest.rate.type | xb_loan_management:108 | - |
| Interest Product | `product_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self._get_default_product() | compute `_compute_product` (lưu) | product.product | xb_loan_management:111 | - |
| Interest Cycle | `interest_cycle` | Selection | Tùy chỉnh Xboss | True | - | monthly | - | `weekly` = Weekly; `monthly` = Monthly; `quarterly` = Quarterly; `biannually` = Biannually; `annually` = Annually | xb_loan_management:117 | - |
| Period Start Day | `interest_period_start_day` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_loan_management:130 | - |
| Include Disbursement Date | `interest_incl_disburment_date` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:142 | - |
| Include Refund Date | `interest_incl_refund_date` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_loan_management:147 | - |
| Interest Payment Terms | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.term | xb_loan_management:152 | - |
| Due Day | `due_day` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_loan_management:153 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoices` (lưu) | account.move | xb_loan_management:161 | - |
| Invoices Count | `invoices_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoices_count` (lưu) | - | xb_loan_management:162 | - |
| Terms and Conditions | `terms_conditions` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:164 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_loan_management:165 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_loan_management:167 | - |
| Loan Account | `account_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.account | xb_loan_management:168 | - |
| Disbursements Count | `refund_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:169 | - |
| Received | `received_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_received_amount` (lưu) | - | xb_loan_management:170 | - |
| To-Receive | `to_receive_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_receive_amount` (lưu) | - | xb_loan_management:174 | - |
| Refunded | `refunded_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_refunded_amount` (lưu) | - | xb_loan_management:178 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_loan_management:182 | - |
| Taxes | `tax_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.tax | xb_loan_management:185 | - |
| Journal Entries Count | `moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_moves_count` | - | xb_loan_management:189 | - |
| Invoice Status | `invoice_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoice_status` (lưu) | `nothing_to_invoice` = Nothing To Invoice; `to_invoice` = To Invoice; `fully_invoiced` = Fully Invoiced | xb_loan_management:190 | - |
| Number of Payments | `payments_count` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:197 | - |
| Business Unit | `business_unit_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.unit | xb_bu_loan_management:6 | - |
| Cost Center | `cost_center_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | cost.center | xb_cc_loan_management:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_loan_management |
| `currency_id` | field_default | lambda self: self.env.company.currency_id | xb_loan_management |
| `currency_id` | compute | ['journal_id', 'company_id'] | xb_loan_management |
| `date_confirmed` | field_default | fields.Date.today | xb_loan_management |
| `date_end` | compute | ['disbursement_start_date', 'date_confirmed'] | xb_loan_management |
| `disbursement_method` | field_default | number | xb_loan_management |
| `disbursement_method_number` | field_default | 1 | xb_loan_management |
| `disbursement_method_period` | field_default | 1 | xb_loan_management |
| `disbursement_start_date` | compute | ['disbursement_end_date', 'disbursement_method', 'disbursement_method_number', 'disbursement_method_period', 'date_confirmed'] | xb_loan_management |
| `due_day` | field_default | - | xb_loan_management |
| `fiscal_position_id` | compute | ['partner_id', 'company_id'] | xb_loan_management |
| `interest_cycle` | field_default | monthly | xb_loan_management |
| `interest_incl_refund_date` | field_default | True | xb_loan_management |
| `interest_period_start_day` | field_default | 1 | xb_loan_management |
| `invoice_ids` | compute | ['interest_line_ids', 'interest_line_ids.invoice_ids'] | xb_loan_management |
| `invoice_state` | compute | ['state', 'interest_line_ids', 'interest_line_ids.fully_invoiced', 'interest_line_ids.state'] | xb_loan_management |
| `invoices_count` | compute | ['invoice_ids'] | xb_loan_management |
| `loan_duration` | compute | ['date_confirmed', 'date_end'] | xb_loan_management |
| `moves_count` | compute | - | xb_loan_management |
| `name` | field_default | / | xb_loan_management |
| `principal_refund_method` | field_default | end_contract | xb_loan_management |
| `principal_refund_method_number` | field_default | 1 | xb_loan_management |
| `principal_refund_method_period` | field_default | 1 | xb_loan_management |
| `principal_refund_start_date` | compute | ['principal_refund_method', 'principal_refund_method_number', 'principal_refund_method_period', 'date_end'] | xb_loan_management |
| `product_id` | field_default | lambda self: self._get_default_product() | xb_loan_management |
| `product_id` | compute | ['interest_rate_type_id'] | xb_loan_management |
| `received_amount` | compute | ['disbursement_line_ids.paid_amount'] | xb_loan_management |
| `refunded_amount` | compute | ['refund_line_ids.paid_amount'] | xb_loan_management |
| `state` | field_default | draft | xb_loan_management |
| `to_receive_amount` | compute | ['received_amount', 'loan_amount'] | xb_loan_management |
| `user_id` | field_default | lambda self: self.env.user | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `fiscal_position_id` | `_compute_fiscal_position_id` | Có | partner_id, company_id | xb_loan_management/models/abstract_loan_order.py:232 |
| `currency_id` | `_compute_currency` | Có | journal_id, company_id | xb_loan_management/models/abstract_loan_order.py:422 |
| `date_end` | `_compute_date_end` | Có | disbursement_start_date, date_confirmed | xb_loan_management/models/abstract_loan_order.py:456 |
| `loan_duration` | `_compute_loan_duration` | Có | date_confirmed, date_end | xb_loan_management/models/abstract_loan_order.py:226 |
| `disbursement_start_date` | `_compute_disbursement_start_date` | Có | disbursement_end_date, disbursement_method, disbursement_method_number, disbursement_method_period, date_confirmed | xb_loan_management/models/abstract_loan_order.py:438 |
| `principal_refund_start_date` | `_compute_principal_refund_start_date` | Có | principal_refund_method, principal_refund_method_number, principal_refund_method_period, date_end | xb_loan_management/models/abstract_loan_order.py:466 |
| `product_id` | `_compute_product` | Có | interest_rate_type_id | xb_loan_management/models/abstract_loan_order.py:488 |
| `invoice_ids` | `_compute_invoices` | Có | interest_line_ids, interest_line_ids.invoice_ids | xb_loan_management/models/abstract_loan_order.py:406 |
| `invoices_count` | `_compute_invoices_count` | Có | invoice_ids | xb_loan_management/models/abstract_loan_order.py:411 |
| `received_amount` | `_compute_received_amount` | Có | disbursement_line_ids.paid_amount | xb_loan_management/models/abstract_loan_order.py:338 |
| `to_receive_amount` | `_compute_to_receive_amount` | Có | received_amount, loan_amount | xb_loan_management/models/abstract_loan_order.py:343 |
| `refunded_amount` | `_compute_refunded_amount` | Có | refund_line_ids.paid_amount | xb_loan_management/models/abstract_loan_order.py:348 |
| `moves_count` | `_compute_moves_count` | Không | - | xb_loan_management/models/abstract_loan_order.py:295 |
| `invoice_state` | `_compute_invoice_status` | Có | state, interest_line_ids, interest_line_ids.fully_invoiced, interest_line_ids.state | xb_loan_management/models/abstract_loan_order.py:271 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_order_date` | disbursement_start_date, date_confirmed | Disbursement start date: %s cannot be smaller Contract confirm date: %s | xb_loan_management/models/abstract_loan_order.py:257 |
| `_check_principal_refund_start_date` | principal_refund_start_date | The First refund (%s) must not be earlier than the first disbursement (%s) | xb_loan_management/models/abstract_loan_order.py:321 |
| `_check_company_vs_product` | company_id, product_id | The product '%s' seems to not belong to the company %s | xb_loan_management/models/abstract_loan_order.py:329 |
| `_check_interest_cycle` | interest_cycle, interest_period_start_day | Period Start Day must be 1~7 for Weekly term; Period Start Day must be 1~28 for Monthly term; Period Start Day must be 1~89 for Quarterly term; Period Start Day must be 1~180 for Biannually term; Period Start Day must be 1~360 for Annually term | xb_loan_management/models/abstract_loan_order.py:353 |
| `_check_principal_refund_method_vs_principal_refund_method_number` | principal_refund_method, principal_refund_method_number | The Refund Numbers must be greater than zero while the Refund Method is set as 'By Number'. | xb_loan_management/models/abstract_loan_order.py:381 |
| `_check_principal_refund_method_vs_principal_refund_method_number_vs_principal_refund_method_period` | principal_refund_method, principal_refund_method_number, principal_refund_method_period | Period Months for must be greater than 0 (zero) while the Refund Method is set as 'By Number' and the Refund Numbers is greater than 1 (one). | xb_loan_management/models/abstract_loan_order.py:387 |
| `_check_disbursement_method_period_vs_disbursement_method_number` | disbursement_method_period, disbursement_method_number | Disbursement Period Months must be greater than Zero (0) while Disbursements Number is greater than One (1). | xb_loan_management/models/abstract_loan_order.py:394 |
| `_check_disbursement_method_vs_disbursement_method_number` | disbursement_method, disbursement_method_number | When choosing 'By Number' as the Disbursement Method, the Disbursements Number must be greater than Zero | xb_loan_management/models/abstract_loan_order.py:400 |
| `_check_disbursement_start_date_principal_refund_start_date` | disbursement_start_date, principal_refund_start_date | The First refund (%s) must not be earlier than the first disbursement (%s) | xb_loan_management/models/abstract_loan_order.py:480 |
| SQL `loan_amount_positive_check` | CHECK(loan_amount > 0.0) | Loan amount less than or equal to 0 makes no sense. It must be greater than zero! | xb_loan_management/models/abstract_loan_order.py:11 |
| SQL `loan_duration_positive_check` | CHECK(loan_duration > 0.0) | Loan Duration must be greater than zero! | xb_loan_management/models/abstract_loan_order.py:11 |
| SQL `disbursement_method_period_check` | CHECK(disbursement_method_period >= 0.0) | Period Months must be greater than or equal to zero! | xb_loan_management/models/abstract_loan_order.py:11 |
| SQL `interest_period_start_day_positive_check` | CHECK(interest_period_start_day > 0) | The Period Start Day must be greater than zero! | xb_loan_management/models/abstract_loan_order.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_loan_management |
| Compute | `action_compute_data_line` | object | state != 'draft' | base.group_no_one | - | xb_loan_management |
| Set to Draft | `action_draft` | object | state != 'cancelled' | - | - | xb_loan_management |
| Register Disbursement | `action_disbursement_register_wizard` | object | state != 'confirmed' or to_receive_amount <= 0 | - | - | xb_loan_management |
| - | `action_invoice` | object | state != 'confirmed' or invoice_state != 'to_invoice' | - | - | xb_loan_management |
| Mark as Done | `action_done` | object | state != 'confirmed' | - | - | xb_loan_management |
| Cancel | `action_cancel` | object | state != 'confirmed' | - | - | xb_loan_management |
| - | `action_view_refund_lines` | object | refund_lines_count == 0 | - | - | xb_loan_management |
| - | `action_view_interest_lines` | object | - | - | - | xb_loan_management |
| - | `action_view_payments` | object | payments_count == 0 | - | - | xb_loan_management |
| - | `action_view_moves` | object | moves_count == 0 | - | - | xb_loan_management |
| Reconciled entries | `open_reconcile_view` | object | moves_count == 0 | - | - | xb_loan_management |
| - | `action_view_invoice` | object | invoices_count == 0 or state != 'confirmed' | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:516 | Không | - | state | - | - | - | You may not be able to confirm the order '%s' while its status is not Draft | gọi _validate_analytic_distribution |
| 2 | xb_loan_history | Tùy chỉnh Xboss | models/abstract_loan_order.py:41 | Có | 0/2 | - | - | - | - | - | gọi create_object_loan_order_history |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:547 | Không | - | state | - | - | - | You may not be able to cancel the order ' %s' while its status is not Cancelled | - |
| 2 | xb_loan_history | Tùy chỉnh Xboss | models/abstract_loan_order.py:47 | Có | 0/2 | - | - | - | - | - | - |

### `_check_company_vs_product`
Decorator: `api.constrains('company_id', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:329 | Không | - | - | - | - | - | The product '%s' seems to not belong to the company %s | - |

### `_check_disbursement_method_period_vs_disbursement_method_number`
Decorator: `api.constrains('disbursement_method_period', 'disbursement_method_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:394 | Không | - | - | - | - | - | Disbursement Period Months must be greater than Zero (0) while Disbursements Number is greater than One (1). | - |

### `_check_disbursement_method_vs_disbursement_method_number`
Decorator: `api.constrains('disbursement_method', 'disbursement_method_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:400 | Không | - | - | - | - | - | When choosing 'By Number' as the Disbursement Method, the Disbursements Number must be greater than Zero | - |

### `_check_disbursement_start_date_principal_refund_start_date`
Decorator: `api.constrains('disbursement_start_date', 'principal_refund_start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:480 | Không | - | - | - | - | - | The First refund (%s) must not be earlier than the first disbursement (%s) | - |

### `_check_interest_cycle`
Decorator: `api.constrains('interest_cycle', 'interest_period_start_day')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:353 | Không | - | - | - | - | - | Period Start Day must be 1~7 for Weekly term; Period Start Day must be 1~28 for Monthly term; Period Start Day must be 1~89 for Quarterly term; Period Start Day must be 1~180 for Biannually term; Peri | - |

### `_check_order_date`
Decorator: `api.constrains('disbursement_start_date', 'date_confirmed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:257 | Không | - | - | - | - | - | Disbursement start date: %s cannot be smaller Contract confirm date: %s | - |

### `_check_principal_refund_method_vs_principal_refund_method_number`
Decorator: `api.constrains('principal_refund_method', 'principal_refund_method_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:381 | Không | - | - | - | - | - | The Refund Numbers must be greater than zero while the Refund Method is set as 'By Number'. | - |

### `_check_principal_refund_method_vs_principal_refund_method_number_vs_principal_refund_method_period`
Decorator: `api.constrains('principal_refund_method', 'principal_refund_method_number', 'principal_refund_method_period')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:387 | Không | - | - | - | - | - | Period Months for must be greater than 0 (zero) while the Refund Method is set as 'By Number' and the Refund Numbers is greater than 1 (one). | - |

### `_check_principal_refund_start_date`
Decorator: `api.constrains('principal_refund_start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:321 | Không | - | - | - | - | - | The First refund (%s) must not be earlier than the first disbursement (%s) | gọi _get_first_disbursement_date |

### `_compute_analytic_distribution`
Decorator: `api.depends('product_id', 'account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:246 | Không | - | - | - | - | - | - | gọi _get_product_account |

### `_compute_currency`
Decorator: `api.depends('journal_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:422 | Không | - | currency_id | - | - | - | - | - |

### `_compute_date_end`
Decorator: `api.depends('disbursement_start_date', 'date_confirmed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:456 | Không | - | date_end | - | - | - | - | - |

### `_compute_disbursement_start_date`
Decorator: `api.depends('disbursement_end_date', 'disbursement_method', 'disbursement_method_number', 'disbursement_method_period', 'date_confirmed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:438 | Không | - | disbursement_start_date | - | - | - | - | - |

### `_compute_fiscal_position_id`
Decorator: `api.depends('partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:232 | Không | - | fiscal_position_id | - | - | - | - | - |

### `_compute_invoice_status`
Decorator: `api.depends('state', 'interest_line_ids', 'interest_line_ids.fully_invoiced', 'interest_line_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:271 | Không | - | invoice_state | - | - | - | - | - |

### `_compute_invoices`
Decorator: `api.depends('interest_line_ids', 'interest_line_ids.invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:406 | Không | - | invoice_ids | - | - | - | - | - |

### `_compute_invoices_count`
Decorator: `api.depends('invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:411 | Không | - | invoices_count | - | - | - | - | - |

### `_compute_loan_duration`
Decorator: `api.depends('date_confirmed', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:226 | Không | - | loan_duration | - | - | - | - | - |

### `_compute_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:295 | Không | - | moves_count | - | - | - | - | gọi _get_move_ids |

### `_compute_principal_refund_start_date`
Decorator: `api.depends('principal_refund_method', 'principal_refund_method_number', 'principal_refund_method_period', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:466 | Không | - | principal_refund_start_date | - | - | - | - | gọi _get_first_disbursement_date |

### `_compute_product`
Decorator: `api.depends('interest_rate_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:488 | Không | - | product_id | - | - | - | - | - |

### `_compute_received_amount`
Decorator: `api.depends('disbursement_line_ids.paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:338 | Không | - | received_amount | - | - | - | - | - |

### `_compute_refunded_amount`
Decorator: `api.depends('refund_line_ids.paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:348 | Không | - | refunded_amount | - | - | - | - | - |

### `_compute_to_receive_amount`
Decorator: `api.depends('received_amount', 'loan_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:343 | Không | - | to_receive_amount | - | - | - | - | - |

### `_default_currency_id`
Decorator: `api.returns('self')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:23 | Không | - | - | - | - | - | - | gọi _default_journal |

### `_default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:19 | Không | - | - | - | - | - | - | - |

### `_get_default_analytic_tags`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:263 | Không | - | - | - | - | - | - | - |

### `_get_default_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:334 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:564 | Không | - | - | - | - | - | The method `_get_disbursement_model` has not been implemented for the model '%s' yet | - |

### `_get_disbursement_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:690 | Không | - | - | - | - | - | The method `_get_disbursement_payment_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_first_disbursement_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:415 | Không | - | - | - | - | - | - | - |

### `_get_interest_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:672 | Không | - | - | - | - | - | The method `_get_interest_line_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_interest_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:675 | Không | - | - | - | - | - | The method `_get_interest_line_form_view_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:639 | Không | - | - | - | - | - | The method `_get_invoice_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_move_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:292 | Không | - | - | - | - | - | - | - |

### `_get_product_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:219 | Không | - | - | - | - | - | The method `_get_product_account()` has not been implemented for the model %s | - |

### `_get_product_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:214 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:654 | Không | - | - | - | - | - | The method `_get_refund_line_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_refund_line_form_view_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:657 | Không | - | - | - | - | - | The method `_get_refund_line_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_rrule_freq`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:614 | Không | - | - | - | - | - | Interest Payment Recurrent '%s' is not supported. | - |

### `_prepare_disbursement_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:567 | Không | - | - | - | - | - | - | - |

### `_prepare_refund_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:599 | Không | - | amount | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:492 | Không | - | - | - | - | - | The method `_validate_analytic_distribution()` must be implemented for the model %s | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:554 | Không | - | state | - | - | - | You may not be able to cancel the contract '%s' while there has been a disbursement made to it. | - |

### `action_compute_data_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:495 | Không | - | - | - | - | - | - | gọi action_generate_disbursements |

### `action_disbursement_register_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:693 | Không | - | default_disbursement_ids | - | - | - | - | gọi _get_disbursement_payment_action_xml_id |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:525 | Không | - | state | - | - | - | You may not be able to set the order '%s' as Done while its status is not Confirmed; You may not be able to mark the Loan Contract %s as Done while it still has a confirmed disbursement. You may need  | - |

### `action_generate_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:575 | Không | - | - | tạo self._get_disbursement_model() | - | - | - | gọi _get_disbursement_model,_get_first_disbursement_date,_prepare_disbursement_line_data |

### `action_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:504 | Không | - | - | - | - | - | No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views... | - |

### `action_view_interest_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:678 | Không | - | - | - | - | - | - | ref self._get_interest_line_form_view_xml_id(); gọi _get_interest_line_action_xml_id,_get_interest_line_form_view_xml_id |

### `action_view_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:642 | Không | - | - | - | - | - | - | ref account.view_move_form; gọi _get_invoice_action_xml_id |

### `action_view_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:302 | Không | - | - | - | - | - | - | ref account.view_move_form; gọi _get_move_ids |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:299 | Không | - | - | - | - | - | - | - |

### `action_view_refund_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:660 | Không | - | - | - | - | - | - | ref self._get_refund_line_form_view_xml_id(); gọi _get_refund_line_action_xml_id,_get_refund_line_form_view_xml_id |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:705 | Có | 5/0 | - | - | - | - | - | - |

### `create_object_loan_order_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_history | Tùy chỉnh Xboss | models/abstract_loan_order.py:36 | Không | - | - | tạo loan.order.history | - | - | - | gọi prepare_data_loan_order_history |

### `find_last_date_of_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:626 | Không | - | - | - | - | - | - | - |

### `open_reconcile_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:316 | Không | - | - | - | - | - | - | gọi _get_move_ids |

### `prepare_data_loan_order_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_history | Tùy chỉnh Xboss | models/abstract_loan_order.py:6 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_order.py:701 | Có | 1/0 | - | - | - | - | - | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_order.py:302 action_view_moves | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_order.py:642 action_view_invoice | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_order.py:660 action_view_refund_lines | Tham chiếu cứng: self._get_refund_line_form_view_xml_id() |
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_order.py:678 action_view_interest_lines | Tham chiếu cứng: self._get_interest_line_form_view_xml_id() |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_order_views.xml abstract_loan_order_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_order_views.xml abstract_loan_order_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_order_views.xml abstract_loan_order_form_view | Nút Mark as Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_order_views.xml abstract_loan_order_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_order.py:152 | Trường payment_term_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_order.py:161 | Trường invoice_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Set to Draft

- Điểm vào: Set to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:547), Tùy chỉnh Xboss, không gọi super
  2. xb_loan_history (models/abstract_loan_order.py:47), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You may not be able to cancel the order ' %s' while its status is not Cancelled
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:516), Tùy chỉnh Xboss, không gọi super
  2. xb_loan_history (models/abstract_loan_order.py:41), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You may not be able to confirm the order '%s' while its status is not Draft
- Hàm phụ được gọi: _validate_analytic_distribution; create_object_loan_order_history
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_invoice

- Điểm vào: action_invoice (hàm action_invoice)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:504), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them.
Tips: massively confirmation action is available at Interest list views...
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Mark as Done

- Điểm vào: Mark as Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:525), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You may not be able to set the order '%s' as Done while its status is not Confirmed; You may not be able to mark the Loan Contract %s as Done while it still has a confirmed disbursement. You may need to remove or cancel it to proceed.; You may not be able to mark the Loan Contract %s as Done while it still has a confirmed refund. You may need to remove or cancel it to proceed.; You may not be able to mark the Loan Contract %s as Done while it still has a confirmed loan interest. You may need to remove or cancel it to proceed.; You may not be able to mark the Loan Contract %s as Done while the invoice %s is not in Posted state.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:554), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You may not be able to cancel the contract '%s' while there has been a disbursement made to it.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reconciled entries

- Điểm vào: Reconciled entries (hàm open_reconcile_view)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:316), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_move_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_refund_lines

- Điểm vào: action_view_refund_lines (hàm action_view_refund_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:660), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_refund_line_action_xml_id; _get_refund_line_form_view_xml_id
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_payments

- Điểm vào: action_view_payments (hàm action_view_payments)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_management (models/abstract_loan_order.py:299), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
