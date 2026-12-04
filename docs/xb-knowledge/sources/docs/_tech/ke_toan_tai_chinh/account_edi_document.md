# Hồ sơ kỹ thuật: `account.edi.document`

Mô tả: Electronic Document for an account.move  
Loại: model  
Thuộc tính: _description=Electronic Document for an account.move

## Số liệu

- Trường: 9 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 1; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account_edi | Chuẩn Odoo | define | models/account_edi_document.py:16 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_edi_document.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `move_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.move | account_edi:21 | - |
| - | `edi_format_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.edi.format | account_edi:22 | - |
| - | `attachment_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.attachment | account_edi:23 | - |
| - | `state` | Selection | Chuẩn Odoo | - | - | - | - | `to_send` = To Send; `sent` = Sent; `to_cancel` = To Cancel; `cancelled` = Cancelled | account_edi:28 | - |
| - | `error` | Html | Chuẩn Odoo | - | - | - | - | - | account_edi:29 | - |
| - | `blocking_level` | Selection | Chuẩn Odoo | - | - | - | - | `info` = Info; `warning` = Warning; `error` = Error | account_edi:30 | - |
| - | `name` | Char | Chuẩn Odoo | - | - | - | related `attachment_id.name` | - | account_edi:38 | - |
| Format Name | `edi_format_name` | Char | Chuẩn Odoo | - | - | - | related `edi_format_id.name` | - | account_edi:39 | - |
| - | `edi_content` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_edi_content` | - | account_edi:40 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `edi_content` | compute | ['move_id', 'error', 'state'] | l10n_vn_xb_edi |
| `edi_format_name` | related | edi_format_id.name | - |
| `name` | related | attachment_id.name | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `edi_content` | `_compute_edi_content` | Không | move_id, error, state | l10n_vn_xb_edi/models/account_edi_document.py:10 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_edi_document_by_move_by_format` | UNIQUE(edi_format_id, move_id) | Only one edi document by move by format | account_edi/models/account_edi_document.py:16 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_edi_content`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:51 | Không | - | edi_content | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_document.py:10 | Có | 0/1 | edi_content | - | - | - | - | ghi đè chuẩn |

### `_cron_process_documents_web_services`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:250 | Không | - | - | - | - | - | - | ref account_edi.ir_cron_edi_network |

### `_filter_edi_attachments_for_mailing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:266 | Không | - | - | - | - | 1 | - | - |

### `_prepare_jobs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:72 | Không | - | - | - | - | - | - | - |

### `_process_documents_no_web_services`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:205 | Không | - | - | - | - | - | - | gọi _process_job |

### `_process_documents_web_services`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:212 | Không | - | - | - | 3 | 1 | This document is being sent by another process already.  | gọi _process_job |

### `_process_job`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:108 | Không | - | attachment_id, blocking_level, error, state | - | - | 6 | All account.edi.document of a job should have the same state | - |

### `action_export_xml`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_document.py:65 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_document.py:23 | Có | 0/3 | - | tạo ? | - | - | You must configure VN E-Invoice serial in Account Journal to create VN E-Invoice document. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_edi.action_open_edi_documents | Electronic invoicing | tree | [('move_id', '=', active_id), ('error', '!=', False)] | - | account_edi |

## Menu

không có

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_edi_network | EDI: Perform web services operations | 1 days | False | model._cron_process_documents_web_services(job_count=20) | account_edi |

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
| `base.group_user` | R--- | account_edi |
| `account.group_account_invoice` | RWCD | account_edi |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_invoice` | Billing | base.group_user |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_edi_document.py:10 _compute_edi_content | Ghi đè hàm chuẩn Odoo |
