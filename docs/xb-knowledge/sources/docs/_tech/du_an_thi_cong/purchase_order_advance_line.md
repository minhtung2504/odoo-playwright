# Hồ sơ kỹ thuật: `purchase.order.advance.line`

Mô tả: Purchase Contract Advance Tracking  
Loại: model  
Kế thừa: `advance.tracking.mixin`  
Thuộc tính: _description=Purchase Contract Advance Tracking

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/advance_tracking_mixin.py:61 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Purchase Order | `order_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | purchase.order | xb_account_ipc:66 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | - | xb_account_ipc:67 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.company_id` | - | xb_account_ipc:68 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | order_id.company_id | - |
| `currency_id` | related | order_id.currency_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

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
| `base.group_user` | RWCD | xb_account_ipc |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_ipc/models/advance_tracking_mixin.py:66 | Trường order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/advance_tracking_mixin.py:67 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/advance_tracking_mixin.py:68 | Trường company_id không có trên view nào đã quét |
