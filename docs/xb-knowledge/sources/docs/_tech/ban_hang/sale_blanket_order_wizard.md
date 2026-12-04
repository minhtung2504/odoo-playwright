# Hồ sơ kỹ thuật: `sale.blanket.order.wizard`

Mô tả: Blanket order wizard  
Loại: transient  
Thuộc tính: _description=Blanket order wizard

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| sale_blanket_order | Tùy chỉnh Xboss | define | wizard/create_sale_orders.py:10 |
| xb_sale_blanket_order | Tùy chỉnh Xboss | extend | wizard/create_sale_orders.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `blanket_order_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self._default_order() | - | sale.blanket.order | sale_blanket_order:81 | - |
| Purchase Order | `sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | sale_blanket_order:86 | - |
| Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | _default_lines | - | sale.blanket.order.wizard.line | sale_blanket_order:89 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `blanket_order_id` | field_default | lambda self: self._default_order() | sale_blanket_order |
| `line_ids` | field_default | _default_lines | sale_blanket_order |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create and View Order | `create_sale_order` | object | - | - | - | sale_blanket_order |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_so_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:96 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:6 | Có | 0/3 | manufacturere_id, secondary_uom | - | - | - | - | - |

### `_prepare_so_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:109 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:16 | Có | 0/4 | contract_project_id | - | - | - | - | - |

### `_check_consistency`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:134 | Không | - | - | - | - | - | - | - |

### `_check_valid_blanket_order_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:30 | Không | - | - | - | - | - | The sale has already been completed.; Sale Blanket Order %s is not open; You have to select lines from the same company. | - |

### `_default_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:54 | Không | - | - | tạo ? | - | - | - | gọi _check_valid_blanket_order_line,_default_order |

### `_default_order`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:15 | Không | - | - | - | - | - | You can't create a sale order from an expired blanket order! | - |

### `create_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | wizard/create_sale_orders.py:139 | Không | - | - | tạo sale.order | - | - | An order can't be empty; Can not create Sale Order from Blanket Order lines with different currencies; You can't order more than the remaining quantities | mở sale.order; gọi _check_consistency,_prepare_so_line_vals,_prepare_so_vals |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_create_sale_order | Create Sale Order | form | - | - | sale_blanket_order |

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
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:81 | Trường blanket_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/wizard/create_sale_orders.py:86 | Trường sale_order_id không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}
