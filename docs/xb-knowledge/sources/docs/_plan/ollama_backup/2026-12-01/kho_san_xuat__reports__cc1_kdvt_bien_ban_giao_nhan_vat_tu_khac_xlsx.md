---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_khac_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để lập biên bản giao nhận vật tư giữa các bên liên quan trong quá trình vận chuyển và bàn giao hàng hóa. Nhân viên kho và bộ phận sản xuất sử dụng báo cáo này để ghi nhận thực tế hàng hóa được giao, lấy dữ liệu từ các phiếu xuất kho và các chứng từ liên quan đến việc vận chuyển.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: xlsx (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các phiếu xuất kho.
*   Hệ thống lấy các dòng dữ liệu từ danh sách sản phẩm trong phiếu xuất kho (`[?]`).
*   Dữ liệu được lọc dựa trên các thông tin liên quan đến đơn hàng (`[?]`) và các thông tin liên quan đến đối tác (`[?]`).
*   Dữ liệu bao gồm thông tin về quy cách sản phẩm, chủng loại, barem, và khối lượng của các đơn vị đo lường khác nhau.
*   Các dòng dữ liệu không thuộc danh mục sản phẩm trong phiếu xuất hoặc không có thông tin định danh sản phẩm sẽ không được đưa vào báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu với các thông tin chung về đơn vị và đại diện các bên liên quan, bao gồm tên công ty, địa chỉ, điện thoại và thông tin cá nhân của đại diện bên bán, bên mua và bên nhận.

Nội dung báo cáo được chia thành các khối chính sau:
- I- Hàng hóa: Liệt kê chi tiết các sản phẩm được giao nhận với các cột thông tin như STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối lượng ĐVT 1, Khối lượng ĐVT 2 và Ghi chú.
- II- Chứng từ kèm theo: Liệt kê danh mục các loại giấy tờ đi kèm như Giấy chứng nhận chất lượng sản phẩm, Giấy chứng nhận xuất xưởng, Biên bản giao nhận và Phiếu cân.

Các dòng dữ liệu được sắp xếp theo thứ tự xuất hiện trong danh sách chứng từ và hàng hóa. Dòng tổng cộng nằm ở cuối phần I- Hàng hóa để tổng hợp khối lượng của các sản phẩm.

Báo cáo kết thúc bằng phần cam kết của các bên và thông tin về số lượng bản sao của biên bản.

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
| STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối lượng ĐVT 1 | Khối lượng ĐVT 2 | (cột 2) | (cột 8) |
|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 100 | Loại 1 | 10 | 50 | 0 | Sản phẩm A - 0123456789 | Giao hàng |
| 2 | Sản phẩm B | 200 | Loại 2 | 20 | 30 | 15 | Sản phẩm B - 0987654321 | Nhập kho |
| 3 | Sản phẩm C | 300 | Loại 3 | 30 | 10 | 0 | Sản phẩm C - 0112233445 | Xuất kho |

Kiểm tra phép tính:
Khối lượng ĐVT 1 (50) + Khối lượng ĐVT 2 (0) = 50 (Tổng khối lượng).

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa để mô tả cách hiển thị dữ liệu trên báo cáo.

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
