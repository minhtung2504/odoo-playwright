---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_thep_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để lập biên bản giao nhận vật tư thép giữa các bên liên quan. Nhân viên kho và sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế dựa trên dữ liệu từ phiếu xuất kho.

### Bảng cột

| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `index+1` | Số thứ tự dòng | Số thứ tự tăng dần trong danh sách hàng hóa | `index` |
| Quy cách sản phẩm | Quy cách sản phẩm | `description_picking` | Mô tả quy cách của sản phẩm | Lấy từ mô tả trên phiếu xuất | Mô tả phiếu xuất (`description_picking`) |
| Chiều dài | Chiều dài | `width` | Chiều dài của sản phẩm | Lấy từ thông tin sản phẩm | Chiều dài sản phẩm (`width`) |
| Chủng loại | Chủng loại | `manufacturere_id.name` | Tên chủng loại sản phẩm | Lấy từ tên nhà sản xuất/chủng loại | Tên chủng loại (`manufacturere_id.name`) |
| Barem | Barem | `factor_secondary2uom` | Hệ số quy đổi Barem | Lấy hệ số quy đổi từ danh sách quy đổi đơn vị sản xuất của sản phẩm | Hệ số quy đổi (`factor_secondary2uom`) |
| Khối Lượng(kg) | Khối Lượng(kg) | `quantity` | Khối lượng hàng hóa | Lấy khối lượng thực tế trên phiếu xuất | Khối lượng (`quantity`) |
| Số lượng(cây) | Số lượng(cây) | `secondary_qty` | Số lượng tính theo đơn vị phụ | Lấy số lượng đơn vị phụ nếu có cấu hình sử dụng đơn vị phụ | Số lượng đơn vị phụ (`secondary_qty`) |
| ? | ? | `line.name` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.function` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Tổng Cộng | Tổng Cộng | `sum(quantity)` | Tổng khối lượng | Tổng cộng khối lượng của các dòng hàng | Tổng khối lượng (`quantity`) |
| Tổng Cộng | Tổng Cộng | `sum(secondary_qty)` | Tổng số lượng cây | Tổng cộng số lượng cây của các dòng hàng | Tổng số lượng cây (`secondary_qty`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: xlsx (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ chứng từ Nhập kho/Xuất kho.
*   Hệ thống lọc các dòng dữ liệu dựa trên các trường thông tin của đơn hàng và dự án liên quan đến hợp đồng.
*   Dữ liệu bao gồm thông tin về sản phẩm, quy cách, chủng loại và các chỉ số đo lường như chiều dài, khối lượng, số lượng cây.
*   Các dòng dữ liệu không thuộc về các đơn hàng hoặc dự án liên quan đến việc giao nhận vật tư thép sẽ bị loại bỏ.
*   Dữ liệu được tổng hợp từ các dòng sản phẩm có trong danh sách hàng hóa không kèm gói [?].
*   Các thông tin bổ trợ bao gồm thông tin đối tác, người sử dụng, chức vụ và thông tin liên hệ được lấy từ các chứng từ liên quan.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu với các thông tin chung bao gồm tên đơn vị, đại diện bên bán, đại diện bên mua và các thông tin liên lạc liên quan.

Báo cáo được chia thành các khối chính sau:
*   I- Hàng hóa: Hiển thị danh sách chi tiết sản phẩm bao gồm STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối Lượng(kg) và Số lượng(cây).
*   II- Chứng từ kèm theo: Hiển thị danh sách các loại giấy tờ đi kèm như Giấy chứng nhận chất lượng, Giấy chứng nhận xuất xưởng, Biên bản giao nhận và Phiếu cân.

Thứ tự sắp xếp của các dòng dữ liệu trong phần Hàng hóa dựa trên danh sách đối tác thuộc dự án hợp đồng của đơn hàng. Các dòng dữ liệu trong phần Chứng từ kèm theo được sắp xếp theo thứ tự cố định từ 1 đến 4.

Dòng tổng cộng nằm ở cuối phần I- Hàng hóa, hiển thị tổng khối lượng và tổng số lượng cây.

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
| STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối Lượng(kg) | Số lượng(cây) | (cột 2) | (cột 8) |
|---|---|---|---|---|---|---|---|---|
| 1 | Thép tròn 10mm | 6000 | Hòa Phát | 1.5 | 100 | 20 | Nguyễn Văn A - 0901234567 | Nhập kho |
| 2 | Thép vuông 20mm | 6000 | Việt Nhật | 2.0 | 200 | 40 | Trần Văn B - 0988888888 | Xuất kho |
| 3 | Thép tấm 5mm | 1200 | Hòa Phát | 1.2 | 50 | 10 | Lê Văn C - 0911223344 | Kiểm kê |

Kiểm tra phép tính:
Số lượng(cây) (20) = Khối Lượng(kg) (100) / Barem (5.0) [?]

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa. Công thức tính toán cho cột Barem và Số lượng(cây) chưa được xác định [?].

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
