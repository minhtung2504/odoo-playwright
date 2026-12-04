# Hồ sơ kỹ thuật: `payslip.lines.contribution.register`

Mô tả: Payslip Lines by Contribution Registers  
Loại: transient  
Thuộc tính: _description=Payslip Lines by Contribution Registers

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/hr_payroll_contribution_register_report.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | - | datetime.now().strftime('%Y-%m-01') | - | - | xb_hr_payroll:10 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | - | str(datetime.now() + relativedelta.relativedelta(months=+1, day=1, days=-1))[:10] | - | - | xb_hr_payroll:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `date_from` | field_default | datetime.now().strftime('%Y-%m-01') | xb_hr_payroll |
| `date_to` | field_default | str(datetime.now() + relativedelta.relativedelta(months=+1, day=1, days=-1))[:10] | xb_hr_payroll |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Print | `print_report` | object | - | - | - | xb_hr_payroll |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/hr_payroll_contribution_register_report.py:15 | Không | - | - | - | - | - | - | ref xb_hr_payroll.action_contribution_register |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_payslip_lines_contribution_register | PaySlip Lines By Contribution Register | form | - | - | xb_hr_payroll |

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
| env_ref | Trung bình | xb_hr_payroll/wizard/hr_payroll_contribution_register_report.py:15 print_report | Tham chiếu cứng: xb_hr_payroll.action_contribution_register |
