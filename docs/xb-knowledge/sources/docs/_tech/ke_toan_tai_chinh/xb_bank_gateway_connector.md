# Hồ sơ kỹ thuật: `xb.bank.gateway.connector`

Mô tả: Kết nối Gateway ngân hàng (Open Banking)  
Loại: model  
Thuộc tính: _description=Kết nối Gateway ngân hàng (Open Banking), _order=name

## Số liệu

- Trường: 19 (Xboss 19, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_gateway_connector.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:13 | - |
| - | `provider` | Selection | Tùy chỉnh Xboss | True | - | generic | - | `generic` = Generic / Custom (X-API-Key); `payme` = PayME (IPN + checksum) | xb_bank_statememnt_integration:14 | - |
| Mã merchant | `merchant_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:24 | - |
| PayME x-api-client | `payme_client_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:25 | - |
| PayME Secret Key (checksum) | `payme_secret_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:30 | - |
| - | `environment` | Selection | Tùy chỉnh Xboss | True | - | sandbox | - | `sandbox` = Sandbox; `production` = Production | xb_bank_statememnt_integration:36 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Nháp / chờ duyệt hồ sơ; `approved` = Đã duyệt merchant; `connected` = Đã kết nối kỹ thuật; `suspended` = Tạm ngưng | xb_bank_statememnt_integration:44 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_bank_statememnt_integration:54 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_bank_statememnt_integration:55 | - |
| API Key (Odoo nhận webhook) | `api_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:56 | - |
| Webhook path token | `webhook_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:61 | - |
| Webhook URL | `callback_url` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_callback_url` | - | xb_bank_statememnt_integration:67 | - |
| Tài khoản NH | `account_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.bank.gateway.account | xb_bank_statememnt_integration:68 | - |
| - | `log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.bank.ingestion.log | xb_bank_statememnt_integration:69 | - |
| - | `log_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_log_count` | - | xb_bank_statememnt_integration:70 | - |
| Chế độ xác thực | `auth_mode` | Selection | Tùy chỉnh Xboss | True | - | checksum | - | `checksum` = Checksum md5; `rsa` = RSA + AES (Phase 3b) | xb_bank_statememnt_integration:71 | - |
| PayME Public Key (RSA) | `payme_public_key` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:81 | - |
| Merchant Private Key | `merchant_private_key` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:86 | - |
| - | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:91 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_bank_statememnt_integration |
| `api_key` | create_override | - | xb_bank_statememnt_integration |
| `auth_mode` | field_default | checksum | xb_bank_statememnt_integration |
| `callback_url` | compute | ['webhook_token'] | xb_bank_statememnt_integration |
| `company_id` | field_default | lambda self: self.env.company | xb_bank_statememnt_integration |
| `environment` | field_default | sandbox | xb_bank_statememnt_integration |
| `log_count` | compute | ['log_ids'] | xb_bank_statememnt_integration |
| `provider` | field_default | generic | xb_bank_statememnt_integration |
| `state` | field_default | draft | xb_bank_statememnt_integration |
| `webhook_token` | create_override | - | xb_bank_statememnt_integration |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `callback_url` | `_compute_callback_url` | Không | webhook_token | xb_bank_statememnt_integration/models/bank_gateway_connector.py:106 |
| `log_count` | `_compute_log_count` | Không | log_ids | xb_bank_statememnt_integration/models/bank_gateway_connector.py:101 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `webhook_token_uniq` | unique(webhook_token) | Webhook token phải duy nhất. | xb_bank_statememnt_integration/models/bank_gateway_connector.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Kích hoạt kết nối | `action_mark_connected` | object | state == 'connected' | - | - | xb_bank_statememnt_integration |
| Ingestion log | `action_open_logs` | object | - | - | - | xb_bank_statememnt_integration |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_callback_url`
Decorator: `api.depends('webhook_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:106 | Không | - | callback_url | - | - | 1 | - | - |

### `_compute_log_count`
Decorator: `api.depends('log_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:101 | Không | - | log_count | - | - | - | - | - |

### `_get_payme_base_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:93 | Không | - | - | - | - | - | - | - |

### `action_mark_connected`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:123 | Không | - | state | - | - | - | Merchant phải được duyệt trước khi kết nối kỹ thuật.; Cần cấu hình ít nhất một tài khoản ngân hàng → journal. | - |

### `action_open_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:131 | Không | - | - | - | - | - | - | mở xb.bank.ingestion.log |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_gateway_connector.py:115 | Có | 1/0 | api_key, webhook_token | tạo ? | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_bank_gateway_connector | Gateway connectors | tree,form | - | - | xb_bank_statememnt_integration |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_xb_bank_gateway_connector | Gateway connectors | account.menu_finance_configuration | account.group_account_manager | xb_bank_statememnt_integration |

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
| `account.group_account_invoice` | R--- | xb_bank_statememnt_integration |
| `account.group_account_manager` | RWCD | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_bank_statememnt_integration/models/bank_gateway_connector.py:106 _compute_callback_url | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:55 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:69 | Trường log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:71 | Trường auth_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:81 | Trường payme_public_key không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_gateway_connector.py:86 | Trường merchant_private_key không có trên view nào đã quét |
