# Hồ sơ kỹ thuật: `loan.disbursement.payment`

Mô tả: Loan Disbursement Payment  
Loại: model  
Kế thừa: `abstract.loan.payment`  
Thuộc tính: _description=Loan Disbursement Payment

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 10 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_disbursement_payment.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `matched_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_matched_amount` (lưu) | - | xb_loan_management:11 | - |
| - | `loan_lend_disbursement_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.lend.disbursement.payment.match | xb_loan_management:12 | - |
| - | `loan_borrow_disbursement_payment_match_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.disbursement.payment.match | xb_loan_management:13 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `journal_id.company_id` | - | xb_loan_management:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | journal_id.company_id | - |
| `matched_amount` | compute | ['payment_type', 'loan_lend_disbursement_payment_match_ids.matched_amount', 'loan_borrow_disbursement_payment_match_ids.matched_amount'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `matched_amount` | `_compute_matched_amount` | Có | payment_type, loan_lend_disbursement_payment_match_ids.matched_amount, loan_borrow_disbursement_payment_match_ids.matched_amount | xb_loan_management/models/loan_disbursement_payment.py:20 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_matched_amount`
Decorator: `api.depends('payment_type', 'loan_lend_disbursement_payment_match_ids.matched_amount', 'loan_borrow_disbursement_payment_match_ids.matched_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:20 | Không | - | matched_amount | - | - | - | - | gọi _get_disbursement_payment_matches |

### `_create_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:43 | Không | - | - | tạo account.payment | - | - | Payments that are not fully matched with disbursements may not be able to get posted.; No disbursement found for payment journal entry creation. Please try to match the payment with disbursement(s) fi | gọi _get_disbursements |

### `_get_disbursement_payment_matches`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:28 | Không | - | - | - | - | - | - | - |

### `_get_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:36 | Không | - | - | - | - | - | - | gọi _get_disbursement_payment_matches |

### `_get_loan_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:40 | Không | - | - | - | - | - | - | gọi _get_disbursements |

### `_get_not_match_err_msg`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:55 | Không | - | - | - | - | - | - | - |

### `_match_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:51 | Không | - | - | - | - | - | - | - |

### `_prepare_acc_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:59 | Có | 0/10 | - | - | - | - | - | gọi _get_disbursement_payment_matches |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:175 | Có | 0/2 | - | - | - | - | - | - |

### `action_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_disbursement_payment.py:166 | Có | 1/0 | - | - | - | - | - | gọi _get_disbursements |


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
| field_not_on_view | Thấp | xb_loan_management/models/loan_disbursement_payment.py:14 | Trường company_id không có trên view nào đã quét |
