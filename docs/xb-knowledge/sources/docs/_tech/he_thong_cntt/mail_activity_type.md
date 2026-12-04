# Hồ sơ kỹ thuật: `mail.activity.type`

Mô tả: Activity Type  
Loại: model  
Thuộc tính: _description=Activity Type, _rec_name=name, _order=sequence, id

## Số liệu

- Trường: 24 (Xboss 1, chuẩn bị sửa 1)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| mail | Chuẩn Odoo | define | models/mail_activity_type.py:7 |
| xb_web_approval | Tùy chỉnh Xboss | extend | models/mail_activity_type.py:4 |
| xb_document_base | Tùy chỉnh Xboss | extend | models/mail_activity_type.py:4 |
| xb_sign | Tùy chỉnh Xboss | extend | models/mail_activity_type.py:7 |
| cc1_document | Tùy chỉnh Xboss | extend | models/mail_activity_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | mail:24 | - |
| Default Summary | `summary` | Char | Chuẩn Odoo | - | - | - | - | - | mail:25 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | mail:26 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | mail:27 | - |
| Schedule | `delay_count` | Integer | Chuẩn Odoo | - | - | 0 | - | - | mail:29 | - |
| Delay units | `delay_unit` | Selection | Chuẩn Odoo | True | - | days | - | `days` = days; `weeks` = weeks; `months` = months | mail:32 | - |
| - | `delay_label` | Char | Chuẩn Odoo | - | - | - | compute `_compute_delay_label` | - | mail:36 | - |
| Delay Type | `delay_from` | Selection | Chuẩn Odoo | True | - | previous_activity | - | `current_date` = after completion date; `previous_activity` = after previous activity deadline | mail:37 | - |
| Icon | `icon` | Char | Chuẩn Odoo | - | - | - | - | - | mail:40 | - |
| Decoration Type | `decoration_type` | Selection | Chuẩn Odoo | - | - | - | - | `warning` = Alert; `danger` = Error | mail:41 | - |
| Model | `res_model` | Selection | Chuẩn Odoo | - | - | - | - | `_get_model_selection` | mail:45 | - |
| Trigger | `triggered_next_type_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_triggered_next_type_id` (lưu) | mail.activity.type | mail:48 | - |
| Chaining Type | `chaining_type` | Selection | Chuẩn Odoo | True | - | suggest | - | `suggest` = Suggest Next Activity; `trigger` = Trigger Next Activity | mail:53 | - |
| Suggest | `suggested_next_type_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_suggested_next_type_ids` (lưu) | mail.activity.type | mail:56 | - |
| Preceding Activities | `previous_type_ids` | Many2many | Chuẩn Odoo | - | - | - | - | mail.activity.type | mail:61 | - |
| Action | `category` | Selection | Chuẩn bị ghi đè | - | - | default | - | `default` = None; `upload_file` = Upload Document; `phonecall` = Phonecall | mail:65 | xb_web_approval, xb_sign, cc1_document |
| Email templates | `mail_template_ids` | Many2many | Chuẩn Odoo | - | - | - | - | mail.template | mail:71 | - |
| Default User | `default_user_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | mail:72 | - |
| Default Note | `default_note` | Html | Chuẩn Odoo | - | - | - | - | - | mail:73 | - |
| Keep Done | `keep_done` | Boolean | Chuẩn Odoo | - | - | - | - | - | mail:74 | - |
| Initial model | `initial_res_model` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_initial_res_model` | `_get_model_selection` | mail:77 | - |
| Model has change | `res_model_change` | Boolean | Chuẩn Odoo | - | - | False | - | - | mail:79 | - |
| - | `workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | xb_document_base:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | mail |
| `category` | field_default | default | cc1_document |
| `chaining_type` | field_default | suggest | mail |
| `delay_count` | field_default | - | mail |
| `delay_from` | field_default | previous_activity | mail |
| `delay_label` | compute | ['delay_unit', 'delay_count'] | mail |
| `delay_unit` | field_default | days | mail |
| `initial_res_model` | compute | - | mail |
| `mail_template_ids` | onchange | ['res_model'] | mail _onchange_res_model |
| `res_model` | action_context | 'project.task' | project mail_activity_type_action_config_project_types |
| `res_model_change` | field_default | - | mail |
| `res_model_change` | onchange | ['res_model'] | mail _onchange_res_model |
| `sequence` | field_default | 10 | mail |
| `suggested_next_type_ids` | compute | ['chaining_type'] | mail |
| `triggered_next_type_id` | compute | ['chaining_type'] | mail |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_res_model` | res_model | mail_template_ids, res_model_change | mail/models/mail_activity_type.py:87 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `delay_label` | `_compute_delay_label` | Không | delay_unit, delay_count | mail/models/mail_activity_type.py:96 |
| `triggered_next_type_id` | `_compute_triggered_next_type_id` | Có | chaining_type | mail/models/mail_activity_type.py:116 |
| `suggested_next_type_ids` | `_compute_suggested_next_type_ids` | Có | chaining_type | mail/models/mail_activity_type.py:104 |
| `initial_res_model` | `_compute_initial_res_model` | Không | - | mail/models/mail_activity_type.py:91 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_activity_type_res_model` | res_model | - | mail/models/mail_activity_type.py:82 |
| `_unlink_except_master_data` | - | You cannot delete %(activity_names)s as it is required in various apps. | mail/models/mail_activity_type.py:151 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_activity_type_res_model`
Decorator: `api.constrains('res_model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:82 | Không | - | - | - | - | - | - | - |

### `_compute_delay_label`
Decorator: `api.depends('delay_unit', 'delay_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:96 | Không | - | delay_label | - | - | - | - | - |

### `_compute_initial_res_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:91 | Không | - | initial_res_model | - | - | - | - | - |

### `_compute_suggested_next_type_ids`
Decorator: `api.depends('chaining_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:104 | Không | - | suggested_next_type_ids | - | - | - | - | - |

### `_compute_triggered_next_type_id`
Decorator: `api.depends('chaining_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:116 | Không | - | triggered_next_type_id | - | - | - | - | - |

### `_get_model_info_by_xmlid`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:164 | Không | - | - | - | - | - | - | - |

### `_get_model_selection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:17 | Không | - | - | - | - | 1 | - | - |

### `_inverse_suggested_next_type_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:110 | Không | - | chaining_type | - | - | - | - | - |

### `_inverse_triggered_next_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:122 | Không | - | chaining_type | - | - | - | - | - |

### `_onchange_res_model`
Decorator: `api.onchange('res_model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:87 | Không | - | mail_template_ids, res_model_change | - | - | 1 | - | - |

### `_unlink_except_master_data`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:151 | Không | - | - | - | - | - | You cannot delete %(activity_names)s as it is required in various apps. | ref xml_id; gọi _get_model_info_by_xmlid |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/mail_activity_type.py:129 | Có | 1/0 | - | - | - | - | You cannot modify %(activities_names)s target model as they are are required in various apps. | ref xml_id; gọi _get_model_info_by_xmlid |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| mail_activity_type_action | Activity Types | tree,form | - | - | mail |
| mail_activity_type_action_config_project_types | Activity Types | tree,form | ['\|', ('res_model', '=', False), ('res_model', '=', 'project.task')] | {'default_res_model': 'project.task'} | project |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_mail_activity_type | - | mail.mail_menu_technical | - | mail |
| project_menu_config_activity_type | Activity Types | - | - | project |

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
| `base.group_user` | R--- | mail |
| `base.group_system` | RWCD | mail |
| `project.group_project_manager` | RWCD | project |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_document_base/models/mail_activity_type.py:8 | Trường workspace_id không có trên view nào đã quét |
