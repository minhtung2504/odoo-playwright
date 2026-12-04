---
title: [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_bien_ban_giao_nhan_thep_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập biên bản giao nhận vật tư thép giữa các bên liên quan. Nhân viên kho và sản xuất sử dụng báo cáo này để ghi nhận việc bàn giao hàng hóa thực tế từ các phiếu xuất kho. Dữ liệu được lấy từ các dòng sản phẩm trong phiếu xuất kho.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_bien_ban_giao_nhan_thep_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
* In từ chứng từ loại Phiếu xuất kho.
* Vòng lặp `line in data['_object_'].sale_id.contract_project_id.partner_ids` sinh ra các dòng dữ liệu từ danh sách đối tác liên quan đến dự án hợp đồng của đơn bán hàng.
* Vòng lặp `index, line in enumerate(data['_object_'].move_ids_without_package)` sinh ra các dòng dữ liệu từ danh sách các dòng chuyển động không kèm gói hàng.
* Dòng con trong vòng lặp `index, line in enumerate(data['_object_'].move_ids_without_package)` được lọc theo điều kiện `line.product_id.product_manufacturer_uom_conversion_ids.filtered(lambda x: x.product_manufacturer_id == line.manufacturere_id)` để lấy giá trị hệ số quy đổi.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm các thông tin: BIÊN BẢN XÁC NHẬN – GIAO NHẬN HÀNG HÓA, ĐẠI DIỆN BÊN BÁN:, Ông/bà :, Điện thoại, ĐẠI DIỆN BÊN MUA :, Ông/bà :, Chức vụ:, ĐẠI DIỆN BÊN NHẬN:, Ông/bà :, Điện thoại/CCCD:, Số xe, Cùng nhau thống nhất lập biên bản giao nhận hàng hóa như sau:.

Các hàng tiêu đề cột bao gồm:
- I- Hàng hóa: gồm các cột: STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối Lượng(kg), Số lượng(cây), Ghi Chú.
- II- Chứng từ kèm theo gồm các cột: STT, Tên chứng từ, Đã bàn giao, Ghi chú.

Các nội dung tĩnh khác bao gồm:
- 1, Giấy chứng nhận chất lượng sản phẩm và chứng chỉ xuất xưởng
- 2, Giấy chứng nhận xuất xưởng
- 3, Biên bản giao nhận
- 4, Phiếu cân
- Việc giao nhận hàng hóa được hoàn tất vào hồi..... ngày tháng năm 2026. Kể từ bây giờ bên giao hàng hóa không còn chịu trách nhiệm giải quyết sự thiếu hụt về chủng loại, số lượng, chất lượng và số loại chứng từ kèm theo (nếu có) của hàng hóa đã giao.Việc quản lý hàng hóa trên thuộc bên nhận hàng.
- Biên bản được lập thành 06 bản, mỗi bên giữ 02 bản có giá trị như nhau.
- ĐẠI DIỆN BÁN HÀNG, PHÒNG CHỌN THẦU, BAN ĐIỀU HÀNH, ĐẠI DIỆN BÊN NHẬN

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Báo cáo gồm 2 nhóm dòng chính:

1. Nhóm thông tin đối tác và dự án: Hiển thị thông tin về dự án, đơn hàng, người dùng và thông tin liên hệ.
2. Nhóm chi tiết hàng hóa: Hiển thị các cột: STT, Quy cách sản phẩm, Chiều dài, Chủng loại, Barem, Khối Lượng(kg), Số lượng(cây).

Báo cáo hiển thị 8 cột trong phần hàng hóa:
- Cột 1: STT
- Cột 2: Quy cách sản phẩm
- Cột 4: Chiều dài
- Cột 5: Chủng loại
- Cột 6: Barem
- Cột 7: Khối Lượng(kg)
- Cột 8: Số lượng(cây)
- Cột 9: Ghi Chú

#### Phần cuối
Báo cáo bao gồm các dòng tổng sau:
- Tổng Cộng cho cột Khối Lượng(kg)
- Tổng Cộng cho cột Số lượng(cây)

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
Mức tin cậy: [?]

### Ví dụ
Ví dụ số liệu minh họa cho báo cáo [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF.

| (cột 2) | (cột 8) | STT | Quy cách sản phẩm | Chiều dài | Chủng loại | Barem | Khối Lượng(kg) | Số lượng(cây) |
|---|---|---|---|---|---|---|---|---|
| 01 - 0987654321 | Nhập kho | 1 | Thép cuộn | 10 | Loại A | 100 | 500 | 10 |
| 02 - 0987654321 | Xuất kho | 2 | Thép cây | 12 | Loại B | 200 | 600 | 12 |

Kiểm tra phép tính:
10 + 12 = 22 (Số liệu minh họa)

> **Lưu ý:** Các thông tin về ý nghĩa, cách tính và nguồn của các cột hiện chưa xác định [?].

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
