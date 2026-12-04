# Hồ sơ kỹ thuật: Material Purchase Order

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `3425432ae2e249e56f59f798a1217847`). Không chép code.

- report_id: `cc1_requisition_report:material_purchase_order_action_report`; loại: In chứng từ; model/xmlid: `cc1_requisition_report.material_purchase_order_action_report`
- Tài liệu người dùng: `mua_hang/reports/material_purchase_order.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_requisition_report` | có | có | pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml record cc1_requisition_report.material_purchase_order_action_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_requisition_report:material_purchase_order_action_report

- Model: `purchase.order`; report_type: `controller`; report_name: `material_purchase_order`; output_file: `xlsx`
- print_report_name: `'PurchaseOrder_%s_%s' % ((object.name or ''), (object.create_date.today().strftime('%Y%m%d')))`
- Lớp action: cc1_requisition_report (pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml)
- File mẫu: `pms-scm-frm/cc1_requisition_report/templates/material_purchase_order_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].order_line` (sheet Đơn đặt hàng (final), hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `line.name or ''` |

Vòng lặp `subtotal in data['_object_'].tax_totals['subtotals']` (sheet Đơn đặt hàng (final), hàng thân 31)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 11 | ? | `subtotal['amount'] or 0` |

Vòng lặp `amount_by_group in data['_object_'].tax_totals['groups_by_subtotal'][subtotal['name']]` (sheet Đơn đặt hàng (final), hàng thân 33)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 7 | ? | `amount_by_group['tax_group_name']` |
| 11 | ? | `amount_by_group['tax_group_amount'] or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Đơn đặt hàng (final)/1/3 | `(data['_object_'].company_id.name or '').upper()` |
| Đơn đặt hàng (final)/2/2 | `data['_object_'].company_id.street or ''` |
| Đơn đặt hàng (final)/2/3 | `data['_object_'].company_id.partner_id.contact_address_inline or ''` |
| Đơn đặt hàng (final)/3/3 | `data['_object_'].company_id.phone or '' ; data['_object_'].company_id.email or '' ; data['_object_'].company_id.website or ''` |
| Đơn đặt hàng (final)/4/3 | `data['_object_'].company_id.vat or ''` |
| Đơn đặt hàng (final)/7/5 | `data['_object_'].partner_id.name or ''` |
| Đơn đặt hàng (final)/9/5 | `data['_object_'].partner_id.contact_address_inline or ''` |
| Đơn đặt hàng (final)/10/5 | `data['_object_'].partner_id.phone or ''` |
| Đơn đặt hàng (final)/12/3 | `data['_object_'].contract_project_id.name or ''` |
| Đơn đặt hàng (final)/13/3 | `data['_object_'].contract_project_id.location_id.name or ''` |
| Đơn đặt hàng (final)/14/3 | `data['_object_'].date_order.strftime('%d/%m/%Y') if data['_object_'].date_order else ''` |
| Đơn đặt hàng (final)/15/3 | `data['_object_'].custom_requisition_id.request_date.strftime('%d/%m/%Y') if data['_object_'].custom_requisition_id.request_date else ''` |
| Đơn đặt hàng (final)/21/1 | `line.name or ''` |
| Đơn đặt hàng (final)/24/1 | `line.name or ''` |
| Đơn đặt hàng (final)/27/1 | `line.sequence_edit or ''` |
| Đơn đặt hàng (final)/27/2 | `line.product_id.name or ''` |
| Đơn đặt hàng (final)/27/5 | `line.name or ''` |
| Đơn đặt hàng (final)/27/6 | `line.product_id.description_purchase or ''` |
| Đơn đặt hàng (final)/27/7 | `line.brand_manufacturer_id.name or ''` |
| Đơn đặt hàng (final)/27/8 | `line.product_uom.display_name or ''` |
| Đơn đặt hàng (final)/27/9 | `line.product_qty or 0` |
| Đơn đặt hàng (final)/27/10 | `line.price_unit or 0` |
| Đơn đặt hàng (final)/27/11 | `line.price_subtotal or 0` |
| Đơn đặt hàng (final)/31/11 | `subtotal['amount'] or 0` |
| Đơn đặt hàng (final)/33/7 | `amount_by_group['tax_group_name']` |
| Đơn đặt hàng (final)/33/11 | `amount_by_group['tax_group_amount'] or 0` |
| Đơn đặt hàng (final)/36/11 | `data['_object_'].tax_totals['amount_total'] or 0` |
| Đơn đặt hàng (final)/40/2 | `data['_object_'].company_id.name or ''` |
| Đơn đặt hàng (final)/41/2 | `data['_object_'].user_id.name or '' ; data['_object_'].user_id.mobile or ''` |
| Đơn đặt hàng (final)/42/1 | `data['_object_'].notes and '***' or ''` |
| Đơn đặt hàng (final)/42/2 | `data['_tools_'].html2plaintext(data['_object_'].notes) if data['_object_'].notes else ''` |
| Đơn đặt hàng (final)/44/10 | `data['_object_'].date_approve.strftime('Ngày %d tháng %m năm %Y') if data['_object_'].date_approve else ''` |
| Đơn đặt hàng (final)/45/10 | `(data['_object_'].company_id.name or '').upper()` |
| Đơn đặt hàng (final)/46/4 | `(data['_object_'].user_id.department_id.name or '').upper()` |

## Nhãn tĩnh

ĐƠN ĐẶT HÀNG, Kính gửi:, (V/v:, Địa chỉ:, DĐ:, Đề nghị cấp cho công trình:, Địa điểm:, Ngày nhận hàng:, Theo phiếu yêu cầu ngày:, STT, Sản Phẩm, Diễn giải, Xuất Xứ, Nhãn Hiệu, ĐVT, Số Lượng, Đơn giá, Thành Tiền, Ghi Chú, Tổng Cộng, Thành Tiền, Ghi chú : Khi giao hàng phải kèm theo chứng chỉ xuất xưởng và tem / phiếu kiểm định (nếu có), *, Hàng hoá giao nhận phải có chữ ký xác nhận của 2 bên Giao / Nhận hàng đầy đủ - và phải có 2 phiếu,, **, XÁC NHẬN BÊN BÁN, DUYỆT, (ký tên và đóng dấu), (ký tên và đóng dấu)

## Điều kiện (if)
- `line.display_type == 'line_section'`
- `line.display_type == 'line_note'`
- `line.display_type not in ['line_note','line_section']`

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].order_line": 'purchase.order.line'}
- Số chuỗi đã dò: 32
- Không thấy trường thiếu.
