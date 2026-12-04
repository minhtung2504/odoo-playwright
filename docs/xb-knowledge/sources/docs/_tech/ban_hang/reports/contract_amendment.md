# Hồ sơ kỹ thuật: Contract Amendment

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `956d3452513817eb507931d60360c0af`). Không chép code.

- report_id: `xb_sale_amendment:action_report_sale_amendment`; loại: In chứng từ; model/xmlid: `xb_sale_amendment.action_report_sale_amendment`
- Tài liệu người dùng: `ban_hang/reports/contract_amendment.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_sale_amendment` | không | có | pms-scm-frm/xb_sale_amendment/report/sale_amendment_report.xml record xb_sale_amendment.action_report_sale_amendment |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_sale_amendment/report/sale_amendment_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_sale_amendment:action_report_sale_amendment

- Model: `sale.amendment`; report_type: `qweb-pdf`; report_name: `xb_sale_amendment.report_sale_amendment_document`; output_file: `-`
- print_report_name: `'Addendum_' + (object.name or '').replace('/', '_')`
- Lớp action: xb_sale_amendment (pms-scm-frm/xb_sale_amendment/report/sale_amendment_report.xml)

## QWeb
- Template: `xb_sale_amendment.report_sale_amendment_document`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_sale_amendment.report_sale_amendment_document (pms-scm-frm/xb_sale_amendment/report/sale_amendment_report_template.xml)

Bảng trong `xb_sale_amendment.report_sale_amendment_document`: th = []
  - tr foreach=None: [['Root Contract No.:'], ['t-field=o.order_id.name'], ['Amendment Date:'], ['t-field=o.date_amendment']]
  - tr foreach=None: [['Customer:'], ['t-field=o.order_id.partner_id.name'], ['Version:'], ['t-out=o.version_number']]
  - tr foreach=None: [['Reason for Change:'], ['t-field=o.reason']]

Bảng trong `xb_sale_amendment.report_sale_amendment_document`: th = ['#', 'Product', 'Old Qty', 'New Qty', 'Change', 'Note']
  - tr foreach=None: [['t-out=line_index + 1'], ['t-field=line.name']]
  - tr foreach=None: [['t-out=line_index + 1'], ['t-field=line.name']]
  - tr foreach=None: [['t-out=line_index + 1'], ['t-field=line.product_id'], ['t-field=line.old_qty'], ['t-field=line.new_qty'], ["t-out='%.2f' % line.qty_delta", "t-out='%.2f' % line.qty_delta"], ['t-field=line.change_reason']]

Bảng trong `xb_sale_amendment.report_sale_amendment_document`: th = ['BEFORE ADDENDUM', 'AFTER ADDENDUM', 'Product', 'Qty', 'Subtotal', 'Product', 'Qty', 'Subtotal']

Vòng lặp: `o in docs`; `line in o.line_ids`; `i in range(max_len)`

Ô in ra:
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 't', 't-out': 'o.version_number'}`
- `{'tag': 'strong', 't-field': 'o.order_id.name'}`
- `{'tag': 'span', 't-field': 'o.order_id.name'}`
- `{'tag': 'span', 't-field': 'o.date_amendment'}`
- `{'tag': 'span', 't-field': 'o.order_id.partner_id.name'}`
- `{'tag': 't', 't-out': 'o.version_number'}`
- `{'tag': 'span', 't-field': 'o.reason'}`
- `{'tag': 't', 't-out': 'line_index + 1'}`
- `{'tag': 'strong', 't-field': 'line.name'}`
- `{'tag': 't', 't-out': 'line_index + 1'}`
- `{'tag': 'em', 't-field': 'line.name'}`
- `{'tag': 't', 't-out': 'line_index + 1'}`
- `{'tag': 'span', 't-field': 'line.product_id'}`
- `{'tag': 'span', 't-field': 'line.old_qty'}`
- `{'tag': 'span', 't-field': 'line.new_qty'}`
- `{'tag': 't', 't-out': "'%.2f' % line.qty_delta"}`
- `{'tag': 't', 't-out': "'%.2f' % line.qty_delta"}`
- `{'tag': 'span', 't-field': 'line.change_reason'}`
- `{'tag': 't', 't-value': 'o.snapshot_before or []'}`
- `{'tag': 't', 't-value': 'o.snapshot_after or []'}`
- `{'tag': 't', 't-value': 'max(len(before_lines), len(after_lines))'}`
- `{'tag': 't', 't-out': "before_lines[i].get('product_name','')"}`
- `{'tag': 't', 't-out': "'%.2f' % before_lines[i].get('product_uom_qty', 0)"}`
- `{'tag': 't', 't-out': "'%.2f' % before_lines[i].get('price_subtotal', 0)"}`
- `{'tag': 't', 't-out': "after_lines[i].get('product_name','')"}`
- `{'tag': 't', 't-out': "'%.2f' % after_lines[i].get('product_uom_qty', 0)"}`
- `{'tag': 't', 't-out': "'%.2f' % after_lines[i].get('price_subtotal', 0)"}`
- `{'tag': 'strong', 't-field': 'o.order_id.name'}`
- `{'tag': 't', 't-out': 'o.order_id.company_id.name'}`
- `{'tag': 'p', 't-field': 'o.order_id.partner_id.name'}`

## Kiểm tra trường
- Biến: {'line in o.line_ids': 'sale.amendment.line'}
- Số chuỗi đã dò: 16
- Không thấy trường thiếu.
