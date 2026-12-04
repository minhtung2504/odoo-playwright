# Hồ sơ kỹ thuật: `purchase.requisition.type`

Mô tả: Purchase Requisition Type  
Loại: model  
Thuộc tính: _description=Purchase Requisition Type, _order=sequence

## Số liệu

- Trường: 9 (Xboss 3, chuẩn bị sửa 1)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| purchase_requisition | Chuẩn Odoo | define | models/purchase_requisition.py:20 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/purchase_requisition_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Agreement Type | `name` | Char | Chuẩn Odoo | True | - | - | - | - | purchase_requisition:25 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 1 | - | - | purchase_requisition:26 | - |
| Agreement Selection Type | `exclusive` | Selection | Chuẩn bị ghi đè | True | - | multiple | - | `exclusive` = Select only one RFQ (exclusive); `multiple` = Select multiple RFQ (non-exclusive) | purchase_requisition:27 | xb_purchase_requisition |
| Quantities | `quantity_copy` | Selection | Chuẩn Odoo | True | - | none | - | `copy` = Use quantities of agreement; `none` = Set quantities manually | purchase_requisition:32 | - |
| Lines | `line_copy` | Selection | Chuẩn Odoo | True | - | copy | - | `copy` = Use lines of agreement; `none` = Do not create RfQ lines automatically | purchase_requisition:35 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | purchase_requisition:38 | - |
| Create Bill | `is_create_bill` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_create_bill` (lưu) | - | xb_purchase_requisition:8 | - |
| Create Advance Payment | `is_create_adv_payment` | Boolean | Tùy chỉnh Xboss | - | False | - | - | - | xb_purchase_requisition:9 | - |
| Just Apply Price Same Product | `is_apply_price_same_product` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_purchase_requisition:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | purchase_requisition |
| `exclusive` | field_default | multiple | xb_purchase_requisition |
| `is_apply_price_same_product` | field_default | - | xb_purchase_requisition |
| `is_create_bill` | compute | ['exclusive'] | xb_purchase_requisition |
| `line_copy` | field_default | copy | purchase_requisition |
| `quantity_copy` | field_default | none | purchase_requisition |
| `sequence` | field_default | 1 | purchase_requisition |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_create_bill` | `_compute_is_create_bill` | Có | exclusive | xb_purchase_requisition/models/purchase_requisition_type.py:13 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_create_bill`
Decorator: `api.depends('exclusive')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition_type.py:13 | Không | - | is_create_bill | - | - | - | - | - |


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
| `purchase.group_purchase_user` | R--- | purchase_requisition |
| `purchase.group_purchase_manager` | RWCD | purchase_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
