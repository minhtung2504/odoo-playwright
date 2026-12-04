# Hồ sơ kỹ thuật: `employee.upload.line`

Mô tả: Employee Upload Details  
Loại: transient  
Thuộc tính: _description=Employee Upload Details

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | wizard/employee_upload_wizard.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `wizard_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | employee.upload.wizard | xb_attendance_device:10 | - |
| Device | `device_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | attendance.device | xb_attendance_device:12 | - |
| Employees to upload | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_attendance_device:14 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `upload_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:16 | Không | - | - | - | - | - | - | - |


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
| `group_attendance_devices_manager` | RWC- | xb_attendance_device |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_attendance_device.group_attendance_devices_manager` | Attendance Machine Manager | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_attendance_device/wizard/employee_upload_wizard.py:10 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/wizard/employee_upload_wizard.py:12 | Trường device_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device/wizard/employee_upload_wizard.py:14 | Trường employee_id không có trên view nào đã quét |
