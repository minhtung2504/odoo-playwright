# Hồ sơ kỹ thuật: `job.cost.group`

Loại: model  

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_job_costing_management | Tùy chỉnh Xboss | define | models/job_cost_group.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_job_costing_management:7 | - |
| Reference | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_job_costing_management:8 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_job_costing_management:9 | - |
| Cost Items | `cost_item_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_job_costing_management:10 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_job_costing_management:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_job_costing_management |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_job_cost_group | Job Cost Group | tree,form | - | {} | xb_job_costing_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_job_cost_group | Job Cost Groups | account.menu_analytic_accounting | - | xb_job_costing_management |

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
| `base.group_user` | R--- | xb_job_costing_management |
| `analytic.group_analytic_accounting` | RWCD | xb_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `analytic.group_analytic_accounting` | Analytic Accounting | - |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_job_costing_management/models/job_cost_group.py:11 | Trường company_id không có trên view nào đã quét |
