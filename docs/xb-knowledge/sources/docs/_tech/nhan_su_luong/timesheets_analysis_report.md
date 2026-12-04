# Hồ sơ kỹ thuật: `timesheets.analysis.report`

Mô tả: Timesheets Analysis Report  
Loại: model  
Thuộc tính: _description=Timesheets Analysis Report, _auto=False

## Số liệu

- Trường: 20 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 4, 'Thông tin': 5}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_timesheet | Chuẩn Odoo | define | report/timesheets_analysis_report.py:8 |
| xb_hr_timesheet_timer | Tùy chỉnh Xboss | extend | report/timesheets_analysis_report.py:4 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | report/timesheets_analysis_report.py:5 |
| xb_project_timesheet_leave | Tùy chỉnh Xboss | extend | report/timesheets_analysis_report.py:4 |
| xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | extend | report/timesheets_analysis_report.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Chuẩn Odoo | - | True | - | - | - | hr_timesheet:13 | - |
| User | `user_id` | Many2one | Chuẩn Odoo | - | True | - | - | res.users | hr_timesheet:14 | - |
| Project | `project_id` | Many2one | Chuẩn Odoo | - | True | - | - | project.project | hr_timesheet:15 | - |
| Task | `task_id` | Many2one | Chuẩn Odoo | - | True | - | - | project.task | hr_timesheet:16 | - |
| Parent Task | `parent_task_id` | Many2one | Chuẩn Odoo | - | True | - | - | project.task | hr_timesheet:17 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee | hr_timesheet:18 | - |
| Manager | `manager_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee | hr_timesheet:19 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | True | - | - | res.company | hr_timesheet:20 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.department | hr_timesheet:21 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | - | res.currency | hr_timesheet:22 | - |
| Date | `date` | Date | Chuẩn Odoo | - | True | - | - | - | hr_timesheet:23 | - |
| Amount | `amount` | Monetary | Chuẩn Odoo | - | True | - | - | - | hr_timesheet:24 | - |
| Hours Spent | `unit_amount` | Float | Chuẩn Odoo | - | True | - | - | - | hr_timesheet:25 | - |
| Start Time | `time_start` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_timesheet_timer:7 | - |
| Start Date | `date_start` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_timesheet_timer:8 | - |
| End Date | `date_end` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_timesheet_timer:9 | - |
| Approval Status | `approval_state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `STATUS` | xb_hr_timesheet_approval:8 | - |
| Is Approved | `timesheet_approved` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_timesheet_approval:9 | - |
| Leave Request | `holiday_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.leave | xb_project_timesheet_leave:7 | - |
| PoW for Time-off | `pow_for_timeoff_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.leave | xb_hr_payroll_timesheet_wfh:7 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_select`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:32 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_timesheet_timer | Tùy chỉnh Xboss | report/timesheets_analysis_report.py:12 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | report/timesheets_analysis_report.py:12 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_project_timesheet_leave | Tùy chỉnh Xboss | report/timesheets_analysis_report.py:10 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | report/timesheets_analysis_report.py:10 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_from`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:52 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | report/timesheets_analysis_report.py:19 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:67 | Có | 0/2 | - | - | - | - | - | ref uom.product_uom_day |

### `_get_view_cache_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:60 | Có | 0/1 | - | - | - | - | - | - |

### `_table_query`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:28 | Không | - | - | - | - | - | - | gọi _from,_select,_where |

### `_where`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:56 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | report/timesheets_analysis_report.py:73 | Không | - | - | - | 1 | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_hr_timesheet_report | Timesheets by Employee | pivot,graph | [('project_id', '!=', False)] | {} | hr_timesheet |
| timesheet_action_report_by_project | Timesheets by Project | pivot,graph | [('project_id', '!=', False)] | {} | hr_timesheet |
| timesheet_action_report_by_task | Timesheets by Task | pivot,graph | [('project_id', '!=', False)] | {} | hr_timesheet |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_activity_analysis | By Employee | - | hr_timesheet.group_hr_timesheet_approver | hr_timesheet |
| timesheet_menu_report_timesheet_by_project | By Project | - | - | hr_timesheet |
| timesheet_menu_report_timesheet_by_task | By Task | - | - | hr_timesheet |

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
| timesheets_analysis_report_comp_rule | Timesheets Analysis Report multi-company | [('company_id', 'in', company_ids)] | - | - | hr_timesheet |
| timesheet_analysis_report_user | Timesheets Analysis Report user | [                 ('user_id', '=', user.id),                 '\|', '\|',                     ('project_id.privacy_visibility', '!=', 'followers'),                     ('project_id.message_partner_ids' | ['group_hr_timesheet_user'] | - | hr_timesheet |
| timesheet_analysis_report_approver | Timesheets Analysis Report approver | [                 '\|', '\|',                     ('project_id.privacy_visibility', '!=', 'followers'),                     ('project_id.message_partner_ids', 'in', [user.partner_id.id]),              | ['group_hr_timesheet_approver'] | - | hr_timesheet |
| timesheet_analysis_report_manager | Timesheets Analysis Report manager | [(1, '=', 1)] | ['group_timesheet_manager', 'project.group_project_manager'] | - | hr_timesheet |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_timesheet.group_timesheet_manager` | R--- | hr_timesheet |
| `hr_timesheet.group_hr_timesheet_user` | R--- | hr_timesheet |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.group_hr_timesheet_user` | User: own timesheets only | base.group_user |
| `hr_timesheet.group_hr_timesheet_approver` | User: all timesheets | hr_timesheet.group_hr_timesheet_user |
| `hr_timesheet.group_timesheet_manager` | Administrator | hr_timesheet.group_hr_timesheet_approver, hr.group_hr_user |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| stacked_overrides | Trung bình | _select | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_timesheet_timer, xb_hr_timesheet_approval, xb_project_timesheet_leave, xb_hr_payroll_timesheet_wfh); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | xb_hr_timesheet_approval/report/timesheets_analysis_report.py:8 | Trường approval_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_timesheet_approval/report/timesheets_analysis_report.py:9 | Trường timesheet_approved không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_timesheet_leave/report/timesheets_analysis_report.py:7 | Trường holiday_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_timesheet_wfh/report/timesheets_analysis_report.py:7 | Trường pow_for_timeoff_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_timesheet_timer/report/timesheets_analysis_report.py:12 _select | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_timesheet_approval/report/timesheets_analysis_report.py:12 _select | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_project_timesheet_leave/report/timesheets_analysis_report.py:10 _select | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll_timesheet_wfh/report/timesheets_analysis_report.py:10 _select | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_timesheet_approval/report/timesheets_analysis_report.py:19 _from | Ghi đè hàm chuẩn Odoo |
