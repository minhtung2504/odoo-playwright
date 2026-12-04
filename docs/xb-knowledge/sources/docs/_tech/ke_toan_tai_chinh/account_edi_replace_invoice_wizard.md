# Hồ sơ kỹ thuật: `account.edi.replace.invoice.wizard`

Mô tả: Account EDI Replace Invoice Wizard  
Loại: transient  
Thuộc tính: _description=Account EDI Replace Invoice Wizard

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 3)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 3, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | define | wizard/account_edi_replace_invoice_wizard.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_11 | Tùy chỉnh Xboss | extend | wizard/account_edi_replace_invoice_wizard.py:4 |
| hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | define | wizard/account_edi_replace_invoice_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | l10n_vn_xb_accounting_sinvoice:8 | hotfix_sinvoice_replace_invoice |
| Customer Invoice | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | l10n_vn_xb_accounting_sinvoice:9 | hotfix_sinvoice_replace_invoice |
| Date | `date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:10 | hotfix_sinvoice_replace_invoice |
| Reason Create Replace Invoice | `reason` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:11 | hotfix_sinvoice_replace_invoice |
| S-invoice Replace Note | `note` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:12 | hotfix_sinvoice_replace_invoice |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Replace Invoice | `action_confirm` | object | - | - | - | l10n_vn_xb_accounting_sinvoice |
| Create Replace Invoice | `action_confirm` | object | - | - | - | hotfix_sinvoice_replace_invoice |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | wizard/account_edi_replace_invoice_wizard.py:23 | Không | - | line_ids | tạo account.move | - | - | - | message_post; gọi _modify_default_reverse_values |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_11 | Tùy chỉnh Xboss | wizard/account_edi_replace_invoice_wizard.py:7 | Không | - | line_ids | tạo account.move | - | - | - | **ghi đè không super**; message_post; gọi _modify_default_reverse_values |
| 3 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | wizard/account_edi_replace_invoice_wizard.py:24 | Không | - | line_ids | tạo account.move | - | - | - | **ghi đè không super**; gọi _modify_default_reverse_values |

### `_modify_default_reverse_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | wizard/account_edi_replace_invoice_wizard.py:14 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | wizard/account_edi_replace_invoice_wizard.py:14 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_edi_replace_invoice_wizard_action | Replace Invoice | form | - | - | l10n_vn_xb_accounting_sinvoice |
| account_edi_replace_invoice_wizard_action | Replace Invoice | form | - | - | hotfix_sinvoice_replace_invoice |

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
| `base.group_user` | RWCD | l10n_vn_xb_accounting_sinvoice |
| `base.group_user` | RWCD | hotfix_sinvoice_replace_invoice |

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
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/wizard/account_edi_replace_invoice_wizard.py:14 _modify_default_reverse_values | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice_11/wizard/account_edi_replace_invoice_wizard.py:7 action_confirm | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/wizard/account_edi_replace_invoice_wizard.py:24 action_confirm | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sensitive_button_no_group | Trung bình | l10n_vn_xb_accounting_sinvoice/wizard/account_edi_replace_invoice_wizard_views.xml account_edi_replace_invoice_wizard_form_view | Nút Create Replace Invoice (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hotfix_sinvoice_replace_invoice/wizard/account_edi_replace_invoice_wizard_views.xml account_edi_replace_invoice_wizard_form_view | Nút Create Replace Invoice (action_confirm) không giới hạn nhóm trên view |
