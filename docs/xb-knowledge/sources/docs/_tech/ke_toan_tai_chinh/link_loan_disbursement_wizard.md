# Hồ sơ kỹ thuật: `link.loan.disbursement.wizard`

Mô tả: Link an existing loan disbursement  
Loại: transient  
Thuộc tính: _description=Link an existing loan disbursement

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_approval_loan | Tùy chỉnh Xboss | define | wizard/link_loan_disbursement_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `allocation_line_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.payment.allocation.line | xb_account_approval_loan:9 | - |
| - | `loan_note_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.loan_note_id` | - | xb_account_approval_loan:14 | - |
| Payee | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_partner_id` | res.partner | xb_account_approval_loan:18 | - |
| Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | re.loan.note.disbursement | xb_account_approval_loan:23 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `loan_note_id` | related | allocation_line_id.loan_note_id | - |
| `partner_id` | compute | ['allocation_line_id', 'allocation_line_id.partner_id'] | xb_account_approval_loan |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `partner_id` | `_compute_partner_id` | Không | allocation_line_id, allocation_line_id.partner_id | xb_account_approval_loan/wizard/link_loan_disbursement_wizard.py:36 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Add | `action_confirm` | object | - | - | - | xb_account_approval_loan |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_partner_id`
Decorator: `api.depends('allocation_line_id', 'allocation_line_id.partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | wizard/link_loan_disbursement_wizard.py:36 | Không | - | partner_id | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | wizard/link_loan_disbursement_wizard.py:41 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |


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
| `re_loan.group_loan_user` | RWCD | xb_account_approval_loan |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_account_approval_loan/wizard/link_loan_disbursement_wizard_views.xml view_link_loan_disbursement_wizard_form | Nút Add (action_confirm) không giới hạn nhóm trên view |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier
