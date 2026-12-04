# Hồ sơ kỹ thuật: `xb.bank.statement.format`

Mô tả: Định dạng sao kê ngân hàng  
Loại: model  
Thuộc tính: _description=Định dạng sao kê ngân hàng, _order=sequence, name

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_statement_format.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:12 | - |
| - | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:13 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_bank_statememnt_integration:14 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_bank_statememnt_integration:15 | - |
| - | `parser_type` | Selection | Tùy chỉnh Xboss | True | - | vn_online | - | `vn_online` = Sao kê trực tuyến VN (Excel) | xb_bank_statememnt_integration:16 | - |
| - | `file_extension` | Char | Tùy chỉnh Xboss | - | - | xlsx | - | - | xb_bank_statememnt_integration:23 | - |
| - | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:24 | - |
| - | `sample_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_bank_statememnt_integration |
| `file_extension` | field_default | xlsx | xb_bank_statememnt_integration |
| `parser_type` | field_default | vn_online | xb_bank_statememnt_integration |
| `sequence` | field_default | 10 | xb_bank_statememnt_integration |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `code_uniq` | unique(code) | Mã định dạng sao kê phải duy nhất. | xb_bank_statememnt_integration/models/bank_statement_format.py:7 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `normalize_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_format.py:33 | Không | - | - | - | - | - | f'Parser {self.parser_type} chưa được triển khai.' | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_bank_statement_format | Định dạng sao kê | tree,form | - | - | xb_bank_statememnt_integration |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_xb_bank_statement_format | Định dạng sao kê | account.menu_finance_configuration | account.group_account_manager | xb_bank_statememnt_integration |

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
| `account.group_account_manager` | RWCD | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
