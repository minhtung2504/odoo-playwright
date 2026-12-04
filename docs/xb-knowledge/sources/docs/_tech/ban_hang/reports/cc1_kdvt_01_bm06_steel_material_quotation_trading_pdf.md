# Hồ sơ kỹ thuật: [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e2f6b94c6246c932b50ed40c07caf357`). Không chép code.

- report_id: `cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading_pdf`; loại: In chứng từ; model/xmlid: `cc1_sale_report.act_report_bao_gia_vat_tu_thep_trading_pdf`
- Tài liệu người dùng: `ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation_trading_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_sale_report` | có | có | pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml record cc1_sale_report.act_report_bao_gia_vat_tu_thep_trading_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading_pdf

- Model: `sale.order`; report_type: `controller`; report_name: `bao_gia_vat_tu_thep_trading_pdf`; output_file: `pdf`
- print_report_name: `'CC1-KDVT-01-BM06_QUOTATION_FOR_STEEL_MATERIALS (TRADING) - %s'% (object.name or 'N/A')`
- Lớp action: cc1_sale_report (pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml)
- File mẫu: `pms-scm-frm/cc1_sale_report/templates/template_bao_gia_thep_trading.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].order_line` (sheet Sheet1, hàng thân 14)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 3 | Tên sản phẩm - diễn giải | `line.product_template_id.name or ''` |
| 4 | Tên sản phẩm - diễn giải | `line.name or ''` |
| 5 | Số cây/cuộn | `line.secondary_qty if line.use_secondary_unit else ''` |
| 6 | Chiều dài (m) | `line.product_template_id.length if line.product_template_id.length > 0 else ''` |
| 7 | Barem(Kg/cây) | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else '-'` |
| 8 | Khối lượng tạm tính (Kg) | `line.product_uom_qty or ''` |
| 9 | Đơn giá (đ/kg) | `line.price_unit or '-'` |
| 10 | Thành tiền | `line.price_subtotal or ''` |
| 11 | Ghi chú | `line.note or ''` |

Vòng lặp `line in data['_object_'].quotation_note_ids` (sheet Sheet1, hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `line.note_type_id.name or ''` |
| 4 | ? | `line.content or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/4 | `(data['_object_'].company_id.name or '').upper() ; data['_object_'].company_id._get_str_company_address_for_report() ; data['_object_'].company_id.partner_id.vat or ''` |
| Sheet1/6/11 | `data['_object_'].date_order.strftime("%d/%m/%Y") or ''` |
| Sheet1/7/4 | `(data['_object_'].partner_id.name or '').upper()` |
| Sheet1/8/4 | `data['_object_'].contract_project_id.name or '' ; data['_object_'].construction_package or ''` |
| Sheet1/9/2 | `(data['_object_'].company_id.name or '')` |
| Sheet1/10/2 | `(data['_object_'].company_id.name or '')` |
| Sheet1/14/3 | `line.product_template_id.name or ''` |
| Sheet1/14/4 | `line.name or ''` |
| Sheet1/14/5 | `line.secondary_qty if line.use_secondary_unit else ''` |
| Sheet1/14/6 | `line.product_template_id.length if line.product_template_id.length > 0 else ''` |
| Sheet1/14/7 | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else '-'` |
| Sheet1/14/8 | `line.product_uom_qty or ''` |
| Sheet1/14/9 | `line.price_unit or '-'` |
| Sheet1/14/10 | `line.price_subtotal or ''` |
| Sheet1/14/11 | `line.note or ''` |
| Sheet1/16/5 | `sum([l.secondary_qty for l in data['_object_'].order_line if l.use_secondary_unit])` |
| Sheet1/16/8 | `sum(data['_object_'].order_line.mapped('product_uom_qty'))` |
| Sheet1/16/10 | `data['_object_'].amount_untaxed` |
| Sheet1/17/10 | `data['_object_'].amount_tax` |
| Sheet1/18/10 | `data['_object_'].amount_total` |
| Sheet1/21/2 | `line.note_type_id.name or ''` |
| Sheet1/21/4 | `line.content or ''` |

## Nhãn tĩnh

THƯ BÁO GIÁ & XÁC NHẬN ĐƠN HÀNG, Kính gửi:, Tên sản phẩm - diễn giải, Số cây/cuộn, Chiều dài (m), Barem(Kg/cây), Khối lượng tạm tính (Kg), Đơn giá (đ/kg), Thành tiền, Ghi chú, Tổng Cộng (Chưa VAT), Thuế VAT, Tổng Cộng (Bao gồm VAT), XÁC NHẬN CỦA BÊN MUA, XÁC NHẬN CỦA BÊN BÁN

## Điều kiện (if)
- `line.content`

## custom_report()
- cc1_sale_report `pms-scm-frm/cc1_sale_report/models/sale_order.py:6` (sale.order) nhánh=['cc1_bao_gia_vat_tu_thep', 'cc1_bao_gia_vat_tu_thep_va_khac_trading', 'cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf', 'cc1_sale_order_quotation']; khớp báo cáo này=False; khóa=['contact', 'index_map', 'salesperson_contact_display', 'salesperson_contact_display_static_dept', 'salesperson_department_name']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].order_line": 'sale.order.line', "line in data['_object_'].quotation_note_ids": 'sale.order.note'}
- Số chuỗi đã dò: 23
- Không thấy trường thiếu.
