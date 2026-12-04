# Hồ sơ kỹ thuật: Purchase Requisition

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `9d367feeb1d9992c00f0c2be64fb4287`). Không chép code.

- report_id: `material_purchase_requisitions:report_purchase_requisition`; loại: In chứng từ; model/xmlid: `material_purchase_requisitions.report_purchase_requisition`
- Tài liệu người dùng: `mua_hang/reports/purchase_requisition.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `material_purchase_requisitions` | có | có | pms-scm-frm/material_purchase_requisitions/report/purchase_requisition_report.xml record material_purchase_requisitions.report_purchase_requisition |
| `odoo_job_costing_management` | có | có | pms-scm-frm/odoo_job_costing_management/report/purchase_requisition_report.xml template odoo_job_costing_management.purchase_requisition_inherit_project |
| `cc1_requisition_report` | có | có | pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml record material_purchase_requisitions.report_purchase_requisition |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml`
- `pms-scm-frm/material_purchase_requisitions/report/purchase_requisition_report.xml`
- `pms-scm-frm/odoo_job_costing_management/report/purchase_requisition_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: material_purchase_requisitions:report_purchase_requisition

- Model: `material.purchase.requisition`; report_type: `qweb-pdf`; report_name: `material_purchase_requisitions.purchase_requisition`; output_file: `xlsx`
- print_report_name: `'CC1-CU & CT-30-01-PURCHASE REQUISITION - %s'% (object.name or 'N/A')`
- Lớp action: cc1_requisition_report (pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml); material_purchase_requisitions (pms-scm-frm/material_purchase_requisitions/report/purchase_requisition_report.xml)

## QWeb
- Template: `material_purchase_requisitions.purchase_requisition`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: material_purchase_requisitions.purchase_requisition (pms-scm-frm/material_purchase_requisitions/report/purchase_requisition_report.xml); odoo_job_costing_management.purchase_requisition_inherit_project (pms-scm-frm/odoo_job_costing_management/report/purchase_requisition_report.xml)

Bảng trong `material_purchase_requisitions.purchase_requisition`: th = []
  - tr foreach=None: [['Employee'], ['t-field=doc.employee_id'], ['Requisition Date'], ['t-field=doc.request_date']]
  - tr foreach=None: [['Department'], ['t-field=doc.department_id.name'], ['Received Date'], ['t-field=doc.receive_date']]
  - tr foreach=None: [['Requisition Responsible'], ['t-field=doc.requisiton_responsible_id.sudo().name'], ['Requisition Deadline'], ['t-field=doc.date_end']]
  - tr foreach=None: [['Company'], ['t-field=doc.company_id.name'], ['Analytic Account'], ['t-field=doc.analytic_account_id.name']]

Bảng trong `material_purchase_requisitions.purchase_requisition`: th = []
  - tr foreach=None: [['Confirmed By'], ['t-field=doc.employee_confirm_id'], ['Confirmed Date'], ['t-field=doc.confirm_date']]
  - tr foreach=None: [['Department Manager'], ['t-field=doc.approve_manager_id'], ['Department Approval Date'], ['t-field=doc.managerapp_date']]
  - tr foreach=None: [['Approved By'], ['t-field=doc.approve_employee_id'], ['Approved Date'], ['t-field=doc.userrapp_date']]
  - tr foreach=None: [['Rejected By'], ['t-field=doc.reject_employee_id'], ['Rejected Date'], ['t-field=doc.userreject_date']]

Bảng trong `material_purchase_requisitions.purchase_requisition`: th = []
  - tr foreach=None: [['Source Location'], ['t-field=doc.location_id.name'], ['Destination Location'], ['t-field=doc.dest_location_id.name']]
  - tr foreach=None: [['Internal Picking'], ['t-field=doc.delivery_picking_id.name'], [''], ['']]

Bảng trong `material_purchase_requisitions.purchase_requisition`: th = []
  - tr foreach=None: [['t-field=doc.reason']]

Bảng trong `material_purchase_requisitions.purchase_requisition`: th = []
  - tr foreach=None: [['Requisition Action'], ['Product'], ['Description'], ['Quantity'], ['Unit of Measure'], ['Vendors']]
  - tr foreach=doc.requisition_line_ids: [['t-field=line.requisition_type'], ['t-field=line.product_id.display_name'], ['t-field=line.product_id.display_name'], ['t-esc=line.qty'], ['t-esc=line.uom.name'], ['t-field=vendore.name']]

Vòng lặp: `doc in docs`; `line in doc.requisition_line_ids`; `vendore in line.partner_id`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.state'}`
- `{'tag': 'span', 't-field': 'doc.employee_id'}`
- `{'tag': 'span', 't-field': 'doc.request_date'}`
- `{'tag': 'span', 't-field': 'doc.department_id.name'}`
- `{'tag': 'span', 't-field': 'doc.receive_date'}`
- `{'tag': 'span', 't-field': 'doc.requisiton_responsible_id.sudo().name'}`
- `{'tag': 'span', 't-field': 'doc.date_end'}`
- `{'tag': 'span', 't-field': 'doc.company_id.name'}`
- `{'tag': 'span', 't-field': 'doc.analytic_account_id.name'}`
- `{'tag': 'span', 't-field': 'doc.employee_confirm_id'}`
- `{'tag': 'span', 't-field': 'doc.confirm_date'}`
- `{'tag': 'span', 't-field': 'doc.approve_manager_id'}`
- `{'tag': 'span', 't-field': 'doc.managerapp_date'}`
- `{'tag': 'span', 't-field': 'doc.approve_employee_id'}`
- `{'tag': 'span', 't-field': 'doc.userrapp_date'}`
- `{'tag': 'span', 't-field': 'doc.reject_employee_id'}`
- `{'tag': 'span', 't-field': 'doc.userreject_date'}`
- `{'tag': 'span', 't-field': 'doc.location_id.name'}`
- `{'tag': 'span', 't-field': 'doc.dest_location_id.name'}`
- `{'tag': 'span', 't-field': 'doc.delivery_picking_id.name'}`
- `{'tag': 'span', 't-field': 'doc.reason'}`
- `{'tag': 'span', 't-field': 'line.requisition_type'}`
- `{'tag': 'span', 't-field': 'line.product_id.display_name'}`
- `{'tag': 'span', 't-field': 'line.product_id.display_name'}`
- `{'tag': 'span', 't-esc': 'line.qty'}`
- `{'tag': 'span', 't-esc': 'line.uom.name'}`
- `{'tag': 'span', 't-field': 'vendore.name'}`
- `{'tag': 'span', 't-field': 'doc.task_id.name'}`
- `{'tag': 'span', 't-field': 'doc.task_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`

## Kiểm tra trường
- Biến: {'line in doc.requisition_line_ids': 'material.purchase.requisition.line', 'vendore in line.partner_id': 'res.partner'}
- Số chuỗi đã dò: 30
- Không thấy trường thiếu.
