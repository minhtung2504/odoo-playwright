# Hồ sơ kỹ thuật: `vendor.inbound.bill`

Mô tả: Vendor Inbound Bill  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`  
Thuộc tính: _description=Vendor Inbound Bill, _rec_name=legal_number, _order=invoice_date desc, id desc

## Số liệu

- Trường: 47 (Xboss 47, chuẩn bị sửa 0)
- Hàm: 48 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 8 (Xboss 8); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 5, 'Thấp': 23, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | define | models/vendor_inbound_bill.py:42 |
| l10n_vn_xb_sinvoice_sync | Tùy chỉnh Xboss | extend | models/vendor_inbound_bill.py:6 |
| xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | extend | models/vendor_inbound_bill.py:13 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.company | compute `_compute_company_id` (lưu) | res.company | l10n_vn_xb_einvoice_sync_base:48 | - |
| E-Invoice Service | `einvoice_service_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | einvoice.service | l10n_vn_xb_einvoice_sync_base:51 | - |
| Provider Invoice Reference | `provider_invoice_ref` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:55 | - |
| Serial Number | `serial_no` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:59 | - |
| Bill Number | `ref` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:60 | - |
| Bill Date | `invoice_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:61 | - |
| Bill Type | `invoice_nature` | Selection | Tùy chỉnh Xboss | - | True | - | - | `normal` = VAT Bill; `replacement` = Replacement; `adjustment` = Adjustment; `replaced` = Replaced; `adjusted` = Adjusted; `cancelled` = Cancelled | l10n_vn_xb_einvoice_sync_base:62 | - |
| Origin Invoice Number | `origin_ref` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:72 | - |
| Tax ID | `partner_vat` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:76 | - |
| Vendor | `partner_name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:77 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.currency | l10n_vn_xb_einvoice_sync_base:79 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:80 | - |
| Tax Amount | `amount_tax` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:82 | - |
| Discount | `amount_discount` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:83 | - |
| Total Amount | `amount_total` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:84 | - |
| Invoice Lines | `invoice_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vendor.inbound.bill.line | l10n_vn_xb_einvoice_sync_base:86 | - |
| Invoice PDF | `pdf_attachment_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | ir.attachment | l10n_vn_xb_einvoice_sync_base:88 | - |
| PDF Confirmed Missing | `pdf_confirmed_missing` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:91 | - |
| Warning | `warning` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning` | - | l10n_vn_xb_einvoice_sync_base:94 | - |
| Linked Bill | `move_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move | l10n_vn_xb_einvoice_sync_base:98 | - |
| Linked Expenses | `expense_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | hr.expense | l10n_vn_xb_einvoice_sync_base:100 | - |
| Payment Requests | `expense_sheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_expense_sheet_ids` | hr.expense.sheet | l10n_vn_xb_einvoice_sync_base:102 | - |
| Reconciliation Status | `reconcile_state` | Selection | Tùy chỉnh Xboss | - | True | not_checked | - | `not_checked` = Not Reconciled; `matched` = Matched; `diff` = Amount Differs; `not_found` = No Bill Found | l10n_vn_xb_einvoice_sync_base:104 | - |
| Difference | `amount_diff` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_einvoice_sync_base:112 | - |
| Vendor Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_partner_id` | res.partner | l10n_vn_xb_einvoice_sync_base:115 | - |
| Legal Number | `legal_number` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_legal_number` (lưu) | - | l10n_vn_xb_einvoice_sync_base:119 | - |
| Invoice XML File | `xml_file` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_sinvoice_sync:9 | - |
| Tax Authority Code | `tax_authority_code` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_sinvoice_sync:10 | - |
| Signed Date | `signed_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_sinvoice_sync:11 | - |
| Tax Authority Approved Date | `tax_authority_approved_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_sinvoice_sync:12 | - |
| Tax Review Result | `tax_review_state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `ok` = Valid; `warning` = Warning | l10n_vn_xb_sinvoice_sync:13 | - |
| Tax Review Detail | `tax_review_detail` | Json | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_sinvoice_sync:17 | - |
| Error Description | `error_description` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_sinvoice_sync:18 | - |
| OCR Request | `ocr_request_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | vendor.bill.ocr.request | xb_purchase_vendor_bill_ocr:18 | - |
| OCR Invoice PDF | `ocr_attachment_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | ir.attachment | xb_purchase_vendor_bill_ocr:19 | - |
| Purchase Order | `purchase_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_purchase_vendor_bill_ocr:23 | - |
| Receipts / Returns | `picking_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | stock.picking | xb_purchase_vendor_bill_ocr:26 | - |
| Receipt / Return Count | `picking_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_picking_count` | - | xb_purchase_vendor_bill_ocr:29 | - |
| Amount Mismatch | `is_amount_mismatch` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_warnings` | - | xb_purchase_vendor_bill_ocr:30 | - |
| Suspected Duplicate Bill | `is_duplicate_bill` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_duplicate_bill` | - | xb_purchase_vendor_bill_ocr:31 | - |
| Status | `ocr_status` | Selection | Tùy chỉnh Xboss | - | - | to_review | - | `to_review` = To Review; `approved` = Approved; `confirmed` = Confirmed; `rejected` = Rejected | xb_purchase_vendor_bill_ocr:33 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_purchase_vendor_bill_ocr:39 | - |
| Document Type | `document_type` | Char | Tùy chỉnh Xboss | - | - | Bill | - | - | xb_purchase_vendor_bill_ocr:40 | - |
| Has Unmatched Lines | `has_unmatched_lines` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_warnings` | - | xb_purchase_vendor_bill_ocr:42 | - |
| Unmatched Lines Count | `unmatched_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_warnings` | - | xb_purchase_vendor_bill_ocr:43 | - |
| Match Status | `match_status` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_warnings` (lưu) | `matched` = Matched; `unmatched` = Unmatched Lines; `amount_mismatch` = Amount Mismatch | xb_purchase_vendor_bill_ocr:44 | - |
| Amount Untaxed (Computed From Lines) | `amount_untaxed_computed` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_untaxed_computed` (lưu) | - | xb_purchase_vendor_bill_ocr:50 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `amount_untaxed_computed` | compute | ['invoice_line_ids.price_subtotal'] | xb_purchase_vendor_bill_ocr |
| `company_id` | field_default | lambda self: self.env.company | l10n_vn_xb_einvoice_sync_base |
| `company_id` | compute | ['einvoice_service_id', 'einvoice_service_id', 'purchase_id'] | xb_purchase_vendor_bill_ocr |
| `document_type` | field_default | Bill | xb_purchase_vendor_bill_ocr |
| `expense_sheet_ids` | compute | ['move_id.all_sheet_ids', 'expense_ids.sheet_id'] | l10n_vn_xb_einvoice_sync_base |
| `has_unmatched_lines` | compute | ['amount_untaxed', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.po_line_id', 'invoice_line_ids.is_selected', 'invoice_line_ids.is_section', 'invoice_line_ids.display_type', 'serial_no', 'ref', | xb_purchase_vendor_bill_ocr |
| `is_amount_mismatch` | compute | ['amount_untaxed', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.po_line_id', 'invoice_line_ids.is_selected', 'invoice_line_ids.is_section', 'invoice_line_ids.display_type', 'serial_no', 'ref', | xb_purchase_vendor_bill_ocr |
| `is_duplicate_bill` | compute | - | xb_purchase_vendor_bill_ocr |
| `legal_number` | compute | ['serial_no', 'ref'] | l10n_vn_xb_einvoice_sync_base |
| `match_status` | compute | ['amount_untaxed', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.po_line_id', 'invoice_line_ids.is_selected', 'invoice_line_ids.is_section', 'invoice_line_ids.display_type', 'serial_no', 'ref', | xb_purchase_vendor_bill_ocr |
| `ocr_status` | field_default | to_review | xb_purchase_vendor_bill_ocr |
| `partner_id` | compute | ['partner_vat', 'company_id'] | l10n_vn_xb_einvoice_sync_base |
| `picking_count` | compute | ['picking_ids'] | xb_purchase_vendor_bill_ocr |
| `reconcile_state` | field_default | not_checked | l10n_vn_xb_einvoice_sync_base |
| `sequence` | field_default | 1 | xb_purchase_vendor_bill_ocr |
| `unmatched_line_count` | compute | ['amount_untaxed', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.po_line_id', 'invoice_line_ids.is_selected', 'invoice_line_ids.is_section', 'invoice_line_ids.display_type', 'serial_no', 'ref', | xb_purchase_vendor_bill_ocr |
| `warning` | compute | ['partner_id', 'amount_untaxed', 'currency_id', 'invoice_line_ids.display_type', 'invoice_line_ids.name', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.tax_rate'] | l10n_vn_xb_einvoice_sync_base |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | einvoice_service_id, einvoice_service_id, purchase_id | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:148 |
| `warning` | `_compute_warning` | Không | partner_id, amount_untaxed, currency_id, invoice_line_ids.display_type, invoice_line_ids.name, invoice_line_ids.price_subtotal, invoice_line_ids.tax_rate | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:147 |
| `expense_sheet_ids` | `_compute_expense_sheet_ids` | Không | move_id.all_sheet_ids, expense_ids.sheet_id | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:139 |
| `partner_id` | `_compute_partner_id` | Không | partner_vat, company_id | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:165 |
| `legal_number` | `_compute_legal_number` | Có | serial_no, ref | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:134 |
| `picking_count` | `_compute_picking_count` | Không | picking_ids | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:154 |
| `is_amount_mismatch` | `_compute_ocr_warnings` | Không | amount_untaxed, invoice_line_ids.price_subtotal, invoice_line_ids.po_line_id, invoice_line_ids.is_selected, invoice_line_ids.is_section, invoice_line_ids.display_type, serial_no, ref, partner_id | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:377 |
| `is_duplicate_bill` | `_compute_is_duplicate_bill` | Không | - | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:158 |
| `has_unmatched_lines` | `_compute_ocr_warnings` | Không | amount_untaxed, invoice_line_ids.price_subtotal, invoice_line_ids.po_line_id, invoice_line_ids.is_selected, invoice_line_ids.is_section, invoice_line_ids.display_type, serial_no, ref, partner_id | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:377 |
| `unmatched_line_count` | `_compute_ocr_warnings` | Không | amount_untaxed, invoice_line_ids.price_subtotal, invoice_line_ids.po_line_id, invoice_line_ids.is_selected, invoice_line_ids.is_section, invoice_line_ids.display_type, serial_no, ref, partner_id | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:377 |
| `match_status` | `_compute_ocr_warnings` | Có | amount_untaxed, invoice_line_ids.price_subtotal, invoice_line_ids.po_line_id, invoice_line_ids.is_selected, invoice_line_ids.is_section, invoice_line_ids.display_type, serial_no, ref, partner_id | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:377 |
| `amount_untaxed_computed` | `_compute_amount_untaxed_computed` | Có | invoice_line_ids.price_subtotal | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:143 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `provider_invoice_ref_service_uniq` | unique(provider_invoice_ref, einvoice_service_id) | This e-invoice has already been stored for this service. | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:42 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Match PO | `action_auto_match_po_lines` | object | - | - | - | xb_purchase_vendor_bill_ocr |
| Receive | `action_create_receipt` | object | ocr_status not in ('approved', 'confirmed') | - | - | xb_purchase_vendor_bill_ocr |
| Create Bill | `action_create_vendor_bill` | object | move_id or ocr_status not in ('approved', 'confirmed') | - | - | xb_purchase_vendor_bill_ocr |
| Approve | `action_approve` | object | ocr_status != 'to_review' | - | - | xb_purchase_vendor_bill_ocr |
| Reject | `action_reject` | object | ocr_status not in ('to_review', 'approved') | - | Reject this bill? Its quantities will no longer be reserved on the PO. | xb_purchase_vendor_bill_ocr |
| Reset to Review | `action_reset_to_review` | object | ocr_status != 'rejected' | - | - | xb_purchase_vendor_bill_ocr |
| - | `action_view_pickings` | object | - | - | - | xb_purchase_vendor_bill_ocr |
| Auto Match Receipts (FIFO) | `action_auto_suggest_pickings` | object | - | - | - | xb_purchase_vendor_bill_ocr |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_attach_files_to_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:336 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_sinvoice_sync | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:20 | Có | 0/1 | - | - | - | - | - | message_post |
| 3 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:306 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('einvoice_service_id', 'purchase_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:129 | Không | - | company_id | - | - | - | - | - |
| 2 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:148 | Có | 0/1 | company_id | - | - | - | - | - |

### `_prepare_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:397 | Không | - | - | - | - | - | - | gọi _get_purchase_taxes |
| 2 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:789 | Có | 1/2 | product_id, purchase_line_id, tax_ids | - | - | - | - | gọi _get_billable_lines,_prepare_invoice_line_vals |

### `_upsert`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:182 | Không | - | invoice_line_ids | tạo ?; tạo ? | - | - | - | gọi _reconcile_with_bill,write |
| 2 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:92 | Có | 2/0 | - | - | - | - | - | gọi _reconcile_with_bill,write |

### `action_import`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:257 | Không | - | move_id | tạo account.move | - | - | %s cannot be imported yet; its invoice nature is not supported.; This e-invoice has already been imported as bill %s.; This e-invoice is already recorded in expense(s): %s.; No posted vendor bill %(nu | message_post; gọi _attach_files_to_move,_create_adjustment_move,_fetch_pdf,_find_origin_move,_prepare_move_values,_reconcile_with_bill |
| 2 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:776 | Có | 1/2 | ocr_status | - | - | 1 | You must approve this bill before creating a Vendor Bill.; Selected lines must be matched with PO lines before creating a Vendor Bill. | - |

### `_check_billable_nature`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:318 | Không | - | - | - | - | - | Invoice %(number)s is of type '%(nature)s': it changes an existing Vendor Bill and cannot be created from OCR. Create the debit / credit note from the original Vendor Bill instead. | - |

### `_check_confirmed_quantities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:332 | Không | - | - | - | - | - | Enter the confirmed quantity (in the PO unit) of these selected line(s), or uncheck them: - %s | gọi _get_billable_lines |

### `_check_purchase_order_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:109 | Không | - | - | - | - | - | The Purchase Order can only be changed while the bill is To Review.; Invoice (Serial: %s, Number: %s) already exists on this Purchase Order. | - |

### `_compute_amount_untaxed_computed`
Decorator: `api.depends('invoice_line_ids.price_subtotal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:143 | Không | - | amount_untaxed_computed | - | - | - | - | - |

### `_compute_expense_sheet_ids`
Decorator: `api.depends('move_id.all_sheet_ids', 'expense_ids.sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:139 | Không | - | expense_sheet_ids | - | - | - | - | - |

### `_compute_is_duplicate_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:158 | Không | - | is_duplicate_bill | - | - | - | - | - |

### `_compute_legal_number`
Decorator: `api.depends('serial_no', 'ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:134 | Không | - | legal_number | - | - | - | - | - |

### `_compute_ocr_warnings`
Decorator: `api.depends('amount_untaxed', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.po_line_id', 'invoice_line_ids.is_selected', 'invoice_line_ids.is_section', 'invoice_line_ids.display_type', 'serial_no', 'ref', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:377 | Không | - | has_unmatched_lines, is_amount_mismatch, match_status, unmatched_line_count | - | - | - | - | - |

### `_compute_partner_id`
Decorator: `api.depends('partner_vat', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:165 | Không | - | partner_id | - | - | - | - | - |

### `_compute_picking_count`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:154 | Không | - | picking_count | - | - | - | - | - |

### `_compute_warning`
Decorator: `api.depends('partner_id', 'amount_untaxed', 'currency_id', 'invoice_line_ids.display_type', 'invoice_line_ids.name', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.tax_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:147 | Không | - | warning | - | - | - | - | gọi _get_line_warning,_get_purchase_taxes |

### `_create_adjustment_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:361 | Không | - | invoice_line_ids, invoice_date, ref, serial_no | tạo account.debit.note; tạo account.move.reversal; tạo ? | - | - | - | gọi _prepare_line_values,write |

### `_fetch_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:240 | Không | - | pdf_attachment_id, pdf_confirmed_missing | tạo ir.attachment | - | - | - | - |

### `_find_origin_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:345 | Không | - | - | - | - | - | - | - |

### `_get_billable_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:312 | Không | - | - | - | - | - | - | - |

### `_get_currency_id`
Decorator: `api.model`, `tools.ormcache('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:221 | Không | - | - | - | - | - | - | - |

### `_get_invoice_pdfs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:301 | Không | - | - | - | - | - | - | - |

### `_get_line_warning`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:203 | Không | - | - | - | - | - | - | - |

### `_get_purchase_tax_ids_by_key`
Decorator: `api.model`, `tools.ormcache('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:321 | Không | - | - | - | - | - | - | - |

### `_get_purchase_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:313 | Không | - | - | - | - | - | - | gọi _get_purchase_tax_ids_by_key |

### `_get_unmatched_selected_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:274 | Không | - | - | - | - | - | - | - |

### `_prepare_invoice_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:281 | Không | - | - | - | - | - | - | - |

### `_prepare_move_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:384 | Không | - | - | tạo ? | - | - | - | gọi _prepare_line_values |

### `_reconcile_with_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:432 | Không | - | amount_diff, expense_ids, move_id, reconcile_state | - | - | - | - | gọi write |

### `_rematch_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:127 | Không | - | confirmed_qty, is_selected, match_score, po_line_id | - | - | - | - | - |

### `_reserves_po_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:366 | Không | - | - | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:341 | Không | - | ocr_status | - | - | - | Only bills under review can be approved.; Cannot approve bill %s! There are %d selected line(s) not matched with any PO line: - %s  Please select corresponding PO lines or uncheck (✓) to exclude them  | - |

### `action_auto_match_po_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:397 | Không | - | confirmed_qty, is_selected, match_score, po_line_id | - | - | - | - | gọi write |

### `action_auto_suggest_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:204 | Không | - | picking_ids | - | - | - | This invoice is not linked to any Purchase Order (PO).; No matched PO lines to reconcile with receipts. | mở ir.actions.client,ir.actions.client; gọi get_picking_domain,write |

### `action_create_combined_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:667 | Không | - | move_id, ocr_status | tạo account.move; tạo ?; tạo ? | - | 1 | Please select at least one bill to combine.; The following bill(s) already have a Vendor Bill created: %s; Cannot combine bills from different Purchase Orders (%s).; Selected bills must be linked to a | mở account.move; gọi _check_billable_nature |

### `action_create_receipt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:454 | Không | - | ocr_status, picking_ids, vendor_inbound_bill_ids | tạo stock.picking; tạo stock.move; tạo ? | - | - | This invoice is not linked to any Purchase Order (PO).; You must approve this bill before receiving goods or creating receipts.; This bill is already linked to receipt(s) %s. Validate or cancel them i | mở stock.picking; gọi _check_confirmed_quantities,_get_unmatched_selected_lines,write |

### `action_create_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:594 | Không | - | move_id, ocr_status | tạo account.move; tạo ? | - | 1 | You must approve this bill before creating a Vendor Bill.; A Vendor Bill has already been created for this invoice: %s; This invoice is not linked to any Purchase Order (PO).; Cannot create Vendor Bil | mở account.move; gọi _check_billable_nature,_check_confirmed_quantities,_get_invoice_pdfs,_get_unmatched_selected_lines,_prepare_invoice_line_vals |

### `action_load_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:228 | Không | - | - | - | - | - | - | gọi _fetch_pdf |

### `action_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:421 | Không | - | - | - | - | - | - | gọi _reconcile_with_bill |

### `action_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:357 | Không | - | ocr_status | - | - | - | Confirmed bills already have receipts or a Vendor Bill and cannot be rejected. | - |

### `action_reset_to_review`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:363 | Không | - | - | - | - | - | - | - |

### `action_set_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:186 | Không | - | picking_ids | - | - | - | Receipts %s do not belong to this vendor or are already linked to another bill. | gọi get_picking_domain,write |

### `action_view_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:196 | Không | - | - | - | - | - | - | - |

### `get_picking_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:170 | Không | - | - | - | - | - | - | - |

### `get_vendor_filter_options`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:174 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:57 | Có | 0/1 | - | - | 1 | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:136 | Có | 1/2 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_inbound_bill.py:66 | Có | 4/4 | - | - | - | - | Purchase users are only permitted to review and approve bills. Financial fields cannot be modified.; Purchase users cannot add or delete bill lines. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_vendor_inbound_bill | Inbound Bills | tree,form | - | - | xb_purchase_vendor_bill_ocr |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_vendor_inbound_bill | Inbound Bills | xb_purchase.menu_purchase_control | purchase.group_purchase_user | xb_purchase_vendor_bill_ocr |
| menu_vendor_inbound_bill_accounting | Inbound Bills | account.menu_finance_payables | account.group_account_user | xb_purchase_vendor_bill_ocr |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_combine_vendor_bills | Create Combined Vendor Bill | code | model_vendor_inbound_bill | xb_purchase_vendor_bill_ocr |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| vendor_inbound_bill_company_rule | Vendor Inbound Bill: multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | l10n_vn_xb_einvoice_sync_base |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_user` | RW-- | l10n_vn_xb_einvoice_sync_base |
| `account.group_account_manager` | RWCD | l10n_vn_xb_einvoice_sync_base |
| `purchase.group_purchase_user` | RW-- | xb_purchase_vendor_bill_ocr |
| `purchase.group_purchase_manager` | RW-- | xb_purchase_vendor_bill_ocr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:57 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:776 action_import | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:594 action_create_vendor_bill | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:667 action_create_combined_vendor_bill | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_purchase_vendor_bill_ocr/views/vendor_inbound_bill_views.xml view_vendor_inbound_bill_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_purchase_vendor_bill_ocr/views/vendor_inbound_bill_views.xml view_vendor_inbound_bill_form | Nút Reset to Review (action_reset_to_review) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:51 | Trường einvoice_service_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:55 | Trường provider_invoice_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:62 | Trường invoice_nature không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:72 | Trường origin_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:79 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:83 | Trường amount_discount không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:88 | Trường pdf_attachment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:91 | Trường pdf_confirmed_missing không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:94 | Trường warning không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:100 | Trường expense_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:102 | Trường expense_sheet_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:104 | Trường reconcile_state không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_einvoice_sync_base/models/vendor_inbound_bill.py:112 | Trường amount_diff không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:9 | Trường xml_file không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:10 | Trường tax_authority_code không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:11 | Trường signed_date không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:12 | Trường tax_authority_approved_date không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:13 | Trường tax_review_state không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:17 | Trường tax_review_detail không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_sinvoice_sync/models/vendor_inbound_bill.py:18 | Trường error_description không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:18 | Trường ocr_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:19 | Trường ocr_attachment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/vendor_inbound_bill.py:31 | Trường is_duplicate_bill không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub
