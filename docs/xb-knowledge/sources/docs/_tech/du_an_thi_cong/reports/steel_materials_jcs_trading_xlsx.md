# Hồ sơ kỹ thuật: Steel Materials JCS (TRADING - XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `daa52d055e15dea552927d7add74c19c`). Không chép code.

- report_id: `cc1_pms_report:act_report_steel_materials_jcs_xlsx`; loại: In chứng từ; model/xmlid: `cc1_pms_report.act_report_steel_materials_jcs_xlsx`
- Tài liệu người dùng: `du_an_thi_cong/reports/steel_materials_jcs_trading_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_pms_report` | có | có | pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml record cc1_pms_report.act_report_steel_materials_jcs_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_pms_report:act_report_steel_materials_jcs_xlsx

- Model: `job.costing`; report_type: `controller`; report_name: `cc1_pms_report.steel_materials_jcs_xlsx`; output_file: `xlsx`
- print_report_name: `'[%s] Steel Materials' % (object.name or 'N/A')`
- Lớp action: cc1_pms_report (pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml)
- File mẫu: `pms-scm-frm/cc1_pms_report/templates/template_steel_materials_jcs.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 37)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Danh mục chi phí | `line.product_id.name or ''` |
| 5 | ĐVT | `line.uom_id.name or ''` |
| 6 | Số lượng | `line.product_qty or 0` |
| 7 | Đơn giá mua | `line.cost_price or 0` |
| 8 | Giá trị mua | `line.total_cost or 0` |
| 9 | Ghi chú | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 43)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `line.product_id.name or ''` |
| 5 | ? | `line.uom_id.name or ''` |
| 6 | ? | `line.product_qty or 0` |
| 7 | ? | `line.cost_price or 0` |
| 8 | ? | `line.total_cost or 0` |
| 9 | ? | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 49)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `line.product_id.name or ''` |
| 5 | ? | `line.uom_id.name or ''` |
| 6 | ? | `line.product_qty or 0` |
| 7 | ? | `line.cost_price or 0` |
| 8 | ? | `line.total_cost or 0` |
| 9 | ? | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_cost_line_ids` (sheet Sheet1, hàng thân 60)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Danh mục vật tư | `line.description or ''` |
| 5 | ĐVT | `line.uom_id.name or ''` |
| 6 | Nhà máy | `line.manufacturere_id.name or ''` |
| 9 | Giá trị Mua / Khối lượngMua | `(line.product_qty - line.barem_diff_qty) or 0` |
| 10 | Giá trị Mua / Đơn giáMua | `line.cost_price or 0` |
| 11 | Giá trị Mua / Giá trịMua | `line.total_cost or 0` |
| 12 | Giá trị Bán / Khối lượngBán | `(line.product_qty - line.barem_diff_qty) or 0` |
| 13 | Giá trị Bán / Đơn giáBán | `line.sale_price or 0` |
| 17 | Khối lượng 2 | `((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufacturere_id, line.product_id.product_tmpl_id.uom_id, line.product_id.product_tmpl_id.secondary_uom).factor_secondary2uom or 1)) or 0` |
| 18 | ĐVT2 | `line.secondary_uom_id.name or ''` |
| 19 | Ghi chú | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_cost_line_ids` (sheet Sheet1, hàng thân 70)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Danh mục vật tư | `line.description or ''` |
| 5 | ĐVT | `line.uom_id.name or ''` |
| 6 | Nhà máy | `line.manufacturere_id.name or ''` |
| 7 | Barem | `line.brand_id.name or ''` |
| 8 | Chênh lệchBarem | `line.barem_diff_qty or 0` |
| 10 | Giá trị Mua / Đơn giáMua | `line.cost_price or 0` |
| 11 | Giá trị Mua / Giá trịMua | `line.total_cost or 0` |
| 12 | Giá trị Bán / Khối lượngBán | `line.product_qty or 0` |
| 13 | Giá trị Bán / Đơn giáBán | `line.sale_price or 0` |
| 17 | Khối lượng 2 | `line.product_secondary_qty if line.use_secondary_unit else 0` |
| 18 | ĐVT2 | `line.secondary_uom_id.name or ''` |
| 19 | Ghi chú | `line.note or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/2 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/3/2 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Sheet1/7/2 | `data['_object_'].number or ''` |
| Sheet1/7/13 | `data['_object_'].create_date.strftime("ngày %d tháng %m năm %Y")` |
| Sheet1/11/2 | `data['_object_'].project_id.name or ''` |
| Sheet1/11/12 | `data['_object_'].credit_limit or 0` |
| Sheet1/11/15 | `data['_object_'].description or ''` |
| Sheet1/12/2 | `data['_object_'].partner_id.name or ''` |
| Sheet1/12/12 | `data['_object_'].total_receivable_debt or 0` |
| Sheet1/13/2 | `data.partner_names` |
| Sheet1/13/12 | `data['_object_'].current_debt or 0` |
| Sheet1/14/12 | `data['_object_'].overdue_debt or 0` |
| Sheet1/16/2 | `data['_object_'].sale_order_id.payment_term_id.name or ''` |
| Sheet1/17/2 | `data.payment_term_names` |
| Sheet1/21/3 | `data['_object_'].material_total or 0` |
| Sheet1/22/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost')) or 0` |
| Sheet1/23/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')) or 0` |
| Sheet1/24/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')) or 0` |
| Sheet1/28/3 | `data['_object_'].planned_revenue_total or 0` |
| Sheet1/34/8 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost')) or 0` |
| Sheet1/37/2 | `line.product_id.name or ''` |
| Sheet1/37/5 | `line.uom_id.name or ''` |
| Sheet1/37/6 | `line.product_qty or 0` |
| Sheet1/37/7 | `line.cost_price or 0` |
| Sheet1/37/8 | `line.total_cost or 0` |
| Sheet1/37/9 | `line.note or ''` |
| Sheet1/40/8 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')) or 0` |
| Sheet1/43/2 | `line.product_id.name or ''` |
| Sheet1/43/5 | `line.uom_id.name or ''` |
| Sheet1/43/6 | `line.product_qty or 0` |
| Sheet1/43/7 | `line.cost_price or 0` |
| Sheet1/43/8 | `line.total_cost or 0` |
| Sheet1/43/9 | `line.note or ''` |
| Sheet1/46/8 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')) or 0` |
| Sheet1/49/2 | `line.product_id.name or ''` |
| Sheet1/49/5 | `line.uom_id.name or ''` |
| Sheet1/49/6 | `line.product_qty or 0` |
| Sheet1/49/7 | `line.cost_price or 0` |
| Sheet1/49/8 | `line.total_cost or 0` |
| Sheet1/49/9 | `line.note or ''` |
| Sheet1/52/8 | `sum(data['_object_'].job_overhead_line_ids.mapped('total_cost')) or 0` |
| Sheet1/60/2 | `line.description or ''` |
| Sheet1/60/5 | `line.uom_id.name or ''` |
| Sheet1/60/6 | `line.manufacturere_id.name or ''` |
| Sheet1/60/9 | `(line.product_qty - line.barem_diff_qty) or 0` |
| Sheet1/60/10 | `line.cost_price or 0` |
| Sheet1/60/11 | `line.total_cost or 0` |
| Sheet1/60/12 | `(line.product_qty - line.barem_diff_qty) or 0` |
| Sheet1/60/13 | `line.sale_price or 0` |
| Sheet1/60/17 | `((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufacturere_id, line.product_id.product_tmpl_id.uom_id, line.product_id.product_tmpl_id.secondary_uom).factor_secondary2uom or 1)) or 0` |
| Sheet1/60/18 | `line.secondary_uom_id.name or ''` |
| Sheet1/60/19 | `line.note or ''` |
| Sheet1/62/9 | `sum(line.product_qty - line.barem_diff_qty for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/62/11 | `sum(data['_object_'].job_cost_line_ids.mapped('total_cost')) or 0` |
| Sheet1/62/12 | `sum(line.product_qty - line.barem_diff_qty for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/62/14 | `sum((line.product_qty - line.barem_diff_qty) * line.sale_price for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/62/17 | `sum(((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufacturere_id, line.product_id.product_tmpl_id.uom_id, line.product_id.product_tmpl_id.secondary_uom).factor_secondary2uom or 1)) for line in data['_object_'].job_cost_line_ids)` |
| Sheet1/70/2 | `line.description or ''` |
| Sheet1/70/5 | `line.uom_id.name or ''` |
| Sheet1/70/6 | `line.manufacturere_id.name or ''` |
| Sheet1/70/7 | `line.brand_id.name or ''` |
| Sheet1/70/8 | `line.barem_diff_qty or 0` |
| Sheet1/70/10 | `line.cost_price or 0` |
| Sheet1/70/11 | `line.total_cost or 0` |
| Sheet1/70/12 | `line.product_qty or 0` |
| Sheet1/70/13 | `line.sale_price or 0` |
| Sheet1/70/17 | `line.product_secondary_qty if line.use_secondary_unit else 0` |
| Sheet1/70/18 | `line.secondary_uom_id.name or ''` |
| Sheet1/70/19 | `line.note or ''` |
| Sheet1/72/8 | `sum(data['_object_'].job_cost_line_ids.mapped('barem_diff_qty')) or 0` |
| Sheet1/72/9 | `sum(line.product_qty - line.barem_diff_qty for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/72/11 | `sum(data['_object_'].job_cost_line_ids.mapped('total_cost')) or 0` |
| Sheet1/72/12 | `sum(data['_object_'].job_cost_line_ids.mapped('product_qty')) or 0` |
| Sheet1/72/14 | `sum(line.product_qty * line.sale_price for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/72/17 | `sum(data['_object_'].job_cost_line_ids.mapped('product_secondary_qty')) or 0` |
| Sheet1/84/2 | `data.signature_1.get('user')` |
| Sheet1/84/6 | `data.signature_2.get('user')` |
| Sheet1/84/11 | `data.signature_3.get('user')` |
| Sheet1/84/16 | `data.signature_4.get('user')` |
| Sheet1/85/2 | `data.signature_1.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_1.get('date') else ''` |
| Sheet1/85/6 | `data.signature_2.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_2.get('date') else ''` |
| Sheet1/85/11 | `data.signature_3.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_3.get('date') else ''` |
| Sheet1/85/16 | `data.signature_4.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_4.get('date') else ''` |

## Nhãn tĩnh

PHƯƠNG ÁN KINH DOANH, I. ĐIỀU KHOẢN THƯƠNG MẠI:, 1. Thông tin chung, 3. Công nợ, 4. Ghi chú, - Hạn mức công nợ:, - Tổng dư nợ:, - Nợ trong hạn:, - Nợ quá hạn:, 2. Điều khoản thương mại, II. HIỆU QUẢ KINH DOANH:, 1. Giá vốn, 3. Lợi nhuận, - Giá mua:, - Lợi nhuận gộp:, #VALUE!, - Chi phí trực tiếp:, - Tỷ lệ lợi nhuận gộp (%):, #VALUE!, - Chi phí vận hành:, - Lợi nhuận trước thuế & CP tài chính:, #VALUE!, - Chi phí tài chính:, - Lợi nhuận trước thuế:, #VALUE!, - Giá vốn:, #VALUE!, - Tỷ lệ lợi nhuận trước thuế (%):, #VALUE!, 2. Doanh thu, - Doanh thu:, III. BẢNG DANH MỤC CHI TIẾT, 1. Danh mục chi phí, Danh mục chi phí, ĐVT, Số lượng, Đơn giá mua, Giá trị mua, Ghi chú, A. CHI PHÍ TRỰC TIẾP, B. CHI PHÍ VẬN HÀNH, C. CHI PHÍ TÀI CHÍNH, TỔNG (A+B+C), 2. Danh mục vật tư, 2.1 Theo barem nhà máy, Danh mục vật tư, ĐVT, Nhà máy, Barem, Chênh lệchBarem, Giá trị Mua, Giá trị Bán, Lợi nhuậnThuần, Tỉ suất LNT, Khối lượng 2, ĐVT2, Ghi chú, Khối lượngMua, Đơn giáMua, Giá trịMua, Khối lượngBán, Đơn giáBán, Giá trịBán, -, #VALUE!, #VALUE!, #VALUE!, Tổng, -, #VALUE!, 2.2 Theo barem TCVN, Danh mục vật tư, ĐVT, Nhà máy, Barem, Chênh lệchBarem, Giá trị Mua, Giá trị Bán, Lợi nhuậnThuần, Tỉ suất LNT, Khối lượng 2, ĐVT2, Ghi chú, Khối lượngMua, Đơn giáMua, Giá trịMua, Khối lượngBán, Đơn giáBán, Giá trịBán, #VALUE!, #VALUE!, #VALUE!, #VALUE!, Tổng, #VALUE!, IV. PHÊ DUYỆT:, NGƯỜI LẬP, PHÒNG CUNG ỨNG, PHÒNG KINH DOANH, BAN LÃNH ĐẠO

## Điều kiện (if)
- `line.job_type_id.code not in ('CPTC', 'CPVH') and not line.display_type`
- `line.job_type_id.code == 'CPVH' and not line.display_type`
- `line.job_type_id.code == 'CPTC' and not line.display_type`
- `any(line.manufacturere_id.id != line.brand_id.id for line in data['_object_'].job_cost_line_ids)`

## custom_report()
- hotfix_cc1_pms_report_2 `hotfix/hotfix_cc1_pms_report_2/models/job_costing.py:6` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['partner_names', 'payment_term_names']
- hotfix_cc1_pms_report `hotfix/hotfix_cc1_pms_report/models/job_costing.py:38` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['signature_1', 'signature_2', 'signature_3', 'signature_4']
- cc1_pms_report `pms-scm-frm/cc1_pms_report/models/job_costing.py:38` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['partner_names', 'payment_term_names', 'signature_1', 'signature_2', 'signature_3', 'signature_4']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].job_overhead_line_ids": 'job.cost.line', "line in data['_object_'].job_cost_line_ids": 'job.cost.line'}
- Số chuỗi đã dò: 36
- Không thấy trường thiếu.
