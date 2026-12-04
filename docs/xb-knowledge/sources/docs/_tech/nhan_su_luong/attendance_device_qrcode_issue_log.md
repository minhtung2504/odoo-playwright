# Hồ sơ kỹ thuật: `attendance.device.qrcode.issue.log`

Mô tả: Attendance Device Qrcode Issue Log  
Loại: model  
Thuộc tính: _description=Attendance Device Qrcode Issue Log, _rec_name=employee_id

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 1; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device_qrcode_log | Tùy chỉnh Xboss | define | models/attendance_device_qrcode_issue_log.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Error Type | `error_type` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device_qrcode_log:9 | - |
| Machine | `machine_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | attendance.device | xb_attendance_device_qrcode_log:10 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_attendance_device_qrcode_log:11 | - |
| Data | `data` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_attendance_device_qrcode_log:12 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_attendance_device_qrcode_issue_log | Attendance Device Qrcode Issue Logs | tree,form | - | - | xb_attendance_device_qrcode_log |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| attendance_device_qrcode_issue_log_menu | Attendance Device Qrcode Issue Logs | xb_attendance_device.attendace_device_menu | xb_attendance_device.group_attendance_devices_manager | xb_attendance_device_qrcode_log |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_scheduler_clean_old_attendance_qrcode_issue_log | QrCode Issue Log Cleaner | 3 days | - | model.search([('create_date', '<', datetime.datetime.now() - dateutil.relativedelta.relativedelta(days=60))]).unlink() | xb_attendance_device_qrcode_log |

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
| `xb_attendance_device.group_attendance_devices_manager` | R--- | xb_attendance_device_qrcode_log |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_attendance_device.group_attendance_devices_manager` | Attendance Machine Manager | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| cron | Thông tin | xb_attendance_device_qrcode_log/data/ir_cron.xml | Cron QrCode Issue Log Cleaner (3 days) |
