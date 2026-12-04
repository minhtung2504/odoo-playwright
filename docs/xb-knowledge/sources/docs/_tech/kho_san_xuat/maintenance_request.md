# Hồ sơ kỹ thuật: `maintenance.request`

Mô tả: Maintenance Request  
Loại: model  
Kế thừa: `mail.thread.cc`, `mail.activity.mixin`  
Thuộc tính: _description=Maintenance Request, _order=id desc, _check_company_auto=True

## Số liệu

- Trường: 42 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 25 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 6 (Xboss 4); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| maintenance | Chuẩn Odoo | define | models/maintenance.py:197 |
| hr_maintenance | Chuẩn Odoo | extend | models/equipment.py:80 |
| xb_maintenance_approval | Tùy chỉnh Xboss | extend | models/maintenance_request.py:4 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/maintenance_request.py:4 |
| asset_mro_maintenance_management | Tùy chỉnh Xboss | extend | models/maintenance_request.py:7 |
| construction_maintenance_equipment | Tùy chỉnh Xboss | extend | models/maintenance_request.py:5 |
| job_equipments_maintenance_request | Tùy chỉnh Xboss | extend | models/maintenance_request.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Subjects | `name` | Char | Chuẩn Odoo | True | - | - | - | - | maintenance:224 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company | - | res.company | maintenance:225 | - |
| Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | maintenance:227 | - |
| Request Date | `request_date` | Date | Chuẩn Odoo | - | - | fields.Date.context_today | - | - | maintenance:228 | - |
| Created by User | `owner_user_id` | Many2one | Chuẩn Odoo | - | - | lambda s: s.env.uid | compute `_compute_owner` (lưu) | res.users | maintenance:230 | hr_maintenance |
| Category | `category_id` | Many2one | Chuẩn Odoo | - | True | - | related `equipment_id.category_id` | maintenance.equipment.category | maintenance:231 | - |
| Equipment | `equipment_id` | Many2one | Chuẩn Odoo | - | - | - | - | maintenance.equipment | maintenance:232 | hr_maintenance |
| Technician | `user_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_user_id` (lưu) | res.users | maintenance:234 | - |
| Stage | `stage_id` | Many2one | Chuẩn Odoo | - | - | _default_stage | - | maintenance.stage | maintenance:235 | - |
| Priority | `priority` | Selection | Chuẩn Odoo | - | - | - | - | `0` = Very Low; `1` = Low; `2` = Normal; `3` = High | maintenance:237 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | maintenance:238 | - |
| Close Date | `close_date` | Date | Chuẩn Odoo | - | - | - | - | - | maintenance:239 | - |
| Kanban State | `kanban_state` | Selection | Chuẩn Odoo | True | - | normal | - | `normal` = In Progress; `blocked` = Blocked; `done` = Ready for next stage | maintenance:240 | - |
| - | `archive` | Boolean | Chuẩn Odoo | - | - | False | - | - | maintenance:243 | - |
| Maintenance Type | `maintenance_type` | Selection | Chuẩn Odoo | - | - | corrective | - | `corrective` = Corrective; `preventive` = Preventive | maintenance:244 | - |
| Scheduled Date | `schedule_date` | Datetime | Chuẩn Odoo | - | - | - | - | - | maintenance:245 | - |
| Team | `maintenance_team_id` | Many2one | Chuẩn Odoo | True | False | _get_default_team_id | compute `_compute_maintenance_team_id` (lưu) | maintenance.team | maintenance:246 | - |
| - | `duration` | Float | Chuẩn Odoo | - | - | - | - | - | maintenance:248 | - |
| - | `done` | Boolean | Chuẩn Odoo | - | - | - | related `stage_id.done` | - | maintenance:249 | - |
| Instruction | `instruction_type` | Selection | Chuẩn Odoo | - | - | text | - | `pdf` = PDF; `google_slide` = Google Slide; `text` = Text | maintenance:250 | - |
| PDF | `instruction_pdf` | Binary | Chuẩn Odoo | - | - | - | - | - | maintenance:254 | - |
| Google Slide | `instruction_google_slide` | Char | Chuẩn Odoo | - | - | - | - | - | maintenance:255 | - |
| Text | `instruction_text` | Html | Chuẩn Odoo | - | - | - | - | - | maintenance:256 | - |
| Recurrent | `recurring_maintenance` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_recurring_maintenance` (lưu) | - | maintenance:257 | - |
| Repeat Every | `repeat_interval` | Integer | Chuẩn Odoo | - | - | 1 | - | - | maintenance:258 | - |
| - | `repeat_unit` | Selection | Chuẩn Odoo | - | - | week | - | `day` = Days; `week` = Weeks; `month` = Months; `year` = Years | maintenance:259 | - |
| Until | `repeat_type` | Selection | Chuẩn Odoo | - | - | forever | - | `forever` = Forever; `until` = Until | maintenance:265 | - |
| End Date | `repeat_until` | Date | Chuẩn Odoo | - | - | - | - | - | maintenance:269 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | - | - | _default_employee_get | - | hr.employee | hr_maintenance:87 | - |
| Approval Request | `approval_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | approval.request | xb_maintenance_approval:7 | - |
| Lot/Serial | `lot_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `equipment_id.lot_id` | - | xb_stock_equipment:7 | - |
| Maintenance Request Material | `material_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.request.material | asset_mro_maintenance_management:10 | - |
| Material Equipment Checklist | `checklist_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment.checklist | asset_mro_maintenance_management:16 | - |
| Destination Location | `dest_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | asset_mro_maintenance_management:22 | - |
| - | `joborder_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | project.task | asset_mro_maintenance_management:26 | - |
| Material Requisition Employee | `requisition_employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | asset_mro_maintenance_management:30 | - |
| Create Task | `is_task` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | asset_mro_maintenance_management:34 | - |
| Create Requisition | `is_requisition` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | asset_mro_maintenance_management:39 | - |
| Project | `custom_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | asset_mro_maintenance_management:44 | construction_maintenance_equipment |
| Operation Type | `picking_type_id` | Many2one | Tùy chỉnh Xboss | True | - | _get_picking_in | - | stock.picking.type | asset_mro_maintenance_management:73 | - |
| Job Order | `custom_job_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | construction_maintenance_equipment:13 | - |
| Job Order | `custom_request_job_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.task | job_equipments_maintenance_request:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `archive` | field_default | - | maintenance |
| `category_id` | related | equipment_id.category_id | - |
| `category_id` | action_context | active_id | maintenance hr_equipment_request_action_link |
| `company_id` | field_default | lambda self: self.env.company | maintenance |
| `done` | related | stage_id.done | - |
| `employee_id` | field_default | _default_employee_get | hr_maintenance |
| `equipment_id` | action_context | active_id | maintenance hr_equipment_request_action_from_equipment |
| `instruction_type` | field_default | text | maintenance |
| `is_requisition` | field_default | - | asset_mro_maintenance_management |
| `is_task` | field_default | - | asset_mro_maintenance_management |
| `kanban_state` | field_default | normal | maintenance |
| `lot_id` | related | equipment_id.lot_id | - |
| `maintenance_team_id` | field_default | _get_default_team_id | maintenance |
| `maintenance_team_id` | action_context | active_id | maintenance hr_equipment_todo_request_action_from_dashboard |
| `maintenance_team_id` | compute | ['company_id', 'equipment_id'] | maintenance |
| `maintenance_type` | field_default | corrective | maintenance |
| `owner_user_id` | field_default | lambda s: s.env.uid | hr_maintenance |
| `owner_user_id` | compute | ['employee_id'] | hr_maintenance |
| `picking_type_id` | field_default | _get_picking_in | asset_mro_maintenance_management |
| `recurring_maintenance` | compute | ['maintenance_type'] | maintenance |
| `repeat_interval` | field_default | 1 | maintenance |
| `repeat_type` | field_default | forever | maintenance |
| `repeat_unit` | field_default | week | maintenance |
| `request_date` | field_default | fields.Date.context_today | maintenance |
| `stage_id` | field_default | _default_stage | maintenance |
| `user_id` | action_context | uid | maintenance hr_equipment_request_action |
| `user_id` | compute | ['company_id', 'equipment_id'] | maintenance |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `owner_user_id` | `_compute_owner` | Có | employee_id | hr_maintenance/models/equipment.py:92 |
| `user_id` | `_compute_user_id` | Có | company_id, equipment_id | maintenance/models/maintenance.py:295 |
| `maintenance_team_id` | `_compute_maintenance_team_id` | Có | company_id, equipment_id | maintenance/models/maintenance.py:287 |
| `recurring_maintenance` | `_compute_recurring_maintenance` | Có | maintenance_type | maintenance/models/maintenance.py:303 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_repeat_interval` | repeat_interval | Repeat Interval cannot be less than 1. | maintenance/models/maintenance.py:281 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Cancel | `archive_equipment_request` | object | archive | - | - | maintenance |
| Reopen Request | `reset_equipment_request` | object | not archive | - | - | maintenance |
| Create Job Order | `create_task` | object | is_task != False | - | - | asset_mro_maintenance_management |
| Create Material Requisition | `create_purchase_requisition` | object | is_requisition != False | - | - | asset_mro_maintenance_management |
| Job Order | `show_task` | object | is_task != True | - | - | asset_mro_maintenance_management |
| Material Requisition | `show_purchase_requisition` | object | is_requisition != True | - | - | asset_mro_maintenance_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:309 | Có | 0/3 | close_date, maintenance_team_id | tạo ? | - | - | - | - |
| 2 | hr_maintenance | Chuẩn Odoo | models/equipment.py:100 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 3 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:212 | Có | 0/2 | - | tạo ?; tạo maintenance.equipment.checklist; tạo maintenance.request.material | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:324 | Có | 3/5 | close_date, kanban_state | - | - | - | - | activity_feedback,activity_unlink; gọi _add_followers,_need_new_activity,activity_update |
| 2 | hr_maintenance | Chuẩn Odoo | models/equipment.py:107 | Có | 1/0 | - | - | - | - | - | - |
| 3 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:80 | Có | 1/0 | - | tạo maintenance.equipment.checklist; tạo maintenance.request.material | - | - | - | ghi đè chuẩn |

### `_add_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:380 | Không | - | - | - | - | - | - | - |

### `_check_repeat_interval`
Decorator: `api.constrains('repeat_interval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:281 | Không | - | - | - | - | - | Repeat Interval cannot be less than 1. | - |

### `_compute_maintenance_team_id`
Decorator: `api.depends('company_id', 'equipment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:287 | Không | - | maintenance_team_id | - | - | - | - | - |

### `_compute_owner`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_maintenance | Chuẩn Odoo | models/equipment.py:92 | Không | - | owner_user_id | - | - | - | - | - |

### `_compute_recurring_maintenance`
Decorator: `api.depends('maintenance_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:303 | Không | - | recurring_maintenance | - | - | - | - | - |

### `_compute_user_id`
Decorator: `api.depends('company_id', 'equipment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:295 | Không | - | user_id | - | - | - | - | - |

### `_creation_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:208 | Không | - | - | - | - | - | - | ref maintenance.mt_req_created |

### `_default_employee_get`
Decorator: `api.returns('self')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_maintenance | Chuẩn Odoo | models/equipment.py:84 | Không | - | - | - | - | - | - | - |

### `_default_stage`
Decorator: `api.returns('self')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:205 | Không | - | - | - | - | - | - | - |

### `_get_activity_note`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:357 | Không | - | - | - | - | - | - | - |

### `_get_default_team_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:217 | Không | - | - | - | - | - | - | - |

### `_get_picking_in`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:59 | Không | - | - | - | - | - | - | - |

### `_need_new_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:354 | Không | - | - | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:386 | Không | - | - | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:211 | Có | 2/0 | - | - | - | - | - | ref maintenance.mt_req_status |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:363 | Không | - | - | - | - | - | - | activity_schedule,activity_unlink |

### `archive_equipment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:271 | Không | - | archive, recurring_maintenance | - | - | - | - | gọi write |

### `create_purchase_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:152 | Không | - | is_requisition, domain | tạo material.purchase.requisition; tạo material.purchase.requisition.line | - | - | Select Material Lines.; Select Destination Location.; Select Employee.; Select Department on Employee. | - |

### `create_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:116 | Không | - | is_task, joborder_id, domain, maintenance_request_id | tạo project.task | - | - | Please set Project | - |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_maintenance | Chuẩn Odoo | models/equipment.py:115 | Có | 4/0 | - | - | - | - | - | - |

### `reset_equipment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | maintenance | Chuẩn Odoo | models/maintenance.py:274 | Không | - | archive, stage_id | - | - | - | - | gọi write |

### `show_purchase_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:204 | Không | - | domain | - | - | - | - | - |

### `show_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | asset_mro_maintenance_management | Tùy chỉnh Xboss | models/maintenance_request.py:143 | Không | - | domain | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_equipment_request_action | Maintenance Requests | kanban,tree,form,pivot,graph,calendar,activity | - | {             'search_default_active': True,             'default_user_id': uid         } | maintenance |
| hr_equipment_request_action_link | Maintenance Requests | kanban,tree,form,pivot,graph,calendar,activity | - | {             'search_default_category_id': [active_id],             'search_default_active': True,             'default_category_id': active_id,         } | maintenance |
| hr_equipment_request_action_from_equipment | Maintenance Requests | kanban,tree,form,pivot,graph,calendar,activity | [('equipment_id', '=', active_id)] | {             'search_default_active': True,             'default_equipment_id': active_id,         } | maintenance |
| hr_equipment_todo_request_action_from_dashboard | Maintenance Requests | kanban,tree,form,pivot,graph,calendar,activity | [('maintenance_team_id', '=', active_id), ('maintenance_type', 'in', context.get('maintenance_type', ['preventive', 'corrective']))] | {             'search_default_active': True,             'search_default_maintenance_team_id': active_id,             'default_maintenance_team_id': active_id,         } | maintenance |
| hr_equipment_request_action_cal | Maintenance Requests | calendar,kanban,tree,form,pivot,graph,activity | - | {             'search_default_active': True,             'search_default_todo': True,         } | maintenance |
| maintenance_request_action_reports | Maintenance Requests | graph,pivot,kanban,tree,form,calendar,activity | - | {             'search_default_active': True,         } | maintenance |
| create_maintenance_request_action | Create Maintenance Request | form | - | - | xb_maintenance_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_m_request_form | Maintenance Requests | menu_m_request | group_equipment_manager,base.group_user | maintenance |
| menu_m_request_calendar | Maintenance Calendar | menu_m_request | group_equipment_manager,base.group_user | maintenance |
| maintenance_request_reporting | - | maintenance_reporting | - | maintenance |
| menu_item_maintenance_requests | Maintenance Requests | menu_jobs_maintenance | - | construction_maintenance_equipment |
| menu_job_cost_maintenance_request | Maintenance Requests | menu_job_maintenance | - | job_equipments_maintenance_request |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| asset_mro_maintenance_equipment_report | Print Maintenance Request | qweb-pdf | asset_mro_maintenance_management.print_maintenance_request | - | asset_mro_maintenance_management |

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
| equipment_request_rule_user | Users are allowed to access their own maintenance requests | ['\|', '\|', ('owner_user_id', '=', user.id), ('message_partner_ids', 'in', [user.partner_id.id]), ('user_id', '=', user.id)] | ['base.group_user'] | - | maintenance |
| equipment_request_rule_admin_user | Administrator of maintenance requests | [(1, '=', 1)] | ['group_equipment_manager'] | - | maintenance |
| maintenance_request_comp_rule | Maintenance Request Multi-company rule | [('company_id', 'in', company_ids + [False])] | - | - | maintenance |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | maintenance |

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
| field_not_on_view | Thấp | xb_stock_equipment/models/maintenance_request.py:7 | Trường lot_id không có trên view nào đã quét |
| field_not_on_view | Thấp | asset_mro_maintenance_management/models/maintenance_request.py:26 | Trường joborder_id không có trên view nào đã quét |
| field_not_on_view | Thấp | asset_mro_maintenance_management/models/maintenance_request.py:73 | Trường picking_type_id không có trên view nào đã quét |
| overrides_core | Thông tin | asset_mro_maintenance_management/models/maintenance_request.py:212 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | asset_mro_maintenance_management/models/maintenance_request.py:80 write | Ghi đè hàm chuẩn Odoo |
