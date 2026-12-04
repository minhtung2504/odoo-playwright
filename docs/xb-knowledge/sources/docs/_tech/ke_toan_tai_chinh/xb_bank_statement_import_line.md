# Hồ sơ kỹ thuật: `xb.bank.statement.import.line`

Mô tả: Dòng preview import sao kê  
Loại: model  
Thuộc tính: _description=Dòng preview import sao kê, _order=sequence, id

## Số liệu

- Trường: 14 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 14, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_statement_import_line.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `batch_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | xb.bank.statement.import.batch | xb_bank_statememnt_integration:12 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:13 | - |
| Transaction Date | `date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:14 | - |
| Value Date | `value_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:15 | - |
| Account No | `account_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:17 | - |
| Mã GD | `ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:18 | - |
| Nội dung | `label` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:19 | - |
| Debit | `debit` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:20 | - |
| Credit | `credit` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:21 | - |
| Amount | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:22 | - |
| Balance | `balance` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:23 | - |
| Khóa trùng | `import_match_key` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_import_match_key` (lưu) | - | xb_bank_statememnt_integration:24 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `batch_id.currency_id` | res.currency | xb_bank_statememnt_integration:30 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `batch_id.company_id` | res.company | xb_bank_statememnt_integration:31 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | batch_id.company_id | - |
| `currency_id` | related | batch_id.currency_id | - |
| `import_match_key` | compute | ['ref'] | xb_bank_statememnt_integration |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `import_match_key` | `_compute_import_match_key` | Có | ref | xb_bank_statememnt_integration/models/bank_statement_import_line.py:34 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_import_match_key`
Decorator: `api.depends('ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_line.py:34 | Không | - | import_match_key | - | - | - | - | - |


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
| `account.group_account_invoice` | RWCD | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:12 | Trường batch_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:13 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:14 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:15 | Trường value_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:17 | Trường account_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:18 | Trường ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:19 | Trường label không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:20 | Trường debit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:21 | Trường credit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:22 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:23 | Trường balance không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:24 | Trường import_match_key không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:30 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_line.py:31 | Trường company_id không có trên view nào đã quét |
