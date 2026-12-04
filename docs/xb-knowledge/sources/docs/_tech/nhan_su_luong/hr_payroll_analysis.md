# Hồ sơ kỹ thuật: `hr.payroll.analysis`

Mô tả: Payroll Analysis  
Loại: model  
Thuộc tính: _description=Payroll Analysis, _order=date_to desc, date_from desc, _auto=False

## Số liệu

- Trường: 21 (Xboss 21, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | report/hr_payroll_analysis.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Date Confirmed | `date_confirmed` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:10 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:11 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:12 | - |
| Date Created | `date_create` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:13 | - |
| Payslip | `slip_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.payslip | xb_hr_payroll:14 | - |
| Contribution Register | `register_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.contribution.register | xb_hr_payroll:15 | - |
| Salary Rule | `salary_rule_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.salary.rule | xb_hr_payroll:16 | - |
| Salary Rule Name | `salary_rule_name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:17 | - |
| Salary Structure | `struct_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.payroll.structure | xb_hr_payroll:18 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule.category | xb_hr_payroll:19 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_payroll:20 | - |
| Badge ID | `barcode` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:21 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.department | xb_hr_payroll:22 | - |
| Job Position | `job_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.job | xb_hr_payroll:23 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:24 | - |
| Company Cost | `company_cost` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:25 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_hr_payroll:26 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | - | `draft` = Draft; `verify` = Waiting; `done` = Done; `cancel` = Cancelled | xb_hr_payroll:27 | - |
| 13th-Month Pay | `thirteen_month_pay` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:33 | - |
| Rules Appear on Payslip | `rule_appears_on_payslip` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:34 | - |
| Contribution Register Category | `contribution_register_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.contribution.category | xb_hr_payroll:35 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_analysis.py:68 | Không | - | - | - | - | - | - | - |

### `_join`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_analysis.py:75 | Không | - | - | - | - | - | - | - |

### `_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_analysis.py:37 | Không | - | - | - | - | - | - | - |

### `_where`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_analysis.py:88 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/hr_payroll_analysis.py:95 | Không | - | - | - | 1 | - | - | gọi _from,_join,_select,_where |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_payroll_analysis | Payroll Analysis | pivot,graph | - | {'search_default_state_verify':1,'search_default_state_done':1,'search_default_no_misc_categ':1,'search_default_year':1} | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_menu_hr_payslip_line_analysis | Payroll Analysis | - | xb_hr_payroll.group_hr_payroll_team_leader | xb_hr_payroll |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_payroll_analysis_team_leader_rule | HR Payroll Analysis - Team Leader | [             	'\|',             	('employee_id', 'in', (user.employee_id.subordinate_ids \| user.employee_ids.subordinate_ids).ids),             	('employee_id.department_id.manager_id.user_id', '=', | ['xb_hr_payroll.group_hr_payroll_team_leader'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| hr_payroll_analysis_payroll_officer_rule | Officer - Payroll Analysis | [(1,'=',1)] | ['xb_hr_payroll.group_hr_payroll_user'] | - | xb_hr_payroll |
| hr_payroll_analysis_comp_rule | HR Payroll Analysis multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_team_leader` | R--- | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_team_leader` | Team Leader | base.group_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_payroll/report/hr_payroll_analysis.py:95 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_hr_payroll/report/hr_payroll_analysis.py:17 | Trường salary_rule_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/hr_payroll_analysis.py:18 | Trường struct_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/hr_payroll_analysis.py:33 | Trường thirteen_month_pay không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/hr_payroll_analysis.py:34 | Trường rule_appears_on_payslip không có trên view nào đã quét |
