# Hồ sơ kỹ thuật: `sign.template`

Mô tả: Signature Template  
Loại: model  
Thuộc tính: _description=Signature Template

## Số liệu

- Trường: 22 (Xboss 22, chuẩn bị sửa 0)
- Hàm: 27 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 11 (Xboss 11); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_template.py:17 |
| xb_sign_rule | Tùy chỉnh Xboss | extend | models/sign_template.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Attachment | `attachment_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | ir.attachment | xb_sign:24 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | False | - | related `attachment_id.name` | - | xb_sign:25 | - |
| Number of pages | `num_pages` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_num_pages` (lưu) | - | xb_sign:26 | - |
| - | `datas` | Binary | Tùy chỉnh Xboss | - | - | - | related `attachment_id.datas` | - | xb_sign:27 | - |
| Signature Items | `sign_item_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.item | xb_sign:28 | - |
| Responsible Count | `responsible_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_responsible_count` | - | xb_sign:29 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_sign:31 | - |
| Favorited Users | `favorited_ids` | Many2many | Tùy chỉnh Xboss | - | - | _default_favorited_ids | - | res.users | xb_sign:32 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_sign:33 | - |
| Signature Requests | `sign_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.request | xb_sign:35 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sign.template.tag | xb_sign:37 | - |
| - | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:38 | - |
| Redirect Link | `redirect_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:39 | - |
| Link Label | `redirect_url_text` | Char | Tùy chỉnh Xboss | - | - | Open Link | - | - | xb_sign:41 | - |
| - | `signed_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_signed_in_progress_template` | - | xb_sign:43 | - |
| - | `in_progress_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_signed_in_progress_template` | - | xb_sign:44 | - |
| Authorized Users | `authorized_ids` | Many2many | Tùy chỉnh Xboss | - | - | _default_favorited_ids | - | res.users | xb_sign:46 | - |
| Authorized Groups | `group_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.groups | xb_sign:47 | - |
| - | `has_sign_requests` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_sign_requests` (lưu) | - | xb_sign:48 | - |
| - | `is_sharing` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_sharing` | - | xb_sign:50 | - |
| Original Template | `original_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.template | xb_sign_rule:6 | - |
| Sign Rules | `sign_rule_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | custom.sign.rule | xb_sign_rule:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_sign |
| `attachment_id` | create_override | - | xb_sign |
| `authorized_ids` | field_default | _default_favorited_ids | xb_sign |
| `datas` | related | attachment_id.datas | - |
| `favorited_ids` | field_default | _default_favorited_ids | xb_sign |
| `has_sign_requests` | compute | ['sign_request_ids'] | xb_sign |
| `in_progress_count` | compute | - | xb_sign |
| `is_sharing` | compute | ['uid'] | xb_sign |
| `name` | related | attachment_id.name | - |
| `num_pages` | compute | ['attachment_id.datas'] | xb_sign |
| `redirect_url` | field_default | - | xb_sign |
| `redirect_url_text` | field_default | Open Link | xb_sign |
| `res_id` | create_override | - | xb_sign |
| `res_model` | create_override | - | xb_sign |
| `responsible_count` | compute | ['sign_item_ids.responsible_id'] | xb_sign |
| `signed_count` | compute | - | xb_sign |
| `user_id` | field_default | lambda self: self.env.user | xb_sign |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `num_pages` | `_compute_num_pages` | Có | attachment_id.datas | xb_sign/models/sign_template.py:63 |
| `responsible_count` | `_compute_responsible_count` | Không | sign_item_ids.responsible_id | xb_sign/models/sign_template.py:71 |
| `signed_count` | `_compute_signed_in_progress_template` | Không | - | xb_sign/models/sign_template.py:80 |
| `in_progress_count` | `_compute_signed_in_progress_template` | Không | - | xb_sign/models/sign_template.py:80 |
| `has_sign_requests` | `_compute_has_sign_requests` | Có | sign_request_ids | xb_sign/models/sign_template.py:76 |
| `is_sharing` | `_compute_is_sharing` | Không | uid | xb_sign/models/sign_template.py:89 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_existing_signature` | - | You can't delete a template for which signature requests exist but you can archive it instead. | xb_sign/models/sign_template.py:183 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| - | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| - | `open_shared_sign_request` | object | not active or responsible_count > 1 | - | - | xb_sign |
| - | `dropdown` | button | - | - | - | xb_sign |
| - | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| - | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| - | `open_shared_sign_request` | object | not active or responsible_count > 1 | - | - | xb_sign |
| Send | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| Sign Now | `%(xb_sign.action_sign_send_request)d` | action | - | - | - | xb_sign |
| Share | `open_shared_sign_request` | object | not active or responsible_count > 1 | - | - | xb_sign |
| - | `open_requests` | object | - | - | - | xb_sign |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_pdf_data_validity`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:190 | Không | - | - | - | - | - | One uploaded file cannot be read. Is it a valid PDF? | gọi _get_pdf_number_of_pages |

### `_check_send_ready`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:174 | Không | - | - | - | - | - | One or more selection items have no associated options | - |

### `_compute_has_sign_requests`
Decorator: `api.depends('sign_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:76 | Không | - | has_sign_requests | - | - | - | - | - |

### `_compute_is_sharing`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:89 | Không | - | is_sharing | - | - | - | - | - |

### `_compute_num_pages`
Decorator: `api.depends('attachment_id.datas')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:63 | Không | - | num_pages | - | - | - | - | gọi _get_pdf_number_of_pages |

### `_compute_responsible_count`
Decorator: `api.depends('sign_item_ids.responsible_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:71 | Không | - | responsible_count | - | - | - | - | - |

### `_compute_signed_in_progress_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:80 | Không | - | in_progress_count, signed_count | - | - | - | - | - |

### `_copy_sign_items_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:301 | Không | - | - | - | - | - | Somebody is already filling a document which uses this template | - |

### `_default_favorited_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:21 | Không | - | - | - | - | - | - | - |

### `_get_copy_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:246 | Không | - | - | - | - | - | - | - |

### `_get_pdf_number_of_pages`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:158 | Không | - | - | - | - | - | - | - |

### `_get_sign_items_by_page`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:312 | Không | - | - | - | - | - | - | - |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:53 | Có | 0/4 | - | - | - | - | - | - |

### `_unlink_except_existing_signature`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:183 | Không | - | - | - | - | - | You can't delete a template for which signature requests exist but you can archive it instead. | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:137 | Có | 3/2 | - | - | - | - | - | gọi _get_copy_name |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:103 | Có | 6/3 | attachment_id, res_id, res_model | tạo ?; tạo ir.attachment | - | - | No attachment was provided | gọi _check_pdf_data_validity |

### `create_with_attachment_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:150 | Không | - | - | tạo ir.attachment; tạo ? | - | - | - | gọi create |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:97 | Có | 1/0 | - | - | - | - | - | ref xb_sign.template_sign_tour |

### `go_to_custom_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:162 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `open_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:265 | Không | - | - | - | - | - | - | mở sign.request |

### `open_shared_sign_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:276 | Không | - | - | tạo sign.request; tạo ? | - | - | You cannot share this document by link, because it has fields to be filled by different roles. Use Send button instead. | ref xb_sign.sign_request_share_view_form,xb_sign.sign_item_role_default; mở sign.request |

### `rotate_pdf`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:256 | Không | - | datas | - | - | - | - | - |

### `stop_sharing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:297 | Không | - | - | - | - | - | - | - |

### `toggle_favorited`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:178 | Không | - | favorited_ids | - | - | - | - | gọi write |

### `trigger_template_tour`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:319 | Không | - | - | - | - | - | - | ref xb_sign.template_sign_tour; mở ir.actions.client |

### `update_from_pdfviewer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:196 | Không | - | template_id | tạo sign.item | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:131 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| sign_template_action | Templates | kanban,tree,form | - | {'search_default_favorite': 1} | xb_sign |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| xb_sign.sign_template_menu | Dashboard | xb_sign.menu_document | - | xb_sign |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| sign_report_green_savings_action | Ecological Savings by using Electronic Signatures | qweb-html | xb_sign.green_savings_report | base.paperformat_batch_deposit | xb_sign |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| sign_template_tour_trigger_action | Template Sample Contract.pdf trigger | code | - | xb_sign |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_sign_template_group_sign_manager | sign.template: group_sign_manager: Create and manage templates | [(1, '=', 1)] | ['xb_sign.group_sign_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_sign |
| ir_rule_sign_template_group_sign_user_create | sign.template: group_sign_user: Create templates | [(1, '=', 1)] | ['xb_sign.group_sign_user'] | {'read': 'False', 'write': 'False', 'create': 'True', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_template_group_sign_user | sign.template: group_sign_user: Manage templates | ['\|', ('authorized_ids', 'in', user.id), '\|', ('group_ids', 'in', user.groups_id.ids), ('user_id', '=', user.id)] | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | xb_sign |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_sign_user` | RWCD | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
| `xb_sign.group_sign_manager` | Administrator | xb_sign.group_sign_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_sign/models/sign_template.py:97 get_empty_list_help | Tham chiếu cứng: xb_sign.template_sign_tour |
| env_ref | Trung bình | xb_sign/models/sign_template.py:276 open_shared_sign_request | Tham chiếu cứng: xb_sign.sign_request_share_view_form, xb_sign.sign_item_role_default |
| env_ref | Trung bình | xb_sign/models/sign_template.py:319 trigger_template_tour | Tham chiếu cứng: xb_sign.template_sign_tour |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:26 | Trường num_pages không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:35 | Trường sign_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:48 | Trường has_sign_requests không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_rule/models/sign_template.py:6 | Trường original_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_rule/models/sign_template.py:7 | Trường sign_rule_ids không có trên view nào đã quét |
