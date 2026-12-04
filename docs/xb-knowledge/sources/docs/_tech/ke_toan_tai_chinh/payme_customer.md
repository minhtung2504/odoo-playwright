# Hồ sơ kỹ thuật: `payme.customer`

Mô tả: PayME Customer / Virtual Account Mapping  
Loại: model  
Thuộc tính: _description=PayME Customer / Virtual Account Mapping, _rec_name=partner_id, _order=partner_id

## Số liệu

- Trường: 13 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 13, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/payme_customer.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Partner (Odoo) | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_bank_statememnt_integration:11 | - |
| PayME Connector | `connector_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | xb.bank.gateway.connector | xb_bank_statememnt_integration:15 | - |
| PayME Customer ID | `payme_customer_id` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:20 | - |
| Họ tên trên PayME | `full_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:21 | - |
| Số điện thoại | `phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:22 | - |
| Email | `email` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:23 | - |
| Số tài khoản ảo (VA) | `va_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:24 | - |
| Ngân hàng VA | `va_bank_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:25 | - |
| Swift code VA | `va_swift_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:26 | - |
| QR Code content | `qr_content` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:27 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Chưa tạo VA; `linked` = Đã liên kết VA; `unlinked` = Đã hủy VA | xb_bank_statememnt_integration:28 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_bank_statememnt_integration:33 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `connector_id.company_id` | - | xb_bank_statememnt_integration:34 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_bank_statememnt_integration |
| `company_id` | related | connector_id.company_id | - |
| `state` | field_default | draft | xb_bank_statememnt_integration |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `partner_connector_uniq` | unique(partner_id, connector_id) | Mỗi partner chỉ có 1 PayME customer trên 1 connector. | xb_bank_statememnt_integration/models/payme_customer.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_ensure_payme_customer`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/payme_customer.py:42 | Không | - | - | tạo ? | - | - | - | - |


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
| `account.group_account_manager` | RWCD | xb_bank_statememnt_integration |
| `account.group_account_invoice` | R--- | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:11 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:15 | Trường connector_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:20 | Trường payme_customer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:21 | Trường full_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:22 | Trường phone không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:23 | Trường email không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:24 | Trường va_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:25 | Trường va_bank_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:26 | Trường va_swift_code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:27 | Trường qr_content không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:28 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:33 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/payme_customer.py:34 | Trường company_id không có trên view nào đã quét |
