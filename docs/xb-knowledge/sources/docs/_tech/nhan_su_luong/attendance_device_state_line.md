# Hồ sơ kỹ thuật: `attendance.device.state.line`

Mô tả: Attendance Machine State  
Loại: model  
Thuộc tính: _description=Attendance Machine State

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | models/attendance_device.py:1880 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| State Code | `attendance_state_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.state | xb_attendance_device:1884 | - |
| Machine | `device_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.device | xb_attendance_device:1885 | - |
| Code Number | `code` | Integer | Tùy chỉnh Xboss | - | True | - | related `attendance_state_id.code` | - | xb_attendance_device:1886 | - |
| - | `type` | Selection | Tùy chỉnh Xboss | - | - | - | related `attendance_state_id.type` | - | xb_attendance_device:1887 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `activity_id` | related | attendance_state_id.activity_id | - |
| `code` | related | attendance_state_id.code | - |
| `type` | related | attendance_state_id.type | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `attendance_state_device_unique` | UNIQUE(attendance_state_id, device_id) | The Code must be unique per Machine | xb_attendance_device/models/attendance_device.py:1880 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

không có

## Menu

không có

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
| field_not_on_view | Thấp | xb_attendance_device/models/attendance_device.py:1884 | Trường attendance_state_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/attendance_device.py:1885 | Trường device_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/attendance_device.py:1886 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/attendance_device.py:1887 | Trường type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/models/attendance_device.py:1888 | Trường activity_id không có trên view nào đã quét |
