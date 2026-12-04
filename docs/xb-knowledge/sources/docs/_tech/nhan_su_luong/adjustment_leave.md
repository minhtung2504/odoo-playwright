# Hồ sơ kỹ thuật: `adjustment.leave`

Mô tả: Time Off Adjustment  
Loại: transient  
Thuộc tính: _description=Time Off Adjustment

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_holidays | Tùy chỉnh Xboss | define | wizards/adjustment_leave.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Time Off | `leave_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.leave | xb_hr_holidays:9 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_holidays:10 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_holidays:11 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | - | - | - | xb_hr_holidays |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | wizards/adjustment_leave.py:13 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| adjustment_leave_view_action | Time Off Adjustment | form | - | - | xb_hr_holidays |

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
| `hr_holidays.group_hr_holidays_manager` | RWCD | xb_hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr_holidays.group_hr_holidays_manager` | Administrator | hr_holidays.group_hr_holidays_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_hr_holidays/wizards/adjust_leave_views.xml adjustment_leave_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
