# Hồ sơ kỹ thuật: `maintenance.equipment`

Mô tả: Maintenance Equipment  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `maintenance.mixin`  
Thuộc tính: _description=Maintenance Equipment, _check_company_auto=True

## Số liệu

- Trường: 35 (Xboss 16, chuẩn bị sửa 6)
- Hàm: 22 (ghi đè hàm chuẩn 1, ghi đè không gọi super 1)
- Nút: 4 (Xboss 3); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| maintenance | Chuẩn Odoo | define | models/maintenance.py:121 |
| hr_maintenance | Chuẩn Odoo | extend | models/equipment.py:6 |
| xb_hr_maintenance | Tùy chỉnh Xboss | extend | models/equipment.py:12 |
| xb_equipment_allocation | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:7 |
| xb_maintenance_approval | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:10 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:4 |
| asset_mro_maintenance_management | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:6 |
| job_equipments_maintenance_request | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:6 |
| xb_stock_asset_equipment | Tùy chỉnh Xboss | extend | models/maintenance_equipment.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Equipment Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | maintenance:149 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | maintenance:150 | - |
| Owner | `owner_user_id` | Many2one | Chuẩn bị ghi đè | - | True | - | compute `_compute_owner` (lưu) | res.users | maintenance:151 | hr_maintenance, xb_equipment_allocation |
| Equipment Category | `category_id` | Many2one | Chuẩn Odoo | - | - | - | - | maintenance.equipment.category | maintenance:152 | - |
| Vendor | `partner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | maintenance:154 | - |
| Vendor Reference | `partner_ref` | Char | Chuẩn Odoo | - | - | - | - | - | maintenance:155 | - |
| Location | `location` | Char | Chuẩn Odoo | - | - | - | - | - | maintenance:156 | - |
| Model | `model` | Char | Chuẩn Odoo | - | - | - | - | - | maintenance:157 | - |
| Serial Number | `serial_no` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_serial_no` (lưu) | - | maintenance:158 | xb_stock_equipment |
| Assigned Date | `assign_date` | Date | Chuẩn bị ghi đè | - | True | - | compute `_compute_equipment_assign` (lưu) | - | maintenance:159 | hr_maintenance, xb_equipment_allocation |
| Cost | `cost` | Float | Chuẩn Odoo | - | - | - | - | - | maintenance:160 | - |
| Note | `note` | Html | Chuẩn Odoo | - | - | - | - | - | maintenance:161 | - |
| Warranty Expiration Date | `warranty_date` | Date | Chuẩn Odoo | - | - | - | - | - | maintenance:162 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | maintenance:163 | - |
| Scrap Date | `scrap_date` | Date | Chuẩn Odoo | - | - | - | - | - | maintenance:164 | - |
| - | `maintenance_ids` | One2many | Chuẩn Odoo | - | - | - | - | maintenance.request | maintenance:165 | - |
| Assigned Employee | `employee_id` | Many2one | Chuẩn bị ghi đè | - | True | - | compute `_compute_equipment_assign` (lưu) | hr.employee | hr_maintenance:9 | xb_equipment_allocation |
| Assigned Department | `department_id` | Many2one | Chuẩn bị ghi đè | - | True | - | compute `_compute_equipment_assign` (lưu) | hr.department | hr_maintenance:11 | xb_equipment_allocation |
| Used By | `equipment_assign_to` | Selection | Chuẩn bị ghi đè | True | True | employee | - | `department` = Department; `employee` = Employee; `other` = Other | hr_maintenance:13 | xb_equipment_allocation |
| - | `status` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_status` (lưu) | `available` = Available; `allocated` = Allocated; `scrapped` = Scrapped | xb_hr_maintenance:15 | - |
| - | `returnable` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_returnable` | - | xb_hr_maintenance:22 | - |
| - | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_maintenance:23 | - |
| - | `last_allocate_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_last_allocate_id` (lưu) | equipment.allocation | xb_equipment_allocation:18 | - |
| Allocations | `allocation_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | equipment.allocation | xb_equipment_allocation:20 | - |
| Allocations Count | `allocation_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_allocation_count` | - | xb_equipment_allocation:25 | - |
| Logistics Serial Number | `lot_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.lot | xb_stock_equipment:7 | - |
| Created from Stock Lot | `created_from_stock_lot` | Boolean | Tùy chỉnh Xboss | - | True | False | - | - | xb_stock_equipment:12 | - |
| Associated Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `lot_id.product_id` | - | xb_stock_equipment:16 | - |
| Current Stock Location | `current_stock_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_current_stock_location_id` (lưu) | stock.location | xb_stock_equipment:23 | - |
| Move History | `stock_move_lines` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.move.line | xb_stock_equipment:28 | - |
| Move History Count | `history_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_history_count` | - | xb_stock_equipment:29 | - |
| Equipment Checklist | `equipment_checklist_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | equipment.checklist | asset_mro_maintenance_management:9 | - |
| Maintenance Planned Material | `material_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.planned.material | asset_mro_maintenance_management:13 | - |
| Job Order | `custom_equipment_job_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.task | job_equipments_maintenance_request:9 | - |
| Asset Status | `asset_status` | Selection | Tùy chỉnh Xboss | - | True | - | - | `draft` = Draft; `open` = Running; `stock_in` = Stock-In; `sold` = Sold; `disposed` = Disposed; `close` = Close | xb_stock_asset_equipment:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | maintenance |
| `allocation_count` | compute | ['allocation_ids'] | xb_equipment_allocation |
| `assign_date` | compute | ['equipment_assign_to'] | hr_maintenance |
| `category_id` | action_context | active_id | maintenance hr_equipment_action_from_category_form |
| `code` | create_override | - | xb_hr_maintenance |
| `company_id` | button_context | company_id | maintenance %(hr_equipment_request_action_from_equipment)d |
| `company_id` | button_context | company_id | xb_equipment_allocation %(hr_equipment_allocation_request_action_from_equipment)d |
| `created_from_stock_lot` | field_default | - | xb_stock_equipment |
| `current_stock_location_id` | compute | ['lot_id', 'lot_id.quant_ids.quantity'] | xb_stock_equipment |
| `department_id` | compute | ['equipment_assign_to'] | hr_maintenance |
| `employee_id` | compute | ['equipment_assign_to'] | hr_maintenance |
| `equipment_assign_to` | field_default | employee | xb_equipment_allocation |
| `history_count` | compute | ['stock_move_lines'] | xb_stock_equipment |
| `last_allocate_id` | compute | ['allocation_ids', 'allocation_ids.request_status'] | xb_equipment_allocation |
| `maintenance_team_id` | button_context | maintenance_team_id | maintenance %(hr_equipment_request_action_from_equipment)d |
| `owner_user_id` | compute | ['employee_id', 'department_id', 'equipment_assign_to'] | hr_maintenance |
| `product_id` | related | lot_id.product_id | - |
| `returnable` | compute | ['equipment_assign_to', 'employee_id', 'department_id'] | xb_hr_maintenance |
| `serial_no` | compute | ['lot_id'] | xb_stock_equipment |
| `status` | compute | ['scrap_date', 'employee_id', 'department_id'] | xb_hr_maintenance |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_category_id` | category_id | - | maintenance/models/maintenance.py:168 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `owner_user_id` | `_compute_owner` | Có | employee_id, department_id, equipment_assign_to | hr_maintenance/models/equipment.py:22 |
| `serial_no` | `_compute_serial_no` | Có | lot_id | xb_stock_equipment/models/maintenance_equipment.py:39 |
| `assign_date` | `_compute_equipment_assign` | Có | equipment_assign_to | hr_maintenance/models/equipment.py:31 |
| `employee_id` | `_compute_equipment_assign` | Có | equipment_assign_to | hr_maintenance/models/equipment.py:31 |
| `department_id` | `_compute_equipment_assign` | Có | equipment_assign_to | hr_maintenance/models/equipment.py:31 |
| `status` | `_compute_status` | Có | scrap_date, employee_id, department_id | xb_hr_maintenance/models/equipment.py:30 |
| `returnable` | `_compute_returnable` | Không | equipment_assign_to, employee_id, department_id | xb_hr_maintenance/models/equipment.py:40 |
| `last_allocate_id` | `_compute_last_allocate_id` | Có | allocation_ids, allocation_ids.request_status | xb_equipment_allocation/models/maintenance_equipment.py:37 |
| `allocation_count` | `_compute_allocation_count` | Không | allocation_ids | xb_equipment_allocation/models/maintenance_equipment.py:31 |
| `current_stock_location_id` | `_compute_current_stock_location_id` | Có | lot_id, lot_id.quant_ids.quantity | xb_stock_equipment/models/maintenance_equipment.py:47 |
| `history_count` | `_compute_history_count` | Không | stock_move_lines | xb_stock_equipment/models/maintenance_equipment.py:34 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `serial_no` | unique(serial_no) | Another asset already exists with this serial number! | maintenance/models/maintenance.py:121 |
| SQL `unique_equipment_code` | unique(code) | Equipment code must be unique | xb_hr_maintenance/models/equipment.py:12 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(hr_equipment_request_action_from_equipment)d` | action | - | - | - | maintenance |
| Return | `action_return` | object | not returnable | - | - | xb_hr_maintenance |
| - | `%(hr_equipment_allocation_request_action_from_equipment)d` | action | - | - | - | xb_equipment_allocation |
| - | `%(hr_equipment_request_stock_move_from_equipment)d` | action | - | - | - | xb_stock_equipment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:176 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 2 | hr_maintenance | Chuẩn Odoo | models/equipment.py:45 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 3 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:54 | Có | 1/0 | code | tạo ? | - | - | - | ghi đè chuẩn; gọi _get_random_code_strings |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:127 | Có | 2/0 | - | - | - | - | - | ref maintenance.mt_mat_assign |
| 2 | hr_maintenance | Chuẩn Odoo | models/equipment.py:73 | Có | 2/0 | - | - | - | - | - | ref maintenance.mt_mat_assign |

### `action_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:50 | Không | - | - | - | - | - | - | gọi _return_equipment |
| 2 | xb_equipment_allocation | Tùy chỉnh Xboss | models/maintenance_equipment.py:42 | Không | - | - | - | - | - | -; No allocation found for this equipment. | **ghi đè không super** |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:183 | Có | 1/0 | - | - | - | - | - | - |
| 2 | hr_maintenance | Chuẩn Odoo | models/equipment.py:58 | Có | 4/0 | - | - | - | - | - | - |

### `_compute_allocation_count`
Decorator: `api.depends('allocation_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/maintenance_equipment.py:31 | Không | - | allocation_count | - | - | - | - | - |

### `_compute_current_stock_location_id`
Decorator: `api.depends('lot_id', 'lot_id.quant_ids.quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/maintenance_equipment.py:47 | Không | - | current_stock_location_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('serial_no')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:134 | Không | - | - | - | - | - | - | - |

### `_compute_equipment_assign`
Decorator: `api.depends('equipment_assign_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_maintenance | Chuẩn Odoo | models/equipment.py:31 | Không | - | assign_date, department_id, employee_id | - | - | - | - | - |

### `_compute_history_count`
Decorator: `api.depends('stock_move_lines')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/maintenance_equipment.py:34 | Không | - | history_count | - | - | - | - | - |

### `_compute_last_allocate_id`
Decorator: `api.depends('allocation_ids', 'allocation_ids.request_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/maintenance_equipment.py:37 | Không | - | last_allocate_id | - | - | - | - | - |

### `_compute_owner`
Decorator: `api.depends('employee_id', 'department_id', 'equipment_assign_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_maintenance | Chuẩn Odoo | models/equipment.py:22 | Không | - | owner_user_id | - | - | - | - | - |

### `_compute_returnable`
Decorator: `api.depends('equipment_assign_to', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:40 | Không | - | returnable | - | - | - | - | - |

### `_compute_serial_no`
Decorator: `api.depends('lot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/maintenance_equipment.py:39 | Không | - | serial_no | - | - | - | - | - |

### `_compute_status`
Decorator: `api.depends('scrap_date', 'employee_id', 'department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:30 | Không | - | status | - | - | - | - | - |

### `_get_equipment_detail_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:71 | Không | - | - | - | - | - | - | - |

### `_get_random_code_strings`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:76 | Không | - | - | - | - | - | - | - |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:142 | Có | 3/0 | - | - | - | - | - | - |

### `_onchange_category_id`
Decorator: `api.onchange('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:168 | Không | - | - | - | - | - | - | - |

### `_prepare_equipment_assignment_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/maintenance_equipment.py:12 | Không | - | asset_status | - | - | - | - | - |

### `_qr_code_image_base64`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:60 | Không | - | - | - | - | - | - | gọi _get_equipment_detail_link |

### `_read_group_category_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:189 | Không | - | - | - | - | - | - | - |

### `_return_equipment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_maintenance | Tùy chỉnh Xboss | models/equipment.py:47 | Không | - | department_id, employee_id | - | - | - | - | gọi write |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_equipment_action | Equipment | kanban,tree,form | - | - | maintenance |
| hr_equipment_action_from_category_form | Equipment | kanban,tree,form | - | {             'search_default_category_id': [active_id],             'default_category_id': active_id,         } | maintenance |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_equipment_form | Equipment | menu_maintenance_title | group_equipment_manager,base.group_user | maintenance |
| menu_job_cost_maintenance_equipment | Maintenance Equipments | menu_job_maintenance | - | job_equipments_maintenance_request |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_maintenance_equipment_qr_code | QR Code | qweb-pdf | xb_hr_maintenance.report_maintenance_equipment_qr_code | - | xb_hr_maintenance |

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
| equipment_rule_user | Users are allowed to access equipment they follow | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | - | maintenance |
| equipment_rule_admin_user | Equipment administrator | [(1, '=', 1)] | ['group_equipment_manager'] | - | maintenance |
| maintenance_equipment_comp_rule | Maintenance Equipment Multi-company rule | [('company_id', 'in', company_ids + [False])] | - | - | maintenance |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | maintenance |
| `group_equipment_manager` | RWCD | maintenance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `maintenance.group_equipment_manager` | Equipment Manager | base.group_user |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_equipment_allocation/models/maintenance_equipment.py:42 action_return | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | xb_equipment_allocation/models/maintenance_equipment.py:18 | Trường last_allocate_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_equipment_allocation/models/maintenance_equipment.py:20 | Trường allocation_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_equipment/models/maintenance_equipment.py:28 | Trường stock_move_lines không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_maintenance/models/equipment.py:54 create | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Return

- Điểm vào: Return (hàm action_return)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_maintenance (models/equipment.py:50), Tùy chỉnh Xboss, không gọi super
  2. xb_equipment_allocation (models/maintenance_equipment.py:42), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Báo lỗi: No allocation found for this equipment.
- Hàm phụ được gọi: _return_equipment
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. maintenance (models/maintenance.py:176), Chuẩn Odoo, gọi super
  2. hr_maintenance (models/equipment.py:45), Chuẩn Odoo, gọi super
  3. xb_hr_maintenance (models/equipment.py:54), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _get_random_code_strings
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
