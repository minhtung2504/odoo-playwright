# Hồ sơ kỹ thuật: `hr.manual.attendance`

Mô tả: Manual Attendance  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Manual Attendance, _order=date_from desc

## Số liệu

- Trường: 54 (Xboss 54, chuẩn bị sửa 0)
- Hàm: 73 (ghi đè hàm chuẩn 0, ghi đè không gọi super 2)
- Nút: 12 (Xboss 12); báo cáo 0; cron 0; record rule 14
- Phát hiện: {'Cao': 2, 'Trung bình': 19, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_manual_attendance | Tùy chỉnh Xboss | define | models/hr_manual_attendance.py:55 |
| xb_hr_manual_attendance_contract | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:3 |
| xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:15 |
| xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:18 |
| cc1_hr_manual_attendance | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:5 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:4 |
| cc1_hr_manual_attendance_patch | Tùy chỉnh Xboss | extend | models/hr_manual_attendance.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_manual_attendance:105 | - |
| Location | `location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_manual_attendance:106 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = To Submit; `confirm` = To Approve; `refuse` = Refused; `validate1` = Second Approval; `validate` = Approved; `cancel` = Cancelled | xb_hr_manual_attendance:107 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `employee_id.user_id` | res.users | xb_hr_manual_attendance:120 | - |
| - | `manager_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_employee_id` (lưu) | hr.employee | xb_hr_manual_attendance:121 | - |
| Manual Type | `manual_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.manual.attendance.type | xb_hr_manual_attendance:123 | - |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | - | related `manual_type_id.color` | - | xb_hr_manual_attendance:129 | - |
| Validation Type | `validation_type` | Selection | Tùy chỉnh Xboss | - | False | - | related `manual_type_id.validation_type` | - | xb_hr_manual_attendance:130 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_employee_ids` (lưu) | hr.employee | xb_hr_manual_attendance:132 | - |
| Employee Company | `employee_company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_company_id` (lưu) | res.company | xb_hr_manual_attendance:136 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_id` (lưu) | res.company | xb_hr_manual_attendance:137 | - |
| Employee Active | `active_employee` | Boolean | Tùy chỉnh Xboss | - | - | - | related `employee_id.active` | - | xb_hr_manual_attendance:138 | - |
| - | `tz_mismatch` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_tz_mismatch` | - | xb_hr_manual_attendance:139 | - |
| - | `tz` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_tz` | `_tz_get` | xb_hr_manual_attendance:140 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_department_id` (lưu) | hr.department | xb_hr_manual_attendance:141 | - |
| Reasons | `notes` | Text | Tùy chỉnh Xboss | - | False | - | - | - | xb_hr_manual_attendance:143 | - |
| - | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_resource_calendar_id` (lưu) | resource.calendar | xb_hr_manual_attendance:145 | - |
| Start Date | `date_from` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_from_to` (lưu) | - | xb_hr_manual_attendance:148 | - |
| End Date | `date_to` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_from_to` (lưu) | - | xb_hr_manual_attendance:150 | - |
| Duration (Days) | `number_of_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration` (lưu) | - | xb_hr_manual_attendance:152 | - |
| Duration (Hours) | `number_of_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration` (lưu) | - | xb_hr_manual_attendance:155 | - |
| Duration in days | `number_of_days_display` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_number_of_days_display` | - | xb_hr_manual_attendance:159 | - |
| Duration in hours | `number_of_hours_display` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_number_of_hours_display` | - | xb_hr_manual_attendance:162 | - |
| - | `number_of_hours_text` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_number_of_hours_text` | - | xb_hr_manual_attendance:165 | - |
| Requested (Days/Hours) | `duration_display` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_duration_display` (lưu) | - | xb_hr_manual_attendance:166 | - |
| Parent | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.manual.attendance | xb_hr_manual_attendance:168 | - |
| Linked Requests | `linked_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.manual.attendance | xb_hr_manual_attendance:169 | - |
| Mode | `request_type` | Selection | Tùy chỉnh Xboss | True | False | employee | - | `employee` = By Employee; `company` = By Company; `department` = By Department | xb_hr_manual_attendance:170 | - |
| Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_from_request_type` (lưu) | hr.employee | xb_hr_manual_attendance:176 | - |
| - | `multi_employee` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_from_employee_ids` (lưu) | - | xb_hr_manual_attendance:179 | - |
| Company Mode | `mode_company_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_request_type` (lưu) | res.company | xb_hr_manual_attendance:182 | - |
| Exclude Employees | `exclude_employee_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_exclude_employee_ids` (lưu) | hr.employee | xb_hr_manual_attendance:185 | - |
| First Approval | `first_approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_manual_attendance:186 | - |
| Second Approval | `second_approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_manual_attendance:189 | - |
| Can reset | `can_reset` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_reset` | - | xb_hr_manual_attendance:192 | - |
| Can Approve | `can_approve` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_approve` | - | xb_hr_manual_attendance:193 | - |
| Can Cancel | `can_cancel` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_cancel` | - | xb_hr_manual_attendance:194 | - |
| - | `all_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_employees` | hr.employee | xb_hr_manual_attendance:197 | - |
| - | `manual_type_request_unit` | Selection | Tùy chỉnh Xboss | - | True | - | related `manual_type_id.request_unit` | - | xb_hr_manual_attendance:198 | - |
| - | `manual_type_has_location` | Selection | Tùy chỉnh Xboss | - | True | - | related `manual_type_id.has_location` | - | xb_hr_manual_attendance:199 | - |
| Request Start Date | `request_date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_manual_attendance:204 | - |
| Request End Date | `request_date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_manual_attendance:205 | - |
| Hour from | `request_hour_from` | Selection | Tùy chỉnh Xboss | - | - | - | - | `0` = 12:00 AM; `0.5` = 12:30 AM; `1` = 1:00 AM; `1.5` = 1:30 AM; `2` = 2:00 AM; `2.5` = 2:30 AM; `3` = 3:00 AM; `3.5` = 3:30 AM; `4` = 4:00 AM; `4.5` = 4:30 AM; `5` = 5:00 AM; `5.5` = 5:30 AM; `6` =  | xb_hr_manual_attendance:207 | - |
| Hour to | `request_hour_to` | Selection | Tùy chỉnh Xboss | - | - | - | - | `0` = 12:00 AM; `0.5` = 12:30 AM; `1` = 1:00 AM; `1.5` = 1:30 AM; `2` = 2:00 AM; `2.5` = 2:30 AM; `3` = 3:00 AM; `3.5` = 3:30 AM; `4` = 4:00 AM; `4.5` = 4:30 AM; `5` = 5:00 AM; `5.5` = 5:30 AM; `6` =  | xb_hr_manual_attendance:232 | - |
| Date Period Start | `request_date_from_period` | Selection | Tùy chỉnh Xboss | - | - | am | - | `am` = Morning; `pm` = Afternoon | xb_hr_manual_attendance:258 | - |
| Half Day | `request_unit_half` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_request_unit_half` (lưu) | - | xb_hr_manual_attendance:262 | - |
| Custom Hours | `request_unit_hours` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_request_unit_hours` (lưu) | - | xb_hr_manual_attendance:263 | - |
| Custom | `request_unit_custom` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_request_unit_custom` (lưu) | - | xb_hr_manual_attendance:264 | - |
| Shift Half | `request_unit_shift_half` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_manual_attendance_planning:21 | - |
| Shift Half Type | `request_date_from_shift_half` | Selection | Tùy chỉnh Xboss | - | - | first_half | - | `first_half` = First Half Shift; `second_half` = Second Half Shift | xb_hr_manual_attendance_planning:22 | - |
| Planning Template | `slot_template_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_slot_template_id` (lưu) | planning.slot.template | xb_hr_manual_attendance_planning:25 | - |
| - | `employee_role_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `employee_id.resource_id.role_ids` | planning.role | xb_hr_manual_attendance_planning:26 | - |
| Planning Slot | `slot_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_slot_id` (lưu) | planning.slot | xb_hr_manual_attendance_planning:27 | - |
| - | `missing_slot_warning_msg` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_missing_slot_warning_msg` | - | xb_hr_manual_attendance_planning:34 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active_employee` | related | employee_id.active | - |
| `all_employee_ids` | compute | ['employee_id', 'employee_ids'] | xb_hr_manual_attendance |
| `can_approve` | compute | ['state', 'employee_id', 'department_id'] | xb_hr_manual_attendance |
| `can_cancel` | compute | ['uid', 'state', 'employee_id'] | xb_hr_manual_attendance |
| `can_reset` | compute | ['state', 'employee_id', 'department_id'] | xb_hr_manual_attendance |
| `color` | related | manual_type_id.color | - |
| `company_id` | compute | ['employee_company_id', 'mode_company_id'] | xb_hr_manual_attendance |
| `date_from` | compute | ['request_date_from_period', 'request_hour_from', 'request_hour_to', 'request_date_from', 'request_date_to', 'request_unit_half', 'request_unit_hours', 'employee_id', 'slot_id', 'request_date_from_shi | xb_hr_manual_attendance_planning |
| `date_to` | compute | ['request_date_from_period', 'request_hour_from', 'request_hour_to', 'request_date_from', 'request_date_to', 'request_unit_half', 'request_unit_hours', 'employee_id', 'slot_id', 'request_date_from_shi | xb_hr_manual_attendance_planning |
| `department_id` | create_override | - | xb_hr_manual_attendance |
| `department_id` | compute | ['employee_id', 'request_type'] | xb_hr_manual_attendance |
| `duration_display` | compute | ["lambda self: self._with_request_by_unit_depend_fields('number_of_hours_display', 'number_of_days_display')"] | xb_hr_manual_attendance |
| `employee_company_id` | compute | ['employee_ids.company_id'] | xb_hr_manual_attendance |
| `employee_id` | compute | ['employee_ids'] | xb_hr_manual_attendance |
| `employee_ids` | compute | ['request_type'] | xb_hr_manual_attendance |
| `employee_role_ids` | related | employee_id.resource_id.role_ids | - |
| `exclude_employee_ids` | compute | ['request_type', 'department_id', 'mode_company_id'] | xb_hr_manual_attendance |
| `manager_id` | compute | ['employee_id', 'employee_ids'] | xb_hr_manual_attendance |
| `manual_type_has_location` | related | manual_type_id.has_location | - |
| `manual_type_id` | default_get | - | xb_hr_manual_attendance |
| `manual_type_id` | action_context | ref('xb_hr_manual_attendance.hr_manual_attendance_type_general') | cc1_hr_manual_attendance action_hr_manual_attendance_attendance_request |
| `manual_type_id` | action_context | ref('xb_hr_manual_attendance.hr_manual_attendance_type_business_trip') | cc1_hr_manual_attendance action_hr_manual_attendance_business_trip_request |
| `manual_type_id` | action_context | ref('xb_hr_manual_attendance_planning.hr_manual_attendance_type_planning') | cc1_hr_manual_attendance action_hr_manual_attendance_planning_request |
| `manual_type_id` | action_context | ref('cc1_hr_manual_attendance.hr_manual_attendance_type_business_trip_planning') | cc1_hr_manual_attendance action_hr_manual_attendance_business_trip_planning_request |
| `manual_type_request_unit` | related | manual_type_id.request_unit | - |
| `missing_slot_warning_msg` | compute | ['request_date_from', 'request_date_to', 'slot_template_id', 'employee_id', 'employee_ids', 'request_type', 'manual_type_id'] | xb_hr_manual_attendance_planning |
| `mode_company_id` | compute | ['request_type'] | xb_hr_manual_attendance |
| `multi_employee` | compute | ['employee_ids'] | xb_hr_manual_attendance |
| `number_of_days` | compute | ['date_from', 'date_to', 'resource_calendar_id', 'manual_type_id.request_unit', 'slot_id'] | xb_hr_manual_attendance_planning |
| `number_of_days_display` | compute | ['number_of_days'] | xb_hr_manual_attendance |
| `number_of_hours` | compute | ['date_from', 'date_to', 'resource_calendar_id', 'manual_type_id.request_unit', 'slot_id'] | xb_hr_manual_attendance_planning |
| `number_of_hours_display` | compute | ['number_of_hours'] | xb_hr_manual_attendance |
| `number_of_hours_text` | compute | ['number_of_hours_display', 'request_unit_half', 'request_unit_hours'] | xb_hr_manual_attendance |
| `request_date_from` | default_get | - | xb_hr_manual_attendance |
| `request_date_from_period` | field_default | am | xb_hr_manual_attendance |
| `request_date_from_shift_half` | field_default | first_half | xb_hr_manual_attendance_planning |
| `request_date_to` | default_get | - | xb_hr_manual_attendance |
| `request_type` | field_default | employee | xb_hr_manual_attendance |
| `request_unit_custom` | compute | ['manual_type_id', 'manual_type_id', 'manual_type_id'] | xb_hr_manual_attendance_planning |
| `request_unit_half` | compute | ['manual_type_id', 'request_unit_hours'] | xb_hr_manual_attendance |
| `request_unit_hours` | compute | ['manual_type_id', 'request_unit_half', 'manual_type_id', 'request_unit_half'] | xb_hr_manual_attendance_overtime |
| `request_unit_shift_half` | field_default | - | xb_hr_manual_attendance_planning |
| `resource_calendar_id` | compute | ['request_type', 'employee_id', 'department_id', 'mode_company_id', 'request_date_from', 'request_date_to'] | xb_hr_manual_attendance_contract |
| `slot_id` | compute | ['slot_template_id', 'request_date_from', 'employee_id', 'request_type'] | xb_hr_manual_attendance_planning |
| `slot_template_id` | compute | ['request_date_from', 'employee_id', 'request_type', 'manual_type_id'] | xb_hr_manual_attendance_planning |
| `state` | field_default | draft | xb_hr_manual_attendance |
| `state` | create_override | - | xb_hr_manual_attendance |
| `tz` | compute | ['resource_calendar_id.tz'] | xb_hr_manual_attendance |
| `tz_mismatch` | compute | ['tz', 'uid'] | xb_hr_manual_attendance |
| `user_id` | related | employee_id.user_id | - |
| `validation_type` | related | manual_type_id.validation_type | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `manager_id` | `_compute_from_employee_id` | Có | employee_id, employee_ids | xb_hr_manual_attendance/models/hr_manual_attendance.py:402 |
| `employee_id` | `_compute_from_employee_ids` | Có | employee_ids | xb_hr_manual_attendance/models/hr_manual_attendance.py:345 |
| `employee_company_id` | `_compute_employee_company_id` | Có | employee_ids.company_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:625 |
| `company_id` | `_compute_company_id` | Có | employee_company_id, mode_company_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:633 |
| `tz_mismatch` | `_compute_tz_mismatch` | Không | tz, uid | xb_hr_manual_attendance/models/hr_manual_attendance.py:642 |
| `tz` | `_compute_tz` | Không | resource_calendar_id.tz | xb_hr_manual_attendance/models/hr_manual_attendance.py:647 |
| `department_id` | `_compute_department_id` | Có | employee_id, request_type | xb_hr_manual_attendance/models/hr_manual_attendance.py:407 |
| `resource_calendar_id` | `_compute_resource_calendar_id` | Có | request_type, employee_id, department_id, mode_company_id, request_date_from, request_date_to | xb_hr_manual_attendance_contract/models/hr_manual_attendance.py:13 |
| `date_from` | `_compute_date_from_to` | Có | request_date_from_period, request_hour_from, request_hour_to, request_date_from, request_date_to, request_unit_half, request_unit_hours, employee_id, slot_id, request_date_from_shift_half, request_uni | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:169 |
| `date_to` | `_compute_date_from_to` | Có | request_date_from_period, request_hour_from, request_hour_to, request_date_from, request_date_to, request_unit_half, request_unit_hours, employee_id, slot_id, request_date_from_shift_half, request_uni | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:169 |
| `number_of_days` | `_compute_duration` | Có | date_from, date_to, resource_calendar_id, manual_type_id.request_unit, slot_id | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:165 |
| `number_of_hours` | `_compute_duration` | Có | date_from, date_to, resource_calendar_id, manual_type_id.request_unit, slot_id | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:165 |
| `number_of_days_display` | `_compute_number_of_days_display` | Không | number_of_days | xb_hr_manual_attendance/models/hr_manual_attendance.py:652 |
| `number_of_hours_display` | `_compute_number_of_hours_display` | Không | number_of_hours | xb_hr_manual_attendance/models/hr_manual_attendance.py:657 |
| `number_of_hours_text` | `_compute_number_of_hours_text` | Không | number_of_hours_display, request_unit_half, request_unit_hours | xb_hr_manual_attendance/models/hr_manual_attendance.py:671 |
| `duration_display` | `_compute_duration_display` | Có | lambda self: self._with_request_by_unit_depend_fields('number_of_hours_display', 'number_of_days_display') | xb_hr_manual_attendance/models/hr_manual_attendance.py:662 |
| `employee_ids` | `_compute_from_request_type` | Có | request_type | xb_hr_manual_attendance/models/hr_manual_attendance.py:370 |
| `multi_employee` | `_compute_from_employee_ids` | Có | employee_ids | xb_hr_manual_attendance/models/hr_manual_attendance.py:345 |
| `mode_company_id` | `_compute_from_request_type` | Có | request_type | xb_hr_manual_attendance/models/hr_manual_attendance.py:370 |
| `exclude_employee_ids` | `_compute_exclude_employee_ids` | Có | request_type, department_id, mode_company_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:392 |
| `can_reset` | `_compute_can_reset` | Không | state, employee_id, department_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:681 |
| `can_approve` | `_compute_can_approve` | Không | state, employee_id, department_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:691 |
| `can_cancel` | `_compute_can_cancel` | Không | uid, state, employee_id | xb_hr_manual_attendance/models/hr_manual_attendance.py:705 |
| `all_employee_ids` | `_compute_all_employees` | Không | employee_id, employee_ids | xb_hr_manual_attendance/models/hr_manual_attendance.py:267 |
| `request_unit_half` | `_compute_request_unit_half` | Có | manual_type_id, request_unit_hours | xb_hr_manual_attendance/models/hr_manual_attendance.py:328 |
| `request_unit_hours` | `_compute_request_unit_hours` | Có | manual_type_id, request_unit_half, manual_type_id, request_unit_half | xb_hr_manual_attendance_overtime/models/hr_manual_attendance.py:36 |
| `request_unit_custom` | `_compute_request_unit_custom` | Có | manual_type_id, manual_type_id, manual_type_id | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:189 |
| `slot_template_id` | `_compute_slot_template_id` | Có | request_date_from, employee_id, request_type, manual_type_id | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:37 |
| `slot_id` | `_compute_slot_id` | Có | slot_template_id, request_date_from, employee_id, request_type | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:87 |
| `missing_slot_warning_msg` | `_compute_missing_slot_warning_msg` | Không | request_date_from, request_date_to, slot_template_id, employee_id, employee_ids, request_type, manual_type_id | xb_hr_manual_attendance_planning/models/hr_manual_attendance.py:108 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_date` | date_from, date_to, employee_id | The request date should be in the past.; The date range should not span across different months or years.; An employee already requested manual attendance which overlaps with this period:%s; You've already requested manual attendance which overlaps with this period: %s  | xb_hr_manual_attendance/models/hr_manual_attendance.py:418 |
| `_check_date_state` | date_from, date_to, employee_id | This modification is not allowed in the current state. | xb_hr_manual_attendance/models/hr_manual_attendance.py:498 |
| `_unlink_if_correct_states` | - | -; -; You cannot delete a manual attendance assigned to several employees | xb_hr_manual_attendance/models/hr_manual_attendance.py:897 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | id == False or state != 'draft' | - | - | xb_hr_manual_attendance |
| Approve | `action_approve` | object | not can_approve or state != 'confirm' | - | - | xb_hr_manual_attendance |
| Validate | `action_validate` | object | state != 'validate1' | hr_attendance.group_hr_attendance_officer | - | xb_hr_manual_attendance |
| Refuse | `action_refuse` | object | not can_approve or state not in ('confirm', 'validate1', 'validate') | - | - | xb_hr_manual_attendance |
| Cancel | `action_cancel` | object | not can_cancel or state == 'cancel' | - | - | xb_hr_manual_attendance |
| Mark as Draft | `action_draft` | object | not can_reset or state not in ['confirm', 'refuse'] | - | - | xb_hr_manual_attendance |
| Approve | `action_approve` | object | state != 'confirm' | xb_hr_manual_attendance.group_hr_manual_attendance_responsible | - | xb_hr_manual_attendance |
| Validate | `action_validate` | object | state != 'validate1' | hr_attendance.group_hr_attendance_officer | - | xb_hr_manual_attendance |
| Refuse | `action_refuse` | object | state not in ('confirm', 'validate1') | hr_attendance.group_hr_attendance_officer | - | xb_hr_manual_attendance |
| - | `action_approve` | object | - | xb_hr_manual_attendance.group_hr_manual_attendance_responsible | - | xb_hr_manual_attendance |
| - | `action_validate` | object | - | hr_attendance.group_hr_attendance_officer | - | xb_hr_manual_attendance |
| - | `action_refuse` | object | - | hr_attendance.group_hr_attendance_officer | - | xb_hr_manual_attendance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_request_by_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:790 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | models/hr_manual_attendance.py:53 | Có | 1/0 | - | - | - | - | - | - |
| 3 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:199 | Có | 1/0 | - | - | - | - | - | - |
| 4 | cc1_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:20 | Có | 1/0 | - | - | - | - | - | - |

### `_compute_request_unit_custom`
Decorator: `api.depends('manual_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:340 | Không | - | request_unit_custom | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | models/hr_manual_attendance.py:25 | Có | 2/0 | request_unit_custom | - | - | - | - | - |
| 3 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:189 | Có | 2/0 | request_unit_custom | - | - | - | - | - |

### `_get_attendance_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:925 | Không | - | manual | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | models/hr_manual_attendance.py:58 | Có | 3/1 | - | - | - | - | - | - |
| 3 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:204 | Có | 3/1 | - | - | - | - | - | - |

### `_get_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:569 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | models/hr_manual_attendance.py:47 | Có | 0/0 | - | - | - | - | - | - |
| 3 | cc1_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:8 | Có | 1/0 | - | - | - | - | - | gọi _get_planning_duration_hours |

### `_compute_date_from_to`
Decorator: `api.depends('slot_id', 'request_date_from_shift_half', 'request_unit_shift_half')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:296 | Không | - | date_from, date_to, request_date_to | - | - | - | - | gọi _to_utc |
| 2 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:169 | Có | 2/0 | date_from, date_to | - | - | - | - | - |

### `_compute_duration`
Decorator: `api.depends('slot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:618 | Không | - | number_of_days, number_of_hours | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:165 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_request_unit_hours`
Decorator: `api.depends('manual_type_id', 'request_unit_half')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:334 | Không | - | request_unit_hours | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_overtime | Tùy chỉnh Xboss | models/hr_manual_attendance.py:36 | Có | 2/0 | request_unit_hours | - | - | - | - | - |

### `_compute_resource_calendar_id`
Decorator: `api.depends('request_date_from', 'request_date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:276 | Không | - | resource_calendar_id | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_contract | Tùy chỉnh Xboss | models/hr_manual_attendance.py:13 | Có | 0/0 | - | - | - | - | - | - |

### `_create_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:939 | Không | - | - | tạo ? | - | 2 | - | gọi _get_attendance_intervals |
| 2 | cc1_hr_manual_attendance_patch | Tùy chỉnh Xboss | models/hr_manual_attendance.py:28 | Không | - | check_in, check_out, is_overide_manual, manual_id, old_checkin, old_checkout | tạo ? | - | 1 | - | **ghi đè không super**; gọi _get_attendance_intervals |

### `_get_employee_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:271 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_contract | Tùy chỉnh Xboss | models/hr_manual_attendance.py:6 | Có | 2/0 | - | - | - | - | - | - |

### `_prepare_employee_manual_attendance_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1059 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:227 | Có | 0/2 | slot_template_id | - | - | - | - | - |

### `_remove_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:968 | Không | - | - | - | - | 1 | - | - |
| 2 | cc1_hr_manual_attendance_patch | Tùy chỉnh Xboss | models/hr_manual_attendance.py:10 | Không | - | check_in, check_out | - | - | 1 | - | **ghi đè không super** |

### `_with_request_by_unit_depend_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:785 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:17 | Có | 0/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:813 | Có | 5/3 | department_id, state | tạo ? | - | 2 | - | message_post; gọi _check_double_validation_rules |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_manual_attendance.py:9 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:911 | Có | 1/0 | - | - | - | - | - | gọi _post_cancel |
| 2 | cc1_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:25 | Có | 1/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:862 | Có | 5/3 | request_date_from, request_date_to | - | - | - | Only a manager can modify a cancelled manual attendance request. | gọi _check_approval_update,_check_double_validation_rules,_check_validity |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_manual_attendance.py:14 | Có | 1/0 | - | - | - | - | - | gọi _check_verified_work_log |

### `_action_user_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1273 | Không | - | - | - | - | - | This manual attendance cannot be canceled. | gọi _force_cancel |

### `_check_approval_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1322 | Không | - | - | - | - | 1 | Only an Attendance Manager can reset a refused request.; Only an Attendance Manager can reset other people requests.; Only an Attendance Officer or Manager can approve/refuse its own requests.; You mu | - |

### `_check_attendance_overlap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:506 | Không | - | - | - | - | 1 | An employee already has an attendance which overlaps with this period:%s; You've already have an attendance which overlaps with this period: %s  | - |

### `_check_date`
Decorator: `api.constrains('date_from', 'date_to', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:418 | Không | - | - | - | - | - | The request date should be in the past.; The date range should not span across different months or years.; An employee already requested manual attendance which overlaps with this period:%s; You've al | - |

### `_check_date_state`
Decorator: `api.constrains('date_from', 'date_to', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:498 | Không | - | - | - | - | - | This modification is not allowed in the current state. | - |

### `_check_double_validation_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:799 | Không | - | - | - | - | - | You cannot first approve a manual attendance request for %s, because you are not his attendance manager; You don't have the rights to apply second approval on a manual attendance request | - |

### `_check_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:562 | Không | - | - | - | - | - | - | - |

### `_check_verified_work_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_manual_attendance.py:18 | Không | - | - | - | - | - | - | - |

### `_compute_all_employees`
Decorator: `api.depends('employee_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:267 | Không | - | all_employee_ids | - | - | - | - | - |

### `_compute_can_approve`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:691 | Không | - | can_approve | - | - | - | - | - |

### `_compute_can_cancel`
Decorator: `api.depends_context('uid')`, `api.depends('state', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:705 | Không | - | can_cancel | - | - | - | - | - |

### `_compute_can_reset`
Decorator: `api.depends('state', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:681 | Không | - | can_reset | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('employee_company_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:633 | Không | - | company_id | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id', 'request_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:407 | Không | - | department_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends(lambda self: self._with_request_by_unit_depend_fields('tz', 'date_from', 'date_to', 'employee_id', 'request_type', 'manual_type_id', 'number_of_hours_display', 'number_of_days', 'mode_company_id', 'department_id'))`, `api.depends_context('short_name', 'hide_employee_name', 'groupby')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:721 | Không | - | - | - | - | - | - | gọi _with_request_by_unit_depend_fields |

### `_compute_duration_display`
Decorator: `api.depends(lambda self: self._with_request_by_unit_depend_fields('number_of_hours_display', 'number_of_days_display'))`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:662 | Không | - | duration_display | - | - | - | - | gọi _with_request_by_unit_depend_fields |

### `_compute_employee_company_id`
Decorator: `api.depends('employee_ids.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:625 | Không | - | employee_company_id | - | - | - | - | - |

### `_compute_exclude_employee_ids`
Decorator: `api.depends('request_type', 'department_id', 'mode_company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:392 | Không | - | exclude_employee_ids | - | - | - | - | - |

### `_compute_from_employee_id`
Decorator: `api.depends('employee_id', 'employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:402 | Không | - | manager_id | - | - | - | - | - |

### `_compute_from_employee_ids`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:345 | Không | - | employee_id, multi_employee | - | - | - | - | - |

### `_compute_from_request_type`
Decorator: `api.depends('request_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:370 | Không | - | employee_ids, mode_company_id | - | - | - | - | - |

### `_compute_missing_slot_warning_msg`
Decorator: `api.depends('request_date_from', 'request_date_to', 'slot_template_id', 'employee_id', 'employee_ids', 'request_type', 'manual_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:108 | Không | - | missing_slot_warning_msg | - | - | - | - | gọi _to_utc |

### `_compute_number_of_days_display`
Decorator: `api.depends('number_of_days')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:652 | Không | - | number_of_days_display | - | - | - | - | - |

### `_compute_number_of_hours_display`
Decorator: `api.depends('number_of_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:657 | Không | - | number_of_hours_display | - | - | - | - | - |

### `_compute_number_of_hours_text`
Decorator: `api.depends('number_of_hours_display', 'request_unit_half', 'request_unit_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:671 | Không | - | number_of_hours_text | - | - | - | - | - |

### `_compute_request_unit_half`
Decorator: `api.depends('manual_type_id', 'request_unit_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:328 | Không | - | request_unit_half | - | - | - | - | - |

### `_compute_slot_id`
Decorator: `api.depends('slot_template_id', 'request_date_from', 'employee_id', 'request_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:87 | Không | - | slot_id | - | - | - | - | - |

### `_compute_slot_template_id`
Decorator: `api.depends('request_date_from', 'employee_id', 'request_type', 'manual_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:37 | Không | - | slot_template_id | - | - | - | - | - |

### `_compute_tz`
Decorator: `api.depends('resource_calendar_id.tz')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:647 | Không | - | tz | - | - | - | - | - |

### `_compute_tz_mismatch`
Decorator: `api.depends('tz')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:642 | Không | - | tz_mismatch | - | - | - | - | - |

### `_default_get_request_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:80 | Không | - | request_date_from, request_date_to | - | - | - | - | - |

### `_find_planning_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:50 | Không | - | - | - | - | - | - | gọi _to_utc |

### `_force_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1280 | Không | - | state | - | - | 2 | - | message_notify,message_post; gọi _post_cancel |

### `_get_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1369 | Không | - | - | - | - | - | - | - |

### `_get_employee_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:354 | Không | - | - | - | - | - | - | - |

### `_get_employees_from_manual_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1046 | Không | - | - | - | - | 1 | - | - |

### `_get_mail_redirect_suggested_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:922 | Không | - | - | - | - | - | - | - |

### `_get_planning_duration_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:74 | Không | - | - | - | - | - | - | - |

### `_get_responsibles_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1422 | Không | - | - | - | - | - | - | - |

### `_lget_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning | Tùy chỉnh Xboss | models/hr_manual_attendance.py:157 | Có | 0/0 | - | - | - | - | - | gọi _get_planning_duration_hours |

### `_notify_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1257 | Không | - | - | - | - | 1 | - | message_notify |

### `_post_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1319 | Không | - | - | - | - | - | - | gọi _remove_attendance |

### `_prepare_employees_manual_attendance_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1077 | Không | - | - | - | - | - | - | gọi _prepare_employee_manual_attendance_values |

### `_split_attendances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1085 | Không | - | - | tạo hr.manual.attendance | - | - | - | gọi action_refuse |

### `_to_utc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:288 | Không | - | - | - | - | - | - | - |

### `_unlink_if_correct_states`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:897 | Không | - | - | - | - | 1 | -; -; You cannot delete a manual attendance assigned to several employees | - |

### `_validate_attendance_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:972 | Không | - | - | - | - | - | - | message_post |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1000 | Không | - | first_approver_id, state | - | - | - | Manual Attendance must be confirmed ("To Approve") in order to approve it. | gọi activity_update |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1016 | Không | - | - | - | - | - | - | mở hr.manual.attendance.cancel |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:990 | Không | - | state | - | - | 1 | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1031 | Không | - | first_approver_id, second_approver_id, state | - | - | - | Manual Attendance state must be "Refused" or "To Approve" in order to be reset to draft. | gọi activity_update,write |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1232 | Không | - | first_approver_id, second_approver_id, state | - | - | - | Manual Attendance must be confirmed or validated in order to refuse it. | message_post; gọi _notify_manager,activity_update |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1167 | Không | - | first_approver_id, second_approver_id, state | tạo hr.manual.attendance | - | - | Manual Attendance must be confirmed in order to approve it.; You can not have 2 manual attendance that overlaps on the same day. | gọi write |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:1441 | Không | - | - | tạo mail.activity | - | 1 | - | ref xb_hr_manual_attendance.mail_act_attendance_approval,xb_hr_manual_attendance.mail_act_attendance_second_approval,xb_hr_manual_attendance.model_hr_manual_attendance; activity_feedback,activity_unli |

### `add_follower`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:793 | Không | - | - | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:915 | Có | 0/1 | - | - | - | - | A manual attendance cannot be duplicated. | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance | Tùy chỉnh Xboss | models/hr_manual_attendance.py:63 | Có | 0/6 | manual_type_id, request_date_from, request_date_to | - | - | - | - | gọi _default_get_request_dates |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_manual_attendance_my_requests | My Manual Attendance | tree,kanban,form,activity | ['\|', ('create_uid', '=', uid), ('user_id', '=', uid)] | {'search_default_my_team': 1} | xb_hr_manual_attendance |
| action_hr_manual_attendance_manager | Manual Attendance | tree,kanban,form,activity | ['\|', ('employee_id.company_id', 'in', allowed_company_ids),                                     '&', ('multi_employee', '=', True),                                     '&', ('state', 'in', ['draft', | {             'search_default_waiting_for_me': 1,             'search_default_waiting_for_me_manager': 2,             'hide_employee_name': 1,             'manual_type_display_name': 1} | xb_hr_manual_attendance |
| action_hr_manual_attendance_attendance_request | Attendance Request | tree,kanban,form,activity | '''[             ('manual_type_id', '=', %d),             '\|',             '\|',             '\|',             '\|',             ('create_uid', '=', uid),             ('user_id', '=', uid),           | {             'search_default_my_requests': 1,             'single_employee_mode': 0,             'manual_attendance_employee': 1,             'default_manual_type_id': ref('xb_hr_manual_attendance.hr | cc1_hr_manual_attendance |
| action_hr_manual_attendance_business_trip_request | Attendance Request For Business Trip | tree,kanban,form,activity | '''[             ('manual_type_id', '=', %d),             '\|',             '\|',             '\|',             ('create_uid', '=', uid),             ('user_id', '=', uid),             ('employee_id.p | {             'search_default_my_requests': 1,             'single_employee_mode': 0,             'manual_attendance_employee': 1,             'default_manual_type_id': ref('xb_hr_manual_attendance.hr | cc1_hr_manual_attendance |
| action_hr_manual_attendance_planning_request | Attendance Request For Planning | tree,kanban,form,activity | '''[             ('manual_type_id', '=', %d),             '\|',             '\|',             '\|',             ('create_uid', '=', uid),             ('user_id', '=', uid),             ('employee_id.p | {             'search_default_my_requests': 1,             'single_employee_mode': 0,             'manual_attendance_employee': 1,             'default_manual_type_id': ref('xb_hr_manual_attendance_pl | cc1_hr_manual_attendance |
| action_hr_manual_attendance_business_trip_planning_request | Attendance Request For Business Trip (Planning) | tree,kanban,form,activity | '''[             ('manual_type_id', '=', %d),             '\|',             '\|',             '\|',             ('create_uid', '=', uid),             ('user_id', '=', uid),             ('employee_id.p | {             'search_default_my_requests': 1,             'single_employee_mode': 0,             'manual_attendance_employee': 1,             'default_manual_type_id': ref('cc1_hr_manual_attendance.h | cc1_hr_manual_attendance |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_manual_attendance_request | Attendance Request | menu_hr_manual_attendance_my_requests | - | xb_hr_manual_attendance |
| menu_hr_manual_attendance | Manual Attendance | menu_hr_manual_attendance_root | - | xb_hr_manual_attendance |
| menu_hr_manual_attendance_request | Attendance Request | - | - | cc1_hr_manual_attendance |
| menu_hr_manual_attendance_business_trip_request | Attendance Request For Business Trip | - | - | cc1_hr_manual_attendance |
| menu_hr_manual_attendance_planning_request | Attendance Request For Planning | - | - | cc1_hr_manual_attendance |
| menu_hr_manual_attendance_business_trip_planning_request | Attendance Request For Business Trip (Planning) | - | - | cc1_hr_manual_attendance |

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
| hr_manual_attendance_rule_employee | Manual Attendance base.group_user read | [('employee_id.user_id', '=', user.id)] | ['hr_attendance.group_hr_attendance_own_reader'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_employee_update | Manual Attendance base.group_user create/write | [             ('request_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', 'not in', ['validate',  | ['base.group_user'] | {'read': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_employee_unlink | Manual Attendance base.group_user unlink | [('employee_id.user_id', '=', user.id), ('state', 'in', ['draft', 'confirm', 'validate1'])] | ['base.group_user'] | {'read': 'False', 'write': 'False', 'create': 'False', 'unlink': 'True'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_responsible_read | Manual Attendance Responsible read | [                 ('employee_id.manual_attendance_manager_id', '=', user.id),         ] | ['xb_hr_manual_attendance.group_hr_manual_attendance_responsible'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_responsible_update | Manual Attendance Responsible create/write | [             ('request_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', '!=', 'validate'),      | ['xb_hr_manual_attendance.group_hr_manual_attendance_responsible'] | {'read': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_user_read | Manual Attendance All Approver read | [(1, '=', 1)] | ['hr_attendance.group_hr_attendance_officer'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_officer_update | Manual Attendance All Approver create/write | [             ('request_type', '=', 'employee'),             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     ('state', '!=', 'validate'),      | ['hr_attendance.group_hr_attendance_officer'] | {'read': 'False', 'unlink': 'False'} | xb_hr_manual_attendance |
| hr_manual_attendance_rule_manager | Manual Attendance Administrator | [(1, '=', 1)] | ['hr_attendance.group_hr_attendance_manager'] | - | xb_hr_manual_attendance |
| hr_manual_attendance_rule_multicompany | Manual Attendance: multi company global rule | [('company_id', 'in', company_ids)] | - | - | xb_hr_manual_attendance |
| hr_manual_attendance_rule_employee_manager | Manual Attendance base.group_user read owner and subordinates | [             '\|',             ('employee_id.user_id', '=', user.id),             ('employee_id.parent_id.user_id', '=', user.id),         ] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_manual_attendance |
| hr_manual_attendance_rule_follower | Manual Attendance follower read | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hr_manual_attendance |
| hr_manual_attendance_rule_follower | CC1: Manual Attendance Follower | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |
| hr_manual_attendance_rule_department_manager | CC1: Manual Attendance Department Manager | [('employee_id.department_manager_id.user_id', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |
| hr_manual_attendance_rule_department_sub_manager | CC1: Manual Attendance Department Sub Manager | [('department_id.sub_manager_ids.user_id', 'in', user.ids)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_attendance.group_hr_attendance_manager` | RWCD | xb_hr_manual_attendance |
| `hr_attendance.group_hr_attendance_officer` | RWCD | xb_hr_manual_attendance |
| `hr_attendance.group_hr_attendance_own_reader` | RWCD | xb_hr_manual_attendance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.group_hr_attendance_own_reader` | User: Read his own attendances | - |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_attendance.group_hr_attendance_officer` | Officer: Manage attendances | - |
| `hr_attendance.group_hr_attendance_manager` | Administrator | hr_attendance.group_hr_attendance_officer |
| `xb_attendance_device.hr_attendance.group_hr_attendance_manager` | - | group_attendance_devices_manager |
| `xb_hr_manual_attendance.group_hr_manual_attendance_responsible` | Manual Attendance Responsible | hr_attendance.group_hr_attendance_own_reader |
| `xb_hr_manual_attendance.hr_attendance.group_hr_attendance_officer` | - | xb_hr_manual_attendance.group_hr_manual_attendance_responsible |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_hr_manual_attendance_patch/models/hr_manual_attendance.py:28 _create_attendances | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_hr_manual_attendance_patch/models/hr_manual_attendance.py:10 _remove_attendance | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:506 _check_attendance_overlap | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:813 create | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:897 _unlink_if_correct_states | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:939 _create_attendances | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_hr_manual_attendance_patch/models/hr_manual_attendance.py:28 _create_attendances | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:968 _remove_attendance | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_manual_attendance_patch/models/hr_manual_attendance.py:10 _remove_attendance | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:990 action_confirm | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1046 _get_employees_from_manual_type | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1257 _notify_manager | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1280 _force_cancel | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1322 _check_approval_update | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1441 activity_update | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_manual_attendance/models/hr_manual_attendance.py:1441 activity_update | Tham chiếu cứng: xb_hr_manual_attendance.mail_act_attendance_approval, xb_hr_manual_attendance.mail_act_attendance_second_approval, xb_hr_manual_attendance.model_hr_manual_attendance |
| stacked_overrides | Trung bình | _request_by_unit | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_manual_attendance, xb_hr_manual_attendance_overtime, xb_hr_manual_attendance_planning, cc1_hr_manual_attendance); chỉ bản cuối và các tầng nó gọi super mớ |
| sensitive_button_no_group | Trung bình | xb_hr_manual_attendance/views/hr_manual_attendance_views.xml hr_manual_attendance_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_manual_attendance/views/hr_manual_attendance_views.xml hr_manual_attendance_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_manual_attendance/views/hr_manual_attendance_views.xml hr_manual_attendance_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_manual_attendance/views/hr_manual_attendance_views.xml hr_manual_attendance_view_form | Nút Mark as Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:121 | Trường manager_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:129 | Trường color không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:130 | Trường validation_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:143 | Trường notes không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:145 | Trường resource_calendar_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:155 | Trường number_of_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:168 | Trường parent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:169 | Trường linked_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:186 | Trường first_approver_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance/models/hr_manual_attendance.py:189 | Trường second_approver_id không có trên view nào đã quét |
