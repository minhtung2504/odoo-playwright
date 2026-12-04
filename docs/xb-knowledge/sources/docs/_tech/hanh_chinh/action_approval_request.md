# Hồ sơ kỹ thuật: `action.approval.request`

Mô tả: Action Approval Request  
Loại: model  
Thuộc tính: _description=Action Approval Request

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_web_approval | Tùy chỉnh Xboss | define | models/web_approval.py:744 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Linked Activity | `mail_activity_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | mail.activity | xb_web_approval:748 | - |
| Approval Rule | `rule_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | action.approval.rule | xb_web_approval:750 | - |
| Record ID | `res_id` | Many2oneReference | Tùy chỉnh Xboss | True | - | - | - | - | xb_web_approval:752 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `notify_to_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:754 | Không | - | - | - | - | - | - | message_post_with_source |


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
| `base.group_system` | RWCD | xb_web_approval |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:748 | Trường mail_activity_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:750 | Trường rule_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:752 | Trường res_id không có trên view nào đã quét |
