# Hồ sơ kỹ thuật: Bảng kê Xuất-Nhập-Tồn

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `ada4f3333f8e9cd184dab3dd138efd68`). Không chép code.

- report_id: `l10n_vn_xb_stock_reports:act_report_c200_s11dn`; loại: In chứng từ; model/xmlid: `l10n_vn_xb_stock_reports.act_report_c200_s11dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_xuat_nhap_ton.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_stock_reports` | có | có | pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s11dn.py:10 ReportC200S11dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml record l10n_vn_xb_stock_reports.act_report_c200_s11dn |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s11dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: l10n_vn_xb_stock_reports:act_report_c200_s11dn

- Model: `wizard.l10n_vn.c200_s11d`; report_type: `qweb-pdf`; report_name: `l10n_vn_xb_stock_reports.report_c200_s11dn`; output_file: `-`
- print_report_name: `-`
- Lớp action: l10n_vn_xb_stock_reports (pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml)

## QWeb
- Template: `l10n_vn_xb_stock_reports.report_c200_s11dn`; t-call: ['l10n_vn_xb.accounting_circular_external_layout_standard', 'l10n_vn_xb.signature_block', 'l10n_vn_xb_stock_reports.warehouse_info', 'web.html_container']
- Chuỗi kế thừa: l10n_vn_xb_stock_reports.report_c200_s11dn (pms-scm-frm/l10n_vn_xb_stock_reports/views/report_c200_s11dn.xml)

Bảng trong `l10n_vn_xb_stock_reports.report_c200_s11dn`: th = ['No.', 'Product Ref.', 'Product', 'Lot/Serial Number', 'Lot/Serial Description', 'UoM', 'Opening Balance', 'Stock-In', 'Stock-Out', 'Ending Balance', 'Quantity', 'Value', 'Quantity', 'Value', 'Quantity', 'Value', 'Quantity', 'Value', '', 'A', 'B', 'C', 'D', 'E', '(1)', '(2)', '(3)', '(4)', '(5)', '(6)', '(7)', '(8)']
  - tr foreach=None: [['t-esc=ordinal_number', 't-value=ordinal_number + 1'], ["t-esc=line['product_code']"], ["t-esc=line['product_name']"], ["t-esc=line['serial_number']"], ["t-esc=line['invoice_description']"], ["t-esc=line['product_uom']"], ["t-out=formatLang(line['last_invt_qty'], line['qty_dp'])"], ["t-out=formatLang(line['last_invt_val'], line['decimal_places'])"], ["t-out=formatLang(line['stock_in_qty'], line['qty_dp'])"], ["t-out=formatLang(line['stock_in_val'], line['decimal_places'])"], ["t-out=formatLang(line['stock_out_qty'], line['qty_dp'])"], ["t-out=formatLang(line['stock_out_val'], line['decimal_places'])"], ["t-out=formatLang(line['cur_invt_qty'], line['qty_dp'])"], ["t-out=formatLang(line['cur_invt_val'], line['decimal_places'])"]]
  - tr foreach=None: [[''], ["t-esc=line['product_code']"], ["t-esc=line['product_name']"], [''], [''], ["t-esc=line['product_uom']"], [''], [''], [''], [''], [''], [''], [''], ['']]
  - tr foreach=None: [['Sum'], ["t-out=formatLang(line['last_invt_val'], line['decimal_places'])"], ["t-out=formatLang(line['stock_in_val'], line['decimal_places'])"], ["t-out=formatLang(line['stock_out_val'], line['decimal_places'])"], ["t-out=formatLang(line['cur_invt_val'], line['decimal_places'])"]]

Vòng lặp: `line in lines`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.date_from'}`
- `{'tag': 'span', 't-field': 'doc.date_to'}`
- `{'tag': 'span', 't-field': 'doc.company_id.currency_id'}`
- `{'tag': 't', 't-value': '1'}`
- `{'tag': 'span', 't-esc': 'ordinal_number'}`
- `{'tag': 't', 't-value': 'ordinal_number + 1'}`
- `{'tag': 'span', 't-esc': "line['product_code']"}`
- `{'tag': 'span', 't-esc': "line['product_name']"}`
- `{'tag': 'span', 't-esc': "line['serial_number']"}`
- `{'tag': 'span', 't-esc': "line['invoice_description']"}`
- `{'tag': 'span', 't-esc': "line['product_uom']"}`
- `{'tag': 'span', 't-out': "formatLang(line['last_invt_qty'], line['qty_dp'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['last_invt_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_in_qty'], line['qty_dp'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_in_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_out_qty'], line['qty_dp'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_out_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['cur_invt_qty'], line['qty_dp'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['cur_invt_val'], line['decimal_places'])"}`
- `{'tag': 't', 't-value': '1'}`
- `{'tag': 'span', 't-esc': "line['product_code']"}`
- `{'tag': 'span', 't-esc': "line['product_name']"}`
- `{'tag': 'span', 't-esc': "line['product_uom']"}`
- `{'tag': 'span', 't-out': "formatLang(line['last_invt_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_in_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['stock_out_val'], line['decimal_places'])"}`
- `{'tag': 'span', 't-out': "formatLang(line['cur_invt_val'], line['decimal_places'])"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 4
- Không thấy trường thiếu.
