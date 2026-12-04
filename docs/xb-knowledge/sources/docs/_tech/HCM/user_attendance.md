# Hồ sơ kỹ thuật: `user.attendance`

Mô tả: User Attendance  
Loại: model  
Thuộc tính: _description=User Attendance, _order=timestamp DESC, user_id, status, attendance_state_id, device_id

## Số liệu

- Trường: 15 (Xboss 15, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 1; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 10, 'Thấp': 5, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | models/user_attendance.py:9 |
| xb_attendance_device_qrcode | Tùy chỉnh Xboss | extend | models/user_attendance.py:5 |
| xb_attendance_device_face | Tùy chỉnh Xboss | extend | models/user_attendance.py:7 |
| xb_attendance_device_qrcode_log | Tùy chỉnh Xboss | extend | models/user_attendance.py:5 |
| cc1_qr_attendance | Tùy chỉnh Xboss | extend | models/user_attendance.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Attendance Machine | `device_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.device | xb_attendance_device:14 | - |
| Machine User | `user_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.device.user | xb_attendance_device:15 | - |
| Timestamp | `timestamp` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_attendance_device:16 | - |
| Machine Attendance State | `status` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_attendance_device:18 | - |
| Software Attendance State | `attendance_state_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.state | xb_attendance_device:21 | - |
| HR Attendance | `hr_attendance_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.attendance | xb_attendance_device:25 | - |
| Activity Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | related `attendance_state_id.type` | - | xb_attendance_device:28 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `user_id.employee_id` | hr.employee | xb_attendance_device:29 | - |
| Synced | `synced` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device:30 | - |
| Unique Token | `unique_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device_qrcode:8 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.department_id` | hr.department | xb_attendance_device_qrcode:9 | - |
| Geo Location | `geo_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device_qrcode:16 | - |
| Face Verification | `face_search_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | aws.rekognition.search_face | xb_attendance_device_face:10 | - |
| Attendance Date | `attendance_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_attendance_date` (lưu) | - | cc1_qr_attendance:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `activity_id` | related | attendance_state_id.activity_id | - |
| `attendance_date` | compute | ['employee_id', 'timestamp'] | cc1_qr_attendance |
| `department_id` | related | employee_id.department_id | - |
| `employee_id` | related | user_id.employee_id | - |
| `type` | related | attendance_state_id.type | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `attendance_date` | `_compute_attendance_date` | Có | employee_id, timestamp | cc1_qr_attendance/models/user_attendance.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `constrains_status_attendance_state_id` | status, attendance_state_id | Attendance Status conflict! The status number from machine must match the attendance status defined in System. | xb_attendance_device/models/user_attendance.py:39 |
| SQL `unique_user_id_device_id_timestamp` | UNIQUE(user_id, device_id, timestamp) | The Timestamp and User must be unique per machine | xb_attendance_device/models/user_attendance.py:9 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_hr_attendance_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:61 | Không | - | - | - | - | - | - | - |
| 2 | cc1_qr_attendance | Tùy chỉnh Xboss | models/user_attendance.py:36 | Có | 0/2 | check_out | - | - | - | - | - |

### `_sync_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:75 | Không | - | check_out, checkout_device_id, hr_attendance_id | - | - | - | - | message_post; gọi _get_last_hr_attendance |
| 2 | cc1_qr_attendance | Tùy chỉnh Xboss | models/user_attendance.py:41 | Có | 6/0 | - | tạo hr.attendance | - | - | - | message_post; gọi _prepare_hr_attendance_vals |

### `attendance_by_qr_machine`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_qrcode | Tùy chỉnh Xboss | models/user_attendance.py:19 | Không | - | employee_id, unique_token, user_id | tạo ? | - | 5 | - | gọi _get_or_create_user_device,_get_qr_machine_attendance_new_data |
| 2 | xb_attendance_device_qrcode_log | Tùy chỉnh Xboss | models/user_attendance.py:9 | Có | 0/2 | - | tạo attendance.device.qrcode.issue.log | - | 1 | - | - |

### `_compute_attendance_date`
Decorator: `api.depends('employee_id', 'timestamp')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_qr_attendance | Tùy chỉnh Xboss | models/user_attendance.py:14 | Không | - | attendance_date | - | - | 2 | - | - |

### `_create_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:69 | Không | - | - | tạo hr.attendance | - | - | - | gọi _prepare_hr_attendance_vals |

### `_cron_synch_hr_attendance`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:137 | Không | - | - | - | - | - | - | ref xb_attendance_device.ir_cron_scheduler_sync_attendance; gọi _prepare_unsynch_data_domain |

### `_face_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:19 | Không | - | - | - | - | - | - | - |

### `_get_face_context`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:23 | Không | - | - | - | - | 1 | - | gọi _face_error |

### `_get_last_hr_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:52 | Không | - | - | - | - | - | - | - |

### `_get_matched_faces`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:34 | Không | - | - | - | - | 1 | - | - |

### `_get_or_create_user_device`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_qrcode | Tùy chỉnh Xboss | models/user_attendance.py:65 | Không | - | - | tạo attendance.device.user | - | 2 | - | - |

### `_get_qr_machine_attendance_new_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_qrcode | Tùy chỉnh Xboss | models/user_attendance.py:79 | Không | - | - | - | - | - | - | ref xb_attendance_device_qrcode.attendance_device_state_code_qr |

### `_prepare_last_hr_attendance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:44 | Không | - | - | - | - | - | - | - |

### `_prepare_unsynch_data_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:129 | Không | - | - | - | - | - | - | - |

### `action_sync_attendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:125 | Không | - | - | - | - | - | - | gọi _sync_attendance |

### `attendance_by_face`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:92 | Không | - | face_search_id, unique_token, user_id | tạo ? | - | 3 | - | gọi _face_error,_get_face_context,_get_or_create_user_device,_get_qr_machine_attendance_new_data |

### `constrains_status_attendance_state_id`
Decorator: `api.constrains('status', 'attendance_state_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/user_attendance.py:39 | Không | - | - | - | - | - | Attendance Status conflict! The status number from machine must match the attendance status defined in System. | - |

### `get_attendance_face_status`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:47 | Không | - | - | - | - | - | - | gọi _get_face_context |

### `register_attendance_face`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device_face | Tùy chỉnh Xboss | models/user_attendance.py:64 | Không | - | - | - | - | 2 | - | gọi _face_error,_get_face_context,_get_matched_faces |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_user_attendance_data | Attendance Data | tree,pivot | - | {'search_default_valid':1, 'group_by':[]} | xb_attendance_device |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| user_attendance_data_menu | Attendance Data | attendace_device_menu | hr_attendance.group_hr_attendance_officer | xb_attendance_device |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_scheduler_sync_attendance | Synchronize attendances scheduler | 30 minutes | - | model._cron_synch_hr_attendance() | xb_attendance_device |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_sync_attendance | Synchronize HR Attendances | code | model_user_attendance | xb_attendance_device |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| user_attendance_comp_rule | User Attendance - Multi-Company Rule | [('device_id.company_id', 'in', company_ids + [False])] | - | - | xb_attendance_device |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_attendance_device |
| `group_attendance_devices_manager` | RWCD | xb_attendance_device |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_attendance_device.group_attendance_devices_manager` | Attendance Machine Manager | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_attendance_device/models/user_attendance.py:137 _cron_synch_hr_attendance | Tham chiếu cứng: xb_attendance_device.ir_cron_scheduler_sync_attendance |
| sudo | Trung bình | xb_attendance_device_qrcode/models/user_attendance.py:19 attendance_by_qr_machine | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | xb_attendance_device_qrcode_log/models/user_attendance.py:9 attendance_by_qr_machine | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_attendance_device_qrcode/models/user_attendance.py:65 _get_or_create_user_device | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_attendance_device_qrcode/models/user_attendance.py:79 _get_qr_machine_attendance_new_data | Tham chiếu cứng: xb_attendance_device_qrcode.attendance_device_state_code_qr |
| sudo | Trung bình | xb_attendance_device_face/models/user_attendance.py:23 _get_face_context | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_attendance_device_face/models/user_attendance.py:34 _get_matched_faces | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_attendance_device_face/models/user_attendance.py:64 register_attendance_face | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_attendance_device_face/models/user_attendance.py:92 attendance_by_face | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | cc1_qr_attendance/models/user_attendance.py:14 _compute_attendance_date | Chạy quyền hệ thống (2 chỗ) |
| field_not_on_view | Thấp | xb_attendance_device/models/user_attendance.py:24 | Trường activity_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/user_attendance.py:28 | Trường type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/user_attendance.py:30 | Trường synced không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device_qrcode/models/user_attendance.py:16 | Trường geo_location không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_qr_attendance/models/user_attendance.py:11 | Trường attendance_date không có trên view nào đã quét |
| cron | Thông tin | xb_attendance_device/data/scheduler_data.xml | Cron Synchronize attendances scheduler (30 minutes) |
