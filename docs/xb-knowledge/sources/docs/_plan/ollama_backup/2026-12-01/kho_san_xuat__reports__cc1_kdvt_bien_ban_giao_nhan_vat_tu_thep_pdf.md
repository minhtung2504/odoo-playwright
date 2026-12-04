---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_thep_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để lập biên bản giao nhận vật tư thép giữa các bên liên quan. Nhân viên kho và sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế. Dữ liệu được lấy từ các chứng từ vận chuyển và các dòng hàng hóa đi kèm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: pdf (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ chứng từ Lệnh xuất kho.
*   Hệ thống lấy các dòng dữ liệu từ danh sách sản phẩm trong đơn hàng liên quan đến dự án hợp đồng (`[?]`).
*   Hệ thống lấy các dòng dữ liệu từ danh sách các sản phẩm không kèm gói (`[?]`).
*   Dữ liệu được lọc dựa trên các trường thuộc đơn hàng, dự án, đối tác và thông tin nhân viên thực hiện đơn hàng.
*   Các dòng dữ liệu không thuộc danh sách sản phẩm của đơn hàng hoặc không thuộc danh sách sản phẩm không kèm gói sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và thông tin đại diện của các bên liên quan, bao gồm tên công ty, địa chỉ, điện thoại và thông tin cá nhân của người đại diện bên bán, bên mua và bên nhận.

Nội dung báo cáo được chia thành các khối chính sau:

I- Hàng hóa:
Nhóm này hiển thị danh sách chi tiết các sản phẩm được giao nhận. Các cột thông tin bao gồm:
*   STT
*   Quy cách sản phẩm
*   Chiều dài
*   Chủng loại
*   Barem
*   Khối Lượng(kg)
*   Số lượng(cây)
*   Ghi Chú

II- Chứng từ kèm theo:
Nhóm này liệt kê các loại giấy tờ đi kèm với hàng hóa bao gồm:
*   STT
*   Tên chứng từ
*   Đã bàn giao
*   Ghi chú

Dòng tổng của phần hàng hóa nằm ở cuối nhóm I- Hàng hóa, hiển thị tổng cộng khối lượng và số lượng cây.

Báo cáo kết thúc bằng phần cam kết của các bên, thông tin về việc hoàn tất giao nhận và các thông tin về số bản lưu của biên bản.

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
| STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối Lượng(kg) | Số lượng(cây) |
|---|---|---|---|---|---|---|
| 1 | Thép tròn 10mm | 6000 | Hòa Phát | 1.5 | 100 | 66.67 |
| 2 | Thép vuông 20mm | 6000 | Việt Nhật | 2.0 | 200 | 100.00 |

Kiểm tra phép tính:
100 (Khối Lượng) / 1.5 (Barem) = 66.67 (Số lượng)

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
