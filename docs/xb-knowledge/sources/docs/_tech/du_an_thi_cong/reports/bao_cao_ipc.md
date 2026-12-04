# Hồ sơ kỹ thuật: Báo cáo IPC

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `c04cd96bc397d152152b95d30fe0ea6e`). Không chép code.

- report_id: `ipc_interim_payment_certificates_odoo:action_report_construction_ipc`; loại: In chứng từ; model/xmlid: `ipc_interim_payment_certificates_odoo.action_report_construction_ipc`
- Tài liệu người dùng: `du_an_thi_cong/reports/bao_cao_ipc.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `ipc_interim_payment_certificates_odoo` | có | có | pms-scm-frm/ipc_interim_payment_certificates_odoo/report/ipc_report_view.xml record ipc_interim_payment_certificates_odoo.action_report_construction_ipc |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/ipc_interim_payment_certificates_odoo/report/ipc_report_view.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: ipc_interim_payment_certificates_odoo:action_report_construction_ipc

- Model: `construction.ipc`; report_type: `qweb-pdf`; report_name: `ipc_interim_payment_certificates_odoo.report_construction_ipc_document`; output_file: `-`
- print_report_name: `'IPC - %s' % (object.name)`
- Lớp action: ipc_interim_payment_certificates_odoo (pms-scm-frm/ipc_interim_payment_certificates_odoo/report/ipc_report_view.xml)

## QWeb
- Template: `ipc_interim_payment_certificates_odoo.report_construction_ipc_document`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: ipc_interim_payment_certificates_odoo.report_construction_ipc_document (pms-scm-frm/ipc_interim_payment_certificates_odoo/report/ipc_report_view.xml)

Bảng trong `ipc_interim_payment_certificates_odoo.report_construction_ipc_document`: th = []
  - tr foreach=None: [['Project:'], ['t-esc=doc.project_id.name'], ['Analytic Account:'], ['t-esc=doc.analytic_id.name']]
  - tr foreach=None: [['Site Engineer:'], ['t-esc=doc.site_user_id.name'], ['Approver:'], ['t-esc=doc.approve_user_id.name']]
  - tr foreach=None: [['Date:'], ['t-field=doc.date'], ['IPC Type:'], ['t-esc=doc.ipc_type_id.name']]
  - tr foreach=None: [['Responsible:'], ['t-esc=user_id.name'], ['Project Manager:'], ['t-esc=doc.project_manager_id.name']]

Bảng trong `ipc_interim_payment_certificates_odoo.report_construction_ipc_document`: th = ['Product', 'Description', 'Job Order', 'UOM', 'Qty', 'Unit Price', 'Subtotal']

Bảng trong `ipc_interim_payment_certificates_odoo.report_construction_ipc_document`: th = []
  - tr foreach=None: [['Current IPC Amount'], ['t-esc=doc.total_amount'], ['Previous Certified Amount'], ['t-esc=doc.previous_certified_amount']]
  - tr foreach=None: [['Cumulative Certified Amount'], ['t-esc=doc.cumulative_certified_amount'], ['Retention Amount'], ['t-esc=doc.retention_amount']]
  - tr foreach=None: [['Advance Recovery'], ['t-esc=doc.advance_recovery_amount'], ['Net Payable Amount'], ['t-esc=doc.net_amount']]

Vòng lặp: `doc in docs`; `line in lines`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.custom_status.name'}`
- `{'tag': 'div', 't-field': 'doc.contractor_id'}`
- `{'tag': 't', 't-esc': 'doc.project_id.name'}`
- `{'tag': 't', 't-esc': 'doc.analytic_id.name'}`
- `{'tag': 't', 't-esc': 'doc.site_user_id.name'}`
- `{'tag': 't', 't-esc': 'doc.approve_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.date'}`
- `{'tag': 't', 't-esc': 'doc.ipc_type_id.name'}`
- `{'tag': 'span', 't-esc': 'user_id.name'}`
- `{'tag': 'span', 't-esc': 'doc.project_manager_id.name'}`
- `{'tag': 't', 't-value': 'doc.boq_line_ids.sorted(key=lambda l: (-l.sequence,-l.id), reverse=True)'}`
- `{'tag': 't', 't-esc': 'line.product_id.display_name'}`
- `{'tag': 't', 't-esc': 'line.description'}`
- `{'tag': 't', 't-esc': 'line.custom_task_id.name'}`
- `{'tag': 't', 't-esc': 'line.uom_id.name'}`
- `{'tag': 't', 't-esc': 'line.quantity'}`
- `{'tag': 't', 't-esc': 'line.unit_price'}`
- `{'tag': 't', 't-esc': 'line.total_amount'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 't', 't-value': 'line'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 't', 't-value': 'line'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-esc': 'doc.total_amount'}`
- `{'tag': 't', 't-esc': 'doc.previous_certified_amount'}`
- `{'tag': 't', 't-esc': 'doc.cumulative_certified_amount'}`
- `{'tag': 't', 't-esc': 'doc.retention_amount'}`
- `{'tag': 't', 't-esc': 'doc.advance_recovery_amount'}`
- `{'tag': 't', 't-esc': 'doc.net_amount'}`
- `{'tag': 'span', 't-esc': 'doc.description'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 18
- Không thấy trường thiếu.
