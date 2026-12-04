# Hồ sơ kỹ thuật: `loan.borrow.refund.payment.match`

Mô tả: Loan Borrow Refund Payment Match  
Loại: model  
Kế thừa: `abstract.refund.payment.match`  
Thuộc tính: _description=Loan Borrow Refund Payment Match

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_borrow_refund_payment_match.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Refund | `refund_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.borrow.refund.line | xb_loan_management:9 | - |
| - | `disbursement_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `refund_id.disbursement_id` | - | xb_loan_management:10 | - |
| - | `order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `refund_id.order_id` | - | xb_loan_management:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `disbursement_id` | related | refund_id.disbursement_id | - |
| `order_id` | related | refund_id.order_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_payment_match_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_refund_payment_match.py:13 | Không | - | - | - | - | - | - | - |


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
| `account.group_account_user` | R--- | xb_loan_management |
| `xb_loan_management.group_loan_management_user` | RWCD | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_loan_management.group_loan_management_user` | User | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_payment_match.py:9 | Trường refund_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_payment_match.py:10 | Trường disbursement_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_payment_match.py:11 | Trường order_id không có trên view nào đã quét |
