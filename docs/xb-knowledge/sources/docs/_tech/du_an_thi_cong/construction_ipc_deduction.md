# Hồ sơ kỹ thuật: `construction.ipc.deduction`

Mô tả: IPC Deductions  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=IPC Deductions

## Số liệu

- Trường: 15 (Xboss 15, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 15, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_customer_vendor_ipc | Tùy chỉnh Xboss | define | models/ipc_deductions.py:5 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc_deduction.py:6 |
| hotfix_xb_account_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc_deduction.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| IPC Reference | `ipc_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | construction.ipc | odoo_customer_vendor_ipc:9 | - |
| Deduction | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | odoo_customer_vendor_ipc:15 | - |
| Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:19 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:22 | - |
| Bill/Invoice | `bill_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | odoo_customer_vendor_ipc:25 | xb_account_ipc |
| Journal Entry | `journal_entry_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | odoo_customer_vendor_ipc:29 | xb_account_ipc |
| Method | `method` | Selection | Tùy chỉnh Xboss | - | - | - | - | `purchase` = Vendor Bill; `sale` = Customer Invoice; `general` = Manual Entry | xb_account_ipc:11 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_ipc:13 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_account_ipc:14 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.company_id` | - | xb_account_ipc:15 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.currency_id` | - | xb_account_ipc:16 | - |
| Previous Deduction Amount | `previous_deduction_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:21 | - |
| Cumulative Deduction Amount | `cumulative_deduction_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_deduction_amount` | - | xb_account_ipc:22 | - |
| - | `can_delete` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_ipc:24 | - |
| Is Customer IPC | `is_customer_ipc` | Boolean | Tùy chỉnh Xboss | - | - | - | related `ipc_id.is_customer_ipc` | - | xb_account_ipc:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `can_delete` | field_default | True | xb_account_ipc |
| `company_id` | related | ipc_id.company_id | - |
| `cumulative_deduction_amount` | compute | ['previous_deduction_amount', 'amount'] | xb_account_ipc |
| `currency_id` | related | ipc_id.currency_id | - |
| `is_customer_ipc` | related | ipc_id.is_customer_ipc | - |
| `sequence` | field_default | 10 | xb_account_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `cumulative_deduction_amount` | `_compute_cumulative_deduction_amount` | Không | previous_deduction_amount, amount | xb_account_ipc/models/construction_ipc_deduction.py:38 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ondelete_deduction` | - | You cannot delete this deduction because it has been inherited by another record. | xb_account_ipc/models/construction_ipc_deduction.py:32 |
| SQL `product_id_deduction_uniq` | unique(journal_id, ipc_id) | Journal must be unique per deduction | xb_account_ipc/models/construction_ipc_deduction.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:52 | Không | - | partner_id, payment_reference, project_id, ref | - | - | - | Default account is not set for journal %s; Account is not set for partner %s | - |
| 2 | hotfix_xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:9 | Không | - | partner_id, payment_reference, project_id, ref | - | - | - | Default account is not set for journal %s | **ghi đè không super** |

### `_compute_cumulative_deduction_amount`
Decorator: `api.depends('previous_deduction_amount', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:38 | Không | - | cumulative_deduction_amount | - | - | - | - | - |

### `_ondelete_deduction`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:32 | Không | - | - | - | - | - | You cannot delete this deduction because it has been inherited by another record. | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:116 | Không | - | - | - | - | - | - | - |

### `create_deduction_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_deduction.py:42 | Không | - | bill_id, journal_entry_id | tạo ? | - | - | - | gọi _prepare_move_vals |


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
| `project.group_project_manager` | RWCD | odoo_customer_vendor_ipc |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_ipc/models/construction_ipc_deduction.py:9 _prepare_move_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:9 | Trường ipc_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:15 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:19 | Trường description không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:22 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:25 | Trường bill_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/models/ipc_deductions.py:29 | Trường journal_entry_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:11 | Trường method không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:13 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:14 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:15 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:16 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:21 | Trường previous_deduction_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:22 | Trường cumulative_deduction_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:24 | Trường can_delete không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_deduction.py:25 | Trường is_customer_ipc không có trên view nào đã quét |
