# Hồ sơ kỹ thuật: `hr.work.entry`

Mô tả: HR Work Entry  
Loại: model  
Thuộc tính: _description=HR Work Entry, _order=conflict desc,state,date_start

## Số liệu

- Trường: 29 (Xboss 11, chuẩn bị sửa 1)
- Hàm: 47 (ghi đè hàm chuẩn 9, ghi đè không gọi super 2)
- Nút: 2 (Xboss 2); báo cáo 0; cron 1; record rule 5
- Phát hiện: {'Cao': 4, 'Trung bình': 4, 'Thấp': 8, 'Thông tin': 20}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_work_entry | Chuẩn Odoo | define | models/hr_work_entry.py:14 |
| hr_work_entry_contract | Chuẩn Odoo | extend | models/hr_work_entry.py:14 |
| xb_hr_work_entry | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:5 |
| hr_work_entry_holidays | Chuẩn Odoo | extend | models/hr_work_entry.py:9 |
| xb_hr_work_entry_contract | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:7 |
| xb_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:8 |
| xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:5 |
| xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:6 |
| xb_hr_work_entry_holidays | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:4 |
| cc1_planning | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:5 |
| xb_hr_overtime_attendance | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:4 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:6 |
| xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:4 |
| cc1_hr_work_entry | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:9 |
| xb_hr_work_entry_contract_attendance_planning_overtime | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:3 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:6 |
| cc1_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:3 |
| cc1_hr_work_entry_sync_concurrent | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:4 |
| hotfix_cc1_hcm_payslip_3 | Tùy chỉnh Xboss | extend | models/hr_work_entry.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | False | - | compute `_compute_name` (lưu) | - | hr_work_entry:19 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_work_entry:20 | - |
| - | `employee_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.employee | hr_work_entry:21 | hr_work_entry_contract |
| From | `date_start` | Datetime | Chuẩn Odoo | True | - | - | - | - | hr_work_entry:22 | - |
| To | `date_stop` | Datetime | Chuẩn Odoo | - | False | - | compute `_compute_date_stop` (lưu) | - | hr_work_entry:23 | - |
| Duration | `duration` | Float | Chuẩn Odoo | - | False | - | compute `_compute_duration` (lưu) | - | hr_work_entry:24 | - |
| - | `work_entry_type_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env['hr.work.entry.type'].search([], limit=1) | - | hr.work.entry.type | hr_work_entry:25 | - |
| - | `code` | Char | Chuẩn Odoo | - | - | - | related `work_entry_type_id.code` | - | hr_work_entry:26 | - |
| - | `external_code` | Char | Chuẩn Odoo | - | - | - | related `work_entry_type_id.external_code` | - | hr_work_entry:27 | - |
| - | `color` | Integer | Chuẩn Odoo | - | True | - | related `work_entry_type_id.color` | - | hr_work_entry:28 | - |
| - | `state` | Selection | Chuẩn Odoo | - | - | draft | - | `draft` = Draft; `validated` = Validated; `conflict` = Conflict; `cancelled` = Cancelled | hr_work_entry:29 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | hr_work_entry:35 | - |
| Conflicts | `conflict` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_conflict` (lưu) | - | hr_work_entry:37 | - |
| - | `department_id` | Many2one | Chuẩn Odoo | - | - | - | related `employee_id.department_id` | hr.department | hr_work_entry:38 | - |
| Contract | `contract_id` | Many2one | Chuẩn bị ghi đè | True | - | - | - | hr.contract | hr_work_entry_contract:17 | xb_hr_work_entry_contract |
| - | `work_entry_source` | Selection | Chuẩn Odoo | - | - | - | related `contract_id.work_entry_source` | - | hr_work_entry_contract:19 | - |
| Time Off | `leave_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.leave | hr_work_entry_holidays:12 | - |
| - | `leave_state` | Selection | Chuẩn Odoo | - | - | - | related `leave_id.state` | - | hr_work_entry_holidays:13 | - |
| Duration (Days) | `duration_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration_days` (lưu) | - | xb_hr_work_entry_contract:11 | - |
| Overtime Line | `overtime_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.overtime.plan.line | xb_hr_overtime:11 | - |
| Attendance | `attendance_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.attendance | xb_hr_work_entry_contract_attendance:8 | - |
| - | `planning_slot_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | planning.slot | xb_hr_work_entry_contract_planning:9 | - |
| Resource Time Off | `resource_leaves_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.calendar.leaves | xb_hr_work_entry_holidays:7 | - |
| - | `date_start_gantt` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_start_stop_date_gantt` (lưu) | - | cc1_planning:8 | - |
| - | `date_stop_gantt` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_start_stop_date_gantt` (lưu) | - | cc1_planning:9 | - |
| Paylips | `payslip_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip | xb_hr_payroll:9 | - |
| Work Logs | `work_entry_log_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.work.entry.log | cc1_hr_work_entry:12 | - |
| - | `batch_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `work_entry_log_ids.batch_id` | hr.work.entry.log.batch | cc1_hr_work_entry:13 | - |
| Sync From Company | `sync_from_company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | cc1_hr_work_entry_sync_concurrent:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hr_work_entry |
| `batch_id` | related | work_entry_log_ids.batch_id | - |
| `code` | related | work_entry_type_id.code | - |
| `color` | related | work_entry_type_id.color | - |
| `company_id` | field_default | lambda self: self.env.company | hr_work_entry |
| `company_id` | create_override | - | hr_work_entry |
| `conflict` | compute | ['state'] | hr_work_entry |
| `contract_id` | onchange | ['employee_id', 'date_start', 'date_stop'] | hr_work_entry_contract _onchange_contract_id |
| `date_start_gantt` | compute | ['date_start_gantt', 'date_stop_gantt'] | cc1_planning |
| `date_stop` | compute | ['date_start', 'duration', 'date_start', 'duration'] | hr_work_entry_contract |
| `date_stop_gantt` | compute | ['date_start_gantt', 'date_stop_gantt'] | cc1_planning |
| `department_id` | related | employee_id.department_id | - |
| `duration` | compute | ['date_stop', 'date_start', 'overtime_line_id.planned_hours', 'overtime_line_id.recognition_mode'] | xb_hr_overtime |
| `duration_days` | compute | ['duration', 'date_start', 'date_stop', 'duration', 'date_start', 'date_stop', 'duration', 'date_start', 'date_stop'] | hotfix_cc1_hcm_payslip_3 |
| `external_code` | related | work_entry_type_id.external_code | - |
| `leave_state` | related | leave_id.state | - |
| `name` | compute | ['work_entry_type_id', 'employee_id'] | hr_work_entry |
| `state` | field_default | draft | hr_work_entry |
| `work_entry_source` | related | contract_id.work_entry_source | - |
| `work_entry_type_id` | field_default | lambda self: self.env['hr.work.entry.type'].search([], limit=1) | hr_work_entry |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_contract_id` | employee_id, date_start, date_stop | contract_id | hr_work_entry_contract/models/hr_work_entry.py:61 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | work_entry_type_id, employee_id | hr_work_entry/models/hr_work_entry.py:70 |
| `date_stop` | `_compute_date_stop` | Có | date_start, duration, date_start, duration | hr_work_entry_contract/models/hr_work_entry.py:75 |
| `duration` | `_compute_duration` | Có | date_stop, date_start, overtime_line_id.planned_hours, overtime_line_id.recognition_mode | xb_hr_overtime/models/hr_work_entry.py:14 |
| `conflict` | `_compute_conflict` | Có | state | hr_work_entry/models/hr_work_entry.py:78 |
| `duration_days` | `_compute_duration_days` | Có | duration, date_start, date_stop, duration, date_start, date_stop, duration, date_start, date_stop | hotfix_cc1_hcm_payslip_3/models/hr_work_entry.py:8 |
| `date_start_gantt` | `_compute_start_stop_date_gantt` | Có | date_start_gantt, date_stop_gantt | cc1_planning/models/hr_work_entry.py:12 |
| `date_stop_gantt` | `_compute_start_stop_date_gantt` | Có | date_start_gantt, date_stop_gantt | cc1_planning/models/hr_work_entry.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_validated_work_entry_with_work_log` | state | Please validate the work entry with a work log | cc1_hr_work_entry/models/hr_work_entry.py:20 |
| `_check_work_log_state` | - | You cannot change the work entry that has been verified by a work log | cc1_hr_work_entry/models/hr_work_entry.py:28 |
| SQL `_work_entry_has_end` | check (date_stop IS NOT NULL) | Work entry must end. Please define an end date or a duration. | hr_work_entry/models/hr_work_entry.py:14 |
| SQL `_work_entry_start_before_end` | check (date_stop > date_start) | Starting time should be before end time. | hr_work_entry/models/hr_work_entry.py:14 |
| SQL `_work_entries_no_validated_conflict` |                  EXCLUDE USING GIST (                     tsrange(date_start, date_stop, '()') WITH &&,                     int4range(employee_id, employee_id, '[]') WITH =                 )           | Validated work entries cannot overlap | hr_work_entry/models/hr_work_entry.py:14 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Refuse Time Off | `action_refuse_leave` | object | state != 'conflict' or not leave_id | - | - | xb_hr_work_entry_holidays |
| Approve Time Off | `action_approve_leave` | object | state != 'conflict' or not leave_id or leave_state == 'validate' | - | - | xb_hr_work_entry_holidays |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:180 | Có | 5/0 | active, state | - | - | - | - | gọi _error_checking |
| 2 | xb_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:18 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:18 | Có | 1/0 | - | - | - | - | - | - |
| 4 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:31 | Có | 1/0 | - | - | - | - | Can't cancel the work entry `%s` due to overtime related `%s`. Please handle overtime above to delete this work entry. | ghi đè chuẩn; gọi _get_valid_overtime_we |
| 5 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_work_entry.py:10 | Có | 1/0 | - | - | - | - | Can't cancel the work entry `%s` due to attendance related `%s`. Please handle attendance above to delete this work entry. | ghi đè chuẩn; gọi _get_valid_attendance_we |
| 6 | xb_hr_overtime_attendance | Tùy chỉnh Xboss | models/hr_work_entry.py:15 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 7 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_work_entry.py:12 | Có | 1/3 | - | - | - | - | - | ghi đè chuẩn; gọi _check_sync_payslip,_get_fields_sync_payslip |
| 8 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:80 | Có | 3/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_work_log_state,_mark_as_recompute |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:167 | Có | 2/2 | company_id | tạo ? | - | - | - | - |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:138 | Có | 1/1 | - | tạo ? | - | - | - | gọi _set_current_contract |
| 3 | xb_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:9 | Có | 2/0 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_overtime_attendance | Tùy chỉnh Xboss | models/hr_work_entry.py:8 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:55 | Có | 0/9 | - | tạo ? | - | - | You cannot create a work entry with a work log that has been verified | ghi đè chuẩn; gọi _mark_as_recompute |

### `_get_duration_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:93 | Không | - | work_entry.id | - | - | - | - | - |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:89 | Có | 6/2 | work_entry.id | - | - | - | - | - |
| 3 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/hr_work_entry.py:38 | Có | 3/1 | we.id | - | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_work_entry.py:14 | Có | 3/1 | work_entry.id | - | - | - | - | ghi đè chuẩn |

### `_check_if_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:124 | Không | - | state | - | - | - | - | gọi _mark_conflicting_work_entries |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:143 | Có | 0/2 | - | - | - | - | - | gọi _mark_leaves_outside_schedule |
| 3 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:28 | Có | 0/2 | - | - | - | - | - | gọi _compute_conflicts_leaves_to_approve |

### `_compute_duration_days`
Decorator: `api.depends('duration', 'date_start', 'date_stop')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_work_entry.py:15 | Không | - | duration_days | - | - | - | - | gọi _get_duration_days_batch |
| 2 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_work_entry.py:10 | Không | - | duration_days | - | - | - | - | gọi _get_attendance_slot_duration_days,_get_duration_days_batch |
| 3 | hotfix_cc1_hcm_payslip_3 | Tùy chỉnh Xboss | models/hr_work_entry.py:8 | Không | - | duration_days | - | - | - | - | gọi _get_attendance_slot_duration_days,_get_duration_days_batch |

### `_get_duration_is_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:57 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_work_entry.py:64 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |
| 3 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:25 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:66 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:21 | Không | - | - | - | 1 | - | - | **ghi đè không super** |
| 3 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:75 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:198 | Có | 1/0 | - | - | - | - | - | gọi _error_checking |
| 2 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_work_entry.py:21 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_sync_payslip |
| 3 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:89 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _mark_as_recompute |

### `_compute_date_stop`
Decorator: `api.depends('date_start', 'duration')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:89 | Không | - | date_stop | - | - | - | - | - |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:75 | Có | 0/0 | date_stop | - | - | - | - | - |

### `_compute_duration`
Decorator: `api.depends('overtime_line_id.planned_hours', 'overtime_line_id.recognition_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:83 | Không | - | duration | - | - | - | - | gọi _get_duration_batch |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:14 | Có | 1/1 | duration | - | - | - | - | ghi đè chuẩn |

### `_is_duration_computed_from_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:85 | Không | - | - | - | - | - | - | gọi _get_duration_is_valid |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:15 | Có | 0/0 | - | - | - | - | - | - |

### `_is_duration_computed_from_planning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | models/hr_work_entry.py:9 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance_planning_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:6 | Có | 0/0 | - | - | - | - | - | - |

### `_mark_conflicting_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:132 | Không | - | state | - | 1 | - | - | - |
| 2 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:94 | Không | - | state | - | 1 | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_reset_conflicting_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:203 | Không | - | state | - | - | - | - | - |
| 2 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:23 | Có | 0/2 | leave_id | - | - | - | - | - |

### `_set_current_contract`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:123 | Không | - | - | - | - | - | %s does not have a contract from %s to %s.; %s has multiple contracts from %s to %s. A work entry cannot overlap multiple contracts. | - |
| 2 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_work_entry.py:71 | Có | 0/0 | - | - | - | 1 | - | ghi đè chuẩn |

### `_check_conflict_with_global_holiday`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:52 | Không | - | state | - | - | - | - | - |

### `_check_sync_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_work_entry.py:32 | Không | - | - | - | - | - | This action will make edit/delete Work Entry `%s` calculated in payslip in verified/done status. Please check related payslips: %s | - |

### `_check_undefined_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:96 | Không | - | - | - | - | - | - | - |

### `_check_work_log_state`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:28 | Không | - | - | - | - | - | You cannot change the work entry that has been verified by a work log | - |

### `_compute_conflict`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:78 | Không | - | conflict | - | - | - | - | - |

### `_compute_conflicts_leaves_to_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:33 | Không | - | leave_id, state | - | 1 | - | - | - |

### `_compute_name`
Decorator: `api.depends('work_entry_type_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:70 | Không | - | name | - | - | - | - | - |

### `_compute_start_stop_date_gantt`
Decorator: `api.depends('date_start_gantt', 'date_stop_gantt')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/hr_work_entry.py:12 | Không | - | date_start_gantt, date_stop_gantt | - | - | - | - | - |

### `_cron_validate_work_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_work_entry.py:42 | Không | - | - | - | - | - | - | - |

### `_error_checking`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:207 | Không | - | - | - | - | 1 | - | - |

### `_find_conflicting_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:119 | Không | - | - | - | 1 | - | - | - |

### `_from_intervals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:179 | Không | - | - | - | - | - | - | - |

### `_get_attendance_slot_duration_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_payslip | Tùy chỉnh Xboss | models/hr_work_entry.py:49 | Không | - | - | - | - | - | - | - |

### `_get_conflict_with_global_holiday_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:43 | Không | - | - | - | - | - | - | - |

### `_get_duration_days_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract | Tùy chỉnh Xboss | models/hr_work_entry.py:27 | Không | - | work_entry.id | - | - | - | - | - |

### `_get_fields_sync_payslip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_work_entry.py:29 | Không | - | - | - | - | - | - | - |

### `_get_leaves_duration_between_two_dates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:82 | Không | - | - | - | - | - | - | - |

### `_get_leaves_entries_outside_schedule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:148 | Không | - | - | - | - | - | - | - |

### `_get_planning_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/hr_work_entry.py:11 | Không | - | - | - | - | - | - | - |

### `_get_valid_attendance_we`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_work_entry.py:19 | Không | - | - | - | - | - | - | - |

### `_get_valid_overtime_we`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/hr_work_entry.py:40 | Không | - | - | - | - | - | - | - |

### `_init_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:29 | Có | 0/0 | - | - | 1 | - | - | - |

### `_mark_as_recompute`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:36 | Không | - | - | - | - | 1 | - | - |

### `_mark_leaves_outside_schedule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:151 | Không | - | state | - | - | - | - | gọi _from_intervals,_get_leaves_entries_outside_schedule |

### `_onchange_contract_id`
Decorator: `api.onchange('employee_id', 'date_start', 'date_stop')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:61 | Không | - | contract_id | - | - | - | - | gọi _set_current_contract |

### `_search_batch_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:16 | Không | - | - | - | - | - | - | - |

### `_to_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_contract | Chuẩn Odoo | models/hr_work_entry.py:175 | Không | - | - | - | - | - | - | - |

### `_validated_work_entry_with_work_log`
Decorator: `api.constrains('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/hr_work_entry.py:20 | Không | - | - | - | - | - | Please validate the work entry with a work log | - |

### `action_approve_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:62 | Không | - | - | - | - | - | - | - |

### `action_refuse_leave`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry_holidays | Chuẩn Odoo | models/hr_work_entry.py:75 | Không | - | - | - | - | 1 | - | - |

### `action_regen_attedance_work_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_work_entry.py:22 | Không | - | - | - | - | - | - | - |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_work_entry | Chuẩn Odoo | models/hr_work_entry.py:111 | Không | - | state | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_work_entry_action_conflict | Work Entry | tree,calendar,form,pivot | - | {'search_default_work_entries_error': 1} | hr_work_entry |
| hr_work_entry_action | Work Entry | calendar,tree,form,pivot | - | {             'search_default_work_entries_error': True         } | hr_work_entry |
| xb_hr_work_entry_action | Work Entry | calendar,tree,form,pivot | - | {'search_default_ftr_my_work_entries': True} | xb_hr_work_entry |
| xb_hr_work_entry_conflict_action | Work Entry | tree,form,calendar,pivot | [('state', '=', 'conflict')] | - | xb_hr_work_entry |
| hr_work_entry_view_only_action | Work Entry | gantt,calendar,tree,form,pivot | [('batch_id', '=', active_id)] | {             'groupBy': ['department_id', 'employee_id'],             'create': False,             'edit': False,             'delete': False         } | cc1_hr_work_entry |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_work_entry | Work Entries | menu_hr_payroll_work_entries_root | - | xb_hr_work_entry_contract |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_validate_work_entry | Work Entry: Automatic validation | 1 days | False | model._cron_validate_work_entry() | xb_hr_payroll |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_hr_work_entry_multi_company | HR Work Entry Contract: Multi Company | [('company_id', 'in', company_ids)] | - | - | hr_work_entry_contract |
| ir_rule_hr_work_entry_base_user | HR Work Entry Internal user: View Subordinates and it self | ['\|', ('employee_id.parent_ids', 'in', 			user.employee_ids.ids), ('employee_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_work_entry |
| ir_rule_hr_work_entry_group_hr | HR Work Entry Contract: HR Officer view all | [(1, '=', 1)] | ['hr.group_hr_user'] | {'unlink': '0'} | xb_hr_work_entry |
| hr_work_entry_hr_user_rule | Work Entry: HR User | [(1, '=', 1)] | ['hr.group_hr_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_hcm |
| hr_work_entry_employee_rule | CC1: Work Entry Employee | ['\|', ('employee_id.user_id', '=', user.id), ('employee_id.parent_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWC- | hr_work_entry |
| `base.group_system` | RWCD | hr_work_entry |
| `base.group_user` | R--- | xb_hr_work_entry |
| `hr.group_hr_manager` | RWCD | xb_hr_work_entry |
| `base.group_user` | R--- | cc1_hcm |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_overtime/models/hr_work_entry.py:94 _mark_conflicting_work_entries | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_hr_overtime/models/hr_work_entry.py:94 _mark_conflicting_work_entries | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_hr_work_entry_contract/models/hr_work_entry.py:64 _get_duration_is_valid | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | cc1_hr_work_entry/models/hr_work_entry.py:119 _find_conflicting_work_entries | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_hr_work_entry_contract/models/hr_work_entry.py:71 _set_current_contract | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_work_entry/models/hr_work_entry.py:36 _mark_as_recompute | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | write | 6 module Xboss lần lượt ghi đè hàm này (xb_hr_work_entry, xb_hr_overtime, xb_hr_work_entry_contract_attendance, xb_hr_overtime_attendance, xb_hr_payroll, cc1_hr_work_entry); chỉ bản cuối và các tầng n |
| sensitive_button_no_group | Trung bình | xb_hr_work_entry_holidays/views/hr_work_entry_views.xml payroll_hr_work_entry_view_form_inherit | Nút Approve Time Off (action_approve_leave) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_work_entry_contract_planning/models/hr_work_entry.py:9 | Trường planning_slot_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_work_entry_holidays/models/hr_work_entry.py:7 | Trường resource_leaves_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_planning/models/hr_work_entry.py:8 | Trường date_start_gantt không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_planning/models/hr_work_entry.py:9 | Trường date_stop_gantt không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_work_entry.py:9 | Trường payslip_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/hr_work_entry.py:12 | Trường work_entry_log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/hr_work_entry.py:13 | Trường batch_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry_sync_concurrent/models/hr_work_entry.py:7 | Trường sync_from_company_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_work_entry.py:75 init | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_work_entry.py:14 _compute_duration | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_planning/models/hr_work_entry.py:38 _get_duration_batch | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance_planning/models/hr_work_entry.py:14 _get_duration_batch | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_work_entry.py:94 _mark_conflicting_work_entries | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry/models/hr_work_entry.py:9 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime_attendance/models/hr_work_entry.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_work_entry/models/hr_work_entry.py:55 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry/models/hr_work_entry.py:18 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_work_entry.py:31 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_work_entry.py:10 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime_attendance/models/hr_work_entry.py:15 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll/models/hr_work_entry.py:12 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_work_entry/models/hr_work_entry.py:80 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll/models/hr_work_entry.py:21 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hr_work_entry/models/hr_work_entry.py:89 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract/models/hr_work_entry.py:64 _get_duration_is_valid | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/hr_work_entry.py:25 _get_duration_is_valid | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract/models/hr_work_entry.py:71 _set_current_contract | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_payroll/data/scheduler_data.xml | Cron Work Entry: Automatic validation (1 days) |
