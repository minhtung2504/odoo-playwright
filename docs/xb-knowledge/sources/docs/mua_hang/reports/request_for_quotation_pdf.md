---
title: Request for Quotation (.pdf)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_request_for_quotation_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Request for Quotation (.pdf)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đề nghị báo giá (.pdf) được sử dụng để yêu cầu nhà cung cấp gửi báo giá cho các sản phẩm, hàng hóa hoặc vật tư cụ thể. Bộ phận Mua hàng sử dụng báo cáo này để lấy dữ liệu từ các dòng sản phẩm và ghi chú trong Đơn mua hàng. Báo cáo tuân thủ mẫu biểu quy định của hệ thống.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | - | `i + 1` | Số thứ tự | Số thứ tự của dòng sản phẩm | Số thứ tự (`i`) |
| Chủng loại hàng hóa | - | `line.product_id.name` | Tên sản phẩm | Lấy từ tên sản phẩm | Tên sản phẩm (`product_id.name`) |
| ĐVT | - | `line.product_uom.name` | Đơn vị tính | Lấy từ đơn vị tính của sản phẩm | Đơn vị tính (`product_uom.name`) |
| Barem | - | `line.product_uom_qty / line.secondary_qty` | Đơn giá quy chuẩn | Lấy giá trị từ trường đơn vị phụ nếu có cấu hình sử dụng | Giá trị quy chuẩn (`product_uom_qty / secondary_qty`) |
| Khối lượng | - | `line.product_qty` | Số lượng yêu cầu | Lấy từ số lượng sản phẩm | Số lượng (`product_qty`) |
| Đơn giá | - | `line.price_unit` | Đơn giá dự kiến | Lấy từ đơn giá trên dòng sản phẩm | Đơn giá (`price_unit`) |
| Thành tiền | - | `line.price_subtotal` | Thành tiền | Lấy từ tổng tiền của dòng sản phẩm | Thành tiền (`price_subtotal`) |
| STT (không hiện) | - | `tax_group['tax_group_name']` | Tên nhóm thuế | Lấy từ tên nhóm thuế | Tên nhóm thuế (`tax_group_name`) |
| Thành tiền (không hiện) | - | `tax_group['tax_group_amount']` | Tổng tiền thuế | Lấy từ tổng số tiền của nhóm thuế | Tổng tiền thuế (`tax_group_amount`) |
| STT (không hiện) | - | `i + 1` | Số thứ tự | Số thứ tự của dòng ghi chú | Số thứ tự (`i`) |
| ? (không hiện) | - | `line.note_type_id.name` | Loại ghi chú | Chưa xác định [?] | Loại ghi chú (`note_type_id.name`) |
| ? (không hiện) | - | `line.content` | Nội dung ghi chú | Chưa xác định [?] | Nội dung (`content`) |
| ? (không hiện) | - | `line.content` | Nội dung ghi chú | Chưa xác định [?] | Nội dung (`content`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu mau_de_nghi_bao_gia.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ Đơn mua hàng.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách sản phẩm trong đơn hàng.
*   Dòng nội dung ghi chú được hiển thị dựa trên điều kiện loại ghi chú không phải là thông tin liên hệ.
*   Dòng thông tin liên hệ được hiển thị riêng biệt khi loại ghi chú là thông tin liên hệ.

#### Bảng cột theo vòng lặp

Vòng lặp sản phẩm trong đơn hàng

| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1 | STT | `i + 1` | Số thứ tự | Số thứ tự tăng dần | Số của dòng (`i`) |
| 2 | Chủng loại hàng hóa | `line.product_id.name` | Tên sản phẩm | Lấy từ tên sản phẩm | Tên sản phẩm (`product_id.name`) |
| 5 | ĐVT | `line.product_uom.name` | Đơn vị tính | Lấy từ đơn vị tính của sản phẩm | Tên đơn vị tính (`product_uom.name`) |
| 6 | Barem | `line.product_uom_qty / line.secondary_qty` | Đơn giá quy đổi | Lấy đơn vị tính chính chia cho đơn vị tính phụ nếu có sử dụng đơn vị phụ | Công thức tính (`product_uom_qty / secondary_qty`) |
| 7 | Khối lượng | `line.product_qty` | Số lượng | Lấy số lượng sản phẩm | Số lượng sản phẩm (`product_qty`) |
| 8 | Đơn giá | `line.price_unit` | Đơn giá | Lấy đơn giá sản phẩm | Đơn giá (`price_unit`) |
| 9 | Thành tiền | `line.price_subtotal` | Thành tiền | Lấy tổng tiền của dòng sản phẩm | Tổng tiền (`price_subtotal`) |

Vòng lặp nhóm thuế

| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1 | STT | `tax_group['tax_group_name']` | Tên nhóm thuế | Lấy tên nhóm thuế | Tên nhóm thuế (`tax_group_name`) |
| 9 | Thành tiền | `tax_group['tax_group_amount']` | Thành tiền thuế | Lấy tổng số tiền của nhóm thuế | Số tiền nhóm thuế (`tax_group_amount`) |

Vòng lặp ghi chú đơn hàng

| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1 | chưa xác định [?] | `i + 1` | Số thứ tự | Số thứ tự tăng dần | Số của dòng (`i`) |
| 2 | chưa xác định [?] | `line.note_type_id.name` | Loại ghi chú | Lấy tên loại ghi chú | Tên loại ghi chú (`note_type_id.name`) |
| 3 | chưa xác định [?] | `line.content` | Nội dung 1 | Lấy nội dung ghi chú | Nội dung (`content`) |
| 4 | chưa xác định [?] | `line.content` | Nội dung 2 | Lấy nội dung ghi chú | Nội dung (`content`) |

#### So sánh các hình thức xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu trực tiếp từ hệ thống.
*   In PDF: Xuất dữ liệu ra định dạng PDF dựa trên mẫu in đã thiết lập.
*   Xuất Excel: Xuất dữ liệu ra định dạng Excel.
*   Lưu ý: Các hình thức xuất đều sử dụng chung dữ liệu từ mẫu in nhưng có thể khác nhau về cách trình bày và định dạng hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề ĐỀ NGHỊ BÁO GIÁ, ngày lập, và các thông tin cố định như Kính gửi:, Trước tiên, chúng tôi xin gửi lời chào tốt đẹp đến Quý Công ty. Được biết Quý Công ty là đơn vị có khả năng cung cấp các sản phẩm, hàng hoá, vật tư cho các dự án, công trình., Chúng tôi xin mời Quý Công ty chào giá cạnh tranh cho chúng tôi với các thông tin về sản phẩm như sau:. Các hàng tiêu đề cột bao gồm: STT, Chủng loại hàng hóa, ĐVT, Barem, Khối lượng, Đơn giá, Thành tiền, (Kg/cuộn), Tổng Cộng (Chưa VAT), Tổng Cộng (Bao gồm VAT), Thông tin người liên hệ trực tiếp, Email:.

Phần thân báo cáo hiển thị các dòng dữ liệu từ đơn hàng dựa trên thứ tự chứng từ được chọn. Báo cáo hiển thị 9 cột dữ liệu bao gồm các nhóm:
- Nhóm sản phẩm: Chủng loại hàng hóa, ĐVT, Barem, Khối lượng, Đơn giá, Thành tiền.
- Nhóm thuế: STT và Thành tiền cho các nhóm thuế có số tiền lớn hơn 0.
- Nhóm ghi chú: Các dòng ghi chú bao gồm các cột chưa xác định [?], chưa xác định [?], chưa xác định [?] và chưa xác định [?].

Phần cuối báo cáo hiển thị các dòng tổng và thông tin bổ sung bao gồm:
- Dòng tổng: Thành tiền của tổng tiền chưa thuế, Thành tiền của tổng tiền bao gồm thuế.
- Dòng thông tin bổ sung: STT, Nội dung (dòng ghi chú), Nội dung (dòng ghi chú) và Nội dung (dòng ghi chú).
- Dòng thông tin người dùng: STT, Tên người dùng và Email người dùng.
- Dòng thông tin công ty: Tên công ty (viết hoa).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i + 1` | Số thứ tự của dòng sản phẩm. | Lấy giá trị i + 1 từ vòng lặp. | Số thứ tự (i + 1) | [Code] |
| Chủng loại hàng hóa | - | `line.product_id.name or ''` | Tên của sản phẩm. | Lấy tên sản phẩm (line.product_id.name). | Chủng loại hàng hóa (line.product_id.name) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | Đơn vị tính của sản phẩm. | Lấy tên đơn vị tính (line.product_uom.name). | Đơn vị tính (line.product_uom.name) | [Code] |
| Barem | - | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else ''` | Giá trị quy đổi đơn vị. | Tính bằng cách lấy sản phẩm đơn vị tính chia cho số lượng phụ nếu số lượng phụ lớn hơn 0 và sử dụng đơn vị phụ. Nếu không thỏa mãn, để trống. | Barem (line.product_uom_qty / line.secondary_qty) | [Code] |
| Khối lượng | - | `line.product_qty or ''` | Cho biết khối lượng sản phẩm. | Lấy từ trường product_qty của dòng sản phẩm. | Khối lượng (line.product_qty) | [Code] |
| Đơn giá | - | `line.price_unit or ''` | Cho biết đơn giá sản phẩm. | Lấy từ trường price_unit của dòng sản phẩm. | Đơn giá (line.price_unit) | [Code] |
| Thành tiền | - | `line.price_subtotal or ''` | Cho biết thành tiền của sản phẩm. | Lấy từ trường price_subtotal của dòng sản phẩm. | Thành tiền (line.price_subtotal) | [Code] |
| STT | - | `tax_group['tax_group_name']` | Cho biết số thứ tự của nhóm thuế. | Lấy từ trường tax_group_name của nhóm thuế. | STT (tax_group['tax_group_name']) | [Code] |
| Thành tiền | - | `tax_group['tax_group_amount']` | Cho biết tổng tiền của từng dòng hàng hóa. | Lấy từ trường giá trị của dòng hàng hóa. | Thành tiền (price_subtotal) | [Code] |
| (cột 1) | - | `i + 1` | Cho biết số thứ tự của các dòng ghi chú. | Tính bằng cách lấy số thứ tự trong vòng lặp cộng thêm 1. | (cột 1) (i + 1) | [Code] |
| (cột 2) | - | `line.note_type_id.name or ''` | Cho biết loại ghi chú. | Lấy từ trường tên loại ghi chú. | (cột 2) (line.note_type_id.name) | [Code] |
| (cột 3) | - | `line.content or ''` | Cho biết nội dung ghi chú. | Lấy từ trường nội dung. | (cột 3) (line.content) | [Code] |
| (cột 4) | - | `line.content or ''` | Nội dung của ghi chú. | Lấy từ trường nội dung (line.content). | Nội dung ghi chú (line.content) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các sản phẩm trong yêu cầu báo giá.

#### Các bộ lọc
*   Đầu kỳ: Không có dữ kiện về bộ lọc đầu kỳ. [?]
*   Dòng phát sinh: Không có dữ kiện về bộ lọc dòng phát sinh. [?]
*   Dòng tổng: Không có dữ kiện về bộ lọc dòng tổng. [?]
*   Cuối kỳ: Không có dữ kiện về bộ lọc cuối kỳ. [?]
*   Cột hiển thị: Không có dữ kiện về bộ lọc cột hiển thị. [?]

#### Bảng cột


#### Ví dụ
Số liệu minh họa.

| STT | Chủng loại hàng hóa | ĐVT | Barem | Khối lượng | Đơn giá | Thành tiền |
|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | Cái | - | 10 | 100 | 1000 |
| 2 | Sản phẩm B | Mét | - | 5 | 200 | 1000 |
| 3 | Sản phẩm C | Cái | - | 2 | 500 | 1000 |

10 * 100 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị i + 1 từ vòng lặp. Nguồn: Số thứ tự (i + 1). Xem mục 7.

#### Cột Chủng loại hàng hóa lấy từ đâu?
Lấy tên sản phẩm (line.product_id.name). Nguồn: Chủng loại hàng hóa. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy tên đơn vị tính (line.product_uom.name). Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Barem lấy từ đâu?
Tính bằng cách lấy sản phẩm đơn vị tính chia cho số lượng phụ nếu số lượng phụ lớn hơn 0 và sử dụng đơn vị phụ. Nếu không thỏa mãn, để trống. Nguồn: Barem. Xem mục 7.

#### Cột Khối lượng lấy từ đâu?
Lấy từ trường product_qty của dòng sản phẩm. Nguồn: Khối lượng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
