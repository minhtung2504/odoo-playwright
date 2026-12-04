# Hồ sơ kỹ thuật: `payment.provider.supported.currency.map`

Mô tả: provider Supported Currency Map  
Loại: model  
Thuộc tính: _rec_name=currency_id, _description=provider Supported Currency Map

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_currency_conversion_diff | Tùy chỉnh Xboss | define | models/payment_provider_supported_currency_map.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Provider | `provider_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | payment.provider | xb_currency_conversion_diff:9 | - |
| Supported Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.currency | xb_currency_conversion_diff:10 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `provider_currency_unique` | UNIQUE(provider_id,currency_id) | Currency must be Unique per provider! Please specify another currency. | xb_currency_conversion_diff/models/payment_provider_supported_currency_map.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('provider_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/payment_provider_supported_currency_map.py:19 | Không | - | - | - | - | - | - | - |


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
| `base.group_public` | R--- | xb_currency_conversion_diff |
| `base.group_portal` | R--- | xb_currency_conversion_diff |
| `base.group_user` | R--- | xb_currency_conversion_diff |
| `account.group_account_manager` | RWCD | xb_currency_conversion_diff |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.group_public` | Public | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_currency_conversion_diff/models/payment_provider_supported_currency_map.py:9 | Trường provider_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_currency_conversion_diff/models/payment_provider_supported_currency_map.py:10 | Trường currency_id không có trên view nào đã quét |
