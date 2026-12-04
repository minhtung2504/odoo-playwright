# Hồ sơ kỹ thuật: `re.loan.bank.advice.line`

Loại: model  

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 23 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 2, 'Trung bình': 0, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_extend | Tùy chỉnh Xboss | extend | models/re_loan_bank_advice.py:62 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Interest date | `interest_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:65 | - |
| Principal | `amount_principal` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:66 | - |
| Interest | `amount_interest` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:67 | - |
| Bank account number | `bank_account_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:68 | - |
| Bank account | `partner_bank_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner.bank | xb_loan_extend:69 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_loan_extend:72 | - |
| Internal note | `internal_note` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:75 | - |
| Use imported principal and interest | `split_from_import` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:76 | - |
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_loan_extend:80 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payment_linked_once` | payment_id | Payment %s is already linked to another advice line. | xb_loan_extend/models/re_loan_bank_advice.py:161 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_allocate_imported_split`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:187 | Không | - | - | - | - | - | Note %(n)s has no interest period for interest date %(d)s.; Note %s: principal and interest must be a positive total. | - |

### `_allocate_to_interest_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:173 | Có | 3/0 | - | - | - | - | - | gọi _allocate_imported_split |

### `_check_payment_linked_once`
Decorator: `api.constrains('payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:161 | Không | - | - | - | - | - | Payment %s is already linked to another advice line. | - |

### `_compute_stats`
Decorator: `api.depends('repayment_ids.amount_total', 'repayment_ids.amount_principal', 'repayment_ids.amount_interest', 'amount', 'amount_net_off', 'amount_principal', 'amount_interest', 'payment_id', 'payment_id.state', 'payment_id.amount', 'child_line_ids.amount', 'child_line_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:212 | Không | - | - | - | - | - | - | - |

### `_xb_amount_matches_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:317 | Không | - | - | - | - | - | - | - |

### `_xb_create_loan_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:450 | Không | - | payment_id | tạo account.payment | - | - | Note %s has no counterparty, so the payment cannot be created.; No bank journal for account number %s.; Journal %s has no outbound payment method.; Journal %s has no default cash account, so the credi | gọi _xb_payment_line_commands |

### `_xb_disbursement_cash_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:386 | Không | - | - | - | - | - | - | gọi _xb_payment_cash_account,_xb_payments_of |

### `_xb_disbursement_payment_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:404 | Không | - | - | - | - | - | - | gọi _xb_disbursement_cash_account,_xb_match_principal_disbursement |

### `_xb_disbursements_with_posted_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:303 | Không | - | - | - | - | - | - | gọi _xb_payments_of |

### `_xb_live_lines_by_internal_note`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:116 | Không | - | - | - | 1 | - | - | - |

### `_xb_match_principal_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:323 | Không | - | - | - | - | - | - | gọi _xb_amount_matches_disbursement,_xb_disbursements_with_posted_payment,_xb_same_cash_account,_xb_text_hits_disbursement |

### `_xb_payment_cash_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:369 | Không | - | - | - | - | - | - | - |

### `_xb_payment_line_commands`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:432 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi _xb_payment_line_vals,_xb_payment_project,_xb_principal_account,_xb_project_analytic_distribution |

### `_xb_payment_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:280 | Không | - | - | - | - | - | - | - |

### `_xb_payment_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:255 | Không | - | - | - | - | - | - | gọi _xb_source_project |

### `_xb_payments_of`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:293 | Không | - | - | - | - | - | - | - |

### `_xb_principal_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:415 | Không | - | - | - | - | - | - | gọi _xb_disbursement_payment_account |

### `_xb_project_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:260 | Không | - | - | - | - | - | - | - |

### `_xb_same_cash_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:358 | Không | - | - | - | - | - | - | gọi _xb_disbursement_cash_account |

### `_xb_source_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:244 | Không | - | - | - | - | - | - | - |

### `_xb_text_hits_disbursement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:309 | Không | - | - | - | - | - | - | - |

### `action_link_existing_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:146 | Không | - | - | - | - | - | - | mở re.loan.link.payment.wizard |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:83 | Không | - | - | - | 2 | - | Cannot lock internal notes because these notes are already used on more than one open advice: %s. Cancel the extra advices, then upgrade the module again. | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_loan_extend/models/re_loan_bank_advice.py:83 init | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_loan_extend/models/re_loan_bank_advice.py:116 _xb_live_lines_by_internal_note | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:65 | Trường interest_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:66 | Trường amount_principal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:67 | Trường amount_interest không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:68 | Trường bank_account_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:69 | Trường partner_bank_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:72 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:75 | Trường internal_note không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:76 | Trường split_from_import không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_bank_advice.py:80 | Trường payment_id không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account
