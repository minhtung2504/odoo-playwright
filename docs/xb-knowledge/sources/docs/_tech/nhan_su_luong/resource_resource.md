# Hồ sơ kỹ thuật: `resource.resource`

Mô tả: Resources  
Loại: model  
Thuộc tính: _description=Resources, _order=name

## Số liệu

- Trường: 13 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 18 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 1, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| resource | Chuẩn Odoo | define | models/resource_resource.py:14 |
| hr | Chuẩn Odoo | extend | models/resource.py:7 |
| hr_contract | Chuẩn Odoo | extend | models/resource_resource.py:10 |
| xb_planning | Tùy chỉnh Xboss | extend | models/resource_resource.py:8 |
| xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | extend | models/resource_resource.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | resource:27 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | resource:28 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | resource:31 | - |
| Type | `resource_type` | Selection | Chuẩn Odoo | True | - | user | - | `user` = Human; `material` = Material | resource:32 | - |
| User | `user_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | resource:36 | hr |
| Efficiency Factor | `time_efficiency` | Float | Chuẩn Odoo | True | - | 100 | - | - | resource:37 | - |
| Working Time | `calendar_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company.resource_calendar_id | - | resource.calendar | resource:40 | - |
| Timezone | `tz` | Selection | Chuẩn Odoo | True | - | lambda self: self._context.get('tz') or self.env.user.tz or 'UTC' | - | `_tz_get` | resource:44 | - |
| - | `employee_id` | One2many | Chuẩn Odoo | - | - | - | - | hr.employee | hr:11 | - |
| - | `color` | Integer | Tùy chỉnh Xboss | - | - | _default_color | - | - | xb_planning:14 | - |
| - | `avatar_128` | Image | Tùy chỉnh Xboss | - | - | - | compute `_compute_avatar_128` | - | xb_planning:15 | - |
| Roles | `role_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_role_ids` (lưu) | planning.role | xb_planning:16 | - |
| Default Role | `default_role_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_default_role_id` (lưu) | planning.role | xb_planning:19 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | resource |
| `avatar_128` | compute | ['employee_id'] | xb_planning |
| `calendar_id` | field_default | lambda self: self.env.company.resource_calendar_id | resource |
| `calendar_id` | default_get | - | resource |
| `calendar_id` | create_override | - | resource |
| `calendar_id` | action_context | active_id | resource resource_resource_action_from_calendar |
| `calendar_id` | onchange | ['company_id'] | resource _onchange_company_id |
| `color` | field_default | _default_color | xb_planning |
| `company_id` | field_default | lambda self: self.env.company | resource |
| `default_role_id` | compute | ['role_ids'] | xb_planning |
| `resource_type` | field_default | user | resource |
| `resource_type` | action_context | 'material' | xb_planning planning_action_resources |
| `role_ids` | compute | ['default_role_id'] | xb_planning |
| `time_efficiency` | field_default | 100 | resource |
| `tz` | field_default | lambda self: self._context.get('tz') or self.env.user.tz or 'UTC' | resource |
| `tz` | create_override | - | resource |
| `tz` | onchange | ['user_id'] | resource _onchange_user_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_company_id` | company_id | calendar_id | resource/models/resource_resource.py:86 |
| `_onchange_user_id` | user_id | tz | resource/models/resource_resource.py:91 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `avatar_128` | `_compute_avatar_128` | Không | employee_id | xb_planning/models/resource_resource.py:25 |
| `role_ids` | `_compute_role_ids` | Có | default_role_id | xb_planning/models/resource_resource.py:48 |
| `default_role_id` | `_compute_default_role_id` | Có | role_ids | xb_planning/models/resource_resource.py:41 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `check_time_efficiency` | CHECK(time_efficiency>0) | Time efficiency must be strictly positive | resource/models/resource_resource.py:14 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_calendars_validity_within_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:153 | Không | - | - | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | models/resource_resource.py:13 | Có | 1/12 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:53 | Có | 1/0 | calendar_id, tz | tạo ? | - | - | - | - |
| 2 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:64 | Có | 0/2 | - | tạo ?; tạo hr.employee | - | 1 | - | ghi đè chuẩn |

### `_adjust_to_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:99 | Không | - | resource | - | - | - | - | - |

### `_compute_avatar_128`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:25 | Không | - | avatar_128 | - | - | - | - | - |

### `_compute_default_role_id`
Decorator: `api.depends('role_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:41 | Không | - | default_role_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('employee_id')`, `api.depends_context('show_job_title')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:78 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_role_ids`
Decorator: `api.depends('default_role_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:48 | Không | - | role_ids | - | - | - | - | - |

### `_default_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:11 | Không | - | - | - | - | - | - | - |

### `_get_unavailable_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:134 | Không | - | - | - | - | - | - | - |

### `_get_valid_work_intervals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:171 | Không | - | - | - | - | 1 | - | - |

### `_get_work_interval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:95 | Không | - | - | - | - | - | - | gọi _adjust_to_calendar |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:86 | Không | - | calendar_id | - | - | - | - | - |

### `_onchange_user_id`
Decorator: `api.onchange('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:91 | Không | - | tz | - | - | - | - | - |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:84 | Có | 0/4 | - | - | - | 1 | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:66 | Có | 3/0 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:20 | Có | 0/2 | calendar_id | - | - | - | - | - |

### `get_formview_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/resource_resource.py:58 | Có | 1/0 | - | - | - | - | - | ref xb_planning.resource_resource_with_employee_form_view_inherit |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/resource_resource.py:74 | Có | 2/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_resource_resource_tree | Resources | tree,form | - | {} | resource |
| resource_resource_action_from_calendar | Resources | tree,form | - | {             'default_calendar_id': active_id,             'search_default_calendar_id': active_id} | resource |
| planning_action_resources | Materials | tree,kanban,form | [('resource_type', '=', 'material')] | {'default_resource_type': 'material'} | xb_planning |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_resource_resource | - | menu_resource_config | - | resource |
| planning_menu_settings_resource | Materials | planning_menu_settings | xb_planning.group_planning_manager | xb_planning |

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
| resource_resource_multi_company | resource.resource multi-company | [('company_id', 'in', company_ids + [False])] | - | - | resource |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_system` | R--- | resource |
| `base.group_user` | R--- | resource |
| `group_hr_user` | RWCD | hr |
| `hr.group_hr_manager` | RWCD | hr_contract |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_planning/models/resource_resource.py:64 create | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_planning/models/resource_resource.py:58 get_formview_id | Tham chiếu cứng: xb_planning.resource_resource_with_employee_form_view_inherit |
| sudo | Trung bình | xb_planning/models/resource_resource.py:84 action_archive | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_planning/models/resource_resource.py:15 | Trường avatar_128 không có trên view nào đã quét |
| overrides_core | Thông tin | xb_planning/models/resource_resource.py:64 create | Ghi đè hàm chuẩn Odoo |
