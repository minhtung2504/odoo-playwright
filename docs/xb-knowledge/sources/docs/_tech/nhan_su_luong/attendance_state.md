# Hồ sơ kỹ thuật: `attendance.state`

Mô tả: Attendance State  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Attendance State

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | models/attendance_state.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_attendance_device:9 | - |
| Code Number | `code` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_attendance_device:13 | - |
| Activity Type | `type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `checkin` = Check-in; `checkout` = Check-out | xb_attendance_device:14 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_attendance_device:16 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_attendance_device |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `code_unique` | UNIQUE(code) | The Code must be unique! | xb_attendance_device/models/attendance_state.py:4 |
| SQL `name_activity_id_unique` | UNIQUE(name, activity_id) | The state name must be unique within the same activity! | xb_attendance_device/models/attendance_state.py:4 |
| SQL `name_activity_id_unique` | UNIQUE(type, activity_id) | The Activity Type and Activity must be unique! Please recheck if you have previously defined an attendance status with the same Activity Type and Activity | xb_attendance_device/models/attendance_state.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/attendance_state.py:31 | Không | - | - | - | - | - | - | - |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | models/attendance_state.py:39 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| attendance_state_tree_action | Attendance Status | tree,form | - | - | xb_attendance_device |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| attendance_state_menu | Attendance Status | attendace_device_menu | hr_attendance.group_hr_attendance_manager | xb_attendance_device |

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
| override_without_super | Cao | xb_attendance_device/models/attendance_state.py:39 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
