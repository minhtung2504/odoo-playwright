# Hồ sơ kỹ thuật: Other Materials JCS (TRADING - XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `daa52d055e15dea552927d7add74c19c`). Không chép code.

- report_id: `cc1_pms_report:act_report_other_materials_jcs_xlsx`; loại: In chứng từ; model/xmlid: `cc1_pms_report.act_report_other_materials_jcs_xlsx`
- Tài liệu người dùng: `du_an_thi_cong/reports/other_materials_jcs_trading_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_pms_report` | có | có | pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml record cc1_pms_report.act_report_other_materials_jcs_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_pms_report:act_report_other_materials_jcs_xlsx

- Model: `job.costing`; report_type: `controller`; report_name: `cc1_pms_report.other_materials_jcs_xlsx`; output_file: `xlsx`
- print_report_name: `'[%s] Other Materials' % (object.name or 'N/A')`
- Lớp action: cc1_pms_report (pms-scm-frm/cc1_pms_report/reports/job_cost_sheet_report.xml)
- File mẫu: `pms-scm-frm/cc1_pms_report/templates/template_other_materials_jcs.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 39)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Danh mục chi phí | `line.product_id.name or ''` |
| 3 | ĐVT | `line.uom_id.name or ''` |
| 4 | Số lượng | `line.product_qty or 0` |
| 5 | Đơn giá mua | `line.cost_price or 0` |
| 6 | Giá trị mua | `line.total_cost or 0` |
| 7 | Ghi chú | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 45)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `line.product_id.name or ''` |
| 3 | ? | `line.uom_id.name or 0` |
| 4 | ? | `line.product_qty or 0` |
| 5 | ? | `line.cost_price or 0` |
| 6 | ? | `line.total_cost or 0` |
| 7 | ? | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_overhead_line_ids` (sheet Sheet1, hàng thân 51)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `line.product_id.name or ''` |
| 3 | ? | `line.uom_id.name or ''` |
| 4 | ? | `line.product_qty or 0` |
| 5 | ? | `line.cost_price or 0` |
| 6 | ? | `line.total_cost or 0` |
| 7 | ? | `line.note or ''` |

Vòng lặp `line in data['_object_'].job_cost_line_ids` (sheet Sheet1, hàng thân 61)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Danh mục vật tư | `line.description or ''` |
| 3 | ĐVT | `line.uom_id.name or ''` |
| 4 | Khối lượng | `line.product_qty or 0` |
| 5 | Giá trị Mua / Đơn giá Mua | `line.cost_price or 0` |
| 6 | Giá trị Mua | `line.total_cost or 0` |
| 7 | Giá trị Bán / Đơn giá Bán | `line.sale_price or 0` |
| 11 | Ghi chú | `line.note or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/2 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/3/2 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Sheet1/7/2 | `data['_object_'].number or ''` |
| Sheet1/7/8 | `data['_object_'].create_date.strftime("ngày %d tháng %m năm %Y")` |
| Sheet1/11/2 | `data['_object_'].project_id.name or ''` |
| Sheet1/11/9 | `data['_object_'].credit_limit or 0` |
| Sheet1/11/11 | `data['_object_'].description or ''` |
| Sheet1/12/2 | `data['_object_'].partner_id.name or ''` |
| Sheet1/12/9 | `data['_object_'].total_receivable_debt or 0` |
| Sheet1/13/2 | `data.partner_names` |
| Sheet1/13/9 | `data['_object_'].current_debt or 0` |
| Sheet1/14/9 | `data['_object_'].overdue_debt or 0` |
| Sheet1/16/2 | `data['_object_'].sale_order_id.payment_term_id.name or ''` |
| Sheet1/17/2 | `data.payment_term_names` |
| Sheet1/22/3 | `data['_object_'].material_total or 0` |
| Sheet1/23/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost')) or 0` |
| Sheet1/24/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')) or 0` |
| Sheet1/25/3 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')) or 0` |
| Sheet1/29/3 | `data['_object_'].planned_revenue_total or 0` |
| Sheet1/36/6 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost')) or 0` |
| Sheet1/39/2 | `line.product_id.name or ''` |
| Sheet1/39/3 | `line.uom_id.name or ''` |
| Sheet1/39/4 | `line.product_qty or 0` |
| Sheet1/39/5 | `line.cost_price or 0` |
| Sheet1/39/6 | `line.total_cost or 0` |
| Sheet1/39/7 | `line.note or ''` |
| Sheet1/42/6 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')) or 0` |
| Sheet1/45/2 | `line.product_id.name or ''` |
| Sheet1/45/3 | `line.uom_id.name or 0` |
| Sheet1/45/4 | `line.product_qty or 0` |
| Sheet1/45/5 | `line.cost_price or 0` |
| Sheet1/45/6 | `line.total_cost or 0` |
| Sheet1/45/7 | `line.note or ''` |
| Sheet1/48/6 | `sum(data['_object_'].job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')) or 0` |
| Sheet1/51/2 | `line.product_id.name or ''` |
| Sheet1/51/3 | `line.uom_id.name or ''` |
| Sheet1/51/4 | `line.product_qty or 0` |
| Sheet1/51/5 | `line.cost_price or 0` |
| Sheet1/51/6 | `line.total_cost or 0` |
| Sheet1/51/7 | `line.note or ''` |
| Sheet1/54/6 | `sum(data['_object_'].job_overhead_line_ids.mapped('total_cost')) or 0` |
| Sheet1/61/2 | `line.description or ''` |
| Sheet1/61/3 | `line.uom_id.name or ''` |
| Sheet1/61/4 | `line.product_qty or 0` |
| Sheet1/61/5 | `line.cost_price or 0` |
| Sheet1/61/6 | `line.total_cost or 0` |
| Sheet1/61/7 | `line.sale_price or 0` |
| Sheet1/61/11 | `line.note or ''` |
| Sheet1/63/4 | `sum(data['_object_'].job_cost_line_ids.mapped('product_qty')) or 0` |
| Sheet1/63/6 | `sum(data['_object_'].job_cost_line_ids.mapped('total_cost')) or 0` |
| Sheet1/63/8 | `sum(line.product_qty * line.sale_price for line in data['_object_'].job_cost_line_ids) or 0` |
| Sheet1/74/2 | `data.signature_1.get('user')` |
| Sheet1/74/5 | `data.signature_2.get('user')` |
| Sheet1/74/8 | `data.signature_3.get('user')` |
| Sheet1/74/11 | `data.signature_4.get('user')` |
| Sheet1/75/2 | `data.signature_1.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_1.get('date') else ''` |
| Sheet1/75/5 | `data.signature_2.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_2.get('date') else ''` |
| Sheet1/75/8 | `data.signature_3.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_3.get('date') else ''` |
| Sheet1/75/11 | `data.signature_4.get('date').strftime("%d/%m/%Y %H:%M") if data.signature_4.get('date') else ''` |

## Nhãn tĩnh

PHƯƠNG ÁN KINH DOANH, I. ĐIỀU KHOẢN THƯƠNG MẠI:, 1. Thông tin chung, 3. Công nợ, 4. Ghi chú, - Hạn mức công nợ:, - Tổng dư nợ:, - Nợ trong hạn:, - Nợ quá hạn:, 2. Điều khoản thương mại, II. HIỆU QUẢ KINH DOANH:, 1. Giá vốn, 3. Lợi nhuận, - Giá mua:, - Lợi nhuận gộp:, #VALUE!, - Chi phí trực tiếp:, - Tỷ lệ lợi nhuận gộp (%):, #VALUE!, - Chi phí vận hành:, - Lợi nhuận trước thuế & CP tài chính:, #VALUE!, - Chi phí tài chính:, - Lợi nhuận trước thuế:, #VALUE!, - Giá vốn:, #VALUE!, - Tỷ lệ lợi nhuận trước thuế (%):, #VALUE!, 2. Doanh thu, - Doanh thu:, III. BẢNG DANH MỤC CHI TIẾT, 1. Danh mục chi phí, Danh mục chi phí, ĐVT, Số lượng, Đơn giá mua, Giá trị mua, Ghi chú, A. CHI PHÍ TRỰC TIẾP, B. CHI PHÍ VẬN HÀNH, C. CHI PHÍ TÀI CHÍNH, TỔNG (A+B+C), 2. Danh mục vật tư, Danh mục vật tư, ĐVT, Khối lượng, Giá trị Mua, Giá trị Bán, Lợi nhuậnThuần, Tỉ suấtLNT, Ghi chú, Đơn giá Mua, Giá trị Mua, Đơn giá Bán, Giá trị Bán, #VALUE!, #VALUE!, #VALUE!, Tổng, IV. PHÊ DUYỆT:, NGƯỜI LẬP, PHÒNG CUNG ỨNG, PHÒNG KINH DOANH, BAN LÃNH ĐẠO

## Điều kiện (if)
- `line.job_type_id.code not in ('CPTC', 'CPVH') and not line.display_type`
- `line.job_type_id.code == 'CPVH' and not line.display_type`
- `line.job_type_id.code == 'CPTC' and not line.display_type`

## custom_report()
- hotfix_cc1_pms_report_2 `hotfix/hotfix_cc1_pms_report_2/models/job_costing.py:6` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['partner_names', 'payment_term_names']
- hotfix_cc1_pms_report `hotfix/hotfix_cc1_pms_report/models/job_costing.py:38` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['signature_1', 'signature_2', 'signature_3', 'signature_4']
- cc1_pms_report `pms-scm-frm/cc1_pms_report/models/job_costing.py:38` (job.costing) nhánh=['cc1_pms_report.other_materials_jcs_pdf', 'cc1_pms_report.other_materials_jcs_xlsx', 'cc1_pms_report.steel_materials_jcs_pdf', 'cc1_pms_report.steel_materials_jcs_xlsx']; khớp báo cáo này=True; khóa=['partner_names', 'payment_term_names', 'signature_1', 'signature_2', 'signature_3', 'signature_4']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].job_overhead_line_ids": 'job.cost.line', "line in data['_object_'].job_cost_line_ids": 'job.cost.line'}
- Số chuỗi đã dò: 26
- Không thấy trường thiếu.
