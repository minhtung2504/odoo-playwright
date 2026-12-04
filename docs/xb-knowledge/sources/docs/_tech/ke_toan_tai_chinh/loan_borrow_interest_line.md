# Hồ sơ kỹ thuật: `loan.borrow.interest.line`

Mô tả: Loan Borrow Interest Line  
Loại: model  
Kế thừa: `abstract.loan.interest`  
Thuộc tính: _description=Loan Borrow Interest Line

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_borrow_interest_line.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.borrow.disbursement | xb_loan_management:10 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.company_id` | - | xb_loan_management:12 | - |
| Disbursement Status | `disbursement_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.state` | - | xb_loan_management:13 | - |
| - | `order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.order_id` | - | xb_loan_management:14 | - |
| - | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.partner_id` | - | xb_loan_management:15 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `disbursement_id.currency_id` | - | xb_loan_management:16 | - |
| Bill Lines | `invoice_line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.move.line | xb_loan_management:17 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoices` (lưu) | account.move | xb_loan_management:18 | - |
| Billed Amount | `invoiced_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoiced_amount` (lưu) | - | xb_loan_management:21 | - |
| To Bill Amount | `to_invoice_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_invoice_amount` (lưu) | - | xb_loan_management:22 | - |
| Fully Billed | `fully_invoiced` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:23 | - |
| - | `date_from` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_date_from` (lưu) | - | xb_loan_management:29 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | disbursement_id.company_id | - |
| `currency_id` | related | disbursement_id.currency_id | - |
| `date_from` | compute | ['disbursement_id'] | xb_loan_management |
| `disbursement_state` | related | disbursement_id.state | - |
| `order_id` | related | disbursement_id.order_id | - |
| `partner_id` | related | disbursement_id.partner_id | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `date_from` | `_compute_date_from` | Có | disbursement_id | xb_loan_management/models/loan_borrow_interest_line.py:32 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_date_from`
Decorator: `api.depends('disbursement_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:32 | Không | - | date_from | - | - | - | - | - |

### `_get_interest_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:39 | Không | - | - | - | - | - | Please define expense account for this product: "%s" (id:%d) - or for its category: "%s". | - |

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:57 | Không | - | - | - | - | - | - | - |

### `_get_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:54 | Không | - | - | - | - | - | - | - |

### `_get_invoicing_wizard_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:51 | Không | - | - | - | - | - | - | - |

### `_get_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_borrow_interest_line.py:36 | Không | - | - | - | - | - | - | số CT loan.borrow.interest |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_borrowing_interest_line_action | Loan Borrow Interest | tree,pivot,form | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_borrowing_interest_line_menu | Interests | loan_borrowing_order_main_menu | - | xb_loan_management |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_loan_borrowing_interest_confirm | Interest Immediate Confirm | code | model_loan_borrow_interest_line | xb_loan_management |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_loan_borrow_interest_line_multi_comp | Loan Borrow Interest Line multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| loan.borrow.interest | Borrowing Loan Interest Sequence | BLI | 5 | - | xb_loan_management |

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
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:12 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:15 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:18 | Trường invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:21 | Trường invoiced_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:22 | Trường to_invoice_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:23 | Trường fully_invoiced không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_borrow_interest_line.py:29 | Trường date_from không có trên view nào đã quét |
