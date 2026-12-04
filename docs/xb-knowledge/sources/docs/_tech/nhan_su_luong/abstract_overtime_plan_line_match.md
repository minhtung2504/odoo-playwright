# Hồ sơ kỹ thuật: `abstract.overtime.plan.line.match`

Mô tả: Abstract Overtime Plan Line Match  
Loại: abstract  
Thuộc tính: _description=Abstract Overtime Plan Line Match, _order=date_start DESC, date_end DESC, id DESC

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_overtime | Tùy chỉnh Xboss | define | models/abstract_overtime_plan_line_match.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Overtime Plan Line | `overtime_plan_line_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | hr.overtime.plan.line | xb_hr_overtime:9 | - |
| Overtime Plan | `overtime_plan_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | hr.overtime.plan | xb_hr_overtime:11 | - |
| Start Date | `date_start` | Datetime | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_overtime:13 | - |
| End Date | `date_end` | Datetime | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_overtime:14 | - |
| Match Hours | `matched_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_matched_hours` (lưu) | - | xb_hr_overtime:15 | - |
| Unmatched Hours | `unmatched_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_unmatched_hours` (lưu) | - | xb_hr_overtime:18 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `matched_hours` | compute | ['date_start', 'date_end'] | xb_hr_overtime |
| `unmatched_hours` | compute | - | xb_hr_overtime |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `matched_hours` | `_compute_matched_hours` | Có | date_start, date_end | xb_hr_overtime/models/abstract_overtime_plan_line_match.py:22 |
| `unmatched_hours` | `_compute_unmatched_hours` | Có | - | xb_hr_overtime/models/abstract_overtime_plan_line_match.py:27 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_matched_hours`
Decorator: `api.depends('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/abstract_overtime_plan_line_match.py:22 | Không | - | matched_hours | - | - | - | - | - |

### `_compute_unmatched_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/abstract_overtime_plan_line_match.py:27 | Không | - | - | - | - | - | - | - |

### `_get_matched_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/abstract_overtime_plan_line_match.py:33 | Không | - | - | - | - | - | - | - |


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
