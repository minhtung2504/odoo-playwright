---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_khac_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập biên bản giao nhận vật tư khác giữa các bên liên quan. Nhân viên kho và sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế. Dữ liệu được lấy từ các chứng từ xuất kho và thông tin đối tác liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: pdf (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các phiếu xuất kho (Stock Picking) có liên quan đến các đơn hàng hoặc các hoạt động giao nhận vật tư.
*   Hệ thống lấy danh sách đối tác từ dự án hợp đồng của đơn hàng liên quan đến phiếu xuất kho.
*   Dữ liệu bao gồm các dòng sản phẩm trong phiếu xuất kho (không bao gồm các dòng thuộc gói hàng - package).
*   Các dòng sản phẩm được lọc dựa trên thuộc tính sử dụng đơn vị đo lường phụ (secondary unit) để hiển thị khối lượng tương ứng.
*   Dữ liệu được lấy từ các trường thông tin của đơn hàng như tên đơn hàng, người bán, người mua và các thông tin liên hệ của đối tác.
*   Các thông tin về sản phẩm bao gồm quy cách, chủng loại, chiều dài và Barem được lấy trực tiếp từ cấu hình sản phẩm và quy chuẩn sản xuất.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF được cấu trúc thành các khối nội dung chính để phục vụ việc xác nhận giao nhận hàng hóa giữa các bên.

#### Các khối nội dung
Báo cáo bao gồm các phần chính sau:
*   Thông tin chung: Hiển thị tên công ty, địa chỉ, điện thoại, fax và các thông tin đại diện của bên bán, bên mua và bên nhận.
*   Nội dung thống nhất: Phần văn bản xác nhận việc lập biên bản giao nhận hàng hóa.
*   I- Hàng hóa: Danh sách chi tiết các sản phẩm được giao nhận bao gồm STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối lượng ĐVT 1, Khối lượng ĐVT 2 và Ghi chú.
*   II- Chứng từ kèm theo: Danh sách các loại giấy tờ đi kèm như Giấy chứng nhận chất lượng, Giấy chứng nhận xuất xưởng, Biên bản giao nhận và Phiếu cân.
*   Kết luận và Cam kết: Nội dung xác nhận việc hoàn tất giao nhận, trách nhiệm của các bên và số lượng bản lưu của biên bản.
*   Chữ ký: Khu vực dành cho đại diện các bên liên quan ký tên.

#### Thứ tự sắp xếp
Các thông tin được sắp xếp theo trình tự từ trên xuống dưới:
1.  Tiêu đề và thông tin đại diện các bên.
2.  Nội dung thống nhất lập biên bản.
3.  Danh mục hàng hóa (Phần I).
4.  Danh mục chứng từ kèm theo (Phần II).
5.  Lời cam kết và thông tin quản lý hàng hóa.
6.  Phần ký tên của các bên.

#### Dòng tổng
Dòng tổng nằm ở cuối phần I- Hàng hóa, hiển thị tổng cộng khối lượng của các đơn vị đo lường.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 2) | - | `(line.name or '') + ' - ' + (line.mobile or '')` | [?] | [?] | [?] | [?] |
| (cột 8) | - | `line.function or ''` | [?] | [?] | [?] | [?] |
| STT | - | `index+1 or ''` | [?] | [?] | [?] | [?] |
| Quy cách sản phẩm | - | `line.description_picking or ''` | [?] | [?] | [?] | [?] |
| Chiều dài | - | `line.product_id.width or ''` | [?] | [?] | [?] | [?] |
| Chủng loại | - | `line.manufacturere_id.name or ''` | [?] | [?] | [?] | [?] |
| Barem | - | `line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacture` | [?] | [?] | [?] | [?] |
| Khối lượng ĐVT 1 | - | `line.quantity or ''` | [?] | [?] | [?] | [?] |
| Khối lượng ĐVT 2 | - | `line.secondary_qty if line.use_secondary_unit else 0` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Ví dụ
Ví dụ số liệu minh họa cho báo cáo [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF.

| STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối lượng ĐVT 1 | Khối lượng ĐVT 2 | (cột 2) | (cột 8) |
|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 100 | Loại 1 | 50 | 10 | 5 | Sản phẩm A - 0123456789 | Giao hàng |
| 2 | Sản phẩm B | 200 | Loại 2 | 60 | 20 | 10 | Sản phẩm B - 0987654321 | Nhập kho |
| 3 | Sản phẩm C | 300 | Loại 3 | 70 | 30 | 15 | Sản phẩm C - 0112233445 | Xuất kho |

Kiểm tra phép tính:
10 + 20 = 30 (Khối lượng ĐVT 1 của Sản phẩm A và Sản phẩm B cộng lại bằng Khối lượng ĐVT 1 của Sản phẩm C)

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa. Các trường (cột 2) và (cột 8) chưa xác định [?] về ý nghĩa, cách tính và nguồn.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
