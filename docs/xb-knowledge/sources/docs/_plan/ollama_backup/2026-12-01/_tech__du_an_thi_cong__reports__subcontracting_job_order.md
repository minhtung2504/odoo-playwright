# Hồ sơ kỹ thuật: Subcontracting Job Order

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `22b3e6350d925a8e9532348176ec39fd`). Không chép code.

- report_id: `job_order_subcontracting_extend:report_action_subcontractor_joborder`; loại: In chứng từ; model/xmlid: `job_order_subcontracting_extend.report_action_subcontractor_joborder`
- Tài liệu người dùng: `du_an_thi_cong/reports/subcontracting_job_order.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `job_order_subcontracting_extend` | có | có | pms-scm-frm/job_order_subcontracting_extend/views/subcontractor_joborder_report.xml record job_order_subcontracting_extend.report_action_subcontractor_joborder |
| `subcontractor_job_orders_sheet_link` | có | có | pms-scm-frm/subcontractor_job_orders_sheet_link/views/subcontractor_joborder_report.xml template subcontractor_job_orders_sheet_link.subcontractor_job_order_report_template_custom_inherit_deliverables_hours_spent |
| `subcontractor_cost_lines` | có | có | pms-scm-frm/subcontractor_cost_lines/report/subcontractor_joborder_report.xml template subcontractor_cost_lines.subcontractor_job_order_report_template_custom_inherit_deliverables_fileds |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/job_order_subcontracting_extend/views/subcontractor_joborder_report.xml`
- `pms-scm-frm/subcontractor_cost_lines/report/subcontractor_joborder_report.xml`
- `pms-scm-frm/subcontractor_job_orders_sheet_link/views/subcontractor_joborder_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: job_order_subcontracting_extend:report_action_subcontractor_joborder

- Model: `project.task`; report_type: `qweb-pdf`; report_name: `job_order_subcontracting_extend.subcontractor_job_order_report_template_custom`; output_file: `-`
- print_report_name: `-`
- Lớp action: job_order_subcontracting_extend (pms-scm-frm/job_order_subcontracting_extend/views/subcontractor_joborder_report.xml)

## QWeb
- Template: `job_order_subcontracting_extend.subcontractor_job_order_report_template_custom`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: job_order_subcontracting_extend.subcontractor_job_order_report_template_custom (pms-scm-frm/job_order_subcontracting_extend/views/subcontractor_joborder_report.xml); subcontractor_job_orders_sheet_link.subcontractor_job_order_report_template_custom_inherit_deliverables_hours_spent (pms-scm-frm/subcontractor_job_orders_sheet_link/views/subcontractor_joborder_report.xml); subcontractor_cost_lines.subcontractor_job_order_report_template_custom_inherit_deliverables_fileds (pms-scm-frm/subcontractor_cost_lines/report/subcontractor_joborder_report.xml)

Bảng trong `job_order_subcontracting_extend.subcontractor_job_order_report_template_custom`: th = []
  - tr foreach=None: [['Project'], ['t-field=doc.project_id.name'], ['Deadline'], ['t-field=doc.date_deadline']]
  - tr foreach=None: [['Job Number'], ['t-field=doc.job_number'], ['Customer'], ['t-field=doc.partner_id.name']]

Bảng trong `job_order_subcontracting_extend.subcontractor_job_order_report_template_custom`: th = []
  - tr foreach=None: [['Subcontractor'], ['t-field=doc.custom_contractor_partner_id'], ['Subcontractor Job order'], ['Yes No']]

Bảng trong `job_order_subcontracting_extend.subcontractor_job_order_report_template_custom`: th = ['Deliverable', 'Detail', 'Start Date', 'End Date', 'Status']
  - tr foreach=doc.custom_task_deliverable_ids: [['t-field=li.name'], ['t-field=li.description'], ['t-field=li.start_date'], ['t-field=li.end_date'], ['t-field=li.status']]

Vòng lặp: `doc in docs`; `li in doc.custom_task_deliverable_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.stage_id.name'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`
- `{'tag': 'span', 't-field': 'doc.date_deadline'}`
- `{'tag': 'span', 't-field': 'doc.job_number'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'doc.description'}`
- `{'tag': 'span', 't-field': 'doc.custom_contractor_partner_id'}`
- `{'tag': 'span', 't-field': 'li.name'}`
- `{'tag': 'span', 't-field': 'li.description'}`
- `{'tag': 'span', 't-field': 'li.start_date'}`
- `{'tag': 'span', 't-field': 'li.end_date'}`
- `{'tag': 'span', 't-field': 'li.status'}`
- `{'tag': 'span', 't-field': 'li.job_cost_line_id'}`
- `{'tag': 'span', 't-field': 'li.work_done_hours'}`
- `{'tag': 'span', 't-field': 'li.planned_qty'}`
- `{'tag': 'span', 't-field': 'li.uom_id'}`
- `{'tag': 'span', 't-field': 'li.completed_qty'}`

## Kiểm tra trường
- Biến: {'li in doc.custom_task_deliverable_ids': 'task.deliverable.custom'}
- Số chuỗi đã dò: 15
- Không thấy trường thiếu.
