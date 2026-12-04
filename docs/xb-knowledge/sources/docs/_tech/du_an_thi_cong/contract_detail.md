# Hồ sơ kỹ thuật: `contract.detail`

Mô tả: Contract Details  
Loại: model  
Thuộc tính: _description=Contract Details

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 8, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_job_costing_management | Tùy chỉnh Xboss | define | models/contract_detail.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Sale Order | `sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | xb_job_costing_management:7 | - |
| Purchase Order | `purchase_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_job_costing_management:8 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_job_costing_management:9 | - |
| Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:10 | - |
| Reference Number | `reference_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:11 | - |
| Effective Date | `effective_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:12 | - |
| Amount Subtotal | `amount_subtotal` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:13 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `sale_order_id.currency_id` | res.currency | xb_job_costing_management:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `currency_id` | related | sale_order_id.currency_id | - |
| `sequence` | field_default | 10 | xb_job_costing_management |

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
| `base.group_user` | RWCD | xb_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:7 | Trường sale_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:8 | Trường purchase_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:9 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:10 | Trường description không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:11 | Trường reference_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:12 | Trường effective_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:13 | Trường amount_subtotal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/contract_detail.py:14 | Trường currency_id không có trên view nào đã quét |
