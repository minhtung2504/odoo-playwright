---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_khac_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập biên bản giao nhận vật tư khác giữa các bên liên quan. Nhân viên kho và bộ phận sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế. Dữ liệu được lấy từ các chứng từ xuất kho và thông tin đối tác liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_bien_ban_giao_nhan_khac_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được trích xuất từ chứng từ Kho.
*   Dòng dữ liệu được sinh ra từ vòng lặp qua danh sách đối tác thuộc dự án hợp đồng của đơn bán hàng.
*   Dòng dữ liệu được sinh ra từ vòng lặp qua danh sách các dòng chuyển kho không kèm gói hàng.
*   Các dòng con trong phần II- Chứng từ kèm theo được lọc dựa trên các điều kiện xác định trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Bao gồm tiêu đề báo cáo và các hàng tiêu đề cột. Các ô gộp được thiết lập để hiển thị thông tin chung cho các nhóm dữ liệu phía dưới.

Phần thân
Phần này hiển thị dữ liệu chi tiết dựa trên các vòng lặp:
- Danh sách đối tác liên quan đến dự án hợp đồng của đơn hàng.
- Danh sách các dòng hàng hóa không kèm gói sản phẩm.

Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

Phần cuối
Bao gồm các dòng tổng cộng cho các cột khối lượng và các nội dung cam kết, xác nhận của các bên liên quan.

> **Lưu ý:** Các cột tại vị trí 2 và 8 trong vòng lặp đối tác liên quan đến dự án hợp đồng chưa xác định [?].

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
| (cột 2) | (cột 8) | STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối lượng ĐVT 1 | Khối lượng ĐVT 2 |
|---|---|---|---|---|---|---|---|---|
| Chưa xác định [?] | Chưa xác định [?] | 1 | Sản phẩm A | 10 | Loại A | Chưa xác định [?] | 100 | 0 |
| Chưa xác định [?] | Chưa xác định [?] | 2 | Sản phẩm B | 20 | Loại B | Chưa xác định [?] | 200 | 0 |
| Chưa xác định [?] | Chưa xác định [?] | 3 | Sản phẩm C | 30 | Loại C | Chưa xác định [?] | 300 | 0 |

Kiểm tra phép tính:
100 + 0 = 100 (Khối lượng ĐVT 1 + Khối lượng ĐVT 2 = Tổng khối lượng)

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
