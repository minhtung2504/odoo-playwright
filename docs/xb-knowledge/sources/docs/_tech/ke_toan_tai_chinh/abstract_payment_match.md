# Hồ sơ kỹ thuật: `abstract.payment.match`

Mô tả: Share business logics between payment match models  
Loại: abstract  
Thuộc tính: _description=Share business logics between payment match models

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_payment_match.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Matched Amount | `matched_amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:10 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_loan_management:12 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_matched_amount_vs_payment_amount` | payment_id, matched_amount | Matched Amount must not be greater than the payment amount. | xb_loan_management/models/abstract_payment_match.py:18 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_matched_amount_vs_payment_amount`
Decorator: `api.constrains('payment_id', 'matched_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_payment_match.py:18 | Không | - | - | - | - | - | Matched Amount must not be greater than the payment amount. | - |

### `_get_payment_match_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_payment_match.py:14 | Không | - | - | - | - | - | The method `_get_payment_match_field_name()` has not been implemented for the model '%s' yet | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_payment_match.py:24 | Có | 0/2 | - | tạo ? | - | - | - | gọi _get_payment_match_field_name |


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
| field_not_on_view | Thấp | xb_loan_management/models/abstract_payment_match.py:10 | Trường matched_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_payment_match.py:12 | Trường currency_id không có trên view nào đã quét |
