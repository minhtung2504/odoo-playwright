# Hồ sơ kỹ thuật: `purchase.order.requisition.union`

Mô tả: Purchase Order & Blanket Order Union  
Loại: model  
Thuộc tính: _auto=False, _description=Purchase Order & Blanket Order Union, _order=deadline, name

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_purchase_requisition_request | Tùy chỉnh Xboss | define | report/purchase_order_requisition_union.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_requisition_request:12 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_purchase_requisition_request:13 | - |
| Deadline | `deadline` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_requisition_request:14 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_requisition_request:16 | - |
| Residual Amount | `residual_amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_requisition_request:17 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.currency | xb_purchase_requisition_request:18 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_purchase_requisition_request:19 | - |
| Purchase Order | `purchase_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | purchase.order | xb_purchase_requisition_request:21 | - |
| Blanket Order | `requisition_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | purchase.requisition | xb_purchase_requisition_request:22 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('currency_id', 'amount', 'purchase_id', 'requisition_id', 'residual_amount')`, `api.depends_context('show_total_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | report/purchase_order_requisition_union.py:63 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | report/purchase_order_requisition_union.py:24 | Không | - | - | - | 1 | - | - | - |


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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| purchase_order_requisition_union_comp_rule | Purchase Order & Blanket Order Union Multi-Company | [('company_id', 'in', company_ids)] | - | - | xb_purchase_requisition_request |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_purchase_requisition_request |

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
| raw_sql | Cao | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:24 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:12 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:13 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:14 | Trường deadline không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:16 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:17 | Trường residual_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:18 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:19 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:21 | Trường purchase_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/report/purchase_order_requisition_union.py:22 | Trường requisition_id không có trên view nào đã quét |
