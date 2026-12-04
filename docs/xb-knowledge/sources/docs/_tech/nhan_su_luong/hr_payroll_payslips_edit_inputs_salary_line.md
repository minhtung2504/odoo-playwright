# Hồ sơ kỹ thuật: `hr.payroll.payslips.edit.inputs.salary.line`

Mô tả: HR Payslips Edit Inputs Salary Line  
Loại: transient  
Thuộc tính: _description=HR Payslips Edit Inputs Salary Line

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/hr_payroll_payslips_edit_inputs_salary.py:45 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Wizard | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.payslips.edit.inputs.salary | xb_hr_payroll:49 | - |
| Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `wizard_id.struct_id` | - | xb_hr_payroll:50 | - |
| Salary Rule | `salary_rule_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule | xb_hr_payroll:51 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:52 | - |
| Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:53 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `struct_id` | related | wizard_id.struct_id | - |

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
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_payroll/wizard/hr_payroll_payslips_edit_inputs_salary.py:49 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/wizard/hr_payroll_payslips_edit_inputs_salary.py:50 | Trường struct_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/wizard/hr_payroll_payslips_edit_inputs_salary.py:51 | Trường salary_rule_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/wizard/hr_payroll_payslips_edit_inputs_salary.py:52 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/wizard/hr_payroll_payslips_edit_inputs_salary.py:53 | Trường description không có trên view nào đã quét |
