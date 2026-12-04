# Hồ sơ kỹ thuật: `planning.sheet`

Mô tả: Shift Planning Sheet  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Shift Planning Sheet, _check_company_auto=True

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 10, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_planning | Tùy chỉnh Xboss | define | models/planning_sheet.py:7 |
| cc1_qr_attendance | Tùy chỉnh Xboss | extend | models/planning_sheet.py:9 |
| cc1_hr_manual_attendance_planning | Tùy chỉnh Xboss | extend | models/planning_sheet.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | False | - | compute `_compute_name` (lưu) | - | cc1_planning:14 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `confirmed` = Confirmed; `published` = Published; `cancelled` = Cancelled | cc1_planning:15 | - |
| Planned by | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.employee_id | - | hr.employee | cc1_planning:21 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | True | - | lambda self: fields.Date.to_string(fields.Date.today().replace(day=1) + relativedelta(months=1)) | - | - | cc1_planning:22 | - |
| End Date | `end_date` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_end_date` (lưu) | - | cc1_planning:23 | - |
| Slots | `slot_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | planning.slot | cc1_planning:24 | - |
| - | `slot_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sheet_info` | - | cc1_planning:25 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | cc1_planning:26 | - |
| Reasons | `reasons` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_planning:28 | - |
| Imported | `imported` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_planning:29 | - |
| Planning Slots Values | `planning_slots_values` | Json | Tùy chỉnh Xboss | - | - | - | - | - | cc1_qr_attendance:12 | - |
| - | `recompute_attendance_warning_message` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_recompute_attendance_warning_message` | - | cc1_qr_attendance:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | cc1_planning |
| `employee_id` | field_default | lambda self: self.env.user.employee_id | cc1_planning |
| `end_date` | compute | ['start_date'] | cc1_planning |
| `imported` | field_default | - | cc1_planning |
| `name` | compute | ['start_date'] | cc1_planning |
| `recompute_attendance_warning_message` | compute | ['state'] | cc1_qr_attendance |
| `slot_count` | compute | ['slot_ids'] | cc1_planning |
| `start_date` | field_default | lambda self: fields.Date.to_string(fields.Date.today().replace(day=1) + relativedelta(months=1)) | cc1_planning |
| `state` | field_default | draft | cc1_planning |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | start_date | cc1_planning/models/planning_sheet.py:32 |
| `end_date` | `_compute_end_date` | Có | start_date | cc1_planning/models/planning_sheet.py:37 |
| `slot_count` | `_compute_sheet_info` | Không | slot_ids | cc1_planning/models/planning_sheet.py:43 |
| `recompute_attendance_warning_message` | `_compute_recompute_attendance_warning_message` | Không | state | cc1_qr_attendance/models/planning_sheet.py:16 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state != 'draft' | - | - | cc1_planning |
| Import | `action_planning_import` | object | state != 'draft' or not imported | - | - | cc1_planning |
| Import | `action_planning_import` | object | state != 'draft' or imported | - | - | cc1_planning |
| Publish and Send | `action_planning_publish_and_send` | object | state != 'confirmed' | - | - | cc1_planning |
| Cancel | `action_cancel` | object | state not in ('confirmed', 'published') | xb_planning.group_planning_manager | - | cc1_planning |
| Draft | `action_draft` | object | state != 'cancelled' | - | - | cc1_planning |
| - | `action_open_shifts` | object | - | - | - | cc1_planning |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_planning_publish_and_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:108 | Không | - | state | tạo planning.planning | - | - | You are not allowed to publish and send this sheet. | gọi _get_notification_action,get_employees_without_work_email |
| 2 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:45 | Có | 2/3 | planning_slots_values | - | - | 3 | - | ref xb_attendance_device_qrcode.attendance_activity_qrcode; gọi _get_planning_slots_values,_get_recompute_effected_period,_get_recompute_user_attendances |
| 3 | cc1_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/planning_sheet.py:7 | Có | 2/2 | - | - | - | 1 | - | gọi _get_recompute_manual_attendances |

### `_compute_end_date`
Decorator: `api.depends('start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:37 | Không | - | end_date | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:32 | Không | - | name | - | - | - | - | - |

### `_compute_recompute_attendance_warning_message`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:16 | Không | - | recompute_attendance_warning_message | - | - | - | - | gọi _get_recompute_user_attendances |

### `_compute_sheet_info`
Decorator: `api.depends('slot_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:43 | Không | - | slot_count | - | - | - | - | - |

### `_get_changed_slot_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:89 | Không | - | - | - | - | - | - | gọi _get_slot_key |

### `_get_notification_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:97 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `_get_planning_slots_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:32 | Không | - | - | - | - | 1 | - | gọi _get_slot_key |

### `_get_recompute_effected_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:77 | Không | - | - | - | - | - | - | - |

### `_get_recompute_manual_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/planning_sheet.py:24 | Không | - | - | - | - | 1 | - | gọi _get_changed_slot_employee_ids,_get_recompute_effected_period |

### `_get_recompute_user_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:114 | Không | - | - | - | - | 1 | - | ref xb_attendance_device_qrcode.attendance_device_state_code_qr; gọi _get_changed_slot_employee_ids,_get_recompute_effected_period |

### `_get_slot_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_sheet.py:84 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:133 | Không | - | state | - | - | 1 | You are not allowed to cancel this sheet. | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:71 | Không | - | state | - | - | - | The sheet must be in draft state to be confirmed.; The sheet must have at least one slot to be confirmed. | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:141 | Không | - | state | - | - | - | The sheet must be in cancelled state to be reset to draft. | - |

### `action_open_shifts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:148 | Không | - | - | - | - | - | - | mở planning.slot |

### `action_planning_import`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:162 | Không | - | - | - | - | - | - | mở planning.import |

### `action_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:79 | Không | - | - | tạo planning.planning | - | - | You are not allowed to send this sheet. | gọi _get_notification_action,get_employees_without_work_email |

### `get_employees_without_work_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_sheet.py:47 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_planning_sheet | Planning Sheets | tree,form | - | - | cc1_planning |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| planning_menu_sheet | Shift Planning Sheets | - | - | cc1_planning |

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
| planning_sheet_rule_supervisor_read | Planning Sheet: supervisor can read own planning sheets | ['\|', ('employee_id.user_id', '=', user.id), ('state', '=', 'published')] | ['cc1_planning.group_planning_supervisor'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_planning |
| planning_sheet_rule_supervisor | Planning Sheet: supervisor can create/update/delete own planning sheets | [('employee_id.user_id', '=', user.id), ('state', 'in', ('draft', 'cancelled'))] | ['cc1_planning.group_planning_supervisor'] | {'read': 'False', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_planning |
| planning_sheet_rule_manager | Planning Sheet: manage all planning sheets | [(1, '=', 1)] | ['xb_planning.group_planning_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_planning |
| planning_sheet_rule_multi_company | Planning Sheet multi-company | [('company_id', 'in', company_ids)] | - | - | cc1_planning |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `cc1_planning.group_planning_supervisor` | RWCD | cc1_planning |
| `xb_planning.group_planning_manager` | RWCD | cc1_planning |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_planning.group_planning_manager` | Administrator | group_planning_user |
| `cc1_planning.group_planning_supervisor` | Supervisor | xb_planning.group_planning_user |
| `cc1_planning.xb_planning.group_planning_manager` | - | xb_planning.group_planning_user, cc1_planning.group_planning_supervisor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | cc1_qr_attendance/models/planning_sheet.py:45 action_planning_publish_and_send | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | cc1_qr_attendance/models/planning_sheet.py:45 action_planning_publish_and_send | Tham chiếu cứng: xb_attendance_device_qrcode.attendance_activity_qrcode |
| sudo | Trung bình | cc1_hr_manual_attendance_planning/models/planning_sheet.py:7 action_planning_publish_and_send | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_planning/models/planning_sheet.py:133 action_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_qr_attendance/models/planning_sheet.py:32 _get_planning_slots_values | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_qr_attendance/models/planning_sheet.py:114 _get_recompute_user_attendances | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_qr_attendance/models/planning_sheet.py:114 _get_recompute_user_attendances | Tham chiếu cứng: xb_attendance_device_qrcode.attendance_device_state_code_qr |
| sudo | Trung bình | cc1_hr_manual_attendance_planning/models/planning_sheet.py:24 _get_recompute_manual_attendances | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | cc1_planning/views/planning_sheet_views.xml view_planning_sheet_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_planning/views/planning_sheet_views.xml view_planning_sheet_form | Nút Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | cc1_planning/models/planning_sheet.py:28 | Trường reasons không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_qr_attendance/models/planning_sheet.py:12 | Trường planning_slots_values không có trên view nào đã quét |
