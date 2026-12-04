# Hồ sơ kỹ thuật: `planning.slot`

Mô tả: Planning Shift  
Loại: model  
Thuộc tính: _description=Planning Shift, _order=start_datetime desc, id desc, _rec_name=name, _check_company_auto=True

## Số liệu

- Trường: 61 (Xboss 61, chuẩn bị sửa 0)
- Hàm: 113 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 21 (Xboss 21); báo cáo 1; cron 0; record rule 7
- Phát hiện: {'Cao': 5, 'Trung bình': 21, 'Thấp': 12, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_planning | Tùy chỉnh Xboss | define | models/planning.py:34 |
| xb_planning | Tùy chỉnh Xboss | extend | populate/planning_slot.py:11 |
| xb_planning_holidays | Tùy chỉnh Xboss | extend | models/planning_slot.py:7 |
| xb_planning_hr_skills | Tùy chỉnh Xboss | extend | models/planning_slot.py:8 |
| xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | extend | models/planning_slot.py:13 |
| cc1_planning | Tùy chỉnh Xboss | extend | models/planning_slot.py:19 |
| xb_hr_work_entry_contract_attendance_planning | Tùy chỉnh Xboss | extend | models/planning_slot.py:3 |
| xb_hr_work_entry_contract_planning_attendance | Tùy chỉnh Xboss | extend | models/planning_slot.py:3 |
| cc1_qr_attendance | Tùy chỉnh Xboss | extend | models/planning_slot.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Note | `name` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:47 | - |
| Resource | `resource_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.resource | xb_planning:48 | - |
| - | `resource_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `resource_id.resource_type` | - | xb_planning:49 | - |
| Resource color | `resource_color` | Integer | Tùy chỉnh Xboss | - | - | - | related `resource_id.color` | - | xb_planning:50 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_id` (lưu) | hr.employee | xb_planning:51 | - |
| Work Email | `work_email` | Char | Tùy chỉnh Xboss | - | - | - | related `employee_id.work_email` | - | xb_planning:52 | - |
| - | `work_address_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.address_id` | - | xb_planning:53 | - |
| - | `work_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.work_location_id` | - | xb_planning:54 | - |
| - | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.department_id` | - | xb_planning:55 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `resource_id.user_id` | res.users | xb_planning:56 | - |
| - | `manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.parent_id` | - | xb_planning:57 | - |
| - | `job_title` | Char | Tùy chỉnh Xboss | - | - | - | related `employee_id.job_title` | - | xb_planning:58 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_planning_slot_company_id` (lưu) | res.company | xb_planning:59 | - |
| Role | `role_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_role_id` (lưu) | planning.role | xb_planning:60 | - |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_color` | - | xb_planning:62 | - |
| This Shift Was Copied From Previous Week | `was_copied` | Boolean | Tùy chỉnh Xboss | - | True | False | - | - | xb_planning:63 | - |
| Security Token | `access_token` | Char | Tùy chỉnh Xboss | True | True | lambda self: str(uuid.uuid4()) | - | - | xb_planning:64 | - |
| Start Date | `start_datetime` | Datetime | Tùy chỉnh Xboss | True | False | - | compute `_compute_datetime` (lưu) | - | xb_planning:66 | - |
| End Date | `end_datetime` | Datetime | Tùy chỉnh Xboss | True | False | - | compute `_compute_datetime` (lưu) | - | xb_planning:69 | - |
| Let Employee Unassign Themselves | `allow_self_unassign` | Boolean | Tùy chỉnh Xboss | - | - | - | related `company_id.planning_allow_self_unassign` | - | xb_planning:73 | - |
| Days before shift for unassignment | `self_unassign_days_before` | Integer | Tùy chỉnh Xboss | - | - | - | related `company_id.planning_self_unassign_days_before` | - | xb_planning:74 | - |
| Deadline for unassignment | `unassign_deadline` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_unassign_deadline` | - | xb_planning:78 | - |
| Is unassignement deadline not past | `is_unassign_deadline_passed` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_unassign_deadline_passed` | - | xb_planning:79 | - |
| Is This Shift Assigned To The Current User | `is_assigned_to_me` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_assigned_to_me` | - | xb_planning:80 | - |
| - | `conflicting_slot_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_overlap_slot_count` | planning.slot | xb_planning:81 | - |
| Overlapping Slots | `overlap_slot_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_overlap_slot_count` | - | xb_planning:82 | - |
| Is This Shift In The Past? | `is_past` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_past_shift` | - | xb_planning:83 | - |
| Is the shifts role one of the current user roles | `is_users_role` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_users_role` | - | xb_planning:84 | - |
| Has there been a request to switch on this shift slot? | `request_to_switch` | Boolean | Tùy chỉnh Xboss | - | True | False | - | - | xb_planning:85 | - |
| - | `allocation_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_allocation_type` | `planning` = Planning; `forecast` = Forecast | xb_planning:88 | - |
| Allocated Time | `allocated_hours` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_allocated_hours` (lưu) | - | xb_planning:92 | - |
| Allocated Time % | `allocated_percentage` | Float | Tùy chỉnh Xboss | - | False | 100 | compute `_compute_allocated_percentage` (lưu) | - | xb_planning:93 | - |
| Working Days | `working_days_count` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_working_days_count` (lưu) | - | xb_planning:96 | - |
| Duration | `duration` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_slot_duration` | - | xb_planning:97 | - |
| Modified Since Last Publication | `publication_warning` | Boolean | Tùy chỉnh Xboss | - | True | False | compute `_compute_publication_warning` (lưu) | - | xb_planning:100 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `published` = Published | xb_planning:104 | - |
| Save as Template | `template_creation` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:109 | - |
| - | `template_autocomplete_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_template_autocomplete_ids` | planning.slot.template | xb_planning:110 | - |
| Shift Templates | `template_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_template_id` (lưu) | planning.slot.template | xb_planning:111 | - |
| - | `template_reset` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:112 | - |
| - | `previous_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | planning.slot.template | xb_planning:113 | - |
| Allow Template Creation | `allow_template_creation` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_allow_template_creation` | - | xb_planning:114 | - |
| - | `recurrency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | planning.recurrency | xb_planning:117 | - |
| Repeat | `repeat` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_repeat` | - | xb_planning:118 | - |
| Repeat every | `repeat_interval` | Integer | Tùy chỉnh Xboss | - | - | 1 | compute `_compute_repeat_interval` | - | xb_planning:120 | - |
| - | `repeat_unit` | Selection | Tùy chỉnh Xboss | True | - | week | compute `_compute_repeat_unit` | `day` = Days; `week` = Weeks; `month` = Months; `year` = Years | xb_planning:121 | - |
| Repeat Type | `repeat_type` | Selection | Tùy chỉnh Xboss | - | - | forever | compute `_compute_repeat_type` | `forever` = Forever; `until` = Until; `x_times` = Number of Occurrences | xb_planning:127 | - |
| Repeat Until | `repeat_until` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_repeat_until` | - | xb_planning:129 | - |
| Repetitions | `repeat_number` | Integer | Tùy chỉnh Xboss | - | - | 1 | compute `_compute_repeat_number` | - | xb_planning:130 | - |
| - | `recurrence_update` | Selection | Tùy chỉnh Xboss | - | - | this | - | `this` = This shift; `subsequent` = This and following shifts; `all` = All shifts | xb_planning:131 | - |
| Confirm Slots Deletion | `confirm_delete` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_confirm_delete` | - | xb_planning:136 | - |
| - | `is_hatched` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_hatched` | - | xb_planning:138 | - |
| Properties | `slot_properties` | Properties | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:140 | - |
| - | `leave_warning` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_leave_warning` | - | xb_planning_holidays:10 | - |
| Employees on Time Off | `is_absent` | Boolean | Tùy chỉnh Xboss | - | True | - | compute `_compute_leave_warning` | - | xb_planning_holidays:11 | - |
| Skills | `employee_skill_ids` | One2many | Tùy chỉnh Xboss | - | - | - | related `employee_id.employee_skill_ids` | - | xb_planning_hr_skills:11 | - |
| Work Entry Type | `work_entry_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entry_type_id` (lưu) | hr.work.entry.type | xb_hr_work_entry_contract_planning:16 | - |
| Sheet | `sheet_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | planning.sheet | cc1_planning:22 | - |
| Template Use Label | `template_use_label` | Boolean | Tùy chỉnh Xboss | - | - | - | related `template_id.use_label` | - | cc1_planning:23 | - |
| - | `end_datetime_gantt` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_end_datetime_gantt` (lưu) | - | cc1_planning:24 | - |
| Slot Date | `slot_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_slot_date` (lưu) | - | cc1_qr_attendance:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_token` | field_default | lambda self: str(uuid.uuid4()) | xb_planning |
| `allocated_hours` | compute | ['start_datetime', 'end_datetime', 'resource_id.calendar_id', 'company_id.resource_calendar_id', 'allocated_percentage'] | xb_planning |
| `allocated_percentage` | field_default | 100 | xb_planning |
| `allocated_percentage` | compute | ['start_datetime', 'end_datetime', 'employee_id.resource_calendar_id', 'allocated_hours'] | xb_planning |
| `allocation_type` | compute | ['start_datetime', 'end_datetime'] | xb_planning |
| `allow_self_unassign` | related | company_id.planning_allow_self_unassign | - |
| `allow_template_creation` | compute | ['template_id', 'role_id', 'allocated_hours', 'start_datetime', 'end_datetime'] | xb_planning |
| `color` | compute | ['role_id.color', 'resource_id.color', 'template_id.color'] | cc1_planning |
| `company_id` | create_override | - | xb_planning |
| `company_id` | compute | ['resource_id.company_id'] | xb_planning |
| `confirm_delete` | compute | ['repeat_until', 'repeat_number'] | xb_planning |
| `conflicting_slot_ids` | compute | ['start_datetime', 'end_datetime', 'resource_id'] | xb_planning |
| `department_id` | related | employee_id.department_id | - |
| `duration` | compute | ['start_datetime', 'end_datetime'] | xb_planning |
| `employee_id` | compute | ['resource_id.employee_id', 'resource_type'] | xb_planning |
| `employee_skill_ids` | related | employee_id.employee_skill_ids | - |
| `end_datetime` | default_get | - | xb_planning |
| `end_datetime` | compute | ['template_id'] | xb_planning |
| `end_datetime_gantt` | compute | ['end_datetime_gantt', 'work_entry_type_id', 'work_entry_type_id.is_night_shift'] | cc1_planning |
| `is_absent` | compute | ['lang', 'start_datetime', 'end_datetime', 'employee_id'] | xb_planning_holidays |
| `is_assigned_to_me` | compute | ['user_id'] | xb_planning |
| `is_hatched` | compute | ['state'] | xb_planning |
| `is_past` | compute | ['start_datetime'] | xb_planning |
| `is_unassign_deadline_passed` | compute | ['unassign_deadline'] | xb_planning |
| `is_users_role` | compute | ['role_id'] | xb_planning |
| `job_title` | related | employee_id.job_title | - |
| `leave_warning` | compute | ['lang', 'start_datetime', 'end_datetime', 'employee_id'] | xb_planning_holidays |
| `manager_id` | related | employee_id.parent_id | - |
| `overlap_slot_count` | compute | ['start_datetime', 'end_datetime', 'resource_id'] | xb_planning |
| `publication_warning` | field_default | - | xb_planning |
| `publication_warning` | compute | ['lambda self: self._get_fields_breaking_publication()'] | xb_planning |
| `recurrence_update` | field_default | this | xb_planning |
| `repeat` | compute | ['recurrency_id'] | xb_planning |
| `repeat_interval` | field_default | 1 | xb_planning |
| `repeat_interval` | compute | ['recurrency_id.repeat_interval'] | xb_planning |
| `repeat_number` | field_default | 1 | xb_planning |
| `repeat_number` | compute | ['recurrency_id.repeat_number', 'repeat_type'] | xb_planning |
| `repeat_type` | field_default | forever | xb_planning |
| `repeat_type` | compute | ['recurrency_id.repeat_type'] | xb_planning |
| `repeat_unit` | field_default | week | xb_planning |
| `repeat_unit` | compute | ['recurrency_id.repeat_unit'] | xb_planning |
| `repeat_until` | compute | ['recurrency_id.repeat_until', 'repeat', 'repeat_type'] | xb_planning |
| `request_to_switch` | field_default | - | xb_planning |
| `resource_color` | related | resource_id.color | - |
| `resource_id` | action_context | False | xb_planning planning_action_open_shift |
| `resource_type` | related | resource_id.resource_type | - |
| `role_id` | compute | ['employee_id', 'template_id'] | xb_planning |
| `self_unassign_days_before` | related | company_id.planning_self_unassign_days_before | - |
| `slot_date` | compute | ['employee_id', 'start_datetime'] | cc1_qr_attendance |
| `start_datetime` | default_get | - | xb_planning |
| `start_datetime` | compute | ['template_id'] | xb_planning |
| `state` | field_default | draft | xb_planning |
| `state` | create_override | - | xb_planning |
| `template_autocomplete_ids` | compute | ['role_id', 'employee_id'] | xb_planning |
| `template_id` | compute | ['employee_id', 'role_id', 'start_datetime', 'end_datetime'] | xb_planning |
| `template_use_label` | related | template_id.use_label | - |
| `unassign_deadline` | compute | ['self_unassign_days_before', 'start_datetime'] | xb_planning |
| `user_id` | related | resource_id.user_id | - |
| `was_copied` | field_default | - | xb_planning |
| `work_address_id` | related | employee_id.address_id | - |
| `work_email` | related | employee_id.work_email | - |
| `work_entry_type_id` | compute | ['template_id'] | xb_hr_work_entry_contract_planning |
| `work_location_id` | related | employee_id.work_location_id | - |
| `working_days_count` | compute | ['start_datetime', 'end_datetime', 'resource_id'] | xb_planning |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_repeat_until` | repeat_until | - | xb_planning/models/planning.py:167 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_id` | `_compute_employee_id` | Có | resource_id.employee_id, resource_type | xb_planning/models/planning.py:191 |
| `company_id` | `_compute_planning_slot_company_id` | Có | resource_id.company_id | xb_planning/models/planning.py:171 |
| `role_id` | `_compute_role_id` | Có | employee_id, template_id | xb_planning/models/planning.py:196 |
| `color` | `_compute_color` | Không | role_id.color, resource_id.color, template_id.color | cc1_planning/models/planning_slot.py:76 |
| `start_datetime` | `_compute_datetime` | Có | template_id | xb_planning/models/planning.py:640 |
| `end_datetime` | `_compute_datetime` | Có | template_id | xb_planning/models/planning.py:640 |
| `unassign_deadline` | `_compute_unassign_deadline` | Không | self_unassign_days_before, start_datetime | xb_planning/models/planning.py:669 |
| `is_unassign_deadline_passed` | `_compute_is_unassign_deadline_passed` | Không | unassign_deadline | xb_planning/models/planning.py:676 |
| `is_assigned_to_me` | `_compute_is_assigned_to_me` | Không | user_id | xb_planning/models/planning.py:214 |
| `conflicting_slot_ids` | `_compute_overlap_slot_count` | Không | start_datetime, end_datetime, resource_id | xb_planning/models/planning.py:336 |
| `overlap_slot_count` | `_compute_overlap_slot_count` | Không | start_datetime, end_datetime, resource_id | xb_planning/models/planning.py:336 |
| `is_past` | `_compute_past_shift` | Không | start_datetime | xb_planning/models/planning.py:176 |
| `is_users_role` | `_compute_is_users_role` | Không | role_id | xb_planning/models/planning.py:219 |
| `allocation_type` | `_compute_allocation_type` | Không | start_datetime, end_datetime | xb_planning/models/planning.py:225 |
| `allocated_hours` | `_compute_allocated_hours` | Có | start_datetime, end_datetime, resource_id.calendar_id, company_id.resource_calendar_id, allocated_percentage | xb_planning/models/planning.py:261 |
| `allocated_percentage` | `_compute_allocated_percentage` | Có | start_datetime, end_datetime, employee_id.resource_calendar_id, allocated_hours | xb_planning/models/planning.py:233 |
| `working_days_count` | `_compute_working_days_count` | Có | start_datetime, end_datetime, resource_id | xb_planning/models/planning.py:301 |
| `duration` | `_compute_slot_duration` | Không | start_datetime, end_datetime | xb_planning/models/planning.py:401 |
| `publication_warning` | `_compute_publication_warning` | Có | lambda self: self._get_fields_breaking_publication() | xb_planning/models/planning.py:650 |
| `template_autocomplete_ids` | `_compute_template_autocomplete_ids` | Không | role_id, employee_id | xb_planning/models/planning.py:426 |
| `template_id` | `_compute_template_id` | Có | employee_id, role_id, start_datetime, end_datetime | xb_planning/models/planning.py:432 |
| `allow_template_creation` | `_compute_allow_template_creation` | Không | template_id, role_id, allocated_hours, start_datetime, end_datetime | xb_planning/models/planning.py:460 |
| `repeat` | `_compute_repeat` | Không | recurrency_id | xb_planning/models/planning.py:472 |
| `repeat_interval` | `_compute_repeat_interval` | Không | recurrency_id.repeat_interval | xb_planning/models/planning.py:480 |
| `repeat_unit` | `_compute_repeat_unit` | Không | recurrency_id.repeat_unit | xb_planning/models/planning.py:506 |
| `repeat_type` | `_compute_repeat_type` | Không | recurrency_id.repeat_type | xb_planning/models/planning.py:516 |
| `repeat_until` | `_compute_repeat_until` | Không | recurrency_id.repeat_until, repeat, repeat_type | xb_planning/models/planning.py:488 |
| `repeat_number` | `_compute_repeat_number` | Không | recurrency_id.repeat_number, repeat_type | xb_planning/models/planning.py:499 |
| `confirm_delete` | `_compute_confirm_delete` | Không | repeat_until, repeat_number | xb_planning/models/planning.py:153 |
| `is_hatched` | `_compute_is_hatched` | Không | state | xb_planning/models/planning.py:209 |
| `leave_warning` | `_compute_leave_warning` | Không | lang, start_datetime, end_datetime, employee_id | xb_planning_holidays/models/planning_slot.py:17 |
| `is_absent` | `_compute_leave_warning` | Không | lang, start_datetime, end_datetime, employee_id | xb_planning_holidays/models/planning_slot.py:17 |
| `work_entry_type_id` | `_compute_work_entry_type_id` | Có | template_id | xb_hr_work_entry_contract_planning/models/planning_slot.py:19 |
| `end_datetime_gantt` | `_compute_end_datetime_gantt` | Có | end_datetime_gantt, work_entry_type_id, work_entry_type_id.is_night_shift | cc1_planning/models/planning_slot.py:27 |
| `slot_date` | `_compute_slot_date` | Có | employee_id, start_datetime | cc1_qr_attendance/models/planning_slot.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_repeat_until` | repeat_until | The recurrence's end date should fall after the shift's start date. | xb_planning/models/planning.py:162 |
| `_unlink_except_validated_work_entries` | - | This shift record is linked to a validated working entry. You can't delete it. | xb_hr_work_entry_contract_planning/models/planning_slot.py:112 |
| `_check_confict_with_templates` | start_datetime, end_datetime, resource_id, template_id | You already have slots for the following template(s): %s, which are conflicting with the template: %s | cc1_planning/models/planning_slot.py:103 |
| SQL `check_start_date_lower_end_date` | CHECK(end_datetime > start_datetime) | The end date of a shift should be after its start date. | xb_planning/models/planning.py:34 |
| SQL `check_allocated_hours_positive` | CHECK(allocated_hours >= 0) | Allocated hours and allocated time percentage cannot be negative. | xb_planning/models/planning.py:34 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Publish & Send | `action_planning_publish_and_send` | object | context.get('search_default_my_shifts') | xb_planning.group_planning_manager | - | xb_planning |
| Publish & Send | `action_send` | object | context.get('search_default_my_shifts') or (state == 'published' or resource_type == 'material') | xb_planning.group_planning_manager | - | xb_planning |
| I Take It | `action_self_assign` | object | context.get('search_default_my_shifts') or (not is_users_role or is_past or not start_datetime or not end_datetime or resource_id and not request_to_switch or user_id == uid and (allow_self_unassign o | !xb_planning.group_planning_manager | - | xb_planning |
| I Take It | `action_self_assign` | object | context.get('search_default_my_shifts') or (is_users_role or is_past or not start_datetime or not end_datetime or resource_id and not request_to_switch or user_id == uid and (allow_self_unassign or re | !xb_planning.group_planning_manager | - | xb_planning |
| Ask To Switch | `action_switch_shift` | object | not is_assigned_to_me or is_past or request_to_switch or allow_self_unassign | !xb_planning.group_planning_manager | - | xb_planning |
| Cancel Switch | `action_cancel_switch` | object | not start_datetime or not end_datetime or not request_to_switch or allow_self_unassign or user_id != uid and request_to_switch | !xb_planning.group_planning_manager | - | xb_planning |
| I Am Unavailable | `action_self_unassign` | object | not context.get('search_default_my_shifts') or (not is_assigned_to_me or not allow_self_unassign or is_past or is_unassign_deadline_passed or resource_type == 'material') | - | - | xb_planning |
| Send | `action_send` | object | context.get('search_default_my_shifts') or (state == 'draft' or resource_type == 'material') | xb_planning.group_planning_manager | - | xb_planning |
| Reset to Draft | `action_unpublish` | object | state == 'draft' or resource_type == 'material' | xb_planning.group_planning_manager | - | xb_planning |
| Auto Plan | `auto_plan_id` | object | context.get('search_default_my_shifts') or resource_id | xb_planning.group_planning_manager | - | xb_planning |
| - | `action_see_overlaping_slots` | object | overlap_slot_count == 0 | - | - | xb_planning |
| Publish & Send | `action_send` | object | context.get('search_default_my_shifts') or (state == 'published' or resource_type == 'material') | xb_planning.group_planning_manager | - | xb_planning |
| Send | `action_send` | object | context.get('search_default_my_shifts') or (state == 'draft' or resource_type == 'material') | xb_planning.group_planning_manager | - | xb_planning |
| Auto Plan | `auto_plan_id` | object | context.get('search_default_my_shifts') or resource_id | xb_planning.group_planning_manager | - | xb_planning |
| Reset to Draft | `action_unpublish` | object | context.get('search_default_my_shifts') or (state == 'draft' or resource_type == 'material') | xb_planning.group_planning_manager | - | xb_planning |
| I Take It | `action_self_assign` | object | not is_users_role or is_past or not start_datetime or not end_datetime or resource_id and not request_to_switch or user_id == uid and (allow_self_unassign or request_to_switch) | !xb_planning.group_planning_manager | - | xb_planning |
| I Take It | `action_self_assign` | object | is_users_role or is_past or not start_datetime or not end_datetime or resource_id and not request_to_switch or user_id == uid and (allow_self_unassign or request_to_switch) | !xb_planning.group_planning_manager | - | xb_planning |
| Ask To Switch | `action_switch_shift` | object | not is_assigned_to_me or is_past or request_to_switch or allow_self_unassign | !xb_planning.group_planning_manager | - | xb_planning |
| Cancel Switch | `action_cancel_switch` | object | not start_datetime or not end_datetime or not request_to_switch or allow_self_unassign or user_id != uid and request_to_switch | !xb_planning.group_planning_manager | - | xb_planning |
| I Am Unavailable | `action_self_unassign` | object | not is_assigned_to_me or not allow_self_unassign or is_past or is_unassign_deadline_passed or not context.get('search_default_my_shifts') | - | - | xb_planning |
| - | `unlink` | object | not id | xb_planning.group_planning_manager | - | xb_planning |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:780 | Có | 2/0 | company_id, state | tạo ? | - | - | - | - |
| 2 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:91 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 3 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:83 | Có | 0/2 | - | tạo ? | - | - | You cannot create a slot for a sheet that is not in draft state. | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:793 | Có | 6/2 | repeat_type, request_to_switch, state | - | - | - | - | gọi _send_shift_assigned |
| 2 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:101 | Có | 3/2 | - | - | - | - | - | gọi _check_validated_work_entries |
| 3 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:90 | Có | 0/2 | - | - | - | - | You cannot add a slot to a sheet that is not in draft state. | - |

### `_compute_color`
Decorator: `api.depends('template_id.color')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:148 | Không | - | color | - | - | - | - | - |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:76 | Có | 2/0 | color | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('template_id.use_label', 'template_id.label')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:758 | Không | - | - | - | - | 1 | - | gọi _display_name_fields |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:69 | Có | 2/0 | - | - | - | - | - | - |

### `_create_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:27 | Không | - | - | tạo hr.work.entry; ghi hr.work.entry | 1 | 3 | - | - |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:140 | Có | 0/0 | - | - | - | - | - | - |

### `_get_working_hours_over_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2075 | Không | - | - | - | - | - | - | - |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:38 | Có | 0/0 | - | - | - | 2 | - | - |

### `_group_expand_resource_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1808 | Không | - | - | - | - | - | - | gọi _expand_domain_dates,_expand_domain_m2o_groupby |
| 2 | xb_planning_hr_skills | Tùy chỉnh Xboss | models/planning_slot.py:14 | Có | 1/6 | - | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:877 | Có | 2/0 | - | - | - | - | - | - |
| 2 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:61 | Có | 0/2 | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:117 | Có | 1/0 | - | ghi hr.work.entry | - | 1 | - | - |
| 2 | xb_hr_work_entry_contract_planning_attendance | Tùy chỉnh Xboss | models/planning_slot.py:6 | Có | 2/1 | - | - | - | 1 | - | - |

### `_add_delta_with_dst`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1484 | Không | - | - | - | - | - | - | gọi _get_tz |

### `_calculate_slot_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1469 | Không | - | - | - | - | - | - | - |

### `_calculate_start_end_dates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:563 | Không | - | - | - | - | - | - | gọi _default_end_datetime,_default_start_datetime |

### `_check_confict_with_templates`
Decorator: `api.constrains('start_datetime', 'end_datetime', 'resource_id', 'template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:103 | Không | - | - | - | 1 | - | You already have slots for the following template(s): %s, which are conflicting with the template: %s | - |

### `_check_repeat_until`
Decorator: `api.constrains('repeat_until')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:162 | Không | - | - | - | - | - | The recurrence's end date should fall after the shift's start date. | - |

### `_check_validated_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:96 | Không | - | - | - | - | 1 | This shift record is linked to a validated working entry. You can't modify it. | - |

### `_company_working_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:654 | Không | - | - | - | - | - | - | - |

### `_compute_allocated_hours`
Decorator: `api.depends('start_datetime', 'end_datetime', 'resource_id.calendar_id', 'company_id.resource_calendar_id', 'allocated_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:261 | Không | - | allocated_hours | - | - | - | - | - |

### `_compute_allocated_percentage`
Decorator: `api.depends('start_datetime', 'end_datetime', 'employee_id.resource_calendar_id', 'allocated_hours')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:233 | Không | - | allocated_percentage | - | - | - | - | - |

### `_compute_allocation_type`
Decorator: `api.depends('start_datetime', 'end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:225 | Không | - | allocation_type | - | - | - | - | - |

### `_compute_allow_template_creation`
Decorator: `api.depends('template_id', 'role_id', 'allocated_hours', 'start_datetime', 'end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:460 | Không | - | allow_template_creation | - | - | - | - | gọi _prepare_template_values |

### `_compute_confirm_delete`
Decorator: `api.depends('repeat_until', 'repeat_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:153 | Không | - | confirm_delete | - | - | - | - | - |

### `_compute_datetime`
Decorator: `api.depends('template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:640 | Không | - | end_datetime, start_datetime | - | - | - | - | gọi _calculate_start_end_dates |

### `_compute_employee_id`
Decorator: `api.depends('resource_id.employee_id', 'resource_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:191 | Không | - | employee_id | - | - | - | - | - |

### `_compute_end_datetime_gantt`
Decorator: `api.depends('end_datetime_gantt', 'work_entry_type_id', 'work_entry_type_id.is_night_shift')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_planning | Tùy chỉnh Xboss | models/planning_slot.py:27 | Không | - | end_datetime_gantt | - | - | 2 | - | - |

### `_compute_is_assigned_to_me`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:214 | Không | - | is_assigned_to_me | - | - | - | - | - |

### `_compute_is_hatched`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:209 | Không | - | is_hatched | - | - | - | - | - |

### `_compute_is_unassign_deadline_passed`
Decorator: `api.depends('unassign_deadline')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:676 | Không | - | is_unassign_deadline_passed | - | - | - | - | - |

### `_compute_is_users_role`
Decorator: `api.depends('role_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:219 | Không | - | is_users_role | - | - | - | - | - |

### `_compute_leave_warning`
Decorator: `api.depends_context('lang')`, `api.depends('start_datetime', 'end_datetime', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/planning_slot.py:17 | Không | - | is_absent, leave_warning | - | - | - | - | - |

### `_compute_overlap_slot_count`
Decorator: `api.depends('start_datetime', 'end_datetime', 'resource_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:336 | Không | - | conflicting_slot_ids, overlap_slot_count | - | 2 | - | - | - |

### `_compute_past_shift`
Decorator: `api.depends('start_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:176 | Không | - | is_past | - | - | 1 | - | - |

### `_compute_planning_slot_company_id`
Decorator: `api.depends('resource_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:171 | Không | - | company_id | - | - | - | - | - |

### `_compute_publication_warning`
Decorator: `api.depends(lambda self: self._get_fields_breaking_publication())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:650 | Không | - | publication_warning | - | - | - | - | gọi _get_fields_breaking_publication |

### `_compute_repeat`
Decorator: `api.depends('recurrency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:472 | Không | - | repeat | - | - | - | - | - |

### `_compute_repeat_interval`
Decorator: `api.depends('recurrency_id.repeat_interval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:480 | Không | - | repeat_interval | - | - | - | - | gọi default_get |

### `_compute_repeat_number`
Decorator: `api.depends('recurrency_id.repeat_number', 'repeat_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:499 | Không | - | repeat_number | - | - | - | - | gọi default_get |

### `_compute_repeat_type`
Decorator: `api.depends('recurrency_id.repeat_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:516 | Không | - | repeat_type | - | - | - | - | gọi default_get |

### `_compute_repeat_unit`
Decorator: `api.depends('recurrency_id.repeat_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:506 | Không | - | repeat_unit | - | - | - | - | gọi default_get |

### `_compute_repeat_until`
Decorator: `api.depends('recurrency_id.repeat_until', 'repeat', 'repeat_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:488 | Không | - | repeat_until | - | - | - | - | - |

### `_compute_role_id`
Decorator: `api.depends('employee_id', 'template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:196 | Không | - | previous_template_id, role_id | - | - | - | - | - |

### `_compute_slot_date`
Decorator: `api.depends('employee_id', 'start_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/planning_slot.py:14 | Không | - | slot_date | - | - | - | - | - |

### `_compute_slot_duration`
Decorator: `api.depends('start_datetime', 'end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:401 | Không | - | duration | - | - | - | - | - |

### `_compute_template_autocomplete_ids`
Decorator: `api.depends('role_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:426 | Không | - | template_autocomplete_ids | - | - | - | - | gọi _get_domain_template_slots |

### `_compute_template_id`
Decorator: `api.depends('employee_id', 'role_id', 'start_datetime', 'end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:432 | Không | - | previous_template_id, template_id, template_reset | - | - | - | - | - |

### `_compute_unassign_deadline`
Decorator: `api.depends('self_unassign_days_before', 'start_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:669 | Không | - | unassign_deadline | - | - | - | - | - |

### `_compute_work_entry_type_id`
Decorator: `api.depends('template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:19 | Không | - | work_entry_type_id | - | - | - | - | - |

### `_compute_working_days_count`
Decorator: `api.depends('start_datetime', 'end_datetime', 'resource_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:301 | Không | - | working_days_count | - | - | - | - | - |

### `_copy_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1589 | Không | - | end_datetime, resource_id, start_datetime | - | - | 1 | - | gọi _merge_slots_values |

### `_default_end_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:44 | Không | - | - | - | - | - | - | - |

### `_default_start_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:41 | Không | - | - | - | - | - | - | - |

### `_different_than_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:441 | Không | - | - | - | - | - | - | gọi _get_template_fields,_get_tz |

### `_display_name_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1742 | Không | - | - | - | - | - | - | - |

### `_expand_domain_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1846 | Không | - | - | - | - | - | - | - |

### `_expand_domain_m2o_groupby`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1833 | Không | - | - | - | - | - | - | - |

### `_format_datetime_to_user_tz`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1864 | Không | - | - | - | - | - | - | - |

### `_gantt_progress_bar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2130 | Không | - | - | - | - | - | This Progress Bar is not implemented. | gọi _gantt_progress_bar_resource_id |

### `_gantt_progress_bar_resource_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2098 | Không | - | - | - | - | 1 | - | - |

### `_get_domain_template_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:413 | Không | - | - | - | - | 2 | - | - |

### `_get_duration_over_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2086 | Không | - | - | - | - | - | - | gọi _get_working_hours_over_period |

### `_get_employees_to_send_slot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1406 | Không | - | - | - | - | 1 | - | - |

### `_get_fields_breaking_publication`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1746 | Không | - | - | - | - | - | - | - |

### `_get_half_day_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1515 | Không | - | - | - | - | - | - | gọi _get_tz |

### `_get_half_day_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1500 | Không | - | - | - | - | - | - | gọi _get_half_day_datetime |

### `_get_new_timeline_if_fits_in`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1161 | Không | - | - | - | - | - | - | gọi _increments_to_values,_values_to_increments |

### `_get_notification_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1417 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `_get_slot_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:405 | Không | - | - | - | - | - | - | - |

### `_get_split_slot_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1560 | Không | - | - | - | - | - | - | gọi _update_remaining_hours_to_plan_and_values |

### `_get_template_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1757 | Không | - | - | - | - | - | - | - |

### `_get_tz`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1762 | Không | - | - | - | - | - | - | - |

### `_group_slots_by_resource`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:683 | Không | - | - | - | - | - | - | - |

### `_increments_to_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1179 | Không | - | - | - | - | - | - | - |

### `_init_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:740 | Có | 0/0 | - | - | 1 | - | - | - |

### `_init_remaining_hours_to_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1536 | Không | - | - | - | - | - | - | - |

### `_inverse_repeat`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:523 | Không | - | recurrency_id | tạo planning.recurrency | - | - | - | - |

### `_inverse_template_creation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:550 | Không | - | previous_template_id, template_id | tạo ? | - | - | - | - |

### `_manage_archived_resources`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1789 | Không | - | end_datetime, resource_id | tạo ? | - | 2 | - | gọi _get_tz |

### `_merge_slots_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1961 | Không | - | - | - | - | - | - | - |

### `_onchange_repeat_until`
Decorator: `api.onchange('repeat_until')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:167 | Không | - | - | - | - | - | - | gọi _check_repeat_until |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | populate/planning_slot.py:16 | Không | - | - | - | - | - | - | - |

### `_prepare_shift_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2151 | Không | - | - | - | - | - | - | - |

### `_prepare_template_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1770 | Không | - | - | - | - | - | - | gọi _get_tz |

### `_read_group_fields_nullify`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:694 | Không | - | - | - | - | - | - | - |

### `_read_group_role_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1822 | Không | - | - | - | - | - | - | gọi _expand_domain_dates,_expand_domain_m2o_groupby |

### `_search_is_absent`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning_holidays | Tùy chỉnh Xboss | models/planning_slot.py:48 | Không | - | - | - | - | - | Operation not supported | - |

### `_search_overlap_slot_count`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:380 | Không | - | - | - | - | - | Operation not supported, you should always compare overlap_slot_count to 0 value with = or > operator. | - |

### `_send_shift_assigned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1933 | Không | - | - | - | - | - | - | ref xb_planning.email_template_shift_switch_email; send_mail; gọi _format_datetime_to_user_tz |

### `_send_slot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1867 | Không | - | available_link, employee_name, end_datetime, link, mail_subject, open_shift_available, publication_warning, start_datetime, state, unassign_deadline, unavailable_link, work_email | tạo planning.planning | - | 6 | - | ref xb_planning.email_template_slot_single; send_mail; gọi _format_datetime_to_user_tz,write |

### `_shift_records_to_timeline_per_resource_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1147 | Không | - | - | - | - | - | - | gọi _increments_to_values |

### `_unlink_except_validated_work_entries`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | models/planning_slot.py:112 | Không | - | - | - | - | 1 | This shift record is linked to a validated working entry. You can't delete it. | - |

### `_update_remaining_hours_to_plan_and_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1546 | Không | - | - | - | - | - | - | - |

### `_values_to_increments`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1222 | Không | - | - | - | - | - | - | - |

### `action_address_recurrency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:897 | Không | - | - | - | - | - | - | - |

### `action_cancel_switch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:973 | Không | - | request_to_switch | - | - | 1 | You don't have the right to cancel a request to switch.; You can not cancel a request to switch made by another user.; You cannot cancel a request to switch that is in the past. | - |

### `action_copy_previous_week`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1349 | Không | - | was_copied | tạo ? | - | - | - | gọi create |

### `action_planning_publish_and_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1428 | Không | - | - | tạo planning.planning | - | - | - | gọi _get_notification_action |

### `action_rollback_copy_previous_week`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1374 | Không | - | - | - | - | - | - | gọi unlink |

### `action_see_overlaping_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:925 | Không | - | - | - | - | - | - | mở planning.slot |

### `action_self_assign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:938 | Không | - | resource_id | - | - | 1 | You don't have the right to self assign.; You can not assign yourself to an already assigned shift. | - |

### `action_self_unassign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:948 | Không | - | resource_id | - | - | 1 | The company does not allow you to self unassign.; The deadline for unassignment has passed.; You can not unassign another employee than yourself. | - |

### `action_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1443 | Không | - | state | - | - | - | - | gọi _get_employees_to_send_slot,_get_notification_action,_send_slot |

### `action_switch_shift`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:961 | Không | - | request_to_switch | - | - | 1 | You don't have the right to switch shifts.; You can not request to switch a shift that is assigned to another user.; You cannot switch a shift that is in the past. | - |

### `action_unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:921 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close; gọi unlink |

### `action_unpublish`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1452 | Không | - | publication_warning, state | - | - | - | You are not allowed to reset to draft shifts. | gọi _get_notification_action |

### `auto_plan_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:985 | Không | - | - | - | - | - | - | gọi _get_notification_action |

### `auto_plan_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:992 | Không | - | resource_id | - | - | - | - | gọi _get_new_timeline_if_fits_in,_shift_records_to_timeline_per_resource_id |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:885 | Có | 0/2 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:712 | Có | 0/2 | end_datetime, start_datetime | - | - | - | - | gọi _calculate_start_end_dates,_company_working_hours,_default_end_datetime,_default_start_datetime |

### `gantt_progress_bar`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2139 | Không | - | - | - | - | - | - | gọi _gantt_progress_bar |

### `gantt_resource_work_interval`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1240 | Không | - | - | - | - | - | - | - |

### `gantt_unavailability`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1282 | Không | - | - | - | - | - | - | - |

### `get_employees_without_work_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1382 | Không | - | - | - | - | - | - | gọi _get_employees_to_send_slot |

### `get_unusual_days`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:1341 | Không | - | - | - | - | - | - | - |

### `read_group`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:698 | Có | 0/4 | - | - | - | - | - | gọi _read_group_fields_nullify |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_planning | models/planning_slot.py:16 | `BasePlanningSlot` | `unlink` | `unlink` | planning.slot |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| planning_action_my_calendar | My Planning | calendar,gantt,tree,form,kanban | - | {'search_default_my_shifts': 1, 'search_default_open_shifts': 1, 'search_default_unwanted_shifts': 1, 'planning_expand_resource': 1, 'planning_expand_role': 1} | xb_planning |
| planning_action_open_shift | My Planning | gantt,calendar,tree,form | - | {'search_default_open_shifts': 1, 'search_default_unwanted_shifts': 1, 'search_default_my_shifts': 1, 'default_resource_id': False} | xb_planning |
| planning_action_schedule_by_resource | Schedule by Resource | gantt,calendar,tree,form,kanban,pivot,graph | - | {'planning_expand_resource': 1, 'planning_expand_role': 1} | xb_planning |
| planning_action_schedule_by_role | Schedule by Role | gantt,calendar,tree,form,kanban,pivot,graph | - | {'planning_groupby_role': True, 'planning_expand_resource': 1, 'planning_expand_role': 1} | xb_planning |
| planning_action_schedule_by_sheet | Schedule by Sheet | gantt,calendar,tree,form,kanban,pivot,graph | - | {'create': 0, 'edit': 0, 'delete': 0, 'planning_groupby_sheet': True, 'planning_expand_resource': 1, 'planning_expand_role': 1} | cc1_planning |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| planning_menu_my_planning | My Planning | planning_menu_root | - | xb_planning |
| planning_menu_schedule_by_resource | By Resource | planning_menu_schedule | - | xb_planning |
| planning_menu_schedule_by_role | By Role | planning_menu_schedule | - | xb_planning |
| planning_menu_schedule_by_sheet | By Sheet | xb_planning.planning_menu_schedule | cc1_planning.group_planning_supervisor | cc1_planning |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_planning_slot | Planning | qweb-pdf | xb_planning.slot_report | - | xb_planning |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| model_planning_slot_action_publish_and_send | Publish & Send | code | xb_planning.model_planning_slot | xb_planning |
| model_planning_slot_action_reset_to_draft | Reset to Draft | code | xb_planning.model_planning_slot | xb_planning |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_slot_single | Planning: New Shift | {{ ctx.get('mail_subject', '') }} {{ ctx.get('start_datetime' , '') }} | {{ ctx.get('work_email', '') }} | - | xb_planning |
| email_template_shift_switch_email | Planning: Shift Re-assigned | Your shift on {{ ctx.get('start_datetime') }} was re-assigned to {{ ctx.get('new_assignee_name', 'Marc Demo') }} | - | - | xb_planning |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| planning_rule_internal_user_read | Planning: internal user can read their own shifts only and open shifts | [             '\|',                 ('user_id', '=', user.id),                 '\|',                     ('resource_id', '=', False),                     ('request_to_switch', '=', True),              | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_planning |
| planning_rule_user_is_published | Planning: user can only see published shifts | [('state', '=', 'published')] | ['group_planning_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_planning |
| planning_rule_manager | Planning: manager can create/update/delete all planning entries | [(1, '=', 1)] | ['group_planning_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_planning |
| planning_slot_rule_multi_company | Planning Shift multi-company | [('company_id', 'in', company_ids)] | - | - | xb_planning |
| planning_rule_internal_user_manager_read | Planning: internal user manager can read their subordinate's shifts | [                 ('manager_id', '=', user.id),                 ('state', '=', 'published'),             ] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_planning |
| planning_rule_supervisor_read | Planning: supervisor can read all the shifts | [(1, '=', 1)] | ['cc1_planning.group_planning_supervisor'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_planning |
| planning_rule_supervisor | Planning: supervisor can create/update/delete shifts from their own draft sheets | [('sheet_id.employee_id.user_id', '=', user.id), ('sheet_id.state', '=', 'draft')] | ['cc1_planning.group_planning_supervisor'] | {'read': 'False', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_planning |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_planning |
| `xb_planning.group_planning_user` | R--- | xb_planning |
| `xb_planning.group_planning_manager` | RWCD | xb_planning |
| `cc1_planning.group_planning_supervisor` | RWCD | cc1_planning |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_planning.group_planning_user` | User | base.group_user |
| `xb_planning.group_planning_manager` | Administrator | group_planning_user |
| `cc1_planning.group_planning_supervisor` | Supervisor | xb_planning.group_planning_user |
| `cc1_planning.xb_planning.group_planning_manager` | - | xb_planning.group_planning_user, cc1_planning.group_planning_supervisor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_planning/models/planning.py:336 _compute_overlap_slot_count | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_planning/models/planning.py:740 _init_column | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_hr_work_entry_contract_planning/models/planning_slot.py:27 _create_work_entries | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | cc1_planning/models/planning_slot.py:103 _check_confict_with_templates | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | cc1_planning/models/planning_slot.py:16 | Gán thay hàm BasePlanningSlot.unlink = unlink: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_planning/models/planning.py:176 _compute_past_shift | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:413 _get_domain_template_slots | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:758 _compute_display_name | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:938 action_self_assign | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:948 action_self_unassign | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:961 action_switch_shift | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:973 action_cancel_switch | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:1406 _get_employees_to_send_slot | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:1589 _copy_slots | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:1789 _manage_archived_resources | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:1867 _send_slot | Chạy quyền hệ thống (6 chỗ) |
| env_ref | Trung bình | xb_planning/models/planning.py:1867 _send_slot | Tham chiếu cứng: xb_planning.email_template_slot_single |
| env_ref | Trung bình | xb_planning/models/planning.py:1933 _send_shift_assigned | Tham chiếu cứng: xb_planning.email_template_shift_switch_email |
| sudo | Trung bình | cc1_planning/models/planning_slot.py:38 _get_working_hours_over_period | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_planning/models/planning.py:2098 _gantt_progress_bar_resource_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning/models/planning_slot.py:27 _create_work_entries | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning/models/planning_slot.py:96 _check_validated_work_entries | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning/models/planning_slot.py:112 _unlink_except_validated_work_entries | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning/models/planning_slot.py:117 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_work_entry_contract_planning_attendance/models/planning_slot.py:6 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_planning/models/planning_slot.py:27 _compute_end_datetime_gantt | Chạy quyền hệ thống (2 chỗ) |
| field_not_on_view | Thấp | xb_planning/models/planning.py:53 | Trường work_address_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:54 | Trường work_location_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:63 | Trường was_copied không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:64 | Trường access_token không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:74 | Trường self_unassign_days_before không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:78 | Trường unassign_deadline không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:81 | Trường conflicting_slot_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:88 | Trường allocation_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/planning.py:97 | Trường duration không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning_holidays/models/planning_slot.py:11 | Trường is_absent không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_work_entry_contract_planning/models/planning_slot.py:16 | Trường work_entry_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_qr_attendance/models/planning_slot.py:11 | Trường slot_date không có trên view nào đã quét |
