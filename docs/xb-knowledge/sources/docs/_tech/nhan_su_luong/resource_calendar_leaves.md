# Hồ sơ kỹ thuật: `resource.calendar.leaves`

Mô tả: Resource Time Off Detail  
Loại: model  
Thuộc tính: _description=Resource Time Off Detail, _order=date_from

## Số liệu

- Trường: 12 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 31 (ghi đè hàm chuẩn 6, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 6
- Phát hiện: {'Cao': 1, 'Trung bình': 9, 'Thấp': 1, 'Thông tin': 10}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| resource | Chuẩn Odoo | define | models/resource_calendar_leaves.py:11 |
| xb_resource | Tùy chỉnh Xboss | extend | models/resource_calendar_leaves.py:4 |
| hr_attendance | Chuẩn Odoo | extend | models/resource_calendar_leaves.py:9 |
| hr_contract | Chuẩn Odoo | extend | models/resource_calendar_leaves.py:9 |
| hr_holidays | Chuẩn Odoo | extend | models/resource.py:9 |
| hr_work_entry | Chuẩn Odoo | extend | models/resource.py:23 |
| xb_hr_holidays | Tùy chỉnh Xboss | extend | models/resource_calendar_leaves.py:5 |
| xb_hr_public_holiday | Tùy chỉnh Xboss | extend | models/resource_calendar_leaves.py:7 |
| xb_hr_attendance_validation | Tùy chỉnh Xboss | extend | models/resource_calendar_leaves.py:6 |
| xb_planning_holidays | Tùy chỉnh Xboss | extend | models/resource_calendar_leave.py:9 |
| xb_hr_work_entry_holidays | Tùy chỉnh Xboss | extend | models/resource_calendar_leaves.py:5 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/resource_calendar_leave.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reason | `name` | Char | Chuẩn Odoo | - | - | - | - | - | resource:35 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | True | lambda self: self.env.company | compute `_compute_company_id` (lưu) | res.company | resource:36 | - |
| Working Hours | `calendar_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_calendar_id` (lưu) | resource.calendar | resource:39 | - |
| Start Date | `date_from` | Datetime | Chuẩn Odoo | True | - | - | - | - | resource:45 | - |
| End Date | `date_to` | Datetime | Chuẩn Odoo | True | False | - | compute `_compute_date_to` (lưu) | - | resource:46 | - |
| Resource | `resource_id` | Many2one | Chuẩn Odoo | - | - | - | - | resource.resource | resource:47 | - |
| - | `time_type` | Selection | Chuẩn Odoo | - | - | leave | - | `leave` = Time Off; `other` = Other | resource:50 | - |
| Holiday | `holiday` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_resource:7 | - |
| Working Period? | `is_working_day` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_resource:8 | - |
| Time Off Request | `holiday_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.leave | hr_holidays:12 | - |
| Work Entry Type | `work_entry_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.work.entry.type | hr_work_entry:26 | - |
| Public Holiday | `public_holiday_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.public.holiday | xb_hr_public_holiday:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `calendar_id` | action_context | active_id | resource resource_calendar_leaves_action_from_calendar |
| `calendar_id` | action_context | active_id | resource resource_calendar_closing_days |
| `calendar_id` | action_context | active_id | resource resource_calendar_resources_leaves |
| `calendar_id` | action_context | active_id | hr_holidays resource_calendar_global_leaves_action_from_calendar |
| `calendar_id` | compute | ['resource_id.calendar_id'] | hr_contract |
| `company_id` | field_default | lambda self: self.env.company | resource |
| `company_id` | compute | ['calendar_id'] | resource |
| `date_to` | compute | ['date_from'] | resource |
| `is_working_day` | field_default | - | xb_resource |
| `time_type` | field_default | leave | resource |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_resource` | resource_id | - | resource/models/resource_calendar_leaves.py:79 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | calendar_id | resource/models/resource_calendar_leaves.py:59 |
| `calendar_id` | `_compute_calendar_id` | Có | resource_id.calendar_id | hr_contract/models/resource_calendar_leaves.py:12 |
| `date_to` | `_compute_date_to` | Có | date_from | resource/models/resource_calendar_leaves.py:64 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `check_dates` | date_from, date_to | The start date of the time off must be earlier than the end date. | resource/models/resource_calendar_leaves.py:74 |
| `_check_compare_dates` | date_from, date_to, calendar_id | Two public holidays cannot overlap each other for the same working hours. | hr_holidays/models/resource.py:15 |
| `_unlink_if_has_payslips` | - | Could not remove the resource leave related to the time off '%s' while it is still referred by the payslip '%s'. Please cancel the payslip first. | xb_hr_payroll/models/resource_calendar_leave.py:9 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/resource_calendar_leaves.py:39 | Có | 1/3 | - | - | - | 1 | - | gọi _get_employee_dates |
| 2 | hr_holidays | Chuẩn Odoo | models/resource.py:143 | Có | 1/3 | - | - | - | - | - | gọi _get_time_domain_dict,_reevaluate_leaves |
| 3 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:18 | Có | 3/3 | - | - | - | 2 | - | ghi đè chuẩn; gọi _get_affected_hr_attendance,_get_fields_to_trigger_recompute_hr_attendance |
| 4 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:95 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _recompute_effected_shifts_in_leave_periods |
| 5 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:110 | Có | 1/2 | - | - | - | 1 | - | ghi đè chuẩn; nuốt lỗi; gọi _get_calendar_to_regen_work_entries |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/resource_calendar_leaves.py:32 | Có | 0/3 | - | tạo ? | - | 1 | - | - |
| 2 | hr_holidays | Chuẩn Odoo | models/resource.py:136 | Có | 1/3 | - | tạo ? | - | - | - | gọi _prepare_public_holidays_values,_reevaluate_leaves |
| 3 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:11 | Có | 0/3 | - | tạo ? | - | 1 | - | ghi đè chuẩn |
| 4 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:90 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/resource_calendar_leaves.py:48 | Có | 1/2 | - | - | - | 1 | - | gọi _get_employee_dates |
| 2 | hr_holidays | Chuẩn Odoo | models/resource.py:151 | Có | 1/2 | - | - | - | - | - | gọi _get_time_domain_dict,_reevaluate_leaves |
| 3 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:30 | Có | 1/3 | - | - | - | 1 | - | ghi đè chuẩn; gọi _get_affected_hr_attendance |
| 4 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:101 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_list_domain_for_recompute_shifts,_recompute_effected_shifts_in_leave_periods |

### `_compute_calendar_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:54 | Không | - | calendar_id | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | models/resource_calendar_leaves.py:12 | Có | 4/0 | - | - | - | - | - | - |

### `_convert_timezone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:88 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_public_holiday | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:19 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_copy_leave_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:82 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry | Chuẩn Odoo | models/resource.py:30 | Có | 0/2 | work_entry_type_id | - | - | - | - | - |

### `_get_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:34 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:19 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_public_holidays_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:117 | Không | - | date_from, date_to | - | - | - | - | gọi _convert_timezone,_ensure_datetime |
| 2 | xb_hr_public_holiday | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:12 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_recompute_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:23 | Không | - | state | - | - | 2 | - | gọi _get_domain |
| 2 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:8 | Có | 0/2 | - | - | - | - | - | gọi _regenerate_work_entries |

### `_check_compare_dates`
Decorator: `api.constrains('date_from', 'date_to', 'calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:15 | Không | - | - | - | - | - | Two public holidays cannot overlap each other for the same working hours. | - |

### `_compute_company_id`
Decorator: `api.depends('calendar_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:59 | Không | - | company_id | - | - | - | - | - |

### `_compute_date_to`
Decorator: `api.depends('date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:64 | Không | - | date_to | - | - | - | - | - |

### `_ensure_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:104 | Không | - | - | - | - | - | - | - |

### `_get_affected_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:41 | Không | - | - | - | - | 1 | - | gọi _prepare_affected_hr_attendance_domain |

### `_get_calendar_to_regen_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:71 | Không | - | date_from, date_to | - | - | - | - | - |

### `_get_employee_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/resource_calendar_leaves.py:12 | Không | - | - | - | - | - | - | - |

### `_get_fields_to_trigger_recompute_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:38 | Không | - | - | - | - | - | - | - |

### `_get_list_domain_for_recompute_shifts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:53 | Không | - | - | - | - | - | - | gọi _process_shifts_domain |

### `_get_time_domain_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:44 | Không | - | - | - | - | - | - | - |

### `_get_work_entries_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:15 | Không | - | - | - | - | - | - | - |

### `_prepare_affected_hr_attendance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:44 | Không | - | - | - | - | - | - | - |

### `_process_shifts_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:12 | Không | - | - | - | - | - | - | - |

### `_recompute_effected_shifts_in_leave_periods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:64 | Không | - | - | - | - | - | - | gọi _get_list_domain_for_recompute_shifts,_recompute_shifts_in_leave_periods |

### `_recompute_shifts_in_leave_periods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/resource_calendar_leave.py:76 | Không | - | - | - | - | - | - | gọi _process_shifts_domain |

### `_reevaluate_leaves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:51 | Không | - | state | - | - | 2 | - | ref hr_holidays.holiday_status_sl; gọi _get_domain |

### `_regen_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:47 | Không | - | active | tạo hr.work.entry | - | 1 | - | - |

### `_regenerate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/resource_calendar_leaves.py:27 | Không | - | state | tạo ? | - | - | - | gọi _get_work_entries_domain |

### `_unlink_if_has_payslips`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/resource_calendar_leave.py:9 | Không | - | - | - | - | 2 | Could not remove the resource leave related to the time off '%s' while it is still referred by the payslip '%s'. Please cancel the payslip first. | - |

### `check_dates`
Decorator: `api.constrains('date_from', 'date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:74 | Không | - | - | - | - | - | The start date of the time off must be earlier than the end date. | - |

### `default_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:16 | Có | 0/2 | - | - | - | - | - | - |

### `onchange_resource`
Decorator: `api.onchange('resource_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar_leaves.py:79 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_resource_calendar_leave_tree | Resource Time Off | tree,form,calendar | - | - | resource |
| resource_calendar_leaves_action_from_calendar | Resource Time Off | tree,form,calendar | - | {             'default_calendar_id': active_id,             'search_default_calendar_id': active_id} | resource |
| resource_calendar_closing_days | Closing Days | calendar,tree,form | [('calendar_id','=',active_id), ('resource_id','=',False)] | {'default_calendar_id': active_id} | resource |
| resource_calendar_resources_leaves | Resources Time Off | calendar,tree,form | [('calendar_id','=',active_id), ('resource_id','!=',False)] | {'default_calendar_id': active_id} | resource |
| resource_calendar_global_leaves_action_from_calendar | Resource Time Off | tree | ['&', ('resource_id', '=', False), ('calendar_id', 'in', (active_id, False))] | {             'default_calendar_id': active_id,             'search_default_filter_date': True} | hr_holidays |
| open_view_public_holiday | Public Holidays | tree,form | [('resource_id', '=', False)] | {             'search_default_filter_date': True} | hr_holidays |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_view_resource_calendar_leaves_search | - | menu_resource_config | - | resource |
| hr_holidays_public_time_off_menu_configuration | Public Holidays | menu_hr_holidays_configuration | hr_holidays.group_hr_holidays_manager | hr_holidays |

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
| resource_calendar_leaves_rule_group_user_create | resource.calendar.leaves: employee reads own or global | ['\|', ('resource_id', '=', False), ('resource_id.user_id', 'in', [False, user.id])] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | resource |
| resource_calendar_leaves_rule_group_user_modify | resource.calendar.leaves: employee modifies own | [('resource_id', '!=', False), ('resource_id.user_id', 'in', [False, user.id])] | ['base.group_user'] | {'read': 'False'} | resource |
| resource_calendar_leaves_rule_group_admin_modify | resource.calendar.leaves: admin modifies global | [('resource_id', '=', False)] | ['base.group_erp_manager'] | {'read': 'False'} | resource |
| resource_calendar_leaves_rule_multi_company | resource.calendar.leaves: multi-company rule | [('company_id', 'in', company_ids + [False])] | - | - | resource |
| resource_leaves_base_user | Time Off Resources: Approver | [(1,'=',1)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_holidays |
| resource_leaves_holidays_user | Time Off Resources: All Approver | [(1,'=',1)] | ['hr_holidays.group_hr_holidays_user'] | - | hr_holidays |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | resource |
| `base.group_system` | RWCD | resource |
| `hr_holidays.group_hr_holidays_user` | RWCD | hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_erp_manager` | Access Rights | group_user |
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_holidays.group_hr_holidays_user` | Officer: Manage all requests | hr_holidays.group_hr_holidays_responsible |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_public_holiday/models/resource_calendar_leaves.py:19 _convert_timezone | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_hr_attendance_validation/models/resource_calendar_leaves.py:11 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_attendance_validation/models/resource_calendar_leaves.py:18 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_holidays/models/resource_calendar_leaves.py:110 write | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_hr_work_entry_holidays/models/resource_calendar_leaves.py:110 write | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_hr_attendance_validation/models/resource_calendar_leaves.py:30 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_holidays/models/resource_calendar_leaves.py:23 _recompute_leaves | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_attendance_validation/models/resource_calendar_leaves.py:41 _get_affected_hr_attendance | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_holidays/models/resource_calendar_leaves.py:47 _regen_work_entries | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/resource_calendar_leave.py:9 _unlink_if_has_payslips | Chạy quyền hệ thống (2 chỗ) |
| field_not_on_view | Thấp | xb_hr_public_holiday/models/resource_calendar_leaves.py:10 | Trường public_holiday_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/resource_calendar_leaves.py:11 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning_holidays/models/resource_calendar_leave.py:90 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/resource_calendar_leaves.py:18 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning_holidays/models/resource_calendar_leave.py:95 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_holidays/models/resource_calendar_leaves.py:110 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/resource_calendar_leaves.py:30 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning_holidays/models/resource_calendar_leave.py:101 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_holidays/models/resource_calendar_leaves.py:19 _get_domain | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_public_holiday/models/resource_calendar_leaves.py:19 _convert_timezone | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_public_holiday/models/resource_calendar_leaves.py:12 _prepare_public_holidays_values | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hr_attendance (models/resource_calendar_leaves.py:32), Chuẩn Odoo, gọi super
  2. hr_holidays (models/resource.py:136), Chuẩn Odoo, gọi super
  3. xb_hr_attendance_validation (models/resource_calendar_leaves.py:11), Tùy chỉnh Xboss, gọi super
  4. xb_planning_holidays (models/resource_calendar_leave.py:90), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _prepare_public_holidays_values; _reevaluate_leaves
- Chạy quyền hệ thống (sudo) ở: hr_attendance:32, xb_hr_attendance_validation:11
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
