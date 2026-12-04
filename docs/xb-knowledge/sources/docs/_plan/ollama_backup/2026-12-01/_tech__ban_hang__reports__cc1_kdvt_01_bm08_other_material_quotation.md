# Hồ sơ kỹ thuật: [CC1-KDVT-01-BM08] Other Material Quotation

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `e2f6b94c6246c932b50ed40c07caf357`). Không chép code.

- report_id: `cc1_sale_report:report_cc1_sale_quotation`; loại: In chứng từ; model/xmlid: `cc1_sale_report.report_cc1_sale_quotation`
- Tài liệu người dùng: `ban_hang/reports/cc1_kdvt_01_bm08_other_material_quotation.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_sale_report` | có | có | pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml record cc1_sale_report.report_cc1_sale_quotation |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_sale_report:report_cc1_sale_quotation

- Model: `sale.order`; report_type: `controller`; report_name: `cc1_sale_order_quotation`; output_file: `xlsx`
- print_report_name: `'CC1-KDVT-01-BM08_OTHER_MATERIAL_QUOTATION - %s'% (object.name or 'N/A')`
- Lớp action: cc1_sale_report (pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml)
- File mẫu: `pms-scm-frm/cc1_sale_report/templates/cc1_sale_order_quotation.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, line in enumerate(data._object_.order_line)` (sheet PR, hàng thân 14)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `line.name` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| PR/1/4 | `data._object_.company_id and data._object_.company_id.name.upper() or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.contact_address_inline or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.phone or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.fax or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.website or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.email or ''` |
| PR/2/4 | `data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.contact_address_inline or ''` |
| PR/3/4 | `data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.phone or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.fax or ''` |
| PR/4/4 | `data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.website or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.email or ''` |
| PR/6/1 | `data._object_.name or ''` |
| PR/8/2 | `data._object_.partner_id.name or ''` |
| PR/9/2 | `data._object_.contract_project_id and data._object_.contract_project_id.name or ''` |
| PR/10/1 | `data._object_.team_id and data._object_.team_id.name or '' ; data._object_.partner_id.name or '' ; data._object_.contract_project_id and data._object_.contract_project_id.name + ' ' or ''` |
| PR/14/1 | `line.name` |
| PR/17/1 | `line.name` |
| PR/20/1 | `data.index_map.get(line.id, '')` |
| PR/20/2 | `line.product_id.default_code or line.product_template_id.default_code or ''` |
| PR/20/3 | `line.product_id.name or line.product_template_id.name or ''` |
| PR/20/5 | `line.name if ((line.product_id.display_name or line.product_template_id.name or '') != line.name) else ''` |
| PR/20/7 | `line.brand_manufacturer_id.name or ''` |
| PR/20/8 | `line.product_uom.name or ''` |
| PR/20/9 | `line.price_unit` |
| PR/20/10 | `line.product_uom_qty` |
| PR/20/11 | `line.price_subtotal` |
| PR/23/1 | `data.index_map.get(line.id, '')` |
| PR/23/2 | `line.product_id.default_code or line.product_template_id.default_code or ''` |
| PR/23/3 | `line.product_id.name or line.product_template_id.name or ''` |
| PR/23/5 | `line.name if ((line.product_id.name or line.product_template_id.name or '') not in line.name) else ''` |
| PR/23/7 | `line.brand_manufacturer_id.name or ''` |
| PR/23/8 | `line.product_uom.name or ''` |
| PR/23/9 | `line.price_unit` |
| PR/23/10 | `line.product_uom_qty` |
| PR/23/11 | `line.price_subtotal` |
| PR/27/11 | `data._object_.amount_untaxed or ''` |
| PR/30/3 | `data.contact or ''` |
| PR/31/7 | `data._object_.company_id and data._object_.company_id.name.upper() or ''` |

## Nhãn tĩnh

................., Ngày ... tháng ... năm 20......, THƯ BÁO GIÁ, STT, Mã sản phẩm, Tên sản phẩm, Diễn giải, Qui cách & Thương hiệu, Đơn vị, Đơn giá(VNĐ), Khối lượng, Thành tiền(VNĐ), Ghi chú, Tổng giá trị, *Ghi chú:, Liên hệ đặt hàng:, XÁC NHẬN CỦA BÊN MUA

## Điều kiện (if)
- `line.display_type == 'line_section'`
- `line.display_type == 'line_note'`
- `line.display_type not in ['line_note','line_section'] and not line.product_id.image_128`
- `line.display_type not in ['line_note','line_section'] and line.product_id.image_512`

## custom_report()
- cc1_sale_report `pms-scm-frm/cc1_sale_report/models/sale_order.py:6` (sale.order) nhánh=['cc1_bao_gia_vat_tu_thep', 'cc1_bao_gia_vat_tu_thep_va_khac_trading', 'cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf', 'cc1_sale_order_quotation']; khớp báo cáo này=True; khóa=['contact', 'index_map', 'salesperson_contact_display', 'salesperson_contact_display_static_dept', 'salesperson_department_name']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
