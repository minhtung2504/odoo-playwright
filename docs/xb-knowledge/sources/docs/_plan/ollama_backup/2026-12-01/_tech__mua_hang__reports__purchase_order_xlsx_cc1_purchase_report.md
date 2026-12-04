# Hồ sơ kỹ thuật: Purchase Order (.xlsx)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `eabae68869e8ce0ec12aac10cd8dd83e`). Không chép code.

- report_id: `cc1_purchase_report:act_report_purchase_order_xlsx`; loại: In chứng từ; model/xmlid: `cc1_purchase_report.act_report_purchase_order_xlsx`
- Tài liệu người dùng: `mua_hang/reports/purchase_order_xlsx_cc1_purchase_report.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_purchase_report` | có | có | pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml record cc1_purchase_report.act_report_purchase_order_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_purchase_report:act_report_purchase_order_xlsx

- Model: `purchase.order`; report_type: `controller`; report_name: `cc1_purchase_report.bang_in_xac_nhan_don_hang_xlsx`; output_file: `xlsx`
- print_report_name: `'[%s] Purchase Order' % (object.name or 'N/A')`
- Lớp action: cc1_purchase_report (pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml)
- File mẫu: `pms-scm-frm/cc1_purchase_report/templates/template_purchase_order.ods`

## Bảng cột theo vòng lặp

Vòng lặp `i, line in enumerate(data['_object_'].order_line)` (sheet Sheet1, hàng thân 25)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `i+1` |
| 2 | Chủng loại hàng hóa | `''.join(c for c in (line.name or '') if c.isprintable())` |
| 5 | Số lượng | `line.product_qty or ''` |
| 6 | ĐVT | `line.product_uom.name or ''` |
| 7 | Đơn giá(chưa GTGT) | `line.price_unit or ''` |
| 8 | ThuếGTGT | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' else '')` |
| 9 | Thành tiền(VND) | `line.price_subtotal or ''` |

Vòng lặp `subtotal in data['_object_'].tax_totals['subtotals']` (sheet Sheet1, hàng thân 28)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 9 | Thành tiền(VND) | `subtotal['amount'] or 0` |

Vòng lặp `amount_by_group in data['_object_'].tax_totals['groups_by_subtotal'][subtotal['name']]` (sheet Sheet1, hàng thân 30)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `amount_by_group['tax_group_name']` |
| 9 | Thành tiền(VND) | `amount_by_group['tax_group_amount'] or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/2/3 | `data._object_.company_id.partner_id.phone or '' ; data._object_.company_id.partner_id.fax or '' ; data['_object_'].company_id.website or ''` |
| Sheet1/9/1 | `data._object_.name or ''` |
| Sheet1/11/1 | `data['_object_'].date_planned.strftime('ngày %d tháng %m năm %Y') if data['_object_'].date_planned else ''` |
| Sheet1/13/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/14/3 | `'Đinh Tú Tài' if data._object_.business_type == 'trading' else 'Đinh Văn Hùng'` |
| Sheet1/14/7 | `'GĐ CƯ&KDVT' if data._object_.business_type == 'trading' else 'Phó Tổng Giám Đốc'` |
| Sheet1/15/3 | `(data._object_.create_uid.name or '')` |
| Sheet1/15/7 | `(data._object_.create_uid.partner_id.function or '')` |
| Sheet1/16/3 | `(data._object_.create_uid.partner_id.phone or '')` |
| Sheet1/16/7 | `(data._object_.create_uid.partner_id.email or '')` |
| Sheet1/18/1 | `(data['_object_'].partner_id.name or '').upper()` |
| Sheet1/19/3 | `(data._object_.partner_id.represent or '')` |
| Sheet1/19/7 | `(data._object_.partner_id.function or '')` |
| Sheet1/25/1 | `i+1` |
| Sheet1/25/2 | `''.join(c for c in (line.name or '') if c.isprintable())` |
| Sheet1/25/5 | `line.product_qty or ''` |
| Sheet1/25/6 | `line.product_uom.name or ''` |
| Sheet1/25/7 | `line.price_unit or ''` |
| Sheet1/25/8 | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' else '')` |
| Sheet1/25/9 | `line.price_subtotal or ''` |
| Sheet1/28/9 | `subtotal['amount'] or 0` |
| Sheet1/30/1 | `amount_by_group['tax_group_name']` |
| Sheet1/30/9 | `amount_by_group['tax_group_amount'] or 0` |
| Sheet1/33/9 | `data['_object_'].tax_totals['amount_total'] or 0` |
| Sheet1/34/3 | `data['_tools_'].amount_to_text(data['_object_'].with_context(lang='vi_VN').env, data['_object_'].tax_totals['amount_total']).capitalize()` |
| Sheet1/37/4 | `data['_object_'].contract_project_id.name or ''` |
| Sheet1/38/4 | `data['_object_'].date_planned.strftime('ngày %d tháng %m năm %Y') if data['_object_'].date_planned else ''` |
| Sheet1/39/4 | `data['_object_'].contract_project_id.company_id.street or ''` |
| Sheet1/40/4 | `data['_object_'].payment_term_id.name or ''` |
| Sheet1/41/4 | `data['_object_'].custom_requisition_id.name or ''` |
| Sheet1/44/4 | `data['_object_'].custom_requisition_id.create_uid.name or ''` |
| Sheet1/44/8 | `data['_object_'].custom_requisition_id.create_uid.partner_id.phone or ''` |
| Sheet1/45/4 | `data['_object_'].contract_project_id.user_id.name or ''` |
| Sheet1/45/8 | `data['_object_'].contract_project_id.user_id.partner_id.phone or ''` |

## Nhãn tĩnh

XÁC NHẬN ĐƠN HÀNG, Căn cứ vào tình hình thực tế, Người đại diện:, Thực hiện:, Người đại diện:, Hai bên thỏa thuận đồng ý xác lập, ký kết và thực hiện xác nhận đơn hàng với các nội dung chính như sau:, STT, Chủng loại hàng hóa, Số lượng, ĐVT, Đơn giá(chưa GTGT), ThuếGTGT, Thành tiền(VND), Ghi chú, Tổng chưa thuế GTGT, Tổng cộng, Bằng chữ:, I. THÔNG TIN ĐẶT HÀNG, -, Tên công trình:, -, Thời gian giao hàng:, -, Nơi giao hàng:, -, Thời hạn thanh toán:, -, Hồ sơ gốc:, II. GIAO NHẬN, -, Đại diện nhận hàng:, ĐẠI DIỆN BÊN A, ĐẠI DIỆN BÊN B

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 15
- Không thấy trường thiếu.
