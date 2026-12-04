# Hồ sơ kỹ thuật: `product.return.reason`

Mô tả: Products Return Reason  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Products Return Reason

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_product_return_reason | Tùy chỉnh Xboss | define | models/product_return_reason.py:8 |
| xb_product_return_reason_stock | Tùy chỉnh Xboss | extend | models/product_return_reason.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Title | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_product_return_reason:13 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_product_return_reason:15 | - |
| Returned Products | `product_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_product_ids` (lưu) | product.product | xb_product_return_reason:17 | - |
| Products Count | `products_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_products_count` | - | xb_product_return_reason:20 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_product_return_reason:22 | - |
| Stock Moves | `stock_move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.move | xb_product_return_reason_stock:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_product_return_reason |
| `product_ids` | compute | ['stock_move_ids'] | xb_product_return_reason_stock |
| `products_count` | compute | ['product_ids'] | xb_product_return_reason |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `product_ids` | `_compute_product_ids` | Có | stock_move_ids | xb_product_return_reason_stock/models/product_return_reason.py:10 |
| `products_count` | `_compute_products_count` | Không | product_ids | xb_product_return_reason/models/product_return_reason.py:37 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `name_unique` | UNIQUE(name) | The Title of the reason must be unique | xb_product_return_reason/models/product_return_reason.py:8 |
| SQL `name_description_check` | CHECK(name != description) | The title of the reason should not be the description | xb_product_return_reason/models/product_return_reason.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_product_ids`
Decorator: `api.depends('stock_move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_return_reason | Tùy chỉnh Xboss | models/product_return_reason.py:33 | Không | - | - | - | - | - | - | - |
| 2 | xb_product_return_reason_stock | Tùy chỉnh Xboss | models/product_return_reason.py:10 | Không | - | product_ids | - | - | - | - | - |

### `_compute_products_count`
Decorator: `api.depends('product_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_return_reason | Tùy chỉnh Xboss | models/product_return_reason.py:37 | Không | - | products_count | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_return_reason | Tùy chỉnh Xboss | models/product_return_reason.py:41 | Có | 2/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_product_return_reason | Product Return Reason | tree,form | - | - | xb_product_return_reason |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_product_return_reason | Products Return Reasons | stock.menu_stock_inventory_control | xb_product_return_reason.group_return_reason_manager | xb_product_return_reason_stock |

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
| `base.group_user` | R--- | xb_product_return_reason |
| `group_return_reason_manager` | RWCD | xb_product_return_reason |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_product_return_reason.group_return_reason_manager` | Return Reasons Manager | base.group_user |
| `stock.base.group_user` | - | stock.group_production_lot |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_product_return_reason/models/product_return_reason.py:17 | Trường product_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_return_reason/models/product_return_reason.py:20 | Trường products_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_return_reason_stock/models/product_return_reason.py:7 | Trường stock_move_ids không có trên view nào đã quét |
