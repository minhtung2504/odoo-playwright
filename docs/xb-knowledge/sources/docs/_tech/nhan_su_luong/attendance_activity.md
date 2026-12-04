# Hồ sơ kỹ thuật: `attendance.activity`

Mô tả: Attendance Activity  
Loại: model  
Thuộc tính: _description=Attendance Activity

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | models/attendance_activity.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_attendance_device:8 | - |
| Attendance Status | `attendance_status_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | attendance.state | xb_attendance_device:11 | - |
| Status Count | `status_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_status_count` | - | xb_attendance_device:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `status_count` | compute | ['attendance_status_ids'] | xb_attendance_device |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `status_count` | `_compute_status_count` | Không | attendance_status_ids | xb_attendance_device/models/attendance_activity.py:23 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_name` | UNIQUE(name) | The Name of the attendance activity must be unique! | xb_attendance_device/models/attendance_activity.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_status_count`
Decorator: `api.depends('attendance_status_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/attendance_activity.py:23 | Không | - | status_count | - | - | - | - | - |

### `getAttendance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/attendance_activity.py:27 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| attendance_activity_tree_action | Attendance Activity | tree,form | - | - | xb_attendance_device |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| attendance_activity_menu | Attendance Activity | attendace_device_menu | hr_attendance.group_hr_attendance_manager | xb_attendance_device |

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
