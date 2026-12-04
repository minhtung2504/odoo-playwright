# Hồ sơ kỹ thuật: `hr.employee.skill.report`

Mô tả: Employee Skill Report  
Thuộc tính: _auto=False, _description=Employee Skill Report, _order=employee_id, skill_id, expectation DESC, level_progress DESC

## Số liệu

- Trường: 24 (Xboss 15, chuẩn bị sửa 7)
- Hàm: 2 (ghi đè hàm chuẩn 1, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 2, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | report/hr_employee_skill_report.py:5 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | report/hr_employee_skill_report.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `id` | Id | Chuẩn Odoo | - | - | - | - | - | hr_skills:11 | - |
| Employee | `employee_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | hr.employee | hr_skills:13 | xb_hr_skill_framework |
| Company | `company_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | res.company | hr_skills:14 | xb_hr_skill_framework |
| Department | `department_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | hr.department | hr_skills:15 | xb_hr_skill_framework |
| Skill | `skill_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | hr.skill | hr_skills:17 | xb_hr_skill_framework |
| Skill Type | `skill_type_id` | Many2one | Chuẩn bị ghi đè | - | True | - | - | hr.skill.type | hr_skills:18 | xb_hr_skill_framework |
| - | `skill_level` | Char | Chuẩn bị ghi đè | - | True | - | - | - | hr_skills:19 | xb_hr_skill_framework |
| Skill Level Progress | `level_progress` | Float | Chuẩn bị ghi đè | - | True | - | - | - | hr_skills:20 | xb_hr_skill_framework |
| Job Position | `job_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.job | xb_hr_skill_framework:22 | - |
| Grade | `grade_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee.grade | xb_hr_skill_framework:24 | - |
| Role | `role_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.role | xb_hr_skill_framework:26 | - |
| Expectation | `expectation` | Selection | Tùy chỉnh Xboss | - | True | - | - | `required` = Required; `preferred` = Preferred | xb_hr_skill_framework:28 | - |
| Current Rank | `rank_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.rank | xb_hr_skill_framework:33 | - |
| Current Skill Level | `skill_level_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.skill.level | xb_hr_skill_framework:35 | - |
| Required Skill Level | `requied_skill_level_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.skill.level | xb_hr_skill_framework:38 | - |
| Current Rank Skill Description | `rank_skill_description` | Html | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:44 | - |
| Skill Progress | `skill_progress` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:45 | - |
| Required Skill Progress | `required_skill_progress` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:49 | - |
| Next Rank | `next_rank_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.rank | xb_hr_skill_framework:55 | - |
| Next Skill Level | `next_skill_level_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.skill.level | xb_hr_skill_framework:57 | - |
| Next Skill Level Progress | `next_level_progress` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:60 | - |
| Next Rank Skill Description | `next_rank_skill_description` | Html | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:62 | - |
| Next Skill Progress | `next_skill_progress` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_skill_framework:63 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `display_name` | related | employee_id.name | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | report/hr_employee_skill_report.py:22 | Không | - | - | - | 1 | - | - | - |
| 2 | xb_hr_skill_framework | Tùy chỉnh Xboss | report/hr_employee_skill_report.py:239 | Không | - | - | - | 1 | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _query |

### `_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | report/hr_employee_skill_report.py:68 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_employee_skill_report_action | Employee Skills | tree,pivot | - | {             'search_default_employee': 1,             'search_default_employees_with_skills': 1,         } | hr_skills |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_employee_skill_report_menu | Skills | hr.hr_menu_hr_reports | - | hr_skills |
| menu_hr_employee_skill_report | Passed and Failed | menu_reporting | - | xb_hr_skill_framework |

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
| hr_employee_skill_report_multicompany | Employee Skill Report: Multi-Company Rule | [('company_id', 'in', company_ids + [False])] | - | - | hr_skills |
| skill_report_personal_rule | Skills Report - Personal | [('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_skill_framework |
| skill_report_skill_officer_rule | Skills Report - Skill Officer | ['\|', 				('employee_id.parent_ids', 'in', (user.employee_id \| user.employee_ids).ids), 				('employee_id.department_id.manager_id', 'in', (user.employee_id \| user.employee_ids).ids) 				] | ['xb_hr_skill_framework.group_skill_officer'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_skill_framework |
| skill_report_hr_officer_rule | Skills Report - HR Officer (All Report) | [(1, '=', 1)] | ['hr.group_hr_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_skill_framework |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | R--- | hr_skills |
| `base.group_user` | R--- | xb_hr_skill_framework |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `xb_hr_skill_framework.group_skill_officer` | Officer Settings Skill Framework | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_skill_framework/report/hr_employee_skill_report.py:239 init | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_hr_skill_framework/report/hr_employee_skill_report.py:239 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_hr_skill_framework/report/hr_employee_skill_report.py:24 | Trường grade_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/report/hr_employee_skill_report.py:26 | Trường role_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/report/hr_employee_skill_report.py:28 | Trường expectation không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/report/hr_employee_skill_report.py:49 | Trường required_skill_progress không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/report/hr_employee_skill_report.py:63 | Trường next_skill_progress không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_skill_framework/report/hr_employee_skill_report.py:239 init | Ghi đè hàm chuẩn Odoo |
