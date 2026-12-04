# Hồ sơ kỹ thuật: Construction Value Sheet PDF

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `47a3a3c5c6588301e615a1d81ab1ae02`). Không chép code.

- report_id: `cc1_ipc_report:construction_value_sheet_action_report_pdf`; loại: In chứng từ; model/xmlid: `cc1_ipc_report.construction_value_sheet_action_report_pdf`
- Tài liệu người dùng: `du_an_thi_cong/reports/construction_value_sheet_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_ipc_report` | có | có | pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml record cc1_ipc_report.construction_value_sheet_action_report_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_ipc_report:construction_value_sheet_action_report_pdf

- Model: `construction.ipc`; report_type: `controller`; report_name: `construction_value_sheet_pdf`; output_file: `pdf`
- print_report_name: `'ConstructionValueSheet_%s_%s' % (object.name or '', object.create_date.today().strftime('%Y%m%d'))`
- Lớp action: cc1_ipc_report (pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml)
- File mẫu: `pms-scm-frm/cc1_ipc_report/templates/construction_value_sheet_template_pdf.ods`

## Bảng cột theo vòng lặp

Vòng lặp `index, line in enumerate(data['_object_'].boq_line_ids)` (sheet Sheet1, hàng thân 20)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT / (1) | `line.level or ''` |
| 2 | HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | `line.description or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/4/1 | `data['_object_'].payment_milestone or ''` |
| Sheet1/6/1 | `data['_object_'].project_id.name or ''` |
| Sheet1/7/1 | `(data['_object_'].sale_order_id.construction_package or '') if data['_object_'].sale_order_id else ( data['_object_'].purchase_order_id.construction_package or '')` |
| Sheet1/8/1 | `( data['_object_'].purchase_order_id or data['_object_'].sale_order_id ).contract_ref_no if (data['_object_'].purchase_order_id or data['_object_'].sale_order_id) else '' ; data['_object_'].purchase_order_id.contract_date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].purchase_order_id.contract_date else '' ; data['_object_'].sale_order_id.contract_start_date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].sale_order_id.contract_start_date else ''` |
| Sheet1/10/1 | `'Chủ đầu tư:' if data['_object_'].sale_order_id else 'Nhà thầu:' ; data['_object_'].contractor_id.name or data['_object_'].customer_id.name or ''` |
| Sheet1/11/1 | `data['_object_'].payment_milestone or ''` |
| Sheet1/12/1 | `data['_object_'].acceptance_cert_number or '' ; data['_object_'].date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].date else ''` |
| Sheet1/14/1 | `data['_object_'].currency_id.name or ''` |
| Sheet1/20/1 | `line.level or ''` |
| Sheet1/20/2 | `line.description or ''` |
| Sheet1/23/1 | `line.level or ''` |
| Sheet1/23/2 | `line.description or ''` |
| Sheet1/26/1 | `data['index_map'].get(line.id, '')` |
| Sheet1/26/2 | `line.description or ''` |
| Sheet1/26/3 | `line.uom_id.display_name or ''` |
| Sheet1/26/4 | `line.planned_qty or 0` |
| Sheet1/26/5 | `line.unit_price or 0` |
| Sheet1/26/7 | `line.approved_to_date_qty or 0` |
| Sheet1/26/8 | `line.quantity or 0` |
| Sheet1/29/6 | `( data['_object_'].sale_order_id.amount_untaxed or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].purchase_order_id.amount_untaxed or 0 )` |
| Sheet1/29/10 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('previous_executed_value'))` |
| Sheet1/29/11 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('current_executed_value'))` |
| Sheet1/29/12 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('cumulative_executed_value'))` |
| Sheet1/30/6 | `( data['_object_'].sale_order_id.amount_tax or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].purchase_order_id.amount_tax or 0 )` |
| Sheet1/30/10 | `sum(data['_object_'].executed_value_vat_ids.mapped('previous_tax_amount'))` |
| Sheet1/30/11 | `sum(data['_object_'].executed_value_vat_ids.mapped('current_tax_amount'))` |
| Sheet1/30/12 | `sum(data['_object_'].executed_value_vat_ids.mapped('cumulative_tax_amount'))` |
| Sheet1/31/6 | `( data['_object_'].sale_order_id.amount_total or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].purchase_order_id.amount_total or 0 )` |
| Sheet1/31/10 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('previous_executed_value'))` |
| Sheet1/31/11 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('current_executed_value'))` |
| Sheet1/31/12 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('cumulative_executed_value'))` |
| Sheet1/35/2 | `(data['_object_'].user_id.company_id.name or '').upper()` |
| Sheet1/35/5 | `(data['_object_'].user_id.department_id.name or '').upper()` |
| Sheet1/35/10 | `(data['_object_'].contractor_id.name or data['_object_'].customer_id.name or '').upper()` |

## Nhãn tĩnh

BIỂU MẪU: CC1-KSCPHĐ-02-F5, BẢNG TÍNH TOÁN GIÁ TRỊ XÂY LẮP HOÀN THÀNH, Căn cứ Phụ lục Hợp đồng số:………………………….Ngày…..tháng…...năm……, STT, HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC, ĐVT, THEO HỢP ĐỒNG, KHỐI LƯỢNG THANH TOÁN, GIÁ TRỊ THANH TOÁN, ĐÁNHGIÁ %, KHỐILƯỢNG, ĐƠNGIÁ, THÀNHTIỀN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN, (1), (2), (3), (4), (5), (6)=(4)*(5), (7), (8), (9)=(7)+(8), (10)=(5)*(7), (11)=(5)*(8), (12)=(10)+(11), (13)=(12)/(6), #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, Tổng cộng, #VALUE!, Thuế VAT, Tổng cộng sau VAT, #VALUE!, ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., [Trưởng P.KSCPHĐ ký chính thứcChuyên viên Tổ kinh tế P.KSCPHĐ ký nháy], [GĐ BĐHDA ký chính thứcVà đóng dấu (nếu BĐHDA có dấu riêng)], [Ký chính thức và đóng dấu]

## Điều kiện (if)
- `line.display_type == 'line_section'`
- `line.display_type == 'line_note'`
- `line.display_type not in ['line_note','line_section']`

## custom_report()
- cc1_ipc_report `pms-scm-frm/cc1_ipc_report/models/ipc.py:7` (construction.ipc) nhánh=không; khớp báo cáo này=False; khóa=['index_map']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['index_map']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 28
- Không thấy trường thiếu.
