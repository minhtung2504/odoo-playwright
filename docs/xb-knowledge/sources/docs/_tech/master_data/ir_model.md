# Hồ sơ kỹ thuật: `ir.model`

Mô tả: Models  
Loại: model  
Thuộc tính: _description=Models, _order=is_mail_thread DESC, name ASC, _rec_names_search=['name', 'model']

## Số liệu

- Trường: 29 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 49 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 7 (Xboss 6); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 1, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| base | Chuẩn Odoo | define | models/ir_model.py:193 |
| web | Chuẩn Odoo | extend | models/ir_model.py:7 |
| web_m2x_options_manager | Tùy chỉnh Xboss | extend | models/ir_model.py:7 |
| xb_base | Tùy chỉnh Xboss | extend | models/ir_model.py:5 |
| bus | Chuẩn Odoo | extend | models/ir_model.py:6 |
| attachment_delete_restrict | Tùy chỉnh Xboss | extend | models/ir_model.py:14 |
| mail | Chuẩn Odoo | extend | models/ir_model.py:8 |
| simplify_access_management | Tùy chỉnh Xboss | extend | models/ir_model.py:6 |
| tracking_manager | Tùy chỉnh Xboss | extend | models/ir_model.py:11 |
| xb_studio | Tùy chỉnh Xboss | extend | models/ir_model.py:26 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Model Description | `name` | Char | Chuẩn Odoo | True | - | - | - | - | base:205 | - |
| - | `model` | Char | Chuẩn Odoo | True | - | x_ | - | - | base:206 | - |
| Order | `order` | Char | Chuẩn Odoo | True | - | id | - | - | base:207 | - |
| Information | `info` | Text | Chuẩn Odoo | - | - | - | - | - | base:209 | - |
| Fields | `field_id` | One2many | Chuẩn Odoo | True | - | _default_field_id | - | ir.model.fields | base:210 | - |
| Inherited models | `inherited_model_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_inherited_models` | ir.model | base:212 | - |
| Type | `state` | Selection | Chuẩn Odoo | - | True | manual | - | `manual` = Custom Object; `base` = Base Object | base:214 | - |
| Access | `access_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.model.access | base:215 | - |
| Record Rules | `rule_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.rule | base:216 | - |
| Transient Model | `transient` | Boolean | Chuẩn Odoo | - | - | - | - | - | base:217 | - |
| In Apps | `modules` | Char | Chuẩn Odoo | - | - | - | compute `_in_modules` | - | base:218 | - |
| Views | `view_ids` | One2many | Chuẩn Odoo | - | - | - | compute `_view_ids` | ir.ui.view | base:219 | - |
| Count (Incl. Archived) | `count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_count` | - | base:220 | - |
| - | `m2x_create_edit_option_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | m2x.create.edit.option | web_m2x_options_manager:10 | - |
| Allow Check Modify Master Data | `allow_modify_master_data` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_base:8 | - |
| Not Allow Modify Fields | `modify_field_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.model.fields | xb_base:9 | - |
| Modify Lines | `modify_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | master.data.modify.line | xb_base:10 | - |
| Restrict Attachment Deletion | `restrict_delete_attachment` | Selection | Tùy chỉnh Xboss | - | - | default | - | `RESTRICT_DELETE_ATTACH` | attachment_delete_restrict:17 | - |
| Attachment Deletion Domain | `delete_attachment_domain` | Char | Tùy chỉnh Xboss | - | - | - | - | - | attachment_delete_restrict:24 | - |
| Attachment Deletion Groups | `delete_attachment_group_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.groups | attachment_delete_restrict:28 | - |
| Attachment Deletion Users | `delete_attachment_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | attachment_delete_restrict:35 | - |
| Has Mail Thread | `is_mail_thread` | Boolean | Chuẩn Odoo | - | - | False | - | - | mail:12 | - |
| Has Mail Activity | `is_mail_activity` | Boolean | Chuẩn Odoo | - | - | False | - | - | mail:15 | - |
| Has Mail Blacklist | `is_mail_blacklist` | Boolean | Chuẩn Odoo | - | - | False | - | - | mail:18 | - |
| Abstract | `abstract` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | simplify_access_management:9 | - |
| - | `active_custom_tracking` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | tracking_manager:14 | - |
| - | `tracked_field_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_tracked_field_count` | - | tracking_manager:15 | - |
| - | `automatic_custom_tracking` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_automatic_custom_tracking` (lưu) | - | tracking_manager:16 | - |
| Domain | `automatic_custom_tracking_domain` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_automatic_custom_tracking_domain` (lưu) | - | tracking_manager:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allow_modify_master_data` | field_default | - | xb_base |
| `automatic_custom_tracking` | compute | ['active_custom_tracking'] | tracking_manager |
| `automatic_custom_tracking_domain` | compute | ['automatic_custom_tracking'] | tracking_manager |
| `count` | compute | - | base |
| `field_id` | field_default | _default_field_id | base |
| `inherited_model_ids` | compute | - | base |
| `is_mail_activity` | field_default | - | mail |
| `is_mail_blacklist` | field_default | - | mail |
| `is_mail_thread` | field_default | - | mail |
| `model` | field_default | x_ | base |
| `modules` | compute | - | base |
| `order` | field_default | id | base |
| `restrict_delete_attachment` | field_default | default | attachment_delete_restrict |
| `state` | field_default | manual | base |
| `tracked_field_count` | compute | ['field_id.custom_tracking'] | tracking_manager |
| `view_ids` | compute | - | base |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `inherited_model_ids` | `_inherited_models` | Không | - | base/models/ir_model.py:224 |
| `modules` | `_in_modules` | Không | - | base/models/ir_model.py:234 |
| `view_ids` | `_view_ids` | Không | - | base/models/ir_model.py:243 |
| `count` | `_compute_count` | Không | - | base/models/ir_model.py:248 |
| `tracked_field_count` | `_compute_tracked_field_count` | Không | field_id.custom_tracking | tracking_manager/models/ir_model.py:150 |
| `automatic_custom_tracking` | `_compute_automatic_custom_tracking` | Có | active_custom_tracking | tracking_manager/models/ir_model.py:96 |
| `automatic_custom_tracking_domain` | `_compute_automatic_custom_tracking_domain` | Có | automatic_custom_tracking | tracking_manager/models/ir_model.py:127 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_model_name` | model | The model name can only contain lowercase characters, digits, underscores and dots. | base/models/ir_model.py:258 |
| `_check_order` | order, field_id | -; Unable to order by %s: fields used for ordering must be present on the model and stored. | base/models/ir_model.py:266 |
| `_unlink_if_manual` | - | Model %r contains module data and cannot be removed. | base/models/ir_model.py:330 |
| SQL `obj_name_uniq` | unique (model) | Each model must have a unique name. | base/models/ir_model.py:193 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create a Menu | `%(act_menu_create)d` | action | - | base.group_no_one | - | base |
| Fill | `button_fill` | object | - | - | - | web_m2x_options_manager |
| Empty | `button_empty` | object | - | - | - | web_m2x_options_manager |
| Enable Check Modify Data | `action_enable_check_modify_data` | object | allow_modify_master_data | - | - | xb_base |
| Disable Check Modify Data | `action_disable_check_modify_data` | object | not allow_modify_master_data | - | - | xb_base |
| Update | `update_custom_tracking` | object | not automatic_custom_tracking | - | - | tracking_manager |
| - | `%(ir_model_fields_action)d` | action | not active_custom_tracking | - | - | tracking_manager |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:367 | Có | 4/2 | field_id | - | - | - | Field "Model" cannot be modified on models.; Field "Type" cannot be modified on models.; Field "Transient Model" cannot be modified on models. | - |
| 2 | mail | Chuẩn Odoo | models/ir_model.py:72 | Có | 0/1 | - | - | - | - | Only custom models can be modified.; Field "Mail Thread" cannot be changed to "False".; Field "Mail Activity" cannot be changed to "False".; Field "Mail Blacklist" cannot be changed to "False". | - |
| 3 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:154 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_model_definitions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bus | Chuẩn Odoo | models/ir_model.py:9 | Không | - | - | - | - | - | - | - |
| 2 | mail | Chuẩn Odoo | models/ir_model.py:119 | Có | 0/2 | - | - | - | - | - | - |

### `_instanciate`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:459 | Không | - | - | - | - | - | - | - |
| 2 | mail | Chuẩn Odoo | models/ir_model.py:101 | Có | 0/3 | - | - | - | - | - | - |

### `_reflect_model_params`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:408 | Không | - | - | - | - | - | - | - |
| 2 | mail | Chuẩn Odoo | models/ir_model.py:93 | Có | 0/4 | is_mail_activity, is_mail_blacklist, is_mail_thread | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:336 | Có | 9/2 | - | - | - | - | - | gọi _drop_table |
| 2 | mail | Chuẩn Odoo | models/ir_model.py:22 | Có | 10/0 | - | - | 6 | - | - | - |

### `_add_manual_models`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:483 | Không | - | - | - | 2 | - | - | gọi _instanciate |

### `_check_manual_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:479 | Không | - | - | - | - | - | The model name must start with 'x_'. | gọi _is_manual_name |

### `_check_model_name`
Decorator: `api.constrains('model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:258 | Không | - | - | - | - | - | The model name can only contain lowercase characters, digits, underscores and dots. | gọi _check_manual_name |

### `_check_order`
Decorator: `api.constrains('order', 'field_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:266 | Không | - | - | - | - | - | -; Unable to order by %s: fields used for ordering must be present on the model and stored. | - |

### `_compute_automatic_custom_tracking`
Decorator: `api.depends('active_custom_tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:96 | Không | - | automatic_custom_tracking | - | - | - | - | - |

### `_compute_automatic_custom_tracking_domain`
Decorator: `api.depends('automatic_custom_tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:127 | Không | - | automatic_custom_tracking_domain | - | - | - | - | gọi _default_automatic_custom_tracking_domain_rules |

### `_compute_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:248 | Không | - | count | - | 1 | - | - | - |

### `_compute_tracked_field_count`
Decorator: `api.depends('field_id.custom_tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:150 | Không | - | tracked_field_count | - | - | - | - | - |

### `_create_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:57 | Không | - | - | tạo ir.actions.act_window | - | - | - | - |

### `_create_menu_item`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:66 | Không | - | - | tạo ir.ui.menu | - | - | - | - |

### `_create_model_by_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:42 | Không | - | - | tạo ? | - | - | - | gọi _prepare_data_for_new_model,create |

### `_create_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:77 | Không | - | - | - | - | - | - | - |

### `_create_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:74 | Không | - | - | - | - | - | - | - |

### `_default_automatic_custom_tracking_domain_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:100 | Không | - | - | - | - | - | - | - |

### `_default_field_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:200 | Không | - | - | tạo ? | - | - | - | - |

### `_display_name_for`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/ir_model.py:29 | Không | - | - | - | - | 1 | - | - |

### `_drop_table`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:307 | Không | - | - | - | 2 | - | - | - |

### `_empty_m2x_create_edit_option`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web_m2x_options_manager | Tùy chỉnh Xboss | models/ir_model.py:23 | Không | - | - | - | - | - | - | - |

### `_fill_m2x_create_edit_option`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web_m2x_options_manager | Tùy chỉnh Xboss | models/ir_model.py:28 | Không | - | m2x_create_edit_option_ids | - | - | - | - | gọi write |

### `_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:294 | Không | - | - | - | - | 1 | - | gọi _get_id |

### `_get_custom_tracked_fields_per_model`
Decorator: `tools.ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:33 | Không | - | - | - | - | 1 | - | - |

### `_get_id`
Decorator: `tools.ormcache('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:302 | Không | - | - | - | 1 | - | - | - |

### `_get_model_tracked_by_o2m`
Decorator: `tools.ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:42 | Không | - | model.model | - | - | 1 | - | gọi _get_custom_tracked_fields_per_model |

### `_in_modules`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:234 | Không | - | modules | - | - | - | - | - |

### `_inherited_models`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:224 | Không | - | inherited_model_ids | - | - | - | - | - |

### `_is_manual_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:475 | Không | - | - | - | - | - | - | - |

### `_is_valid_for_model_selector`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/ir_model.py:37 | Không | - | - | - | - | - | - | - |

### `_onchange_restrict_delete_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | attachment_delete_restrict | Tùy chỉnh Xboss | models/ir_model.py:43 | Không | - | delete_attachment_domain, delete_attachment_group_ids, delete_attachment_user_ids | - | - | - | - | - |

### `_prepare_data_for_new_model`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:86 | Không | - | - | - | - | - | - | ref base.group_system |

### `_reflect_models`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:419 | Không | - | - | - | - | - | - | gọi _reflect_model_params |

### `_unlink_if_manual`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:330 | Không | - | - | - | - | - | Model %r contains module data and cannot be removed. | - |

### `_view_ids`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:243 | Không | - | view_ids | - | - | - | - | - |

### `action_disable_check_modify_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_base | Tùy chỉnh Xboss | models/ir_model.py:33 | Không | - | allow_modify_master_data | - | - | - | - | gọi write |

### `action_enable_check_modify_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_base | Tùy chỉnh Xboss | models/ir_model.py:12 | Không | - | modify_line_ids | tạo ? | - | - | - | gọi write |

### `button_empty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web_m2x_options_manager | Tùy chỉnh Xboss | models/ir_model.py:15 | Không | - | - | - | - | - | - | - |

### `button_fill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web_m2x_options_manager | Tùy chỉnh Xboss | models/ir_model.py:19 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:386 | Có | 0/3 | - | tạo ? | - | - | - | - |

### `create_new_model`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:30 | Không | - | - | - | - | - | - | gọi _create_model_by_template |

### `display_name_for`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/ir_model.py:11 | Không | - | - | - | - | - | - | gọi _display_name_for,_is_valid_for_model_selector |

### `get_available_models`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/ir_model.py:48 | Không | - | - | - | - | - | - | gọi _display_name_for,_is_valid_for_model_selector |

### `is_customizer_model_existing`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_studio | Tùy chỉnh Xboss | models/ir_model.py:81 | Không | - | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_model.py:400 | Không | - | - | tạo ? | - | - | - | gọi create |

### `name_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | simplify_access_management | Tùy chỉnh Xboss | models/ir_model.py:11 | Có | 0/2 | - | - | - | - | - | - |

### `update_custom_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tracking_manager | Tùy chỉnh Xboss | models/ir_model.py:140 | Không | - | custom_tracking | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_model_model | Models | - | - | {} | base |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| ir_model_model_menu | - | next_id_9 | - | base |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_ir_model_overview | Model Overview | qweb-pdf | base.report_irmodeloverview | - | base |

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
| `group_erp_manager` | RWCD | base |
| `base.group_user` | ---- | base |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_erp_manager` | Access Rights | group_user |
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | tracking_manager/models/ir_model.py:33 _get_custom_tracked_fields_per_model | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | tracking_manager/models/ir_model.py:42 _get_model_tracked_by_o2m | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_studio/models/ir_model.py:86 _prepare_data_for_new_model | Tham chiếu cứng: base.group_system |
| field_not_on_view | Thấp | simplify_access_management/models/ir_model.py:9 | Trường abstract không có trên view nào đã quét |
| overrides_core | Thông tin | tracking_manager/models/ir_model.py:154 write | Ghi đè hàm chuẩn Odoo |
