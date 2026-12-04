# Hồ sơ kỹ thuật: `resource.calendar`

Mô tả: Resource Working Time  
Loại: model  
Thuộc tính: _description=Resource Working Time

## Số liệu

- Trường: 17 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 41 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| resource | Chuẩn Odoo | define | models/resource_calendar.py:26 |
| resource | Chuẩn Odoo | extend | populate/resource_calendar.py:7 |
| xb_resource | Tùy chỉnh Xboss | extend | models/resource_calendar.py:4 |
| hr_contract | Chuẩn Odoo | extend | models/resource.py:9 |
| hr_holidays | Chuẩn Odoo | extend | models/resource.py:158 |
| hr_work_entry_contract | Chuẩn Odoo | extend | models/resource_calendar.py:5 |
| xb_hr_contract | Tùy chỉnh Xboss | extend | models/resource_calendar.py:4 |
| xb_hr_overtime | Tùy chỉnh Xboss | extend | models/resource_calendar.py:6 |
| xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | extend | models/resource_calendar.py:3 |
| cc1_hcm_payslip | Tùy chỉnh Xboss | extend | models/resource_calendar.py:4 |
| cc1_hr_overtime | Tùy chỉnh Xboss | extend | models/resource_calendar.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | resource:82 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | resource:83 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | resource:85 | - |
| Working Time | `attendance_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_attendance_ids` (lưu) | resource.calendar.attendance | resource:88 | - |
| Time Off | `leave_ids` | One2many | Chuẩn Odoo | - | - | - | - | resource.calendar.leaves | resource:91 | - |
| Global Time Off | `global_leave_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_global_leave_ids` (lưu) | resource.calendar.leaves | resource:93 | - |
| Average Hour per Day | `hours_per_day` | Float | Chuẩn Odoo | - | - | - | compute `_compute_hours_per_day` (lưu) | - | resource:98 | - |
| Timezone | `tz` | Selection | Chuẩn Odoo | True | - | lambda self: self._context.get('tz') or self.env.user.tz or self.env.ref('base.user_admin').tz or 'UTC' | - | `_tz_get` | resource:100 | - |
| Timezone offset | `tz_offset` | Char | Chuẩn Odoo | - | - | - | compute `_compute_tz_offset` | - | resource:104 | - |
| Calendar in 2 weeks mode | `two_weeks_calendar` | Boolean | Chuẩn Odoo | - | - | - | - | - | resource:105 | - |
| Explanation | `two_weeks_explanation` | Char | Chuẩn Odoo | - | - | - | compute `_compute_two_weeks_explanation` | - | resource:106 | - |
| # Contracts using it | `contracts_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_contracts_count` | - | hr_contract:12 | - |
| Time Off Count | `associated_leaves_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_associated_leaves_count` | - | hr_holidays:161 | - |
| Notes | `notes` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract:7 | - |
| Is Planning Calendar | `is_planning_calendar` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_work_entry_contract_attendance_planning:6 | - |
| - | `hour_to_have_half_work_day` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_payslip:7 | - |
| - | `hour_to_have_one_work_day` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_payslip:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | resource |
| `associated_leaves_count` | compute | - | hr_holidays |
| `attendance_ids` | default_get | - | resource |
| `attendance_ids` | compute | ['company_id'] | resource |
| `company_id` | field_default | lambda self: self.env.company | resource |
| `contracts_count` | compute | - | hr_contract |
| `global_leave_ids` | compute | ['company_id'] | resource |
| `hours_per_day` | compute | ['attendance_ids', 'attendance_ids.hour_from', 'attendance_ids.hour_to', 'two_weeks_calendar'] | resource |
| `name` | default_get | - | resource |
| `two_weeks_explanation` | compute | ['two_weeks_calendar'] | resource |
| `tz` | field_default | lambda self: self._context.get('tz') or self.env.user.tz or self.env.ref('base.user_admin').tz or 'UTC' | resource |
| `tz_offset` | compute | ['tz'] | resource |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_attendance_ids` | attendance_ids | - | resource/models/resource_calendar.py:234 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `attendance_ids` | `_compute_attendance_ids` | Có | company_id | resource/models/resource_calendar.py:115 |
| `global_leave_ids` | `_compute_global_leave_ids` | Có | company_id | resource/models/resource_calendar.py:126 |
| `hours_per_day` | `_compute_hours_per_day` | Có | attendance_ids, attendance_ids.hour_from, attendance_ids.hour_to, two_weeks_calendar | resource/models/resource_calendar.py:109 |
| `tz_offset` | `_compute_tz_offset` | Không | tz | resource/models/resource_calendar.py:134 |
| `two_weeks_explanation` | `_compute_two_weeks_explanation` | Không | two_weeks_calendar | resource/models/resource_calendar.py:156 |
| `contracts_count` | `_compute_contracts_count` | Không | - | hr_contract/models/resource.py:31 |
| `associated_leaves_count` | `_compute_associated_leaves_count` | Không | - | hr_holidays/models/resource.py:163 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_attendance_ids` | attendance_ids | In a calendar with 2 weeks mode, all periods need to be in the sections. | resource/models/resource_calendar.py:148 |
| `_check_attendance` | attendance_ids | - | resource/models/resource_calendar.py:265 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Switch to 2 weeks calendar | `switch_calendar_type` | object | two_weeks_calendar | - | Are you sure you want to switch this calendar to 2 weeks calendar? All entries will be lost | resource |
| Switch to 1 week calendar | `switch_calendar_type` | object | not two_weeks_calendar | - | Are you sure you want to switch this calendar to 1 week calendar? All entries will be lost | resource |
| - | `%(resource_calendar_leaves_action_from_calendar)d` | action | - | base.group_no_one | - | resource |
| - | `%(resource_resource_action_from_calendar)d` | action | - | base.group_user | - | resource |
| - | `action_open_contracts` | object | - | hr_contract.group_hr_contract_manager | - | hr_contract |
| - | `%(resource_calendar_global_leaves_action_from_calendar)d` | action | - | - | - | hr_holidays |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_global_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:165 | Không | - | - | - | - | - | - | - |
| 2 | hr_work_entry_contract | Chuẩn Odoo | models/resource_calendar.py:8 | Có | 0/0 | - | - | - | - | - | - |

### `_get_overtime_rule_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/resource_calendar.py:45 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_overtime | Tùy chỉnh Xboss | models/resource_calendar.py:8 | Có | 0/1 | - | - | - | - | - | - |

### `_attendance_intervals_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:279 | Không | - | - | - | - | - | - | - |

### `_check_attendance`
Decorator: `api.constrains('attendance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:265 | Không | - | - | - | - | - | - | - |

### `_check_attendance_ids`
Decorator: `api.constrains('attendance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:148 | Không | - | - | - | - | - | In a calendar with 2 weeks mode, all periods need to be in the sections. | - |

### `_check_overlap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:252 | Không | - | - | - | - | - | Attendances can't overlap. | - |

### `_compute_associated_leaves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/resource.py:163 | Không | - | associated_leaves_count | - | - | - | - | - |

### `_compute_attendance_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:115 | Không | - | attendance_ids, two_weeks_calendar, tz | - | - | - | - | - |

### `_compute_contracts_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/resource.py:31 | Không | - | contracts_count | - | - | - | - | - |

### `_compute_global_leave_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:126 | Không | - | global_leave_ids | - | - | - | - | - |

### `_compute_hours_per_day`
Decorator: `api.depends('attendance_ids', 'attendance_ids.hour_from', 'attendance_ids.hour_to', 'two_weeks_calendar')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:109 | Không | - | hours_per_day | - | - | - | - | - |

### `_compute_two_weeks_explanation`
Decorator: `api.depends('two_weeks_calendar')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:156 | Không | - | two_weeks_explanation | - | - | - | - | - |

### `_compute_tz_offset`
Decorator: `api.depends('tz')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:134 | Không | - | tz_offset | - | - | - | - | - |

### `_get_attendance_intervals_days_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:485 | Không | - | - | - | - | - | - | - |

### `_get_closest_work_time`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:553 | Không | - | - | - | - | - | Provided datetimes needs to be timezoned | gọi _work_intervals_batch |

### `_get_days_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:510 | Không | - | - | - | - | - | - | - |

### `_get_hours_per_day`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:171 | Không | - | - | - | - | - | - | - |

### `_get_leave_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract | Tùy chỉnh Xboss | models/resource_calendar.py:9 | Không | - | - | - | - | - | - | gọi _leave_intervals_batch |

### `_get_max_number_of_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:744 | Không | - | - | - | - | - | - | - |

### `_get_resources_day_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:530 | Không | - | - | - | - | - | - | gọi _attendance_intervals_batch |

### `_get_unusual_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:588 | Không | - | - | - | - | - | - | gọi _work_intervals_batch |

### `_leave_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:374 | Không | - | - | - | - | - | - | gọi _leave_intervals_batch |

### `_leave_intervals_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:381 | Không | - | - | - | - | - | - | - |

### `_match_overtime_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/resource_calendar.py:78 | Không | - | (utc_start, utc_end, global_leave) | - | - | - | - | gọi _get_overtime_rule_domain,_overtime_interval_batch |

### `_onchange_attendance_ids`
Decorator: `api.onchange('attendance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:234 | Không | - | - | - | - | - | You can't delete section between weeks. | - |

### `_overtime_interval_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/resource_calendar.py:9 | Không | - | - | - | - | - | - | gọi _leave_intervals_batch |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | populate/resource_calendar.py:24 | Có | 0/6 | attendance_ids | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | populate/resource_calendar.py:16 | Không | - | - | - | - | - | - | - |

### `_unavailable_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:453 | Không | - | - | - | - | - | - | gọi _unavailable_intervals_batch |

### `_unavailable_intervals_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:460 | Không | - | resource.id | - | - | - | - | gọi _work_intervals_batch |

### `_work_intervals_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:434 | Không | - | - | - | - | - | - | gọi _attendance_intervals_batch,_leave_intervals_batch |

### `action_open_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/resource.py:40 | Không | - | domain | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:139 | Có | 3/0 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:41 | Có | 0/3 | attendance_ids, name | - | - | - | - | - |

### `get_total_work_duration_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_resource | Tùy chỉnh Xboss | models/resource_calendar.py:7 | Không | - | - | - | - | - | - | gọi get_work_duration_data |

### `get_work_duration_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:631 | Không | - | - | - | - | - | - | gọi _attendance_intervals_batch,_get_attendance_intervals_days_data,_work_intervals_batch |

### `get_work_hours_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:604 | Không | - | - | - | - | - | - | gọi _attendance_intervals_batch,_work_intervals_batch |

### `plan_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:700 | Không | - | - | - | - | - | - | - |

### `plan_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:655 | Không | - | - | - | - | - | - | - |

### `switch_calendar_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_calendar.py:193 | Không | - | attendance_ids, two_weeks_calendar | - | - | - | - | gọi default_get |

### `transfer_leaves_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_contract | Chuẩn Odoo | models/resource.py:14 | Không | - | - | ghi resource.calendar.leaves | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_resource_calendar_form | Working Schedules | tree,form | ['\|', ('company_id', '=', False), ('company_id', 'in', allowed_company_ids)] | - | resource |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_resource_calendar | - | menu_resource_config | - | resource |
| menu_resource_calendar_view | Working Schedules | menu_config_employee | group_hr_user | hr |
| menu_resource_calendar_view | - | menu_hr_work_entry_configuration | - | xb_hr_work_entry_contract |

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | resource |
| `base.group_system` | RWCD | resource |
| `hr.group_hr_user` | RWCD | hr_contract |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Switch to 2 weeks calendar

- Điểm vào: Switch to 2 weeks calendar (hàm switch_calendar_type)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. resource (models/resource_calendar.py:193), Chuẩn Odoo, không gọi super
- Trường được gán: attendance_ids; two_weeks_calendar
- Hàm phụ được gọi: default_get
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_contracts

- Điểm vào: action_open_contracts (hàm action_open_contracts)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hr_contract (models/resource.py:40), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
