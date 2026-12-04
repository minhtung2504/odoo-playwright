# Hồ sơ kỹ thuật: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `538f027b8741654f3975fe85aaee65fe`). Không chép code.

- report_id: `cc1_stock_report:act_report_bien_ban_giao_nhan_khac_xlsx`; loại: In chứng từ; model/xmlid: `cc1_stock_report.act_report_bien_ban_giao_nhan_khac_xlsx`
- Tài liệu người dùng: `kho_san_xuat/reports/cc1_kdvt_bien_ban_giao_nhan_vat_tu_khac_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_stock_report` | có | có | pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml record cc1_stock_report.act_report_bien_ban_giao_nhan_khac_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_stock_report:act_report_bien_ban_giao_nhan_khac_xlsx

- Model: `stock.picking`; report_type: `controller`; report_name: `cc1_bien_ban_giao_nhan_khac_xlsx`; output_file: `xlsx`
- print_report_name: `'CC1-KDVT_BIEN BAN GIAO NHAN VAT TU KHAC - %s'% (object.name or 'N/A')`
- Lớp action: cc1_stock_report (pms-scm-frm/cc1_stock_report/reports/stock_picking_report.xml)
- File mẫu: `pms-scm-frm/cc1_stock_report/templates/template_bien_ban_giao_nhan_khac_trading.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_'].sale_id.contract_project_id.partner_ids` (sheet Sheet1, hàng thân 16)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `(line.name or '') + ' - ' + (line.mobile or '')` |
| 8 | ? | `line.function or ''` |

Vòng lặp `index, line in enumerate(data['_object_'].move_ids_without_package)` (sheet Sheet1, hàng thân 26)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `index+1 or ''` |
| 2 | Quy cách sản phẩm | `line.description_picking or ''` |
| 4 | Chiều dài | `line.product_id.width or ''` |
| 5 | Chủng loại | `line.manufacturere_id.name or ''` |
| 6 | Barem | `line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacturere_id)[0].factor_secondary2uom if line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacturere_id) else ''` |
| 7 | Khối lượng ĐVT 1 | `line.quantity or ''` |
| 8 | Khối lượng ĐVT 2 | `line.secondary_qty if line.use_secondary_unit else 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/3 | `(data['_object_'].company_id and data['_object_'].company_id.name or '').upper()` |
| Sheet1/3/3 | `data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.contact_address_inline or ''` |
| Sheet1/4/3 | `data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.phone or '' ; data._object_.company_id and data._object_.company_id.partner_id and data._object_.company_id.partner_id.fax or ''` |
| Sheet1/7/1 | `(data['_object_'].sale_id.contract_project_id.name or '').upper()` |
| Sheet1/8/1 | `data['_object_'].sale_id.name if data['_object_'].sale_id else data['_object_'].purchase_id.name if data['_object_'].purchase_id else 'N/A'` |
| Sheet1/9/1 | `(data['_object_'].sale_id.contract_project_id.name or '').upper()` |
| Sheet1/10/3 | `(data['_object_'].sale_id.user_id.company_id and data['_object_'].sale_id.user_id.company_id.name or '').upper()` |
| Sheet1/11/2 | `data['_object_'].sale_id.user_id.name or ''` |
| Sheet1/11/7 | `data['_object_'].sale_id.user_id.employee_id.job_title if data['_object_'].sale_id.user_id.employee_id else ''` |
| Sheet1/12/2 | `data['_object_'].sale_id.user_id.mobile or ''` |
| Sheet1/12/7 | `data['_object_'].sale_id.user_id.login or ''` |
| Sheet1/13/3 | `(data['_object_'].sale_id.partner_id.name and data['_object_'].sale_id.partner_id.name or '').upper()` |
| Sheet1/14/3 | `(data['_object_'].sale_id.contract_project_id.project_department or '').upper()` |
| Sheet1/16/2 | `(line.name or '') + ' - ' + (line.mobile or '')` |
| Sheet1/16/8 | `line.function or ''` |
| Sheet1/19/3 | `data['_object_'].partner_id.name or ''` |
| Sheet1/26/1 | `index+1 or ''` |
| Sheet1/26/2 | `line.description_picking or ''` |
| Sheet1/26/4 | `line.product_id.width or ''` |
| Sheet1/26/5 | `line.manufacturere_id.name or ''` |
| Sheet1/26/6 | `line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacturere_id)[0].factor_secondary2uom if line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacturere_id) else ''` |
| Sheet1/26/7 | `line.quantity or ''` |
| Sheet1/26/8 | `line.secondary_qty if line.use_secondary_unit else 0` |
| Sheet1/28/7 | `sum(data['_object_'].move_ids_without_package.mapped('quantity')) or ''` |
| Sheet1/28/8 | `sum(data['_object_'].move_ids_without_package.filtered(lambda l: l.use_secondary_unit).mapped('secondary_qty'))` |
| Sheet1/39/1 | `data['_object_'].partner_id.name or ''` |

## Nhãn tĩnh

BIÊN BẢN XÁC NHẬN – GIAO NHẬN HÀNG HÓA, ĐẠI DIỆN BÊN BÁN:, Ông/bà :, Điện thoại, ĐẠI DIỆN BÊN MUA :, Ông/bà :, Chức vụ:, ĐẠI DIỆN BÊN NHẬN:, Ông/bà :, Điện thoại/CCCD:, Số xe, Cùng nhau thống nhất lập biên bản giao nhận hàng hóa như sau:, I- Hàng hóa:, STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối lượng ĐVT 1, Khối lượng ĐVT 2, Ghi Chú, Tổng Cộng, II- Chứng từ kèm theo, STT, Tên chứng từ, Đã bàn giao, Ghi chú, 1, Giấy chứng nhận chất lượng sản phẩm và chứng chỉ xuất xưởng, 2, Giấy chứng nhận xuất xưởng, 3, Biên bản giao nhận, 4, Phiếu cân, Việc giao nhận hàng hóa được hoàn tất vào hồi..... ngày tháng năm 2026. Kể từ bây giờ bên giao hàng hóa không còn chịu trách nhiệm giải quyết sự thiếu hụt về chủng loại, số lượng, chất lượng và số loại chứng từ kèm theo (nếu có) của hàng hóa đã giao.Việc quản lý hàng hóa trên thuộc bên nhận hàng., Biên bản được lập thành 06 bản, mỗi bên giữ 02 bản có giá trị như nhau., ĐẠI DIỆN BÁN HÀNG, PHÒNG CHỌN THẦU, BAN ĐIỀU HÀNH, ĐẠI DIỆN BÊN NHẬN

## Điều kiện (if)

## custom_report()
- cc1_stock_report `pms-scm-frm/cc1_stock_report/models/stock_picking.py:130` (stock.picking) nhánh=không; khớp báo cáo này=False; khóa=['bang_chu', 'co', 'dia_chi', 'dia_diem', 'kho', 'ly_do', 'nam', 'ngay', 'nguoi_nhan', 'no', 'pad', 'phieu', 'so', 'thang', 'tong_cong']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"line in data['_object_'].sale_id.contract_project_id.partner_ids": 'res.partner'}
- Số chuỗi đã dò: 22
- Không thấy trường thiếu.
