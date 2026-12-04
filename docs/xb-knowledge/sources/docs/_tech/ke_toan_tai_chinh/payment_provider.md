# Hồ sơ kỹ thuật: `payment.provider`

Mô tả: Payment Provider  
Loại: model  
Thuộc tính: _description=Payment Provider, _order=module_state, state desc, sequence, name, _check_company_auto=True

## Số liệu

- Trường: 45 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 42 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 4 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| payment | Chuẩn Odoo | define | models/payment_provider.py:14 |
| account_payment | Chuẩn Odoo | extend | models/payment_provider.py:6 |
| xb_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/payment_provider.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | payment:25 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | payment:26 | - |
| Code | `code` | Selection | Chuẩn Odoo | True | - | none | - | `none` = No Provider Set | payment:27 | - |
| State | `state` | Selection | Chuẩn Odoo | True | - | disabled | - | `disabled` = Disabled; `enabled` = Enabled; `test` = Test Mode | payment:34 | - |
| Published | `is_published` | Boolean | Chuẩn Odoo | - | - | - | - | - | payment:40 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company.id | - | res.company | payment:45 | - |
| - | `main_currency_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.currency_id` | - | payment:48 | - |
| Supported Payment Methods | `payment_method_ids` | Many2many | Chuẩn Odoo | - | - | - | - | payment.method | payment:52 | - |
| Allow Saving Payment Methods | `allow_tokenization` | Boolean | Chuẩn Odoo | - | - | - | - | - | payment:55 | - |
| Capture Amount Manually | `capture_manually` | Boolean | Chuẩn Odoo | - | - | - | - | - | payment:60 | - |
| Allow Express Checkout | `allow_express_checkout` | Boolean | Chuẩn Odoo | - | - | - | - | - | payment:65 | - |
| Redirect Form Template | `redirect_form_view_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.ui.view | payment:71 | - |
| Inline Form Template | `inline_form_view_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.ui.view | payment:77 | - |
| Token Inline Form Template | `token_inline_form_view_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.ui.view | payment:83 | - |
| Express Checkout Form Template | `express_checkout_form_view_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.ui.view | payment:90 | - |
| Countries | `available_country_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.country | payment:99 | - |
| Currencies | `available_currency_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_available_currency_ids` (lưu) | res.currency | payment:108 | - |
| Maximum Amount | `maximum_amount` | Monetary | Chuẩn Odoo | - | - | - | - | - | payment:121 | - |
| Help Message | `pre_msg` | Html | Chuẩn Odoo | - | - | - | - | - | payment:129 | - |
| Pending Message | `pending_msg` | Html | Chuẩn Odoo | - | - | lambda self: _('Your payment has been successfully processed but is waiting for approval.') | - | - | payment:132 | - |
| Authorize Message | `auth_msg` | Html | Chuẩn Odoo | - | - | lambda self: _('Your payment has been authorized.') | - | - | payment:138 | - |
| Done Message | `done_msg` | Html | Chuẩn Odoo | - | - | lambda self: _('Your payment has been successfully processed.') | - | - | payment:141 | - |
| Canceled Message | `cancel_msg` | Html | Chuẩn Odoo | - | - | lambda self: _('Your payment has been cancelled.') | - | - | payment:146 | - |
| Tokenization Supported | `support_tokenization` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_feature_support_fields` | - | payment:152 | - |
| Manual Capture Supported | `support_manual_capture` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_feature_support_fields` | `full_only` = Full Only; `partial` = Partial | payment:155 | - |
| Express Checkout Supported | `support_express_checkout` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_feature_support_fields` | - | payment:160 | - |
| Type of Refund Supported | `support_refund` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_feature_support_fields` | `full_only` = Full Only; `partial` = Partial | payment:163 | - |
| Image | `image_128` | Image | Chuẩn Odoo | - | - | - | - | - | payment:170 | - |
| Color | `color` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_color` (lưu) | - | payment:171 | - |
| Corresponding Module | `module_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.module.module | payment:176 | - |
| Installation State | `module_state` | Selection | Chuẩn Odoo | - | - | - | related `module_id.state` | - | payment:177 | - |
| Odoo Enterprise Module | `module_to_buy` | Boolean | Chuẩn Odoo | - | - | - | related `module_id.to_buy` | - | payment:179 | - |
| - | `show_credentials_page` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:182 | - |
| - | `show_allow_tokenization` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:183 | - |
| - | `show_allow_express_checkout` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:184 | - |
| - | `show_pre_msg` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:185 | - |
| - | `show_pending_msg` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:186 | - |
| - | `show_auth_msg` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:187 | - |
| - | `show_done_msg` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:188 | - |
| - | `show_cancel_msg` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:189 | - |
| - | `require_currency` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_view_configuration_fields` | - | payment:190 | - |
| Payment Journal | `journal_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_journal_id` | account.journal | account_payment:9 | - |
| Supported Currency Map | `supported_currency_map_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | payment.provider.supported.currency.map | xb_currency_conversion_diff:8 | - |
| Supported Currencies | `supported_currency_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_supported_currency_ids` | res.currency | xb_currency_conversion_diff:10 | - |
| Default Converted Currency | `default_converted_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_currency() | - | res.currency | xb_currency_conversion_diff:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `auth_msg` | field_default | lambda self: _('Your payment has been authorized.') | payment |
| `available_currency_ids` | compute | ['code'] | payment |
| `cancel_msg` | field_default | lambda self: _('Your payment has been cancelled.') | payment |
| `code` | field_default | none | payment |
| `color` | compute | ['state', 'module_state'] | payment |
| `company_id` | field_default | lambda self: self.env.company.id | payment |
| `default_converted_currency_id` | field_default | lambda self: self._default_currency() | xb_currency_conversion_diff |
| `done_msg` | field_default | lambda self: _('Your payment has been successfully processed.') | payment |
| `is_published` | onchange | ['state'] | payment _onchange_state_switch_is_published |
| `journal_id` | compute | ['code', 'state', 'company_id'] | account_payment |
| `main_currency_id` | related | company_id.currency_id | - |
| `module_state` | related | module_id.state | - |
| `module_to_buy` | related | module_id.to_buy | - |
| `pending_msg` | field_default | lambda self: _('Your payment has been successfully processed but is waiting for approval.') | payment |
| `require_currency` | compute | ['code'] | payment |
| `show_allow_express_checkout` | compute | ['code'] | payment |
| `show_allow_tokenization` | compute | ['code'] | payment |
| `show_auth_msg` | compute | ['code'] | payment |
| `show_cancel_msg` | compute | ['code'] | payment |
| `show_credentials_page` | compute | ['code'] | payment |
| `show_done_msg` | compute | ['code'] | payment |
| `show_pending_msg` | compute | ['code'] | payment |
| `show_pre_msg` | compute | ['code'] | payment |
| `state` | field_default | disabled | payment |
| `support_express_checkout` | compute | ['code'] | payment |
| `support_manual_capture` | compute | ['code'] | payment |
| `support_refund` | compute | ['code'] | payment |
| `support_tokenization` | compute | ['code'] | payment |
| `supported_currency_ids` | compute | ['supported_currency_map_ids.currency_id'] | xb_currency_conversion_diff |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_state_switch_is_published` | state | is_published | payment/models/payment_provider.py:294 |
| `_onchange_state_warn_before_disabling_tokens` | state | - | payment/models/payment_provider.py:302 |
| `_onchange_company_block_if_existing_transactions` | company_id | - | payment/models/payment_provider.py:327 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `available_currency_ids` | `_compute_available_currency_ids` | Có | code | payment/models/payment_provider.py:195 |
| `support_tokenization` | `_compute_feature_support_fields` | Không | code | payment/models/payment_provider.py:263 |
| `support_manual_capture` | `_compute_feature_support_fields` | Không | code | payment/models/payment_provider.py:263 |
| `support_express_checkout` | `_compute_feature_support_fields` | Không | code | payment/models/payment_provider.py:263 |
| `support_refund` | `_compute_feature_support_fields` | Không | code | payment/models/payment_provider.py:263 |
| `color` | `_compute_color` | Có | state, module_state | payment/models/payment_provider.py:211 |
| `show_credentials_page` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_allow_tokenization` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_allow_express_checkout` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_pre_msg` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_pending_msg` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_auth_msg` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_done_msg` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `show_cancel_msg` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `require_currency` | `_compute_view_configuration_fields` | Không | code | payment/models/payment_provider.py:227 |
| `journal_id` | `_compute_journal_id` | Không | code, state, company_id | account_payment/models/payment_provider.py:74 |
| `supported_currency_ids` | `_compute_supported_currency_ids` | Không | supported_currency_map_ids.currency_id | xb_currency_conversion_diff/models/payment_provider.py:32 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_master_data` | - | You cannot delete the payment provider %s; disable it or uninstall it instead. | payment/models/payment_provider.py:446 |
| `_check_default_converted_currency` | supported_currency_map_ids, default_converted_currency_id | The default currency '%s' does not in the list of supported currencies of the provider '%s'. Please consult the payment provider to have its full list of the supported currencies. | xb_currency_conversion_diff/models/payment_provider.py:20 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_toggle_is_published` | object | not is_published | - | - | payment |
| - | `action_toggle_is_published` | object | is_published | - | - | payment |
| Install | `button_immediate_install` | object | module_to_buy | - | - | payment |
| - | `button_immediate_install` | object | - | - | - | payment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_remove_provider`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:698 | Không | - | - | - | - | - | - | gọi _get_removal_domain,_get_removal_values |
| 2 | account_payment | Chuẩn Odoo | models/payment_provider.py:125 | Có | 2/1 | - | - | - | - | You cannot uninstall this module as payments using this payment method already exist. | gọi _check_existing_payment,_get_provider_payment_method |

### `_setup_provider`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:682 | Không | - | - | - | - | - | - | - |
| 2 | account_payment | Chuẩn Odoo | models/payment_provider.py:105 | Có | 0/1 | - | - | - | - | - | gọi _setup_payment_method |

### `_activate_default_pms`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:435 | Không | - | - | - | - | - | - | - |

### `_archive_linked_tokens`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:418 | Không | - | - | ghi payment.token | - | - | - | - |

### `_check_default_converted_currency`
Decorator: `api.constrains('supported_currency_map_ids', 'default_converted_currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/payment_provider.py:20 | Không | - | - | - | - | - | The default currency '%s' does not in the list of supported currencies of the provider '%s'. Please consult the payment provider to have its full list of the supported currencies. | - |

### `_check_existing_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:120 | Không | - | - | - | - | - | - | - |

### `_check_required_if_provider`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:374 | Không | - | - | - | - | - | The following fields must be filled: %s | - |

### `_compute_available_currency_ids`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:195 | Không | - | available_currency_ids | - | - | - | - | - |

### `_compute_color`
Decorator: `api.depends('state', 'module_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:211 | Không | - | color | - | - | - | - | - |

### `_compute_feature_support_fields`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:263 | Không | - | - | - | - | - | - | - |

### `_compute_journal_id`
Decorator: `api.depends('code', 'state', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:74 | Không | - | journal_id | - | - | - | - | - |

### `_compute_supported_currency_ids`
Decorator: `api.depends('supported_currency_map_ids.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/payment_provider.py:32 | Không | - | supported_currency_ids | - | - | - | - | - |

### `_compute_view_configuration_fields`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:227 | Không | - | require_currency, show_allow_express_checkout, show_allow_tokenization, show_auth_msg, show_cancel_msg, show_credentials_page, show_done_msg, show_pending_msg, show_pre_msg | - | - | - | - | - |

### `_deactivate_unsupported_payment_methods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:425 | Không | - | - | - | - | - | - | - |

### `_default_currency`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/payment_provider.py:28 | Không | - | - | - | - | - | - | ref base.USD |

### `_ensure_payment_method_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:22 | Không | - | journal_id, name | tạo account.payment.method.line | - | - | - | gọi _get_code,_get_provider_payment_method |

### `_get_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:737 | Không | - | - | - | - | - | - | - |

### `_get_compatible_providers`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:499 | Không | - | - | - | - | - | - | gọi _is_tokenization_required |

### `_get_default_payment_method_codes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:748 | Không | - | - | - | - | - | - | - |

### `_get_provider_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:726 | Không | - | - | - | - | - | - | - |

### `_get_provider_payment_method`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:99 | Không | - | - | - | - | - | - | - |

### `_get_redirect_form_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:666 | Không | - | - | - | - | - | - | - |

### `_get_removal_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:694 | Không | - | - | - | - | - | - | - |

### `_get_removal_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:707 | Không | - | - | - | - | - | - | - |

### `_get_supported_currencies`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:579 | Không | - | - | - | - | - | - | - |

### `_get_validation_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:619 | Không | - | - | - | - | - | - | - |

### `_get_validation_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:633 | Không | - | - | - | - | - | - | - |

### `_inverse_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:94 | Không | - | - | - | - | - | - | - |

### `_is_tokenization_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:594 | Không | - | - | - | - | - | - | - |

### `_onchange_company_block_if_existing_transactions`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:327 | Không | - | - | - | - | - | You cannot change the company of a payment provider with existing transactions. | - |

### `_onchange_state_switch_is_published`
Decorator: `api.onchange('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:294 | Không | - | is_published | - | - | - | - | - |

### `_onchange_state_warn_before_disabling_tokens`
Decorator: `api.onchange('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:302 | Không | - | - | - | - | - | - | - |

### `_setup_payment_method`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/payment_provider.py:111 | Không | - | - | tạo account.payment.method | - | 1 | - | gọi _get_provider_payment_method |

### `_should_build_inline_form`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:606 | Không | - | - | - | - | - | - | - |

### `_toggle_post_processing_cron`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:402 | Không | - | - | - | - | 1 | - | ref payment.cron_post_process_payment_tx |

### `_unlink_except_master_data`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:446 | Không | - | - | - | - | - | You cannot delete the payment provider %s; disable it or uninstall it instead. | - |

### `_valid_field_parameter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:21 | Có | 0/0 | - | - | - | - | - | - |

### `action_toggle_is_published`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:474 | Không | - | is_published | - | - | - | You cannot publish a disabled provider. | - |

### `action_view_payment_methods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:485 | Không | - | - | - | - | - | - | mở payment.method |

### `button_immediate_install`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:459 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:343 | Có | 0/3 | - | tạo ? | - | - | - | gọi _toggle_post_processing_cron |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/payment_provider.py:350 | Có | 3/5 | - | - | - | - | - | gọi _check_required_if_provider,_toggle_post_processing_cron |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_payment_provider | Payment Providers | kanban,tree,form | - | - | payment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| payment_provider_menu | - | account.root_payment_menu | - | account_payment |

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
| payment_provider_company_rule | Access providers in own companies only | [('company_id', 'parent_of', company_ids)] | - | - | payment |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_system` | RWCD | payment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_currency_conversion_diff/models/payment_provider.py:28 _default_currency | Tham chiếu cứng: base.USD |
