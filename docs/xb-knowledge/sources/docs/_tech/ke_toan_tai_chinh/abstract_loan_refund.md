# Hồ sơ kỹ thuật: `abstract.loan.refund`

Mô tả: Share business logics between loan refund models  
Loại: abstract  
Kế thừa: `abstract.loan.line`, `mail.activity.mixin`  
Thuộc tính: _description=Share business logics between loan refund models, _order=date asc, id

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 14 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 5 (Xboss 5); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_refund.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:14 | - |
| Paid Amount | `paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_paid_amount` (lưu) | - | xb_loan_management:22 | - |
| To-Pay Amount | `to_pay_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_pay_amount` (lưu) | - | xb_loan_management:26 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | loan.refund.payment | xb_loan_management:27 | - |
| Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_loan_management:28 | - |
| Journal Entries Count | `moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_moves_count` | - | xb_loan_management:29 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `moves_count` | compute | - | xb_loan_management |
| `paid_amount` | compute | ['payment_match_ids.matched_amount'] | xb_loan_management |
| `to_pay_amount` | compute | ['amount', 'paid_amount'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `paid_amount` | `_compute_paid_amount` | Có | payment_match_ids.matched_amount | xb_loan_management/models/abstract_loan_refund.py:75 |
| `to_pay_amount` | `_compute_to_pay_amount` | Có | amount, paid_amount | xb_loan_management/models/abstract_loan_refund.py:80 |
| `moves_count` | `_compute_moves_count` | Không | - | xb_loan_management/models/abstract_loan_refund.py:41 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amount_vs_disbursement` | amount, disbursement_id | You must not have total refund amount that is greater that the associated disbursement amount (%s). You were trying to add %s to make the total refund amount %s. | xb_loan_management/models/abstract_loan_refund.py:60 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_loan_management |
| Set to Draft | `action_draft` | object | state != 'cancelled' | - | - | xb_loan_management |
| Register Refund | `action_refund_register_wizard` | object | state != 'confirmed' | - | - | xb_loan_management |
| Cancel | `action_cancel` | object | state not in ('confirmed', 'paid') | - | - | xb_loan_management |
| - | `action_view_moves` | object | moves_count == 0 | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_amount_vs_disbursement`
Decorator: `api.constrains('amount', 'disbursement_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:60 | Không | - | - | - | - | - | You must not have total refund amount that is greater that the associated disbursement amount (%s). You were trying to add %s to make the total refund amount %s. | - |

### `_compute_move_ids`
Decorator: `api.depends('payment_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:37 | Không | - | move_ids | - | - | - | - | - |

### `_compute_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:41 | Không | - | moves_count | - | - | - | - | - |

### `_compute_paid_amount`
Decorator: `api.depends('payment_match_ids.matched_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:75 | Không | - | paid_amount | - | - | - | - | - |

### `_compute_payment_ids`
Decorator: `api.depends('payment_match_ids.payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:32 | Không | - | payment_ids | - | - | - | - | - |

### `_compute_to_pay_amount`
Decorator: `api.depends('amount', 'paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:80 | Không | - | to_pay_amount | - | - | - | - | - |

### `_get_refund_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:126 | Không | - | - | - | - | - | The method `_get_refund_payment_action_xml_id()` has not been implemented for the model '%s' yet | - |

### `_match_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:110 | Có | 0/1 | - | - | - | - | - | - |

### `_prepare_payment_match_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:84 | Có | 0/2 | refund_id | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:114 | Không | - | state | - | - | - | You may not be able to cancel the refund %s while its payments status is neither Draft nor Cancelled. Please cancel those payments first | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:91 | Có | 1/0 | - | - | - | - | You may not be able to confirm the refund '%s' while its contract (Ref.: %s) is not in Confirmed state.; You may not be able to confirm the refund '%s' while the original disbursement (Ref.: %s) is no | - |

### `action_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:106 | Có | 0/1 | - | - | - | - | - | - |

### `action_refund_register_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:129 | Không | - | default_refund_ids | - | - | - | - | gọi _get_refund_payment_action_xml_id |

### `action_view_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_refund.py:45 | Không | - | - | - | - | - | - | ref account.view_move_form |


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
| env_ref | Trung bình | xb_loan_management/models/abstract_loan_refund.py:45 action_view_moves | Tham chiếu cứng: account.view_move_form |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_refund_line_views.xml abstract_loan_refund_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_refund_line_views.xml abstract_loan_refund_form_view | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_loan_management/views/abstract_loan_refund_line_views.xml abstract_loan_refund_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_refund.py:27 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_refund.py:28 | Trường move_ids không có trên view nào đã quét |
