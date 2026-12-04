# Hồ sơ kỹ thuật: `xb.bank.ingestion.log`

Mô tả: Log ingestion sao kê / webhook  
Loại: model  
Thuộc tính: _description=Log ingestion sao kê / webhook, _order=create_date desc

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_ingestion_log.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` | - | xb_bank_statememnt_integration:12 | - |
| - | `connector_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | xb.bank.gateway.connector | xb_bank_statememnt_integration:13 | - |
| - | `source_channel` | Selection | Tùy chỉnh Xboss | True | - | - | - | `file` = File Excel; `webhook` = Webhook realtime; `api_pull` = API pull (cron) | xb_bank_statememnt_integration:14 | - |
| - | `environment` | Selection | Tùy chỉnh Xboss | - | - | - | related `connector_id.environment` | - | xb_bank_statememnt_integration:23 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | True | - | received | - | `received` = Đã nhận; `processed` = Đã xử lý; `duplicate` = Trùng; `error` = Lỗi | xb_bank_statememnt_integration:24 | - |
| - | `external_transaction_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:35 | - |
| - | `account_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:36 | - |
| Payload JSON | `payload_json` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:37 | - |
| - | `error_message` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:38 | - |
| - | `statement_line_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.bank.statement.line | xb_bank_statememnt_integration:39 | - |
| - | `batch_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | xb.bank.statement.import.batch | xb_bank_statememnt_integration:40 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_bank_statememnt_integration:41 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_bank_statememnt_integration |
| `environment` | related | connector_id.environment | - |
| `name` | compute | - | xb_bank_statememnt_integration |
| `state` | field_default | received | xb_bank_statememnt_integration |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Không | - | xb_bank_statememnt_integration/models/bank_ingestion_log.py:43 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_ingestion_log.py:43 | Không | - | name | - | - | - | - | - |

### `set_payload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_ingestion_log.py:48 | Không | - | payload_json | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_bank_ingestion_log | Nhật ký tích hợp | tree,form | - | - | xb_bank_statememnt_integration |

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
| `account.group_account_invoice` | R--- | xb_bank_statememnt_integration |
| `account.group_account_manager` | RWC- | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_ingestion_log.py:12 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_ingestion_log.py:40 | Trường batch_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_ingestion_log.py:41 | Trường company_id không có trên view nào đã quét |
