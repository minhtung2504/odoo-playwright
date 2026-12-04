# Hồ sơ kỹ thuật: `re.loan.link.payment.wizard`

Mô tả: Link an existing outgoing payment to a bank advice  
Loại: transient  
Thuộc tính: _description=Link an existing outgoing payment to a bank advice

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_extend | Tùy chỉnh Xboss | define | wizards/re_loan_link_payment_wizard.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Advice | `advice_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | re.loan.bank.advice | xb_loan_extend:10 | - |
| Advice line | `line_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | re.loan.bank.advice.line | xb_loan_extend:12 | - |
| - | `allowed_payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_allowed_payment_ids` | account.payment | xb_loan_extend:15 | - |
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.payment | xb_loan_extend:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allowed_payment_ids` | compute | ['line_id', 'line_id.note_id', 'line_id.note_id.partner_id', 'line_id.note_id.currency_id', 'line_id.note_id.company_id', 'line_id.note_id.disbursement_ids.project_id', 'line_id.note_id.disbursement_i | xb_loan_extend |
| `payment_id` | onchange | ['line_id'] | xb_loan_extend _onchange_line_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_line_id` | line_id | payment_id | xb_loan_extend/wizards/re_loan_link_payment_wizard.py:75 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `allowed_payment_ids` | `_compute_allowed_payment_ids` | Không | line_id, line_id.note_id, line_id.note_id.partner_id, line_id.note_id.currency_id, line_id.note_id.company_id, line_id.note_id.disbursement_ids.project_id, line_id.note_id.disbursement_ids.state | xb_loan_extend/wizards/re_loan_link_payment_wizard.py:27 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Link | `action_apply` | object | - | - | - | xb_loan_extend |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_allowed_payment_ids`
Decorator: `api.depends('line_id', 'line_id.note_id', 'line_id.note_id.partner_id', 'line_id.note_id.currency_id', 'line_id.note_id.company_id', 'line_id.note_id.disbursement_ids.project_id', 'line_id.note_id.disbursement_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_link_payment_wizard.py:27 | Không | - | allowed_payment_ids | - | - | - | - | - |

### `_onchange_line_id`
Decorator: `api.onchange('line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_link_payment_wizard.py:75 | Không | - | payment_id | - | - | - | - | - |

### `_payment_matches_analytics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_link_payment_wizard.py:58 | Không | - | - | - | - | - | - | - |

### `action_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_link_payment_wizard.py:78 | Không | - | payment_id, loan_advice_line_id, loan_note_id | - | - | - | Choose an advice line and a payment.; This advice line is already linked to a payment.; This payment does not match the note.; Payment %s is already linked to another promissory note.; Payment %s is a | message_post; mở ir.actions.act_window_close |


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
| `re_loan.group_loan_user` | RWCD | xb_loan_extend |
| `re_loan.group_loan_manager` | RWCD | xb_loan_extend |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account
