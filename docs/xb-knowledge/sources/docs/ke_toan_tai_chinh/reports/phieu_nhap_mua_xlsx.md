---
title: Phiếu Nhập Mua (XLSX)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_phieu_nhap_mua_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Nhập Mua (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Nhập Mua (XLSX) được sử dụng để trích xuất dữ liệu nhập hàng từ hệ thống ra định dạng Excel. Nhân viên kế toán và quản lý kho sử dụng báo cáo này để đối soát hàng hóa thực tế với dữ liệu trên hệ thống. Dữ liệu được lấy từ các chứng từ bút toán kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu mau_phieu_nhap_mua_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ chứng từ Bút toán. Hệ thống thực hiện vòng lặp qua các dòng của bút toán để tạo ra các dòng dữ liệu trong file Excel. Các dòng dữ liệu được hiển thị dựa trên danh sách dòng của bút toán.

### Bảng cột theo vòng lặp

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

### Mọi ô có biểu thức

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

### Nhãn tĩnh

PHIẾU NHẬP MUA, Họ tên người giao hàng, Đơn vị, Địa chỉ, Số hóa đơn, Ngày:, Tài khoản có, Diễn giải, KHO, Mã vật tư, VẬT TƯ, ĐVT, TK, SL, GIÁ, TIỀN, TỔNG CỘNG TIỀN HÀNG, CHI PHÍ, TỔNG CỘNG TIỀN THUẾ, TỔNG CỘNG, Ngày ..... tháng ..... năm ......, KẾ TOÁN TRƯỞNG, NGƯỜI LẬP BIỂU, (Ký, họ tên), (Ký, họ tên, đóng dấu)

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo hiển thị tiêu đề PHIẾU NHẬP MUA, thông tin đơn vị, địa chỉ, số hóa đơn và ngày lập. Các thông tin bổ sung bao gồm Họ tên người giao hàng, Tài khoản có, Diễn giải và các thông tin ký tên như KẾ TOÁN TRƯỞNG, NGƯỜI LẬP BIỂU.

Phần thân báo cáo hiển thị 8 cột dữ liệu từ các dòng sản phẩm trong chứng từ. Các cột bao gồm: KHO, Mã vật tư, VẬT TƯ, ĐVT, TK, SL, GIÁ và TIỀN.

Phần cuối báo cáo hiển thị các dòng tổng bao gồm: TỔNG CỘNG TIỀN HÀNG, CHI PHÍ, TỔNG CỘNG TIỀN THUẾ và TỔNG CỘNG. Số tiền tổng được chuyển đổi thành chữ tại dòng cuối cùng.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| KHO | - | `(line.purchase_order_id.picking_type_id.default_location_dest_id.complete_name) or ''` | [?] | [?] | [?] | [?] |
| Mã vật tư | - | `line.product_id.default_code or ''` | [?] | [?] | [?] | [?] |
| VẬT TƯ | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| ĐVT | - | `line.product_uom_id.name or ''` | [?] | [?] | [?] | [?] |
| TK | - | `line.account_id.code or ''` | Số tài khoản kế toán | Lấy từ trường Mã tài khoản trên đối tượng tài khoản kế toán của dòng sản phẩm. | Số tài khoản kế toán (line.account_id.code) | [Code] |
| SL | - | `line.quantity or ''` | [?] | [?] | [?] | [?] |
| GIÁ | - | `line.price_unit or ''` | [?] | [?] | [?] | [?] |
| TIỀN | - | `line.price_subtotal or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mục đích
Báo cáo này dùng để xuất dữ liệu nhập mua từ các đơn mua hàng ra định dạng Excel.

Cách sử dụng
Người dùng có thể xem báo cáo trực tiếp trên màn hình hoặc xuất ra file Excel.

Bảng cột


Ví dụ
Ví dụ số liệu minh họa cho báo cáo.

| KHO | Mã vật tư | VẬT TƯ | ĐVT | TK | SL | GIÁ | TIỀN |
|---|---|---|---|---|---|---|---|
| Kho A | VT001 | Vật tư A | Cái | 111 | 10 | 100 | 1000 |
| Kho A | VT002 | Vật tư B | Cái | 111 | 5 | 200 | 1000 |
| Kho B | VT003 | Vật tư C | Cái | 111 | 2 | 500 | 1000 |

Phép tính kiểm tra: 10 * 100 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột TK lấy từ đâu?
Lấy từ trường Mã tài khoản trên đối tượng tài khoản kế toán của dòng sản phẩm. Nguồn: Số tài khoản kế toán. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
