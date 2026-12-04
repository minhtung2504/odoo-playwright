# Hồ sơ kỹ thuật: `loan.borrow.disbursement.payment.wizard`

Mô tả: Loan Borrow Disbursement Payment Wizard  
Loại: transient  
Kế thừa: `abstract.loan.disbursement.payment.wizard`  
Thuộc tính: _description=Loan Borrow Disbursement Payment Wizard

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | wizard/loan_borrow_disbursement_payment_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursements | `disbursement_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._get_default_disbursements() | - | loan.borrow.disbursement | xb_loan_management:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `disbursement_ids` | field_default | lambda self: self._get_default_disbursements() | xb_loan_management |
| `partner_type` | action_context | 'lender' | xb_loan_management action_loan_borrow_disbursement_payment_wizard |
| `payment_type` | action_context | 'inbound' | xb_loan_management action_loan_borrow_disbursement_payment_wizard |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_disbursement_ids` | disbursement_ids | - | xb_loan_management/wizard/loan_borrow_disbursement_payment_wizard.py:16 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_onchange_disbursement_ids`
Decorator: `api.onchange('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/loan_borrow_disbursement_payment_wizard.py:16 | Có | 0/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_loan_borrow_disbursement_payment_wizard | Register Disbursement Payment | form | - | {'default_payment_type':'inbound','default_partner_type':'lender'} | xb_loan_management |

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
