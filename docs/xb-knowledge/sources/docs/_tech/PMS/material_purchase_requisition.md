# Hồ sơ kỹ thuật: `material.purchase.requisition`

Mô tả: Purchase Requisition  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `portal.mixin`, `analytic.mixin`, `product.catalog.mixin`  
Thuộc tính: _description=Purchase Requisition, _order=id desc

## Số liệu

- Trường: 68 (Xboss 68, chuẩn bị sửa 0)
- Hàm: 67 (ghi đè hàm chuẩn 0, ghi đè không gọi super 6)
- Nút: 23 (Xboss 23); báo cáo 4; cron 0; record rule 4
- Phát hiện: {'Cao': 6, 'Trung bình': 11, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| material_purchase_requisitions | Tùy chỉnh Xboss | define | models/purchase_requisition.py:8 |
| asset_mro_maintenance_management | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:6 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_requistion.py:9 |
| material_requisition_cost_sheet | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:6 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:8 |
| hotfix_xb_job_costing_management | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:3 |
| hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:5 |
| xb_account_asset_mpr | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:6 |
| xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/purchase_requisition.py:4 |
| xb_mpr_employee_advance | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:7 |
| cc1_requisition_report | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:5 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/purchase_requisition.py:3 |
| hotfix_cc1_requisition_report | Tùy chỉnh Xboss | extend | models/material_purchase_requisition.py:5 |
| mpr_portal | Tùy chỉnh Xboss | extend | models/mpr.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Number | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:24 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = New; `dept_confirm` = Waiting Department Approval; `ir_approve` = Waiting IR Approval; `approve` = Approved; `stock` = Picking / Purchase Created; `receive` = Received; `cancel` = Cancelled; | material_purchase_requisitions:30 | - |
| Requisition Date | `request_date` | Date | Tùy chỉnh Xboss | True | - | lambda self: fields.Date.context_today(self) | - | - | material_purchase_requisitions:43 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.department | material_purchase_requisitions:49 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env['hr.employee'].search([('user_id', '=', self.env.uid)], limit=1) | - | hr.employee | material_purchase_requisitions:55 | - |
| Department Manager | `approve_manager_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | material_purchase_requisitions:62 | - |
| Department Manager Reject | `reject_manager_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | material_purchase_requisitions:68 | - |
| Approved by | `approve_employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | material_purchase_requisitions:73 | - |
| Rejected by | `reject_employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | material_purchase_requisitions:79 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | material_purchase_requisitions:85 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user.company_id.currency_id | - | res.currency | material_purchase_requisitions:93 | - |
| Source Location | `location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | material_purchase_requisitions:99 | - |
| Purchase Requisitions Line | `requisition_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition.line | material_purchase_requisitions:104 | - |
| Requisition Deadline | `date_end` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:110 | - |
| Date Done | `date_done` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:116 | - |
| Department Approval Date | `managerapp_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:121 | - |
| Department Manager Reject Date | `manareject_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:126 | - |
| Rejected Date | `userreject_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:130 | - |
| Approved Date | `userrapp_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:135 | - |
| Received Date | `receive_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:140 | - |
| Reason for Requisitions | `reason` | Text | Tùy chỉnh Xboss | False | - | - | - | - | material_purchase_requisitions:145 | - |
| Analytic Account | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | material_purchase_requisitions:150 | - |
| Destination Location | `dest_location_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | stock.location | material_purchase_requisitions:155 | - |
| Internal Picking | `delivery_picking_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | stock.picking | material_purchase_requisitions:161 | - |
| Requisition Responsible | `requisiton_responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | material_purchase_requisitions:167 | - |
| Confirmed by | `employee_confirm_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | material_purchase_requisitions:172 | - |
| Confirmed Date | `confirm_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | material_purchase_requisitions:178 | - |
| Purchase Orders | `purchase_order_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order | material_purchase_requisitions:184 | odoo_job_costing_management |
| Picking Type | `custom_picking_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | material_purchase_requisitions:189 | - |
| Maintenance Request | `maintenance_request_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | maintenance.request | asset_mro_maintenance_management:9 | - |
| Task / Job Order | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:51 | - |
| Task / Job Order User | `task_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | odoo_job_costing_management:55 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | odoo_job_costing_management:61 | xb_job_costing_management |
| Purchase Order | `purchase_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | odoo_job_costing_management:65 | - |
| Equipment / Machinery Cost | `equipment_machine_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `compute_equipment_machine` (lưu) | - | odoo_job_costing_management:82 | - |
| Worker / Resource Cost | `worker_resource_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `compute_equipment_machine` (lưu) | - | odoo_job_costing_management:87 | - |
| Work Cost Package | `work_cost_package_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `compute_equipment_machine` (lưu) | - | odoo_job_costing_management:92 | - |
| Subcontract Cost | `subcontract_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `compute_equipment_machine` (lưu) | - | odoo_job_costing_management:97 | - |
| Customer | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_job_costing_management:12 | - |
| Business Type | `business_type` | Selection | Tùy chỉnh Xboss | - | - | construction | - | `trading` = Trading; `construction` = Construction; `office` = Office | xb_job_costing_management:15 | - |
| Source Document | `source_document` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:24 | - |
| Request Classification | `request_classification` | Selection | Tùy chỉnh Xboss | True | - | planned | - | `planned` = In Plan; `unplanned` = Unplanned; `emergency` = Emergency | xb_job_costing_management:25 | - |
| Description | `note` | Text | Tùy chỉnh Xboss | - | False | - | compute `_compute_note` (lưu) | - | xb_job_costing_management:34 | - |
| Picking Count | `picking_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_picking_count` | - | xb_job_costing_management:36 | - |
| PO Count | `po_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_po_count` | - | xb_job_costing_management:37 | - |
| Total | `price_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_price_total` | - | xb_job_costing_management:39 | - |
| Submission Date | `submission_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:40 | - |
| Job Cost Sheet Count | `job_cost_sheet_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_sheet_count` | - | xb_job_costing_management:42 | - |
| Job Cost Line Count | `job_cost_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_line_count` | - | xb_job_costing_management:43 | - |
| Receipt PO Count | `receipt_po_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_receipt_po_count` | - | xb_job_costing_management:47 | - |
| Responsible Users | `responsible_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_job_costing_management:48 | - |
| Already Purchase Requested | `already_purchase_requested` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_already_requested` (lưu) | - | xb_job_costing_management:49 | - |
| Already Stock Requested | `already_stock_requested` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_already_requested` (lưu) | - | xb_job_costing_management:50 | - |
| Job Cost Sheet | `job_cost_sheet` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_job_cost_sheet` (lưu) | job.costing | xb_job_costing_management:54 | - |
| Requisition Overdue | `requisition_overdue` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_requisition_overdue` | `none` = None; `overdue` = Overdue; `nearly_overdue` = Nearly Overdue | xb_job_costing_management:62 | - |
| Vendors | `update_vendor_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_job_costing_management:67 | - |
| Subcontractor | `subcontractor_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_subcontractor_id` (lưu) | res.partner | xb_job_costing_management:68 | - |
| Subcontractor Contract | `subcontractor_contract_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_subcontractor_contract_id` (lưu) | purchase.order | xb_job_costing_management:70 | - |
| Procurement Status | `procurement_status` | Selection | Tùy chỉnh Xboss | - | - | - | - | `on_order` = On Order; `ordered` = Ordered; `received` = Received; `partially_delivered` = Partially Delivered; `delivered_on_time` = Delivered On Time; `delivered_late` = Delivered Late | xb_job_costing_management:75 | - |
| Received User | `received_user` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:84 | - |
| Work Item | `work_item` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:85 | - |
| Attention | `attention` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:86 | - |
| Procurement Type | `procurement_type` | Selection | Tùy chỉnh Xboss | True | - | goods_materials | - | `goods_materials` = Goods/Materials; `assets_tools` = Assets/Tools; `services` = Services | xb_account_asset_mpr:9 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_product_manufacturer` | - | xb_job_costing_management_manufacturer:7 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | xb_job_costing_management_manufacturer:8 | - |
| Employee Advance Count | `employee_advance_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_advance_count` (lưu) | - | xb_mpr_employee_advance:10 | - |
| Employee Advance | `employee_advance_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | employee.advance | xb_mpr_employee_advance:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `already_purchase_requested` | compute | ['requisition_line_ids', 'requisition_line_ids.already_purchase_requested', 'requisition_line_ids.already_stock_requested'] | xb_job_costing_management |
| `already_stock_requested` | compute | ['requisition_line_ids', 'requisition_line_ids.already_purchase_requested', 'requisition_line_ids.already_stock_requested'] | xb_job_costing_management |
| `analytic_account_id` | onchange | ['task_id'] | odoo_job_costing_management onchange_project_task |
| `business_type` | field_default | construction | xb_job_costing_management |
| `company_id` | field_default | lambda self: self.env.company | material_purchase_requisitions |
| `create_from_jcs` | field_default | - | xb_job_costing_management |
| `currency_id` | field_default | lambda self: self.env.user.company_id.currency_id | material_purchase_requisitions |
| `department_id` | onchange | ['employee_id'] | material_purchase_requisitions set_department |
| `dest_location_id` | onchange | ['employee_id'] | material_purchase_requisitions set_department |
| `display_manufacturer` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id'] | xb_job_costing_management_manufacturer |
| `display_secondary_uom` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id'] | xb_job_costing_management_manufacturer |
| `employee_advance_count` | compute | ['employee_advance_ids'] | xb_mpr_employee_advance |
| `employee_id` | field_default | lambda self: self.env['hr.employee'].search([('user_id', '=', self.env.uid)], limit=1) | material_purchase_requisitions |
| `equipment_machine_total` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id', 'requisition_line_ids.product_id.boq_type'] | odoo_job_costing_management |
| `job_cost_line_count` | compute | ['requisition_line_ids', 'requisition_line_ids.custom_job_costing_line_id'] | xb_job_costing_management |
| `job_cost_sheet` | compute | ['requisition_line_ids.custom_job_costing_id'] | xb_job_costing_management |
| `job_cost_sheet_count` | compute | ['requisition_line_ids', 'requisition_line_ids.custom_job_costing_id'] | xb_job_costing_management |
| `mode_of_fetch` | button_context | 'internal' | xb_job_costing_management action_request_lines_to_requisition |
| `mode_of_fetch` | button_context | 'purchase' | xb_job_costing_management action_request_lines_to_requisition |
| `mode_of_fetch` | button_context | 'compare' | xb_job_costing_management action_request_lines_to_requisition |
| `name` | create_override | - | material_purchase_requisitions |
| `note` | compute | ['requisition_line_ids.custom_job_costing_id.description'] | xb_job_costing_management |
| `picking_count` | compute | - | xb_job_costing_management |
| `po_count` | compute | - | xb_job_costing_management |
| `price_total` | compute | ['requisition_line_ids.price_total'] | xb_job_costing_management |
| `procurement_type` | field_default | goods_materials | xb_account_asset_mpr |
| `project_id` | onchange | ['task_id'] | odoo_job_costing_management onchange_project_task |
| `project_id` | onchange | ['job_cost_sheet'] | xb_job_costing_management _onchange_job_cost_sheet |
| `receipt_po_count` | compute | ['requisition_line_ids'] | xb_job_costing_management |
| `request_classification` | field_default | planned | xb_job_costing_management |
| `request_date` | field_default | lambda self: fields.Date.context_today(self) | material_purchase_requisitions |
| `requisition_overdue` | compute | ['state'] | xb_job_costing_management |
| `state` | field_default | draft | material_purchase_requisitions |
| `subcontract_total` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id', 'requisition_line_ids.product_id.boq_type'] | odoo_job_costing_management |
| `subcontractor_contract_id` | compute | ['task_id', 'subcontractor_id'] | xb_job_costing_management |
| `subcontractor_id` | compute | ['task_id'] | xb_job_costing_management |
| `task_user_id` | onchange | ['task_id'] | odoo_job_costing_management onchange_project_task |
| `work_cost_package_total` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id', 'requisition_line_ids.product_id.boq_type'] | odoo_job_costing_management |
| `worker_resource_total` | compute | ['requisition_line_ids', 'requisition_line_ids.product_id', 'requisition_line_ids.product_id.boq_type'] | odoo_job_costing_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `set_department` | employee_id | department_id, dest_location_id | material_purchase_requisitions/models/purchase_requisition.py:401 |
| `onchange_project_task` | task_id | analytic_account_id, project_id, task_user_id | odoo_job_costing_management/models/purchase_requistion.py:14 |
| `_onchange_job_cost_sheet` | job_cost_sheet | project_id | xb_job_costing_management/models/material_purchase_requisition.py:104 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `equipment_machine_total` | `compute_equipment_machine` | Có | requisition_line_ids, requisition_line_ids.product_id, requisition_line_ids.product_id.boq_type | odoo_job_costing_management/models/purchase_requistion.py:25 |
| `worker_resource_total` | `compute_equipment_machine` | Có | requisition_line_ids, requisition_line_ids.product_id, requisition_line_ids.product_id.boq_type | odoo_job_costing_management/models/purchase_requistion.py:25 |
| `work_cost_package_total` | `compute_equipment_machine` | Có | requisition_line_ids, requisition_line_ids.product_id, requisition_line_ids.product_id.boq_type | odoo_job_costing_management/models/purchase_requistion.py:25 |
| `subcontract_total` | `compute_equipment_machine` | Có | requisition_line_ids, requisition_line_ids.product_id, requisition_line_ids.product_id.boq_type | odoo_job_costing_management/models/purchase_requistion.py:25 |
| `note` | `_compute_note` | Có | requisition_line_ids.custom_job_costing_id.description | xb_job_costing_management/models/material_purchase_requisition.py:141 |
| `picking_count` | `_compute_picking_count` | Không | - | xb_job_costing_management/models/material_purchase_requisition.py:158 |
| `po_count` | `_compute_po_count` | Không | - | xb_job_costing_management/models/material_purchase_requisition.py:162 |
| `price_total` | `_compute_price_total` | Không | requisition_line_ids.price_total | xb_job_costing_management/models/material_purchase_requisition.py:149 |
| `job_cost_sheet_count` | `_compute_job_cost_sheet_count` | Không | requisition_line_ids, requisition_line_ids.custom_job_costing_id | xb_job_costing_management/models/material_purchase_requisition.py:128 |
| `job_cost_line_count` | `_compute_job_cost_line_count` | Không | requisition_line_ids, requisition_line_ids.custom_job_costing_line_id | xb_job_costing_management/models/material_purchase_requisition.py:154 |
| `receipt_po_count` | `_compute_receipt_po_count` | Không | requisition_line_ids | xb_job_costing_management/models/material_purchase_requisition.py:167 |
| `already_purchase_requested` | `_compute_already_requested` | Có | requisition_line_ids, requisition_line_ids.already_purchase_requested, requisition_line_ids.already_stock_requested | xb_job_costing_management/models/material_purchase_requisition.py:109 |
| `already_stock_requested` | `_compute_already_requested` | Có | requisition_line_ids, requisition_line_ids.already_purchase_requested, requisition_line_ids.already_stock_requested | xb_job_costing_management/models/material_purchase_requisition.py:109 |
| `job_cost_sheet` | `_compute_job_cost_sheet` | Có | requisition_line_ids.custom_job_costing_id | xb_job_costing_management/models/material_purchase_requisition.py:133 |
| `requisition_overdue` | `_compute_requisition_overdue` | Không | state | xb_job_costing_management/models/material_purchase_requisition.py:117 |
| `subcontractor_id` | `_compute_subcontractor_id` | Có | task_id | xb_job_costing_management/models/material_purchase_requisition.py:89 |
| `subcontractor_contract_id` | `_compute_subcontractor_contract_id` | Có | task_id, subcontractor_id | xb_job_costing_management/models/material_purchase_requisition.py:96 |
| `display_manufacturer` | `_compute_display_product_manufacturer` | Không | requisition_line_ids, requisition_line_ids.product_id | xb_job_costing_management_manufacturer/models/purchase_requisition.py:11 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | requisition_line_ids, requisition_line_ids.product_id | xb_job_costing_management_manufacturer/models/purchase_requisition.py:16 |
| `employee_advance_count` | `_compute_employee_advance_count` | Có | employee_advance_ids | xb_mpr_employee_advance/models/material_purchase_requisition.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ondelete_requisition` | - | - | hotfix_xb_job_costing_management/models/material_purchase_requisition.py:13 |
| `_check_product_id_in_lines` | procurement_type | Product is required when the Procurement type is not Assets/Tools. | xb_account_asset_mpr/models/material_purchase_requisition.py:21 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `requisition_confirm` | object | state != 'draft' | base.group_user | - | material_purchase_requisitions |
| Department Approve | `manager_approve` | object | state != 'dept_confirm' | material_purchase_requisitions.group_purchase_requisition_department | - | material_purchase_requisitions |
| Approve | `user_approve` | object | state != 'ir_approve' | material_purchase_requisitions.group_purchase_requisition_user | - | material_purchase_requisitions |
| Create Picking and PO | `request_stock` | object | state != 'approve' | material_purchase_requisitions.group_purchase_requisition_user | - | material_purchase_requisitions |
| Received | `action_received` | object | state != 'stock' | - | - | material_purchase_requisitions |
| Reject | `requisition_reject` | object | state not in ('dept_confirm', 'approve', 'ir_approve') | material_purchase_requisitions.group_purchase_requisition_department,material_purchase_requisitions.group_purchase_requisition_user,material_purchase_requisitions.group_purchase_requisition_manager | - | material_purchase_requisitions |
| Cancel | `action_cancel` | object | state != 'draft' | base.group_user | - | material_purchase_requisitions |
| Reset to Draft | `reset_draft` | object | state not in ('cancel', 'reject', 'receive') | - | - | material_purchase_requisitions |
| Internal Picking | `show_picking` | object | - | base.group_user | - | material_purchase_requisitions |
| Purchase Order | `action_show_po` | object | - | - | - | material_purchase_requisitions |
| - | `update_job_cost_sheet` | object | state != 'draft' | - | - | xb_job_costing_management |
| Create Picking | `action_request_lines_to_requisition` | object | state != 'approve' or already_stock_requested | material_purchase_requisitions.group_purchase_requisition_user | - | xb_job_costing_management |
| Create PO | `action_request_lines_to_requisition` | object | state != 'approve' or already_purchase_requested | material_purchase_requisitions.group_purchase_requisition_user | - | xb_job_costing_management |
| Compare | `action_request_lines_to_requisition` | object | state != 'approve' | material_purchase_requisitions.group_purchase_requisition_user | - | xb_job_costing_management |
| Job Cost Lines | `action_open_job_cost_lines` | object | - | - | - | xb_job_costing_management |
| Receipts | `action_view_picking_purchase` | object | - | - | - | xb_job_costing_management |
| Internal Picking | `show_picking` | object | - | - | - | xb_job_costing_management |
| Purchase Order | `action_show_po` | object | - | - | - | xb_job_costing_management |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_job_costing_management |
| Catalog | `action_add_from_catalog` | object | - | - | - | xb_job_costing_management |
| - | `update_vendors_into_lines` | object | state not in ['draft', 'approve', 'stock'] | - | Are you sure you want to update the vendors for all lines? | xb_job_costing_management |
| Request Employee Advance | `action_create_requisition_advance_payment_request` | object | state != 'approve' | - | - | xb_mpr_employee_advance |
| - | `action_view_employee_advance` | object | employee_advance_count == 0 | - | - | xb_mpr_employee_advance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_po_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:266 | Không | - | - | - | - | 1 | - | - |
| 2 | material_requisition_cost_sheet | Tùy chỉnh Xboss | models/material_purchase_requisition.py:10 | Có | 0/2 | job_cost_id, job_cost_line_id | - | - | - | - | - |
| 3 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:241 | Có | 0/2 | analytic_distribution, name, price_unit | - | - | - | - | - |
| 4 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_requisition.py:20 | Có | 0/4 | brand_manufacturer_id, manufacturere_id, secondary_uom | - | - | - | - | - |

### `request_stock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:289 | Không | - | state, partner | tạo ?; tạo ?; tạo ?; tạo ?; tạo ? | - | 5 | Please create some requisition lines.; Select Source location under the picking details.; Select Picking Type under the picking details.; Select Destination location under the picking details.; Please | gọi _prepare_pick_vals |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:257 | Có | 0/1 | business_type | - | - | - | - | gọi get_po_domain |
| 3 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:18 | Có | 0/1 | - | - | - | - | - | - |

### `_ondelete_requisition`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:383 | Không | - | - | - | - | - | - | gọi update_material_plan_ids |
| 2 | hotfix_xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:13 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi update_material_plan_ids |

### `_prepare_pick_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:250 | Không | - | - | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:231 | Có | 0/2 | analytic_distribution, name | - | - | - | - | - |

### `action_request_lines_to_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:354 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_asset_mpr | Tùy chỉnh Xboss | models/material_purchase_requisition.py:28 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _check_have_product_before_state_stock |

### `action_show_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:417 | Không | - | - | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:405 | Không | - | context | - | - | - | - | **ghi đè không super**; gọi get_po_domain |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_requisition_report | Tùy chỉnh Xboss | models/material_purchase_requisition.py:8 | Có | 1/3 | lines, orders_per_vendor, plan_qty, vendor_count, vendors | - | - | - | - | gọi get_po_domain |
| 2 | hotfix_cc1_requisition_report | Tùy chỉnh Xboss | models/material_purchase_requisition.py:8 | Có | 0/2 | plan_qty | - | - | - | - | - |

### `request_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:298 | Không | - | partner, requisition_id | tạo ?; tạo ? | - | 1 | Please select some requisition lines to request purchase.; Please create some requisition lines.; Please enter at least one vendor on Requisition Lines for Requisition Action Purchase | - |
| 2 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/material_purchase_requisition.py:9 | Không | - | partner | tạo ?; tạo ?; tạo ? | - | 2 | Please select some requisition lines to request purchase.; Please create some requisition lines.; Please enter atleast one vendor on Requisition Lines for Requisition Action Purchase | **ghi đè không super** |

### `requisition_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:208 | Không | - | confirm_date, employee_confirm_id, state | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:189 | Có | 1/1 | submission_date | - | - | - | - | gọi _check_material_plan_qty |

### `show_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:407 | Không | - | domain | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:392 | Không | - | context | - | - | - | - | **ghi đè không super**; gọi get_picking_domain |

### `update_material_plan_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:374 | Không | - | - | - | - | - | - | gọi _material_plans_to_sync_qty |
| 2 | hotfix_xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:7 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `user_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:238 | Không | - | approve_employee_id, state, userrapp_date | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:378 | Có | 0/1 | - | - | - | - | - | gọi update_material_plan_ids |

### `_check_employee_advance_in_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:32 | Không | - | - | - | - | - | Employee Advance does not exist in this requisition. | - |

### `_check_have_product_before_state_stock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_mpr | Tùy chỉnh Xboss | models/material_purchase_requisition.py:41 | Không | - | - | - | - | - | Please select a Product before creating a Stock Picking.; Please select a Product before creating a Purchase Order. | - |

### `_check_material_plan_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:197 | Không | - | - | - | - | - | - | - |

### `_check_product_id_in_lines`
Decorator: `api.constrains('procurement_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_mpr | Tùy chỉnh Xboss | models/material_purchase_requisition.py:21 | Không | - | - | - | - | - | Product is required when the Procurement type is not Assets/Tools. | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mpr_portal | Tùy chỉnh Xboss | models/mpr.py:9 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_already_requested`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.already_purchase_requested', 'requisition_line_ids.already_stock_requested')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:109 | Không | - | already_purchase_requested, already_stock_requested | - | - | - | - | - |

### `_compute_display_product_manufacturer`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_requisition.py:11 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_requisition.py:16 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_employee_advance_count`
Decorator: `api.depends('employee_advance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:14 | Không | - | employee_advance_count | - | - | - | - | - |

### `_compute_job_cost_line_count`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.custom_job_costing_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:154 | Không | - | job_cost_line_count | - | - | - | - | - |

### `_compute_job_cost_sheet`
Decorator: `api.depends('requisition_line_ids.custom_job_costing_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:133 | Không | - | job_cost_sheet | - | - | - | - | - |

### `_compute_job_cost_sheet_count`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.custom_job_costing_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:128 | Không | - | job_cost_sheet_count | - | - | - | - | - |

### `_compute_note`
Decorator: `api.depends('requisition_line_ids.custom_job_costing_id.description')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:141 | Không | - | note | - | - | - | - | - |

### `_compute_picking_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:158 | Không | - | picking_count | - | - | - | - | gọi get_picking_domain |

### `_compute_po_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:162 | Không | - | po_count | - | - | - | - | gọi get_po_domain |

### `_compute_price_total`
Decorator: `api.depends('requisition_line_ids.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:149 | Không | - | price_total | - | - | - | - | - |

### `_compute_receipt_po_count`
Decorator: `api.depends('requisition_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:167 | Không | - | receipt_po_count | - | - | - | - | gọi get_po_domain |

### `_compute_requisition_overdue`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:117 | Không | - | requisition_overdue | - | - | - | - | - |

### `_compute_subcontractor_contract_id`
Decorator: `api.depends('task_id', 'subcontractor_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:96 | Không | - | subcontractor_contract_id | - | - | - | - | - |

### `_compute_subcontractor_id`
Decorator: `api.depends('task_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:89 | Không | - | subcontractor_id | - | - | - | - | - |

### `_get_action_view_picking_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:447 | Không | - | context, domain, res_id, views | - | - | - | - | ref stock.view_picking_form |

### `_get_product_catalog_order_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:478 | Có | 0/2 | product.id | - | - | - | - | gọi _get_product_price_and_data |

### `_get_product_catalog_record_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:484 | Không | - | - | - | - | - | - | - |

### `_get_product_price_and_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:533 | Không | - | - | - | - | - | - | gọi _is_readonly |

### `_get_wf_role_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:181 | Có | 0/2 | - | - | - | - | - | - |

### `_get_workflow_user_roles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:173 | Có | 1/0 | - | - | - | - | - | - |

### `_is_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:546 | Không | - | - | - | - | - | - | - |

### `_material_plans_to_sync_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:366 | Không | - | - | - | - | - | - | - |

### `_onchange_job_cost_sheet`
Decorator: `api.onchange('job_cost_sheet')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:104 | Không | - | project_id | - | - | - | - | - |

### `_prepare_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:23 | Không | - | - | - | - | - | - | - |

### `_update_order_line_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:495 | Không | - | qty | tạo material.purchase.requisition.line | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:396 | Không | - | state | - | - | - | - | - |

### `action_create_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:39 | Không | - | - | tạo employee.advance | - | - | - | gọi _check_employee_advance_in_requisition,_prepare_employee_advance |

### `action_create_requisition_advance_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:63 | Không | - | - | - | - | 1 | - | - |

### `action_open_job_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:462 | Không | - | context | - | - | - | - | - |

### `action_open_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:429 | Không | - | context | - | - | - | - | - |

### `action_open_job_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:417 | Không | - | context | - | - | - | - | - |

### `action_received`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:390 | Không | - | receive_date, state | - | - | - | - | - |

### `action_view_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/material_purchase_requisition.py:49 | Không | - | create | - | - | - | - | - |

### `action_view_picking_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:441 | Không | - | - | - | - | - | - | gọi _get_action_view_picking_purchase,get_po_domain |

### `compute_equipment_machine`
Decorator: `api.depends('requisition_line_ids', 'requisition_line_ids.product_id', 'requisition_line_ids.product_id.boq_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/purchase_requistion.py:25 | Không | - | equipment_machine_total, subcontract_total, work_cost_package_total, worker_resource_total | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:198 | Có | 1/1 | name | tạo ? | - | - | - | số CT purchase.requisition.seq |

### `get_picking_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:386 | Không | - | - | - | - | - | - | - |

### `get_po_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:389 | Không | - | - | - | - | - | - | - |

### `manager_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:225 | Không | - | approve_manager_id, managerapp_date, state | - | - | - | - | - |

### `onchange_project_task`
Decorator: `api.onchange('task_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/purchase_requistion.py:14 | Không | - | analytic_account_id, project_id, task_user_id | - | - | - | - | - |

### `print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:349 | Không | - | - | - | - | - | - | ref cc1_requisition_report.bang_danh_gia_va_chap_thuan_chon_ncc_action_report |

### `request_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:263 | Không | - | - | tạo ?; tạo ? | - | 3 | Please select some requisition lines to request transfer.; Please select some requisition lines to request transfer.; Select Source location under the picking details.; Select Picking Type under the p | gọi _prepare_pick_vals |

### `requisition_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:218 | Không | - | reject_employee_id, state, userreject_date | - | - | - | - | - |

### `reset_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:245 | Không | - | state | - | - | - | - | - |

### `set_department`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:401 | Không | - | department_id, dest_location_id | - | - | 3 | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_requisition.py:17 | Có | 1/0 | - | - | - | - | You can not delete Purchase Requisition which is not in draft or cancelled or rejected state. | - |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:208 | Không | - | - | - | - | - | - | - |

### `update_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:221 | Không | - | - | - | - | - | - | - |

### `update_vendors_into_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/material_purchase_requisition.py:217 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_material_purchase_requisition | Purchase Requisitions | tree,form | - | - | material_purchase_requisitions |
| action_material_purchase_requisition_job_costing | Material Requisitions/ BOQ | tree,form | - | - | odoo_job_costing_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_purchase_requisition | Purchase Requisitions | menu_item_purchase_requisition | - | material_purchase_requisitions |
| menu_job_cost_mat_req | Material Requisitions/ BOQ | menu_materials | - | odoo_job_costing_management |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_purchase_requisition | Purchase Requisition | qweb-pdf | material_purchase_requisitions.purchase_requisition | - | material_purchase_requisitions |
| report_purchase_requisition_pdf | Purchase Requisition PDF | controller | material_purchase_requisitions.purchase_requisition_pdf | - | cc1_requisition_report |
| material_purchase_requisitions.report_purchase_requisition | CC1-CU & CT-30-01-PURCHASE REQUISITION | controller | material_purchase_requisitions.purchase_requisition | - | cc1_requisition_report |
| bang_danh_gia_va_chap_thuan_chon_ncc_action_report | Bảng đánh giá & chấp thuận chọn NCC | controller | bang_danh_gia_va_chap_thuan_chon_ncc | - | cc1_requisition_report |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_portal_confirm_mpr | Portal Confirm Material Purchase Requisition | code | - | mpr_portal |
| action_portal_cancel_mpr | Portal Cancel Material Purchase Requisition | code | - | mpr_portal |
| action_portal_reset_draft_mpr | Portal Set to Draft Material Purchase Requisition | code | - | mpr_portal |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_confirm_material_purchase_requistion | Request for Material Purchase Requisition - Send by Email | Request for Material Purchase Requisition - {{object.name}} | {{object.employee_id.parent_id.sudo().work_email or object.employee_id.department_id.sudo().manager_id.work_email}} | - | material_purchase_requisitions |
| email_purchase_requisition | Approval Request for Purchase Requisition to Purchase User - Send by Email | Approval Request for Purchase Requisition to Purchase User - {{object.name}} | {{object.requisiton_responsible_id.work_email}} | - | material_purchase_requisitions |
| email_purchase_requisition_iruser_custom | Department Approval Purchase Requisition - Send by Email | Department Approval Purchase Requisition - {{object.name}} | {{object.employee_id.work_email}} | - | material_purchase_requisitions |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| material_purchase_requisition_comp_rule | Muterial Purchase Requisition multi-company | ['\|',('company_id','=',False),('company_id','in', company_ids)] | - | - | material_purchase_requisitions |
| purchase_requisition_own_rule | Employee Material Purchase Requistion Own | [('employee_id.user_id','=',user.id)] | ['base.group_user'] | - | material_purchase_requisitions |
| purchase_requisition_all_rule | Material Purcahse Requisitions All | [(1,'=',1)] | ['material_purchase_requisitions.group_purchase_requisition_user', 'purchase.group_purchase_user', 'material_purchase_requisitions.group_purchase_requisition_department'] | - | material_purchase_requisitions |
| rule_mpr_portal_subcontractor | MPR Portal: Subcontractor | [('subcontractor_id', 'child_of', [user.commercial_partner_id.id])] | ['base.group_portal'] | - | mpr_portal |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| purchase.requisition.seq | Purchase Requisition Sequence | EPR | 5 | - | material_purchase_requisitions |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_portal` | RW-- | mpr_portal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `material_purchase_requisitions.group_purchase_requisition_user` | Material Purchase Requisition User | stock.group_stock_user |
| `material_purchase_requisitions.group_purchase_requisition_department` | Material Purchase Requistion Department Manager | base.group_user |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_job_costing_management/models/material_purchase_requisition.py:392 show_picking | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_job_costing_management/models/material_purchase_requisition.py:405 action_show_po | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_job_costing_management_5/models/material_purchase_requisition.py:9 request_purchase | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_asset_mpr/models/material_purchase_requisition.py:28 action_request_lines_to_requisition | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_job_costing_management/models/material_purchase_requisition.py:7 update_material_plan_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_job_costing_management/models/material_purchase_requisition.py:13 _ondelete_requisition | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | material_purchase_requisitions/models/purchase_requisition.py:266 _prepare_po_line | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | material_purchase_requisitions/models/purchase_requisition.py:289 request_stock | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | material_purchase_requisitions/models/purchase_requisition.py:401 set_department | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_job_costing_management/models/material_purchase_requisition.py:263 request_transfer | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_job_costing_management/models/material_purchase_requisition.py:298 request_purchase | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_job_costing_management_5/models/material_purchase_requisition.py:9 request_purchase | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_job_costing_management/models/material_purchase_requisition.py:349 print_report | Tham chiếu cứng: cc1_requisition_report.bang_danh_gia_va_chap_thuan_chon_ncc_action_report |
| env_ref | Trung bình | xb_job_costing_management/models/material_purchase_requisition.py:447 _get_action_view_picking_purchase | Tham chiếu cứng: stock.view_picking_form |
| sudo | Trung bình | xb_mpr_employee_advance/models/material_purchase_requisition.py:63 action_create_requisition_advance_payment_request | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _prepare_po_line | 4 module Xboss lần lượt ghi đè hàm này (material_purchase_requisitions, material_requisition_cost_sheet, xb_job_costing_management, xb_job_costing_management_manufacturer); chỉ bản cuối và các tầng nó |
| sensitive_button_no_group | Trung bình | material_purchase_requisitions/views/purchase_requisition_view.xml material_purchase_requisition_form_view | Nút Reset to Draft (reset_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | material_purchase_requisitions/models/purchase_requisition.py:68 | Trường reject_manager_id không có trên view nào đã quét |
| field_not_on_view | Thấp | material_purchase_requisitions/models/purchase_requisition.py:126 | Trường manareject_date không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/purchase_requistion.py:65 | Trường purchase_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/material_purchase_requisition.py:42 | Trường job_cost_sheet_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_mpr_employee_advance/models/material_purchase_requisition.py:11 | Trường employee_advance_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Create Picking and PO

Điểm vào: Nút Create Picking and PO trên chứng từ Material Purchase Requisition.
Chuỗi gọi theo thứ tự thực thi:
- request_stock (xb_mpr_employee_advance): models/material_purchase_requisition.py:18
- request_stock (xb_job_costing_management): models/material_purchase_requisition.py:257
- request_stock (material_purchase_requisitions): models/purchase_requisition.py:289
- _prepare_pick_vals (xb_job_costing_management): models/material_purchase_requisition.py:231
- _prepare_pick_vals (material_purchase_requisitions): models/purchase_requisition.py:250
- get_po_domain (xb_job_costing_management): models/material_purchase_requisition.py:389
Kích hoạt ngầm:
- depends: material_purchase_requisitions, xb_job_costing_management, xb_mpr_employee_advance
- constraints: không có
- onchange: không có
- inverse: không có
- ondelete: không có
Dữ liệu tạo/sửa/xóa:
- Tạo mới stock.picking: partner_id (lấy từ user_partner_id của employee), location_id, location_dest_id (ưu tiên từ dest_location_id của yêu cầu, sau đó là của employee, sau đó là của department), picking_type_id, note, custom_requisition_id, origin, company_id.
- Tạo mới stock.move: dựa trên dữ liệu từ _prepare_pick_vals (product_id, product_uom_qty, product_uom, location_id, location_dest_id, name, picking_type_id, picking_id, custom_requisition_line_id, company_id) và bổ sung analytic_distribution, description (nếu có line).
- Cập nhật purchase.order: business_type lấy từ business_type của yêu cầu.
- Cập nhật Material Purchase Requisition: state chuyển sang Picking / Purchase Created.
Tác động phụ:
- email: không có
- chatter: không có
- việc cần làm: không có
- tệp: không có
- hệ thống ngoài: không có
Kiểm quyền trên đường đi:
- sudo bắt đầu tại: dòng 327 (tạo stock.picking), dòng 316 (lấy user_partner_id), dòng 337 (tạo stock.move), dòng 369 (tạo purchase.order), dòng 385 (tạo purchase.order.line).
- Nhóm: Material Purchase Requisition User.
- Lọc công ty: Có (lấy từ công ty của yêu cầu).
Điểm ra: Giá trị trả về của hàm request_stock là True (hoặc bản ghi sau khi tạo).
Rủi ro giao dịch:
- Lỗi bị bắt không savepoint: không có
- commit: không có
- lỗi bị nuốt: không có
- tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp `for rec in self` và `search` đơn hàng mua).

### Confirm

Điểm vào: Nút Confirm trên chứng từ Yêu cầu mua hàng (material.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- requisition_confirm (material_purchase_requisitions, models/purchase_requisition.py:208)
- requisition_confirm (xb_job_costing_management, models/material_purchase_requisition.py:189)
- _check_material_plan_qty (xb_job_costing_management, models/material_purchase_requisition.py:197)
- requisition_confirm (material_purchase_requisitions, models/purchase_requisition.py:208)
Kích hoạt ngầm:
- depends: material_purchase_requisitions, xb_job_costing_management
- constrains/onchange/inverse/ondelete: [?]
Dữ liệu tạo/sửa/xóa:
- Cập nhật employee_confirm_id: lấy từ employee_id.id
- Cập nhật confirm_date: lấy từ fields.Date.today()
- Cập nhật state: gán giá trị 'dept_confirm'
- Cập nhật submission_date: lấy từ fields.Datetime.now()
- Cập nhật cumulative_qty: gọi hàm update_cumulative_qty trên từng dòng requisition_line_ids
Tác động phụ:
- email: [?]
- chatter: [?]
- việc cần làm: [?]
- tệp: [?]
- hệ thống ngoài: [?]
Kiểm quyền trên đường đi:
- sudo bắt đầu ở bước nào: [?]
- nhóm: [?]
- lọc công ty: [?]
Điểm ra: Không có giá trị trả về (None)
Rủi ro giao dịch:
- lỗi bị bắt không savepoint: [?]
- commit: [?]
- lỗi bị nuốt: [?]
- tìm kiếm hay tạo trong vòng lặp: Có thực hiện vòng lặp trên requisition_line_ids để gọi update_cumulative_qty và vòng lặp trên requisition_line_ids để tính toán plan_qtys trong _check_material_plan_qty.

### Approve

Điểm vào: Nút Approve trên chứng từ material.purchase.requisition
Chuỗi gọi theo thứ tự thực thi:
- user_approve (material_purchase_requisitions, models/purchase_requisition.py:238)
- user_approve (xb_job_costing_management, models/material_purchase_requisition.py:378)
- update_material_plan_ids (xb_job_costing_management, models/material_purchase_requisition.py:374)
- update_material_plan_ids (hotfix_xb_job_costing_management, models/material_purchase_requisition.py:7)
Kích hoạt ngầm: [?]
Dữ liệu tạo/sửa/xóa:
- user_approve (material_purchase_requisitions): Cập nhật userrapp_date (ngày hiện tại), approve_employee_id (nhân viên tương ứng với self.env.uid), state ('approve')
- update_material_plan_ids (xb_job_costing_management): Cập nhật product_uom_qty của các bản kế hoạch vật tư lấy từ hàm _material_plans_to_sync_qty()
- update_material_plan_ids (hotfix_xb_job_costing_management): Cập nhật product_uom_qty của các bản kế hoạch vật tư tìm kiếm qua requisition_line_ids
Tác động phụ: không có
Kiểm quyền trên đường đi: Không có sudo, không có lọc công ty
Điểm ra: Không có giá trị trả về
Rủi ro giao dịch:
- Tìm kiếm trong vòng lặp: self.env['hr.employee'].search trong hàm user_approve (material_purchase_requisitions)
- Lỗi bị nuốt: [?] (cần kiểm tra file models/purchase_requisition.py để xác định xử lý ngoại lệ)
- Lỗi không savepoint: [?] (cần kiểm tra file models/purchase_requisition.py để xác định xử lý ngoại lệ)

### Internal Picking

Điểm vào: Nút Internal Picking trên chứng từ yêu cầu mua hàng (material.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- show_picking (xb_job_costing_management, models/material_purchase_requisition.py:392)
- get_picking_domain (xb_job_costing_management, models/material_purchase_requisition.py:386)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có (không sử dụng sudo, không có lọc công ty cụ thể trong code)
Điểm ra: Dictionary chứa thông tin hành động cửa sổ (action) với domain lọc theo ID yêu cầu mua hàng và context tắt tạo mới
Rủi ro giao dịch: Không có

### Purchase Order

Điểm vào: Nút Purchase Order trên chứng từ Yêu cầu mua hàng (model.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- action_show_po (xb_job_costing_management, models/material_purchase_requisition.py:405)
- get_po_domain (xb_job_costing_management, models/material_purchase_requisition.py:389)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: purchase_action (dict) chứa domain lọc theo custom_requisition_id và context tạo mới bằng False
Rủi ro giao dịch: Không có

### Create Picking

Điểm vào: Nút Create Picking trên chứng từ material.purchase.requisition
Chuỗi gọi theo thứ tự thực thi:
- action_request_lines_to_requisition (xb_account_asset_mpr, models/material_purchase_requisition.py:28)
- _check_have_product_before_state_stock (xb_account_asset_mpr, models/material_purchase_requisition.py:41)
- action_request_lines_to_requisition (xb_job_costing_management, models/material_purchase_requisition.py:354)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa:
- default_mpr_id: lấy từ self.id của bản ghi hiện tại
- context: gộp từ action context và env_context
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có sudo, kiểm tra quyền dựa trên nhóm Material Purchase Requisition User, lọc công ty mặc định của hệ thống
Điểm ra: action dict để mở cửa sổ wizard
Rủi ro giao dịch: Không có
Lưu ý: Hàm _check_have_product_before_state_stock kiểm tra điều kiện sản phẩm dựa trên giá trị default_mode_of_fetch trong context [?] (cần kiểm tra file định nghĩa action để xác định giá trị mặc định của mode_of_fetch).

### Reset to Draft

Điểm vào: Nút Reset to Draft trên chứng từ material.purchase.requisition
Chuỗi gọi theo thứ tự thực thi:
- reset_draft (material_purchase_requisitions, models/purchase_requisition.py:245)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa:
- Trạng thái (state) được gán giá trị 'draft'
Tác động phụ: không có
Kiểm quyền trên đường đi: Chưa xác định [?]
Điểm ra: Không có giá trị trả về
Rủi ro giao dịch: Chưa xác định [?]

### Reject

Điểm vào: Nút Reject trên chứng từ Yêu cầu mua hàng (material.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- requisition_reject (material_purchase_requisitions, models/purchase_requisition.py:218)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường state thành 'reject'
- Cập nhật trường reject_employee_id bằng kết quả tìm kiếm nhân viên có user_id bằng người dùng hiện tại (giới hạn 1 bản ghi)
- Cập nhật trường userreject_date bằng ngày hiện tại
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty (company filter)
- Không có kiểm tra nhóm quyền cụ thể trong hàm
Điểm ra:
- Không có giá trị trả về (None)
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp (ngoại trừ việc search nhân viên trong vòng lặp trên self)

### Department Approve

Điểm vào: Nút Department Approve trên chứng từ Yêu cầu mua hàng (material.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- manager_approve (material_purchase_requisitions, models/purchase_requisition.py:225)
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- managerapp_date: Gán giá trị ngày hiện tại (fields.Date.today())
- approve_manager_id: Gán giá trị từ kết quả tìm kiếm bản ghi hr.employee có user_id bằng self.env.uid (giới hạn 1 bản ghi)
- state: Gán giá trị 'ir_approve'
Tác động phụ:
- Không có (các dòng gửi email bị comment)
Kiểm quyền trên đường đi:
- Không có sudo
- Nhóm: Material Purchase Requistion Department Manager
- Lọc công ty: [?] (cần kiểm tra tại models/purchase_requisition.py để xác định rule hoặc domain)
Điểm ra:
- Không có giá trị trả về (hàm không có return)
Rủi ro giao dịch:
- Tìm kiếm bản ghi trong vòng lặp: Hàm manager_approve thực hiện search hr.employee bên trong vòng lặp for rec in self.
- Lỗi bị nuốt: [?] (cần kiểm tra khối try/except tại models/purchase_requisition.py)

### Received

Điểm vào: Nút Received trên chứng từ Yêu cầu mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_received (material_purchase_requisitions, models/purchase_requisition.py:390)
Kích hoạt ngầm: không có
Dữ liệu tạo/sửa/xóa:
- receive_date: cập nhật thành ngày hiện tại
- state: cập nhật thành 'receive'
Tác động phụ: không có
Kiểm quyền trên đường đi: không có
Điểm ra: không có
Rủi ro giao dịch: không có

### Cancel

Điểm vào: Nút Cancel trên chứng từ yêu cầu mua hàng (material.purchase.requisition)
Chuỗi gọi theo thứ tự thực thi:
- action_cancel (material_purchase_requisitions, models/purchase_requisition.py:396)
Kích hoạt ngầm: không có
Dữ liệu tạo/sửa/xóa: Cập nhật trường state thành 'cancel'
Tác động phụ: không có
Kiểm quyền trên đường đi: Không có sudo, kiểm tra quyền qua nhóm user (không bỏ qua phân quyền)
Điểm ra: Không có giá trị trả về
Rủi ro giao dịch: Không có dữ kiện về savepoint, commit hoặc lỗi bị nuốt.

### update_vendors_into_lines

Điểm vào: Nút Cập nhật nhà cung cấp cho tất cả dòng trên chứng từ Yêu cầu mua hàng.
Chuỗi gọi theo thứ tự thực thi:
- update_vendors_into_lines (xb_job_costing_management, models/material_purchase_requisition.py:217)
Kích hoạt ngầm: Không có.
Dữ liệu tạo/sửa/xóa: Cập nhật trường partner_id của các bản ghi trong tập hợp requisition_line_ids bằng giá trị từ trường update_vendor_ids của bản ghi cha.
Tác động phụ: Không có.
Kiểm quyền trên đường đi: Không có.
Điểm ra: Không có.
Rủi ro giao dịch: Không có.

### update_job_cost_sheet

Điểm vào: Nút Cập nhật bảng chi phí công việc trên Yêu cầu mua hàng
Chuỗi gọi theo thứ tự thực thi:
- update_job_cost_sheet (xb_job_costing_management, models/material_purchase_requisition.py:221)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- Xóa: custom_job_costing_line_id của dòng trong requisition_line_ids nếu khác với job_cost_sheet của bản ghi cha
- Sửa: custom_job_costing_id của tất cả dòng trong requisition_line_ids bằng giá trị của job_cost_sheet
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty
- Không có nhóm quyền cụ thể
Điểm ra:
- Không có giá trị trả về (None)
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp

### update_analytic_distribution

Điểm vào: Nút Cập nhật phân bổ phân tích trên chứng từ Yêu cầu mua hàng
Chuỗi gọi theo thứ tự thực thi:
- update_analytic_distribution (xb_job_costing_management, models/material_purchase_requisition.py:208)
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường analytic_distribution của các bản ghi trong requisition_line_ids bằng giá trị analytic_distribution của bản ghi hiện tại
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Nhóm quyền: analytic accounting
- Lọc công ty: [?] (cần kiểm tra tại file models/material_purchase_requisition.py)
Điểm ra:
- Không có giá trị trả về (None)
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp
