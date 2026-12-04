# Hồ sơ kỹ thuật: Job Costing

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `2ef1c1c06fe726091195dba27c940e81`). Không chép code.

- report_id: `odoo_job_costing_management:job_costing_report`; loại: In chứng từ; model/xmlid: `odoo_job_costing_management.job_costing_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/job_costing.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `odoo_job_costing_management` | có | có | pms-scm-frm/odoo_job_costing_management/report/job_costing_report.xml record odoo_job_costing_management.job_costing_report |
| `job_costing_cost_actual` | có | có | pms-scm-frm/job_costing_cost_actual/report/job_costing_report.xml template job_costing_cost_actual.report_job_costing_cost |
| `material_requisition_cost_sheet` | có | có | pms-scm-frm/material_requisition_cost_sheet/views/job_cost_report.xml template material_requisition_cost_sheet.actual_requisition_quantity_report |
| `odoo_job_costing_management_ext` | có | có | pms-scm-frm/odoo_job_costing_management_ext/views/job_costing_report.xml template odoo_job_costing_management_ext.job_costing_report_inherit_labour_type_wise |
| `odoo_job_costing_progress_billing` | có | có | pms-scm-frm/odoo_job_costing_progress_billing/views/job_costing_report.xml template odoo_job_costing_progress_billing.report_job_costing_inherit_sale_price |
| `odoo_project_team` | không | không | pms-scm-frm/odoo_project_team/views/job_costing_report.xml template odoo_project_team.report_job_costing_add_project_team |
| `cc1_pms_report` | có | có | pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml record odoo_job_costing_management.job_costing_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml`
- `pms-scm-frm/job_costing_cost_actual/report/job_costing_report.xml`
- `pms-scm-frm/material_requisition_cost_sheet/views/job_cost_report.xml`
- `pms-scm-frm/odoo_job_costing_management/report/job_costing_report.xml`
- `pms-scm-frm/odoo_job_costing_management_ext/views/job_costing_report.xml`
- `pms-scm-frm/odoo_job_costing_progress_billing/views/job_costing_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: odoo_job_costing_management:job_costing_report

- Model: `job.costing`; report_type: `qweb-pdf`; report_name: `odoo_job_costing_management.report_job_costing`; output_file: `-`
- print_report_name: `-`
- Lớp action: odoo_job_costing_management (pms-scm-frm/odoo_job_costing_management/report/job_costing_report.xml); cc1_pms_report (pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml)

## QWeb
- Template: `odoo_job_costing_management.report_job_costing`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: odoo_job_costing_management.report_job_costing (pms-scm-frm/odoo_job_costing_management/report/job_costing_report.xml); odoo_job_costing_management_ext.job_costing_report_inherit_labour_type_wise (pms-scm-frm/odoo_job_costing_management_ext/views/job_costing_report.xml); odoo_project_team.report_job_costing_add_project_team (pms-scm-frm/odoo_project_team/views/job_costing_report.xml); job_costing_cost_actual.report_job_costing_cost (pms-scm-frm/job_costing_cost_actual/report/job_costing_report.xml); odoo_job_costing_progress_billing.report_job_costing_inherit_sale_price (pms-scm-frm/odoo_job_costing_progress_billing/views/job_costing_report.xml); material_requisition_cost_sheet.actual_requisition_quantity_report (pms-scm-frm/material_requisition_cost_sheet/views/job_cost_report.xml)

Bảng trong `odoo_job_costing_management.report_job_costing`: th = []
  - tr foreach=None: [['Name'], ['t-field=doc.name'], ['Create Date'], ['t-field=doc.start_date']]
  - tr foreach=None: [['Project'], ['t-field=doc.project_id.name'], ['Closed Date'], ['t-field=doc.complete_date']]
  - tr foreach=None: [['Analytic Account'], ['t-field=doc.analytic_id.name'], ['Created By'], ['t-field=doc.user_id.name']]
  - tr foreach=None: [['Job Order'], ['t-field=doc.task_id.name'], ['Currency'], ['t-field=doc.currency_id.name']]
  - tr foreach=None: [['Issue'], [''], ['Company'], ['t-field=doc.company_id.name']]
  - tr foreach=None: [['Customer'], ['t-field=doc.partner_id.name'], ['Description'], ['t-field=doc.description']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Date', 'Job Type', 'Product', 'Description', 'Reference', 'Quantity', 'Cost / Unit', 'Actual Purchased Quantity', 'Actual Invoice Quantity', 'Total']
  - tr foreach=doc.job_cost_line_ids: [['t-field=material_line.date'], ['t-field=material_line.job_type_id.name'], ['t-field=material_line.product_id.name'], ['t-field=material_line.description'], ['t-field=material_line.reference'], ['t-field=material_line.product_qty', 't-field=material_line.uom_id'], ['t-field=material_line.cost_price'], ['t-field=material_line.actual_quantity'], ['t-field=material_line.actual_invoice_quantity'], ['t-field=material_line.total_cost']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Date', 'Job Type', 'Product', 'Description', 'Reference', 'Hours', 'Cost / Unit', 'Actual Timesheet hours', 'Total']
  - tr foreach=doc.job_labour_line_ids: [['t-field=labor_line.date'], ['t-field=labor_line.job_type_id.name'], ['t-field=labor_line.product_id.name'], ['t-field=labor_line.description'], ['t-field=labor_line.reference'], ["t-esc='%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/100*60))"], ['t-field=labor_line.cost_price'], ["t-esc='%02d:%02d' % (int(str(labor_line.actual_hour).split('.')[0]), int(float(str('%.2f' % labor_line.actual_hour).split('.')[1])/100*60))"], ['t-esc=labor_line.total_cost']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Date', 'Job Type', 'Product', 'Description', 'Reference', 'Basis', 'Quantity', 'Cost / Unit', 'Actual Purchased Quantity', 'Actual Invoice Quantity', 'Total']
  - tr foreach=doc.job_overhead_line_ids: [['t-field=overhead_line.date'], ['t-field=overhead_line.job_type_id.name'], ['t-field=overhead_line.product_id.name'], ['t-field=overhead_line.description'], ['t-field=overhead_line.reference'], ['t-field=overhead_line.basis'], ['t-field=overhead_line.product_qty'], ['t-field=overhead_line.cost_price'], ['t-field=overhead_line.actual_quantity'], ['t-field=overhead_line.actual_invoice_quantity'], ['t-esc=overhead_line.total_cost']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = []
  - tr foreach=None: [['Total Material Cost'], ['t-esc=doc.material_total']]
  - tr foreach=None: [['Total Labour Cost'], ['t-esc=doc.labor_total']]
  - tr foreach=None: [['Total Overhead Cost'], ['t-esc=doc.overhead_total']]
  - tr foreach=None: [['Total Cost'], ['t-esc=doc.jobcost_total']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Order', 'Order Date', 'Description', 'Job Cost', 'Job Cost Line', 'Vendor', 'Product', 'Quantity', 'Unit Price', 'Total']
  - tr foreach=doc.purchase_order_line_ids: [['t-field=po_line.order_id.name'], ['t-field=po_line.date_order'], ['t-field=po_line.name'], ['t-field=po_line.job_cost_id.name'], ['t-field=po_line.job_cost_line_id.description'], ['t-field=po_line.partner_id.name'], ['t-field=po_line.product_id.name'], ['t-field=po_line.product_qty', 't-field=po_line.product_uom'], ['t-field=po_line.price_unit'], ['t-field=po_line.price_subtotal', 't-field=po_line.price_total']]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Date', 'User', 'Description', 'Start Time', 'End Time', 'Job Cost', 'Job Cost Line', 'Project', 'Task', 'Duration']
  - tr foreach=doc.timesheet_line_ids: [['t-field=timesheet_line.date'], ['t-field=timesheet_line.user_id.name'], ['t-field=timesheet_line.name'], ["t-esc='%02d:%02d' % (int(str(timesheet_line.start_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.start_time).split('.')[1])/100*60))"], ["t-esc='%02d:%02d' % (int(str(timesheet_line.end_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.end_time).split('.')[1])/100*60))"], ['t-field=timesheet_line.job_cost_id.name'], ['t-field=timesheet_line.job_cost_line_id.description'], ['t-field=timesheet_line.project_id.name'], ['t-field=timesheet_line.task_id.name'], ["t-esc='%02d:%02d' % (int(str(timesheet_line.unit_amount).split('.')[0]), int(float(str('%.2f' % timesheet_line.unit_amount).split('.')[1])/100*60))"]]

Bảng trong `odoo_job_costing_management.report_job_costing`: th = ['Vendor', 'Description', 'Product', 'Job Cost', 'Job Cost Line', 'Account', 'Analytic Account', 'Quantity', 'Unit Price', 'Discount', 'Total Amount']
  - tr foreach=doc.account_invoice_line_ids: [['t-field=invoice_line.partner_id.name'], ['t-field=invoice_line.name'], ['t-field=invoice_line.product_id.name'], ['t-field=invoice_line.job_cost_id.name'], ['t-field=invoice_line.job_cost_line_id.description'], ['t-field=invoice_line.account_id.name'], [''], ['t-field=invoice_line.quantity', 't-field=invoice_line.product_uom_id.name'], ['t-field=invoice_line.price_unit'], ['t-field=invoice_line.discount'], ['t-field=invoice_line.price_subtotal']]

Bảng trong `odoo_job_costing_management_ext.job_costing_report_inherit_labour_type_wise`: th = ['Date', 'Job Type', 'Product', 'Description', 'Reference', 'Planned Qty', 'Cost / Unit', 'Actual Timesheet hours', 'Actual Purchased Quantity', 'Actual Vendor Bill Quantity', 'Total']
  - tr foreach=doc.job_labour_line_ids: [['t-field=labor_line.date'], ['t-field=labor_line.job_type_id.name'], ['t-field=labor_line.product_id.name'], ['t-field=labor_line.description'], ['t-field=labor_line.reference'], ['t-field=labor_line.product_qty', 't-field=labor_line.uom_id'], ['t-field=labor_line.cost_price'], ['t-esc=labor_line.actual_hour'], ['t-field=labor_line.actual_quantity'], ['t-field=labor_line.actual_invoice_quantity'], ['t-esc=labor_line.total_cost']]

Bảng trong `odoo_job_costing_management_ext.job_costing_report_inherit_labour_type_wise`: th = ['Date', 'Job Type', 'Product', 'Description', 'Reference', 'Hours', 'Cost / Unit', 'Actual Timesheet hours', 'Total']
  - tr foreach=doc.job_labour_line_ids: [['t-field=labor_line.date'], ['t-field=labor_line.job_type_id.name'], ['t-field=labor_line.product_id.name'], ['t-field=labor_line.description'], ['t-field=labor_line.reference'], ['t-esc=labor_line.hours'], ['t-field=labor_line.cost_price'], ['t-esc=labor_line.actual_hour'], ['t-esc=labor_line.total_cost']]

Bảng trong `job_costing_cost_actual.report_job_costing_cost`: th = ['Date', 'Job Type', 'Product', 'Description', 'Total', 'Actual Purchased Cost', 'Actual Invoice Cost']
  - tr foreach=doc.job_cost_line_ids: [['t-field=material_line.date'], ['t-field=material_line.job_type_id.name'], ['t-field=material_line.product_id.name'], ['t-field=material_line.description'], ['t-field=material_line.total_cost'], ['t-field=material_line.actual_purchase_cost'], ['t-field=material_line.actual_vendor_cost']]

Bảng trong `job_costing_cost_actual.report_job_costing_cost`: th = ['Date', 'Job Type', 'Product', 'Description', 'Hours', 'Total', 'Actual Timesheet Cost']
  - tr foreach=doc.job_labour_line_ids: [['t-field=labor_line.date'], ['t-field=labor_line.job_type_id.name'], ['t-field=labor_line.product_id.name'], ['t-field=labor_line.description'], ["t-esc='%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/100*60))"], ['t-field=labor_line.actual_timesheet_cost'], ['t-esc=labor_line.total_cost']]

Bảng trong `job_costing_cost_actual.report_job_costing_cost`: th = ['Date', 'Job Type', 'Product', 'Description', 'Basis', 'Quantity', 'Total', 'Actual Purchased Cost', 'Actual Invoice Cost']
  - tr foreach=doc.job_overhead_line_ids: [['t-field=overhead_line.date'], ['t-field=overhead_line.job_type_id.name'], ['t-field=overhead_line.product_id.name'], ['t-field=overhead_line.description'], ['t-field=overhead_line.basis'], ['t-field=overhead_line.product_qty'], ['t-esc=overhead_line.total_cost'], ['t-field=overhead_line.actual_purchase_cost'], ['t-field=overhead_line.actual_vendor_cost']]

Vòng lặp: `doc in docs`; `material_line in doc.job_cost_line_ids`; `labor_line in doc.job_labour_line_ids`; `overhead_line in doc.job_overhead_line_ids`; `po_line in doc.purchase_order_line_ids`; `timesheet_line in doc.timesheet_line_ids`; `invoice_line in doc.account_invoice_line_ids`; `labor_line in doc.job_labour_line_ids`; `labor_line in doc.job_labour_line_ids`; `tag in doc.tag_ids`; `material_line in doc.job_cost_line_ids`; `labor_line in doc.job_labour_line_ids`; `overhead_line in doc.job_overhead_line_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.number'}`
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.start_date'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`
- `{'tag': 'span', 't-field': 'doc.complete_date'}`
- `{'tag': 'span', 't-field': 'doc.analytic_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.task_id.name'}`
- `{'tag': 'span', 't-field': 'doc.currency_id.name'}`
- `{'tag': 'span', 't-field': 'doc.company_id.name'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'doc.description'}`
- `{'tag': 'span', 't-field': 'doc.so_number'}`
- `{'tag': 'span', 't-field': 'material_line.date'}`
- `{'tag': 'span', 't-field': 'material_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'material_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'material_line.description'}`
- `{'tag': 'span', 't-field': 'material_line.reference'}`
- `{'tag': 'span', 't-field': 'material_line.product_qty'}`
- `{'tag': 'span', 't-field': 'material_line.uom_id'}`
- `{'tag': 'span', 't-field': 'material_line.cost_price'}`
- `{'tag': 'span', 't-field': 'material_line.actual_quantity'}`
- `{'tag': 'span', 't-field': 'material_line.actual_invoice_quantity'}`
- `{'tag': 'span', 't-field': 'material_line.total_cost'}`
- `{'tag': 'span', 't-field': 'labor_line.date'}`
- `{'tag': 'span', 't-field': 'labor_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.description'}`
- `{'tag': 'span', 't-field': 'labor_line.reference'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-field': 'labor_line.cost_price'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(labor_line.actual_hour).split('.')[0]), int(float(str('%.2f' % labor_line.actual_hour).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-esc': 'labor_line.total_cost'}`
- `{'tag': 'span', 't-field': 'overhead_line.date'}`
- `{'tag': 'span', 't-field': 'overhead_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'overhead_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'overhead_line.description'}`
- `{'tag': 'span', 't-field': 'overhead_line.reference'}`
- `{'tag': 'span', 't-field': 'overhead_line.basis'}`
- `{'tag': 'span', 't-field': 'overhead_line.product_qty'}`
- `{'tag': 'span', 't-field': 'overhead_line.cost_price'}`
- `{'tag': 'span', 't-field': 'overhead_line.actual_quantity'}`
- `{'tag': 'span', 't-field': 'overhead_line.actual_invoice_quantity'}`
- `{'tag': 'span', 't-esc': 'overhead_line.total_cost'}`
- `{'tag': 'span', 't-esc': 'doc.material_total'}`
- `{'tag': 'span', 't-esc': 'doc.labor_total'}`
- `{'tag': 'span', 't-esc': 'doc.overhead_total'}`
- `{'tag': 'span', 't-esc': 'doc.jobcost_total'}`
- `{'tag': 'span', 't-field': 'po_line.order_id.name'}`
- `{'tag': 'span', 't-field': 'po_line.date_order'}`
- `{'tag': 'span', 't-field': 'po_line.name'}`
- `{'tag': 'span', 't-field': 'po_line.job_cost_id.name'}`
- `{'tag': 'span', 't-field': 'po_line.job_cost_line_id.description'}`
- `{'tag': 'span', 't-field': 'po_line.partner_id.name'}`
- `{'tag': 'span', 't-field': 'po_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'po_line.product_qty'}`
- `{'tag': 'span', 't-field': 'po_line.product_uom'}`
- `{'tag': 'span', 't-field': 'po_line.price_unit'}`
- `{'tag': 'span', 't-field': 'po_line.price_subtotal'}`
- `{'tag': 'span', 't-field': 'po_line.price_total'}`
- `{'tag': 'span', 't-field': 'timesheet_line.date'}`
- `{'tag': 'span', 't-field': 'timesheet_line.user_id.name'}`
- `{'tag': 'span', 't-field': 'timesheet_line.name'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(timesheet_line.start_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.start_time).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(timesheet_line.end_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.end_time).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-field': 'timesheet_line.job_cost_id.name'}`
- `{'tag': 'span', 't-field': 'timesheet_line.job_cost_line_id.description'}`
- `{'tag': 'span', 't-field': 'timesheet_line.project_id.name'}`
- `{'tag': 'span', 't-field': 'timesheet_line.task_id.name'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(timesheet_line.unit_amount).split('.')[0]), int(float(str('%.2f' % timesheet_line.unit_amount).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-field': 'invoice_line.partner_id.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.job_cost_id.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.job_cost_line_id.description'}`
- `{'tag': 'span', 't-field': 'invoice_line.account_id.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.quantity'}`
- `{'tag': 'span', 't-field': 'invoice_line.product_uom_id.name'}`
- `{'tag': 'span', 't-field': 'invoice_line.price_unit'}`
- `{'tag': 'span', 't-field': 'invoice_line.discount'}`
- `{'tag': 'span', 't-field': 'invoice_line.price_subtotal'}`
- `{'tag': 'span', 't-field': 'labor_line.date'}`
- `{'tag': 'span', 't-field': 'labor_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.description'}`
- `{'tag': 'span', 't-field': 'labor_line.reference'}`
- `{'tag': 'span', 't-field': 'labor_line.product_qty'}`
- `{'tag': 'span', 't-field': 'labor_line.uom_id'}`
- `{'tag': 'span', 't-field': 'labor_line.cost_price'}`
- `{'tag': 'span', 't-esc': 'labor_line.actual_hour'}`
- `{'tag': 'span', 't-field': 'labor_line.actual_quantity'}`
- `{'tag': 'span', 't-field': 'labor_line.actual_invoice_quantity'}`
- `{'tag': 'span', 't-esc': 'labor_line.total_cost'}`
- `{'tag': 'span', 't-field': 'labor_line.date'}`
- `{'tag': 'span', 't-field': 'labor_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.description'}`
- `{'tag': 'span', 't-field': 'labor_line.reference'}`
- `{'tag': 'span', 't-esc': 'labor_line.hours'}`
- `{'tag': 'span', 't-field': 'labor_line.cost_price'}`
- `{'tag': 'span', 't-esc': 'labor_line.actual_hour'}`
- `{'tag': 'span', 't-esc': 'labor_line.total_cost'}`
- `{'tag': 'span', 't-field': 'doc.project_team_id'}`
- `{'tag': 'span', 't-field': 'tag.name'}`
- `{'tag': 'span', 't-field': 'material_line.date'}`
- `{'tag': 'span', 't-field': 'material_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'material_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'material_line.description'}`
- `{'tag': 'span', 't-field': 'material_line.total_cost'}`
- `{'tag': 'span', 't-field': 'material_line.actual_purchase_cost'}`
- `{'tag': 'span', 't-field': 'material_line.actual_vendor_cost'}`
- `{'tag': 'span', 't-field': 'labor_line.date'}`
- `{'tag': 'span', 't-field': 'labor_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'labor_line.description'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-field': 'labor_line.actual_timesheet_cost'}`
- `{'tag': 'span', 't-esc': 'labor_line.total_cost'}`
- `{'tag': 'span', 't-field': 'overhead_line.date'}`
- `{'tag': 'span', 't-field': 'overhead_line.job_type_id.name'}`
- `{'tag': 'span', 't-field': 'overhead_line.product_id.name'}`
- `{'tag': 'span', 't-field': 'overhead_line.description'}`
- `{'tag': 'span', 't-field': 'overhead_line.basis'}`
- `{'tag': 'span', 't-field': 'overhead_line.product_qty'}`
- `{'tag': 'span', 't-esc': 'overhead_line.total_cost'}`
- `{'tag': 'span', 't-field': 'overhead_line.actual_purchase_cost'}`
- `{'tag': 'span', 't-field': 'overhead_line.actual_vendor_cost'}`
- `{'tag': 'span', 't-field': 'doc.billable_method'}`
- `{'tag': 'span', 't-field': 'material_line.sale_price'}`
- `{'tag': 'span', 't-field': 'material_line.invoice_qty'}`
- `{'tag': 'span', 't-field': 'material_line.billable'}`
- `{'tag': 'span', 't-esc': "'%02d:%02d' % (int(str(labor_line.invoice_hours).split('.')[0]), int(float(str('%.2f' % labor_line.invoice_hours).split('.')[1])/100*60))"}`
- `{'tag': 'span', 't-field': 'labor_line.billable'}`
- `{'tag': 'span', 't-field': 'overhead_line.sale_price'}`
- `{'tag': 'span', 't-field': 'overhead_line.invoice_qty'}`
- `{'tag': 'span', 't-field': 'overhead_line.billable'}`
- `{'tag': 'span', 't-field': 'material_line.actual_requisition_qty'}`
- `{'tag': 'span', 't-field': 'labor_line.actual_requisition_qty'}`
- `{'tag': 'span', 't-field': 'overhead_line.actual_requisition_qty'}`

## Kiểm tra trường
- Biến: {'material_line in doc.job_cost_line_ids': 'job.cost.line', 'labor_line in doc.job_labour_line_ids': 'job.cost.line', 'overhead_line in doc.job_overhead_line_ids': 'job.cost.line', 'po_line in doc.purchase_order_line_ids': 'purchase.order.line', 'timesheet_line in doc.timesheet_line_ids': 'account.analytic.line', 'invoice_line in doc.account_invoice_line_ids': 'account.move.line', 'tag in doc.tag_ids': 'costsheet.tag'}
- Số chuỗi đã dò: 100
- Không thấy trường thiếu.
