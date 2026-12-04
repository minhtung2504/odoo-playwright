# Hồ sơ kỹ thuật: `loan.borrow.refund.line`

Mô tả: Loan Borrow Refund Line  
Loại: model  
Kế thừa: `abstract.loan.refund`  
Thuộc tính: _description=Loan Borrow Refund Line

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_borrow_refund_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.borrow.disbursement | xb_loan_management:9 | - |
| - | `order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.order_id` | - | xb_loan_management:11 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.currency_id` | - | xb_loan_management:12 | - |
| Payment Matches | `payment_match_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | loan.borrow.refund.payment.match | xb_loan_management:13 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_ids` (lưu) | loan.refund.payment | xb_loan_management:14 | - |
| Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_ids` (lưu) | account.move | xb_loan_management:18 | - |
| - | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.partner_id` | - | xb_loan_management:22 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.company_id` | - | xb_loan_management:23 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.journal_id` | - | xb_loan_management:24 | - |
| - | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.account_id` | - | xb_loan_management:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | related | order_id.account_id | - |
| `company_id` | related | order_id.company_id | - |
| `currency_id` | related | disbursement_id.currency_id | - |
| `journal_id` | related | order_id.journal_id | - |
| `order_id` | related | disbursement_id.order_id | - |
| `partner_id` | related | order_id.partner_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_payment_match_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_refund_line.py:33 | Không | - | - | - | - | - | - | - |

### `_get_refund_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_refund_line.py:30 | Không | - | - | - | - | - | - | - |

### `_get_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_refund_line.py:27 | Không | - | - | - | - | - | - | số CT loan.borrowing.refund |

### `action_re_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_refund_line.py:36 | Có | 0/2 | state | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_borrowing_refund_line_action | Borrowing Loan Refund | tree,pivot,form | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_borrowing_refund_line_menu | Principal Refunds | loan_borrowing_order_main_menu | - | xb_loan_management |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_loan_borrow_refund_line_multi_comp | Loan Borrow Refund Line multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| loan.borrowing.refund | Borrowing Loan Refund Sequence | BLR | 5 | - | xb_loan_management |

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
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:14 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:18 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:22 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:23 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:24 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_refund_line.py:25 | Trường account_id không có trên view nào đã quét |
