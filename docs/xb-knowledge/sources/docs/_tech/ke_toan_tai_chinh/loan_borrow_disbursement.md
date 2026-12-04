# Hồ sơ kỹ thuật: `loan.borrow.disbursement`

Mô tả: Disbursement Plan Line  
Loại: model  
Kế thừa: `abstract.loan.disbursement`  
Thuộc tính: _description=Disbursement Plan Line

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_borrow_disbursement.py:4 |
| xb_loan_history | Tùy chỉnh Xboss | extend | models/loan_borrow_disbursement.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.partner_id` | - | xb_loan_management:10 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | - | xb_loan_management:11 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.company_id` | - | xb_loan_management:12 | - |
| - | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.account_id` | - | xb_loan_management:13 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.journal_id` | - | xb_loan_management:14 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_ids` (lưu) | loan.disbursement.payment | xb_loan_management:15 | - |
| Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_ids` (lưu) | account.move | xb_loan_management:19 | - |
| Contract | `order_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.borrowing.order | xb_loan_management:25 | - |
| Refunds | `refund_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.refund.line | xb_loan_management:28 | - |
| Interests | `interest_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.interest.line | xb_loan_management:34 | - |
| Payment Matches | `payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.disbursement.payment.match | xb_loan_management:39 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | related | order_id.account_id | - |
| `company_id` | related | order_id.company_id | - |
| `currency_id` | related | order_id.currency_id | - |
| `journal_id` | related | order_id.journal_id | - |
| `move_ids` | compute | ['payment_ids.move_id'] | xb_loan_management |
| `partner_id` | related | order_id.partner_id | - |
| `payment_ids` | compute | ['payment_match_ids.payment_id'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `payment_ids` | `_compute_payment_ids` | Có | payment_match_ids.payment_id | xb_loan_management/models/loan_borrow_disbursement.py:48 |
| `move_ids` | `_compute_move_ids` | Có | payment_ids.move_id | xb_loan_management/models/loan_borrow_disbursement.py:53 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_loan_amount` | order_id, amount | - | xb_loan_management/models/loan_borrow_disbursement.py:44 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_loan_amount`
Decorator: `api.constrains('order_id', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:44 | Không | - | - | - | - | - | - | - |

### `_compute_move_ids`
Decorator: `api.depends('payment_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:53 | Không | - | move_ids | - | - | - | - | - |

### `_compute_payment_ids`
Decorator: `api.depends('payment_match_ids.payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:48 | Không | - | payment_ids | - | - | - | - | - |

### `_get_disbursement_payment_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:69 | Không | - | - | - | - | - | - | - |

### `_get_loan_interest_line_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:63 | Không | - | - | - | - | - | - | - |

### `_get_payment_match_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:66 | Không | - | - | - | - | - | - | - |

### `_get_refund_line_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:60 | Không | - | - | - | - | - | - | - |

### `_get_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:57 | Không | - | - | - | - | - | - | số CT loan.borrowing.disbursement |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_history | Tùy chỉnh Xboss | models/loan_borrow_disbursement.py:8 | Có | 0/3 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_borrowing_disbursement_action | Disbursements | tree,form,pivot,graph,calendar | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_borrowing_disbursement_plan | Disbursements | loan_borrowing_order_main_menu | - | xb_loan_management |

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
| rule_loan_borrow_disbursement_multi_comp | Loan Borrow Disbursement multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| loan.borrowing.disbursement | Borrowing Loan Disbursement Sequence | BLD | 5 | - | xb_loan_management |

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
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_disbursement.py:10 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_disbursement.py:12 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_disbursement.py:13 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_disbursement.py:15 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_disbursement.py:19 | Trường move_ids không có trên view nào đã quét |
