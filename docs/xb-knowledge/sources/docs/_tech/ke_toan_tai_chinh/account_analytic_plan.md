# Hồ sơ kỹ thuật: `account.analytic.plan`

Mô tả: Analytic Plans  
Loại: model  
Thuộc tính: _description=Analytic Plans, _parent_store=True, _rec_name=complete_name, _order=sequence asc, id

## Số liệu

- Trường: 15 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 29 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 4, 'Trung bình': 3, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| analytic | Chuẩn Odoo | define | models/analytic_plan.py:11 |
| xb_analytic | Tùy chỉnh Xboss | extend | models/account_analytic_plan.py:49 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_analytic_plan.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | analytic:21 | - |
| Description | `description` | Text | Chuẩn Odoo | - | - | - | - | - | analytic:26 | - |
| Parent | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.analytic.plan | analytic:27 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | analytic:34 | - |
| - | `root_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_root_id` | account.analytic.plan | analytic:38 | - |
| Childrens | `children_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.plan | analytic:42 | - |
| Children Plans Count | `children_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_children_count` | - | analytic:47 | - |
| Complete Name | `complete_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_complete_name` (lưu) | - | analytic:51 | - |
| Accounts | `account_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.account | analytic:57 | - |
| Analytic Accounts Count | `account_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_analytic_account_count` | - | analytic:62 | - |
| All Analytic Accounts Count | `all_account_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_all_analytic_account_count` | - | analytic:66 | - |
| Color | `color` | Integer | Chuẩn Odoo | - | - | _default_color | - | - | analytic:70 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | analytic:74 | - |
| Default Applicability | `default_applicability` | Selection | Chuẩn Odoo | True | False | optional | - | `optional` = Optional; `mandatory` = Mandatory; `unavailable` = Unavailable | analytic:76 | - |
| Applicability | `applicability_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.applicability | analytic:88 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_count` | compute | ['account_ids'] | analytic |
| `all_account_count` | compute | ['account_ids', 'children_ids'] | analytic |
| `children_count` | compute | ['children_ids'] | analytic |
| `color` | field_default | _default_color | analytic |
| `complete_name` | compute | ['name', 'parent_id.complete_name'] | analytic |
| `default_applicability` | field_default | optional | analytic |
| `root_id` | compute | ['parent_id', 'parent_path'] | analytic |
| `sequence` | field_default | 10 | analytic |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_parent_id` | parent_id | - | analytic/models/analytic_plan.py:178 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `root_id` | `_compute_root_id` | Không | parent_id, parent_path | analytic/models/analytic_plan.py:131 |
| `children_count` | `_compute_children_count` | Không | children_ids | analytic/models/analytic_plan.py:173 |
| `complete_name` | `_compute_complete_name` | Có | name, parent_id.complete_name | analytic/models/analytic_plan.py:136 |
| `account_count` | `_compute_analytic_account_count` | Không | account_ids | analytic/models/analytic_plan.py:144 |
| `all_account_count` | `_compute_all_analytic_account_count` | Không | account_ids, children_ids | analytic/models/analytic_plan.py:149 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_view_children_plans` | object | - | - | - | analytic |
| - | `action_view_analytical_accounts` | object | - | - | - | analytic |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_sync_all_plan_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/account_analytic_plan.py:52 | Không | - | - | - | - | - | - | gọi _sync_plan_column |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_analytic_plan.py:8 | Có | 0/2 | - | - | - | - | - | gọi _sync_plan_column_enforce |

### `__get_all_plans`
Decorator: `ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:106 | Không | - | - | - | - | 2 | A 'Project' plan needs to exist and its id needs to be set as `analytic.project_plan` in the system variables | - |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:95 | Có | 0/2 | - | - | - | - | - | - |

### `_column_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:121 | Không | - | - | - | - | - | - | - |

### `_column_name_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_analytic_plan.py:53 | Không | - | - | - | - | - | - | - |

### `_compute_all_analytic_account_count`
Decorator: `api.depends('account_ids', 'children_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:149 | Không | - | all_account_count | - | 1 | - | - | - |

### `_compute_analytic_account_count`
Decorator: `api.depends('account_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:144 | Không | - | account_count | - | - | - | - | - |

### `_compute_children_count`
Decorator: `api.depends('children_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:173 | Không | - | children_count | - | - | - | - | - |

### `_compute_complete_name`
Decorator: `api.depends('name', 'parent_id.complete_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:136 | Không | - | complete_name | - | - | - | - | - |

### `_compute_root_id`
Decorator: `api.depends('parent_id', 'parent_path')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:131 | Không | - | root_id | - | - | 1 | - | - |

### `_default_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:18 | Không | - | - | - | - | - | - | - |

### `_find_plan_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:259 | Không | - | - | - | - | 1 | - | - |

### `_find_plan_column_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_analytic_plan.py:42 | Không | - | - | - | - | 1 | - | - |

### `_get_all_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:113 | Không | - | - | - | - | - | - | gọi __get_all_plans |

### `_get_applicability`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:233 | Không | - | - | - | - | - | - | - |

### `_get_department_plan`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/account_analytic_plan.py:62 | Không | - | - | - | - | - | - | gọi _get_plan_from_param |

### `_get_plan_from_param`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/account_analytic_plan.py:58 | Không | - | - | - | - | 1 | - | - |

### `_inverse_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:124 | Không | - | - | - | - | - | - | gọi _sync_plan_column |

### `_inverse_parent_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:127 | Không | - | - | - | - | - | - | gọi _sync_plan_column |

### `_onchange_parent_id`
Decorator: `api.onchange('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:178 | Không | - | - | - | - | - | You cannot add a parent to the base plan '%s' | gọi _get_all_plans |

### `_strict_column_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:116 | Không | - | - | - | - | - | - | gọi _get_all_plans |

### `_strict_column_name_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_analytic_plan.py:48 | Không | - | - | - | - | - | - | gọi _get_all_plans |

### `_sync_plan_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:265 | Không | - | index | tạo ir.model.fields | - | 1 | - | - |

### `_sync_plan_column_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_analytic_plan.py:14 | Không | - | - | tạo ir.model.fields | - | 1 | - | - |

### `action_view_analytical_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:183 | Không | - | - | - | - | - | - | - |

### `action_view_children_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:194 | Không | - | - | - | - | - | - | - |

### `get_relevant_plans`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:207 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:254 | Có | 1/0 | - | - | - | - | - | gọi _find_plan_column |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:293 | Có | 3/2 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_analytic | models/account_analytic_plan.py:45 | `PlanOriginal` | `_sync_plan_column` | `_sync_plan_column` | account.analytic.plan |
| xb_analytic | models/account_analytic_plan.py:46 | `PlanOriginal` | `_find_plan_column` | `_find_plan_column` | account.analytic.plan |
| xb_analytic | models/account_analytic_plan.py:73 | `PlanOriginal` | `_inverse_name` | `_inverse_name` | account.analytic.plan |
| xb_analytic | models/account_analytic_plan.py:74 | `PlanOriginal` | `_inverse_parent_id` | `_inverse_parent_id` | account.analytic.plan |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_analytic_plan_action | Analytic Plans | tree,form | [('parent_id', '=', False)] | - | analytic |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| account_analytic_plan_menu | Analytic Plans | - | analytic.group_analytic_accounting | account |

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
| `group_analytic_accounting` | RWCD | analytic |
| `account.group_account_user` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `analytic.group_analytic_accounting` | Analytic Accounting | - |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| monkey_patch | Cao | xb_analytic/models/account_analytic_plan.py:45 | Gán thay hàm PlanOriginal._sync_plan_column = _sync_plan_column: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_analytic/models/account_analytic_plan.py:46 | Gán thay hàm PlanOriginal._find_plan_column = _find_plan_column: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_analytic/models/account_analytic_plan.py:73 | Gán thay hàm PlanOriginal._inverse_name = _inverse_name: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_analytic/models/account_analytic_plan.py:74 | Gán thay hàm PlanOriginal._inverse_parent_id = _inverse_parent_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_analytic/models/account_analytic_plan.py:58 _get_plan_from_param | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_analytic_plan.py:14 _sync_plan_column_enforce | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_analytic_plan.py:42 _find_plan_column_enforce | Chạy quyền hệ thống (1 chỗ) |
