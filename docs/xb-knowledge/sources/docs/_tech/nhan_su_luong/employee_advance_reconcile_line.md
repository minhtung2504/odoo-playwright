# Hồ sơ kỹ thuật: `employee.advance.reconcile.line`

Mô tả: HR Employee Advance Reconcile Line  
Loại: model  
Thuộc tính: _description=HR Employee Advance Reconcile Line

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 8, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_employee_advance | Tùy chỉnh Xboss | define | models/employee_advance_reconcile_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reconcile | `reconcile_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.advance.reconcile | xb_hr_employee_advance:8 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_employee_advance:10 | - |
| Journal Item | `move_line_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.move.line | xb_hr_employee_advance:11 | - |
| Account | `account_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.account | xb_hr_employee_advance:13 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_employee_advance:15 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_employee_advance:16 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | True | True | - | - | `db` = Debit; `cr` = Credit | xb_hr_employee_advance:17 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `reconcile_id.company_id` | res.company | xb_hr_employee_advance:21 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | reconcile_id.company_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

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
| `group_employee_advance_user` | RWCD | xb_hr_employee_advance |
| `account.group_account_user` | RWCD | xb_hr_employee_advance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_hr_employee_advance.group_employee_advance_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:8 | Trường reconcile_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:10 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:11 | Trường move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:13 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:15 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:16 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:17 | Trường type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/employee_advance_reconcile_line.py:21 | Trường company_id không có trên view nào đã quét |
