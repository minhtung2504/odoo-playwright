# Hồ sơ kỹ thuật: `abstract.loan.payment`

Mô tả: Loan Payment Abstract  
Loại: abstract  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Loan Payment Abstract, _order=payment_date asc, id

## Số liệu

- Trường: 16 (Xboss 16, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_payment.py:6 |
| xb_bu_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_payment.py:4 |
| xb_cc_loan_management | Tùy chỉnh Xboss | extend | models/abstract_loan_payment.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Ref. | `name` | Char | Tùy chỉnh Xboss | - | True | Draft Payment | - | - | xb_loan_management:12 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `draft` = Draft; `matched` = Matched; `posted` = Posted; `cancelled` = Cancelled | xb_loan_management:13 | - |
| Payment Type | `payment_type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `outbound` = Send Money; `inbound` = Receive Money | xb_loan_management:20 | - |
| Payment Method Type | `payment_method_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_payment_method_id` (lưu) | account.payment.method | xb_loan_management:24 | - |
| - | `payment_method_code` | Char | Tùy chỉnh Xboss | - | - | - | related `payment_method_id.code` | - | xb_loan_management:29 | - |
| Partner Type | `partner_type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `lender` = Lender; `borrower` = Borrower | xb_loan_management:34 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_loan_management:40 | - |
| Payment Amount | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:42 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company.currency_id | compute `_compute_currency_id` (lưu) | res.currency | xb_loan_management:43 | - |
| Payment Date | `payment_date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.context_today | - | - | xb_loan_management:47 | - |
| Memo | `communication` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:48 | - |
| Payment Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_loan_management:49 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_loan_management:52 | - |
| - | `hide_payment_method` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_hide_payment_method` | - | xb_loan_management:54 | - |
| Journal Entry | `move_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_loan_management:57 | - |
| Available Payment Methods | `available_payment_method_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_payment_method_ids` | account.payment.method | xb_loan_management:58 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `available_payment_method_ids` | compute | ['journal_id', 'payment_type'] | xb_loan_management |
| `currency_id` | field_default | lambda self: self.env.company.currency_id | xb_loan_management |
| `currency_id` | compute | ['journal_id', 'company_id'] | xb_loan_management |
| `hide_payment_method` | compute | ['payment_type', 'journal_id'] | xb_loan_management |
| `name` | field_default | Draft Payment | xb_loan_management |
| `payment_date` | field_default | fields.Date.context_today | xb_loan_management |
| `payment_method_code` | related | payment_method_id.code | - |
| `payment_method_id` | compute | ['available_payment_method_ids', 'payment_type', 'journal_id'] | xb_loan_management |
| `state` | field_default | draft | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `payment_method_id` | `_compute_payment_method_id` | Có | available_payment_method_ids, payment_type, journal_id | xb_loan_management/models/abstract_loan_payment.py:99 |
| `currency_id` | `_compute_currency_id` | Có | journal_id, company_id | xb_loan_management/models/abstract_loan_payment.py:111 |
| `hide_payment_method` | `_compute_hide_payment_method` | Không | payment_type, journal_id | xb_loan_management/models/abstract_loan_payment.py:78 |
| `available_payment_method_ids` | `_compute_available_payment_method_ids` | Không | journal_id, payment_type | xb_loan_management/models/abstract_loan_payment.py:90 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amount` | amount | The payment amount must be strictly positive. | xb_loan_management/models/abstract_loan_payment.py:65 |
| `_check_company_journal_id` | journal_id, company_id | %(journal)s is not compatible with %(company)s. | xb_loan_management/models/abstract_loan_payment.py:71 |
| `_unlink_if_draft_state` | - | You may not be able to delete the payment '%s' while its state is not Draft | xb_loan_management/models/abstract_loan_payment.py:239 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Set to Draft | `action_draft` | object | state != 'cancelled' | - | - | xb_loan_management |
| Cancel | `action_cancel` | object | state not in ('matched', 'posted') | - | - | xb_loan_management |
| Post | `action_post` | object | state not in ('draft', 'matched') | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_amount`
Decorator: `api.constrains('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:65 | Không | - | - | - | - | - | The payment amount must be strictly positive. | - |

### `_check_company_journal_id`
Decorator: `api.constrains('journal_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:71 | Không | - | - | - | - | - | %(journal)s is not compatible with %(company)s. | - |

### `_compute_available_payment_method_ids`
Decorator: `api.depends('journal_id', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:90 | Không | - | available_payment_method_ids | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('journal_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:111 | Không | - | currency_id | - | - | - | - | - |

### `_compute_hide_payment_method`
Decorator: `api.depends('payment_type', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:78 | Không | - | hide_payment_method | - | - | - | - | - |

### `_compute_payment_method_id`
Decorator: `api.depends('available_payment_method_ids', 'payment_type', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:99 | Không | - | payment_method_id | - | - | - | - | - |

### `_get_loan_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:173 | Không | - | - | - | - | - | The method `_get_loan_account()` has not been implemented for the model '%' | - |

### `_get_not_match_err_msg`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:260 | Không | - | - | - | - | - | - | - |

### `_parepare_account_payment_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:115 | Không | - | loan_borrow_order_id, loan_lend_order_id | - | - | - | You need to add a manual payment method on the journal (%s) | gọi _prepare_acc_move_lines_data |

### `_prepare_acc_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:176 | Không | - | - | - | - | - | - | gọi _get_loan_account,_prepare_amounts |

### `_prepare_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:155 | Không | - | - | - | - | - | - | - |

### `_prepare_payment_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:142 | Không | - | - | - | - | - | - | - |

### `_unlink_if_draft_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:239 | Không | - | - | - | - | - | You may not be able to delete the payment '%s' while its state is not Draft | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:244 | Không | - | state | - | - | - | You may not be able to cancel the payment '%s' while its state is neither Matched nor Posted. | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:254 | Không | - | state | - | - | - | You can not set payment as Draft while its state is not Cancelled | - |

### `action_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:263 | Không | - | move_id, name, state | - | - | - | - | gọi _get_not_match_err_msg |

### `action_set_matched`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:232 | Không | - | state | - | - | - | You can not set payment as matched while its state is not Draft | - |

### `get_business_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bu_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:7 | Không | - | - | - | - | - | Must be same 'Business Unit' in 'Lines'! | - |

### `get_cost_center`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cc_loan_management | Tùy chỉnh Xboss | models/abstract_loan_payment.py:7 | Không | - | - | - | - | - | Must be same 'Cost Center' in 'Lines'! | - |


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
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_payment_views.xml abstract_loan_payment_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_payment_views.xml abstract_loan_payment_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_payment_views.xml abstract_loan_payment_form_view | Nút Post (action_post) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_payment.py:52 | Trường company_id không có trên view nào đã quét |
