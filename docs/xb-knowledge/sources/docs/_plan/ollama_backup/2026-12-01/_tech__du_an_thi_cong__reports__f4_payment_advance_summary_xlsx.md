# Hồ sơ kỹ thuật: F4 - Payment & Advance Summary (XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `d0d691aa0e44896450f32ff35099a184`). Không chép code.

- report_id: `xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_xlsx`; loại: In chứng từ; model/xmlid: `xb_subcontractor_contract_advance_payment_request.f4_ipc_construction_report_action_report_xlsx`
- Tài liệu người dùng: `du_an_thi_cong/reports/f4_payment_advance_summary_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_subcontractor_contract_advance_payment_request` | có | có | pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml record xb_subcontractor_contract_advance_payment_request.f4_ipc_construction_report_action_report_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_xlsx

- Model: `construction.ipc`; report_type: `controller`; report_name: `f4_ipc_construction_report_xlsx`; output_file: `xlsx`
- print_report_name: `'F4 - Payment & Advance Summary_%s_%s' % (object.name or '', object.create_date.today().strftime('%Y%m%d'))`
- Lớp action: xb_subcontractor_contract_advance_payment_request (pms-scm-frm/xb_subcontractor_contract_advance_payment_request/reports/ipc_report.xml)
- File mẫu: `pms-scm-frm/xb_subcontractor_contract_advance_payment_request/templates/f4_ipc_construction_report_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].project_id.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].project_id.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].project_id.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 7)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].purchase_order_id.construction_package or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 8)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].purchase_order_id.contract_ref_no or '' ; data['_object_'].purchase_order_id.contract_date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].purchase_order_id.contract_date else ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 10)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].contractor_id.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 10)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].contractor_id.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 11)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `data['_object_'].payment_milestone or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 14)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `v.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 14)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `v.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 14)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `v.name or ''` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt / 1 | `'1.' + str(index + 1)` |
| 2 | Nội dung / Tạm ứng | `sheet.name or ''` |
| 3 | ĐVT | `sheet.currency_id.name or ''` |
| 12 | Giá trị tạm ứng,Thanh toán | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` |

Vòng lặp `index, sheet in enumerate(data['_object_'].purchase_order_id.hr_expense_ids.mapped('sheet_id'))` (sheet Sheet1, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt / 1 | `'1.' + str(index + 1)` |
| 2 | Nội dung / Tạm ứng | `sheet.name or ''` |
| 3 | ĐVT | `sheet.currency_id.name or ''` |
| 12 | Giá trị tạm ứng,Thanh toán | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt / 1 | `'1.' + str(index + 1)` |
| 2 | Nội dung / Tạm ứng | `sheet.name or ''` |
| 3 | ĐVT | `sheet.currency_id.name or ''` |
| 12 | Giá trị tạm ứng,Thanh toán | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | 2 | `'2.' + str(index + 1)` |
| 2 | Thanh toán | `ipc.payment_milestone or ''` |
| 3 | Thanh toán (đoán: ô gộp) | `ipc.currency_id.name or ''` |
| 4 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` |
| 5 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` |
| 6 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` |
| 7 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` |
| 8 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` |
| 10 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits=0)` |
| 12 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` |

Vòng lặp `index, ipc in enumerate(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id))` (sheet Sheet1, hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | 2 | `'2.' + str(index + 1)` |
| 2 | Thanh toán | `ipc.payment_milestone or ''` |
| 3 | Thanh toán (đoán: ô gộp) | `ipc.currency_id.name or ''` |
| 4 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` |
| 5 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` |
| 6 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` |
| 7 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` |
| 8 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` |
| 10 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits=0)` |
| 12 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | 2 | `'2.' + str(index + 1)` |
| 2 | Thanh toán | `ipc.payment_milestone or ''` |
| 3 | Thanh toán (đoán: ô gộp) | `ipc.currency_id.name or ''` |
| 4 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` |
| 5 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` |
| 6 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` |
| 7 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` |
| 8 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` |
| 10 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits=0)` |
| 12 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 23)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 4 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_before_vat_amount')) or 0, digits=0)` |
| 5 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_vat_amount')) or 0, digits=0)` |
| 6 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount')) or 0, digits=0)` |
| 7 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('advance_recovery_amount')) or 0, digits=0)` |
| 8 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('deduction_amount')) or 0, digits=0)` |
| 10 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda i: i.is_paid).retention_ids.filtered(lambda r: r.journal_id.id == v.id).mapped('planned_amount')) or 0, digits=0)` |
| 12 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang(sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in data['_object_'].purchase_order_id.hr_expense_ids.sheet_id) + sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('current_payment_amount')), digits=0)` |
| 13 | Thanh toán (đoán: ô gộp) | `data['_tools_'].formatLang((((sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in data['_object_'].purchase_order_id.hr_expense_ids.sheet_id)) + (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('current_payment_amount')) or 0)) / (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount')) or 0) * 100) if (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount'))) else 0, digits=2)` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 28)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ……, ngày …. tháng ….năm …. | `(data['_object_'].company_id.name or '').upper()` |
| 12 | ……, ngày …. tháng ….năm …. | `(data['_object_'].contractor_id.name or '').upper()` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 28)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ……, ngày …. tháng ….năm …. | `(data['_object_'].company_id.name or '').upper()` |
| 12 | ……, ngày …. tháng ….năm …. | `(data['_object_'].contractor_id.name or '').upper()` |

Vòng lặp `v in data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).sorted(key=lambda r: r.id).mapped('retention_ids').mapped('journal_id')` (sheet Sheet1, hàng thân 28)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ……, ngày …. tháng ….năm …. | `(data['_object_'].company_id.name or '').upper()` |
| 12 | ……, ngày …. tháng ….năm …. | `(data['_object_'].contractor_id.name or '').upper()` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/6/1 | `data['_object_'].project_id.name or ''` |
| Sheet1/7/1 | `data['_object_'].purchase_order_id.construction_package or ''` |
| Sheet1/8/1 | `data['_object_'].purchase_order_id.contract_ref_no or '' ; data['_object_'].purchase_order_id.contract_date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].purchase_order_id.contract_date else ''` |
| Sheet1/10/1 | `data['_object_'].contractor_id.name or ''` |
| Sheet1/11/1 | `data['_object_'].payment_milestone or ''` |
| Sheet1/14/10 | `v.name or ''` |
| Sheet1/17/1 | `'1.' + str(index + 1)` |
| Sheet1/17/2 | `sheet.name or ''` |
| Sheet1/17/3 | `sheet.currency_id.name or ''` |
| Sheet1/17/12 | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` |
| Sheet1/21/1 | `'2.' + str(index + 1)` |
| Sheet1/21/2 | `ipc.payment_milestone or ''` |
| Sheet1/21/3 | `ipc.currency_id.name or ''` |
| Sheet1/21/4 | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` |
| Sheet1/21/5 | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` |
| Sheet1/21/6 | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` |
| Sheet1/21/7 | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` |
| Sheet1/21/8 | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` |
| Sheet1/21/10 | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits=0)` |
| Sheet1/21/12 | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` |
| Sheet1/23/4 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_before_vat_amount')) or 0, digits=0)` |
| Sheet1/23/5 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_vat_amount')) or 0, digits=0)` |
| Sheet1/23/6 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount')) or 0, digits=0)` |
| Sheet1/23/7 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('advance_recovery_amount')) or 0, digits=0)` |
| Sheet1/23/8 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('deduction_amount')) or 0, digits=0)` |
| Sheet1/23/10 | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda i: i.is_paid).retention_ids.filtered(lambda r: r.journal_id.id == v.id).mapped('planned_amount')) or 0, digits=0)` |
| Sheet1/23/12 | `data['_tools_'].formatLang(sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in data['_object_'].purchase_order_id.hr_expense_ids.sheet_id) + sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('current_payment_amount')), digits=0)` |
| Sheet1/23/13 | `data['_tools_'].formatLang((((sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in data['_object_'].purchase_order_id.hr_expense_ids.sheet_id)) + (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('current_payment_amount')) or 0)) / (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount')) or 0) * 100) if (sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount'))) else 0, digits=2)` |
| Sheet1/28/2 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/28/12 | `(data['_object_'].contractor_id.name or '').upper()` |

## Nhãn tĩnh

BIỂU MẪU: CC1-KSCPHĐ-02-F4, BẢNG TỔNG HỢP CÁC ĐỢT THANH TOÁN, TẠM ỨNG, Căn cứ Phụ lục Hợp đồng số:, Căn cứ xác định:, Stt, Nội dung, ĐVT, Giá trị nghiệm thu (Trước VAT), Thuế VAT (…%), Giá trị nghiệm thu(Bao gồm VAT), Thu hồi tạm ứng, Giá trị khấu trừ, Giá trị tạm ứng,Thanh toán, Ghi chú, 1, Tạm ứng, 2, Thanh toán, Tổng cộng, ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., PHÒNG KIỂM SOÁT CHI PHÍ & HỢP ĐỒNG, [Trưởng P.KSCPHĐ ký chính thứcChuyên viên Tổ kinh tế P.KSCPHĐ ký nháy], [Ký chính thức và đóng dấu]

## Điều kiện (if)

## custom_report()
- cc1_ipc_report `pms-scm-frm/cc1_ipc_report/models/ipc.py:7` (construction.ipc) nhánh=không; khớp báo cáo này=False; khóa=['index_map']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 10
- Không thấy trường thiếu.
- NHIỀU BẢN GHI `data['_object_'].purchase_order_id.hr_expense_ids.sheet_id`: đọc `sheet_id` sau `purchase_order_id.hr_expense_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda i: i.is_paid).retention_ids.filtered(lambda r: r.journal_id.id == v.id`: đọc `retention_ids` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- Phát hiện từ mẫu: Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) (pms-scm-frm/xb_subcontractor_contract_advance_payment_request/templates/f4_ipc_construction_report_template.ods: purchase_order_id.hr_expense_ids.sheet_id, filtered(...).retention_ids)
