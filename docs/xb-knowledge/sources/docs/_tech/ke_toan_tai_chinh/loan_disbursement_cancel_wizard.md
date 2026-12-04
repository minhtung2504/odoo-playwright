# Hồ sơ kỹ thuật: `loan.disbursement.cancel.wizard`

Mô tả: Cancel loan disbursement  
Loại: transient  
Thuộc tính: _description=Cancel loan disbursement

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_approval_loan | Tùy chỉnh Xboss | define | wizard/cancel_loan_disbursement_wizard.py:6 |
| hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | define | wizard/cancel_loan_disbursement_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | re.loan.note.disbursement | xb_account_approval_loan:10 | hotfix_xb_account_approval_loan |
| Cancellation reason | `cancel_reason` | Text | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_approval_loan:16 | hotfix_xb_account_approval_loan |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm cancellation | `action_confirm` | object | - | - | - | xb_account_approval_loan |
| Confirm cancellation | `action_confirm` | object | - | - | - | hotfix_xb_account_approval_loan |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | wizard/cancel_loan_disbursement_wizard.py:21 | Không | - | - | - | - | - | Enter a cancellation reason. | mở ir.actions.act_window_close |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | wizard/cancel_loan_disbursement_wizard.py:20 | Không | - | - | - | - | - | Enter a cancellation reason. | **ghi đè không super**; mở ir.actions.act_window_close |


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
| `re_loan.group_loan_user` | RWCD | hotfix_xb_account_approval_loan |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_approval_loan/wizard/cancel_loan_disbursement_wizard.py:20 action_confirm | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sensitive_button_no_group | Trung bình | xb_account_approval_loan/wizard/cancel_loan_disbursement_wizard_views.xml view_loan_disbursement_cancel_wizard_form | Nút Confirm cancellation (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hotfix_xb_account_approval_loan/wizard/cancel_loan_disbursement_wizard_views.xml view_loan_disbursement_cancel_wizard_form | Nút Confirm cancellation (action_confirm) không giới hạn nhóm trên view |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier
