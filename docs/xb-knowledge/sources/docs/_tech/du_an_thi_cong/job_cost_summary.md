# Hồ sơ kỹ thuật: `job.cost.summary`

Mô tả: Job Cost Summary  
Loại: model  
Thuộc tính: _description=Job Cost Summary

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_job_costing_management | Tùy chỉnh Xboss | define | models/job_cost_summary.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Display Type | `display_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `line_note` = Line Note; `line_section` = Line Section | xb_job_costing_management:8 | - |
| Job Cost Sheet | `cost_sheet_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | xb_job_costing_management:9 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:10 | - |
| Total Cost | `total_cost` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:11 | - |
| Section Total | `section_total` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `display_type` | field_default | - | xb_job_costing_management |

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
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_summary.py:8 | Trường display_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_summary.py:9 | Trường cost_sheet_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_summary.py:10 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_summary.py:11 | Trường total_cost không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_summary.py:12 | Trường section_total không có trên view nào đã quét |
