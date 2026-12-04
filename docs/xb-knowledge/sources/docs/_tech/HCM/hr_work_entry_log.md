# Hồ sơ kỹ thuật: `hr.work.entry.log`

Mô tả: Work Log  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Work Log, _order=start_date desc, employee_id desc

## Số liệu

- Trường: 23 (Xboss 23, chuẩn bị sửa 0)
- Hàm: 32 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_hr_work_entry | Tùy chỉnh Xboss | define | models/work_entry_log.py:13 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/work_entry_log.py:8 |
| cc1_hr_payrol_attendance_planning_overtime | Tùy chỉnh Xboss | extend | models/work_entry_log.py:3 |
| hotfix_cc1_hcm | Tùy chỉnh Xboss | extend | models/work_entry_log.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | False | - | compute `_compute_name` (lưu) | - | cc1_hr_work_entry:19 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | True | False | draft | compute `_compute_state` (lưu) | `draft` = Draft; `verify` = Verified; `validated` = Validated; `canceled` = Canceled | cc1_hr_work_entry:20 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_start_date` (lưu) | - | cc1_hr_work_entry:25 | - |
| End Date | `end_date` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_end_date` (lưu) | - | cc1_hr_work_entry:26 | - |
| - | `is_wrong_duration` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_wrong_duration` | - | cc1_hr_work_entry:27 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | cc1_hr_work_entry:28 | - |
| Contract | `contract_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_contract_ids` (lưu) | hr.contract | cc1_hr_work_entry:32 | - |
| Reference | `reference` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_work_entry:35 | - |
| Computed On | `compute_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_work_entry:36 | - |
| Work Entry | `work_entry_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_work_entry_ids` (lưu) | hr.work.entry | cc1_hr_work_entry:37 | - |
| - | `work_entries_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entries_count` | - | cc1_hr_work_entry:43 | - |
| - | `has_conflict` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_conflict` (lưu) | - | cc1_hr_work_entry:44 | - |
| - | `duration` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration` (lưu) | - | cc1_hr_work_entry:45 | - |
| - | `duration_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration` (lưu) | - | cc1_hr_work_entry:46 | - |
| - | `duty_working_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duty_working_days_hours` (lưu) | - | cc1_hr_work_entry:47 | - |
| - | `duty_working_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duty_working_days_hours` (lưu) | - | cc1_hr_work_entry:48 | - |
| - | `work_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_calendar_working_days_hours` (lưu) | - | cc1_hr_work_entry:49 | - |
| - | `work_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_calendar_working_days_hours` (lưu) | - | cc1_hr_work_entry:50 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company | compute `_compute_company_id` (lưu) | res.company | cc1_hr_work_entry:51 | - |
| Batch | `batch_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.entry.log.batch | cc1_hr_work_entry:55 | - |
| Actual Required Working Days | `real_duty_working_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_real_duty_working_days` | - | cc1_hr_work_entry:56 | - |
| Missing Work Entries Warning | `warning_missing_work_entries` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_missing_work_entries` | - | cc1_hcm:11 | - |
| Missing Work Days | `missing_work_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_missing_work_entries` | - | cc1_hcm:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | cc1_hr_work_entry |
| `company_id` | compute | ['employee_id'] | cc1_hr_work_entry |
| `contract_ids` | compute | ['employee_id', 'start_date', 'end_date'] | cc1_hr_work_entry |
| `duration` | compute | ['work_entry_ids.duration'] | cc1_hr_work_entry |
| `duration_days` | compute | ['work_entry_ids.duration'] | cc1_hr_work_entry |
| `duty_working_days` | compute | ['start_date', 'end_date', 'contract_ids'] | cc1_hr_work_entry |
| `duty_working_hours` | compute | ['start_date', 'end_date', 'contract_ids'] | cc1_hr_work_entry |
| `end_date` | compute | ['start_date', 'batch_id.end_date'] | cc1_hr_work_entry |
| `has_conflict` | compute | ['work_entry_ids.state'] | cc1_hr_work_entry |
| `is_wrong_duration` | compute | ['start_date', 'end_date'] | cc1_hr_work_entry |
| `missing_work_days` | compute | ['start_date', 'end_date', 'contract_ids', 'start_date', 'end_date', 'contract_ids'] | hotfix_cc1_hcm |
| `name` | compute | ['employee_id', 'start_date', 'end_date'] | cc1_hr_work_entry |
| `real_duty_working_days` | compute | ['start_date', 'end_date', 'contract_ids'] | cc1_hr_work_entry |
| `start_date` | compute | ['batch_id.start_date'] | cc1_hr_work_entry |
| `state` | field_default | draft | cc1_hr_work_entry |
| `state` | compute | ['batch_id.state'] | cc1_hr_work_entry |
| `warning_missing_work_entries` | compute | ['start_date', 'end_date', 'contract_ids', 'start_date', 'end_date', 'contract_ids'] | hotfix_cc1_hcm |
| `work_days` | compute | ['start_date', 'end_date', 'contract_ids'] | cc1_hr_work_entry |
| `work_entries_count` | compute | ['work_entry_ids'] | cc1_hr_work_entry |
| `work_entry_ids` | compute | ['start_date', 'end_date', 'employee_id', 'contract_ids'] | cc1_hr_payrol_attendance_planning_overtime |
| `work_hours` | compute | ['start_date', 'end_date', 'contract_ids'] | cc1_hr_work_entry |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | employee_id, start_date, end_date | cc1_hr_work_entry/models/work_entry_log.py:115 |
| `state` | `_compute_state` | Có | batch_id.state | cc1_hr_work_entry/models/work_entry_log.py:179 |
| `start_date` | `_compute_start_date` | Có | batch_id.start_date | cc1_hr_work_entry/models/work_entry_log.py:140 |
| `end_date` | `_compute_end_date` | Có | start_date, batch_id.end_date | cc1_hr_work_entry/models/work_entry_log.py:154 |
| `is_wrong_duration` | `_compute_is_wrong_duration` | Không | start_date, end_date | cc1_hr_work_entry/models/work_entry_log.py:165 |
| `contract_ids` | `_compute_contract_ids` | Có | employee_id, start_date, end_date | cc1_hr_work_entry/models/work_entry_log.py:172 |
| `work_entry_ids` | `_compute_work_entry_ids` | Có | start_date, end_date, employee_id, contract_ids | cc1_hr_payrol_attendance_planning_overtime/models/work_entry_log.py:6 |
| `work_entries_count` | `_compute_work_entries_count` | Không | work_entry_ids | cc1_hr_work_entry/models/work_entry_log.py:240 |
| `has_conflict` | `_compute_has_conflict` | Có | work_entry_ids.state | cc1_hr_work_entry/models/work_entry_log.py:235 |
| `duration` | `_compute_duration` | Có | work_entry_ids.duration | cc1_hr_work_entry/models/work_entry_log.py:228 |
| `duration_days` | `_compute_duration` | Có | work_entry_ids.duration | cc1_hr_work_entry/models/work_entry_log.py:228 |
| `duty_working_hours` | `_compute_duty_working_days_hours` | Có | start_date, end_date, contract_ids | cc1_hr_work_entry/models/work_entry_log.py:245 |
| `duty_working_days` | `_compute_duty_working_days_hours` | Có | start_date, end_date, contract_ids | cc1_hr_work_entry/models/work_entry_log.py:245 |
| `work_hours` | `_compute_calendar_working_days_hours` | Có | start_date, end_date, contract_ids | cc1_hr_work_entry/models/work_entry_log.py:306 |
| `work_days` | `_compute_calendar_working_days_hours` | Có | start_date, end_date, contract_ids | cc1_hr_work_entry/models/work_entry_log.py:306 |
| `company_id` | `_compute_company_id` | Có | employee_id | cc1_hr_work_entry/models/work_entry_log.py:130 |
| `real_duty_working_days` | `_compute_real_duty_working_days` | Không | start_date, end_date, contract_ids | cc1_hr_work_entry/models/work_entry_log.py:252 |
| `warning_missing_work_entries` | `_compute_warning_missing_work_entries` | Không | start_date, end_date, contract_ids, start_date, end_date, contract_ids | hotfix_cc1_hcm/models/work_entry_log.py:12 |
| `missing_work_days` | `_compute_warning_missing_work_entries` | Không | start_date, end_date, contract_ids, start_date, end_date, contract_ids | hotfix_cc1_hcm/models/work_entry_log.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_work_log_dates` | start_date, end_date, employee_id | You've already requested a work log for %(employee_name)s from %(created_start)s to %(created_end)s which overlaps with this period: %(start)s - %(end)s; You've already requested a work log for %(employee_name)s from %(created_start)s to %(created_end)s which overlaps with this period: %(start)s - %(end)s | cc1_hr_work_entry/models/work_entry_log.py:64 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Refresh Work Entries | `action_refresh_work_entries` | object | state != 'draft' | - | - | cc1_hr_work_entry |
| Regenerate Work Entries | `action_regenerate_work_entries` | object | state != 'draft' or not contract_ids | hr_contract.group_hr_contract_manager | This action will delete all existing work entries for the selected period and regenerate them. Are you sure you want to continue? | cc1_hr_work_entry |
| - | `action_open_work_entries` | object | - | - | - | cc1_hr_work_entry |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_warning_missing_work_entries`
Decorator: `api.depends('start_date', 'end_date', 'contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/work_entry_log.py:25 | Không | - | missing_work_days, warning_missing_work_entries | - | - | - | - | - |
| 2 | hotfix_cc1_hcm | Tùy chỉnh Xboss | models/work_entry_log.py:12 | Không | - | missing_work_days, warning_missing_work_entries | - | - | - | - | - |

### `_compute_work_entry_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:187 | Không | - | work_entry_ids | - | - | - | - | - |
| 2 | cc1_hr_payrol_attendance_planning_overtime | Tùy chỉnh Xboss | models/work_entry_log.py:6 | Có | 0/4 | work_entry_ids | - | - | - | - | - |

### `_check_we_undefined_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:386 | Không | - | - | - | - | - | - | - |

### `_check_work_log_dates`
Decorator: `api.constrains('start_date', 'end_date', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:64 | Không | - | - | - | - | - | You've already requested a work log for %(employee_name)s from %(created_start)s to %(created_end)s which overlaps with this period: %(start)s - %(end)s; You've already requested a work log for %(empl | - |

### `_compute_calendar_working_days_hours`
Decorator: `api.depends('start_date', 'end_date', 'contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:306 | Không | - | work_days, work_hours | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:130 | Không | - | company_id | - | - | - | - | - |

### `_compute_contract_ids`
Decorator: `api.depends('employee_id', 'start_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:172 | Không | - | contract_ids | - | - | - | - | - |

### `_compute_duration`
Decorator: `api.depends('work_entry_ids.duration')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:228 | Không | - | duration, duration_days | - | - | - | - | - |

### `_compute_duty_working_days_hours`
Decorator: `api.depends('start_date', 'end_date', 'contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:245 | Không | - | duty_working_days, duty_working_hours | - | - | - | - | gọi _get_duty_working_days_hours |

### `_compute_end_date`
Decorator: `api.depends('start_date', 'batch_id.end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:154 | Không | - | end_date | - | - | - | - | - |

### `_compute_has_conflict`
Decorator: `api.depends('work_entry_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:235 | Không | - | has_conflict | - | - | - | - | - |

### `_compute_is_wrong_duration`
Decorator: `api.depends('start_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:165 | Không | - | is_wrong_duration | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('employee_id', 'start_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:115 | Không | - | name | - | - | - | - | - |

### `_compute_real_duty_working_days`
Decorator: `api.depends('start_date', 'end_date', 'contract_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:252 | Không | - | real_duty_working_days | - | - | - | - | - |

### `_compute_start_date`
Decorator: `api.depends('batch_id.start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:140 | Không | - | start_date | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('batch_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:179 | Không | - | state | - | - | - | - | - |

### `_compute_work_entries_count`
Decorator: `api.depends('work_entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:240 | Không | - | work_entries_count | - | - | - | - | - |

### `_format_date_cached`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:107 | Không | - | - | - | - | - | - | - |

### `_get_duty_working_days_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:258 | Không | - | log.id | - | - | - | - | - |

### `_get_paid_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:219 | Không | - | - | - | - | - | - | - |

### `_get_period_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:96 | Không | - | - | - | - | - | - | gọi _format_date_cached |

### `_get_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:298 | Không | - | - | - | - | - | - | - |

### `_get_schedule_period_start`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:134 | Không | - | - | - | - | - | - | - |

### `_get_schedule_timedelta`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:149 | Không | - | - | - | - | - | - | - |

### `_recompute_work_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:338 | Không | - | - | - | - | - | - | gọi _compute_calendar_working_days_hours,_compute_contract_ids,_compute_duty_working_days_hours,_compute_work_entry_ids |

### `_refresh_draft_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:350 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:370 | Không | - | state | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:383 | Không | - | state | - | - | - | - | - |

### `action_open_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:390 | Không | - | - | - | - | - | - | - |

### `action_refresh_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:354 | Không | - | - | - | - | - | - | gọi _refresh_draft_work_entries |

### `action_regenerate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:357 | Không | - | - | tạo hr.work.entry.regeneration.wizard | - | - | - | - |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log.py:376 | Không | - | state | - | - | - | Please resolve the work entry conflicts before approving the log | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_work_entry_log | Work Logs | tree,kanban,form | - | {'create': False, 'edit': False, 'delete': False} | cc1_hr_work_entry |
| action_hr_work_entry_log_employee | Work Logs | tree,kanban,form | ['\|', ('employee_id.user_id', '=', uid), ('employee_id.department_id.manager_id.user_id', '=', uid)] | {'create': False, 'edit': False, 'delete': False, 'search_default_my_work_logs': 1} | cc1_hcm |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_work_entry_log | Work Logs | xb_hr_work_entry_contract.menu_hr_payroll_work_entries_root | - | cc1_hr_work_entry |
| menu_hr_work_entry_log | Work Logs | cc1_hr_manual_attendance.menu_hr_attendance_data | - | cc1_hcm |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_work_entry_log_confirmation | Biểu mẫu - Gửi email xác nhận phiếu công | Xác nhận phiếu công | {{ object.employee_id.work_email }} | - | cc1_hr_work_entry |
| email_template_work_entry_log_reminder | Biểu mẫu - Gửi email nhắc nhở kiểm tra công hàng tuần | Nhắc nhở kiểm tra công | {{ object.employee_id.work_email }} | - | cc1_hr_work_entry |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| work_entry_log_comp_rule | Work Log: multi-company rule | [('company_id', 'in', company_ids)] | - | - | cc1_hr_work_entry |
| hr_work_entry_log_hr_user_rule | Work Entry Log: HR User | [(1, '=', 1)] | ['hr.group_hr_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_hcm |
| hr_work_entry_log_employee_rule | CC1: Work Entry Log Employee | ['\|', ('employee_id.user_id', '=', user.id), ('employee_id.parent_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWCD | cc1_hr_work_entry |
| `hr.group_hr_manager` | RWCD | cc1_hr_work_entry |
| `base.group_user` | R--- | cc1_hcm |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log.py:27 | Trường is_wrong_duration không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log.py:36 | Trường compute_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log.py:45 | Trường duration không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log.py:47 | Trường duty_working_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log.py:49 | Trường work_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm/models/work_entry_log.py:17 | Trường missing_work_days không có trên view nào đã quét |
