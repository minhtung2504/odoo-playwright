# Hồ sơ kỹ thuật: Print Change Order

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `7b3f08c57555d0a6ad84f1c6cd059bd0`). Không chép code.

- report_id: `construction_contracting_change_order:construction_contract_change_report`; loại: In chứng từ; model/xmlid: `construction_contracting_change_order.construction_contract_change_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/print_change_order.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `construction_contracting_change_order` | có | có | pms-scm-frm/construction_contracting_change_order/report/change_order_report.xml record construction_contracting_change_order.construction_contract_change_report |
| `construction_contracting_change_order_sign` | có | có | pms-scm-frm/construction_contracting_change_order_sign/views/construction_change_order_report.xml template construction_contracting_change_order_sign.project_change_order_print_custom_inherit_customer_sign |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/construction_contracting_change_order/report/change_order_report.xml`
- `pms-scm-frm/construction_contracting_change_order_sign/views/construction_change_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: construction_contracting_change_order:construction_contract_change_report

- Model: `construction.change.order`; report_type: `qweb-pdf`; report_name: `construction_contracting_change_order.change_order_print`; output_file: `-`
- print_report_name: `-`
- Lớp action: construction_contracting_change_order (pms-scm-frm/construction_contracting_change_order/report/change_order_report.xml)

## QWeb
- Template: `construction_contracting_change_order.change_order_print`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: construction_contracting_change_order.change_order_print (pms-scm-frm/construction_contracting_change_order/report/change_order_report.xml); construction_contracting_change_order_sign.project_change_order_print_custom_inherit_customer_sign (pms-scm-frm/construction_contracting_change_order_sign/views/construction_change_order_report.xml)

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['Customer'], ['t-field=doc.partner_id.name'], ['Create Date'], ['t-field=doc.date'], [''], ['']]
  - tr foreach=None: [['Guarantor One'], ['t-field=doc.guarantor_1.name'], ['Company'], ['t-field=doc.company_id.name'], ['']]
  - tr foreach=None: [['Guarantor Two'], ['t-field=doc.guarantor_2.name'], ['Currency'], ['t-field=doc.currency_id.name'], ['']]
  - tr foreach=None: [['Project'], ['t-field=doc.project_id.name'], ['Responsible User / Person'], ['t-field=doc.user_id.name'], ['']]
  - tr foreach=None: [['Contract/Analytic Account'], ['t-field=doc.analytic_account_id.name'], [''], ['']]
  - tr foreach=None: [['Job Order'], ['t-field=doc.task_id.name'], [''], ['']]

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['Product'], ['Description'], ['Quantity'], ['Uom'], ['Sale Price'], ['Sub Total'], ['Total']]
  - tr foreach=doc.order_line_ids: [['t-field=line.product_id.name'], ['t-field=line.description'], ['t-field=line.quantity'], ['t-field=line.uom_id'], ['t-field=line.sale_price'], ['t-field=line.subtotal'], ['t-field=line.price_total']]
  - tr foreach=None: [['Untaxed Amount'], ['t-field=doc.amount_untaxed']]
  - tr foreach=None: [['Taxes'], ['t-field=doc.amount_tax']]
  - tr foreach=None: [['Original Contract Amount'], ['t-field=doc.original_contract_amount']]
  - tr foreach=None: [['Total'], ['t-field=doc.total']]

Bảng trong `construction_contracting_change_order.change_order_print`: th = []

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['t-field=doc.reason_note']]

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['t-field=doc.note']]

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['t-field=doc.term']]

Bảng trong `construction_contracting_change_order.change_order_print`: th = []
  - tr foreach=None: [['Customer Signature'], ['Authorised Signature']]
  - tr foreach=None: [['t-field=doc.partner_id.name'], ['t-field=doc.company_id.name', 't-field=doc.user_id.name', 't-field=doc.user_id.email', 't-field=doc.user_id.phone']]

Vòng lặp: `doc in docs`; `line in doc.order_line_ids`

Ô in ra:
- `{'tag': 'div', 't-field': 'doc.partner_id'}`
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'doc.date'}`
- `{'tag': 'span', 't-field': 'doc.guarantor_1.name'}`
- `{'tag': 'span', 't-field': 'doc.company_id.name'}`
- `{'tag': 'span', 't-field': 'doc.guarantor_2.name'}`
- `{'tag': 'span', 't-field': 'doc.currency_id.name'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.analytic_account_id.name'}`
- `{'tag': 'span', 't-field': 'doc.task_id.name'}`
- `{'tag': 'span', 't-field': 'doc.original_job_completion_date'}`
- `{'tag': 'span', 't-field': 'doc.new_estimation_completion_date'}`
- `{'tag': 'span', 't-field': 'line.product_id.name'}`
- `{'tag': 'span', 't-field': 'line.description'}`
- `{'tag': 'span', 't-field': 'line.quantity'}`
- `{'tag': 'span', 't-field': 'line.uom_id'}`
- `{'tag': 'span', 't-field': 'line.sale_price'}`
- `{'tag': 'span', 't-field': 'line.subtotal'}`
- `{'tag': 'span', 't-field': 'line.price_total'}`
- `{'tag': 'span', 't-field': 'doc.amount_untaxed'}`
- `{'tag': 'span', 't-field': 'doc.amount_tax'}`
- `{'tag': 'span', 't-field': 'doc.original_contract_amount'}`
- `{'tag': 'span', 't-field': 'doc.total'}`
- `{'tag': 'span', 't-field': 'doc.total_contract_amount_all_change'}`
- `{'tag': 'span', 't-field': 'doc.confirm_by.name'}`
- `{'tag': 'span', 't-field': 'doc.confirm_date'}`
- `{'tag': 'span', 't-field': 'doc.approve_by.name'}`
- `{'tag': 'span', 't-field': 'doc.approve_date'}`
- `{'tag': 'span', 't-field': 'doc.customer_approve.name'}`
- `{'tag': 'span', 't-field': 'doc.customer_approve_date'}`
- `{'tag': 'span', 't-field': 'doc.done_by.name'}`
- `{'tag': 'span', 't-field': 'doc.done_date'}`
- `{'tag': 'span', 't-field': 'doc.reason_note'}`
- `{'tag': 'span', 't-field': 'doc.note'}`
- `{'tag': 'span', 't-field': 'doc.term'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'doc.company_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.email'}`
- `{'tag': 'span', 't-field': 'doc.user_id.phone'}`
- `{'tag': 'img', 't-att-src': 'image_data_uri(doc.custom_signature)'}`

## Kiểm tra trường
- Biến: {'line in doc.order_line_ids': 'construction.change.order.line'}
- Số chuỗi đã dò: 45
- Không thấy trường thiếu.
