# Hồ sơ kỹ thuật: `planning.role`

Mô tả: Planning Role  
Loại: model  
Thuộc tính: _description=Planning Role, _order=sequence, _rec_name=name, _check_company_auto=True

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_planning | Tùy chỉnh Xboss | define | models/planning.py:2171 |
| xb_planning | Tùy chỉnh Xboss | extend | populate/planning_role.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_planning:2181 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_planning:2182 | - |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | _get_default_color | - | - | xb_planning:2183 | - |
| Resources | `resource_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | resource.resource | xb_planning:2184 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:2186 | - |
| Planning Slot Properties | `slot_properties_definition` | PropertiesDefinition | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:2187 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_planning:2188 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_planning |
| `color` | field_default | _get_default_color | xb_planning |
| `company_id` | field_default | lambda self: self.env.company | xb_planning |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_default_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2178 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | populate/planning_role.py:12 | Không | - | - | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_planning | Tùy chỉnh Xboss | models/planning.py:2191 | Có | 3/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| planning_action_roles | Roles | tree,kanban,form | - | - | xb_planning |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| planning_menu_settings_role | Roles | planning_menu_settings | xb_planning.group_planning_manager | xb_planning |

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
| planning_role_rule_multi_company | Planning Role multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_planning |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_planning |
| `xb_planning.group_planning_user` | R--- | xb_planning |
| `xb_planning.group_planning_manager` | RWCD | xb_planning |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_planning.group_planning_user` | User | base.group_user |
| `xb_planning.group_planning_manager` | Administrator | group_planning_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_planning/models/planning.py:2187 | Trường slot_properties_definition không có trên view nào đã quét |
