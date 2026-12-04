# Hồ sơ kỹ thuật: Request for Quotation (.pdf)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `eabae68869e8ce0ec12aac10cd8dd83e`). Không chép code.

- report_id: `cc1_purchase_report:act_report_request_for_quotation_pdf`; loại: In chứng từ; model/xmlid: `cc1_purchase_report.act_report_request_for_quotation_pdf`
- Tài liệu người dùng: `mua_hang/reports/request_for_quotation_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_purchase_report` | có | có | pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml record cc1_purchase_report.act_report_request_for_quotation_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_purchase_report:act_report_request_for_quotation_pdf

- Model: `purchase.order`; report_type: `controller`; report_name: `cc1_purchase_report.mau_de_nghi_bao_gia_pdf`; output_file: `pdf`
- print_report_name: `'[%s] Request for Quotation' % (object.name or 'N/A')`
- Lớp action: cc1_purchase_report (pms-scm-frm/cc1_purchase_report/reports/purchase_order_report.xml)
- File mẫu: `pms-scm-frm/cc1_purchase_report/templates/mau_de_nghi_bao_gia.ods`

## Bảng cột theo vòng lặp

Vòng lặp `i, line in enumerate(data['_object_'].order_line)` (sheet Sheet1, hàng thân 13)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `i + 1` |
| 2 | Chủng loại hàng hóa | `line.product_id.name or ''` |
| 5 | ĐVT | `line.product_uom.name or ''` |
| 6 | Barem | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else ''` |
| 7 | Khối lượng | `line.product_qty or ''` |
| 8 | Đơn giá | `line.price_unit or ''` |
| 9 | Thành tiền | `line.price_subtotal or ''` |

Vòng lặp `tax_group in [grp for st, grps in (data['_object_'].tax_totals['groups_by_subtotal'] if data['_object_'].tax_totals else {}).items() for grp in grps if grp['tax_group_amount'] > 0]` (sheet Sheet1, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `tax_group['tax_group_name']` |
| 9 | Thành tiền | `tax_group['tax_group_amount']` |

Vòng lặp `i, line in enumerate(data['_object_'].purchase_order_note_ids)` (sheet Sheet1, hàng thân 22)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `i + 1` |
| 2 | ? | `line.note_type_id.name or ''` |
| 3 | ? | `line.content or ''` |
| 4 | ? | `line.content or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/10 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/3/10 | `data['_object_'].company_id.website or ''` |
| Sheet1/6/10 | `data['_object_'].date_order.strftime("%d/%m/%Y") if data['_object_'].date_order else ''` |
| Sheet1/7/3 | `data['_object_'].partner_id.name or ''` |
| Sheet1/13/1 | `i + 1` |
| Sheet1/13/2 | `line.product_id.name or ''` |
| Sheet1/13/5 | `line.product_uom.name or ''` |
| Sheet1/13/6 | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else ''` |
| Sheet1/13/7 | `line.product_qty or ''` |
| Sheet1/13/8 | `line.price_unit or ''` |
| Sheet1/13/9 | `line.price_subtotal or ''` |
| Sheet1/15/9 | `data['_object_'].amount_untaxed` |
| Sheet1/17/1 | `tax_group['tax_group_name']` |
| Sheet1/17/9 | `tax_group['tax_group_amount']` |
| Sheet1/19/9 | `data['_object_'].amount_total` |
| Sheet1/22/1 | `i + 1` |
| Sheet1/22/2 | `line.note_type_id.name or ''` |
| Sheet1/22/3 | `line.content or ''` |
| Sheet1/22/4 | `line.content or ''` |
| Sheet1/25/1 | `i + 1` |
| Sheet1/25/4 | `data['_object_'].env.user.name or ''` |
| Sheet1/25/9 | `data['_object_'].env.user.email or ''` |
| Sheet1/28/7 | `(data['_object_'].company_id.name or '').upper()` |

## Nhãn tĩnh

ĐỀ NGHỊ BÁO GIÁ, Ngày, Kính gửi:, Trước tiên, chúng tôi xin gửi lời chào tốt đẹp đến Quý Công ty. Được biết Quý Công ty là đơn vị có khả năng cung cấp các sản phẩm, hàng hoá, vật tư cho các dự án, công trình., Chúng tôi xin mời Quý Công ty chào giá cạnh tranh cho chúng tôi với các thông tin về sản phẩm như sau:, STT, Chủng loại hàng hóa, ĐVT, Barem, Khối lượng, Đơn giá, Thành tiền, (Kg/cuộn), Tổng Cộng (Chưa VAT), Tổng Cộng (Bao gồm VAT), Thông tin người liên hệ trực tiếp, Email:

## Điều kiện (if)
- `line.content and line.note_type_id.code != 'information_contact'`
- `line.note_type_id.code == 'information_contact'`

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 9
- Không thấy trường thiếu.
