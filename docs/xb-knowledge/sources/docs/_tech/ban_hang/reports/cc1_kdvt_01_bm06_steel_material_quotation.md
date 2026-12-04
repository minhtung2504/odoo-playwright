# Hồ sơ kỹ thuật: [CC1-KDVT-01-BM06] Steel Material Quotation

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e2f6b94c6246c932b50ed40c07caf357`). Không chép code.

- report_id: `cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep`; loại: In chứng từ; model/xmlid: `cc1_sale_report.act_report_cc1_bao_gia_vat_tu_thep`
- Tài liệu người dùng: `ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_sale_report` | có | có | pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml record cc1_sale_report.act_report_cc1_bao_gia_vat_tu_thep |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep

- Model: `sale.order`; report_type: `controller`; report_name: `cc1_bao_gia_vat_tu_thep`; output_file: `xlsx`
- print_report_name: `'CC1-KDVT-01-BM06_QUOTATION_FOR_STEEL_MATERIALS - %s'% (object.name or 'N/A')`
- Lớp action: cc1_sale_report (pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml)
- File mẫu: `pms-scm-frm/cc1_sale_report/templates/tmp_cc1_bao_gia_vat_tu_thep.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].order_line` (sheet Trang tính1, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | Mã sản phẩm | `line.name or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Trang tính1/1/2 | `(data['_object_'].company_id.name or '').upper()` |
| Trang tính1/2/2 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Trang tính1/3/2 | `'Tel: %s' % (data['_object_'].company_id.partner_id.phone) if data['_object_'].company_id.partner_id.phone else '' ; 'Fax: %s' % (data['_object_'].company_id.partner_id.fax) if data['_object_'].company_id.partner_id.fax else ''` |
| Trang tính1/4/2 | `'Website: %s' % (data['_object_'].company_id.website) if data['_object_'].company_id.website else '' ; 'Email: %s' % (data['_object_'].company_id.email) if data['_object_'].company_id.email else ''` |
| Trang tính1/9/4 | `data['_object_'].partner_id.name or ''` |
| Trang tính1/10/4 | `data['_object_'].contract_project_id.name or ''` |
| Trang tính1/11/3 | `data.salesperson_department_name ; data['_object_'].contract_project_id.name or ''` |
| Trang tính1/17/2 | `line.name or ''` |
| Trang tính1/20/2 | `line.name or ''` |
| Trang tính1/23/2 | `line.product_id.default_code or line.product_template_id.default_code or ''` |
| Trang tính1/23/3 | `line.name or ''` |
| Trang tính1/23/6 | `line.product_uom.name or ''` |
| Trang tính1/23/7 | `data['_tools_'].formatLang((line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 else 0)` |
| Trang tính1/23/8 | `data['_tools_'].formatLang(line.product_packaging_id.qty)` |
| Trang tính1/23/9 | `data['_tools_'].formatLang(line.product_packaging_qty)` |
| Trang tính1/23/10 | `data['_tools_'].formatLang(line.secondary_qty)` |
| Trang tính1/23/11 | `data['_tools_'].formatLang(line.product_uom_qty)` |
| Trang tính1/23/12 | `data['_tools_'].formatLang(line.price_unit)` |
| Trang tính1/23/13 | `data['_tools_'].formatLang(line.price_subtotal)` |
| Trang tính1/23/14 | `line.manufacturere_id.name or ''` |
| Trang tính1/26/9 | `data['_tools_'].formatLang(sum(data['_object_'].order_line.mapped('product_packaging_qty')))` |
| Trang tính1/26/10 | `data['_tools_'].formatLang(sum(data['_object_'].order_line.mapped('secondary_qty')))` |
| Trang tính1/26/11 | `data['_tools_'].formatLang(sum(data['_object_'].order_line.mapped('product_uom_qty')))` |
| Trang tính1/26/13 | `data['_tools_'].formatLang(data['_object_'].amount_untaxed)` |
| Trang tính1/27/13 | `data['_tools_'].formatLang(data['_object_'].amount_tax)` |
| Trang tính1/28/13 | `data['_tools_'].formatLang(data['_object_'].amount_total)` |
| Trang tính1/30/2 | `data['_tools_'].html2plaintext(data['_object_'].note or '')` |
| Trang tính1/35/3 | `data['_object_'].date_order.strftime('%d/%m/%Y') if data['_object_'].date_order else ''` |
| Trang tính1/37/3 | `data['_object_'].contract_project_id.name or ''` |
| Trang tính1/38/3 | `data['_object_'].payment_term_id.name or ''` |
| Trang tính1/39/3 | `data.salesperson_contact_display` |
| Trang tính1/41/9 | `(data['_object_'].company_id.name or '').upper()` |

## Nhãn tĩnh

CC1-KDVT-01-BM06, TP.HCM, ngày …. tháng …. năm 20….., THƯ BÁO GIÁ, Kính gửi:, Công trình:, Mã sản phẩm, Tên sản phẩm, Diễn giải, Đvt, Barem (Kg/cây), Số cây/ bó, Khối lượng, Đơn giá(đ/kg), Thành tiền, Ghi chú, bó/cuộn, cây, kg, Cộng, VAT, Tổng cộng, Tiêu chuẩn:, Theo tiêu chuẩn của Nhà Sản Xuất., Phương thức giao nhận:, + Bên mua thông báo kế hoạch nhận hàng trước 01-03 ngày., + Thép cuộn: Trọng lượng theo phiếu cân của nhà sản xuất., + Thép cây: Trọng lượng theo barem quốc tế công bố của nhà sản xuất., Hiệu lực báo giá:, Tiến độ và ngày giao hàng:, Theo thỏa thuận và Bên bán sẽ thông báo chi tiết cho Bên mua., Nơi giao hàng:, Thanh toán:, Liên hệ đặt hàng:, XÁC NHẬN CỦA BÊN MUA

## Điều kiện (if)
- `line.display_type == 'line_section'`
- `line.display_type == 'line_note'`
- `line.display_type not in ['line_note','line_section']`

## custom_report()
- cc1_sale_report `pms-scm-frm/cc1_sale_report/models/sale_order.py:6` (sale.order) nhánh=['cc1_bao_gia_vat_tu_thep', 'cc1_bao_gia_vat_tu_thep_va_khac_trading', 'cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf', 'cc1_sale_order_quotation']; khớp báo cáo này=True; khóa=['contact', 'index_map', 'salesperson_contact_display', 'salesperson_contact_display_static_dept', 'salesperson_department_name']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].order_line": 'sale.order.line'}
- Số chuỗi đã dò: 27
- Không thấy trường thiếu.
