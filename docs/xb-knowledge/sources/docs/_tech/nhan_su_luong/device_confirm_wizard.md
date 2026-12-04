# Hồ sơ kỹ thuật: `device.confirm.wizard`

Mô tả: Machine Confirm Wizard  
Loại: transient  
Thuộc tính: _description=Machine Confirm Wizard

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | wizard/device_confirm_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `device_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_attendance_device() | - | attendance.device | xb_attendance_device:21 | - |
| Title of confirmation | `title` | Char | Tùy chỉnh Xboss | - | - | lambda self: self._default_title() | - | - | xb_attendance_device:22 | - |
| Confirmation content | `content` | Text | Tùy chỉnh Xboss | - | - | lambda self: self._default_content() | - | - | xb_attendance_device:23 | - |
| Safety To Confirm | `safe_confirm` | Boolean | Tùy chỉnh Xboss | - | - | lambda self: self._default_safe_confirm() | - | - | xb_attendance_device:24 | - |
| Safe Checked | `safe_checked` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_attendance_device:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `content` | field_default | lambda self: self._default_content() | xb_attendance_device |
| `device_id` | field_default | lambda self: self._default_attendance_device() | xb_attendance_device |
| `safe_checked` | field_default | - | xb_attendance_device |
| `safe_confirm` | field_default | lambda self: self._default_safe_confirm() | xb_attendance_device |
| `title` | field_default | lambda self: self._default_title() | xb_attendance_device |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| OK | `ok` | object | - | - | - | xb_attendance_device |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_default_attendance_device`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/device_confirm_wizard.py:9 | Không | - | - | - | - | - | - | - |

### `_default_content`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/device_confirm_wizard.py:15 | Không | - | - | - | - | - | - | - |

### `_default_safe_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/device_confirm_wizard.py:18 | Không | - | - | - | - | - | - | - |

### `_default_title`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/device_confirm_wizard.py:12 | Không | - | - | - | - | - | - | - |

### `ok`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/device_confirm_wizard.py:27 | Không | - | - | - | - | - | You must check the commitment "I am sure about this." first! | - |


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
| field_not_on_view | Thấp | xb_attendance_device/wizard/device_confirm_wizard.py:21 | Trường device_id không có trên view nào đã quét |
