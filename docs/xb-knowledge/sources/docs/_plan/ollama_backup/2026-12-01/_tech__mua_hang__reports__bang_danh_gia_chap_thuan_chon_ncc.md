# Hồ sơ kỹ thuật: Bảng đánh giá & chấp thuận chọn NCC

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `3425432ae2e249e56f59f798a1217847`). Không chép code.

- report_id: `cc1_requisition_report:bang_danh_gia_va_chap_thuan_chon_ncc_action_report`; loại: In chứng từ; model/xmlid: `cc1_requisition_report.bang_danh_gia_va_chap_thuan_chon_ncc_action_report`
- Tài liệu người dùng: `mua_hang/reports/bang_danh_gia_chap_thuan_chon_ncc.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_requisition_report` | có | có | pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml record cc1_requisition_report.bang_danh_gia_va_chap_thuan_chon_ncc_action_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_requisition_report:bang_danh_gia_va_chap_thuan_chon_ncc_action_report

- Model: `material.purchase.requisition`; report_type: `controller`; report_name: `bang_danh_gia_va_chap_thuan_chon_ncc`; output_file: `xlsx`
- print_report_name: `'[%s] Bang danh gia va chap thuan chon NCC' % (object.name or 'N/A')`
- Lớp action: cc1_requisition_report (pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml)
- File mẫu: `pms-scm-frm/cc1_requisition_report/templates/bang_danh_gia_va_chap_thuan_chon_ncc_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `v in data['vendors']` (sheet Sheet1, hàng thân 5)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 9 | PHÒNG CHỌN THẦU (đoán: ô gộp) | `(v.name or '').upper()` |

Vòng lặp `l in data['lines']` (sheet Sheet1, hàng thân 10)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `l.index` |
| 2 | NỘI DUNG | `l.object.product_id.name or ''` |
| 3 | NSX | `l.object.manufacturere_id.name or ''` |
| 4 | THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | `l.object.product_secondary_qty or 0` |
| 6 | THÔNG TIN / QUY CÁCH / Barem(kg/cây) | `l.barem_ratio` |
| 7 | THÔNG TIN / Trọng lượng(kg) | `l.object.qty or 0` |
| 9 | ĐƠN GIÁ(vnđ/kg) | `l.get(v.id, {` |
| 10 | THÀNH TIỀN(vnđ) | `l.get(v.id, {` |

Vòng lặp `v in data['vendors']` (sheet Sheet1, hàng thân 10)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `l.index` |
| 2 | NỘI DUNG | `l.object.product_id.name or ''` |
| 3 | NSX | `l.object.manufacturere_id.name or ''` |
| 4 | THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | `l.object.product_secondary_qty or 0` |
| 6 | THÔNG TIN / QUY CÁCH / Barem(kg/cây) | `l.barem_ratio` |
| 7 | THÔNG TIN / Trọng lượng(kg) | `l.object.qty or 0` |
| 9 | ĐƠN GIÁ(vnđ/kg) | `l.get(v.id, {` |
| 10 | THÀNH TIỀN(vnđ) | `l.get(v.id, {` |

Vòng lặp `v in data['vendors']` (sheet Sheet1, hàng thân 13)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 9 | ĐƠN GIÁ(vnđ/kg) | `l.get(v.id, 0)` |

Vòng lặp `v in data['vendors']` (sheet Sheet1, hàng thân 16)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 9 | ? | `l.get(v.id, 0)` |

Vòng lặp `v in data['vendors']` (sheet Sheet1, hàng thân 19)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 9 | ? | `l.get(v.id, 0)` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/3/4 | `(data._object_.project_id.name or '').upper()` |
| Sheet1/5/9 | `(v.name or '').upper()` |
| Sheet1/10/1 | `l.index` |
| Sheet1/10/2 | `l.object.product_id.name or ''` |
| Sheet1/10/3 | `l.object.manufacturere_id.name or ''` |
| Sheet1/10/4 | `l.object.product_secondary_qty or 0` |
| Sheet1/10/6 | `l.barem_ratio` |
| Sheet1/10/7 | `l.object.qty or 0` |
| Sheet1/10/9 | `l.get(v.id, {` |
| Sheet1/10/10 | `l.get(v.id, {` |
| Sheet1/13/9 | `l.get(v.id, 0)` |
| Sheet1/16/9 | `l.get(v.id, 0)` |
| Sheet1/19/9 | `l.get(v.id, 0)` |

## Nhãn tĩnh

BẢNG ĐÁNH GIÁ VÀ CHẤP THUẬN CHỌN NHÀ CUNG CẤP, PHÒNG BAN ĐỀ XUẤT:, PHÒNG CHỌN THẦU, DỰ ÁN:, A. TỔNG HỢP BÁO GIÁ, STT, NỘI DUNG, NSX, THÔNG TIN, GHI CHÚ, YÊU CẦU VẬT TƯ (Cây), QUY CÁCH, Trọng lượng(kg), ĐƠN GIÁ(vnđ/kg), THÀNH TIỀN(vnđ), QUY CÁCH(m/cây), Barem(kg/cây), TỔNG CỘNG, VAT, 1. TỔNG CỘNG, GỒM VAT, 3. PHÍ DỰ PHÒNG CHẬM THANH TOÁN 15 NGÀY ĐÃ CỘNG TRONG GIÁ., B. ĐIỀU KIỆN THƯƠNG MẠI, 1, Bảo lãnh thanh toán, 2, Phí Bảo lãnh thanh toán tạm tính cho 30 ngày (max 1,5%/năm, tùy NH), 2, Thời hạn thanh toán 30 ngày kể từ ngày giao hàng., 3, Giao hàng tại công trình, 4, Thời gian cung cấp, 5, Thuận lợi, 6, Bất lợi, 7, Đề xuất

## Điều kiện (if)
- `l.display_type == 'line'`
- `l.display_type == 'line_subtotal'`
- `l.display_type == 'line_tax'`
- `l.display_type == 'line_total'`

## custom_report()
- hotfix_cc1_requisition_report `hotfix/hotfix_cc1_requisition_report/models/material_purchase_requisition.py:8` (material.purchase.requisition) nhánh=['material_purchase_requisitions.purchase_requisition']; khớp báo cáo này=False; khóa=['plan_qty']
- cc1_requisition_report `pms-scm-frm/cc1_requisition_report/models/material_purchase_requisition.py:8` (material.purchase.requisition) nhánh=['bang_danh_gia_va_chap_thuan_chon_ncc', 'material_purchase_requisitions.purchase_requisition_pdf']; khớp báo cáo này=True; khóa=['barem_conversion', 'barem_ratio', 'display_type', 'index', 'lines', 'object', 'orders_per_vendor', 'plan_qty', 'price_subtotal', 'price_tax', 'price_total', 'price_unit', 'vendor_count', 'vendors']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['lines', 'vendor_count', 'vendors']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
