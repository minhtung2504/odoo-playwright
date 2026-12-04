# Hồ sơ kỹ thuật: `borrow.interest.invoicing.wizard`

Mô tả: Borrowing Loan Interest Invoicing Wizard  
Loại: transient  
Kế thừa: `abstract.interest.invoicing.wizard`  
Thuộc tính: _description=Borrowing Loan Interest Invoicing Wizard

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | wizard/borrow_interest_invoicing_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Interests to Invoice | `interest_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._get_interest_lines() | - | loan.borrow.interest.line | xb_loan_management:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `interest_line_ids` | field_default | lambda self: self._get_interest_lines() | xb_loan_management |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/borrow_interest_invoicing_wizard.py:15 | Không | - | - | - | - | - | - | - |

### `_get_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/borrow_interest_invoicing_wizard.py:12 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| borrow_interest_invoicing_wizard_action | Create Invoice | form | - | - | xb_loan_management |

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
| `xb_loan_management.group_loan_management_user` | RWC- | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_loan_management.group_loan_management_user` | User | account.group_account_user |
