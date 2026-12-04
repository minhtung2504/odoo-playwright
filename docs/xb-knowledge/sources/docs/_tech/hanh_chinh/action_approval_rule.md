# Hồ sơ kỹ thuật: `action.approval.rule`

Mô tả: Action Approval Rule  
Loại: model  
Thuộc tính: _description=Action Approval Rule

## Số liệu

- Trường: 17 (Xboss 17, chuẩn bị sửa 0)
- Hàm: 25 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 8, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_web_approval | Tùy chỉnh Xboss | define | models/web_approval.py:17 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_web_approval:24 | - |
| Allowed Group | `group_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda s: s._default_group_id() | - | res.groups | xb_web_approval:25 | - |
| Model | `model_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | ir.model | xb_web_approval:27 | - |
| Method | `method` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:28 | - |
| Action | `action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.actions.actions | xb_web_approval:29 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:30 | - |
| Description | `message` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:31 | - |
| Responsible | `responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_web_approval:32 | - |
| Users to notify | `users_to_notify` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_web_approval:33 | - |
| - | `notification_order` | Selection | Tùy chỉnh Xboss | - | - | 1 | - | `1` = 1; `2` = 2; `3` = 3 | xb_web_approval:38 | - |
| Exclusive approval | `exclusive_user` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:43 | - |
| Model Name | `model_name` | Char | Tùy chỉnh Xboss | - | - | - | related `model_id.model` | - | xb_web_approval:48 | - |
| - | `domain` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:49 | - |
| Conditional Rule | `conditional` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_conditional` | - | xb_web_approval:50 | - |
| Can be approved | `can_validate` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_validate` | - | xb_web_approval:51 | - |
| Entries | `entry_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | action.approval.entry | xb_web_approval:54 | - |
| Number of Entries | `entries_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_entries_count` | - | xb_web_approval:55 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_web_approval |
| `can_validate` | compute | ['group_id', 'uid'] | xb_web_approval |
| `chart_id` | button_context | id | xb_web_approval %(action_approval_entry_action)d |
| `conditional` | compute | ['domain'] | xb_web_approval |
| `entries_count` | compute | ['entry_ids'] | xb_web_approval |
| `group_id` | field_default | lambda s: s._default_group_id() | xb_web_approval |
| `model_name` | related | model_id.model | - |
| `notification_order` | field_default | 1 | xb_web_approval |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `conditional` | `_compute_conditional` | Không | domain | xb_web_approval/models/web_approval.py:254 |
| `can_validate` | `_compute_can_validate` | Không | group_id, uid | xb_web_approval/models/web_approval.py:248 |
| `entries_count` | `_compute_entries_count` | Không | entry_ids | xb_web_approval/models/web_approval.py:259 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_group_xmlid` | group_id | Groups used in approval rules must have an external identifier. | xb_web_approval/models/web_approval.py:67 |
| `_check_model_method` | model_id, method | You just like to break things, don't you?; Private methods cannot be restricted (since they cannot be called remotely, this would be useless).; There is no method %s on the model %s (%s); For compatibility purpose with base_automation,approvals on 'create', 'write' and 'unlink' methods are forbidden. | xb_web_approval/models/web_approval.py:74 |
| `_constraint_user_has_group` | responsible_id, group_id | User is not a member of the selected group. | xb_web_approval/models/web_approval.py:235 |
| `_unlink_except_existing_entries` | - | Rules with existing entries cannot be deleted since it would delete existing approval entries. You should archive the rule instead. | xb_web_approval/models/web_approval.py:240 |
| SQL `method_or_action_together` | CHECK(method IS NULL OR action_id IS NULL) | A rule must apply to an action or a method (but not both). | xb_web_approval/models/web_approval.py:17 |
| SQL `method_or_action_not_null` | CHECK(method IS NOT NULL OR action_id IS NOT NULL) | A rule must apply to an action or a method. | xb_web_approval/models/web_approval.py:17 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(action_approval_entry_action)d` | action | - | - | - | xb_web_approval |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_group_xmlid`
Decorator: `api.constrains('group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:67 | Không | - | - | - | - | - | Groups used in approval rules must have an external identifier. | - |

### `_check_model_method`
Decorator: `api.constrains('model_id', 'method')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:74 | Không | - | - | - | - | - | You just like to break things, don't you?; Private methods cannot be restricted (since they cannot be called remotely, this would be useless).; There is no method %s on the model %s (%s); For compatib | - |

### `_clean_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:438 | Không | - | - | - | - | - | - | - |

### `_compute_can_validate`
Decorator: `api.depends('group_id')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:248 | Không | - | can_validate | - | - | - | - | - |

### `_compute_conditional`
Decorator: `api.depends('domain')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:254 | Không | - | conditional | - | - | - | - | - |

### `_compute_entries_count`
Decorator: `api.depends('entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:259 | Không | - | entries_count | - | - | - | - | - |

### `_constraint_user_has_group`
Decorator: `api.constrains('responsible_id', 'group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:235 | Không | - | - | - | - | - | User is not a member of the selected group. | - |

### `_create_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:606 | Không | - | - | tạo action.approval.request | - | 5 | - | activity_schedule; gọi _get_or_create_activity_type |

### `_default_group_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:21 | Không | - | - | - | - | - | - | ref base.group_user |

### `_get_or_create_activity_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:651 | Không | - | - | tạo mail.activity.type | - | 1 | - | ref xb_web_approval.mail_activity_data_approve |

### `_get_rule_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:427 | Không | - | - | - | - | - | - | - |

### `_register_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:121 | Không | - | - | - | - | - | Can't patch private methods.; Can't patch 'create', 'write' and 'unlink'. | mở ir.actions.client |

### `_set_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:323 | Không | - | - | tạo action.approval.entry | 1 | 2 | Only %s members can approve this rule.; This rule has already been approved/rejected.; -; - | gọi _clean_context,_get_rule_domain |

### `_unlink_except_existing_entries`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:240 | Không | - | - | - | - | - | Rules with existing entries cannot be deleted since it would delete existing approval entries. You should archive the rule instead. | - |

### `_unlink_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:666 | Không | - | - | - | - | - | - | - |

### `_unregister_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:204 | Không | - | - | - | - | - | - | - |

### `_update_registry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:113 | Không | - | - | - | - | - | - | gọi _register_hook,_unregister_hook |

### `check_approval`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:524 | Không | - | - | - | - | 2 | Approvals can only be done on a method or an action, not both. | gọi _clean_context,_get_rule_domain |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:108 | Có | 0/2 | - | tạo ? | - | - | - | gọi _update_registry |

### `create_rule`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:264 | Không | - | - | tạo ? | - | - | - | gọi create |

### `delete_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:292 | Không | - | - | - | - | 2 | You cannot cancel an approval you didn't set yourself.; No approval found for this rule, record and user combination. | - |

### `get_approval_spec`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:448 | Không | - | - | - | - | 2 | Approvals can only be done on a method or an action, not both. | gọi _clean_context,_get_rule_domain |

### `get_missing_approvals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:224 | Không | - | - | - | - | - | - | - |

### `set_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:273 | Không | - | - | - | - | - | - | gọi _set_approval |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:97 | Có | 2/2 | - | - | - | - | Rules with existing entries cannot be modified since it would break existing approval entries. You should archive the rule and create a new one instead. | gọi _update_registry |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_approval_rule_action | Action Approval Rules | tree,form | - | {'active_test': False} | xb_web_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_approval_rule | Action Approval Rules | base.next_id_2 | base.group_system | xb_web_approval |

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
| `base.group_system` | RWCD | xb_web_approval |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_web_approval/models/web_approval.py:323 _set_approval | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | xb_web_approval/models/web_approval.py:21 _default_group_id | Tham chiếu cứng: base.group_user |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:292 delete_approval | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:323 _set_approval | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:448 get_approval_spec | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:524 check_approval | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:606 _create_request | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | xb_web_approval/models/web_approval.py:651 _get_or_create_activity_type | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_web_approval/models/web_approval.py:651 _get_or_create_activity_type | Tham chiếu cứng: xb_web_approval.mail_activity_data_approve |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:50 | Trường conditional không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:51 | Trường can_validate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:54 | Trường entry_ids không có trên view nào đã quét |
