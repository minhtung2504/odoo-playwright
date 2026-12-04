# Hồ sơ kỹ thuật: Task Report

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `5ef174b58eb782e026768eda760b407b`). Không chép code.

- report_id: `odoo_job_costing_management:task_report`; loại: In chứng từ; model/xmlid: `odoo_job_costing_management.task_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/task_report_odoo_job_costing_management.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `odoo_job_costing_management` | có | có | pms-scm-frm/odoo_job_costing_management/views/report_reg.xml record odoo_job_costing_management.task_report |
| `job_order_material_consumption` | có | có | pms-scm-frm/job_order_material_consumption/views/task_report_view.xml template job_order_material_consumption.task_report_id_inherit_report_view |
| `odoo_project_team` | không | không | pms-scm-frm/odoo_project_team/views/task_report.xml template odoo_project_team.task_report_inherit_project_team |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/job_order_material_consumption/views/task_report_view.xml`
- `pms-scm-frm/odoo_job_costing_management/views/report_reg.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: odoo_job_costing_management:task_report

- Model: `project.task`; report_type: `qweb-pdf`; report_name: `odoo_job_costing_management.task_report_id`; output_file: `-`
- print_report_name: `-`
- Lớp action: odoo_job_costing_management (pms-scm-frm/odoo_job_costing_management/views/report_reg.xml)

## QWeb
- Template: `odoo_job_costing_management.task_report_id`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: odoo_job_costing_management.task_report_id (pms-scm-frm/odoo_job_costing_management/views/task_report.xml); odoo_project_team.task_report_inherit_project_team (pms-scm-frm/odoo_project_team/views/task_report.xml); job_order_material_consumption.task_report_id_inherit_report_view (pms-scm-frm/job_order_material_consumption/views/task_report_view.xml)

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Project', 'Customer', 'Assignees', 'Assigning Date', 'Deadline']
  - tr foreach=None: [['t-field=doc.project_id.name'], ['t-field=doc.partner_id.name'], ['t-field=user.name'], ['t-field=doc.date_assign'], ['t-field=doc.date_deadline']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Date', 'User', 'Description', 'Analytic Account', 'Duration']
  - tr foreach=doc.timesheet_ids: [['t-field=time.date'], ['t-field=time.user_id.name'], ['t-field=time.name'], ['t-field=time.account_id.name'], ['t-field=time.unit_amount']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Initially Planned Hours', 'Effective Hours', 'Remaining Hours']
  - tr foreach=None: [['t-field=doc.allocated_hours'], ['t-field=doc.effective_hours'], ['t-field=doc.remaining_hours']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Task Title', 'Project', 'Assigned To', 'Intially Planned Hours', 'Remaining Hours', 'Stage']
  - tr foreach=doc.child_task_ids: [['t-field=subtask.name'], ['t-field=subtask.project_id.name'], ['t-field=user.name'], ['t-field=subtask.allocated_hours'], ['t-field=subtask.remaining_hours'], ['t-field=subtask.stage_id.name']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Product', 'Description', 'Quantity', 'Unit of Measure']
  - tr foreach=doc.material_plan_ids: [['t-field=plan.product_id.name'], ['t-field=plan.description'], ['t-field=plan.product_uom_qty'], ['t-field=plan.product_uom.name']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Product', 'Description', 'Quantity', 'Unit of Measure']
  - tr foreach=doc.consumed_material_ids: [['t-field=consumed.product_id.name'], ['t-field=consumed.description'], ['t-field=consumed.product_uom_qty'], ['t-field=consumed.product_uom.name']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Reference', 'Destination Location Zone', 'Requisition Date', 'Analytic Account', 'Status']
  - tr foreach=doc.picking_ids: [['t-field=picking.name'], ['t-field=picking.location_id.name'], ['t-field=picking.request_date'], ['t-field=picking.analytic_account_id.name'], ['t-field=picking.state']]

Bảng trong `odoo_job_costing_management.task_report_id`: th = ['Requisition Type', 'Date', 'Product', 'Description']
  - tr foreach=doc.move_ids: [['t-field=move.requisition_type'], ['t-field=move.create_date'], ['t-field=move.product_id.name'], ['t-field=move.description']]

Bảng trong `job_order_material_consumption.task_report_id_inherit_report_view`: th = ['Product', 'Description', 'Quantity', 'Unit of Measure']
  - tr foreach=doc.stock_move_id: [['t-field=stocks_move.product_id.name'], ['t-field=stocks_move.name'], ['t-field=stocks_move.product_uom_qty'], ['t-field=stocks_move.product_uom.name']]

Vòng lặp: `doc in docs`; `user in doc.user_ids`; `time in doc.timesheet_ids`; `subtask in doc.child_task_ids`; `user in subtask.user_ids`; `plan in doc.material_plan_ids`; `consumed in doc.consumed_material_ids`; `picking in doc.picking_ids`; `move in doc.move_ids`; `stocks_move in doc.stock_move_id`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.stage_id.name'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'user.name'}`
- `{'tag': 'span', 't-field': 'doc.date_assign'}`
- `{'tag': 'span', 't-field': 'doc.date_deadline'}`
- `{'tag': 'span', 't-field': 'time.date'}`
- `{'tag': 'span', 't-field': 'time.user_id.name'}`
- `{'tag': 'span', 't-field': 'time.name'}`
- `{'tag': 'span', 't-field': 'time.account_id.name'}`
- `{'tag': 'span', 't-field': 'time.unit_amount'}`
- `{'tag': 'span', 't-field': 'doc.allocated_hours'}`
- `{'tag': 'span', 't-field': 'doc.effective_hours'}`
- `{'tag': 'span', 't-field': 'doc.remaining_hours'}`
- `{'tag': 'span', 't-field': 'subtask.name'}`
- `{'tag': 'span', 't-field': 'subtask.project_id.name'}`
- `{'tag': 'span', 't-field': 'user.name'}`
- `{'tag': 'span', 't-field': 'subtask.allocated_hours'}`
- `{'tag': 'span', 't-field': 'subtask.remaining_hours'}`
- `{'tag': 'span', 't-field': 'subtask.stage_id.name'}`
- `{'tag': 'span', 't-field': 'plan.product_id.name'}`
- `{'tag': 'span', 't-field': 'plan.description'}`
- `{'tag': 'span', 't-field': 'plan.product_uom_qty'}`
- `{'tag': 'span', 't-field': 'plan.product_uom.name'}`
- `{'tag': 'span', 't-field': 'consumed.product_id.name'}`
- `{'tag': 'span', 't-field': 'consumed.description'}`
- `{'tag': 'span', 't-field': 'consumed.product_uom_qty'}`
- `{'tag': 'span', 't-field': 'consumed.product_uom.name'}`
- `{'tag': 'span', 't-field': 'picking.name'}`
- `{'tag': 'span', 't-field': 'picking.location_id.name'}`
- `{'tag': 'span', 't-field': 'picking.request_date'}`
- `{'tag': 'span', 't-field': 'picking.analytic_account_id.name'}`
- `{'tag': 'span', 't-field': 'picking.state'}`
- `{'tag': 'span', 't-field': 'move.requisition_type'}`
- `{'tag': 'span', 't-field': 'move.create_date'}`
- `{'tag': 'span', 't-field': 'move.product_id.name'}`
- `{'tag': 'span', 't-field': 'move.description'}`
- `{'tag': 'span', 't-field': 'doc.project_team_id'}`
- `{'tag': 'span', 't-field': 'stocks_move.product_id.name'}`
- `{'tag': 'span', 't-field': 'stocks_move.name'}`
- `{'tag': 'span', 't-field': 'stocks_move.product_uom_qty'}`
- `{'tag': 'span', 't-field': 'stocks_move.product_uom.name'}`

## Kiểm tra trường
- Biến: {'user in doc.user_ids': 'res.users', 'time in doc.timesheet_ids': 'account.analytic.line', 'subtask in doc.child_task_ids': 'project.task', 'user in subtask.user_ids': 'res.users', 'plan in doc.material_plan_ids': 'material.plan', 'consumed in doc.consumed_material_ids': 'consumed.material', 'picking in doc.picking_ids': 'material.purchase.requisition', 'move in doc.move_ids': 'material.purchase.requisition.line', 'stocks_move in doc.stock_move_id': 'stock.move'}
- Số chuỗi đã dò: 49
- Không thấy trường thiếu.
