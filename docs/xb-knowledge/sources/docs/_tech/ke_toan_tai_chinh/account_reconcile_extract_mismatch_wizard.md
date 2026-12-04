# Hồ sơ kỹ thuật: `account.reconcile.extract.mismatch.wizard`

Mô tả: Confirm reconciliation when extract labels mismatch  
Loại: transient  
Thuộc tính: _description=Confirm reconciliation when extract labels mismatch

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | define | wizard/reconcile_mismatch_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `statement_line_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.bank.statement.line | xb_account_reconciliation_extract:9 | - |
| - | `warning_message` | Text | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_reconciliation_extract:14 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Validate anyway | `action_confirm` | object | - | - | - | xb_account_reconciliation_extract |
| Cancel | `action_cancel` | object | - | - | - | xb_account_reconciliation_extract |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | wizard/reconcile_mismatch_wizard.py:23 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | wizard/reconcile_mismatch_wizard.py:16 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |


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
| `account.group_account_user` | RWCD | xb_account_reconciliation_extract |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_account_reconciliation_extract/wizard/reconcile_mismatch_wizard_views.xml view_account_reconcile_extract_mismatch_wizard | Nút Validate anyway (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_reconciliation_extract/wizard/reconcile_mismatch_wizard_views.xml view_account_reconcile_extract_mismatch_wizard | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
