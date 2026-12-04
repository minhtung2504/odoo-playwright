# Hồ sơ kỹ thuật: `project.role`

Mô tả: Project Role  
Loại: model  
Thuộc tính: _description=Project Role, _parent_name=parent_id, _parent_store=True, _rec_name=complete_name, _order=complete_name

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| project_role | Tùy chỉnh Xboss | define | models/project_role.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | project_role:17 | - |
| - | `parent_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | project_role:20 | - |
| Parent Role | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.role | project_role:21 | - |
| Child Roles | `child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.role | project_role:27 | - |
| - | `complete_name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_complete_name` (lưu) | - | project_role:33 | - |
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | project_role:36 | - |
| - | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | project_role:40 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | project_role:43 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | project_role |
| `company_id` | field_default | lambda self: self.env.company | project_role |
| `complete_name` | compute | ['name', 'parent_id.complete_name'] | project_role |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `complete_name` | `_compute_complete_name` | Có | name, parent_id.complete_name | project_role/models/project_role.py:79 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_name` | name | Role "%s" conflicts with another role due to same name. | project_role/models/project_role.py:64 |
| `_check_active` | active | Please activate first parent role %s | project_role/models/project_role.py:90 |
| SQL `name_company_uniq` | UNIQUE (name, company_id) | Role with such name already exists in the company! | project_role/models/project_role.py:9 |
| SQL `name_nocompany_uniq` | EXCLUDE (name WITH =) WHERE (    company_id IS NULL) | Shared role with such name already exists! | project_role/models/project_role.py:9 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_active`
Decorator: `api.constrains('active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_role.py:90 | Không | - | - | - | - | - | Please activate first parent role %s | - |

### `_check_name`
Decorator: `api.constrains('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_role.py:64 | Không | - | - | - | - | - | Role "%s" conflicts with another role due to same name. | - |

### `_compute_complete_name`
Decorator: `api.depends('name', 'parent_id.complete_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_role.py:79 | Không | - | complete_name | - | - | - | - | - |

### `can_assign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_role.py:103 | Không | - | - | - | - | - | - | - |

### `get_available_roles`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_role | Tùy chỉnh Xboss | models/project_role.py:109 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| company_project_roles_action | Project Roles | tree,form | - | - | project_role |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| project_menu_config_roles | - | project.menu_project_config | - | project_role |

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
| project_role_comp_rule | Project Role multi-company | ['\|',('company_id','=',False),('company_id','child_of',[user.company_id.id])] | - | - | project_role |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | project_role |
| `project.group_project_user` | R--- | project_role |
| `base.group_system` | RWCD | project_role |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | project_role/models/project_role.py:20 | Trường parent_path không có trên view nào đã quét |
| field_not_on_view | Thấp | project_role/models/project_role.py:27 | Trường child_ids không có trên view nào đã quét |
