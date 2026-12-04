# Hồ sơ kỹ thuật: `payslip.personal.income.tax.analysis`

Mô tả: Payslip Personal Income Tax Analysis  
Loại: model  
Thuộc tính: _description=Payslip Personal Income Tax Analysis, _auto=False, _rec_name=personal_tax_policy, _order=date asc

## Số liệu

- Trường: 14 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | report/payslip_personal_income_tax_analysis.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_payroll:12 | - |
| Badge ID | `barcode` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:13 | - |
| Tax Policy | `personal_tax_policy` | Selection | Tùy chỉnh Xboss | - | True | - | - | `hr_contract.TAX_POLICY` | xb_hr_payroll:14 | - |
| Tax Computation Base | `base` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:15 | - |
| Taxed Income | `upper_base` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:16 | - |
| Average Rate (%) | `rate` | Float | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:17 | - |
| Tax Amount | `tax_amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:18 | - |
| Gross Salary | `gross_salary` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:19 | - |
| Personal Tax Rule | `personal_tax_rule_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | personal.tax.rule | xb_hr_payroll:20 | - |
| Payslip | `slip_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.payslip | xb_hr_payroll:21 | - |
| Tax Escalation | `personal_tax_rule_escalation_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | personal.tax.rule.escalation | xb_hr_payroll:22 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_payroll:23 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `draft` = Draft; `verified` = Verified | xb_hr_payroll:24 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_hr_payroll:25 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/payslip_personal_income_tax_analysis.py:27 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | report/payslip_personal_income_tax_analysis.py:83 | Không | - | - | - | 1 | - | - | gọi _query |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_payslip_personal_income_tax_analysis | Payslip Personal Income Tax Analysis | graph,pivot | [] | {'search_default_ftr_verified':1} | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_payslip_personal_income_tax_analysis | Personal Income Tax Analysis | - | base.group_user | xb_hr_payroll |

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
| payslip_personal_income_tax_analysis_hr_payroll_user | Personal Income Tax Analysis | [('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| payslip_personal_income_tax_analysis_team_leader | Personal Income Tax Analysis - Team Leader | [             	'\|',             	('employee_id', 'in', (user.employee_id.subordinate_ids \| user.employee_ids.subordinate_ids).ids),             	('employee_id.department_id.manager_id.user_id', '=', | ['xb_hr_payroll.group_hr_payroll_team_leader'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| payslip_personal_income_tax_analysis_officer | Officer - All Income Tax Analysis | [(1, '=', 1)] | ['xb_hr_payroll.group_hr_payroll_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_payroll |
| payslip_personal_income_tax_analysis_comp_rule | Payslip Personal Income Tax Analysis multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_payroll.group_hr_payroll_team_leader` | Team Leader | base.group_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:83 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:16 | Trường upper_base không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:17 | Trường rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:19 | Trường gross_salary không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:20 | Trường personal_tax_rule_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:22 | Trường personal_tax_rule_escalation_id không có trên view nào đã quét |
