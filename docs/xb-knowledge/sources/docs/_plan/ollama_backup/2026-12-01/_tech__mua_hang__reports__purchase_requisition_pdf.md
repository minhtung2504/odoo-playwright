# Hồ sơ kỹ thuật: Purchase Requisition PDF

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `3425432ae2e249e56f59f798a1217847`). Không chép code.

- report_id: `cc1_requisition_report:report_purchase_requisition_pdf`; loại: In chứng từ; model/xmlid: `cc1_requisition_report.report_purchase_requisition_pdf`
- Tài liệu người dùng: `mua_hang/reports/purchase_requisition_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_requisition_report` | có | có | pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml record cc1_requisition_report.report_purchase_requisition_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_requisition_report:report_purchase_requisition_pdf

- Model: `material.purchase.requisition`; report_type: `controller`; report_name: `material_purchase_requisitions.purchase_requisition_pdf`; output_file: `pdf`
- print_report_name: `'Purchase Requisition %s'% (object.name or 'N/A')`
- Lớp action: cc1_requisition_report (pms-scm-frm/cc1_requisition_report/reports/material_purchase_requisition_report.xml)
- File mẫu: `pms-scm-frm/cc1_requisition_report/templates/purchase_requisition_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, requisition_line in enumerate(data._object_.requisition_line_ids)` (sheet PR, hàng thân 29)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `idx+1` |
| 2 | TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI | `requisition_line.product_id.name or ''` |
| 4 | MÔ TẢ | `'' if requisition_line.product_id.name == requisition_line.description else requisition_line.description` |
| 5 | ĐVT | `requisition_line.uom.name or ''` |
| 6 | KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ | `data.plan_qty[requisition_line.id].contract_qty` |
| 7 | KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC | `data.plan_qty[requisition_line.id].previous_qty` |
| 8 | KHỐI LƯỢNG / CÒN LẠI | `data.plan_qty[requisition_line.id].remaining_qty` |
| 9 | KHỐI LƯỢNG / YÊU CẦU KỲ NÀY | `data.plan_qty[requisition_line.id].current_qty` |
| 10 | KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY | `data.plan_qty[requisition_line.id].cumulative_qty` |
| 11 | %HAO HỤT | `data.plan_qty[requisition_line.id].loss_percent` |
| 12 | NHÀ CUNG CẤP | `'\n'.join(["- %s" % p.name for p in requisition_line.mapped('partner_id')])` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| PR/1/4 | `(data._object_.company_id.name or '').upper()` |
| PR/2/4 | `data._object_.company_id.partner_id.contact_address_inline or ''` |
| PR/3/4 | `data._object_.company_id.partner_id.phone or '' ; data._object_.company_id.partner_id.fax or ''` |
| PR/4/4 | `data._object_.company_id.partner_id.website or '' ; data._object_.company_id.partner_id.email or ''` |
| PR/6/1 | `data['_object_'].request_date.strftime('Ngày %d tháng %m năm %Y') if data['_object_'].request_date else ''` |
| PR/8/1 | `data._object_.name or ''` |
| PR/9/2 | `data._object_.requisiton_responsible_id.department_id.name or ''` |
| PR/10/1 | `data._object_.department_id.name or ''` |
| PR/11/1 | `data._object_.reason or ''` |
| PR/12/1 | `data._object_.project_id.name or ''` |
| PR/12/8 | `data._object_.location_id.name or ''` |
| PR/13/1 | `data._object_.task_id.name or ''` |
| PR/14/1 | `data['_object_'].request_date.strftime('%d/%m/%Y') if data['_object_'].request_date else ''` |
| PR/15/1 | `data['_object_'].receive_date.strftime('%d/%m/%Y') if data['_object_'].receive_date else ''` |
| PR/29/1 | `idx+1` |
| PR/29/2 | `requisition_line.product_id.name or ''` |
| PR/29/4 | `'' if requisition_line.product_id.name == requisition_line.description else requisition_line.description` |
| PR/29/5 | `requisition_line.uom.name or ''` |
| PR/29/6 | `data.plan_qty[requisition_line.id].contract_qty` |
| PR/29/7 | `data.plan_qty[requisition_line.id].previous_qty` |
| PR/29/8 | `data.plan_qty[requisition_line.id].remaining_qty` |
| PR/29/9 | `data.plan_qty[requisition_line.id].current_qty` |
| PR/29/10 | `data.plan_qty[requisition_line.id].cumulative_qty` |
| PR/29/11 | `data.plan_qty[requisition_line.id].loss_percent` |
| PR/29/12 | `'\n'.join(["- %s" % p.name for p in requisition_line.mapped('partner_id')])` |
| PR/33/1 | `data._object_.note or ''` |

## Nhãn tĩnh

PHIẾU YÊU CẦU VẬT TƯ, Trong kế hoạch được duyệt þ, Phát sinh , Đột xuất , Trong kế hoạch được duyệt ¨, Phát sinh þ, Đột xuất ¨, Trong kế hoạch được duyệt ¨, Phát sinh ¨, Đột xuất þ, STT, TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI, MÔ TẢ, ĐVT, KHỐI LƯỢNG, %HAO HỤT, NHÀ CUNG CẤP, GHI CHÚ, THEO HỢP ĐỒNG/ THIẾT KẾ, LŨY KẾ ĐẾN HẾT KỲ TRƯỚC, CÒN LẠI, YÊU CẦU KỲ NÀY, LŨY KẾ ĐẾN KÌ NÀY, *Ghi chú, Ngày ... tháng ... năm 20......, Ngày ... tháng ... năm 20......, Ngày ... tháng ... năm 20......, Ngày ... tháng ... năm 20......, PHÊ DUYỆT, P. QUẢN LÝ DỰ ÁN, BCH CÔNG TRÌNH, NGƯỜI ĐỀ XUẤT

## Điều kiện (if)
- `data._object_.request_classification == 'planned'`
- `data._object_.request_classification == 'unplanned'`
- `data._object_.request_classification == 'emergency'`

## custom_report()
- hotfix_cc1_requisition_report `hotfix/hotfix_cc1_requisition_report/models/material_purchase_requisition.py:8` (material.purchase.requisition) nhánh=['material_purchase_requisitions.purchase_requisition']; khớp báo cáo này=False; khóa=['plan_qty']
- cc1_requisition_report `pms-scm-frm/cc1_requisition_report/models/material_purchase_requisition.py:8` (material.purchase.requisition) nhánh=['bang_danh_gia_va_chap_thuan_chon_ncc', 'material_purchase_requisitions.purchase_requisition_pdf']; khớp báo cáo này=True; khóa=['barem_conversion', 'barem_ratio', 'display_type', 'index', 'lines', 'object', 'orders_per_vendor', 'plan_qty', 'price_subtotal', 'price_tax', 'price_total', 'price_unit', 'vendor_count', 'vendors']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 4
- Không thấy trường thiếu.
