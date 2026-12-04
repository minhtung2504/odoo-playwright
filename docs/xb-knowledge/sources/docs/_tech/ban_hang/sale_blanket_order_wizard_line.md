# Hồ sơ kỹ thuật: `sale.blanket.order.wizard.line`

Mô tả: Blanket order wizard line  
Loại: transient  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Blanket order wizard line

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 12, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| sale_blanket_order | Tùy chỉnh Xboss | define | wizard/create_sale_orders.py:206 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.blanket.order.wizard | sale_blanket_order:211 | - |
| - | `blanket_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.blanket.order.line | sale_blanket_order:212 | - |
| - | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.analytic_distribution` | - | sale_blanket_order:213 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.product_id` | product.product | sale_blanket_order:214 | - |
| Unit of Measure | `product_uom` | Many2one | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.product_uom` | uom.uom | sale_blanket_order:217 | - |
| Scheduled Date | `date_schedule` | Date | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:220 | - |
| - | `remaining_uom_qty` | Float | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.remaining_uom_qty` | - | sale_blanket_order:221 | - |
| Quantity to Order | `qty` | Float | Tùy chỉnh Xboss | True | - | - | - | - | sale_blanket_order:222 | - |
| - | `price_unit` | Float | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.price_unit` | - | sale_blanket_order:223 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.currency_id` | res.currency | sale_blanket_order:224 | - |
| Vendor | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.partner_id` | res.partner | sale_blanket_order:225 | - |
| - | `taxes_id` | Many2many | Tùy chỉnh Xboss | - | - | - | related `blanket_line_id.taxes_id` | account.tax | sale_blanket_order:228 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `analytic_distribution` | related | blanket_line_id.analytic_distribution | - |
| `currency_id` | related | blanket_line_id.currency_id | - |
| `partner_id` | related | blanket_line_id.partner_id | - |
| `price_unit` | related | blanket_line_id.price_unit | - |
| `product_id` | related | blanket_line_id.product_id | - |
| `product_uom` | related | blanket_line_id.product_uom | - |
| `remaining_uom_qty` | related | blanket_line_id.remaining_uom_qty | - |
| `taxes_id` | related | blanket_line_id.taxes_id | - |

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
| `base.group_user` | RWCD | sale_blanket_order |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:211 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:212 | Trường blanket_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:213 | Trường analytic_distribution không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:214 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:217 | Trường product_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:220 | Trường date_schedule không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:221 | Trường remaining_uom_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:222 | Trường qty không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:223 | Trường price_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:224 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:225 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:228 | Trường taxes_id không có trên view nào đã quét |
