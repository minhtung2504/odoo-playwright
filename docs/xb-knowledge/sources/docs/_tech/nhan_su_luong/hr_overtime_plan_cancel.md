# Hồ sơ kỹ thuật: `hr.overtime.plan.cancel`

Mô tả: Cancel Overtime Plan Wizard  
Loại: transient  
Thuộc tính: _description=Cancel Overtime Plan Wizard

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_overtime | Tùy chỉnh Xboss | define | wizard/hr_overtime_plan_cancel.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Overtime Plan | `overtime_plan_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.overtime.plan | xb_hr_overtime:11 | - |
| - | `reason` | Text | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_overtime:12 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Delete Overtime Plan | `action_cancel_overtime_plan` | object | - | - | - | xb_hr_overtime |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_cancel_overtime_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | wizard/hr_overtime_plan_cancel.py:14 | Không | - | - | - | - | - | - | mở ir.actions.client |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_hr_overtime/wizard/hr_overtime_plan_cancel_views.xml hr_overtime_plan_cancel_overtime_plan_form | Nút Delete Overtime Plan (action_cancel_overtime_plan) không giới hạn nhóm trên view |
