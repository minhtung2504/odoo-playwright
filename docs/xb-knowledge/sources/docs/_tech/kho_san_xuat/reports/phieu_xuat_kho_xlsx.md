# Hồ sơ kỹ thuật: Phiếu Xuất Kho (XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `c3d5335596f7b3c42e8281d21e6a29fb`). Không chép code.

- report_id: `cc1_stock_report:act_report_phieu_xuat_kho_xlsx`; loại: In chứng từ; model/xmlid: `cc1_stock_report.act_report_phieu_xuat_kho_xlsx`
- Tài liệu người dùng: `kho_san_xuat/reports/phieu_xuat_kho_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_stock_report` | có | có | pms-scm-frm/cc1_stock_report/reports/phieu_xuat_kho_report.xml record cc1_stock_report.act_report_phieu_xuat_kho_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_stock_report/reports/phieu_xuat_kho_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_stock_report:act_report_phieu_xuat_kho_xlsx

- Model: `stock.picking`; report_type: `controller`; report_name: `cc1_phieu_xuat_kho_xlsx`; output_file: `xlsx`
- print_report_name: `object._phieu_xuat_kho_print_name()`
- Lớp action: cc1_stock_report (pms-scm-frm/cc1_stock_report/reports/phieu_xuat_kho_report.xml)
- File mẫu: `pms-scm-frm/cc1_stock_report/templates/template_phieu_xuat_kho.ods`

## Bảng cột theo vòng lặp

Vòng lặp `index, line in enumerate(data['_object_'].move_ids)` (sheet Phiếu xuất kho, hàng thân 17)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT / A | `index + 1` |
| 2 | TÊN VẬT TƯ / B | `line.product_id.name or ''` |
| 3 | MÃ VT / C | `line.product_id.default_code or ''` |
| 4 | ĐVT / D | `line.product_uom.name or ''` |
| 5 | SỐ LƯỢNG / YÊU CẦU / 1 | `data['_tools_']['demand_qty'](line)` |
| 6 | SỐ LƯỢNG / THỰC XUẤT / 2 | `line.quantity` |
| 7 | GIÁ / 3 | `data['_tools_']['unit_cost'](line)` |
| 8 | TIỀN / 4 | `data['_tools_']['line_value'](line)` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Phiếu xuất kho/2/1 | `(data['_object_'].company_id and data['_object_'].company_id.name or '').upper()` |
| Phiếu xuất kho/5/1 | `data['phieu']['ngay'] ; data['phieu']['thang'] ; data['phieu']['nam']` |
| Phiếu xuất kho/6/3 | `data['phieu']['so']` |
| Phiếu xuất kho/6/8 | `data['phieu']['no']` |
| Phiếu xuất kho/7/8 | `data['phieu']['co']` |
| Phiếu xuất kho/9/1 | `data['phieu']['nguoi_nhan']` |
| Phiếu xuất kho/9/6 | `data['phieu']['dia_chi']` |
| Phiếu xuất kho/10/1 | `data['phieu']['ly_do']` |
| Phiếu xuất kho/11/1 | `data['phieu']['kho'] ; data['phieu']['dia_diem']` |
| Phiếu xuất kho/17/1 | `index + 1` |
| Phiếu xuất kho/17/2 | `line.product_id.name or ''` |
| Phiếu xuất kho/17/3 | `line.product_id.default_code or ''` |
| Phiếu xuất kho/17/4 | `line.product_uom.name or ''` |
| Phiếu xuất kho/17/5 | `data['_tools_']['demand_qty'](line)` |
| Phiếu xuất kho/17/6 | `line.quantity` |
| Phiếu xuất kho/17/7 | `data['_tools_']['unit_cost'](line)` |
| Phiếu xuất kho/17/8 | `data['_tools_']['line_value'](line)` |
| Phiếu xuất kho/22/8 | `data['phieu']['tong_cong']` |
| Phiếu xuất kho/23/1 | `data['phieu']['bang_chu']` |

## Nhãn tĩnh

Mẫu số 02 - VT, (Ban hành theo Thông tư số 200/2014/TT-BTC, Bộ phận: ..........................., Ngày 22/12/2014 của Bộ Tài chính), PHIẾU XUẤT KHO, STT, TÊN VẬT TƯ, MÃ VT, ĐVT, SỐ LƯỢNG, GIÁ, TIỀN, YÊU CẦU, THỰC XUẤT, A, B, C, D, 1, 2, 3, 4, py3o:///for, py3o:///for, TỔNG CỘNG, Số chứng từ gốc kèm theo: ..................................................................................................................................................................................................................................................…, Ngày ..... tháng ..... năm ........, Người lập phiếu, Người nhận hàng, Thủ kho, Kế toán trưởng, Giám đốc, (Ký, họ tên), (Ký, họ tên), (Ký, họ tên), (Ký, họ tên), (Ký, họ tên)

## Điều kiện (if)

## custom_report()
- cc1_stock_report `pms-scm-frm/cc1_stock_report/models/stock_picking.py:130` (stock.picking) nhánh=không; khớp báo cáo này=False; khóa=['bang_chu', 'co', 'dia_chi', 'dia_diem', 'kho', 'ly_do', 'nam', 'ngay', 'nguoi_nhan', 'no', 'pad', 'phieu', 'so', 'thang', 'tong_cong']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['phieu']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
