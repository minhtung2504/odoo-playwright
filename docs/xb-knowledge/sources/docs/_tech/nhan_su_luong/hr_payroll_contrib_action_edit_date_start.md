# Hồ sơ kỹ thuật: `hr.payroll.contrib.action.edit.date.start`

Mô tả: Edit Date Start of Payroll Contribution History  
Loại: transient  
Thuộc tính: _description=Edit Date Start of Payroll Contribution History

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/hr_payroll_contrib_action_edit_date_start.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payroll Contribution History | `payroll_contribution_history_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.contribution.history | xb_hr_payroll:10 | - |
| New Start Date | `date_start` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_hr_payroll:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `date_start` | field_default | fields.Date.today | xb_hr_payroll |
| `payroll_contribution_history_id` | action_context | active_id | xb_hr_payroll hr_payroll_contrib_action_edit_date_start_action |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | - | - | - | xb_hr_payroll |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contrib_action_edit_date_start.py:14 | Không | - | date_from | - | - | - | The new date must be greater than or equal to the start date of the Payroll Contribution Register `%s` which is '%s' | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_payroll_contrib_action_edit_date_start_action | History Contribution Registers | form | - | {'default_payroll_contribution_history_id': active_id} | xb_hr_payroll |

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
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_hr_payroll/wizard/hr_payroll_contrib_action_edit_date_start_views.xml hr_payroll_contrib_action_edit_date_start_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
