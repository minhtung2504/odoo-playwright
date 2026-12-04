---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_khac_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập biên bản giao nhận vật tư khác giữa các bên liên quan. Nhân viên kho và bộ phận sản xuất sử dụng báo cáo này để xác nhận việc bàn giao hàng hóa thực tế. Dữ liệu được lấy từ các chứng từ vận chuyển và các dòng phát sinh hàng hóa liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_bien_ban_giao_nhan_khac_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ loại Phiếu xuất kho.
*   Dòng dữ liệu được sinh ra từ danh sách đối tác thuộc dự án hợp đồng của đơn hàng [?].
*   Dòng dữ liệu được sinh ra từ danh sách các dòng hàng không kèm gói [?].
*   Dòng con được lọc theo điều kiện thuộc tính đơn vị quy đổi của nhà sản xuất [?] để lấy hệ số quy đổi [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các thông tin định danh và thông tin đại diện của các bên liên quan:
- Tiêu đề: BIÊN BẢN XÁC NHẬN – GIAO NHẬN HÀNG HÓA.
- Thông tin đại diện bên bán: ĐẠI DIỆN BÊN BÁN, Ông/bà, Điện thoại.
- Thông tin đại diện bên mua: ĐẠI DIỆN BÊN MUA, Ông/bà, Chức vụ.
- Thông tin đại diện bên nhận: ĐẠI DIỆN BÊN NHẬN, Ông/bà, Điện thoại/CCCD, Số xe.
- Nội dung thống nhất: Cùng nhau thống nhất lập biên bản giao nhận hàng hóa như sau:.

#### Phần thân
Phần thân của báo cáo hiển thị danh sách hàng hóa và các chứng từ kèm theo:
- I- Hàng hóa: Hiển thị danh sách hàng hóa gồm 8 cột (STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối lượng ĐVT 1, Khối lượng ĐVT 2, Ghi Chú).
- II- Chứng từ kèm theo: Hiển thị danh sách chứng từ kèm theo gồm 4 cột (STT, Tên chứng từ, Đã bàn giao, Ghi chú).
- Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Phần cuối của báo cáo bao gồm các nội dung xác nhận và chữ ký:
- Nội dung xác nhận: Việc giao nhận hàng hóa được hoàn tất vào hồi..... ngày tháng năm 2026. Kể từ bây giờ bên giao hàng hóa không còn chịu trách nhiệm giải quyết sự thiếu hụt về chủng loại, số lượng, chất lượng và số loại chứng từ kèm theo (nếu có) của hàng hóa đã giao. Việc quản lý hàng hóa trên thuộc bên nhận.
- Thông tin bản sao: Biên bản được lập thành 06 bản, mỗi bên giữ 02 bản có giá trị như nhau.
- Khu vực ký tên: ĐẠI DIỆN BÁN HÀNG, PHÒNG CHỌN THẦU, BAN ĐIỀU HÀNH, ĐẠI DIỆN BÊN NHẬN.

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
| Chưa xác định [?] | Chưa xác định [?] | 1 | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Phép tính kiểm tra:
Chưa xác định [?] + Chưa xác định [?] = Chưa xác định [?]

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
