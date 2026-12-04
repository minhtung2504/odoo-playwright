# Hồ sơ kỹ thuật: `account.move.send`

Mô tả: Account Move Send  
Loại: transient  
Thuộc tính: _description=Account Move Send

## Số liệu

- Trường: 18 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 56 (ghi đè hàm chuẩn 4, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | wizard/account_move_send.py:10 |
| account_edi | Chuẩn Odoo | extend | wizard/account_move_send.py:4 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | wizard/account_move_send.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_company_id` (lưu) | res.company | account:14 | - |
| - | `move_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.move | account:15 | - |
| - | `mode` | Selection | Chuẩn Odoo | - | False | - | compute `_compute_mode` (lưu) | `invoice_single` = Invoice Single; `invoice_multi` = Invoice Multi | account:16 | - |
| - | `enable_download` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_enable_download` | - | account:27 | - |
| Download | `checkbox_download` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_checkbox_download` (lưu) | - | account:28 | - |
| - | `enable_send_mail` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_enable_send_mail` | - | account:36 | - |
| Email | `checkbox_send_mail` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_checkbox_send_mail` (lưu) | - | account:37 | - |
| - | `display_mail_composer` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_send_mail_extra_fields` | - | account:43 | - |
| - | `send_mail_warning_message` | Json | Chuẩn Odoo | - | - | - | compute `_compute_send_mail_extra_fields` | - | account:44 | - |
| - | `send_mail_readonly` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_send_mail_extra_fields` | - | account:45 | - |
| Use template | `mail_template_id` | Many2one | Chuẩn Odoo | - | - | - | - | mail.template | account:46 | - |
| Lang | `mail_lang` | Char | Chuẩn Odoo | - | - | - | compute `_compute_mail_lang` | - | account:51 | - |
| Recipients | `mail_partner_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_mail_partner_ids` (lưu) | res.partner | account:55 | - |
| Subject | `mail_subject` | Char | Chuẩn Odoo | - | False | - | compute `_compute_mail_subject_body` (lưu) | - | account:62 | - |
| Contents | `mail_body` | Html | Chuẩn Odoo | - | False | - | compute `_compute_mail_subject_body` (lưu) | - | account:68 | - |
| - | `mail_attachments_widget` | Json | Chuẩn Odoo | - | False | - | compute `_compute_mail_attachments_widget` (lưu) | - | account:75 | - |
| - | `display_attachments_widget` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_attachments_widget` | - | account:81 | - |
| - | `attachments_not_supported` | Json | Chuẩn Odoo | - | - | - | compute `_compute_attachments_not_supported` | - | account:85 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `attachments_not_supported` | compute | ['display_attachments_widget', 'mail_attachments_widget'] | account |
| `checkbox_download` | compute | ['enable_download'] | account |
| `checkbox_send_mail` | compute | ['enable_send_mail'] | account |
| `company_id` | compute | ['move_ids'] | account |
| `display_attachments_widget` | compute | ['checkbox_send_mail'] | account |
| `display_mail_composer` | compute | ['checkbox_send_mail'] | account |
| `enable_download` | compute | ['move_ids'] | account |
| `enable_send_mail` | compute | ['move_ids'] | account |
| `mail_attachments_widget` | compute | ['mail_template_id'] | account |
| `mail_body` | compute | ['mail_template_id', 'mail_lang'] | account |
| `mail_lang` | compute | ['mail_template_id'] | account |
| `mail_partner_ids` | compute | ['mail_template_id', 'mail_lang'] | account |
| `mail_subject` | compute | ['mail_template_id', 'mail_lang'] | account |
| `mode` | compute | ['move_ids'] | account |
| `send_mail_readonly` | compute | ['checkbox_send_mail'] | account |
| `send_mail_warning_message` | compute | ['checkbox_send_mail'] | account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | move_ids | account/wizard/account_move_send.py:259 |
| `mode` | `_compute_mode` | Có | move_ids | account/wizard/account_move_send.py:266 |
| `enable_download` | `_compute_enable_download` | Không | move_ids | account/wizard/account_move_send.py:271 |
| `checkbox_download` | `_compute_checkbox_download` | Có | enable_download | account/wizard/account_move_send.py:276 |
| `enable_send_mail` | `_compute_enable_send_mail` | Không | move_ids | account/wizard/account_move_send.py:281 |
| `checkbox_send_mail` | `_compute_checkbox_send_mail` | Có | enable_send_mail | account/wizard/account_move_send.py:286 |
| `display_mail_composer` | `_compute_send_mail_extra_fields` | Không | checkbox_send_mail | account/wizard/account_move_send.py:291 |
| `send_mail_warning_message` | `_compute_send_mail_extra_fields` | Không | checkbox_send_mail | account/wizard/account_move_send.py:291 |
| `send_mail_readonly` | `_compute_send_mail_extra_fields` | Không | checkbox_send_mail | account/wizard/account_move_send.py:291 |
| `mail_lang` | `_compute_mail_lang` | Không | mail_template_id | account/wizard/account_move_send.py:309 |
| `mail_partner_ids` | `_compute_mail_partner_ids` | Có | mail_template_id, mail_lang | account/wizard/account_move_send.py:317 |
| `mail_subject` | `_compute_mail_subject_body` | Có | mail_template_id, mail_lang | account/wizard/account_move_send.py:325 |
| `mail_body` | `_compute_mail_subject_body` | Có | mail_template_id, mail_lang | account/wizard/account_move_send.py:325 |
| `mail_attachments_widget` | `_compute_mail_attachments_widget` | Có | mail_template_id | account/wizard/account_move_send.py:334 |
| `display_attachments_widget` | `_compute_display_attachments_widget` | Không | checkbox_send_mail | account/wizard/account_move_send.py:346 |
| `attachments_not_supported` | `_compute_attachments_not_supported` | Không | display_attachments_widget, mail_attachments_widget | account/wizard/account_move_send.py:351 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send & Print | `action_send_and_print` | object | - | - | - | account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_invoice_extra_attachments`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:218 | Không | - | - | - | - | - | - | - |
| 2 | account_edi | Chuẩn Odoo | wizard/account_move_send.py:15 | Có | 0/2 | - | - | - | - | - | gọi _get_mail_attachment_from_doc |
| 3 | l10n_vn_xb_edi | Tùy chỉnh Xboss | wizard/account_move_send.py:12 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_get_placeholder_mail_attachments_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:181 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | wizard/account_move_send.py:28 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_hook_invoice_document_before_pdf_report_render`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:400 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | wizard/account_move_send.py:55 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_link_invoice_documents`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:457 | Không | - | - | tạo ir.attachment | - | 2 | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | wizard/account_move_send.py:115 | Có | 0/0 | - | tạo ir.attachment | - | 1 | - | ghi đè chuẩn |

### `_call_web_service_after_invoice_pdf_render`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:644 | Không | - | - | - | - | - | - | - |

### `_call_web_service_before_invoice_pdf_render`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:638 | Không | - | - | - | - | - | - | - |

### `_can_commit`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:631 | Không | - | - | - | - | - | - | - |

### `_check_move_constrains`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:650 | Không | - | - | - | - | - | - | gọi _get_move_constraints |

### `_compute_attachments_not_supported`
Decorator: `api.depends('display_attachments_widget', 'mail_attachments_widget')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:351 | Không | - | attachments_not_supported | - | - | - | - | - |

### `_compute_checkbox_download`
Decorator: `api.depends('enable_download')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:276 | Không | - | checkbox_download | - | - | - | - | - |

### `_compute_checkbox_send_mail`
Decorator: `api.depends('enable_send_mail')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:286 | Không | - | checkbox_send_mail | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:259 | Không | - | company_id | - | - | - | You can only send from the same company. | - |

### `_compute_display_attachments_widget`
Decorator: `api.depends('checkbox_send_mail')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:346 | Không | - | display_attachments_widget | - | - | - | - | - |

### `_compute_enable_download`
Decorator: `api.depends('move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:271 | Không | - | enable_download | - | - | - | - | - |

### `_compute_enable_send_mail`
Decorator: `api.depends('move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:281 | Không | - | enable_send_mail | - | - | - | - | - |

### `_compute_mail_attachments_widget`
Decorator: `api.depends('mail_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:334 | Không | - | mail_attachments_widget | - | - | - | - | - |

### `_compute_mail_lang`
Decorator: `api.depends('mail_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:309 | Không | - | mail_lang | - | - | - | - | gọi _get_default_mail_lang |

### `_compute_mail_partner_ids`
Decorator: `api.depends('mail_template_id', 'mail_lang')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:317 | Không | - | mail_partner_ids | - | - | - | - | - |

### `_compute_mail_subject_body`
Decorator: `api.depends('mail_template_id', 'mail_lang')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:325 | Không | - | mail_body, mail_subject | - | - | - | - | gọi _get_default_mail_body,_get_default_mail_subject |

### `_compute_mode`
Decorator: `api.depends('move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:266 | Không | - | mode | - | - | - | - | - |

### `_compute_send_mail_extra_fields`
Decorator: `api.depends('checkbox_send_mail')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:291 | Không | - | display_mail_composer, send_mail_readonly, send_mail_warning_message | - | - | - | - | - |

### `_download`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:733 | Không | - | - | - | - | - | - | mở ir.actions.act_url,ir.actions.act_url |

### `_format_error_html`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:370 | Không | - | - | - | - | - | - | - |

### `_format_error_text`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:356 | Không | - | - | - | - | - | - | - |

### `_generate_dynamic_reports`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:566 | Không | - | - | tạo ir.attachment | - | - | - | - |

### `_generate_invoice_documents`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:665 | Không | - | - | - | - | - | - | gọi _call_web_service_after_invoice_pdf_render,_call_web_service_before_invoice_pdf_render,_hook_if_errors,_hook_invoice_document_after_pdf_report_render,_hook_invoice_document_before_pdf_report_rende |

### `_generate_invoice_fallback_documents`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:721 | Không | - | - | tạo ir.attachment | - | - | - | gọi _hook_invoice_document_after_pdf_report_render,_need_invoice_document,_prepare_invoice_proforma_pdf_report |

### `_get_default_mail_attachments_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:144 | Không | - | - | - | - | - | - | gọi _get_invoice_extra_attachments_data,_get_mail_template_attachments_data,_get_placeholder_mail_attachments_data,_get_placeholder_mail_template_dynamic_attachments_data |

### `_get_default_mail_body`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:111 | Không | - | - | - | - | - | - | gọi _get_mail_default_field_value_from_template |

### `_get_default_mail_lang`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:108 | Không | - | - | - | - | - | - | - |

### `_get_default_mail_partner_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:128 | Không | - | - | - | - | 1 | - | gọi _get_mail_default_field_value_from_template |

### `_get_default_mail_subject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:120 | Không | - | - | - | - | - | - | gọi _get_mail_default_field_value_from_template |

### `_get_invoice_edi_format`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:250 | Không | - | - | - | - | - | - | - |

### `_get_invoice_extra_attachments_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:222 | Không | - | - | - | - | - | - | gọi _get_invoice_extra_attachments |

### `_get_mail_attachment_from_doc`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | wizard/account_move_send.py:8 | Không | - | - | - | - | 1 | - | - |

### `_get_mail_default_field_value_from_template`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:101 | Không | - | - | - | - | - | - | - |

### `_get_mail_layout`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:531 | Không | - | - | - | - | - | - | - |

### `_get_mail_move_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:168 | Không | - | - | - | - | - | - | gọi _get_default_mail_attachments_widget,_get_default_mail_body,_get_default_mail_lang,_get_default_mail_partner_ids,_get_default_mail_subject |

### `_get_mail_params`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:535 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _get_invoice_extra_attachments_data |

### `_get_mail_template_attachments_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:235 | Không | - | - | - | - | - | - | - |

### `_get_move_constraints`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:656 | Không | - | - | - | - | - | - | - |

### `_get_placeholder_mail_template_dynamic_attachments_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:203 | Không | - | - | - | - | - | - | ref account.account_invoices |

### `_get_wizard_vals_restrict_to`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:161 | Không | - | - | - | - | - | - | - |

### `_get_wizard_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:150 | Không | - | - | - | - | - | - | - |

### `_hook_if_errors`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:472 | Không | - | - | - | - | - | - | message_post; gọi _format_error_html,_format_error_text |

### `_hook_if_success`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:488 | Không | - | - | - | - | - | - | gọi _send_mails |

### `_hook_invoice_document_after_pdf_report_render`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:448 | Không | - | - | - | - | - | - | - |

### `_need_invoice_document`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:392 | Không | - | - | - | - | - | - | - |

### `_prepare_invoice_pdf_report`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:409 | Không | - | - | - | - | - | - | - |

### `_prepare_invoice_proforma_pdf_report`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:432 | Không | - | - | - | - | - | - | - |

### `_process_send_and_print`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:750 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close; gọi _download,_generate_invoice_documents,_generate_invoice_fallback_documents,_get_invoice_extra_attachments,_get_mail_move_values,_hook_if_errors |

### `_send_mail`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:499 | Không | - | res_id, res_model | - | 1 | - | - | message_post; gọi _get_mail_layout |

### `_send_mails`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:602 | Không | - | - | - | - | - | - | ref mail.mt_comment; gọi _generate_dynamic_reports,_get_mail_default_field_value_from_template,_get_mail_params,_send_mail |

### `action_open_partners_without_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:387 | Không | - | - | - | - | - | - | - |

### `action_send_and_print`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:803 | Không | - | - | - | - | 1 | Please select a mail template to send multiple invoices. | ref account.ir_cron_account_move_send; mở ir.actions.client; gọi _get_wizard_values,_process_send_and_print |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | wizard/account_move_send.py:88 | Có | 0/2 | - | - | - | - | You can't Send & Print invoice(s) in draft state. | - |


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
| account_move_send_rule_group_invoice | Readonly Invoice Send and Print | [(1, '=', 1)] | ['account.group_account_invoice'] | - | account |
| account_invoice_send_rule_see_personal | Personal Invoice Send and Print | [('move_ids.move_type', 'in', ('out_invoice', 'out_refund')), '\|', ('move_ids.invoice_user_id', '=', user.id), ('move_ids.invoice_user_id', '=', False)] | ['sales_team.group_sale_salesman'] | - | sale |
| account_invoice_send_rule_see_all | All Invoice Send and Print | [('move_ids.move_type', 'in', ('out_invoice', 'out_refund'))] | ['sales_team.group_sale_salesman_all_leads'] | - | sale |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_invoice` | RWCD | account |
| `sales_team.group_sale_salesman` | RWC- | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_salesman_all_leads` | User: All Documents | group_sale_salesman |
| `account.group_account_invoice` | Billing | base.group_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | l10n_vn_xb_edi/wizard/account_move_send.py:115 _link_invoice_documents | Chạy quyền hệ thống (1 chỗ) |
| overrides_core | Thông tin | l10n_vn_xb_edi/wizard/account_move_send.py:28 _get_placeholder_mail_attachments_data | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/wizard/account_move_send.py:12 _get_invoice_extra_attachments | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/wizard/account_move_send.py:55 _hook_invoice_document_before_pdf_report_render | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/wizard/account_move_send.py:115 _link_invoice_documents | Ghi đè hàm chuẩn Odoo |
