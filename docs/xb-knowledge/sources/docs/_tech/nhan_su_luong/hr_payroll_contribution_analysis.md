# Hồ sơ kỹ thuật: `hr.payroll.contribution.analysis`

Mô tả: Payroll Contribution Analysis  
Loại: model  
Thuộc tính: _description=Payroll Contribution Analysis, _order=date_from desc, _auto=False

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | report/hr_payroll_contribution_analysis.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Date To | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:15 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:16 | - |
| Payroll Contribution Register | `payroll_contribution_reg_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.contribution.register | xb_hr_payroll:17 | - |
| Payroll Contribution Register Type | `payroll_contribution_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.payroll.contribution.type | xb_hr_payroll:18 | - |
| Employee Contribution | `employee_contrib_reg_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contribution.register | xb_hr_payroll:19 | - |
| Company Contribution | `company_contrib_reg_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contribution.register | xb_hr_payroll:20 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_payroll:21 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | - | `confirmed` = Confirmed; `suspended` = Suspended; `resumed` = Resumed; `done` = Closed | xb_hr_payroll:22 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:43 | Không | - | - | - | - | - | - | - |

### `_group_by`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:73 | Không | - | - | - | - | - | - | - |

### `_join`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:56 | Không | - | - | - | - | - | - | - |

### `_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:29 | Không | - | - | - | - | - | - | - |

### `_where`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:67 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_contribution_analysis.py:78 | Không | - | - | - | 1 | - | - | gọi _from,_group_by,_join,_select,_where |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_payroll_contribution_analysis | Payroll Contribution Analysis | pivot,graph | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_menu_hr_payroll_contribution_analysis | Payroll Conrtibution Analysis | - | xb_hr_payroll.group_hr_payroll_user | xb_hr_payroll |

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
| `xb_hr_payroll.group_hr_payroll_user` | R--- | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_payroll/report/hr_payroll_contribution_analysis.py:78 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
