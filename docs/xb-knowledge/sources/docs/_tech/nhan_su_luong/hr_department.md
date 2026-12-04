# Hồ sơ kỹ thuật: `hr.department`

Mô tả: Department  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Department, _order=sequence,name, _rec_name=name, _parent_store=True

## Số liệu

- Trường: 48 (Xboss 29, chuẩn bị sửa 0)
- Hàm: 47 (ghi đè hàm chuẩn 3, ghi đè không gọi super 0)
- Nút: 8 (Xboss 4); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 7, 'Thông tin': 7}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr | Chuẩn Odoo | define | models/hr_department.py:10 |
| hr | Chuẩn Odoo | extend | populate/hr.py:8 |
| hr_holidays | Chuẩn Odoo | extend | models/hr_department.py:12 |
| xb_hr_appraisal | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_base | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_department | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_employee_grade | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_role | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| cc1_hr_department | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| hrr4_hcm | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_appraisal_survey | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_rank | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| material_purchase_requisitions | Tùy chỉnh Xboss | extend | models/hr_department.py:5 |
| xb_cumulative_points | Tùy chỉnh Xboss | extend | models/hr_department_cumulative.py:5 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/hr_department.py:6 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/hr_department.py:4 |
| xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | extend | models/hr_department.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Department Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr:18 | - |
| Complete Name | `complete_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_complete_name` (lưu) | - | hr:19 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr:20 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | hr:21 | - |
| Parent Department | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.department | hr:22 | - |
| Child Departments | `child_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.department | hr:23 | - |
| Manager | `manager_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.employee | hr:24 | - |
| Members | `member_ids` | One2many | Chuẩn Odoo | - | True | - | - | hr.employee | hr:25 | - |
| Total Employee | `total_employee` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_total_employee` | - | hr:26 | - |
| Jobs | `jobs_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.job | hr:27 | - |
| - | `plan_ids` | One2many | Chuẩn Odoo | - | - | - | - | mail.activity.plan | hr:28 | - |
| - | `plans_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_plan_count` | - | hr:29 | - |
| Note | `note` | Text | Chuẩn Odoo | - | - | - | - | - | hr:30 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | hr:31 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | hr:32 | - |
| Master Department | `master_department_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_master_department_id` (lưu) | hr.department | hr:33 | - |
| Absence by Today | `absence_of_today` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_leave_count` | - | hr_holidays:16 | - |
| Time Off to Approve | `leave_to_approve_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_leave_count` | - | hr_holidays:18 | - |
| Allocation to Approve | `allocation_to_approve_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_leave_count` | - | hr_holidays:20 | - |
| Appraisals to Process | `appraisals_to_process_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_appraisals_to_process` | - | xb_hr_appraisal:7 | - |
| - | `employee_feedback_template` | Html | Tùy chỉnh Xboss | - | False | - | compute `_compute_appraisal_feedbacks` (lưu) | - | xb_hr_appraisal:8 | - |
| - | `manager_feedback_template` | Html | Tùy chỉnh Xboss | - | False | - | compute `_compute_appraisal_feedbacks` (lưu) | - | xb_hr_appraisal:10 | - |
| Custom Appraisal Templates | `custom_appraisal_templates` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_appraisal:12 | - |
| Appraisal Properties | `appraisal_properties_definition` | PropertiesDefinition | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:13 | - |
| Superiors | `manager_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_managers` | hr.employee | xb_hr_base:7 | - |
| Recursive Child Departments | `recursive_child_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_recursive_child_ids` | hr.department | xb_hr_base:11 | - |
| Chief Officer | `chief_officer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_base:16 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_department:7 | - |
| Operating Address | `address_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_address_id` (lưu) | res.partner | xb_hr_department:8 | - |
| Operating Address Location | `address_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.location | xb_hr_department:9 | - |
| Sub Managers | `sub_manager_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_department:10 | - |
| Grades | `grade_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | xb_hr_employee_grade:8 | - |
| Grades Count | `grades_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_grades_count` | - | xb_hr_employee_grade:10 | - |
| Roles | `role_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.role | xb_hr_role:7 | - |
| Roles Count | `roles_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_roles_count` | - | xb_hr_role:9 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | department | - | `functional_block` = Functional Block; `department` = Department; `executive_board` = Executive Board; `division` = Division | cc1_hr_department:8 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | hrr4_hcm:8 | - |
| Appraisal Survey | `appraisal_survey_template_id` | Many2one | Tùy chỉnh Xboss | - | - | _get_default_appraisal_survey_template_id | - | survey.survey | xb_hr_appraisal_survey:10 | - |
| Ranks | `rank_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.rank | xb_hr_rank:7 | - |
| Ranks Count | `ranks_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ranks_count` | - | xb_hr_rank:8 | - |
| Destination Location | `dest_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | material_purchase_requisitions:8 | - |
| Expense Account | `account_expense_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_hr_account:9 | - |
| Analytic Account | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_hr_account:14 | - |
| Analytic Distribution Models | `analytic_distribution_model_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.distribution.model | xb_hr_account:19 | - |
| Department Register Partner | `department_register_partner_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.department.register.partner | xb_hr_payroll:7 | - |
| Timesheet Approval | `timesheet_approval` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_timesheet_approval` (lưu) | - | xb_hr_timesheet_approval:7 | - |
| Payroll Partner | `payroll_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_payroll_account_entry_analytic:12 | - |
| Account Expense Partner | `account_expense_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_payroll_account_entry_analytic:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `absence_of_today` | compute | - | hr_holidays |
| `active` | field_default | True | hr |
| `address_id` | compute | ['company_id'] | xb_hr_department |
| `allocation_to_approve_count` | compute | - | hr_holidays |
| `appraisal_survey_template_id` | field_default | _get_default_appraisal_survey_template_id | xb_hr_appraisal_survey |
| `appraisals_to_process_count` | compute | - | xb_hr_appraisal |
| `company_id` | field_default | lambda self: self.env.company | hr |
| `complete_name` | compute | ['name', 'parent_id.complete_name'] | hr |
| `custom_appraisal_templates` | field_default | - | xb_hr_appraisal |
| `employee_feedback_template` | compute | ['company_id'] | xb_hr_appraisal |
| `grades_count` | compute | ['grade_ids'] | xb_hr_employee_grade |
| `leave_to_approve_count` | compute | - | hr_holidays |
| `manager_feedback_template` | compute | ['company_id'] | xb_hr_appraisal |
| `manager_ids` | compute | ['parent_id', 'manager_id', 'parent_id.manager_ids'] | xb_hr_base |
| `master_department_id` | compute | ['parent_path'] | hr |
| `plans_count` | compute | - | hr |
| `ranks_count` | compute | - | xb_hr_rank |
| `recursive_child_ids` | compute | ['child_ids', 'child_ids.recursive_child_ids'] | xb_hr_base |
| `roles_count` | compute | ['role_ids'] | xb_hr_role |
| `sequence` | field_default | 10 | hrr4_hcm |
| `timesheet_approval` | compute | ['parent_id'] | xb_hr_timesheet_approval |
| `total_employee` | compute | - | hr |
| `type` | field_default | department | cc1_hr_department |
| `users` | create_override | - | cc1_hr_department |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `complete_name` | `_compute_complete_name` | Có | name, parent_id.complete_name | hr/models/hr_department.py:49 |
| `total_employee` | `_compute_total_employee` | Không | - | hr/models/hr_department.py:61 |
| `plans_count` | `_compute_plan_count` | Không | - | hr/models/hr_department.py:67 |
| `master_department_id` | `_compute_master_department_id` | Có | parent_path | hr/models/hr_department.py:57 |
| `absence_of_today` | `_compute_leave_count` | Không | - | hr_holidays/models/hr_department.py:23 |
| `leave_to_approve_count` | `_compute_leave_count` | Không | - | hr_holidays/models/hr_department.py:23 |
| `allocation_to_approve_count` | `_compute_leave_count` | Không | - | hr_holidays/models/hr_department.py:23 |
| `appraisals_to_process_count` | `_compute_appraisals_to_process` | Không | - | xb_hr_appraisal/models/hr_department.py:15 |
| `employee_feedback_template` | `_compute_appraisal_feedbacks` | Có | company_id | xb_hr_appraisal/models/hr_department.py:23 |
| `manager_feedback_template` | `_compute_appraisal_feedbacks` | Có | company_id | xb_hr_appraisal/models/hr_department.py:23 |
| `manager_ids` | `_compute_managers` | Không | parent_id, manager_id, parent_id.manager_ids | xb_hr_base/models/hr_department.py:19 |
| `recursive_child_ids` | `_compute_recursive_child_ids` | Không | child_ids, child_ids.recursive_child_ids | xb_hr_base/models/hr_department.py:26 |
| `address_id` | `_compute_address_id` | Có | company_id | xb_hr_department/models/hr_department.py:17 |
| `grades_count` | `_compute_grades_count` | Không | grade_ids | xb_hr_employee_grade/models/hr_department.py:13 |
| `roles_count` | `_compute_roles_count` | Không | role_ids | xb_hr_role/models/hr_department.py:12 |
| `ranks_count` | `_compute_ranks_count` | Không | - | xb_hr_rank/models/hr_department.py:10 |
| `timesheet_approval` | `_compute_timesheet_approval` | Có | parent_id | xb_hr_timesheet_approval/models/hr_department.py:17 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_parent_id` | parent_id | You cannot create recursive departments. | hr/models/hr_department.py:82 |
| `_check_department_analytic_account` | analytic_account_id | You may not have a single analytic account that links to multiple HR departments. | xb_hr_account/models/hr_department.py:31 |
| SQL `code_unique_per_company` | UNIQUE(code, company_id) | The department code must be unique per company! | xb_hr_department/models/hr_department.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(hr.act_employee_from_department)d` | action | - | - | - | hr |
| - | `action_plan_from_department` | object | - | - | - | hr |
| - | `%(act_employee_from_department)d` | action | - | - | - | hr |
| - | `%(hr.act_employee_from_department)d` | action | - | - | - | hr_org_chart |
| - | `action_view_grades` | object | - | - | - | xb_hr_employee_grade |
| - | `action_view_roles` | object | - | - | - | xb_hr_role |
| - | `action_view_ranks` | object | - | - | - | xb_hr_rank |
| View | `action_read_distribution_model` | object | - | - | - | xb_hr_account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:87 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 2 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:34 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | cc1_hr_department | Tùy chỉnh Xboss | models/hr_department.py:11 | Có | 4/0 | users | tạo ? | - | 1 | - | ghi đè chuẩn; ref cc1_hr_department.group_hr_department_manager |
| 4 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:37 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:98 | Có | 1/0 | - | - | - | - | - | gọi _update_employee_manager |
| 2 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:42 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_hr_department | Tùy chỉnh Xboss | models/hr_department.py:23 | Có | 2/2 | groups_id | - | - | 2 | - | ghi đè chuẩn; ref cc1_hr_department.group_hr_department_manager |
| 4 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:42 | Có | 0/2 | name | - | - | - | - | ghi đè chuẩn |

### `_update_employee_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:116 | Không | - | parent_id | - | - | - | - | - |
| 2 | cc1_hr_department | Tùy chỉnh Xboss | models/hr_department.py:37 | Có | 0/3 | parent_id | - | - | - | - | ghi đè chuẩn |

### `_check_department_analytic_account`
Decorator: `api.constrains('analytic_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:31 | Không | - | - | - | - | - | You may not have a single analytic account that links to multiple HR departments. | - |

### `_check_parent_id`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:82 | Không | - | - | - | - | - | You cannot create recursive departments. | - |

### `_compute_address_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_department | Tùy chỉnh Xboss | models/hr_department.py:17 | Không | - | address_id | - | - | - | - | - |

### `_compute_appraisal_feedbacks`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_department.py:23 | Không | - | employee_feedback_template, manager_feedback_template | - | - | - | - | - |

### `_compute_appraisals_to_process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_department.py:15 | Không | - | appraisals_to_process_count | - | - | - | - | - |

### `_compute_complete_name`
Decorator: `api.depends('name', 'parent_id.complete_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:49 | Không | - | complete_name | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('hierarchical_naming')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:37 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_grades_count`
Decorator: `api.depends('grade_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_grade | Tùy chỉnh Xboss | models/hr_department.py:13 | Không | - | grades_count | - | - | - | - | - |

### `_compute_leave_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_department.py:23 | Không | - | absence_of_today, allocation_to_approve_count, leave_to_approve_count | - | - | - | - | - |

### `_compute_managers`
Decorator: `api.depends('parent_id', 'manager_id', 'parent_id.manager_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:19 | Không | - | manager_ids | - | - | - | - | - |

### `_compute_master_department_id`
Decorator: `api.depends('parent_path')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:57 | Không | - | master_department_id | - | - | - | - | - |

### `_compute_plan_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:67 | Không | - | plans_count | - | - | - | - | - |

### `_compute_ranks_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_department.py:10 | Không | - | ranks_count | - | - | - | - | - |

### `_compute_recursive_child_ids`
Decorator: `api.depends('child_ids', 'child_ids.recursive_child_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:26 | Không | - | recursive_child_ids | - | - | - | - | - |

### `_compute_roles_count`
Decorator: `api.depends('role_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_role | Tùy chỉnh Xboss | models/hr_department.py:12 | Không | - | roles_count | - | - | - | - | - |

### `_compute_timesheet_approval`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/hr_department.py:17 | Không | - | timesheet_approval | - | - | - | - | - |

### `_compute_total_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:61 | Không | - | total_employee | - | - | 1 | - | - |

### `_cumulative_employee_user_department_map`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cumulative_points | Tùy chỉnh Xboss | models/hr_department_cumulative.py:46 | Không | - | - | - | - | - | - | - |

### `_generate_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:72 | Không | - | analytic_account_id | tạo ? | - | 1 | - | ref analytic.analytic_administratif,analytic.analytic_rd_department,analytic.analytic_commercial_marketing; gọi _prepare_analytic_account_vals,_prepare_existing_analytic_account_domain,write |

### `_get_action_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_department.py:52 | Không | - | - | - | - | - | - | - |

### `_get_contribution_register_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_department.py:14 | Không | - | - | - | - | - | - | - |

### `_get_default_appraisal_survey_template_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/hr_department.py:7 | Không | - | - | - | - | - | - | - |

### `_get_default_department_analytic_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:51 | Không | - | - | - | - | - | - | - |

### `_get_payroll_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_department.py:15 | Không | - | - | - | - | - | - | - |

### `_get_recursive_children`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:65 | Không | - | - | - | - | - | - | - |

### `_get_recursive_managers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:59 | Không | - | - | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:18 | Có | 0/2 | - | - | - | - | - | gọi _populate_set_parent_departments |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:13 | Không | - | - | - | - | - | - | - |

### `_populate_set_parent_departments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | populate/hr.py:23 | Không | - | parent_id | - | - | - | - | - |

### `_prepare_analytic_account_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:54 | Không | - | - | - | - | - | Please select Analytic Plan on the Settings/Invoicing to be able to automatically create an analytic account for this department. | gọi _get_default_department_analytic_plan |

### `_prepare_existing_analytic_account_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/hr_department.py:65 | Không | - | - | - | - | - | - | - |

### `action_open_allocation_department`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_department.py:71 | Không | - | - | - | - | - | - | gọi _get_action_context |

### `action_open_leave_department`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/hr_department.py:61 | Không | - | - | - | - | - | - | gọi _get_action_context |

### `action_plan_from_department`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:140 | Không | - | - | - | - | - | - | - |

### `action_view_grades`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_grade | Tùy chỉnh Xboss | models/hr_department.py:19 | Không | - | - | - | - | - | - | - |

### `action_view_ranks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_rank | Tùy chỉnh Xboss | models/hr_department.py:16 | Không | - | - | - | - | - | - | - |

### `action_view_roles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_role | Tùy chỉnh Xboss | models/hr_department.py:18 | Không | - | - | - | - | - | - | - |

### `get_analytic_distribution_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_department.py:26 | Không | - | - | - | - | - | - | - |

### `get_children_department_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:153 | Không | - | - | - | - | - | - | - |

### `get_department_hierarchy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:156 | Không | - | - | - | - | - | - | - |

### `get_formview_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:126 | Có | 0/2 | context, name, res_id, res_model, view_mode, views | - | - | - | - | - |

### `get_team_stats`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cumulative_points | Tùy chỉnh Xboss | models/hr_department_cumulative.py:9 | Không | - | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_department.py:44 | Không | - | - | tạo ? | - | - | - | gọi create |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_department.py:51 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_department_kanban_action | Departments | kanban,tree,form | - | - | hr |
| hr_department_tree_action | Departments | tree,form,kanban | - | - | hr |
| action_hr_department | Departments | tree,form | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_department_tree | - | menu_config_employee | group_hr_user | hr |
| menu_hr_department_kanban | - | menu_hr_root | group_hr_user | hr |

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
| hr_dept_comp_rule | Department multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_hr_user` | RWCD | hr |
| `base.group_user` | R--- | hr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | cc1_hr_department/models/hr_department.py:11 create | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_hr_department/models/hr_department.py:11 create | Tham chiếu cứng: cc1_hr_department.group_hr_department_manager |
| sudo | Trung bình | cc1_hr_department/models/hr_department.py:23 write | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_hr_department/models/hr_department.py:23 write | Tham chiếu cứng: cc1_hr_department.group_hr_department_manager |
| sudo | Trung bình | xb_hr_account/models/hr_department.py:72 _generate_analytic_account | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_account/models/hr_department.py:72 _generate_analytic_account | Tham chiếu cứng: analytic.analytic_administratif, analytic.analytic_rd_department, analytic.analytic_commercial_marketing |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_department.py:13 | Trường appraisal_properties_definition không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_department.py:7 | Trường manager_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_department.py:11 | Trường recursive_child_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_department.py:16 | Trường chief_officer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_grade/models/hr_department.py:8 | Trường grade_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_role/models/hr_department.py:7 | Trường role_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_rank/models/hr_department.py:7 | Trường rank_ids không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_base/models/hr_department.py:34 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_department/models/hr_department.py:11 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/hr_department.py:37 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_base/models/hr_department.py:42 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_department/models/hr_department.py:23 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/hr_department.py:42 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_department/models/hr_department.py:37 _update_employee_manager | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"hrr4_hcm": ["/Users/macmini/Documents/Code/xboss-odoo/cc1/hrr4_hcm", "/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/hrr4_hcm"]}
