# Hồ sơ kỹ thuật: `document.transfer`

Mô tả: Document Transfer  
Loại: model  
Kế thừa: `portal.mixin`, `mail.thread`, `mail.activity.mixin`, `document.hash.qr.mixin`  
Thuộc tính: _check_company_auto=True, _description=Document Transfer, _order=id desc

## Số liệu

- Trường: 33 (Xboss 33, chuẩn bị sửa 0)
- Hàm: 52 (ghi đè hàm chuẩn 0, ghi đè không gọi super 2)
- Nút: 10 (Xboss 10); báo cáo 1; cron 0; record rule 4
- Phát hiện: {'Cao': 2, 'Trung bình': 5, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_document_storage | Tùy chỉnh Xboss | define | models/document_transfer.py:19 |
| cc1_document | Tùy chỉnh Xboss | extend | models/document_transfer.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Transfer No. | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:27 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_document_storage:28 | - |
| Operation Type | `type` | Selection | Tùy chỉnh Xboss | True | True | DOCUMENTS_OPERATION_TYPES_DEFAULT | - | `DOCUMENTS_OPERATION_TYPES` | xb_document_storage:33 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | True | True | DOCUMENTS_TRANSFER_STATES_DEFAULT | - | `DOCUMENTS_TRANSFER_STATES` | xb_document_storage:35 | - |
| Sender | `sender_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | res.partner | xb_document_storage:38 | - |
| Receiver | `receiver_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | res.partner | xb_document_storage:40 | - |
| Request Date | `request_date` | Date | Tùy chỉnh Xboss | - | - | lambda self: fields.date.today() | - | - | xb_document_storage:42 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:44 | - |
| Return Date | `return_date` | Date | Tùy chỉnh Xboss | - | - | lambda self: fields.date.today() | - | - | xb_document_storage:45 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_document_storage:48 | - |
| Date | `date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:50 | - |
| Transfer Admin | `is_transfer_admin` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_transfer_admin` | - | xb_document_storage:52 | - |
| Can Done | `can_done` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_done` | - | xb_document_storage:53 | - |
| Can Process | `can_process` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_process` | - | xb_document_storage:54 | - |
| Document Request | `request_transfer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.transfer | xb_document_storage:56 | - |
| Lend from requests | `request_lend_transfer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.transfer | xb_document_storage:57 | - |
| Lend from request | `request_lend_transfer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_request_lend_transfer_id` | document.transfer | xb_document_storage:58 | - |
| Call Card | `lend_transfer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.transfer | xb_document_storage:60 | - |
| Returns | `return_transfer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.transfer | xb_document_storage:62 | - |
| Transfer Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | document.transfer.line | xb_document_storage:64 | - |
| Location History | `location_history_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | document.location.history | xb_document_storage:66 | - |
| All Documents Returned | `all_returned` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_returned` | - | xb_document_storage:69 | - |
| Document Name | `document_name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_name` | - | xb_document_storage:71 | - |
| - | `document_domain` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_domain` | - | xb_document_storage:72 | - |
| QR Code Value | `qr_code_transfer` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:74 | cc1_document |
| Expiry Date | `expiry_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:75 | - |
| - | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.tag | xb_document_storage:79 | - |
| Assistant Selector Destination Location | `assistant_selector_destination_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.location | xb_document_storage:80 | - |
| Assistant Selector Documents | `assistant_selector_document_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.document | xb_document_storage:81 | - |
| - | `assistant_selector_documents_domain` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_assistant_selector_documents_domain` | - | xb_document_storage:82 | - |
| Access Request | `access_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.user.access.request | cc1_document:10 | - |
| Document Owner | `owner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_document:13 | - |
| - | `is_owner` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_owner` | - | cc1_document:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `all_returned` | compute | ['line_ids', 'line_ids.document_id', 'line_ids.document_id.location_history_ids'] | xb_document_storage |
| `assistant_selector_document_ids` | onchange | ['assistant_selector_document_ids'] | xb_document_storage _onchange_assistant_selector_document_ids |
| `assistant_selector_documents_domain` | compute | ['type', 'line_ids.document_id'] | xb_document_storage |
| `can_done` | compute | ['uid', 'type'] | xb_document_storage |
| `can_process` | compute | ['uid', 'type'] | xb_document_storage |
| `company_id` | field_default | lambda self: self.env.company | xb_document_storage |
| `document_domain` | compute | ['type', 'lend_transfer_id'] | xb_document_storage |
| `document_name` | compute | ['line_ids', 'line_ids.document_id', 'line_ids.document_id.name'] | xb_document_storage |
| `expiry_date` | onchange | ['tag_ids'] | xb_document_storage _onchange_tag_ids |
| `is_owner` | compute | ['uid', 'owner_id'] | cc1_document |
| `is_transfer_admin` | compute | ['uid', 'type'] | xb_document_storage |
| `line_ids` | onchange | ['type', 'lend_transfer_id'] | xb_document_storage _get_default_return_documents |
| `line_ids` | onchange | ['assistant_selector_document_ids'] | xb_document_storage _onchange_assistant_selector_document_ids |
| `receiver_id` | onchange | ['type'] | xb_document_storage _onchange_type_default_sender_receiver |
| `request_date` | field_default | lambda self: fields.date.today() | xb_document_storage |
| `request_lend_transfer_id` | compute | ['request_lend_transfer_ids'] | xb_document_storage |
| `return_date` | field_default | lambda self: fields.date.today() | xb_document_storage |
| `sender_id` | onchange | ['type'] | xb_document_storage _onchange_type_default_sender_receiver |
| `state` | field_default | DOCUMENTS_TRANSFER_STATES_DEFAULT | xb_document_storage |
| `type` | field_default | DOCUMENTS_OPERATION_TYPES_DEFAULT | xb_document_storage |
| `type` | action_context | 'request' | xb_document_storage action_document_transfer_request |
| `type` | action_context | 'receive' | xb_document_storage action_document_transfer_receive |
| `type` | action_context | 'transfer' | xb_document_storage action_document_transfer_transfer |
| `type` | action_context | 'lend' | xb_document_storage action_document_transfer_lend |
| `type` | action_context | 'return' | xb_document_storage action_document_transfer_return |
| `type` | action_context | 'destroy' | xb_document_storage action_document_transfer_destroy |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_assistant_selector_destination_location_id` | assistant_selector_destination_location_id | - | xb_document_storage/models/document_transfer.py:225 |
| `_onchange_tag_ids` | tag_ids | expiry_date | xb_document_storage/models/document_transfer.py:231 |
| `_onchange_type_default_sender_receiver` | type | receiver_id, sender_id | xb_document_storage/models/document_transfer.py:240 |
| `_set_default_locations` | type | - | xb_document_storage/models/document_transfer.py:252 |
| `_get_default_return_documents` | type, lend_transfer_id | line_ids | xb_document_storage/models/document_transfer.py:257 |
| `_onchange_assistant_selector_document_ids` | assistant_selector_document_ids | assistant_selector_document_ids, line_ids | xb_document_storage/models/document_transfer.py:268 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_transfer_admin` | `_compute_is_transfer_admin` | Không | uid, type | xb_document_storage/models/document_transfer.py:121 |
| `can_done` | `_compute_can_done` | Không | uid, type | xb_document_storage/models/document_transfer.py:112 |
| `can_process` | `_compute_can_process` | Không | uid, type | xb_document_storage/models/document_transfer.py:129 |
| `request_lend_transfer_id` | `_compute_request_lend_transfer_id` | Không | request_lend_transfer_ids | xb_document_storage/models/document_transfer.py:220 |
| `all_returned` | `_compute_all_returned` | Không | line_ids, line_ids.document_id, line_ids.document_id.location_history_ids | xb_document_storage/models/document_transfer.py:192 |
| `document_name` | `_compute_document_name` | Không | line_ids, line_ids.document_id, line_ids.document_id.name | xb_document_storage/models/document_transfer.py:211 |
| `document_domain` | `_compute_document_domain` | Không | type, lend_transfer_id | xb_document_storage/models/document_transfer.py:198 |
| `assistant_selector_documents_domain` | `_compute_assistant_selector_documents_domain` | Không | type, line_ids.document_id | xb_document_storage/models/document_transfer.py:135 |
| `is_owner` | `_compute_is_owner` | Không | uid, owner_id | cc1_document/models/document_transfer.py:18 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `validate_line_ids` | line_ids | There are documents added to the loan slip! | xb_document_storage/models/document_transfer.py:403 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_document_storage |
| Set In Process | `action_in_process` | object | not can_process or type not in ('transfer', 'request') or state != 'submit' | - | - | xb_document_storage |
| Done | `action_done` | object | not can_done or state not in ('submit', 'process') | - | - | xb_document_storage |
| Cancel | `action_cancel` | object | state in ('cancel', 'draft', 'submit', 'done') | - | Confirm cancellation? | xb_document_storage |
| Create a lend | `action_make_or_open_lend_from_request` | object | type != 'request' or state != 'done' or request_lend_transfer_id != False | - | - | xb_document_storage |
| Set to Draft | `action_set_to_draft` | object | state != 'submit' | - | - | xb_document_storage |
| Return Document | `action_create_return_transfer` | object | type != 'lend' or state != 'done' or all_returned | - | - | xb_document_storage |
| - | `action_make_or_open_lend_from_request` | object | type != 'request' or state != 'done' | - | - | xb_document_storage |
| - | `action_open_transfer_request` | object | type != 'lend' or not request_transfer_id | - | - | xb_document_storage |
| - | `action_view_hash_qr_code` | object | - | - | - | cc1_document |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:489 | Không | - | date, state, user_id | - | - | - | - | - |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:41 | Có | 0/1 | - | - | - | - | - | - |

### `_action_in_process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:453 | Không | - | state | - | - | - | - | - |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:29 | Có | 1/0 | - | - | - | - | - | - |

### `_action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:534 | Không | - | state | - | - | - | - | gọi _update_transfer_lines |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:33 | Có | 0/1 | - | - | - | - | - | - |

### `_action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:428 | Không | - | state | - | - | - | - | - |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:37 | Có | 1/0 | - | - | - | - | - | - |

### `_send_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:425 | Không | - | - | - | - | - | - | - |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:45 | Không | - | - | - | - | - | - | **ghi đè không super**; activity_schedule |

### `_action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:519 | Không | - | state | - | - | 1 | - | - |

### `_action_create_return_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:547 | Không | - | context, name, view_mode, views | - | - | - | - | ref xb_document_storage.view_document_transfer_form,xb_document_storage.action_document_transfer_return |

### `_complete_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:418 | Không | - | date, state, user_id | - | - | - | - | - |

### `_compute_all_returned`
Decorator: `api.depends('line_ids', 'line_ids.document_id', 'line_ids.document_id.location_history_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:192 | Không | - | all_returned | - | - | - | - | gọi _get_documents |

### `_compute_assistant_selector_documents_domain`
Decorator: `api.depends('type', 'line_ids.document_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:135 | Không | - | assistant_selector_documents_domain | - | - | - | - | - |

### `_compute_can_done`
Decorator: `api.depends_context('uid')`, `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:112 | Không | - | can_done | - | - | - | - | - |

### `_compute_can_process`
Decorator: `api.depends_context('uid')`, `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:129 | Không | - | can_process | - | - | - | - | - |

### `_compute_document_domain`
Decorator: `api.depends('type', 'lend_transfer_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:198 | Không | - | document_domain | - | - | - | - | - |

### `_compute_document_name`
Decorator: `api.depends('line_ids', 'line_ids.document_id', 'line_ids.document_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:211 | Không | - | document_name | - | - | - | - | - |

### `_compute_is_owner`
Decorator: `api.depends_context('uid')`, `api.depends('owner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_transfer.py:18 | Không | - | is_owner | - | - | - | - | - |

### `_compute_is_transfer_admin`
Decorator: `api.depends_context('uid')`, `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:121 | Không | - | is_transfer_admin | - | - | - | - | - |

### `_compute_qr_code_transfer`
Decorator: `api.depends('company_id', 'company_id.document_qr_tranfer_data_format')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:171 | Không | - | qr_code_transfer | - | - | - | - | - |

### `_compute_request_lend_transfer_id`
Decorator: `api.depends('request_lend_transfer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:220 | Không | - | request_lend_transfer_id | - | - | - | - | - |

### `_create_documents_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:350 | Không | - | - | - | - | - | - | - |

### `_destroy_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:362 | Không | - | - | - | - | - | - | - |

### `_ensure_return_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:316 | Không | - | - | - | - | - | Return date must be after or equal to request date ! | - |

### `_ensure_valid_lend`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:328 | Không | - | - | - | - | - | - | gọi _ensure_return_date |

### `_ensure_valid_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:332 | Không | - | - | - | - | - | Call card is required to create a return !; You can not return document that is not contained in call card ! | gọi _get_documents |

### `_ensure_valid_transfer_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:321 | Không | - | - | - | - | - | You must add a document before you can continue ! | - |

### `_fill_suggested_destination_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:292 | Không | - | location_dst_id | - | - | - | - | - |

### `_get_action_open_form_view_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:566 | Không | - | - | - | - | - | - | - |

### `_get_default_return_documents`
Decorator: `api.onchange('type', 'lend_transfer_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:257 | Không | - | line_ids | - | - | - | - | - |

### `_get_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:299 | Không | - | - | - | - | - | - | - |

### `_get_to_return_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:308 | Không | - | - | - | - | - | - | gọi _get_to_return_lines |

### `_get_to_return_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:302 | Không | - | - | - | - | - | - | - |

### `_onchange_assistant_selector_destination_location_id`
Decorator: `api.onchange('assistant_selector_destination_location_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:225 | Không | - | - | - | - | - | - | - |

### `_onchange_assistant_selector_document_ids`
Decorator: `api.onchange('assistant_selector_document_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:268 | Không | - | assistant_selector_document_ids, line_ids | - | - | - | - | - |

### `_onchange_tag_ids`
Decorator: `api.onchange('tag_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:231 | Không | - | expiry_date | - | - | - | - | - |

### `_onchange_type_default_sender_receiver`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:240 | Không | - | receiver_id, sender_id | - | - | - | - | - |

### `_process_document_transfer_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:311 | Không | - | name | - | - | - | - | số CT document.transfer.code |

### `_send_mail_return_transfer`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:598 | Không | - | - | tạo ? | - | - | - | - |

### `_set_default_locations`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:252 | Không | - | - | - | - | - | - | - |

### `_update_destionation_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:347 | Không | - | location_dst_id | - | - | - | - | - |

### `_update_transfer_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:342 | Không | - | - | - | - | - | - | gọi _set_default_locations |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:509 | Không | - | - | - | - | - | You can only cancel the latest document transfer !; The receipt cannot be canceled! | gọi _action_cancel |

### `action_complete_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:505 | Không | - | - | - | - | - | - | gọi _complete_request |

### `action_create_return_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:543 | Không | - | - | - | - | - | - | gọi _action_create_return_transfer |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:461 | Không | - | - | - | - | - | All document transfers must be in 'draft' or 'submitted' states ! | gọi _action_done,_ensure_valid_transfer_lines,validate_line_ids |

### `action_in_process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:435 | Không | - | - | - | - | - | Only transfers and requests are allowed to set to 'in process' state !; All document transfers must be in 'draft' or 'submitted' states ! | gọi _action_in_process,_ensure_valid_transfer_lines,validate_line_ids |

### `action_make_or_open_lend_from_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:577 | Không | - | default_line_ids, default_receiver_id, default_request_transfer_id, default_sender_id | - | - | - | - | gọi _get_action_open_form_view_transfer |

### `action_open_transfer_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:572 | Không | - | - | - | - | - | - | gọi _get_action_open_form_view_transfer |

### `action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:525 | Không | - | - | - | - | - | Document transfers in 'done' state cannot be set to draft ! | gọi _action_set_to_draft |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:385 | Không | - | - | - | - | - | All document transfers must be in 'draft' state ! | gọi _action_submit,_ensure_valid_lend,_ensure_valid_return,_ensure_valid_transfer_lines,_fill_suggested_destination_location,validate_line_ids |

### `get_document_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:84 | Không | - | - | - | - | - | - | - |

### `name_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:366 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:374 | Có | 1/0 | - | - | - | - | You can only delete a draft transfer ! | - |

### `validate_line_ids`
Decorator: `api.constrains('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_transfer.py:403 | Không | - | - | - | - | - | There are documents added to the loan slip! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_document_transfer_view_only | Document transfer view | form | [] | {'readonly_type': 1, 'create': False} | xb_document_storage |
| action_document_transfer_request | Document Request | tree,form | [('type', '=', 'request')] | {'default_type': 'request', 'readonly_type': 1} | xb_document_storage |
| action_document_transfer_receive | Document Receive | tree,form | [('type', '=', 'receive')] | {'default_type': 'receive', 'readonly_type': 1} | xb_document_storage |
| action_document_transfer_transfer | Transfer | tree,form | [('type','=','transfer')] | {'only_transfer': 1, 'default_type': 'transfer', 'readonly_type': 1} | xb_document_storage |
| action_document_transfer_lend | Lend | tree,form | [('type','=','lend')] | {'only_lend_return': 1, 'default_type':'lend', 'readonly_type': 1} | xb_document_storage |
| action_document_transfer_return | Return | tree,form | [('type','=','return')] | {'only_lend_return': 1, 'default_type':'return', 'readonly_type': 1, 'create': 1} | xb_document_storage |
| action_document_transfer_destroy | Destroy | tree,form | [('type','=','destroy')] | {'only_destroy': 1, 'default_type': 'destroy', 'readonly_type': 1} | xb_document_storage |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_document_transfer_request | Request | menu_document_transfer | - | xb_document_storage |
| menu_document_transfer_receive | Receive | menu_document_transfer | - | xb_document_storage |
| menu_document_transfer_transfer | Transfer | menu_document_transfer | - | xb_document_storage |
| menu_document_transfer_lend | Lend | menu_document_transfer | - | xb_document_storage |
| menu_document_transfer_return | Return | menu_document_transfer | - | xb_document_storage |
| menu_document_transfer_destroy | Destroy | menu_document_transfer | xb_document_storage.group_document_storage_user | xb_document_storage |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_document_transfer_qr_code | Document Transfer Report QR Code | qweb-html | cc1_document.report_document_transfer_qr_code | - | cc1_document |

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
| document_transfer_rule_multi_company | Document Transfer: Multi Company | [('company_id', 'in', company_ids)] | - | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_document_storage |
| documents_transfer_own_user_rule | Documents.transfer: document user rule | [                 '\|',                 '\|',                 ('create_uid', '=', user.id),                 ('sender_id', '=', user.partner_id.id),                 ('receiver_id', '=', user.partner_id | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'False'} | xb_document_storage |
| documents_transfer_manager_rule | Documents.transfer: storage user rule | [(1,'=',1)] | ['xb_document_storage.group_document_storage_user'] | - | xb_document_storage |
| documents_transfer_user_rule_follower | Documents.transfer: followers | [('message_partner_ids', 'child_of', [user.commercial_partner_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_document |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| document.transfer.code | Document Transfer Code | DTF | 8 | - | xb_document_storage |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_document_storage.group_document_storage_user` | RWCD | xb_document_storage |
| `base.group_user` | RWCD | xb_document_storage |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `xb_document_storage.group_document_storage_user` | Storage User | xb_document_storage.group_document_storage_dest_location |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_document_storage/models/document_transfer.py:366 name_get | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_document/models/document_transfer.py:45 _send_activity | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_document_storage/models/document_transfer.py:519 _action_cancel | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_document_storage/models/document_transfer.py:547 _action_create_return_transfer | Tham chiếu cứng: xb_document_storage.view_document_transfer_form, xb_document_storage.action_document_transfer_return |
| sensitive_button_no_group | Trung bình | xb_document_storage/views/document_transfer.xml view_document_transfer_form | Nút Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_document_storage/views/document_transfer.xml view_document_transfer_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_document_storage/views/document_transfer.xml view_document_transfer_form | Nút Set to Draft (action_set_to_draft) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_document_storage/models/document_transfer.py:435 action_in_process | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_document_storage/models/document_transfer.py:57 | Trường request_lend_transfer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_transfer.py:62 | Trường return_transfer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_transfer.py:66 | Trường location_history_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:385), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: All document transfers must be in 'draft' state !
- Hàm phụ được gọi: _action_submit; _ensure_valid_lend; _ensure_valid_return; _ensure_valid_transfer_lines; _fill_suggested_destination_location; validate_line_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set to Draft

- Điểm vào: Set to Draft (hàm action_set_to_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:525), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Document transfers in 'done' state cannot be set to draft !
- Hàm phụ được gọi: _action_set_to_draft
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set In Process

- Điểm vào: Set In Process (hàm action_in_process)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:435), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Only transfers and requests are allowed to set to 'in process' state !; All document transfers must be in 'draft' or 'submitted' states !
- Hàm phụ được gọi: _action_in_process; _ensure_valid_transfer_lines; validate_line_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:461), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: All document transfers must be in 'draft' or 'submitted' states !
- Hàm phụ được gọi: _action_done; _ensure_valid_transfer_lines; validate_line_ids
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:509), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only cancel the latest document transfer !; The receipt cannot be canceled!
- Hàm phụ được gọi: _action_cancel
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_transfer_request

- Điểm vào: action_open_transfer_request (hàm action_open_transfer_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:572), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_action_open_form_view_transfer
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create a lend

- Điểm vào: Create a lend (hàm action_make_or_open_lend_from_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:577), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_action_open_form_view_transfer
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Return Document

- Điểm vào: Return Document (hàm action_create_return_transfer)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_storage (models/document_transfer.py:543), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _action_create_return_transfer
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
