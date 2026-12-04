# Hồ sơ kỹ thuật: `xb.bank.gateway.account`

Mô tả: Map STK Gateway → Odoo bank journal  
Loại: model  
Thuộc tính: _description=Map STK Gateway → Odoo bank journal

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_gateway_connector.py:142 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `connector_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | xb.bank.gateway.connector | xb_bank_statememnt_integration:146 | - |
| - | `account_number` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:147 | - |
| - | `bank_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:148 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_bank_statememnt_integration:149 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_bank_statememnt_integration:154 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `connector_id.company_id` | - | xb_bank_statememnt_integration:155 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_bank_statememnt_integration |
| `company_id` | related | connector_id.company_id | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `connector_account_uniq` | unique(connector_id, account_number) | Mỗi STK chỉ map một lần trên connector. | xb_bank_statememnt_integration/models/bank_gateway_connector.py:142 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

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

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:146 | Trường connector_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:147 | Trường account_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:148 | Trường bank_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:149 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:154 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:155 | Trường company_id không có trên view nào đã quét |
