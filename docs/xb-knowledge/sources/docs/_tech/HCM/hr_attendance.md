# Hồ sơ kỹ thuật: `hr.attendance`

Mô tả: Attendance  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Attendance, _order=check_in desc

## Số liệu

- Trường: 45 (Xboss 24, chuẩn bị sửa 1)
- Hàm: 45 (ghi đè hàm chuẩn 6, ghi đè không gọi super 0)
- Nút: 2 (Xboss 0); báo cáo 0; cron 1; record rule 6
- Phát hiện: {'Cao': 1, 'Trung bình': 6, 'Thấp': 10, 'Thông tin': 8}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_attendance | Chuẩn Odoo | define | models/hr_attendance.py:23 |
| xb_hr_attendance | Tùy chỉnh Xboss | extend | models/hr_attendance.py:4 |
| xb_hr_attendance_gantt | Tùy chỉnh Xboss | extend | models/hr_attendance.py:9 |
| xb_attendance_device | Tùy chỉnh Xboss | extend | models/hr_attendance.py:4 |
| xb_hr_attendance_validation | Tùy chỉnh Xboss | extend | models/hr_attendance.py:13 |
| xb_hr_manual_attendance | Tùy chỉnh Xboss | extend | models/hr_attendance.py:4 |
| cc1_hr_attendance_validation | Tùy chỉnh Xboss | extend | models/hr_attendance.py:10 |
| xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | extend | models/hr_attendance.py:8 |
| xb_hr_overtime_attendance | Tùy chỉnh Xboss | extend | models/hr_attendance.py:4 |
| xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | extend | models/hr_attendance.py:3 |
| cc1_qr_attendance | Tùy chỉnh Xboss | extend | models/hr_attendance.py:3 |
| import_bridge_adv_axis | Tùy chỉnh Xboss | extend | models/product.py:34 |
| cc1_hr_manual_attendance_patch | Tùy chỉnh Xboss | extend | models/hr_attendance.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee | `employee_id` | Many2one | Chuẩn Odoo | True | - | _default_employee | - | hr.employee | hr_attendance:32 | - |
| Department | `department_id` | Many2one | Chuẩn Odoo | - | True | - | related `employee_id.department_id` | hr.department | hr_attendance:33 | - |
| Check In | `check_in` | Datetime | Chuẩn Odoo | True | - | fields.Datetime.now | - | - | hr_attendance:35 | - |
| Check Out | `check_out` | Datetime | Chuẩn Odoo | - | - | - | - | - | hr_attendance:36 | - |
| Worked Hours | `worked_hours` | Float | Chuẩn Odoo | - | True | - | compute `_compute_worked_hours` (lưu) | - | hr_attendance:37 | - |
| Color | `color` | Integer | Chuẩn bị ghi đè | - | - | - | compute `_compute_color` | - | hr_attendance:38 | xb_hr_attendance_gantt |
| Over Time | `overtime_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_overtime_hours` (lưu) | - | hr_attendance:39 | - |
| Latitude | `in_latitude` | Float | Chuẩn Odoo | - | True | - | - | - | hr_attendance:40 | - |
| Longitude | `in_longitude` | Float | Chuẩn Odoo | - | True | - | - | - | hr_attendance:41 | - |
| Country | `in_country_name` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:42 | - |
| City | `in_city` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:43 | - |
| IP Address | `in_ip_address` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:44 | - |
| Browser | `in_browser` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:45 | - |
| Mode | `in_mode` | Selection | Chuẩn Odoo | - | True | manual | - | `kiosk` = Kiosk; `systray` = Systray; `manual` = Manual | hr_attendance:46 | - |
| - | `out_latitude` | Float | Chuẩn Odoo | - | True | - | - | - | hr_attendance:52 | - |
| - | `out_longitude` | Float | Chuẩn Odoo | - | True | - | - | - | hr_attendance:53 | - |
| - | `out_country_name` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:54 | - |
| - | `out_city` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:55 | - |
| - | `out_ip_address` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:56 | - |
| - | `out_browser` | Char | Chuẩn Odoo | - | True | - | - | - | hr_attendance:57 | - |
| - | `out_mode` | Selection | Chuẩn Odoo | - | True | manual | - | `kiosk` = Kiosk; `systray` = Systray; `manual` = Manual | hr_attendance:58 | - |
| - | `overtime_progress` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_overtime_progress` | - | xb_hr_attendance_gantt:13 | - |
| Checkin Device | `checkin_device_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | attendance.device | xb_attendance_device:7 | - |
| Checkout Device | `checkout_device_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | attendance.device | xb_attendance_device:9 | - |
| Working Schedule | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_valid_check_in_check_out` (lưu) | resource.calendar | xb_hr_attendance_validation:16 | - |
| Valid Check-in | `valid_check_in` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_valid_check_in_check_out` (lưu) | - | xb_hr_attendance_validation:19 | - |
| Valid Check-out | `valid_check_out` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_valid_check_in_check_out` (lưu) | - | xb_hr_attendance_validation:22 | - |
| Late Coming Hours | `late_attendance_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_late_attendance_hours` (lưu) | - | xb_hr_attendance_validation:26 | - |
| Early Leave Hours | `early_leave_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_early_leave_hours` (lưu) | - | xb_hr_attendance_validation:29 | - |
| Valid Attendance Hours | `valid_worked_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_valid_worked_hours` (lưu) | - | xb_hr_attendance_validation:33 | - |
| Auto Check-out | `auto_checkout` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_attendance_validation:38 | - |
| Manual Checkout Modification By | `manual_checkout_by_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_hr_attendance_validation:39 | - |
| Days Crossing | `days_crossing` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_days_crossing` (lưu) | - | xb_hr_attendance_validation:42 | - |
| Manual Attendance | `manual_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.manual.attendance | xb_hr_manual_attendance:7 | - |
| Overtime Plan Lines | `overtime_plan_line_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | hr.overtime.plan.line | xb_hr_overtime_attendance:7 | - |
| Overtime Plans | `overtime_plan_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | hr.overtime.plan | xb_hr_overtime_attendance:10 | - |
| Attendance Date | `attendance_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_qr_attendance:6 | - |
| Is QR Attendance | `is_qr_attendance` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_qr_attendance:7 | - |
| Partner Name | `partner_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:37 | - |
| Color | `extra_color` | Char | Tùy chỉnh Xboss | - | - | - | - | - | import_bridge_adv_axis:38 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | cc1_hr_manual_attendance_patch:7 | - |
| - | `old_checkin` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_manual_attendance_patch:8 | - |
| - | `old_checkout` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_manual_attendance_patch:9 | - |
| - | `is_overide_manual` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_manual_attendance_patch:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | cc1_hr_manual_attendance_patch |
| `check_in` | field_default | fields.Datetime.now | hr_attendance |
| `color` | compute | - | hr_attendance |
| `days_crossing` | compute | ['resource_calendar_id', 'check_in', 'check_out'] | xb_hr_attendance_validation |
| `department_id` | related | employee_id.department_id | - |
| `early_leave_hours` | compute | ['resource_calendar_id', 'check_out', 'valid_check_out', 'valid_worked_hours'] | xb_hr_attendance_validation |
| `employee_id` | field_default | _default_employee | hr_attendance |
| `in_mode` | field_default | manual | hr_attendance |
| `late_attendance_hours` | compute | ['resource_calendar_id', 'check_in', 'valid_check_in', 'valid_worked_hours'] | xb_hr_attendance_validation |
| `out_mode` | field_default | manual | hr_attendance |
| `overtime_hours` | compute | ['worked_hours'] | hr_attendance |
| `overtime_progress` | compute | - | xb_hr_attendance_gantt |
| `resource_calendar_id` | compute | ['employee_id', 'check_in', 'check_out', 'employee_id', 'check_in', 'check_out'] | cc1_hr_attendance_validation |
| `valid_check_in` | compute | ['employee_id', 'check_in', 'check_out', 'employee_id', 'check_in', 'check_out'] | cc1_hr_attendance_validation |
| `valid_check_out` | compute | ['employee_id', 'check_in', 'check_out', 'employee_id', 'check_in', 'check_out'] | cc1_hr_attendance_validation |
| `valid_worked_hours` | compute | ['resource_calendar_id', 'check_in', 'check_out', 'employee_id'] | xb_hr_attendance_validation |
| `worked_hours` | compute | ['check_in', 'check_out', 'employee_id'] | xb_hr_attendance |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `worked_hours` | `_compute_worked_hours` | Có | check_in, check_out, employee_id | xb_hr_attendance/models/hr_attendance.py:9 |
| `color` | `_compute_color` | Không | - | hr_attendance/models/hr_attendance.py:64 |
| `overtime_hours` | `_compute_overtime_hours` | Có | worked_hours | hr_attendance/models/hr_attendance.py:72 |
| `overtime_progress` | `_compute_overtime_progress` | Không | - | xb_hr_attendance_gantt/models/hr_attendance.py:15 |
| `resource_calendar_id` | `_compute_valid_check_in_check_out` | Có | employee_id, check_in, check_out, employee_id, check_in, check_out | cc1_hr_attendance_validation/models/hr_attendance.py:14 |
| `valid_check_in` | `_compute_valid_check_in_check_out` | Có | employee_id, check_in, check_out, employee_id, check_in, check_out | cc1_hr_attendance_validation/models/hr_attendance.py:14 |
| `valid_check_out` | `_compute_valid_check_in_check_out` | Có | employee_id, check_in, check_out, employee_id, check_in, check_out | cc1_hr_attendance_validation/models/hr_attendance.py:14 |
| `late_attendance_hours` | `_compute_late_attendance_hours` | Có | resource_calendar_id, check_in, valid_check_in, valid_worked_hours | xb_hr_attendance_validation/models/hr_attendance.py:183 |
| `early_leave_hours` | `_compute_early_leave_hours` | Có | resource_calendar_id, check_out, valid_check_out, valid_worked_hours | xb_hr_attendance_validation/models/hr_attendance.py:192 |
| `valid_worked_hours` | `_compute_valid_worked_hours` | Có | resource_calendar_id, check_in, check_out, employee_id | xb_hr_attendance_validation/models/hr_attendance.py:201 |
| `days_crossing` | `_compute_days_crossing` | Có | resource_calendar_id, check_in, check_out | xb_hr_attendance_validation/models/hr_attendance.py:154 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_validity_check_in_check_out` | check_in, check_out | "Check Out" time cannot be earlier than "Check In" time. | hr_attendance/models/hr_attendance.py:192 |
| `_check_validity` | check_in, check_out, employee_id | - | xb_attendance_device/models/hr_attendance.py:15 |
| `_unlink_if_manual` | - | You cannot delete an attendance linked to a manual attendance. Please cancel manual attendance instead. | xb_hr_manual_attendance/models/hr_attendance.py:10 |
| `_unlink_except_validated_work_entries` | - | This attendance record is linked to a validated working entry. You can't delete it. | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:42 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| View on Maps | `action_in_attendance_maps` | object | - | - | - | hr_attendance |
| View on Maps | `action_out_attendance_maps` | object | - | - | - | hr_attendance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:434 | Có | 2/2 | - | - | - | 1 | Do not have access, user cannot edit the attendances that are not their own or if they are not the attendance manager of the employee. | gọi _get_attendances_dates,_update_overtime |
| 2 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:46 | Có | 1/0 | manual_checkout_by_user_id | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:30 | Có | 0/6 | - | - | - | - | - | ghi đè chuẩn; gọi _update_work_entries |

### `_check_validity`
Decorator: `api.constrains('check_in', 'check_out', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:200 | Không | - | - | - | - | - | Cannot create new attendance record for %(empl_name)s, the employee was already checked in on %(datetime)s; Cannot create new attendance record for %(empl_name)s, the employee hasn't checked out since | - |
| 2 | xb_attendance_device | Tùy chỉnh Xboss | models/hr_attendance.py:15 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_valid_check_in_check_out`
Decorator: `api.depends('employee_id', 'check_in', 'check_out')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:52 | Không | - | resource_calendar_id, valid_check_in, valid_check_out | - | - | - | - | gọi _filter_work_intervals |
| 2 | cc1_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:14 | Không | - | resource_calendar_id, valid_check_in, valid_check_out | - | - | - | - | gọi _filter_work_intervals |

### `_compute_worked_hours`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:161 | Không | - | worked_hours | - | - | - | - | - |
| 2 | xb_hr_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:9 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_employee_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:156 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:14 | Có | 3/0 | - | - | - | - | - | ghi đè chuẩn; gọi _get_employee_contracts |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:429 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 2 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:22 | Có | 2/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:450 | Có | 1/2 | - | - | - | - | - | gọi _get_attendances_dates,_update_overtime |
| 2 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:47 | Có | 3/1 | - | - | - | - | - | ghi đè chuẩn; gọi _cancel_work_entries |

### `_auto_checkout`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:229 | Không | - | auto_checkout, check_out | - | - | - | Only users who are granted for '%s' can do auto-checkout action. | ref hr_attendance.group_hr_attendance_officer; gọi _filterred_auto_checkout_candidates |

### `_cancel_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:125 | Không | - | - | ghi hr.work.entry | - | 1 | - | - |

### `_check_validity_check_in_check_out`
Decorator: `api.constrains('check_in', 'check_out')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:192 | Không | - | - | - | - | - | "Check Out" time cannot be earlier than "Check In" time. | - |

### `_compute_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:64 | Không | - | color | - | - | - | - | - |

### `_compute_days_crossing`
Decorator: `api.depends('resource_calendar_id', 'check_in', 'check_out')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:154 | Không | - | days_crossing | - | 1 | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('employee_id', 'check_in', 'check_out')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:140 | Không | - | - | - | - | - | - | - |

### `_compute_early_leave_hours`
Decorator: `api.depends('resource_calendar_id', 'check_out', 'valid_check_out', 'valid_worked_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:192 | Không | - | early_leave_hours | - | - | - | - | - |

### `_compute_late_attendance_hours`
Decorator: `api.depends('resource_calendar_id', 'check_in', 'valid_check_in', 'valid_worked_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:183 | Không | - | late_attendance_hours | - | - | - | - | - |

### `_compute_overtime_hours`
Decorator: `api.depends('worked_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:72 | Không | - | overtime_hours | - | 1 | - | - | - |

### `_compute_overtime_progress`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_gantt | Tùy chỉnh Xboss | models/hr_attendance.py:15 | Không | - | overtime_progress | - | - | - | - | - |

### `_compute_valid_worked_hours`
Decorator: `api.depends('resource_calendar_id', 'check_in', 'check_out', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:201 | Không | - | valid_worked_hours | - | - | - | - | - |

### `_cron_auto_checkout`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:241 | Không | - | - | - | - | - | - | - |

### `_default_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:29 | Không | - | - | - | - | - | - | - |

### `_filter_work_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:121 | Không | - | employee_id | - | - | - | - | - |

### `_filterred_auto_checkout_candidates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:226 | Không | - | - | - | - | - | - | gọi _prepare_auto_checkout_candidates_domain |

### `_gantt_progress_bar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_gantt | Tùy chỉnh Xboss | models/hr_attendance.py:32 | Không | - | - | - | - | - | - | gọi _gantt_progress_bar_employee_ids |

### `_gantt_progress_bar_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_gantt | Tùy chỉnh Xboss | models/hr_attendance.py:37 | Không | - | employee.id | - | - | - | - | - |

### `_generate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:56 | Không | - | active, attendance_id | tạo hr.work.entry | - | 4 | - | - |

### `_get_attendances_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:253 | Không | - | - | - | - | - | - | - |

### `_get_day_start_and_day`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:243 | Không | - | - | - | - | - | - | - |

### `_get_employee_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:11 | Không | - | - | - | - | 1 | - | - |

### `_get_employee_qr_hr_attendance_on_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:9 | Không | - | - | - | - | - | - | - |

### `_get_overtime_leave_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:266 | Không | - | - | - | - | - | - | - |

### `_get_pre_post_work_time`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:377 | Không | - | - | - | - | - | - | - |

### `_get_worked_hours_in_range`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:168 | Không | - | - | - | - | - | - | gọi _get_employee_calendar |

### `_prepare_attendance_work_entry_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:138 | Không | - | - | - | - | - | - | ref hr_work_entry.work_entry_type_attendance |

### `_prepare_auto_checkout_candidates_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:218 | Không | - | - | - | - | - | - | - |

### `_unlink_except_validated_work_entries`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:42 | Không | - | - | - | - | 1 | This attendance record is linked to a validated working entry. You can't delete it. | - |

### `_unlink_if_manual`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:10 | Không | - | - | - | - | - | You cannot delete an attendance linked to a manual attendance. Please cancel manual attendance instead. | - |

### `_update_overtime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:269 | Không | - | duration, duration_real | tạo hr.attendance.overtime | - | 4 | - | gọi _get_attendances_dates |

### `_update_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_attendance | Tùy chỉnh Xboss | models/hr_attendance.py:131 | Không | - | - | - | - | - | - | gọi _cancel_work_entries,_generate_work_entries |

### `action_auto_checkout`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:237 | Không | - | - | - | - | - | - | gọi _auto_checkout |

### `action_compute_valid_check_in_check_out`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_validation | Tùy chỉnh Xboss | models/hr_attendance.py:214 | Không | - | - | - | - | - | - | gọi _compute_valid_check_in_check_out |

### `action_in_attendance_maps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:460 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_out_attendance_maps`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:468 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/hr_attendance.py:457 | Không | - | - | - | - | - | You cannot duplicate an attendance. | **ghi đè không super** |

### `gantt_progress_bar`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_gantt | Tùy chỉnh Xboss | models/hr_attendance.py:23 | Không | - | - | - | - | - | - | gọi _gantt_progress_bar |

### `get_gantt_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_attendance_gantt | Tùy chỉnh Xboss | models/hr_attendance.py:59 | Có | 2/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_attendance_action | Attendances | tree,form | - | {                 "search_default_employee": 1             } | hr_attendance |
| hr_attendance_reporting | Attendances | graph,pivot | - | {                 "search_default_groupby_name" : 1,                 "search_default_employee": 1,                 "search_default_last_three_months": 1             } | hr_attendance |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_attendance_reporting | Reporting | menu_hr_attendance_root | hr_attendance.group_hr_attendance_officer | hr_attendance |
| menu_hr_attendance_view_attendances | Overview | menu_hr_attendance_root | hr_attendance.group_hr_attendance_officer | hr_attendance |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_auto_check_out | HR Attendance - Auto Checkout | 30 minutes | False | model._cron_auto_checkout() | xb_hr_attendance_validation |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_compute_valid_check_in_check_out | Revalidation | code | model_hr_attendance | xb_hr_attendance_validation |
| action_server_auto_checkout | Auto Check-out | code | model_hr_attendance | xb_hr_attendance_validation |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_attendance_rule_employee_company | Employee multi company rule | ['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)] | - | - | hr_attendance |
| hr_attendance_rule_attendance_admin | Attendance Administrator: Full access | [(1,'=',1)] | ['hr_attendance.group_hr_attendance_manager'] | - | hr_attendance |
| hr_attendance_rule_attendance_manager_restrict | Attendance Officer: Restrict Attendances to managed employees | [                 '\|',                 '&',                  ('employee_id.attendance_manager_id', '=', user.id),                  ('employee_id.user_id', '=', user.id),                 '&',          | ['hr_attendance.group_hr_attendance_officer'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | hr_attendance |
| hr_attendance_rule_attendance_simple_user | Attendance base user: Read his own attendances in other apps | [('employee_id.user_id', '=', user.id)] | ['hr_attendance.group_hr_attendance_own_reader'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | hr_attendance |
| hr_attendance_rule_employee_manager | Attendance base.group_user read owner and subordinates | [             '\|',             ('employee_id.user_id', '=', user.id),             ('employee_id.parent_id.user_id', '=', user.id),         ] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_manual_attendance |
| hr_attendance_rule_follower | Attendance follower read | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_manual_attendance |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_hr_attendance_manager` | RWCD | hr_attendance |
| `group_hr_attendance_officer` | RWCD | hr_attendance |
| `group_hr_attendance_own_reader` | R--- | hr_attendance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.group_hr_attendance_own_reader` | User: Read his own attendances | - |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_attendance.group_hr_attendance_officer` | Officer: Manage attendances | - |
| `hr_attendance.group_hr_attendance_manager` | Administrator | hr_attendance.group_hr_attendance_officer |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `mrp.base.group_user` | - | mrp.group_mrp_routings |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_attendance_device.hr_attendance.group_hr_attendance_manager` | - | group_attendance_devices_manager |
| `xb_hr_manual_attendance.hr_attendance.group_hr_attendance_officer` | - | xb_hr_manual_attendance.group_hr_manual_attendance_responsible |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_attendance_validation/models/hr_attendance.py:154 _compute_days_crossing | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | xb_hr_attendance_validation/models/hr_attendance.py:229 _auto_checkout | Tham chiếu cứng: hr_attendance.group_hr_attendance_officer |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:11 _get_employee_contracts | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:42 _unlink_except_validated_work_entries | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:56 _generate_work_entries | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:125 _cancel_work_entries | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:138 _prepare_attendance_work_entry_data | Tham chiếu cứng: hr_work_entry.work_entry_type_attendance |
| field_not_on_view | Thấp | xb_hr_attendance_gantt/models/hr_attendance.py:13 | Trường overtime_progress không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_attendance.py:7 | Trường manual_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_attendance/models/hr_attendance.py:7 | Trường overtime_plan_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_attendance/models/hr_attendance.py:10 | Trường overtime_plan_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_qr_attendance/models/hr_attendance.py:6 | Trường attendance_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_qr_attendance/models/hr_attendance.py:7 | Trường is_qr_attendance không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_manual_attendance_patch/models/hr_attendance.py:7 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_manual_attendance_patch/models/hr_attendance.py:8 | Trường old_checkin không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_manual_attendance_patch/models/hr_attendance.py:9 | Trường old_checkout không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_manual_attendance_patch/models/hr_attendance.py:10 | Trường is_overide_manual không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:14 _get_employee_calendar | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance/models/hr_attendance.py:9 _compute_worked_hours | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_attendance_device/models/hr_attendance.py:15 _check_validity | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:22 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_attendance_validation/models/hr_attendance.py:46 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:30 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_work_entry_contract_attendance/models/hr_attendance.py:47 unlink | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_attendance_validation/data/scheduler_data.xml | Cron HR Attendance - Auto Checkout (30 minutes) |
