# Hồ sơ kỹ thuật: Phiếu Nhập Mua (XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `566accd71f240552e65d3a9c26d10a14`). Không chép code.

- report_id: `cc1_frm:report_phieu_nhap_mua_xlsx`; loại: In chứng từ; model/xmlid: `cc1_frm.report_phieu_nhap_mua_xlsx`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phieu_nhap_mua_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_frm` | có | có | pms-scm-frm/cc1_frm/reports/account_move_report.xml record cc1_frm.report_phieu_nhap_mua_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_frm/reports/account_move_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_frm:report_phieu_nhap_mua_xlsx

- Model: `account.move`; report_type: `controller`; report_name: `cc1_frm.phieu_nhap_mua_xlsx`; output_file: `xlsx`
- print_report_name: `'[%s] Phiếu Nhập Mua' % (object.name or 'N/A')`
- Lớp action: cc1_frm (pms-scm-frm/cc1_frm/reports/account_move_report.xml)
- File mẫu: `pms-scm-frm/cc1_frm/templates/mau_phieu_nhap_mua_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].invoice_line_ids` (sheet Sheet1, hàng thân 16)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | KHO | `(line.purchase_order_id.picking_type_id.default_location_dest_id.complete_name) or ''` |
| 2 | Mã vật tư | `line.product_id.default_code or ''` |
| 3 | VẬT TƯ | `line.product_id.name or ''` |
| 4 | ĐVT | `line.product_uom_id.name or ''` |
| 5 | TK | `line.account_id.code or ''` |
| 6 | SL | `line.quantity or ''` |
| 7 | GIÁ | `line.price_unit or ''` |
| 8 | TIỀN | `line.price_subtotal or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/2/1 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Sheet1/5/4 | `data['_object_'].invoice_date.strftime('Ngày %d Tháng %m Năm %Y') if data['_object_'].invoice_date else ''` |
| Sheet1/5/8 | `data['_object_'].name or ''` |
| Sheet1/8/2 | `data['_object_'].partner_id.commercial_partner_id.name` |
| Sheet1/9/2 | `data['_object_'].partner_id.contact_address_inline or ''` |
| Sheet1/10/2 | `data['_object_'].ref or ''` |
| Sheet1/10/3 | `data['_object_'].serial_no or ''` |
| Sheet1/10/6 | `data['_object_'].invoice_date.strftime('%d/%m/%Y') if data['_object_'].invoice_date else ''` |
| Sheet1/11/2 | `data.account_credit` |
| Sheet1/12/2 | `data.label` |
| Sheet1/16/1 | `(line.purchase_order_id.picking_type_id.default_location_dest_id.complete_name) or ''` |
| Sheet1/16/2 | `line.product_id.default_code or ''` |
| Sheet1/16/3 | `line.product_id.name or ''` |
| Sheet1/16/4 | `line.product_uom_id.name or ''` |
| Sheet1/16/5 | `line.account_id.code or ''` |
| Sheet1/16/6 | `line.quantity or ''` |
| Sheet1/16/7 | `line.price_unit or ''` |
| Sheet1/16/8 | `line.price_subtotal or ''` |
| Sheet1/18/8 | `data['_object_'].amount_untaxed` |
| Sheet1/20/8 | `data['_object_'].amount_tax` |
| Sheet1/21/6 | `sum(data['_object_'].invoice_line_ids.mapped('quantity'))` |
| Sheet1/21/7 | `sum(data['_object_'].invoice_line_ids.mapped('price_unit'))` |
| Sheet1/21/8 | `data['_object_'].amount_total` |
| Sheet1/22/8 | `data['_tools_'].amount_to_text(data['_object_'].with_context(lang='vi_VN').env, data['_object_'].tax_totals['amount_total']).capitalize()` |

## Nhãn tĩnh

PHIẾU NHẬP MUA, Họ tên người giao hàng, Đơn vị, Địa chỉ, Số hóa đơn, Ngày:, Tài khoản có, Diễn giải, KHO, Mã vật tư, VẬT TƯ, ĐVT, TK, SL, GIÁ, TIỀN, TỔNG CỘNG TIỀN HÀNG, CHI PHÍ, TỔNG CỘNG TIỀN THUẾ, TỔNG CỘNG, Ngày ..... tháng ..... năm ......, KẾ TOÁN TRƯỞNG, NGƯỜI LẬP BIỂU, (Ký, họ tên), (Ký, họ tên, đóng dấu)

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].invoice_line_ids": 'account.move.line'}
- Số chuỗi đã dò: 23
- Không thấy trường thiếu.
