# Hồ sơ kỹ thuật: `action.approval.entry`

Mô tả: Action Approval Entry  
Loại: model  
Thuộc tính: _description=Action Approval Entry

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_web_approval | Tùy chỉnh Xboss | define | models/web_approval.py:672 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` (lưu) | - | xb_web_approval:682 | - |
| Approved/rejected by | `user_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda s: s._default_user_id() | - | res.users | xb_web_approval:683 | - |
| Approval Rule | `rule_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | action.approval.rule | xb_web_approval:686 | - |
| Model Name | `model` | Char | Tùy chỉnh Xboss | - | - | - | related `rule_id.model_name` | - | xb_web_approval:689 | - |
| Method | `method` | Char | Tùy chỉnh Xboss | - | - | - | related `rule_id.method` | - | xb_web_approval:690 | - |
| - | `action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `rule_id.action_id` | ir.actions.actions | xb_web_approval:691 | - |
| Record ID | `res_id` | Many2oneReference | Tùy chỉnh Xboss | True | - | - | - | - | xb_web_approval:692 | - |
| Reference | `reference` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_reference` | - | xb_web_approval:693 | - |
| Approved | `approved` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_approval:694 | - |
| Group | `group_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `rule_id.group_id` | res.groups | xb_web_approval:695 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `action_id` | related | rule_id.action_id | - |
| `group_id` | related | rule_id.group_id | - |
| `method` | related | rule_id.method | - |
| `model` | related | rule_id.model_name | - |
| `name` | compute | ['user_id', 'model', 'res_id'] | xb_web_approval |
| `reference` | compute | ['model', 'res_id'] | xb_web_approval |
| `user_id` | field_default | lambda s: s._default_user_id() | xb_web_approval |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | user_id, model, res_id | xb_web_approval/models/web_approval.py:705 |
| `reference` | `_compute_reference` | Không | model, res_id | xb_web_approval/models/web_approval.py:712 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `uniq_combination` | unique(rule_id,model,res_id) | A rule can only be approved/rejected once per record. | xb_web_approval/models/web_approval.py:672 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_name`
Decorator: `api.depends('user_id', 'model', 'res_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:705 | Không | - | name | - | - | - | - | - |

### `_compute_reference`
Decorator: `api.depends('model', 'res_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:712 | Không | - | reference | - | - | - | - | - |

### `_default_user_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:679 | Không | - | - | - | - | - | - | - |

### `_notify_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:727 | Không | - | - | - | - | - | - | message_post_with_source |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:717 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:699 | Không | - | - | - | 2 | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_approval | Tùy chỉnh Xboss | models/web_approval.py:722 | Có | 0/2 | - | - | - | - | - | gọi _notify_approval |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_approval_entry_action | Action Approval Entries | tree,form | - | - | xb_web_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_approval_entry | Action Approval Entries | base.next_id_2 | base.group_system | xb_web_approval |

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
| action_approval_entry_group_user_rule | Action Validation Entries: manage your own entries (user) | [('user_id', '=', user.id)] | ['base.group_user'] | - | xb_web_approval |
| action_approval_entry_group_system_rule | Action Validation Entries: manage all entries (admin) | [(1, '=', 1)] | ['base.group_system'] | - | xb_web_approval |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R-CD | xb_web_approval |
| `base.group_system` | R-CD | xb_web_approval |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_web_approval/models/web_approval.py:699 init | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:690 | Trường method không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:691 | Trường action_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:694 | Trường approved không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_approval/models/web_approval.py:695 | Trường group_id không có trên view nào đã quét |
