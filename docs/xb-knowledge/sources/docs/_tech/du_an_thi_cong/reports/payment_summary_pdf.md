# Hồ sơ kỹ thuật: Payment Summary PDF

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `47a3a3c5c6588301e615a1d81ab1ae02`). Không chép code.

- report_id: `cc1_ipc_report:payment_summary_action_report_pdf`; loại: In chứng từ; model/xmlid: `cc1_ipc_report.payment_summary_action_report_pdf`
- Tài liệu người dùng: `du_an_thi_cong/reports/payment_summary_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_ipc_report` | có | có | pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml record cc1_ipc_report.payment_summary_action_report_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_ipc_report:payment_summary_action_report_pdf

- Model: `construction.ipc`; report_type: `controller`; report_name: `construction_ipc_payment_summary_pdf`; output_file: `pdf`
- print_report_name: `'PaymentSummary_%s_%s' % (object.name or '', object.create_date.today().strftime('%Y%m%d'))`
- Lớp action: cc1_ipc_report (pms-scm-frm/cc1_ipc_report/reports/ipc_report.xml)
- File mẫu: `pms-scm-frm/cc1_ipc_report/templates/payment_summary_template_pdf.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].executed_value_vat_ids` (sheet Sheet1, hàng thân 27)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | `line.description or ''` |
| 4 | THUẾ (đoán: ô gộp) | `line.previous_tax_amount or 0` |
| 5 | THUẾ (đoán: ô gộp) | `line.current_tax_amount or 0` |
| 6 | THUẾ (đoán: ô gộp) | `line.cumulative_tax_amount or 0` |

Vòng lặp `index, line in enumerate(data['_object_'].deduction_line_ids)` (sheet Sheet1, hàng thân 33)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | III. / IV. / V. | `index+1 or ''` |
| 2 | GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | `line.description or ''` |
| 4 | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | `line.previous_deduction_amount or 0` |
| 5 | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | `line.amount or 0` |
| 6 | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | `line.cumulative_deduction_amount or 0` |

Vòng lặp `index, line in enumerate(data['_object_'].retention_ids)` (sheet Sheet1, hàng thân 37)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | VI. | `index+1 or ''` |
| 2 | GIÁ TRỊ GIỮ LẠI | `line.name or ''` |
| 4 | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | `line.previous_retention_amount or 0` |
| 5 | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | `line.planned_amount or 0` |
| 6 | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | `line.cumulative_retention_amount or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/3/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/4/1 | `data['_object_'].project_id.name or ''` |
| Sheet1/5/1 | `(data['_object_'].sale_order_id.construction_package or '') if data['_object_'].sale_order_id else ( data['_object_'].purchase_order_id.construction_package or '')` |
| Sheet1/6/1 | `data['_object_'].project_id.location_id.name or ''` |
| Sheet1/8/4 | `data['_object_'].payment_milestone or ''` |
| Sheet1/9/4 | `data['_object_'].start_date and data['_object_'].start_date.strftime('%d/%m/%Y') or '' ; data['_object_'].end_date and data['_object_'].end_date.strftime('%d/%m/%Y') or ''` |
| Sheet1/10/3 | `'Chủ đầu tư:' if data['_object_'].sale_order_id else 'Nhà thầu:'` |
| Sheet1/10/4 | `data['_object_'].contractor_id.name or data['_object_'].customer_id.name or ''` |
| Sheet1/11/4 | `(data['_object_'].sale_order_id.construction_package or '') if data['_object_'].sale_order_id else ( data['_object_'].purchase_order_id.construction_package or '')` |
| Sheet1/12/4 | `( data['_object_'].purchase_order_id or data['_object_'].sale_order_id ).contract_ref_no if (data['_object_'].purchase_order_id or data['_object_'].sale_order_id) else ''` |
| Sheet1/14/4 | `( data['_object_'].sale_order_id.amount_total or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].purchase_order_id.amount_total or 0 )` |
| Sheet1/15/4 | `( data['_object_'].customer_advance_payment or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].vendor_advance_payment or 0 )` |
| Sheet1/17/1 | `data['_object_'].currency_id.name or ''` |
| Sheet1/20/3 | `(data['_object_'].sale_order_id.amount_total or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].purchase_order_id.amount_total or 0 )` |
| Sheet1/21/4 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('previous_executed_value'))` |
| Sheet1/21/5 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('current_executed_value'))` |
| Sheet1/21/6 | `sum(data['_object_'].executed_value_after_vat_ids.mapped('cumulative_executed_value'))` |
| Sheet1/22/4 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('previous_executed_value'))` |
| Sheet1/22/5 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('current_executed_value'))` |
| Sheet1/22/6 | `sum(data['_object_'].executed_value_before_vat_ids.mapped('cumulative_executed_value'))` |
| Sheet1/23/4 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'in_plan').mapped('previous_executed_value'))` |
| Sheet1/23/5 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'in_plan').mapped('current_executed_value'))` |
| Sheet1/23/6 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'in_plan').mapped('cumulative_executed_value'))` |
| Sheet1/24/4 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'unplanned').mapped('previous_executed_value'))` |
| Sheet1/24/5 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'unplanned').mapped('current_executed_value'))` |
| Sheet1/24/6 | `sum(data['_object_'].executed_value_before_vat_ids.filtered(lambda r: r.classification == 'unplanned').mapped('cumulative_executed_value'))` |
| Sheet1/25/4 | `sum(data['_object_'].executed_value_vat_ids.mapped('previous_tax_amount'))` |
| Sheet1/25/5 | `sum(data['_object_'].executed_value_vat_ids.mapped('current_tax_amount'))` |
| Sheet1/25/6 | `sum(data['_object_'].executed_value_vat_ids.mapped('cumulative_tax_amount'))` |
| Sheet1/27/2 | `line.description or ''` |
| Sheet1/27/4 | `line.previous_tax_amount or 0` |
| Sheet1/27/5 | `line.current_tax_amount or 0` |
| Sheet1/27/6 | `line.cumulative_tax_amount or 0` |
| Sheet1/29/3 | `( data['_object_'].customer_advance_payment or 0 ) if data['_object_'].is_customer_ipc else ( data['_object_'].vendor_advance_payment or 0 )` |
| Sheet1/30/4 | `sum(data['_object_'].recovery_ids.mapped('previous_recovery_amount'))` |
| Sheet1/30/5 | `sum(data['_object_'].recovery_ids.mapped('amount'))` |
| Sheet1/30/6 | `sum(data['_object_'].recovery_ids.mapped('cumulative_recovery_amount'))` |
| Sheet1/31/4 | `sum(data['_object_'].deduction_line_ids.mapped('previous_deduction_amount'))` |
| Sheet1/31/5 | `sum(data['_object_'].deduction_line_ids.mapped('amount'))` |
| Sheet1/31/6 | `sum(data['_object_'].deduction_line_ids.mapped('cumulative_deduction_amount'))` |
| Sheet1/33/1 | `index+1 or ''` |
| Sheet1/33/2 | `line.description or ''` |
| Sheet1/33/4 | `line.previous_deduction_amount or 0` |
| Sheet1/33/5 | `line.amount or 0` |
| Sheet1/33/6 | `line.cumulative_deduction_amount or 0` |
| Sheet1/35/4 | `sum(data['_object_'].retention_ids.mapped('previous_retention_amount'))` |
| Sheet1/35/5 | `sum(data['_object_'].retention_ids.mapped('planned_amount'))` |
| Sheet1/35/6 | `sum(data['_object_'].retention_ids.mapped('cumulative_retention_amount'))` |
| Sheet1/37/1 | `index+1 or ''` |
| Sheet1/37/2 | `line.name or ''` |
| Sheet1/37/4 | `line.previous_retention_amount or 0` |
| Sheet1/37/5 | `line.planned_amount or 0` |
| Sheet1/37/6 | `line.cumulative_retention_amount or 0` |
| Sheet1/39/4 | `data['_object_'].previous_payment_amount or 0` |
| Sheet1/39/5 | `data['_object_'].current_payment_amount or 0` |
| Sheet1/39/6 | `data['_object_'].cumulative_payment_amount or 0` |
| Sheet1/40/4 | `(data['_object_'].previous_payment_amount or 0) + ((data['_object_'].customer_advance_payment or 0) if data['_object_'].is_customer_ipc else (data['_object_'].vendor_advance_payment or 0))` |
| Sheet1/40/5 | `data['_object_'].current_payment_amount or 0` |
| Sheet1/40/6 | `(data['_object_'].cumulative_payment_amount or 0) + ((data['_object_'].customer_advance_payment or 0) if data['_object_'].is_customer_ipc else (data['_object_'].vendor_advance_payment or 0))` |
| Sheet1/42/2 | `(data['_object_'].currency_id or data['_object_'].company_id.currency_id).with_context(lang='vi_VN').amount_to_text(abs(data['_object_'].current_payment_amount or 0))` |
| Sheet1/45/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/45/3 | `(data['_object_'].user_id.with_company(data['_object_'].company_id).employee_id.department_id.name or '').upper()` |
| Sheet1/45/5 | `(data['_object_'].contractor_id.name or data['_object_'].customer_id.name or '').upper()` |

## Nhãn tĩnh

BIỂU MẪU: CC1-KSCPHĐ-02-F3, BẢNG TỔNG HỢP THANH TOÁN, Đợt thanh toán:, Thời gian thi công:, Gói thầu:, Hợp đồng:, Phụ lục Hợp đồng:, Giá trị hợp đồng & PLHĐ:, Giá trị tạm ứng luỹ kế, STT, DIỄN GIẢI, GIÁ TRỊ HỢP ĐỒNGVÀ PHỤ LỤC HỢP ĐỒNG, LŨY KẾ THANH TOÁNĐẾN KỲ TRƯỚC, GIÁ TRỊ THANH TOÁNKỲ NÀY, LŨY KẾ THANH TOÁNĐẾN KỲ NÀY, GHI CHÚ, (1), (2), (3), (4), (5), (6)=(4)+(5), (7), I., GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT, II., GIÁ TRỊ THỰC HIỆN SAU VAT, 1+2, 1, GIÁ TRỊ THỰC HIỆN, 1.1, Giá trị khối lượng phát sinh trong hợp đồng, 1.2, Giá trị khối lượng phát sinh ngoài hợp đồng, 2, THUẾ, III., GIÁ TRỊ ĐÃ TẠM ỨNG, IV., THU HỒI TẠM ỨNG, V., CÁC KHOẢN KHẤU TRỪ, VI., GIÁ TRỊ GIỮ LẠI, VII., TỔNG GIÁ TRỊ THANH TOÁN (VII=II-IV-V-VI), VIII., LŨY KẾ GIÁ TRỊ THANH TOÁN (VIII=III+VII), ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., [PTGĐ được ủy quyền ký chính thức], [GĐ BĐHDA ký chính thức và đóng dấu (nếu BĐHDA có dấu riêng)], [Ký chính thức và đóng dấu]

## Điều kiện (if)

## custom_report()
- cc1_ipc_report `pms-scm-frm/cc1_ipc_report/models/ipc.py:7` (construction.ipc) nhánh=không; khớp báo cáo này=False; khóa=['index_map']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].executed_value_vat_ids": 'executed.value.vat'}
- Số chuỗi đã dò: 38
- Không thấy trường thiếu.
