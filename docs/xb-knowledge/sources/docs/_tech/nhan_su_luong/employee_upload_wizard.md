# Hồ sơ kỹ thuật: `employee.upload.wizard`

Mô tả: Employee Upload Wizard  
Loại: transient  
Thuộc tính: _description=Employee Upload Wizard

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_attendance_device | Tùy chỉnh Xboss | define | wizard/employee_upload_wizard.py:27 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Devices | `device_ids` | Many2many | Tùy chỉnh Xboss | True | False | - | - | attendance.device | xb_attendance_device:35 | - |
| Employees to upload | `employee_ids` | Many2many | Tùy chỉnh Xboss | True | - | lambda self: self._default_get_employee_ids() | - | hr.employee | xb_attendance_device:45 | - |
| Upload Details | `line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_line_ids` (lưu) | employee.upload.line | xb_attendance_device:48 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `employee_ids` | field_default | lambda self: self._default_get_employee_ids() | xb_attendance_device |
| `line_ids` | compute | ['employee_ids', 'device_ids'] | xb_attendance_device |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `line_ids` | `_compute_line_ids` | Có | employee_ids, device_ids | xb_attendance_device/wizard/employee_upload_wizard.py:73 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Upload Employees | `action_employee_upload` | object | - | hr_attendance.group_hr_attendance_manager | - | xb_attendance_device |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_devices`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:52 | Không | - | device_ids | - | - | - | - | - |

### `_compute_line_ids`
Decorator: `api.depends('employee_ids', 'device_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:73 | Không | - | line_ids | - | - | - | - | gọi _prepare_lines |

### `_default_get_employee_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:32 | Không | - | - | - | - | - | - | - |

### `_prepare_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:57 | Không | - | - | - | - | - | - | - |

### `action_employee_upload`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_attendance_device | Tùy chỉnh Xboss | wizard/employee_upload_wizard.py:77 | Không | - | - | - | - | - | - | - |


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
