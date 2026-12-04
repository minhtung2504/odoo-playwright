# Hồ sơ kỹ thuật: `re.loan.note`

Loại: model  
Thuộc tính: _rec_names_search=['name', 'reference_number']

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 14 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 1 (Xboss 1); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 2, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_loan_reports | Tùy chỉnh Xboss | extend | models/re_loan_note.py:23 |
| xb_loan_extend | Tùy chỉnh Xboss | extend | models/re_loan_note.py:6 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/re_loan_note.py:6 |
| hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/re_loan_note.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | True | / | - | - | xb_loan_extend:15 | - |
| Reference Number | `reference_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:16 | - |
| Loan account | `loan_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_loan_extend:22 | - |
| Disbursements | `disbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_disbursement_count` | - | xb_loan_extend:30 | - |
| Collection lines | `bank_advice_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | re.loan.bank.advice.line | xb_loan_extend:34 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `disbursement_count` | compute | ['disbursement_ids'] | xb_loan_extend |
| `name` | field_default | / | xb_loan_extend |
| `name` | create_override | - | xb_loan_extend |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_disbursement_sum_amount` | disbursement_ids | - | hotfix_xb_account_approval_loan/models/re_loan_note.py:44 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `disbursement_count` | `_compute_disbursement_count` | Không | disbursement_ids | xb_loan_extend/models/re_loan_note.py:82 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_unique_reference_number` | reference_number, partner_id, state | The Bank Reference Number "%(ref)s" already exists for bank "%(bank)s"! | xb_loan_extend/models/re_loan_note.py:134 |
| `_check_maturity_within_contract` | date_maturity, facility_id | - | hotfix_xb_account_approval_loan/models/re_loan_note.py:9 |
| `_check_amount` | amount, state | The note amount cannot be negative. | hotfix_xb_account_approval_loan/models/re_loan_note.py:50 |
| SQL `name_company_unique` | unique(name, company_id) | The Promissory Note number must be unique per company! | xb_loan_extend/models/re_loan_note.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_view_disbursements` | object | disbursement_count == 0 | - | - | xb_loan_extend |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_amounts`
Decorator: `api.depends('amount', 'disbursement_ids.amount', 'disbursement_ids.state', 'repayment_ids.amount_principal', 'repayment_ids.amount_interest')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:55 | Có | 0/1 | - | - | - | - | - | - |
| 2 | xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:30 | Có | 0/1 | - | - | - | - | - | gọi _live_disbursements |
| 3 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:25 | Có | 0/1 | - | - | - | - | - | gọi _live_disbursements |

### `_check_amount`
Decorator: `api.constrains('amount', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:55 | Có | 1/1 | - | - | - | - | The note amount cannot be negative. | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:50 | Có | 1/1 | - | - | - | - | The note amount cannot be negative. | - |

### `_check_maturity_within_contract`
Decorator: `api.constrains('date_maturity', 'facility_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:10 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:9 | Không | - | - | - | - | - | - | - |

### `_live_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:18 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:13 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_onchange_disbursement_sum_amount`
Decorator: `api.onchange('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:49 | Không | - | - | - | - | - | - | gọi _live_disbursements |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/re_loan_note.py:44 | Không | - | - | - | - | - | - | gọi _live_disbursements |

### `_check_unique_reference_number`
Decorator: `api.constrains('reference_number', 'partner_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:134 | Không | - | - | - | - | - | The Bank Reference Number "%(ref)s" already exists for bank "%(bank)s"! | - |

### `_compute_disbursement_count`
Decorator: `api.depends('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:82 | Không | - | disbursement_count | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'reference_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:38 | Không | - | - | - | - | - | - | - |

### `_get_note_sequence`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:152 | Không | - | - | - | - | 1 | - | ref xb_loan_extend.seq_re_loan_note |

### `_xb_loan_account_on_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:100 | Không | - | - | - | - | - | - | - |

### `_xb_remember_loan_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:86 | Không | - | loan_account_id | - | - | - | - | gọi _xb_loan_account_on_payment |

### `action_view_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:112 | Không | - | res_id, view_mode, views | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_note.py:162 | Có | 1/0 | name | tạo ? | - | - | - | gọi _get_note_sequence |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_loan_reports | Tùy chỉnh Xboss | models/re_loan_note.py:26 | Có | 0/10 | data | - | - | - | A cancelled loan note cannot be printed. | - |


## Action mở màn hình

không có

## Menu

không có

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| re_loan_note_bidv_disbursement_action_report | Disbursement Request (BIDV) | controller | re_loan_note_bidv_disbursement_xlsx | - | xb_account_loan_reports |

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
| `hr_expense.group_hr_expense_team_approver` | R--- | xb_account_approval_loan |
| `account.group_account_invoice` | R--- | xb_account_approval_loan |
| `account.group_account_readonly` | R--- | xb_account_approval_loan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `hr_expense.group_hr_expense_team_approver` | Team Approver | base.group_user |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_approval_loan/models/re_loan_note.py:13 _live_disbursements | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_loan_extend/models/re_loan_note.py:152 _get_note_sequence | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_loan_extend/models/re_loan_note.py:152 _get_note_sequence | Tham chiếu cứng: xb_loan_extend.seq_re_loan_note |
| field_not_on_view | Thấp | xb_loan_extend/models/re_loan_note.py:34 | Trường bank_advice_line_ids không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_view_disbursements

- Điểm vào: action_view_disbursements (hàm action_view_disbursements)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_extend (models/re_loan_note.py:112), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_loan_extend (models/re_loan_note.py:162), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _get_note_sequence
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
