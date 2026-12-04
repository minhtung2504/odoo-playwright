# Hồ sơ kỹ thuật: `advance.approval.request`

Mô tả: Create Advance Approval Request  
Loại: transient  
Thuộc tính: _description=Create Advance Approval Request

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_employee_advance | Tùy chỉnh Xboss | define | wizards/advance_approval_request.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Title | `title` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_employee_advance:17 | - |
| Employee Advance | `advance_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | employee.advance | xb_hr_employee_advance:18 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `advance_ids` | default_get | - | xb_hr_employee_advance |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | - | - | - | xb_hr_employee_advance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_approval_request_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/advance_approval_request.py:20 | Không | - | - | - | - | - | - | - |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/advance_approval_request.py:37 | Không | - | approval_id | tạo viin.approval.request | - | 1 | All employee advances must belong to the same employee: %s; Cannot submit the Advance Request '%s' when it does not have any advance lines.; Cannot submit the Advance Request '%s' that has been linked | gọi _prepare_approval_request_vals |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/advance_approval_request.py:10 | Có | 0/2 | advance_ids | - | - | 1 | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| advance_approval_request_action | Create Advance Approval Request | form | - | - | xb_hr_employee_advance |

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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_employee_advance/wizards/advance_approval_request.py:10 default_get | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_advance/wizards/advance_approval_request.py:37 action_submit | Chạy quyền hệ thống (1 chỗ) |
