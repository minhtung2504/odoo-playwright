# Hồ sơ kỹ thuật: `finger.template`

Mô tả: Fingers Template  
Loại: model  
Thuộc tính: _description=Fingers Template

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | models/finger_template.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Machine User | `device_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | attendance.device.user | xb_attendance_device:11 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_employee_id` (lưu) | hr.employee | xb_attendance_device:13 | - |
| UId | `uid` | Integer | Tùy chỉnh Xboss | - | - | - | related `device_user_id.uid` | - | xb_attendance_device:16 | - |
| ID Number | `user_id` | Char | Tùy chỉnh Xboss | - | - | - | related `device_user_id.user_id` | - | xb_attendance_device:18 | - |
| Attendance Machine | `device_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `device_user_id.device_id` | attendance.device | xb_attendance_device:20 | - |
| Finger Id | `fid` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device:22 | - |
| Valid | `valid` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device:23 | - |
| Template | `template` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device:25 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | False | True | compute `_compute_active` (lưu) | - | xb_attendance_device:29 | - |
| Protocol | `protocol` | Selection | Tùy chỉnh Xboss | - | True | - | related `device_id.protocol` | - | xb_attendance_device:30 | - |
| Size Of Finger Template | `size` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device:33 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_attendance_device |
| `active` | compute | ['device_id', 'device_id.active', 'employee_id', 'employee_id.active'] | xb_attendance_device |
| `device_id` | related | device_user_id.device_id | - |
| `employee_id` | compute | ['device_user_id', 'device_user_id.employee_id'] | xb_attendance_device |
| `protocol` | related | device_id.protocol | - |
| `uid` | related | device_user_id.uid | - |
| `user_id` | related | device_user_id.user_id | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_id` | `_compute_employee_id` | Có | device_user_id, device_user_id.employee_id | xb_attendance_device/models/finger_template.py:44 |
| `active` | `_compute_active` | Có | device_id, device_id.active, employee_id, employee_id.active | xb_attendance_device/models/finger_template.py:36 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_active`
Decorator: `api.depends('device_id', 'device_id.active', 'employee_id', 'employee_id.active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/finger_template.py:36 | Không | - | active | - | - | - | - | - |

### `_compute_employee_id`
Decorator: `api.depends('device_user_id', 'device_user_id.employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/finger_template.py:44 | Không | - | employee_id | - | 1 | - | - | - |

### `upload_to_device`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/finger_template.py:53 | Không | - | size | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_finger_template | Finger Template | tree | - | - | xb_attendance_device |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| finger_template_menu | Finger Template | attendace_device_menu | hr_attendance.group_hr_attendance_officer | xb_attendance_device |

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
| raw_sql | Cao | xb_attendance_device/models/finger_template.py:44 _compute_employee_id | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_attendance_device/models/finger_template.py:25 | Trường template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/finger_template.py:29 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/finger_template.py:33 | Trường size không có trên view nào đã quét |
