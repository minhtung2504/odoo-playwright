# Hồ sơ kỹ thuật: CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `538f027b8741654f3975fe85aaee65fe`). Không chép code.

- report_id: `cc1_stock_report:action_print_cc1_picking_qweb`; loại: In chứng từ; model/xmlid: `cc1_stock_report.action_print_cc1_picking_qweb`
- Tài liệu người dùng: `kho_san_xuat/reports/cc1_kdvt_01_bm20_bien_ban_giao_nhan_hang_hoa.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_stock_report` | có | có | pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml record cc1_stock_report.action_print_cc1_picking_qweb |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_stock_report:action_print_cc1_picking_qweb

- Model: `stock.picking`; report_type: `qweb-pdf`; report_name: `cc1_stock_report.cc1_picking_qweb_template`; output_file: `-`
- print_report_name: `'CC1-KDVT-01-BM20_HANDOVER_AND_RECEIPT_OF_GOODS_REPORT - %s'% (object.name)`
- Lớp action: cc1_stock_report (pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml)

## QWeb
- Template: `cc1_stock_report.cc1_picking_qweb_template`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: cc1_stock_report.cc1_picking_qweb_template (pms-scm-frm/cc1_stock_report/data/templates.xml)

Bảng trong `cc1_stock_report.cc1_picking_qweb_template`: th = []
  - tr foreach=None: [['t-esc=delivery_partner.name'], ['']]
  - tr foreach=None: [["t-esc=(delivery_rep.is_company == False and delivery_rep.type == 'contact') and delivery_rep.name or delivery_rep.represent or delivery_rep.name"], ['t-esc=delivery_rep.function'], ['']]
  - tr foreach=None: [['t-esc=delivery_rep.mobile'], [''], ['t-esc=delivery_rep.email'], ['']]
  - tr foreach=None: [['t-esc=received_partner.name'], ['']]
  - tr foreach=None: [["t-esc=(received_rep.is_company == False and received_rep.type == 'contact') and received_rep.name or received_rep.represent or received_rep.name"], ['t-esc=received_rep.function'], ['']]
  - tr foreach=None: [['t-esc=received_rep.mobile'], [''], ['t-esc=received_rep.email'], ['']]

Bảng trong `cc1_stock_report.cc1_picking_qweb_template`: th = ['STT', 'Chủng loại hàng hóa', 'Số lượng', 'ĐVT', 'Ghi chú', 'Tổng cộng']
  - tr foreach=o.move_ids_without_package: [['t-esc=stt', 't-value=stt+1'], ['t-field=line.product_id.display_name'], ['t-field=line.product_uom_qty'], ['t-field=line.product_uom'], ['']]
  - tr foreach=None: [['t-esc=total'], [''], ['']]

Bảng trong `cc1_stock_report.cc1_picking_qweb_template`: th = ['STT', 'Tên chứng từ', 'Đã bàn giao', 'Ghi chú']
  - tr foreach=None: [['1'], ['Giấy chứng nhận chất lượng sản phẩm'], [''], ['']]
  - tr foreach=None: [['2'], ['Giấy chứng nhận xuất xưởng'], [''], ['']]
  - tr foreach=None: [['3'], ['Biên bản giao nhận'], [''], ['']]
  - tr foreach=None: [['4'], ['Phiếu cân'], [''], ['']]
  - tr foreach=None: [['5'], [''], [''], ['']]
  - tr foreach=None: [['6'], [''], [''], ['']]

Bảng trong `cc1_stock_report.cc1_picking_qweb_template`: th = ['ĐẠI DIỆN BÊN VẬN CHUYỂN', 'ĐẠI DIỆN BÊN GIAO', 'ĐẠI DIỆN BÊN NHẬN']

Vòng lặp: `o in docs`; `line in o.move_ids_without_package`

Ô in ra:
- `{'tag': 't', 't-value': 'o.picking_type_id.code'}`
- `{'tag': 't', 't-value': 'o.purchase_id.date_approve or False'}`
- `{'tag': 't', 't-value': 'o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.location_id.warehouse_id.partner_id or o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'o.purchase_id.name'}`
- `{'tag': 't', 't-value': 'o.sale_id and o.sale_id.date_order or o.date_done'}`
- `{'tag': 't', 't-value': 'o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.sale_id and o.sale_id.user_id.partner_id or o.location_id.warehouse_id.partner_id or o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'o.sale_id.name or o.origin'}`
- `{'tag': 't', 't-value': 'o.sale_id.date_order or False'}`
- `{'tag': 't', 't-value': 'o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.purchase_id.user_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id'}`
- `{'tag': 't', 't-value': 'o.sale_id.name'}`
- `{'tag': 't', 't-value': 'o.purchase_id.date_approve or False'}`
- `{'tag': 't', 't-value': 'o.partner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.owner_id'}`
- `{'tag': 't', 't-value': 'o.purchase_id.name'}`
- `{'tag': 't', 't-value': 'o.sale_id.date_order or False'}`
- `{'tag': 't', 't-value': 'o.partner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.sale_id and o.sale_id.user_id.partner_id or o.location_dest_id.warehouse_id.partner_id or o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.sale_id.name'}`
- `{'tag': 't', 't-value': 'o.purchase_id.date_approve or o.sale_id.date_order or o.date_done'}`
- `{'tag': 't', 't-value': 'o.partner_id.commercial_partner_id'}`
- `{'tag': 't', 't-value': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.purchase_id.user_id.partner_id or o.location_dest_id.warehouse_id.partner_id or o.company_id.partner_id'}`
- `{'tag': 't', 't-value': 'o.purchase_id.name or o.sale_id.name or o.origin'}`
- `{'tag': 't', 't-esc': 'o.name'}`
- `{'tag': 't', 't-esc': 'char_order'}`
- `{'tag': 't', 't-esc': "confirmation_date and confirmation_date.strftime(', ngày %d tháng %m năm %Y')"}`
- `{'tag': 't', 't-esc': 'o.origin'}`
- `{'tag': 't', 't-esc': "o.date and o.date.strftime('ngày %d tháng %m năm %Y')"}`
- `{'tag': 't', 't-esc': "(o.date_done and o.date_done or datetime.datetime.now()).strftime('ngày %d tháng %m năm %Y, ')"}`
- `{'tag': 't', 't-esc': 'received_partner.name'}`
- `{'tag': 't', 't-esc': 'received_partner.contact_address'}`
- `{'tag': 't', 't-esc': 'delivery_partner.name', 'if': 'delivery_partner'}`
- `{'tag': 't', 't-esc': "(delivery_rep.is_company == False and delivery_rep.type == 'contact') and delivery_rep.name or delivery_rep.represent or delivery_rep.name", 'if': 'delivery_rep'}`
- `{'tag': 't', 't-esc': 'delivery_rep.function', 'if': 'delivery_rep'}`
- `{'tag': 't', 't-esc': 'delivery_rep.mobile', 'if': 'delivery_rep'}`
- `{'tag': 't', 't-esc': 'delivery_rep.email', 'if': 'delivery_rep'}`
- `{'tag': 't', 't-esc': 'received_partner.name', 'if': 'received_partner'}`
- `{'tag': 't', 't-esc': "(received_rep.is_company == False and received_rep.type == 'contact') and received_rep.name or received_rep.represent or received_rep.name", 'if': 'received_rep'}`
- `{'tag': 't', 't-esc': 'received_rep.function', 'if': 'received_rep'}`
- `{'tag': 't', 't-esc': 'received_rep.mobile', 'if': 'received_rep'}`
- `{'tag': 't', 't-esc': 'received_rep.email', 'if': 'received_rep'}`
- `{'tag': 't', 't-esc': 'o.picking_type_id.name'}`
- `{'tag': 't', 't-esc': 'o.location_id.display_name'}`
- `{'tag': 't', 't-esc': 'o.location_dest_id.display_name'}`
- `{'tag': 't', 't-value': '1'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 'span', 't-esc': 'stt'}`
- `{'tag': 't', 't-value': 'stt+1'}`
- `{'tag': 'span', 't-field': 'line.product_id.display_name'}`
- `{'tag': 'span', 't-field': 'line.product_uom_qty'}`
- `{'tag': 'span', 't-field': 'line.product_uom'}`
- `{'tag': 't', 't-value': 'total + line.product_uom_qty'}`
- `{'tag': 't', 't-esc': 'total'}`
- `{'tag': 't', 't-esc': "datetime.datetime.now().strftime('%Y')"}`

## Kiểm tra trường
- Biến: {'line in o.move_ids_without_package': 'stock.move'}
- Số chuỗi đã dò: 28
- Không thấy trường thiếu.
