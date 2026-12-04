# Hồ sơ kỹ thuật: `hr.payslip.run`

Mô tả: Payslip Batches  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _order=date_end DESC, id DESC, _description=Payslip Batches

## Số liệu

- Trường: 31 (Xboss 31, chuẩn bị sửa 0)
- Hàm: 57 (ghi đè hàm chuẩn 0, ghi đè không gọi super 5)
- Nút: 20 (Xboss 20); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 8, 'Trung bình': 18, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_payslip_run.py:8 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:5 |
| xb_hr_payroll_attendance | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:8 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| cc1_hcm_payslip_report | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| cc1_hcm_payslip_account_report | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:5 |
| hotfix_cc1_hcm_payslip_account_report_6 | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| hotfix_cc1_hcm_payslip_account_report_7 | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:4 |
| hotfix_cc1_hcm_payslip_account_report_8 | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:5 |
| xb_hr_payroll_account_request | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:7 |
| hotfix_payroll_account_request | Tùy chỉnh Xboss | extend | models/hr_payslip_run.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | False | - | compute `_compute_name` (lưu) | - | xb_hr_payroll:20 | - |
| 13th-Month Pay | `thirteen_month_pay` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:21 | - |
| 13th-Month Pay Year | `thirteen_month_pay_year` | Integer | Tùy chỉnh Xboss | - | - | lambda self: self._default_thirteen_month_pay_year() | - | - | xb_hr_payroll:22 | - |
| 13th-Month Pay Incl. Trial | `thirteen_month_pay_include_trial` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:23 | - |
| Payslips | `slip_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip | xb_hr_payroll:24 | - |
| Payslips Count | `payslips_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslips_count` | - | xb_hr_payroll:25 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `draft` = Draft; `verified` = Verified; `close` = Close; `cancelled` = Cancelled | xb_hr_payroll:26 | - |
| Date From | `date_start` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_start` (lưu) | - | xb_hr_payroll:32 | - |
| Date To | `date_end` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_end` (lưu) | - | xb_hr_payroll:35 | - |
| Credit Note | `credit_note` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:37 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_hr_payroll:39 | - |
| Salary Cycle | `salary_cycle_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self._default_salary_cycle_id() | compute `_compute_salary_cycle` (lưu) | hr.salary.cycle | xb_hr_payroll:41 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_hr_payroll:47 | - |
| Payslip Lines | `payslip_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip.line | xb_hr_payroll:48 | - |
| Payslip Lines Count | `payslip_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslip_lines_count` | - | xb_hr_payroll:49 | - |
| Employees's Net Income | `total_net_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_net_amount` (lưu) | - | xb_hr_payroll:50 | - |
| Contracts Count | `contracts_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_contracts_count` | - | xb_hr_payroll:51 | - |
| Employees Count | `employees_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_employees_count` | - | xb_hr_payroll:52 | - |
| Company Cost | `company_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_cost` (lưu) | - | xb_hr_payroll:53 | - |
| - | `warning_we_conflict_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_work_entry_text` | - | xb_hr_payroll:55 | - |
| - | `warning_we_no_validate_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_work_entry_text` | - | xb_hr_payroll:56 | - |
| - | `warning_we_no_exists_text` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_work_entry_text` | - | xb_hr_payroll:57 | - |
| Overtime Plan Lines | `overtime_plan_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_plan_line_ids` | hr.overtime.plan.line | xb_hr_overtime_payroll:7 | - |
| Overtime Entries Count | `overtime_plan_lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_plan_lines_count` | - | xb_hr_overtime_payroll:9 | - |
| Salary Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self._get_default_journal_id() | - | account.journal | xb_hr_payroll_account:15 | - |
| Journal Entries Count | `moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_moves_count` | - | xb_hr_payroll_account:17 | - |
| Accounting Date | `date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll_account:18 | - |
| Attendances | `attendance_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_ids` | hr.attendance | xb_hr_payroll_attendance:7 | - |
| Attendance Entries Count | `attendance_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_ids` | - | xb_hr_payroll_attendance:10 | - |
| Account Moves | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_hr_payroll_account_entry_analytic:11 | - |
| Request Count | `workflow_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_workflow_request_count` | - | xb_hr_payroll_account_request:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `attendance_count` | compute | - | xb_hr_payroll_attendance |
| `attendance_ids` | compute | - | xb_hr_payroll_attendance |
| `company_cost` | compute | ['slip_ids.company_cost'] | xb_hr_payroll |
| `company_id` | field_default | lambda self: self.env.company | xb_hr_payroll |
| `contracts_count` | compute | - | xb_hr_payroll |
| `currency_id` | related | company_id.currency_id | - |
| `date_end` | compute | ['date_start', 'company_id', 'thirteen_month_pay', 'thirteen_month_pay_year'] | xb_hr_payroll |
| `date_start` | compute | ['company_id', 'thirteen_month_pay', 'thirteen_month_pay_year', 'salary_cycle_id'] | xb_hr_payroll |
| `employees_count` | compute | - | xb_hr_payroll |
| `journal_id` | field_default | lambda self: self._get_default_journal_id() | xb_hr_payroll_account |
| `moves_count` | compute | - | xb_hr_payroll_account_entry_analytic |
| `name` | create_override | - | xb_hr_payroll |
| `name` | compute | ['date_start', 'thirteen_month_pay', 'thirteen_month_pay_year'] | xb_hr_payroll |
| `overtime_plan_line_ids` | compute | - | xb_hr_overtime_payroll |
| `overtime_plan_lines_count` | compute | - | xb_hr_overtime_payroll |
| `payslip_lines_count` | compute | - | xb_hr_payroll |
| `payslips_count` | compute | - | xb_hr_payroll |
| `salary_cycle_id` | field_default | lambda self: self._default_salary_cycle_id() | xb_hr_payroll |
| `salary_cycle_id` | compute | ['company_id'] | xb_hr_payroll |
| `state` | field_default | draft | xb_hr_payroll |
| `thirteen_month_pay_year` | field_default | lambda self: self._default_thirteen_month_pay_year() | xb_hr_payroll |
| `total_net_amount` | compute | ['slip_ids', 'slip_ids.net_salary'] | xb_hr_payroll |
| `warning_we_conflict_text` | compute | - | xb_hr_payroll |
| `warning_we_no_exists_text` | compute | - | xb_hr_payroll |
| `warning_we_no_validate_text` | compute | - | xb_hr_payroll |
| `workflow_request_count` | compute | - | xb_hr_payroll_account_request |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | date_start, thirteen_month_pay, thirteen_month_pay_year | xb_hr_payroll/models/hr_payslip_run.py:267 |
| `payslips_count` | `_compute_payslips_count` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:176 |
| `date_start` | `_compute_date_start` | Có | company_id, thirteen_month_pay, thirteen_month_pay_year, salary_cycle_id | xb_hr_payroll/models/hr_payslip_run.py:112 |
| `date_end` | `_compute_date_end` | Có | date_start, company_id, thirteen_month_pay, thirteen_month_pay_year | xb_hr_payroll/models/hr_payslip_run.py:124 |
| `salary_cycle_id` | `_compute_salary_cycle` | Có | company_id | xb_hr_payroll/models/hr_payslip_run.py:60 |
| `payslip_lines_count` | `_compute_payslip_lines_count` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:182 |
| `total_net_amount` | `_compute_total_net_amount` | Có | slip_ids, slip_ids.net_salary | xb_hr_payroll/models/hr_payslip_run.py:189 |
| `contracts_count` | `_compute_contracts_count` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:139 |
| `employees_count` | `_compute_employees_count` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:157 |
| `company_cost` | `_compute_company_cost` | Có | slip_ids.company_cost | xb_hr_payroll/models/hr_payslip_run.py:135 |
| `warning_we_conflict_text` | `_compute_warning_work_entry_text` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:65 |
| `warning_we_no_validate_text` | `_compute_warning_work_entry_text` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:65 |
| `warning_we_no_exists_text` | `_compute_warning_work_entry_text` | Không | - | xb_hr_payroll/models/hr_payslip_run.py:65 |
| `overtime_plan_line_ids` | `_compute_overtime_plan_line_ids` | Không | - | xb_hr_overtime_payroll/models/hr_payslip_run.py:11 |
| `overtime_plan_lines_count` | `_compute_overtime_plan_lines_count` | Không | - | xb_hr_overtime_payroll/models/hr_payslip_run.py:15 |
| `moves_count` | `_compute_moves_count` | Không | - | xb_hr_payroll_account_entry_analytic/models/hr_payslip_run.py:13 |
| `attendance_ids` | `_compute_attendance_ids` | Không | - | xb_hr_payroll_attendance/models/hr_payslip_run.py:12 |
| `attendance_count` | `_compute_attendance_ids` | Không | - | xb_hr_payroll_attendance/models/hr_payslip_run.py:12 |
| `workflow_request_count` | `_compute_workflow_request_count` | Không | - | xb_hr_payroll_account_request/models/hr_payslip_run.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_dates` | date_start, date_end | The 'Date Start' of the payslip batch '%s' must be earlier than its 'Date End'. | xb_hr_payroll/models/hr_payslip_run.py:194 |
| `_unlink_except_draft_and_slip_ids` | - | You may not be able to delete the Payslip Batch '%s' which contains payslip(s). Please delete the payslip(s) first. | xb_hr_payroll/models/hr_payslip_run.py:249 |
| `_check_thirteen_month_pay_year` | thirteen_month_pay, thirteen_month_pay_year | - | xb_hr_payroll/models/hr_payslip_run.py:332 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Generate Payslips | `%(action_hr_payslip_by_employees)d` | action | state != 'draft' | - | - | xb_hr_payroll |
| Set to Draft | `draft_payslip_run` | object | state != 'cancelled' | - | - | xb_hr_payroll |
| Check Payslip Duplication | `action_check_payslip_duplication` | object | not slip_ids or state != 'draft' | - | - | xb_hr_payroll |
| Compute Payslip Batch | `action_compute_sheets` | object | not slip_ids or state != 'draft' | - | - | xb_hr_payroll |
| Calculate Wages | `action_calculate_wage` | object | not slip_ids or state != 'draft' | - | - | xb_hr_payroll |
| Verify Payslips | `action_verify_payslips` | object | not slip_ids or state != 'draft' | - | - | xb_hr_payroll |
| Close | `close_payslip_run` | object | state != 'verified' | - | - | xb_hr_payroll |
| Send by Email | `action_payslipbatch_send` | object | - | - | - | xb_hr_payroll |
| Cancel | `action_cancel` | object | state not in ['verified', 'close'] | - | This will cancel all the payslips of this batch. Are you sure? | xb_hr_payroll |
| - | `action_view_employees` | object | - | - | - | xb_hr_payroll |
| - | `action_view_contracts` | object | - | hr_contract.group_hr_contract_manager | - | xb_hr_payroll |
| - | `action_view_payslips` | object | - | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| - | `action_view_payslip_lines` | object | - | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_payroll |
| Recompute Overtime Entries | `action_compute_overtime_entries` | object | not slip_ids or state != 'draft' | - | - | xb_hr_overtime_payroll |
| - | `action_view_overtime_plan_lines` | object | not overtime_plan_lines_count | - | - | xb_hr_overtime_payroll |
| - | `action_view_account_moves` | object | - | account.group_account_user | - | xb_hr_payroll_account |
| - | `action_view_attendance` | object | not attendance_count | - | - | xb_hr_payroll_attendance |
| - | `action_view_workflow_request` | object | workflow_request_count == 0 | - | - | xb_hr_payroll_account_request |
| Request Payments | `action_create_move_payment_request` | object | state in ['cancelled', 'draft'] or not move_ids | - | - | xb_hr_payroll_account_request |
| Request Payments | `action_create_move_payment_request` | object | - | - | - | xb_hr_payroll_account_request |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_values_report_salary_cost_summary_department`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_account_report | Tùy chỉnh Xboss | models/hr_payslip_run.py:8 | Không | - | ','.join(map(str, ids)), (department, business_plan_account), (departments[:1], business_plan_accounts[:1]) | - | - | 4 | - | - |
| 2 | hotfix_cc1_hcm_payslip_account_report_6 | Tùy chỉnh Xboss | models/hr_payslip_run.py:7 | Không | - | ','.join(map(str, ids)), (department, business_plan_account), (departments[:1], business_plan_accounts[:1]) | - | - | 4 | - | **ghi đè không super** |
| 3 | hotfix_cc1_hcm_payslip_account_report_7 | Tùy chỉnh Xboss | models/hr_payslip_run.py:7 | Không | - | ','.join(map(str, ids)), (department, business_plan_account), (departments[:1], business_plan_accounts[:1]) | - | - | 4 | - | **ghi đè không super** |
| 4 | hotfix_cc1_hcm_payslip_account_report_8 | Tùy chỉnh Xboss | models/hr_payslip_run.py:8 | Không | - | ','.join(map(str, ids)), (department, business_plan_account), (departments[:1], business_plan_accounts[:1]) | - | - | 4 | - | **ghi đè không super** |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:211 | Không | - | state | - | - | - | - | gọi write |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:159 | Có | 1/0 | - | - | - | - | - | - |
| 3 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:30 | Có | 7/0 | - | - | - | 2 | You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following acco | - |

### `action_verify_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:205 | Không | - | state | - | - | - | - | gọi write |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:146 | Có | 1/2 | - | - | - | - | - | - |
| 3 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:480 | Có | 1/2 | - | - | - | - | - | - |

### `_compute_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:163 | Không | - | moves_count | - | 1 | - | - | - |
| 2 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:13 | Có | 0/1 | moves_count | - | - | - | - | - |

### `_generate_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:141 | Không | - | move_id | tạo account.move | - | 1 | - | gọi _prepare_account_move_data |
| 2 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:463 | Có | 2/0 | move_ids | tạo account.move | - | 1 | - | - |

### `_prepare_account_move_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:129 | Không | - | - | - | - | - | - | gọi _get_accounting_date,_prepare_account_move_lines_data |
| 2 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:453 | Có | 1/3 | ref | - | - | - | - | - |

### `_prepare_account_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:25 | Không | - | - | - | - | - | Payable account was not configured for the company '%s'. Please do it in Accounting/Payroll Settings; Payable account was not configured for the company '%s'. Please do it in Accounting/Payroll Settin | gọi _get_accounting_date |
| 2 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:378 | Có | 8/0 | - | - | - | - | - | gọi _prepare_account_move_lines_data_group_by |

### `action_create_move_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_request | Tùy chỉnh Xboss | models/hr_payslip_run.py:32 | Không | - | - | - | - | - | Payslips Batches was not in cancel state.; Payslips Batches has no Journal Entries. Please create Journal Entries first.; You can only request payment for one currency at a time.; Payslips Batches was | gọi get_account_move_ids |
| 2 | hotfix_payroll_account_request | Tùy chỉnh Xboss | models/hr_payslip_run.py:11 | Không | - | - | - | - | - | Payslips Batches was not in cancel state.; Payslips Batches has no Journal Entries. Please create Journal Entries first.; You can only request payment for one currency at a time.; Payslips Batches was | **ghi đè không super**; gọi get_account_move_ids |

### `action_view_account_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:181 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:18 | Có | 0/5 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:95 | Có | 0/2 | - | - | - | - | To ensure data consistency. You cannot change the Payslips Batches Period '%s' when it already has payslips.  Please delete all payslips of this Payslips Batches first and change the Payslips Batches  | gọi _get_protect_fields |
| 2 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip_run.py:7 | Có | 0/2 | - | - | - | - | - | gọi _send_mail_notification_check_payslip |

### `_check_dates`
Decorator: `api.constrains('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:194 | Không | - | - | - | - | - | The 'Date Start' of the payslip batch '%s' must be earlier than its 'Date End'. | - |

### `_check_thirteen_month_pay_year`
Decorator: `api.constrains('thirteen_month_pay', 'thirteen_month_pay_year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:332 | Không | - | - | - | - | - | - | - |

### `_compute_attendance_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip_run.py:12 | Không | - | attendance_count, attendance_ids | - | - | - | - | - |

### `_compute_company_cost`
Decorator: `api.depends('slip_ids.company_cost')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:135 | Không | - | company_cost | - | - | - | - | - |

### `_compute_contracts_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:139 | Không | - | contracts_count | - | 1 | - | - | - |

### `_compute_date_end`
Decorator: `api.depends('date_start', 'company_id', 'thirteen_month_pay', 'thirteen_month_pay_year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:124 | Không | - | date_end | - | - | - | - | - |

### `_compute_date_start`
Decorator: `api.depends('company_id', 'thirteen_month_pay', 'thirteen_month_pay_year', 'salary_cycle_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:112 | Không | - | date_start | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_compute_employees_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:157 | Không | - | employees_count | - | 1 | - | - | - |

### `_compute_name`
Decorator: `api.depends('date_start', 'thirteen_month_pay', 'thirteen_month_pay_year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:267 | Không | - | name | - | - | - | - | gọi _get_payslip_run_name |

### `_compute_overtime_plan_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:11 | Không | - | overtime_plan_line_ids | - | - | - | - | - |

### `_compute_overtime_plan_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:15 | Không | - | overtime_plan_lines_count | - | - | - | - | - |

### `_compute_payslip_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:182 | Không | - | payslip_lines_count | - | - | - | - | - |

### `_compute_payslips_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:176 | Không | - | payslips_count | - | - | - | - | - |

### `_compute_salary_cycle`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:60 | Không | - | salary_cycle_id | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_compute_total_net_amount`
Decorator: `api.depends('slip_ids', 'slip_ids.net_salary')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:189 | Không | - | total_net_amount | - | - | - | - | - |

### `_compute_warning_work_entry_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:65 | Không | - | warning_we_conflict_text, warning_we_no_exists_text, warning_we_no_validate_text | - | - | - | - | - |

### `_compute_workflow_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_request | Tùy chỉnh Xboss | models/hr_payslip_run.py:12 | Không | - | workflow_request_count | - | - | - | - | gọi get_account_move_ids |

### `_default_salary_cycle_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:14 | Không | - | - | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_default_thirteen_month_pay_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:17 | Không | - | - | - | - | - | - | - |

### `_get_accounting_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:21 | Không | - | - | - | - | - | - | - |

### `_get_default_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/hr_payslip_run.py:8 | Không | - | - | - | - | 1 | - | - |

### `_get_payslip_run_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:259 | Không | - | - | - | - | - | - | - |

### `_get_payslips_non_termination`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_payslip_run.py:7 | Không | - | - | - | - | - | - | gọi _get_payslips_termination |

### `_get_payslips_termination`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_payslip_run.py:11 | Không | - | - | - | - | - | - | - |

### `_get_protect_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:105 | Không | - | - | - | - | - | - | - |

### `_prepare_account_move_lines_data_group_by`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/hr_payslip_run.py:52 | Không | - | - | - | - | 2 | Payable account was not configured for the company '%s'. Please do it in Accounting/Payroll Settings; Payable account was not configured for the company '%s'. Please do it in Accounting/Payroll Settin | gọi _get_accounting_date |

### `_recognize_actual_overtime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:19 | Không | - | - | - | - | - | - | - |

### `_send_mail_notification_check_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip_report | Tùy chỉnh Xboss | models/hr_payslip_run.py:13 | Không | - | - | - | - | - | - | ref cc1_hcm_payslip_report.mau_email_thong_bao_kiem_tra_phieu_luong |

### `_unlink_except_draft_and_slip_ids`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:249 | Không | - | - | - | - | - | You may not be able to delete the Payslip Batch '%s' which contains payslip(s). Please delete the payslip(s) first. | - |

### `action_calculate_wage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:202 | Không | - | - | - | - | - | - | - |

### `action_check_payslip_duplication`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:108 | Không | - | - | - | - | - | - | - |

### `action_compute_overtime_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:22 | Không | - | - | - | - | - | - | - |

### `action_compute_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:199 | Không | - | - | - | - | - | - | - |

### `action_payslipbatch_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:215 | Không | - | default_composition_mode, default_model, default_res_ids, default_template_id, default_use_template, mark_so_as_sent | - | - | - | - | mở mail.compose.message |

### `action_view_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_attendance | Tùy chỉnh Xboss | models/hr_payslip_run.py:18 | Không | - | context, domain | - | - | - | - | - |

### `action_view_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:281 | Không | - | - | - | - | - | - | - |

### `action_view_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:288 | Không | - | - | - | - | - | - | - |

### `action_view_overtime_plan_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:25 | Không | - | context, domain | - | - | - | - | - |

### `action_view_payslip_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:319 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_line_form |

### `action_view_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:295 | Không | - | - | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `action_view_workflow_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_request | Tùy chỉnh Xboss | models/hr_payslip_run.py:18 | Không | - | - | - | - | - | - | gọi get_account_move_ids |

### `close_payslip_run`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:275 | Không | - | state | - | - | - | - | gọi write |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:337 | Không | - | - | - | - | - | Payslip Batches are not allowed to get duplicated. | **ghi đè không super** |

### `create`
Decorator: `api.model_create_multi`, `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:87 | Có | 1/2 | name | tạo ? | - | - | - | - |

### `draft_payslip_run`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:271 | Không | - | state | - | - | - | - | gọi write |

### `get_account_move_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_request | Tùy chỉnh Xboss | models/hr_payslip_run.py:68 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_run.py:255 | Có | 1/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_payslip_run_tree | Payslips Batches | tree,kanban,form,pivot,graph | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_payslip_run | - | menu_hr_payroll_payslips | - | xb_hr_payroll |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| payslip_batch_report | PaySlip Batch (PDF) | qweb-pdf | xb_hr_payroll.report_payslipbatch | - | xb_hr_payroll |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_payroll_print_employee_payroll_report | Print Payroll | code | xb_hr_payroll.model_hr_payslip_run | cc1_hcm_payslip_report |
| action_print_report_payslips | Payslips | code | xb_hr_payroll.model_hr_payslip_run | cc1_hcm_payslip_report |
| action_print_report_payslips_final_settlement | Final Payslips Settlement | code | xb_hr_payroll.model_hr_payslip_run | cc1_hcm_payslip_report |
| gui_email_bang_quyet_toan_thoi_viec | Gửi email bảng quyết toán thôi việc | code | xb_hr_payroll.model_hr_payslip_run | cc1_hcm_payslip_report |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_payslipbatch | Payslip Batch - Send by Email | (Ref {{object.name or 'n/a' }}) // {{user.company_id.name}} | - | - | xb_hr_payroll |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_payslip_run_comp_rule | HR Payslip Batch multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_overtime_payroll.xb_hr_payroll.group_hr_payroll_user` | - | xb_hr_overtime.group_overtime_officer, hr_contract.group_hr_contract_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_payroll/models/hr_payslip_run.py:139 _compute_contracts_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_hr_payroll/models/hr_payslip_run.py:157 _compute_employees_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_hr_payroll/models/hr_payslip_run.py:337 copy | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_hr_payroll_account/models/hr_payslip_run.py:163 _compute_moves_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_cc1_hcm_payslip_account_report_6/models/hr_payslip_run.py:7 _get_values_report_salary_cost_summary_department | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hcm_payslip_account_report_7/models/hr_payslip_run.py:7 _get_values_report_salary_cost_summary_department | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_hcm_payslip_account_report_8/models/hr_payslip_run.py:8 _get_values_report_salary_cost_summary_department | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_payroll_account_request/models/hr_payslip_run.py:11 action_create_move_payment_request | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip_run.py:14 _default_salary_cycle_id | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip_run.py:60 _compute_salary_cycle | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip_run.py:112 _compute_date_start | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| sudo | Trung bình | xb_hr_payroll_account_entry_analytic/models/hr_payslip_run.py:30 action_cancel | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip_run.py:295 action_view_payslips | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| env_ref | Trung bình | xb_hr_payroll/models/hr_payslip_run.py:319 action_view_payslip_lines | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_line_form |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_payslip_run.py:8 _get_default_journal_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/hr_payslip_run.py:141 _generate_account_move | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account_entry_analytic/models/hr_payslip_run.py:463 _generate_account_move | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account_entry_analytic/models/hr_payslip_run.py:52 _prepare_account_move_lines_data_group_by | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_hcm_payslip_report/models/hr_payslip_run.py:13 _send_mail_notification_check_payslip | Tham chiếu cứng: cc1_hcm_payslip_report.mau_email_thong_bao_kiem_tra_phieu_luong |
| sudo | Trung bình | cc1_hcm_payslip_account_report/models/hr_payslip_run.py:8 _get_values_report_salary_cost_summary_department | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | hotfix_cc1_hcm_payslip_account_report_6/models/hr_payslip_run.py:7 _get_values_report_salary_cost_summary_department | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | hotfix_cc1_hcm_payslip_account_report_7/models/hr_payslip_run.py:7 _get_values_report_salary_cost_summary_department | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | hotfix_cc1_hcm_payslip_account_report_8/models/hr_payslip_run.py:8 _get_values_report_salary_cost_summary_department | Chạy quyền hệ thống (4 chỗ) |
| stacked_overrides | Trung bình | _get_values_report_salary_cost_summary_department | 4 module Xboss lần lượt ghi đè hàm này (cc1_hcm_payslip_account_report, hotfix_cc1_hcm_payslip_account_report_6, hotfix_cc1_hcm_payslip_account_report_7, hotfix_cc1_hcm_payslip_account_report_8); chỉ  |
| sensitive_button_no_group | Trung bình | xb_hr_payroll/views/hr_payslip_run_views.xml hr_payslip_run_form | Nút Set to Draft (draft_payslip_run) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_payroll/views/hr_payslip_run_views.xml hr_payslip_run_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_run.py:48 | Trường payslip_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_payroll/models/hr_payslip_run.py:7 | Trường overtime_plan_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_attendance/models/hr_payslip_run.py:7 | Trường attendance_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_payslip_run.py:211), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_payroll_account (models/hr_payslip_run.py:159), Tùy chỉnh Xboss, gọi super
  3. xb_hr_payroll_account_entry_analytic (models/hr_payslip_run.py:30), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following accounting entries first.
%s
- Hàm phụ được gọi: write
- Chạy quyền hệ thống (sudo) ở: xb_hr_payroll_account_entry_analytic:30
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Verify Payslips

- Điểm vào: Verify Payslips (hàm action_verify_payslips)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_payslip_run.py:205), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_payroll_account (models/hr_payslip_run.py:146), Tùy chỉnh Xboss, gọi super
  3. xb_hr_payroll_account_entry_analytic (models/hr_payslip_run.py:480), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Request Payments

- Điểm vào: Request Payments (hàm action_create_move_payment_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll_account_request (models/hr_payslip_run.py:32), Tùy chỉnh Xboss, không gọi super
  2. hotfix_payroll_account_request (models/hr_payslip_run.py:11), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Báo lỗi: Payslips Batches was not in cancel state.; Payslips Batches has no Journal Entries. Please create Journal Entries first.; You can only request payment for one currency at a time.; Payslips Batches was not in draft state.; You can only request payment for one company at a time.
- Hàm phụ được gọi: get_account_move_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_account_moves

- Điểm vào: action_view_account_moves (hàm action_view_account_moves)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll_account (models/hr_payslip_run.py:181), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_payroll_account_entry_analytic (models/hr_payslip_run.py:18), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set to Draft

- Điểm vào: Set to Draft (hàm draft_payslip_run)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_payslip_run.py:271), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Close

- Điểm vào: Close (hàm close_payslip_run)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_payslip_run.py:275), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_workflow_request

- Điểm vào: action_view_workflow_request (hàm action_view_workflow_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll_account_request (models/hr_payslip_run.py:18), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: get_account_move_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_payslips

- Điểm vào: action_view_payslips (hàm action_view_payslips)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_payslip_run.py:295), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
