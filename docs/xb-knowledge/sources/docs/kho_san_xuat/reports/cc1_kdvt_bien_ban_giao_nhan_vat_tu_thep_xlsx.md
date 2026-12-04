---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_thep_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập biên bản giao nhận vật tư thép giữa các bên liên quan. Nhân viên kho và sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế từ phiếu xuất kho. Dữ liệu được lấy từ các chứng từ xuất kho và thông tin đối tác liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_bien_ban_giao_nhan_thep_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được trích xuất từ chứng từ xuất kho.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách đối tác thuộc dự án hợp đồng của đơn hàng.
*   Các dòng con được lọc dựa trên danh sách các dòng chuyển kho không kèm gói hàng của chứng từ.
*   Các dòng con được lọc dựa trên danh sách các dòng chuyển kho không kèm gói gói hàng của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề BIÊN BẢN XÁC NHẬN – GIAO NHẬN HÀNG HÓA, các thông tin đại diện bên bán (Ông/bà, Điện thoại), đại diện bên mua (Ông/bà, Chức vụ), đại diện bên nhận (Ông/bà, Điện thoại/CCCD), Số xe và nội dung thống nhất lập biên bản.

Phần thân của báo cáo hiển thị các nhóm thông tin sau:
- I- Hàng hóa: Gồm các cột STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối Lượng(kg), Số lượng(cây) và Ghi Chú.
- II- Chứng từ kèm theo: Gồm các cột STT, Tên chứng từ, Đã bàn giao và Ghi chú.

Phần cuối của báo cáo bao gồm nội dung xác nhận việc giao nhận hàng hóa hoàn tất vào ngày tháng năm 2026, các điều khoản miễn trừ trách nhiệm của bên giao hàng, quy định về số lượng bản sao của biên bản và các thông tin đại diện các bên liên quan (ĐẠI DIỆN BÁN HÀNG, PHÒNG CHỌN THẦU, BAN ĐIỀU HÀNH, ĐẠI DIỆN BÊN NHẬN).

#### Thứ tự sắp xếp
Các dòng dữ liệu trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

#### Số cột và nhóm tiêu đề gộp
Báo cáo hiển thị 8 cột trong phần hàng hóa và 4 cột trong phần chứng từ kèm theo. Các cột được nhóm theo tiêu đề I- Hàng hóa và II- Chứng từ kèm theo.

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
| Khối Lượng(kg) | - | `line.quantity or ''` | [?] | [?] | [?] | [?] |
| Số lượng(cây) | - | `line.secondary_qty if line.use_secondary_unit else 0` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| (cột 2) | (cột 8) | STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối Lượng(kg) | Số lượng(cây) |
|---|---|---|---|---|---|---|---|---|
| Chưa xác định [?] | Chưa xác định [?] | 1 | Thép tròn | 10 | Loại A | Chưa xác định [?] | 100 | 50 |
| Chưa xác định [?] | Chưa xác định [?] | 2 | Thép vuông | 12 | Loại B | Chưa xác định [?] | 200 | 100 |
| Chưa xác định [?] | Chưa xác định [?] | 3 | Thép tấm | 15 | Loại C | Chưa xác định [?] | 300 | 150 |

Kiểm tra phép tính:
100 + 200 = 300 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Hệ thống in báo cáo theo chứng từ đang chọn.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
