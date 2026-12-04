# Hồ sơ kỹ thuật: `planning.send`

Mô tả: Send Planning  
Loại: transient  
Thuộc tính: _description=Send Planning

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_planning | Tùy chỉnh Xboss | define | wizard/planning_send.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Period | `start_datetime` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_planning:20 | - |
| Stop Date | `end_datetime` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_planning:21 | - |
| Include Open Shifts | `include_unassigned` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_planning:22 | - |
| Extra Message | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:23 | - |
| Resources | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_slots_data` (lưu) | hr.employee | xb_planning:24 | - |
| - | `slot_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_slots_data` (lưu) | planning.slot | xb_planning:27 | - |
| Employees without email | `employees_no_email` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_employees_no_email` | hr.employee | xb_planning:28 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `employee_ids` | default_get | - | xb_planning |
| `employee_ids` | compute | ['start_datetime', 'end_datetime'] | xb_planning |
| `employees_no_email` | compute | ['employee_ids'] | xb_planning |
| `include_unassigned` | field_default | True | xb_planning |
| `slot_ids` | compute | ['start_datetime', 'end_datetime'] | xb_planning |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_ids` | `_compute_slots_data` | Có | start_datetime, end_datetime | xb_planning/wizard/planning_send.py:36 |
| `slot_ids` | `_compute_slots_data` | Có | start_datetime, end_datetime | xb_planning/wizard/planning_send.py:36 |
| `employees_no_email` | `_compute_employees_no_email` | Không | employee_ids | xb_planning/wizard/planning_send.py:46 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Publish & Send | `action_check_emails` | object | - | - | - | xb_planning |
| Discard | `discard` | - | - | - | - | xb_planning |
| Save & Send Schedule | `action_send` | object | - | - | - | xb_planning |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_employees_no_email`
Decorator: `api.depends('employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:46 | Không | - | employees_no_email | - | - | - | - | - |

### `_compute_slots_data`
Decorator: `api.depends('start_datetime', 'end_datetime')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:36 | Không | - | employee_ids, slot_ids | - | - | - | - | gọi _get_slot_domain |

### `_get_slot_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:31 | Không | - | - | - | - | - | - | - |

### `_inverse_employee_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:41 | Không | - | slot_ids | - | - | - | - | gọi _get_slot_domain |

### `_inverse_employees_no_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:50 | Không | - | employee_ids | - | - | - | - | - |

### `action_check_emails`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:68 | Không | - | - | - | - | - | - | ref xb_planning.employee_no_email_list_wizard; mở planning.send; gọi action_send |

### `action_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:82 | Không | - | - | tạo planning.planning | - | - | - | mở ir.actions.client,ir.actions.client |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:13 | Có | 0/2 | employee_ids | - | - | 1 | - | - |

### `get_employees_without_work_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | wizard/planning_send.py:54 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| planning_send_action | Send Planning By Email | form | - | - | xb_planning |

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
| `xb_planning.group_planning_manager` | RWC- | xb_planning |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_planning.group_planning_manager` | Administrator | group_planning_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_planning/wizard/planning_send.py:13 default_get | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_planning/wizard/planning_send.py:68 action_check_emails | Tham chiếu cứng: xb_planning.employee_no_email_list_wizard |
