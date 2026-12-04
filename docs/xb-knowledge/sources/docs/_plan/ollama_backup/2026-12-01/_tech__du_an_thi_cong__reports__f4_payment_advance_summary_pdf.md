# Hồ sơ kỹ thuật: F4 - Payment & Advance Summary (PDF)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `d0d691aa0e44896450f32ff35099a184`). Không chép code.

- report_id: `xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_pdf`; loại: In chứng từ; model/xmlid: `xb_subcontractor_contract_advance_payment_request.f4_ipc_construction_report_action_report_pdf`
- Tài liệu người dùng: `du_an_thi_cong/reports/f4_payment_advance_summary_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_subcontractor_contract_advance_payment_request` | có | có | pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml record xb_subcontractor_contract_advance_payment_request.f4_ipc_construction_report_action_report_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_pdf

- Model: `construction.ipc`; report_type: `qweb-pdf`; report_name: `xb_subcontractor_contract_advance_payment_request.f4_payment_advance_summary_qweb`; output_file: `-`
- print_report_name: `'F4 - Payment & Advance Summary_%s_%s' % (object.name or '', object.create_date.today().strftime('%Y%m%d'))`
- Lớp action: xb_subcontractor_contract_advance_payment_request (pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml)

## QWeb
- Template: `xb_subcontractor_contract_advance_payment_request.f4_payment_advance_summary_qweb`; t-call: ['web.html_container']
- Chuỗi kế thừa: xb_subcontractor_contract_advance_payment_request.f4_payment_advance_summary_qweb (pms-scm-frm/xb_subcontractor_contract_advance_payment_request/views/ipc_report_qweb_view.xml)

Bảng trong `xb_subcontractor_contract_advance_payment_request.f4_payment_advance_summary_qweb`: th = ['STT', 'Nội dung', 'ĐVT', 'Giá trị nghiệm thu (Trước VAT)', 'Thuế VAT (...%)', 'Giá trị nghiệm thu (Bao gồm VAT)', 'Thu hồi tạm ứng', 'Giá trị khấu trừ', '', 'Giá trị thanh toán tạm ứng', 'Ghi chú']
  - tr foreach=None: [['1'], ['Tạm ứng']]
  - tr foreach=o.purchase_order_id.hr_expense_ids.mapped('sheet_id'): [['t-out=str(sequence)'], ['t-field=sheet.name'], ['t-field=sheet.currency_id.name'], [''], [''], [''], [''], [''], ['t-esc=sheet.approved_amount', 't-esc=sheet.paid_amount'], ['']]
  - tr foreach=None: [['2'], ['Thanh toán']]
  - tr foreach=paid_ipcs: [['t-out=str(sequence)'], ['t-field=ipc.payment_milestone'], ['t-field=ipc.currency_id.name'], ['t-esc=ipc.executed_value_before_vat_amount'], ['t-esc=ipc.executed_value_vat_amount'], ['t-esc=ipc.executed_value_after_vat_amount'], ['t-esc=ipc.advance_recovery_amount'], ['t-esc=ipc.deduction_amount'], ['t-esc=ipc.current_payment_amount'], ['']]
  - tr foreach=None: [[''], ['Tổng cộng'], [''], ['t-esc=total_before_vat'], ['t-esc=total_vat'], ['t-esc=total_after_vat'], ['t-esc=total_recovery'], ['t-esc=total_deduction'], ['t-esc=total_payment'], ['t-esc=total_payment/total_after_vat * 100', 't-esc=0.0']]

Bảng trong `xb_subcontractor_contract_advance_payment_request.f4_payment_advance_summary_qweb`: th = ['......, ngày .... tháng .... năm ....', '', '......, ngày .... tháng .... năm ....', 'PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG', '', '', '[Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy]', '', '[Ký chính thức và đóng dấu]']

Vòng lặp: `o in docs`; `journal in retention_journals`; `sheet in o.purchase_order_id.hr_expense_ids.mapped('sheet_id')`; `journal in retention_journals`; `ipc in paid_ipcs`; `journal in retention_journals`; `journal in retention_journals`

Ô in ra:
- `{'tag': 't', 't-value': 'o.company_id.sudo()'}`
- `{'tag': 't', 't-value': "o.get_base_url().replace(':', '%3A').replace('/', '%2F')"}`
- `{'tag': 't', 't-value': "base_url + '%2Fweb%23id%3D' + str(o.id) + '%26model%3Dconstruction.ipc%26view_type%3Dform'"}`
- `{'tag': 'img', 't-att-src': 'image_data_uri(o._generate_qr_code_image_value())'}`
- `{'tag': 't', 't-out': 'o.project_id.name'}`
- `{'tag': 't', 't-out': 'o.purchase_order_id.construction_package'}`
- `{'tag': 't', 't-out': 'o.purchase_order_id.contract_ref_no'}`
- `{'tag': 't', 't-out': "o.purchase_order_id.contract_date.strftime('Ngày %d Tháng %m Năm %Y')", 'if': 'o.purchase_order_id.contract_date'}`
- `{'tag': 't', 't-out': 'o.contractor_id.name'}`
- `{'tag': 't', 't-out': 'o.payment_milestone'}`
- `{'tag': 't', 't-value': 'o.purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id)'}`
- `{'tag': 't', 't-value': "paid_ipcs.mapped('retention_ids').mapped('journal_id')"}`
- `{'tag': 't', 't-out': 'journal.name'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'total_payment + sheet.approved_amount'}`
- `{'tag': 't', 't-value': 'total_payment + sheet.paid_amount'}`
- `{'tag': 't', 't-value': 'sequence + 1'}`
- `{'tag': 't', 't-out': 'str(sequence)'}`
- `{'tag': 'span', 't-field': 'sheet.name'}`
- `{'tag': 'span', 't-field': 'sheet.currency_id.name'}`
- `{'tag': 'span', 't-esc': 'sheet.approved_amount'}`
- `{'tag': 'span', 't-esc': 'sheet.paid_amount'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'total_before_vat + ipc.executed_value_before_vat_amount'}`
- `{'tag': 't', 't-value': 'total_vat + ipc.executed_value_vat_amount'}`
- `{'tag': 't', 't-value': 'total_after_vat + ipc.executed_value_after_vat_amount'}`
- `{'tag': 't', 't-value': 'total_recovery + ipc.advance_recovery_amount'}`
- `{'tag': 't', 't-value': 'total_deduction + ipc.deduction_amount'}`
- `{'tag': 't', 't-value': 'total_payment + ipc.current_payment_amount'}`
- `{'tag': 't', 't-value': 'sequence + 1'}`
- `{'tag': 't', 't-out': 'str(sequence)'}`
- `{'tag': 'span', 't-field': 'ipc.payment_milestone'}`
- `{'tag': 'span', 't-field': 'ipc.currency_id.name'}`
- `{'tag': 'span', 't-esc': 'ipc.executed_value_before_vat_amount'}`
- `{'tag': 'span', 't-esc': 'ipc.executed_value_vat_amount'}`
- `{'tag': 'span', 't-esc': 'ipc.executed_value_after_vat_amount'}`
- `{'tag': 'span', 't-esc': 'ipc.advance_recovery_amount'}`
- `{'tag': 'span', 't-esc': 'ipc.deduction_amount'}`
- `{'tag': 't', 't-value': "sum(ipc.retention_ids.filtered(lambda r: r.journal_id.id == journal.id).mapped('planned_amount'))"}`
- `{'tag': 'span', 't-esc': 'ipc_retention_amount'}`
- `{'tag': 'span', 't-esc': '0.0'}`
- `{'tag': 'span', 't-esc': 'ipc.current_payment_amount'}`
- `{'tag': 'span', 't-esc': 'total_before_vat'}`
- `{'tag': 'span', 't-esc': 'total_vat'}`
- `{'tag': 'span', 't-esc': 'total_after_vat'}`
- `{'tag': 'span', 't-esc': 'total_recovery'}`
- `{'tag': 'span', 't-esc': 'total_deduction'}`
- `{'tag': 't', 't-value': "sum(paid_ipcs.mapped('retention_ids').filtered(lambda r: r.journal_id.id == journal.id).mapped('planned_amount'))"}`
- `{'tag': 'span', 't-esc': 'journal_retention_total'}`
- `{'tag': 'span', 't-esc': 'total_payment'}`
- `{'tag': 'span', 't-esc': 'total_payment/total_after_vat * 100'}`
- `{'tag': 'span', 't-esc': '0.0'}`
- `{'tag': 'span', 't-field': 'o.company_id.name'}`
- `{'tag': 'span', 't-field': 'o.contractor_id.name'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 13
- Không thấy trường thiếu.
