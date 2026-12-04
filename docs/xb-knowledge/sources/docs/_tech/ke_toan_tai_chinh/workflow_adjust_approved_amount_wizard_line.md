# Hồ sơ kỹ thuật: `workflow.adjust.approved.amount.wizard.line`

Mô tả: Workflow Adjust Approved Amount Wizard Line  
Loại: transient  
Thuộc tính: _description=Workflow Adjust Approved Amount Wizard Line

## Số liệu

- Trường: 14 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 14, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | define | wizard/workflow_adjust_approved_amount_wizard.py:55 |
| hotfix_xb_approval_40 | Tùy chỉnh Xboss | extend | wizard/workflow_adjust_approved_amount_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Wizard | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | workflow.adjust.approved.amount.wizard | xb_hr_expense_employee_advance_request:59 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:60 | - |
| Reference | `ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:61 | - |
| Vendor | `vendor_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_expense_employee_advance_request:62 | - |
| Total Amount | `amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:63 | - |
| Is Refused | `is_refused` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:64 | - |
| Total Amount Approved | `approved_amount` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_approved_amount` (lưu) | - | xb_hr_expense_employee_advance_request:65 | - |
| Remarks | `remarks` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:66 | - |
| Untaxed Amount | `untaxed_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:67 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_hr_expense_employee_advance_request:68 | - |
| Res ID | `res_id` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:69 | - |
| Res Model | `res_model` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:70 | - |
| Is Invalid ? | `is_invalid` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:71 | - |
| Is Readonly Approved Amount | `is_readonly_approved_amount` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_readonly_approved_amount` | - | xb_hr_expense_employee_advance_request:72 | hotfix_xb_approval_40 |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `approved_amount` | onchange | ['is_refused'] | xb_hr_expense_employee_advance_request _onchange_is_refused |
| `approved_amount` | onchange | ['is_invalid'] | xb_hr_expense_employee_advance_request _onchange_is_invalid |
| `approved_amount` | compute | ['is_refused'] | xb_hr_expense_employee_advance_request |
| `is_invalid` | field_default | - | xb_hr_expense_employee_advance_request |
| `is_readonly_approved_amount` | compute | ['is_invalid', 'is_refused', 'res_model', 'is_invalid', 'is_refused', 'res_model'] | hotfix_xb_approval_40 |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_is_refused` | is_refused | approved_amount | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:103 |
| `_onchange_is_invalid` | is_invalid | approved_amount | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:110 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `approved_amount` | `_compute_approved_amount` | Có | is_refused | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:90 |
| `is_readonly_approved_amount` | `_compute_is_readonly_approved_amount` | Không | is_invalid, is_refused, res_model, is_invalid, is_refused, res_model | hotfix_xb_approval_40/wizard/workflow_adjust_approved_amount_wizard.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_readonly_approved_amount`
Decorator: `api.depends('is_invalid', 'is_refused', 'res_model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:75 | Không | - | is_readonly_approved_amount | - | - | - | - | - |
| 2 | hotfix_xb_approval_40 | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:11 | Không | - | is_readonly_approved_amount | - | - | - | - | - |

### `_compute_approved_amount`
Decorator: `api.depends('is_refused')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:90 | Không | - | approved_amount | - | - | - | - | - |

### `_onchange_is_invalid`
Decorator: `api.onchange('is_invalid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:110 | Không | - | approved_amount | - | - | - | - | - |

### `_onchange_is_refused`
Decorator: `api.onchange('is_refused')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:103 | Không | - | approved_amount | - | - | - | - | - |

### `_prepare_update_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | wizard/workflow_adjust_approved_amount_wizard.py:94 | Không | - | - | - | - | - | - | - |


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
| `base.group_user` | RWCD | xb_hr_expense_employee_advance_request |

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
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:59 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:60 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:61 | Trường ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:62 | Trường vendor_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:63 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:64 | Trường is_refused không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:65 | Trường approved_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:66 | Trường remarks không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:67 | Trường untaxed_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:68 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:69 | Trường res_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:70 | Trường res_model không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:71 | Trường is_invalid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/wizard/workflow_adjust_approved_amount_wizard.py:72 | Trường is_readonly_approved_amount không có trên view nào đã quét |
