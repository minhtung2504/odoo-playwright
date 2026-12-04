# Hồ sơ kỹ thuật: `product.supplierinfo`

Mô tả: Supplier Pricelist  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Supplier Pricelist, _order=sequence, min_qty DESC, price, id, _rec_name=partner_id

## Số liệu

- Trường: 19 (Xboss 2, chuẩn bị sửa 13)
- Hàm: 16 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| product | Chuẩn Odoo | define | models/product_supplierinfo.py:7 |
| product | Chuẩn Odoo | extend | populate/product.py:97 |
| xb_product_standard_price_access | Tùy chỉnh Xboss | extend | models/product_supplierinfo.py:4 |
| purchase | Chuẩn Odoo | extend | models/product.py:88 |
| xb_vendor_price_lock | Tùy chỉnh Xboss | extend | models/product_supplierinfo.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Vendor | `partner_id` | Many2one | Chuẩn bị ghi đè | True | - | - | - | res.partner | product:21 | xb_vendor_price_lock |
| Vendor Product Name | `product_name` | Char | Chuẩn bị ghi đè | - | - | - | - | - | product:25 | xb_vendor_price_lock |
| Vendor Product Code | `product_code` | Char | Chuẩn bị ghi đè | - | - | - | - | - | product:28 | xb_vendor_price_lock |
| Sequence | `sequence` | Integer | Chuẩn bị ghi đè | - | - | 1 | - | - | product:31 | xb_vendor_price_lock |
| Unit of Measure | `product_uom` | Many2one | Chuẩn bị ghi đè | - | - | - | related `product_tmpl_id.uom_po_id` | uom.uom | product:33 | xb_vendor_price_lock |
| Quantity | `min_qty` | Float | Chuẩn bị ghi đè | True | - | 0.0 | - | - | product:36 | xb_vendor_price_lock |
| Price | `price` | Float | Chuẩn bị ghi đè | True | - | 0.0 | - | - | product:39 | xb_vendor_price_lock |
| Discounted Price | `price_discounted` | Float | Chuẩn Odoo | - | - | - | compute `_compute_price_discounted` | - | product:42 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company.id | - | res.company | product:43 | - |
| Currency | `currency_id` | Many2one | Chuẩn bị ghi đè | True | - | lambda self: self.env.company.currency_id.id | - | res.currency | product:46 | xb_vendor_price_lock |
| Start Date | `date_start` | Date | Chuẩn bị ghi đè | - | - | - | - | - | product:50 | xb_vendor_price_lock |
| End Date | `date_end` | Date | Chuẩn bị ghi đè | - | - | - | - | - | product:51 | xb_vendor_price_lock |
| Product Variant | `product_id` | Many2one | Chuẩn bị ghi đè | - | - | _default_product_id | - | product.product | product:52 | xb_vendor_price_lock |
| Product Template | `product_tmpl_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | product.template | product:57 | xb_vendor_price_lock |
| Variant Count | `product_variant_count` | Integer | Chuẩn Odoo | - | - | - | related `product_tmpl_id.product_variant_count` | - | product:60 | - |
| Delivery Lead Time | `delay` | Integer | Chuẩn bị ghi đè | True | - | 1 | - | - | product:61 | xb_vendor_price_lock |
| Discount (%) | `discount` | Float | Chuẩn Odoo | - | False | - | - | - | product:64 | - |
| Is Price editable | `is_standard_price_editable` | Boolean | Tùy chỉnh Xboss | - | - | _default_is_standard_price_editable | compute `_compute_is_standard_price_editable` | - | xb_product_standard_price_access:10 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | confirmed | - | `STATES` | xb_vendor_price_lock:27 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company.id | product |
| `currency_id` | field_default | lambda self: self.env.company.currency_id.id | xb_vendor_price_lock |
| `currency_id` | onchange | ['partner_id'] | purchase _onchange_partner_id |
| `delay` | field_default | 1 | xb_vendor_price_lock |
| `is_standard_price_editable` | field_default | _default_is_standard_price_editable | xb_product_standard_price_access |
| `is_standard_price_editable` | compute | ['uid'] | xb_product_standard_price_access |
| `min_qty` | field_default | - | xb_vendor_price_lock |
| `price` | field_default | - | xb_vendor_price_lock |
| `price_discounted` | compute | ['discount', 'price'] | product |
| `product_id` | field_default | _default_product_id | xb_vendor_price_lock |
| `product_id` | onchange | ['product_tmpl_id'] | product _onchange_product_tmpl_id |
| `product_uom` | related | product_tmpl_id.uom_po_id | - |
| `product_variant_count` | related | product_tmpl_id.product_variant_count | - |
| `sequence` | field_default | 1 | xb_vendor_price_lock |
| `state` | field_default | confirmed | xb_vendor_price_lock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_product_tmpl_id` | product_tmpl_id | product_id | product/models/product_supplierinfo.py:75 |
| `_onchange_partner_id` | partner_id | currency_id | purchase/models/product.py:92 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `price_discounted` | `_compute_price_discounted` | Không | discount, price | product/models/product_supplierinfo.py:70 |
| `is_standard_price_editable` | `_compute_is_standard_price_editable` | Không | uid | xb_product_standard_price_access/models/product_supplierinfo.py:13 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_locked` | - | You are not allowed to delete a pricelist which is in locked state. Here are some information for the pricelist that cannot be deleted: Vendor: %s Product: %s  | xb_vendor_price_lock/models/product_supplierinfo.py:41 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Lock | `action_lock` | object | state == 'locked' | purchase.group_purchase_manager | - | xb_vendor_price_lock |
| Unlock | `action_unlock` | object | state == 'confirmed' | purchase.group_purchase_manager | - | xb_vendor_price_lock |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_filtered_supplier`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:104 | Không | - | - | - | - | - | - | - |
| 2 | purchase | Chuẩn Odoo | models/product.py:95 | Có | 1/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:95 | Có | 1/0 | - | tạo ? | - | - | - | gọi _sanitize_vals |
| 2 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:58 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _check_purchase_price |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:100 | Có | 1/0 | - | - | - | - | - | gọi _sanitize_vals |
| 2 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:51 | Có | 1/0 | - | - | - | - | Only Purchase Manager can edit locked vendor pricelist | ghi đè chuẩn |

### `_check_purchase_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:63 | Không | - | - | - | - | - | Creating a new vendor pricelist for product '%s' from the vendor '%s' is forbidden while such an existing record is locked.  Please contact your Purchase Manager to ask him to unlock all records corre | - |

### `_compute_is_standard_price_editable`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_standard_price_access | Tùy chỉnh Xboss | models/product_supplierinfo.py:13 | Không | - | is_standard_price_editable | - | - | - | - | - |

### `_compute_price_discounted`
Decorator: `api.depends('discount', 'price')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:70 | Không | - | price_discounted | - | - | - | - | - |

### `_default_is_standard_price_editable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_standard_price_access | Tùy chỉnh Xboss | models/product_supplierinfo.py:7 | Không | - | - | - | - | - | - | - |

### `_default_product_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:13 | Không | - | - | - | - | - | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/product.py:92 | Không | - | currency_id | - | - | - | - | - |

### `_onchange_product_tmpl_id`
Decorator: `api.onchange('product_tmpl_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:75 | Không | - | product_id | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:103 | Không | - | - | - | - | - | - | - |

### `_sanitize_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:87 | Không | - | product_tmpl_id | - | - | - | - | - |

### `_unlink_except_locked`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:41 | Không | - | - | - | - | - | You are not allowed to delete a pricelist which is in locked state. Here are some information for the pricelist that cannot be deleted: Vendor: %s Product: %s  | - |

### `action_lock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:34 | Không | - | state | - | - | - | - | gọi write |

### `action_unlock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/product_supplierinfo.py:37 | Không | - | state | - | - | - | - | gọi write |

### `get_import_templates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_supplierinfo.py:81 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| product_supplierinfo_type_action | Vendor Pricelists | tree,form,kanban | - | {'visible_product_tmpl_id': False, 'search_default_active_products': True} | product |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_product_pricelist_action2_purchase | - | menu_purchase_config | - | purchase |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| product_supplierinfo_comp_rule | product supplierinfo company rule | ['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)] | - | - | product |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | product |
| `base.group_system` | RWCD | product |
| `purchase.group_purchase_manager` | RWCD | purchase |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_vendor_price_lock/models/product_supplierinfo.py:58 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_vendor_price_lock/models/product_supplierinfo.py:51 write | Ghi đè hàm chuẩn Odoo |
