# Hồ sơ kỹ thuật: `abstract.loan.disbursement`

Mô tả: Disbursement Plan Line  
Loại: abstract  
Kế thừa: `abstract.loan.line`, `mail.activity.mixin`, `cost.center.mixin`  
Thuộc tính: _description=Disbursement Plan Line, _order=date, id, _check_company_auto=True

## Số liệu

- Trường: 15 (Xboss 15, chuẩn bị sửa 0)
- Hàm: 36 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_disbursement.py:10 |
| xb_bu_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_disbursement.py:5 |
| xb_cc_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_disbursement.py:5 |
| xb_loan_history | Tùy chỉnh Xboss | extend | models/abstract_loan_disbursement.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:17 | - |
| Loan Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.account | xb_loan_management:26 | - |
| Promissory Note No. | `promissory_note_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:27 | - |
| Refund Date | `expected_refund_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:28 | - |
| Fully Refunded Date | `full_refunded_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_fully_refunded_date` | - | xb_loan_management:33 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_loan_management:34 | - |
| Received Amount | `paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_paid_amount` (lưu) | - | xb_loan_management:36 | - |
| To-Receive Amount | `to_receive_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_receive_amount` (lưu) | - | xb_loan_management:41 | - |
| To-Refund Amount | `to_refund_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_refund_amount` (lưu) | - | xb_loan_management:42 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | loan.disbursement.payment | xb_loan_management:44 | - |
| Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_loan_management:45 | - |
| Journal Entries Count | `moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_moves_count` | - | xb_loan_management:46 | - |
| Last Interest Date | `last_interest_date_to` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_last_interest_date_to` (lưu) | - | xb_loan_management:47 | - |
| Business Unit | `business_unit_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | business.unit | xb_bu_loan_management:8 | - |
| Cost Center | `cost_center_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | cost.center | xb_cc_loan_management:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `full_refunded_date` | compute | - | xb_loan_management |
| `last_interest_date_to` | compute | ['interest_line_ids.date_to'] | xb_loan_management |
| `moves_count` | compute | - | xb_loan_management |
| `paid_amount` | compute | ['payment_match_ids.matched_amount'] | xb_loan_management |
| `to_receive_amount` | compute | ['amount', 'paid_amount'] | xb_loan_management |
| `to_refund_amount` | compute | ['refund_line_ids.to_pay_amount'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `full_refunded_date` | `_compute_fully_refunded_date` | Không | - | xb_loan_management/models/abstract_loan_disbursement.py:52 |
| `paid_amount` | `_compute_paid_amount` | Có | payment_match_ids.matched_amount | xb_loan_management/models/abstract_loan_disbursement.py:147 |
| `to_receive_amount` | `_compute_to_receive_amount` | Có | amount, paid_amount | xb_loan_management/models/abstract_loan_disbursement.py:142 |
| `to_refund_amount` | `_compute_to_refund_amount` | Có | refund_line_ids.to_pay_amount | xb_loan_management/models/abstract_loan_disbursement.py:134 |
| `moves_count` | `_compute_moves_count` | Không | - | xb_loan_management/models/abstract_loan_disbursement.py:105 |
| `last_interest_date_to` | `_compute_last_interest_date_to` | Có | interest_line_ids.date_to | xb_loan_management/models/abstract_loan_disbursement.py:97 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_total_disbursement` | amount, order_id, state | You must not have total disbursement amount that is greater that the contract's loan amount (%s). You were trying to add %s to make the total disbursement amount %s. | xb_loan_management/models/abstract_loan_disbursement.py:152 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_loan_management |
| Set to Draft | `action_draft` | object | state != 'cancelled' | - | - | xb_loan_management |
| - | `action_disbursement_register_wizard` | object | state != 'confirmed' | - | - | xb_loan_management |
| Compute Refunds & Interests | `action_generate_refund_lines` | object | state != 'draft' | - | - | xb_loan_management |
| Cancel | `action_cancel` | object | state not in ('confirmed', 'paid') | - | - | xb_loan_management |
| - | `action_view_moves` | object | moves_count == 0 | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_extra_info_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bu_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:10 | Có | 0/4 | business_unit_id | - | - | - | - | - |
| 2 | xb_cc_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:11 | Có | 0/5 | cost_center_id, dimensional_cc | - | - | - | - | - |

### `_prepair_account_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bu_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:22 | Có | 0/2 | business_unit_id | - | - | - | - | - |
| 2 | xb_cc_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:27 | Có | 0/2 | cost_center_id | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:366 | Có | 1/1 | - | - | - | - | You may not be able to confirm the disbursement '%s' while its contract (Ref.: %s) is not in Confirmed state. | - |
| 2 | xb_loan_history | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:8 | Có | 0/2 | - | tạo loan.order.history | - | - | - | - |

### `_check_total_disbursement`
Decorator: `api.constrains('amount', 'order_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:152 | Không | - | - | - | - | - | You must not have total disbursement amount that is greater that the contract's loan amount (%s). You were trying to add %s to make the total disbursement amount %s. | - |

### `_compute_fully_refunded_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:52 | Không | - | full_refunded_date | - | - | - | - | - |

### `_compute_last_interest_date_to`
Decorator: `api.depends('interest_line_ids.date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:97 | Không | - | last_interest_date_to | - | - | - | - | gọi _get_last_interest |

### `_compute_move_ids`
Decorator: `api.depends('payment_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:129 | Không | - | move_ids | - | - | - | - | - |

### `_compute_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:105 | Không | - | moves_count | - | - | - | - | - |

### `_compute_paid_amount`
Decorator: `api.depends('payment_match_ids.matched_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:147 | Không | - | paid_amount | - | - | - | - | - |

### `_compute_payment_ids`
Decorator: `api.depends('payment_match_ids.payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:124 | Không | - | payment_ids | - | - | - | - | - |

### `_compute_to_receive_amount`
Decorator: `api.depends('amount', 'paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:142 | Không | - | to_receive_amount | - | - | - | - | - |

### `_compute_to_refund_amount`
Decorator: `api.depends('refund_line_ids.to_pay_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:134 | Không | - | to_refund_amount | - | - | - | - | - |

### `_generate_interests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:327 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi _get_dates_for_interests,_get_loan_interest_line_model,_prepare_interest_data |

### `_generate_refund_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:222 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi _get_number_of_refunds,_get_refund_dates,_get_refund_line_model,_prepare_refund_line_data |

### `_get_dates_for_interests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:248 | Không | - | - | - | - | - | - | gọi _get_refund_dates |

### `_get_disbursement_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:166 | Không | - | - | - | - | - | - | - |

### `_get_disbursement_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:424 | Không | - | - | - | - | - | The method `_get_disbursement_payment_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_get_last_interest`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:87 | Không | - | - | - | - | - | - | - |

### `_get_loan_at_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:201 | Không | - | - | - | - | - | - | - |

### `_get_loan_interest_line_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:198 | Không | - | - | - | - | - | The method `_get_loan_interest_line_model()` has not been implemented for the model '%s' yet | - |

### `_get_number_of_refunds`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:176 | Không | - | - | - | - | - | - | - |

### `_get_refund_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:59 | Không | - | - | - | - | - | - | gọi _get_refund_expected_start_date |

### `_get_refund_expected_start_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:72 | Không | - | - | - | - | - | - | gọi _get_disbursement_date |

### `_get_refund_line_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:195 | Không | - | - | - | - | - | The method `_get_refund_line_model()` has not been implemented for the model '%s' yet | - |

### `_match_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:212 | Có | 0/1 | - | - | - | - | - | - |

### `_prepare_interest_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:306 | Không | - | rate_line_id | - | - | - | - | gọi _get_loan_at_date |

### `_prepare_payment_match_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:169 | Có | 0/2 | disbursement_id | - | - | - | - | - |

### `_prepare_refund_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:184 | Không | - | refund_id | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:396 | Không | - | date_confirmed, state | - | - | - | You have to unreconcile all the payments related to the disbursement %s before cancellation; You may not be able to cancel the disbursement %s while it has been refunded already.; You may not be able  | - |

### `action_disbursement_register_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:427 | Không | - | default_disbursement_ids | - | - | - | - | gọi _get_disbursement_payment_action_xml_id |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:417 | Có | 1/0 | - | - | - | - | Cannot set this disbursement plan line to draft because it linked to the contract %s in the 'Cancelled' state | - |

### `action_generate_refund_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:216 | Không | - | - | - | - | - | - | gọi _generate_interests,_generate_refund_lines |

### `action_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:375 | Có | 1/2 | - | - | - | - | You may not mark a disbursement as Paid while its paid amount is not equal to its loan amount!; You may not be able to set the disbursement '%s' Paid while its contract (Ref.: %s) is not in Confirmed  | - |

### `action_refund`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:387 | Không | - | state | - | - | - | You may not be able to refund a disbursement that you have not been received yet! | - |

### `action_view_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:109 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_disbursement.py:435 | Có | 2/0 | - | - | - | - | - | - |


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
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_disbursement.py:109 action_view_moves | Tham chiếu cứng: account.view_move_form |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_disbursement_views.xml abstract_loan_disbursement_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_disbursement_views.xml abstract_loan_disbursement_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_disbursement_views.xml abstract_loan_disbursement_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_disbursement.py:33 | Trường full_refunded_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_disbursement.py:44 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_disbursement.py:45 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_disbursement.py:47 | Trường last_interest_date_to không có trên view nào đã quét |
