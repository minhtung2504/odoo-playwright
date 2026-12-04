# Hồ sơ kỹ thuật: `abstract.loan.interest`

Mô tả: Loan Interest Abstract  
Loại: abstract  
Kế thừa: `loan.mixin`  
Thuộc tính: _description=Loan Interest Abstract, _order=date_to asc, id

## Số liệu

- Trường: 16 (Xboss 16, chuẩn bị sửa 0)
- Hàm: 24 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 5 (Xboss 5); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_interest.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:12 | - |
| Interest Rate Type | `rate_type_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_rate_type_id` (lưu) | loan.interest.rate.type | xb_loan_management:13 | - |
| Internal Type | `internal_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `rate_type_id.type` | - | xb_loan_management:17 | - |
| Loan Amount | `loan_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:21 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:22 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:23 | - |
| Duration (days) | `nbr_of_days` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_nbr_of_days` (lưu) | - | xb_loan_management:24 | - |
| Daily Rate | `daily_rate` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_daily_rate` (lưu) | - | xb_loan_management:32 | - |
| Floating Rate Line | `rate_line_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_rate_line_id` (lưu) | loan.floating.rate | xb_loan_management:35 | - |
| - | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | xb_loan_management:40 | - |
| Invoiced Amount | `invoiced_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:46 | - |
| To Invoice Amount | `to_invoice_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_invoice_amount` (lưu) | - | xb_loan_management:47 | - |
| Fully Invoiced | `fully_invoiced` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_fully_invoiced` (lưu) | - | xb_loan_management:48 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_loan_management:49 | - |
| Invoices Count | `invoices_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoices_count` | - | xb_loan_management:50 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_loan_management:51 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `amount` | compute | ['loan_amount', 'daily_rate', 'nbr_of_days'] | xb_loan_management |
| `daily_rate` | compute | ['date_from', 'date_to', 'rate_type_id', 'rate_line_id', 'order_id.interest_cycle'] | xb_loan_management |
| `fully_invoiced` | compute | ['to_invoice_amount'] | xb_loan_management |
| `internal_type` | related | rate_type_id.type | - |
| `invoices_count` | compute | ['invoice_ids'] | xb_loan_management |
| `name` | create_override | - | xb_loan_management |
| `nbr_of_days` | compute | ['date_from', 'date_to', 'rate_type_id'] | xb_loan_management |
| `rate_line_id` | compute | ['date_from', 'date_to', 'rate_type_id'] | xb_loan_management |
| `rate_type_id` | compute | ['date_to', 'order_id.interest_rate_type_id', 'order_id.expiry_interest_rate_type_id'] | xb_loan_management |
| `to_invoice_amount` | compute | ['amount', 'invoiced_amount'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `rate_type_id` | `_compute_rate_type_id` | Có | date_to, order_id.interest_rate_type_id, order_id.expiry_interest_rate_type_id | xb_loan_management/models/abstract_loan_interest.py:149 |
| `nbr_of_days` | `_compute_nbr_of_days` | Có | date_from, date_to, rate_type_id | xb_loan_management/models/abstract_loan_interest.py:158 |
| `daily_rate` | `_compute_daily_rate` | Có | date_from, date_to, rate_type_id, rate_line_id, order_id.interest_cycle | xb_loan_management/models/abstract_loan_interest.py:244 |
| `rate_line_id` | `_compute_rate_line_id` | Có | date_from, date_to, rate_type_id | xb_loan_management/models/abstract_loan_interest.py:185 |
| `amount` | `_compute_amount` | Có | loan_amount, daily_rate, nbr_of_days | xb_loan_management/models/abstract_loan_interest.py:180 |
| `to_invoice_amount` | `_compute_to_invoice_amount` | Có | amount, invoiced_amount | xb_loan_management/models/abstract_loan_interest.py:95 |
| `fully_invoiced` | `_compute_fully_invoiced` | Có | to_invoice_amount | xb_loan_management/models/abstract_loan_interest.py:100 |
| `invoices_count` | `_compute_invoices_count` | Không | invoice_ids | xb_loan_management/models/abstract_loan_interest.py:82 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_overlap` | date_from, date_to, disbursement_id | You may not be able to create a Loan Interest for the period from %s to %s that overlaps the existing interest %s (Date From: %s; Date To: %s). Please review the values for Date From and Date To | xb_loan_management/models/abstract_loan_interest.py:60 |
| `_check_rate_line_vs_date_type` | rate_type_id, rate_line_id | Rate type '%s' is not a floating rate type. The interest line should not associate with a floating rate line. | xb_loan_management/models/abstract_loan_interest.py:140 |
| SQL `date_from_vs_date_to_check` | CHECK(date_from <= date_to) | Date From must not be later than Date To! | xb_loan_management/models/abstract_loan_interest.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_loan_management |
| Set to Draft | `action_draft` | object | state != 'cancelled' | - | - | xb_loan_management |
| - | `action_invoice` | object | fully_invoiced or state != 'confirmed' | - | - | xb_loan_management |
| Cancel | `action_cancel` | object | state not in ('confirmed', 'paid') | - | - | xb_loan_management |
| - | `action_view_invoices` | object | invoices_count == 0 | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_overlap`
Decorator: `api.constrains('date_from', 'date_to', 'disbursement_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:60 | Không | - | - | - | - | - | You may not be able to create a Loan Interest for the period from %s to %s that overlaps the existing interest %s (Date From: %s; Date To: %s). Please review the values for Date From and Date To | - |

### `_check_rate_line_vs_date_type`
Decorator: `api.constrains('rate_type_id', 'rate_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:140 | Không | - | - | - | - | - | Rate type '%s' is not a floating rate type. The interest line should not associate with a floating rate line. | - |

### `_compute_amount`
Decorator: `api.depends('loan_amount', 'daily_rate', 'nbr_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:180 | Không | - | amount | - | - | - | - | - |

### `_compute_daily_rate`
Decorator: `api.depends('date_from', 'date_to', 'rate_type_id', 'rate_line_id', 'order_id.interest_cycle')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:244 | Không | - | daily_rate | - | - | - | - | - |

### `_compute_fully_invoiced`
Decorator: `api.depends('to_invoice_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:100 | Không | - | fully_invoiced | - | - | - | - | - |

### `_compute_invoiced_amount`
Decorator: `api.depends('invoice_line_ids.quantity', 'invoice_line_ids.price_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:87 | Không | - | invoiced_amount | - | - | - | - | - |

### `_compute_invoices`
Decorator: `api.depends('invoice_line_ids', 'invoice_line_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:239 | Không | - | invoice_ids | - | - | - | - | - |

### `_compute_invoices_count`
Decorator: `api.depends('invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:82 | Không | - | invoices_count | - | - | - | - | - |

### `_compute_nbr_of_days`
Decorator: `api.depends('date_from', 'date_to', 'rate_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:158 | Không | - | nbr_of_days | - | - | - | - | - |

### `_compute_rate_line_id`
Decorator: `api.depends('date_from', 'date_to', 'rate_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:185 | Không | - | rate_line_id | - | - | - | - | - |

### `_compute_rate_type_id`
Decorator: `api.depends('date_to', 'order_id.interest_rate_type_id', 'order_id.expiry_interest_rate_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:149 | Không | - | rate_type_id | - | - | - | - | - |

### `_compute_to_invoice_amount`
Decorator: `api.depends('amount', 'invoiced_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:95 | Không | - | to_invoice_amount | - | - | - | - | - |

### `_generate_timeframe`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:277 | Không | - | - | - | - | - | - | - |

### `_get_financial_fiscal_position`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:104 | Không | - | - | - | - | - | - | - |

### `_get_interest_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:107 | Không | - | - | - | - | - | The method `_get_interest_account` has not been implemented for the model '%s' | - |

### `_get_invoicing_wizard_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:196 | Không | - | - | - | - | - | The method `_get_invoicing_wizard_action()` has not been implemented for the model '%s' | - |

### `_get_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:260 | Không | - | - | - | - | - | The method `_get_sequence()` has not been implemented for the model '%s' yet! | - |

### `_prepare_inv_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:110 | Không | - | loan_borrow_interest_line_id, loan_lend_interest_line_id | - | - | - | The interest '%s' has been fully invoiced already | gọi _get_interest_account |

### `_prepare_payment_match_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:263 | Có | 0/2 | interest_id | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:199 | Không | - | state | - | - | - | You may be able to cancel a Loan Interest which is either in Confirmed or Paid state only; You must reset all the related invoices to the Open state before you can cancel the Loan Interest. | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:229 | Có | 1/0 | - | - | - | - | You may not be able to confirm an interest if its associated disbursement is neither in Paid state nor in Refunded state.; You may not be able to confirm the interest '%s' while its contract (Ref.: %s | - |

### `action_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:209 | Không | - | - | - | - | - | No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views... | gọi _get_invoicing_wizard_action_xml_id |

### `action_view_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:218 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_interest.py:271 | Có | 1/0 | name | tạo ? | - | - | - | gọi _get_sequence |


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
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_interest.py:218 action_view_invoices | Tham chiếu cứng: account.view_move_form |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_interest_line_views.xml abstract_loan_interest_line_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_interest_line_views.xml abstract_loan_interest_line_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_interest_line_views.xml abstract_loan_interest_line_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_interest.py:47 | Trường to_invoice_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_interest.py:49 | Trường invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_interest.py:51 | Trường partner_id không có trên view nào đã quét |
