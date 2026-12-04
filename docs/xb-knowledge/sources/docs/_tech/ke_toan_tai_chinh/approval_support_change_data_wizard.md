# Hồ sơ kỹ thuật: `approval.support.change.data.wizard`

Mô tả: Approval Support Change Data Wizard  
Loại: transient  
Thuộc tính: _description=Approval Support Change Data Wizard

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_approval_support_change_data | Tùy chỉnh Xboss | define | wizard/approval_support_change_data_wizard.py:5 |
| hotfix_approval_support_change_data_2 | Tùy chỉnh Xboss | extend | wizard/approval_support_change_data_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | approval.support.change.data.wizard.line | hotfix_approval_support_change_data:9 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Apply | `action_apply` | object | - | - | - | hotfix_approval_support_change_data |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | wizard/approval_support_change_data_wizard.py:11 | Không | - | allocate, amount, apr_move_line_ids, company_id, currency_id, date, date_return, move_line_id, move_line_ids, name, ref, residual_amount | - | - | - | - | - |
| 2 | hotfix_approval_support_change_data_2 | Tùy chỉnh Xboss | wizard/approval_support_change_data_wizard.py:8 | Không | - | allocate, amount, apr_move_line_ids, company_id, currency_id, date, date_return, move_line_id, move_line_ids, name, ref, residual_amount | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| approval_support_change_data_wizard_action | Approval Support Change Data Wizard | form | - | - | hotfix_approval_support_change_data |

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
| `hotfix_approval_support_change_data.approval_support_change_data` | RWCD | hotfix_approval_support_change_data |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hotfix_approval_support_change_data.approval_support_change_data` | Approval Support Change Data | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_approval_support_change_data_2/wizard/approval_support_change_data_wizard.py:8 action_apply | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
