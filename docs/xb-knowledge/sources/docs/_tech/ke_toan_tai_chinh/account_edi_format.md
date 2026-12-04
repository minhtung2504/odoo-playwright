# Hồ sơ kỹ thuật: `account.edi.format`

Mô tả: EDI format  
Loại: model  
Thuộc tính: _description=EDI format

## Số liệu

- Trường: 2 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 67 (ghi đè hàm chuẩn 4, ghi đè không gọi super 15)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 16, 'Trung bình': 22, 'Thấp': 0, 'Thông tin': 6}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account_edi | Chuẩn Odoo | define | models/account_edi_format.py:21 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_edi_format.py:13 |
| hotfix_l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |
| hotfix_l10n_vn_xb_edi2 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |
| hotfix_l10n_vn_xb_edi3 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:71 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_edi_format.py:18 |
| hotfix_l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice2 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |
| hotfix_l10n_vn_xb_accounting_sinvoice4 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice5 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:12 |
| hotfix_l10n_vn_xb_accounting_sinvoice_12 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_13 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_14 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_15 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_9 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |
| hotfix_sinvoice_4 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice_5 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice_6 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice_adjust_info | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice_exchange_user | Tùy chỉnh Xboss | extend | models/account_edi_format.py:6 |
| hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | extend | models/account_edi_format.py:8 |
| hotfix_l10n_vn_xb_accounting_sinvoice3 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |
| hotfix_l10n_vn_xb_accounting_sinvoice6 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:4 |
| hotfix_sinvoice_3 | Tùy chỉnh Xboss | extend | models/account_edi_format.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | - | - | - | - | - | account_edi:25 | - |
| - | `code` | Char | Chuẩn Odoo | True | - | - | - | - | account_edi:26 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_code` | unique (code) | This code already exists | account_edi/models/account_edi_format.py:21 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_l10n_vn_sinvoice_generate_invoice_json`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:202 | Không | - | additionalReferenceDate, additionalReferenceDesc, adjustmentInvoiceType, adjustmentType, buyerIdNo, buyerIdType, invoiceNote, isDiscountAmtPos, isTotalAmountPos, isTotalAmtWithoutTaxPos, isTotalTaxAmo | - | - | - | - | gọi _get_l10n_vn_account_einvoice_serial_name,_get_l10n_vn_account_einvoice_type_name,_get_l10n_vn_edi_date,_get_l10n_vn_edi_discount_amount,_get_l10n_vn_edi_display_address,_get_l10n_vn_edi_template_ |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:11 | Không | - | additionalReferenceDate, additionalReferenceDesc, adjustmentInvoiceType, adjustmentType, isDiscountAmtPos, isTotalAmountPos, isTotalAmtWithoutTaxPos, isTotalTaxAmountPos, originalInvoiceId, originalIn | - | - | - | - | **ghi đè không super**; gọi _get_l10n_vn_account_einvoice_serial_name,_get_l10n_vn_account_einvoice_type_name,_get_l10n_vn_customer_einvoice_address,_get_l10n_vn_edi_date,_get_l10n_vn_edi_discount_amo |
| 3 | hotfix_l10n_vn_xb_accounting_sinvoice_14 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | additionalReferenceDate, additionalReferenceDesc, adjustmentInvoiceType, adjustmentType, buyerIdNo, buyerIdType, invoiceNote, isDiscountAmtPos, isTotalAmountPos, isTotalAmtWithoutTaxPos, isTotalTaxAmo | - | - | - | - | **ghi đè không super**; gọi _get_l10n_vn_account_einvoice_serial_name,_get_l10n_vn_account_einvoice_type_name,_get_l10n_vn_edi_date,_get_l10n_vn_edi_discount_amount,_get_l10n_vn_edi_display_address,_g |
| 4 | hotfix_l10n_vn_xb_accounting_sinvoice_15 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | additionalReferenceDate, additionalReferenceDesc, adjustmentInvoiceType, adjustmentType, buyerIdNo, buyerIdType, invoiceNote, isDiscountAmtPos, isTotalAmountPos, isTotalAmtWithoutTaxPos, isTotalTaxAmo | - | - | - | - | **ghi đè không super**; gọi _get_l10n_vn_account_einvoice_serial_name,_get_l10n_vn_account_einvoice_type_name,_get_l10n_vn_edi_date,_get_l10n_vn_edi_discount_amount,_get_l10n_vn_edi_display_address,_g |
| 5 | hotfix_sinvoice_4 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/2 | - | - | - | - | - | gọi _get_l10n_vn_customer_einvoice_address |
| 6 | hotfix_sinvoice_6 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/2 | - | - | - | - | - | gọi _get_l10n_vn_customer_einvoice_address |
| 7 | hotfix_sinvoice_adjust_info | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/2 | adjustmentInvoiceType | - | - | - | - | - |
| 8 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_edi_format.py:11 | Có | 0/2 | invoiceNote, originalInvoiceId, originalInvoiceIssueDate, originalInvoiceType, originalTemplateCode | - | - | - | - | gọi _get_l10n_vn_edi_date |

### `_l10n_vn_prepare_einvoice_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:269 | Không | - | itemCode, itemName, itemTotalAmountWithVat, itemTotalAmountWithoutVat, quantity, selection, unitName, unitPrice, vatAmount, vatPercentage | - | - | - | Adjustment Line %s is not a reversal of any original invoice line; It seems that your product name/description in invoice lines was too long for E-Invoice. You should shorten your product name/descrip | gọi _get_l10n_vn_product_description_limit,_l10n_vn_float_round,_l10n_vn_prepare_einvoice_line_name,_l10n_vn_prepare_einvoice_line_uom_name |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:761 | Có | 0/3 | itemNote, vatAmount | - | - | - | - | - |
| 3 | hotfix_l10n_vn_xb_accounting_sinvoice4 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/2 | itemNote | - | - | - | - | - |
| 4 | hotfix_l10n_vn_xb_accounting_sinvoice5 | Tùy chỉnh Xboss | models/account_edi_format.py:15 | Không | - | itemCode, itemName, itemTotalAmountWithVat, itemTotalAmountWithoutVat, quantity, selection, unitName, unitPrice, vatAmount, vatPercentage | - | - | - | Adjustment Line %s is not a reversal of any original invoice line; It seems that your product name/description in invoice lines was too long for E-Invoice. You should shorten your product name/descrip | **ghi đè không super**; ref f'account.{self.env.company.id}_tax_group_exemption'; gọi _get_l10n_vn_product_description_limit,_l10n_vn_float_round,_l10n_vn_prepare_einvoice_line_name,_l10n_vn_prepare_e |
| 5 | hotfix_l10n_vn_xb_accounting_sinvoice6 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/2 | itemNote | - | - | - | - | - |

### `_l10n_vn_sinvoice_prepare_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:127 | Không | - | discount, isIncreaseItem, itemCode, itemDiscount, itemName, itemNote, itemTotalAmountAfterDiscount, itemTotalAmountWithTax, itemTotalAmountWithoutTax, quantity, selection, taxAmount, taxPercentage, un | - | - | - | - | gọi _l10n_vn_float_round |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice2 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | discount, isIncreaseItem, itemCode, itemDiscount, itemName, itemTotalAmountAfterDiscount, itemTotalAmountWithTax, itemTotalAmountWithoutTax, quantity, selection, taxAmount, taxPercentage, unitName, un | - | - | - | - | **ghi đè không super**; gọi _l10n_vn_float_round |
| 3 | hotfix_l10n_vn_xb_accounting_sinvoice4 | Tùy chỉnh Xboss | models/account_edi_format.py:15 | Có | 0/2 | itemNote | - | - | - | - | - |
| 4 | hotfix_l10n_vn_xb_accounting_sinvoice_9 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/4 | - | - | - | - | - | - |
| 5 | hotfix_l10n_vn_xb_accounting_sinvoice3 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | discount, isIncreaseItem, itemCode, itemDiscount, itemName, itemTotalAmountAfterDiscount, itemTotalAmountWithTax, itemTotalAmountWithoutTax, quantity, selection, taxAmount, taxPercentage, unitName, un | - | - | - | - | **ghi đè không super**; gọi _l10n_vn_float_round |

### `_check_move_configuration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:112 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:571 | Có | 0/13 | - | - | - | - | - | ghi đè chuẩn; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_find_earliest_unissued_customer_invoice |
| 3 | hotfix_l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:39 | Có | 0/15 | - | - | - | - | - | ghi đè chuẩn; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_find_earliest_unissued_customer_invoice |
| 4 | hotfix_l10n_vn_xb_edi2 | Tùy chỉnh Xboss | models/account_edi_format.py:39 | Có | 0/15 | - | - | - | - | - | ghi đè chuẩn; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_find_earliest_unissued_customer_invoice |

### `_get_l10n_vn_sinvoice_buyer_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:382 | Không | - | - | - | - | - | - | gọi _get_l10n_vn_customer_einvoice_address,_get_l10n_vn_edi_display_address,_l10n_vn_phone_format |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_12 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/4 | - | - | - | - | - | - |
| 3 | hotfix_l10n_vn_xb_accounting_sinvoice_13 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 0/4 | - | - | - | - | - | - |
| 4 | hotfix_sinvoice_5 | Tùy chỉnh Xboss | models/account_edi_format.py:10 | Có | 0/2 | buyerEmail | - | - | - | - | - |

### `_l10n_vn_check_general_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:456 | Không | - | - | - | - | - | - | ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_get_custom_context |
| 2 | hotfix_l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_get_custom_context |
| 3 | hotfix_l10n_vn_xb_edi2 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_get_custom_context |
| 4 | hotfix_l10n_vn_xb_edi3 | Tùy chỉnh Xboss | models/account_edi_format.py:74 | Không | - | - | - | - | - | - | **ghi đè không super**; ref base.vn; gọi _get_l10n_vn_customer_einvoice_address,_l10n_vn_get_custom_context |

### `_l10n_vn_prepare_invoice_tax_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:76 | Không | - | - | - | - | - | Multiple taxes on a single invoice line is not supported by einvoice provider %s | ref base.lang_vi_VN,base.lang_vi_VN; gọi _l10n_vn_float_round |
| 2 | hotfix_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:9 | Không | - | - | - | - | - | Multiple taxes on a single invoice line is not supported by einvoice provider %s | **ghi đè không super**; ref base.lang_vi_VN,base.lang_vi_VN; gọi _l10n_vn_float_round |
| 3 | hotfix_sinvoice_3 | Tùy chỉnh Xboss | models/account_edi_format.py:9 | Không | - | - | - | - | - | Multiple taxes on a single invoice line is not supported by einvoice provider %s | **ghi đè không super**; ref base.lang_vi_VN,base.lang_vi_VN; gọi _l10n_vn_float_round |

### `_check_condition_issue_einvoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:542 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:755 | Có | 0/2 | - | - | - | - | - | - |

### `_get_10n_vn_sinvoice_exchange_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:66 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_sinvoice_exchange_user | Tùy chỉnh Xboss | models/account_edi_format.py:10 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_l10n_vn_product_description_limit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:530 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:666 | Có | 1/0 | - | - | - | - | - | - |

### `_get_l10n_vn_sinvoice_converted_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:567 | Không | - | update_vals | - | - | - | - | gọi _get_10n_vn_sinvoice_exchange_user,_get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_check_download_invoice_after_issued,_l10n_vn_connec |
| 2 | hotfix_sinvoice_exchange_user | Tùy chỉnh Xboss | models/account_edi_format.py:15 | Không | - | update_vals | - | - | - | - | **ghi đè không super**; gọi _get_10n_vn_sinvoice_exchange_user,_get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_check_download_invoice_afte |

### `_get_move_applicability`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:71 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:551 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_condition_issue_einvoice |

### `_is_compatible_with_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:92 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:565 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_l10n_vn_get_custom_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:487 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:76 | Có | 1/0 | - | - | - | - | - | - |

### `_l10n_vn_sinvoice_cancel_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:486 | Không | - | l10n_vn_edi_converted_file, l10n_vn_edi_converted_filename | - | - | - | - | gọi _get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_connect_to_server |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_edi_format.py:40 | Không | - | l10n_vn_edi_converted_file, l10n_vn_edi_converted_filename | - | - | - | - | **ghi đè không super**; gọi _get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_connect_to_server |

### `_l10n_vn_sinvoice_post_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:427 | Không | - | einvoice_issue_user_id, sinvoice_adjustment_type, sinvoice_state | tạo ir.attachment | - | - | - | gọi _get_l10n_vn_sinvoice_access_token,_l10n_vn_connect_to_server,_l10n_vn_sinvoice_generate_invoice_json,_l10n_vn_sinvoice_prepare_update_vals_after_issuing,_l10n_vn_sinvoice_validate_data_after_issu |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Có | 1/0 | - | - | - | - | - | - |

### `_l10n_vn_sinvoice_prepare_sinvoice_payments_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:21 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_sinvoice_5 | Tùy chỉnh Xboss | models/account_edi_format.py:7 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_l10n_vn_sinvoice_sync_tax_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:780 | Không | - | sinvoice_tax_status, sinvoice_tax_status_date, sinvoice_tax_status_description | - | - | - | - | gọi _get_l10n_vn_sinvoice_access_token,_l10n_vn_connect_to_server |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | models/account_edi_format.py:8 | Có | 0/4 | - | - | - | - | - | - |

### `_needs_web_services`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:84 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:539 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_format_error_message`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:139 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_account_einvoice_serial_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:195 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_account_einvoice_type_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:215 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_converted_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:401 | Không | - | - | - | - | - | - | message_post |

### `_get_l10n_vn_customer_einvoice_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:183 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_edi_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:236 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_edi_discount_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:239 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_edi_display_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:142 | Không | - | - | - | - | - | The model %s has no field name for displaying address on E-Invoice | - |

### `_get_l10n_vn_edi_template_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:205 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_issuing_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:225 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_representation_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:395 | Không | - | - | - | - | - | - | message_post |

### `_get_l10n_vn_sinvoice_access_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:99 | Không | - | access_token, refresh_token, token_validity | - | - | 1 | - | gọi _l10n_vn_connect_to_server |

### `_get_l10n_vn_sinvoice_representation_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:611 | Không | - | l10n_vn_edi_official_representation, l10n_vn_edi_official_representation_filename, l10n_vn_edi_representation_pdf, l10n_vn_edi_representation_pdf_filename | - | - | - | - | gọi _get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_l10n_vn_check_download_invoice_after_issued,_l10n_vn_connect_to_server |

### `_get_l10n_vn_sinvoice_sinvoice_taxpercentage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:81 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_sinvoice_strIssueDate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:70 | Không | - | - | - | - | - | - | - |

### `_is_enabled_by_default_on_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:103 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_cancel_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:513 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_check_download_invoice_after_issued`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:384 | Không | - | - | - | - | - | The E-invoice corresponding to the invoice %s could not be downloaded because it has not been issued.; Could not download E-invoice as the invoice %s is not a customer invoice; The invoice %s has no l | - |

### `_l10n_vn_connect_to_server`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:425 | Không | - | - | - | - | - | - | gọi _l10n_vn_handel_error |

### `_l10n_vn_find_earliest_unissued_customer_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:252 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_float_round`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:229 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_handel_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:419 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_is_einvoice_deduction_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:16 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_is_einvoice_need_english`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:186 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_notify_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:413 | Không | - | - | - | - | - | - | message_post |

### `_l10n_vn_phone_format`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:247 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_post_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:494 | Không | - | - | - | - | - | - | ref l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file,base.lang_en,base.lang_vi_VN,l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file; gọi _l10n_vn_get_custom_context,_l10n_vn_is_einvoice_need_en |

### `_l10n_vn_prepare_einvoice_line_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:40 | Không | - | - | - | - | - | - | ref base.lang_vi_VN,base.lang_en; gọi _l10n_vn_is_einvoice_deduction_line,_l10n_vn_is_einvoice_need_english,_l10n_vn_standardize_einvoice_item_name |

### `_l10n_vn_prepare_einvoice_line_uom_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:19 | Không | - | - | - | - | - | - | ref base.lang_vi_VN,base.lang_en; gọi _l10n_vn_is_einvoice_need_english |

### `_l10n_vn_prepare_einvoice_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:354 | Không | - | - | - | - | - | - | gọi _l10n_vn_prepare_einvoice_line_data |

### `_l10n_vn_prepare_einvoice_seller_legal_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:132 | Không | - | - | - | - | - | - | ref base.lang_vi_VN,base.lang_en; gọi _l10n_vn_is_einvoice_need_english |

### `_l10n_vn_prepare_update_vals_after_issuing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:370 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_sinvoice_handel_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:423 | Không | - | - | - | - | - | - | gọi _l10n_vn_notify_error |

### `_l10n_vn_sinvoice_parse_respone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:90 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_sinvoice_prepare_sinvoice_seller_bank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:52 | Không | - | - | - | - | - | Max length bank name or bank account are greater than allowed values (settings/accounting/sinvoice) | - |

### `_l10n_vn_sinvoice_prepare_sinvoice_tax_breakdowns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:24 | Không | - | - | - | - | 2 | - | gọi _l10n_vn_float_round,_l10n_vn_prepare_invoice_tax_data |

### `_l10n_vn_sinvoice_prepare_update_vals_after_issuing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:398 | Không | - | einvoice_transactionid, legal_number, sinvoice_reservation_code | - | - | - | - | gọi _l10n_vn_prepare_update_vals_after_issuing |

### `_l10n_vn_sinvoice_set_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:671 | Không | - | sinvoice_state | - | - | - | - | message_post; gọi _get_l10n_vn_edi_template_name,_get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_connect_to_server |

### `_l10n_vn_sinvoice_set_unpaid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:727 | Không | - | sinvoice_state | - | - | - | - | message_post; gọi _get_l10n_vn_sinvoice_access_token,_get_l10n_vn_sinvoice_strIssueDate,_l10n_vn_connect_to_server |

### `_l10n_vn_sinvoice_sync_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:541 | Không | - | - | - | - | - | - | gọi _get_l10n_vn_sinvoice_access_token,_l10n_vn_connect_to_server,_l10n_vn_sinvoice_prepare_update_vals_after_issuing,_l10n_vn_sinvoice_update_status |

### `_l10n_vn_sinvoice_update_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:521 | Không | - | - | - | - | - | - | gọi _l10n_vn_sinvoice_set_paid,_l10n_vn_sinvoice_set_unpaid |

### `_l10n_vn_sinvoice_validate_data_after_issuing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_edi_format.py:417 | Không | - | - | - | - | - | - | gọi _l10n_vn_sinvoice_sync_invoices,_l10n_vn_sinvoice_update_status |

### `_l10n_vn_standardize_einvoice_item_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:33 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_sync_einvoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:407 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_xml_invoice_content`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_edi_format.py:527 | Không | - | - | - | - | - | - | - |

### `_prepare_invoice_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:125 | Không | - | - | - | - | - | - | - |

### `_register_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:59 | Có | 1/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_edi_format.py:37 | Có | 0/4 | - | tạo ? | - | - | - | ref account_edi.ir_cron_edi_network |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| hotfix_l10n_vn_xb_edi3 | models/account_edi_format.py:68 | `l10n_vn_xb_edi_AccountEdiFormat` | `_check_move_configuration` | `_check_move_configuration` | account.edi.format |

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
| override_without_super | Cao | hotfix_sinvoice/models/account_edi_format.py:9 _l10n_vn_prepare_invoice_tax_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_3/models/account_edi_format.py:9 _l10n_vn_prepare_invoice_tax_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice5/models/account_edi_format.py:15 _l10n_vn_prepare_einvoice_line_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi/models/account_edi_format.py:8 _l10n_vn_check_general_info | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi2/models/account_edi_format.py:8 _l10n_vn_check_general_info | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi3/models/account_edi_format.py:74 _l10n_vn_check_general_info | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_5/models/account_edi_format.py:7 _l10n_vn_sinvoice_prepare_sinvoice_payments_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_exchange_user/models/account_edi_format.py:10 _get_10n_vn_sinvoice_exchange_user | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice2/models/account_edi_format.py:8 _l10n_vn_sinvoice_prepare_line_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice3/models/account_edi_format.py:8 _l10n_vn_sinvoice_prepare_line_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice/models/account_edi_format.py:11 _l10n_vn_sinvoice_generate_invoice_json | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice_14/models/account_edi_format.py:8 _l10n_vn_sinvoice_generate_invoice_json | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice_15/models/account_edi_format.py:8 _l10n_vn_sinvoice_generate_invoice_json | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/models/account_edi_format.py:40 _l10n_vn_sinvoice_cancel_invoice | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_exchange_user/models/account_edi_format.py:15 _get_l10n_vn_sinvoice_converted_files | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | hotfix_l10n_vn_xb_edi3/models/account_edi_format.py:68 | Gán thay hàm l10n_vn_xb_edi_AccountEdiFormat._check_move_configuration = _check_move_configuration: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:571 _check_move_configuration | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | hotfix_l10n_vn_xb_edi/models/account_edi_format.py:39 _check_move_configuration | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | hotfix_l10n_vn_xb_edi2/models/account_edi_format.py:39 _check_move_configuration | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:19 _l10n_vn_prepare_einvoice_line_uom_name | Tham chiếu cứng: base.lang_vi_VN, base.lang_en |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:40 _l10n_vn_prepare_einvoice_line_name | Tham chiếu cứng: base.lang_vi_VN, base.lang_en |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:76 _l10n_vn_prepare_invoice_tax_data | Tham chiếu cứng: base.lang_vi_VN, base.lang_vi_VN |
| env_ref | Trung bình | hotfix_sinvoice/models/account_edi_format.py:9 _l10n_vn_prepare_invoice_tax_data | Tham chiếu cứng: base.lang_vi_VN, base.lang_vi_VN |
| env_ref | Trung bình | hotfix_sinvoice_3/models/account_edi_format.py:9 _l10n_vn_prepare_invoice_tax_data | Tham chiếu cứng: base.lang_vi_VN, base.lang_vi_VN |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:132 _l10n_vn_prepare_einvoice_seller_legal_name | Tham chiếu cứng: base.lang_vi_VN, base.lang_en |
| env_ref | Trung bình | hotfix_l10n_vn_xb_accounting_sinvoice5/models/account_edi_format.py:15 _l10n_vn_prepare_einvoice_line_data | Tham chiếu cứng: f'account.{self.env.company.id}_tax_group_exemption' |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:456 _l10n_vn_check_general_info | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | hotfix_l10n_vn_xb_edi/models/account_edi_format.py:8 _l10n_vn_check_general_info | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | hotfix_l10n_vn_xb_edi2/models/account_edi_format.py:8 _l10n_vn_check_general_info | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | hotfix_l10n_vn_xb_edi3/models/account_edi_format.py:74 _l10n_vn_check_general_info | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_edi_format.py:494 _l10n_vn_post_invoice | Tham chiếu cứng: l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file, base.lang_en, base.lang_vi_VN, l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file |
| sudo | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_edi_format.py:24 _l10n_vn_sinvoice_prepare_sinvoice_tax_breakdowns | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_edi_format.py:99 _get_l10n_vn_sinvoice_access_token | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _l10n_vn_prepare_einvoice_line_data | 5 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_edi, l10n_vn_xb_accounting_sinvoice, hotfix_l10n_vn_xb_accounting_sinvoice4, hotfix_l10n_vn_xb_accounting_sinvoice5, hotfix_l10n_vn_xb_accounting_sin |
| stacked_overrides | Trung bình | _l10n_vn_check_general_info | 4 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_edi, hotfix_l10n_vn_xb_edi, hotfix_l10n_vn_xb_edi2, hotfix_l10n_vn_xb_edi3); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _l10n_vn_sinvoice_prepare_line_data | 5 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_accounting_sinvoice, hotfix_l10n_vn_xb_accounting_sinvoice2, hotfix_l10n_vn_xb_accounting_sinvoice4, hotfix_l10n_vn_xb_accounting_sinvoice_9, hotfix_ |
| stacked_overrides | Trung bình | _l10n_vn_sinvoice_generate_invoice_json | 8 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_accounting_sinvoice, hotfix_l10n_vn_xb_accounting_sinvoice, hotfix_l10n_vn_xb_accounting_sinvoice_14, hotfix_l10n_vn_xb_accounting_sinvoice_15, hotfi |
| stacked_overrides | Trung bình | _get_l10n_vn_sinvoice_buyer_info | 4 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_accounting_sinvoice, hotfix_l10n_vn_xb_accounting_sinvoice_12, hotfix_l10n_vn_xb_accounting_sinvoice_13, hotfix_sinvoice_5); chỉ bản cuối và các tầng |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_edi_format.py:551 _get_move_applicability | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_edi_format.py:539 _needs_web_services | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_edi_format.py:565 _is_compatible_with_journal | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_edi_format.py:571 _check_move_configuration | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_l10n_vn_xb_edi/models/account_edi_format.py:39 _check_move_configuration | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_l10n_vn_xb_edi2/models/account_edi_format.py:39 _check_move_configuration | Ghi đè hàm chuẩn Odoo |
