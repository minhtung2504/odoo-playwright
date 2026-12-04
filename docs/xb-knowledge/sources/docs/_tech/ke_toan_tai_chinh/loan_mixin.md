# Hồ sơ kỹ thuật: `loan.mixin`

Mô tả: Loan Mixin  
Loại: abstract  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Loan Mixin

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 10 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_mixin.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Status | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `confirmed` = Confirmed; `paid` = Paid | xb_loan_management:11 | - |
| Ref. | `name` | Char | Tùy chỉnh Xboss | True | True | / | - | - | xb_loan_management:17 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_loan_management:18 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_loan_management:19 | - |
| Due Date | `date_maturity` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:20 | - |
| Date Confirmed | `date_confirmed` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:21 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `name` | field_default | / | xb_loan_management |
| `name` | create_override | - | xb_loan_management |
| `state` | field_default | draft | xb_loan_management |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_if_draft_state` | - | The document '%s' must be in Draft state to get deleted. Please set it to Draft first! | xb_loan_management/models/loan_mixin.py:94 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_payment_match_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:29 | Không | - | - | - | - | - | The method `_get_payment_match_model()` has not been implemented for the model '%s' yet | - |

### `_get_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:100 | Không | - | - | - | - | - | The method `_get_sequence()` has not been implemented for the model '%s' yet! | - |

### `_match_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:34 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi _get_payment_match_model,_prepare_payment_match_data |

### `_prepare_payment_match_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:23 | Không | - | - | - | - | - | - | - |

### `_unlink_if_draft_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:94 | Không | - | - | - | - | - | The document '%s' must be in Draft state to get deleted. Please set it to Draft first! | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:58 | Không | - | date_confirmed, state | - | - | - | You may not be able to confirm the document '%s' which is not in Draft state! | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:84 | Không | - | date_confirmed, state | - | - | - | You may not  be able to set to draft the document '%s' which is not in cancelled state. Please cancel it first. | - |

### `action_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:67 | Không | - | state | - | - | - | You may not be able to confirm the document '%s' which is not in Confirmed state! | - |

### `action_re_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:76 | Không | - | state | - | - | - | You may not be able to re-confirm the document '%s' which is not in Paid state! | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_mixin.py:104 | Có | 1/0 | name | tạo ? | - | - | - | gọi _get_sequence |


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
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:11 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:17 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:18 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:19 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:20 | Trường date_maturity không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_mixin.py:21 | Trường date_confirmed không có trên view nào đã quét |
