---
title: [CC1-KDVT-01-BM06] Thư báo giá vật tư thép (Trading, Excel)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: CC1-KDVT-01-BM06
report_id: cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: claude
---
# [CC1-KDVT-01-BM06] Thư báo giá vật tư thép (Trading, Excel)

## Thẻ tra cứu nhanh
- Mở ở: Bán hàng > Báo giá hoặc Đơn bán, mở một chứng từ, nút In > "[CC1-KDVT-01-BM06] Steel Material Quotation (Trading)".
- Ai mở được: người xem được báo giá đó. Mẫu in không gắn nhóm quyền riêng.
- Lấy số từ: chính báo giá đang mở (dòng sản phẩm, tổng tiền, ghi chú báo giá), ở mọi trạng thái.
- Cách xem: tải file Excel (.xlsx). Bản PDF cùng nội dung là mẫu "(Trading - PDF)".
- Điểm dễ nhầm:
  - Cột "Khối lượng tạm tính (Kg)" in số lượng theo đơn vị của dòng, không quy đổi sang kg ([mục 7](#7-các-cột)).
  - Ngày trên thư có thể lệch một ngày so với ngày đặt hàng trên màn hình ([mục 13](#13-đánh-giá-hiện-trạng)).

## 1. Báo cáo dùng để làm gì
Mẫu in "Thư báo giá & xác nhận đơn hàng" cho mảng kinh doanh thép (trading). Nhân viên kinh doanh in từ một báo giá để gửi khách: mỗi dòng sản phẩm thể hiện số cây hoặc cuộn, chiều dài, barem (kg/cây), khối lượng tạm tính, đơn giá theo kg và thành tiền. Cuối thư có tổng tiền trước thuế, thuế VAT, tổng sau thuế, các điều khoản ghi chú của báo giá và ô xác nhận của hai bên. Mã biểu mẫu nội bộ là CC1-KDVT-01-BM06.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên form hoặc danh sách Báo giá / Đơn bán | Người đọc được báo giá. Mẫu in không giới hạn nhóm riêng |

Mẫu không có menu riêng. Chọn nhiều báo giá ở danh sách rồi bấm In thì hệ thống tải về một file nén, mỗi báo giá một file Excel. [Code]

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
|---|---|---|---|
| Excel | In > "[CC1-KDVT-01-BM06] Steel Material Quotation (Trading)" | Không kiểm tra trạng thái hay dữ liệu | File .xlsx, tên file "CC1-KDVT-01-BM06_QUOTATION_FOR_STEEL_MATERIALS (TRADING) - <số báo giá>" |
| PDF | In > "[CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)" | Không kiểm tra | Cùng một file mẫu, cùng cột và cùng số liệu; chỉ khác định dạng file |
| Mẫu có thêm vật tư khác | In > "[CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)" | Không kiểm tra | Là mẫu khác, có tài liệu riêng |

[Code]

## 4. Bộ lọc và ảnh hưởng
Không có. Mẫu in theo báo giá đang chọn và lấy toàn bộ dòng của báo giá đó.

## 5. Dữ liệu nào được đưa vào
- Phần đầu: công ty của báo giá (tên viết hoa, địa chỉ, mã số thuế), ngày đặt hàng, khách hàng, dự án và gói thầu của báo giá.
- Bảng hàng: mọi dòng của báo giá, gồm cả dòng tiêu đề nhóm (section) và dòng ghi chú (note). Không lọc theo trạng thái dòng hay loại sản phẩm.
- Dòng tổng: tổng tiền trước thuế, tiền thuế và tổng sau thuế lấy đúng số đã tính trên báo giá.
- Khối ghi chú: các ghi chú ở tab ghi chú báo giá, chỉ in ghi chú có nội dung. Ghi chú để trống nội dung bị bỏ qua.
- Báo giá ở trạng thái nào cũng in được, kể cả đã hủy. [Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
1. Đầu thư: logo, tên công ty, địa chỉ, mã số thuế; tiêu đề "THƯ BÁO GIÁ & XÁC NHẬN ĐƠN HÀNG"; ngày; "Kính gửi" khách hàng; dự án và gói thầu; hai câu chào có tên công ty.
2. Bảng hàng: mỗi dòng báo giá là một hàng. Thứ tự theo thứ tự dòng trên báo giá (số thứ tự kéo thả), sau đó theo mã WBS, sau cùng theo thứ tự tạo. Mẫu không có cột số thứ tự.
3. Ba dòng tổng: "Tổng Cộng (Chưa VAT)", "Thuế VAT", "Tổng Cộng (Bao gồm VAT)".
4. Khối ghi chú: mỗi ghi chú một hàng "Loại ghi chú | Nội dung", theo thứ tự sắp xếp của ghi chú.
5. Chân thư: "XÁC NHẬN CỦA BÊN MUA" và "XÁC NHẬN CỦA BÊN BÁN".

[Code]

## 7. Các cột
Nhãn cột lấy từ file mẫu, chỉ có tiếng Việt nên cột "Nhãn tiếng Anh" ghi "-".

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên sản phẩm - diễn giải (phần tên) | - | `product_template_id.name` | Tên mẫu sản phẩm | Lấy nguyên tên; dòng không có sản phẩm thì để trống | Tên sản phẩm của dòng (`sale.order.line.product_template_id.name`) | [Code] |
| Tên sản phẩm - diễn giải (phần diễn giải) | - | `name` | Mô tả dòng | Lấy nguyên mô tả. Với dòng tiêu đề nhóm và dòng ghi chú, đây là nội dung tiêu đề hoặc ghi chú | Mô tả dòng báo giá (`sale.order.line.name`) | [Code] |
| Số cây/cuộn | - | `secondary_qty` | Số lượng theo đơn vị thứ hai (cây, cuộn) | Chỉ in khi sản phẩm bật "Dùng đơn vị thứ hai"; không bật thì để trống. Số này tự quy đổi từ số lượng: cùng nhóm đơn vị thì đổi theo đơn vị; khác nhóm thì lấy số lượng theo đơn vị gốc nhân "Tỷ lệ" của sản phẩm | Số lượng đơn vị thứ hai (`sale.order.line.secondary_qty`) | [Code] |
| Chiều dài (m) | - | `product_template_id.length` | Chiều dài khai báo trên sản phẩm | In khi lớn hơn 0, còn lại để trống. Mẫu ghi đơn vị mét, hệ thống không kiểm đơn vị | Chiều dài của sản phẩm (`product.template.length`) | [Code] |
| Barem(Kg/cây) | - | (tính trong mẫu) | Khối lượng một cây | Số lượng chia Số cây/cuộn, khi sản phẩm dùng đơn vị thứ hai và Số cây/cuộn lớn hơn 0; còn lại in "-" | Tính từ `product_uom_qty` và `secondary_qty` | [Code] |
| Khối lượng tạm tính (Kg) | - | `product_uom_qty` | Số lượng đặt | In số lượng theo đơn vị tính của dòng; bằng 0 thì để trống. Không quy đổi sang kg: dòng tính theo tấn hay cái vẫn in nguyên số | Số lượng dòng báo giá (`sale.order.line.product_uom_qty`) | [Code] |
| Đơn giá (đ/kg) | - | `price_unit` | Đơn giá trên dòng | In nguyên đơn giá; bằng 0 thì in "-" | Đơn giá (`sale.order.line.price_unit`) | [Code] |
| Thành tiền | - | `price_subtotal` | Tiền hàng trước thuế của dòng | Số lượng × đơn giá sau chiết khấu, chưa gồm thuế; bằng 0 thì để trống | Tổng phụ dòng (`sale.order.line.price_subtotal`) | [Code] |
| Ghi chú | - | `note` | Ghi chú của dòng | In nguyên nội dung. Trên danh sách dòng của báo giá, cột "Note" đang ẩn mặc định nên người dùng dễ quên nhập | Ghi chú dòng (`sale.order.line.note`, trường ghi chú của mã WBS) | [Code] |

Khối ghi chú cuối thư:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột trái, không nhãn) | - | `note_type_id.name` | Loại điều khoản (ví dụ Thanh toán, Giao hàng) | Lấy tên loại ghi chú | Loại ghi chú báo giá (`sale.order.note.note_type_id`) | [Code] |
| (cột phải, không nhãn) | - | `content` | Nội dung điều khoản | Chỉ in ghi chú có nội dung | Nội dung chi tiết (`sale.order.note.content`) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
- Tổng Cộng (Chưa VAT), cột Số cây/cuộn: tổng Số cây/cuộn của các dòng có sản phẩm dùng đơn vị thứ hai.
- Tổng Cộng (Chưa VAT), cột Khối lượng: tổng số lượng của mọi dòng, cộng thẳng dù khác đơn vị tính.
- Tổng Cộng (Chưa VAT), cột Thành tiền: tổng tiền trước thuế của báo giá.
- Thuế VAT: tổng tiền thuế của báo giá.
- Tổng Cộng (Bao gồm VAT): tổng tiền của báo giá = Tổng chưa VAT + Thuế VAT.
- Các số tổng tiền lấy đúng số đã tính trên báo giá, nên luôn khớp với màn hình báo giá. Làm tròn theo tiền tệ của báo giá.
- Không có số dư đầu kỳ, cuối kỳ.

[Code]

## 9. Ví dụ
### 9.1 Bộ dữ liệu và kết quả
Số liệu minh họa: báo giá gồm ba dòng, đơn vị tính kg, thuế VAT 10%. Hai loại thép D10 và D16 dùng đơn vị thứ hai là cây, thép cuộn D6 thì không.

| Tên sản phẩm | Số cây/cuộn | Chiều dài (m) | Barem(Kg/cây) | Khối lượng tạm tính (Kg) | Đơn giá (đ/kg) | Thành tiền |
|---|---|---|---|---|---|---|
| Thép D10 | 100 | 11,7 | 7,21 | 721 | 15.000 | 10.815.000 |
| Thép D16 | 100 | 11,7 | 18,48 | 1.848 | 14.800 | 27.350.400 |
| Thép cuộn D6 | (trống) | (trống) | - | 500 | 15.200 | 7.600.000 |
| Tổng Cộng (Chưa VAT) | 200 | | | 3.069 | | 45.765.400 |
| Thuế VAT | | | | | | 4.576.540 |
| Tổng Cộng (Bao gồm VAT) | | | | | | 50.341.940 |

Kiểm tra: 721 ÷ 100 = 7,21; 721 × 15.000 = 10.815.000; 10.815.000 + 27.350.400 + 7.600.000 = 45.765.400; 45.765.400 + 4.576.540 = 50.341.940.

### 9.2 Đổi dữ liệu trên cùng ví dụ
| Thay đổi | Kết quả trên thư |
|---|---|
| Dòng D16 đổi đơn vị tính sang tấn, số lượng 1,848 | Khối lượng in 1,848 (không phải 1.848 kg); tổng khối lượng thành 721 + 1,848 + 500 = 1.222,848. Barem thành 0,01848 |
| Thêm một dòng tiêu đề nhóm "Thép xây dựng" | Có thêm một hàng chỉ có chữ "Thép xây dựng", cột Barem và Đơn giá in "-" |
| Sản phẩm D10 tắt "Dùng đơn vị thứ hai" | Số cây/cuộn để trống, Barem in "-", tổng Số cây/cuộn còn 100 |

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc | Nhóm quyền |
|---|---|
| In mẫu từ báo giá | Ai đọc được báo giá thì in được. Dữ liệu đọc theo quyền của người in |

## 12. Hỏi đáp
#### Số "Khối lượng tạm tính (Kg)" lấy từ đâu?
Là số lượng trên dòng báo giá, theo đơn vị tính của dòng. Hệ thống không đổi sang kg, nên dòng tính theo tấn sẽ in số tấn dưới tiêu đề "Kg".

#### Barem được tính thế nào?
Barem = Số lượng ÷ Số cây/cuộn. Barem chỉ có khi sản phẩm dùng đơn vị thứ hai và số cây lớn hơn 0; các trường hợp còn lại in "-".

#### Vì sao cột Số cây/cuộn trống?
Sản phẩm chưa bật "Dùng đơn vị thứ hai" trên thẻ sản phẩm.

#### Số cây được nhập tay hay tự tính?
Số cây tự tính từ số lượng và đơn vị thứ hai (hoặc "Tỷ lệ") của sản phẩm. Người dùng vẫn sửa được trên dòng; số đã sửa là số được in.

#### Chiều dài lấy từ đâu?
Từ trường Chiều dài trên sản phẩm. Sản phẩm chưa khai chiều dài thì cột này để trống.

#### Vì sao tổng tiền trên thư khớp màn hình nhưng tổng khối lượng thì không khớp số kg thực?
Tổng tiền lấy thẳng số tổng của báo giá. Tổng khối lượng thì cộng số lượng của mọi dòng, kể cả dòng khác đơn vị tính.

#### Cột Ghi chú lấy từ đâu, sao thường trống?
Từ trường Note của dòng báo giá. Cột này đang ẩn mặc định trên danh sách dòng; bật lại bằng nút chọn cột ở cuối tiêu đề bảng để nhập.

#### Khối ghi chú cuối thư lấy từ đâu?
Từ tab ghi chú của báo giá. Mỗi ghi chú in loại và nội dung; ghi chú trống nội dung không in.

#### Ngày trên thư là ngày gì?
Ngày đặt hàng của báo giá, định dạng ngày/tháng/năm. Xem phát hiện HT-BH-009 về lệch ngày.

#### In nhiều báo giá một lần được không?
Được. Hệ thống trả một file nén, mỗi báo giá một file.

#### Bản Excel và bản PDF khác gì nhau?
Hai bản dùng chung một file mẫu, chỉ khác định dạng file tải về.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-BH-009 | Ngày trên thư lấy ngày đặt hàng theo giờ chuẩn quốc tế, không đổi sang giờ Việt Nam | Báo giá lập từ 0 giờ đến trước 7 giờ sáng in ra ngày hôm trước | Trung bình | [Code] |
| HT-BH-010 | Cột "Khối lượng tạm tính (Kg)" và dòng tổng khối lượng không quy đổi đơn vị | Dòng tính theo tấn hoặc cái làm sai số kg gửi khách | Trung bình | [Code] |
| HT-BH-011 | Bảng hàng in cả dòng tiêu đề nhóm và dòng ghi chú như một dòng hàng | Có hàng chỉ có chữ, cột Barem và Đơn giá in "-" | Thấp | [Code] |
| HT-BH-012 | Không có cột số thứ tự, dù hệ thống đã chuẩn bị số thứ tự cho mẫu | Khó đối chiếu dòng khi trao đổi với khách | Thấp | [Code] |

## 14. Xem thêm
- [Bản PDF của mẫu này](cc1_kdvt_01_bm06_steel_material_quotation_trading_pdf.md)
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
