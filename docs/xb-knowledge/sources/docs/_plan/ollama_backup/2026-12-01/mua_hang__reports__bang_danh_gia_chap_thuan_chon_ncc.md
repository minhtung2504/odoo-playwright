---
title: Bảng đánh giá & chấp thuận chọn NCC
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:bang_danh_gia_va_chap_thuan_chon_ncc_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng đánh giá & chấp thuận chọn NCC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng đánh giá & chấp thuận chọn NCC được sử dụng để tổng hợp và phê duyệt các nhà cung cấp cho vật tư dự án. Bộ phận mua hàng và quản lý dự án sử dụng báo cáo này để so sánh báo giá, quy cách và đơn giá giữa các nhà cung cấp khác nhau. Dữ liệu được trích xuất từ các chứng từ yêu cầu mua vật tư.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu bang_danh_gia_va_chap_thuan_chon_ncc_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ yêu cầu mua vật tư.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên danh sách các dòng vật tư và danh sách nhà cung cấp.
*   Hệ thống kiểm tra điều kiện hiển thị dựa trên loại hiển thị của dòng (`display_type`) để quyết định hiển thị dòng dữ liệu, dòng tổng phụ, dòng thuế hoặc dòng tổng.
*   Các dòng con được lọc dựa trên các trường dữ liệu của vật tư và các thông tin liên quan đến báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề BẢNG ĐÁCH GIÁ VÀ CHẤP THUẬN CHỌN NHÀ CUNG CẤP, các hàng tiêu đề gồm PHÒNG BAN ĐỀ XUẤT:, PHÒNG CHỌN THẦU, DỰ ÁN: và các nhóm tiêu đề gộp cho các mục A. TỔNG HỢP BÁO GIÁ và B. ĐIỀU KIỆN THƯƠNG MẠI.

Phần thân của báo cáo được sinh ra từ vòng lặp dữ liệu `lines`. Các dòng hiển thị bao gồm:
- Dòng dữ liệu chi tiết (loại `line`)
- Dòng tổng phụ (loại `line_subtotal`)
- Dòng thuế (loại `line_tax`)
- Dòng tổng (loại `line_total`)

Các dòng này được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các dòng tổng và các thông tin bổ sung như 3. PHÍ DỰ PHÒNG CHẬM THANH TOÁN 15 NGÀY ĐÃ CỘNG TRONG GIÁ. và các điều kiện thương mại đi kèm.

Báo cáo hiển thị 10 cột dữ liệu chính trong phần thân.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| PHÒNG CHỌN THẦU (đoán: ô gộp) | - | `(v.name or '').upper()` | Cho biết tên phòng chọn thầu. | Lấy từ trường name của vendor và chuyển thành chữ hoa. | Tên phòng chọn thầu (v.name) | [Code] |
| STT | - | `l.index` | Cho biết số thứ tự. | Lấy từ trường index của lines. | Số thứ tự (l.index) | [Code] |
| NỘI DUNG | - | `l.object.product_id.name or ''` | Cho biết nội dung sản phẩm. | Lấy từ trường name của product_id thuộc object. | Nội dung (l.object.product_id.name) | [Code] |
| NSX | - | `l.object.manufacturere_id.name or ''` | Cho biết nhà sản xuất. | Lấy từ trường name của manufacturere_id thuộc object. | Nhà sản xuất (l.object.manufacturere_id.name) | [Code] |
| THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | - | `l.object.product_secondary_qty or 0` | Cho biết số lượng vật tư yêu cầu theo đơn vị cây. | Lấy giá trị từ trường product_secondary_qty của đối tượng dòng. | Số lượng vật tư yêu cầu (product_secondary_qty) | [Code] |
| THÔNG TIN / QUY CÁCH / Barem(kg/cây) | - | `l.barem_ratio` | Cho biết tỷ lệ Barem trên mỗi cây. | Lấy giá trị từ trường barem_ratio của đối tượng dòng. | Tỷ lệ Barem (barem_ratio) | [Code] |
| THÔNG TIN / Trọng lượng(kg) | - | `l.object.qty or 0` | Cho biết trọng lượng của vật tư. | Lấy giá trị từ trường qty của đối tượng dòng. | Trọng lượng (qty) | [Code] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, {` | [?] | [?] | [?] | [?] |
| THÀNH TIỀN(vnđ) | - | `l.get(v.id, {` | Cho biết tổng tiền của mặt hàng. | Lấy từ dữ liệu dòng sản phẩm dựa trên ID nhà cung cấp. | Số của dòng sản phẩm (lines) | [Code] |
| STT | - | `l.index` | Cho biết số thứ tự của dòng sản phẩm. | Lấy từ chỉ số của danh sách dòng sản phẩm. | Số thứ tự của dòng sản phẩm (index) | [Code] |
| NỘI DUNG | - | `l.object.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy từ tên sản phẩm hoặc để trống. | Tên của sản phẩm (product_id.name) | [Code] |
| NSX | - | `l.object.manufacturere_id.name or ''` | Cho biết tên nhà sản xuất. | Lấy từ tên nhà sản xuất hoặc để trống. | Tên của nhà sản xuất (manufacturere_id.name) | [Code] |
| THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | - | `l.object.product_secondary_qty or 0` | Cho biết số lượng yêu cầu vật tư tính theo đơn vị cây. | Lấy từ trường product_secondary_qty của đối tượng trong dòng. | Số lượng yêu cầu vật tư (product_secondary_qty) | [Code] |
| THÔNG TIN / QUY CÁCH / Barem(kg/cây) | - | `l.barem_ratio` | Cho biết tỷ lệ Barem tính theo đơn vị kg trên mỗi cây. | Lấy từ trường barem_ratio của dòng. | Tỷ lệ Barem (barem_ratio) | [Code] |
| THÔNG TIN / Trọng lượng(kg) | - | `l.object.qty or 0` | Cho biết trọng lượng của vật tư tính theo đơn vị kg. | Lấy từ trường qty của đối tượng trong dòng. | Trọng lượng (qty) | [Code] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, {` | [?] | [?] | [?] | [?] |
| THÀNH TIỀN(vnđ) | - | `l.get(v.id, {` | [?] | [?] | [?] | [?] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, 0)` | Đơn giá của vật tư trong yêu cầu mua hàng | Lấy giá trị từ trường Đơn giá (vnđ/kg) của vật tư. | Đơn giá (vnđ/kg) (v.id) | [?] |
| (cột 9) | - | `l.get(v.id, 0)` | [?] | [?] | [?] | [?] |
| (cột 9) | - | `l.get(v.id, 0)` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| PHÒNG CHỌN THẦU | STT | NỘI DUNG | NSX | THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | THÔNG TIN / QUY CÁCH / Barem(kg/cây) | THÔNG TIN / Trọng lượng(kg) | ĐƠN GIÁ(vnđ/kg) | THÀNH TIỀN(vnđ) | STT | NỘI DUNG | NSX | THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | THÔNG TIN / QUY CÁCH / Barem(kg/cây) | THÔNG TIN / Trọng lượng(kg) | ĐƠN GIÁ(vnđ/kg) | THÀNH TIỀN(vnđ) | ĐƠN GIÁ(vnđ/kg) | (cột 9) | (cột 9) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PHÒNG A | 1 | Sản phẩm A | Nhà sản xuất X | 10 | 2 | 20 | 1000 | 20000 | 1 | Sản phẩm A | Nhà sản xuất X | 10 | 2 | 20 | 1000 | 20000 | 1000 | 0 | 0 |
| PHÒNG B | 2 | Sản phẩm B | Nhà sản xuất Y | 5 | 1.5 | 7.5 | 2000 | 15000 | 2 | Sản phẩm B | Nhà sản xuất Y | 5 | 1.5 | 7.5 | 2000 | 15000 | 2000 | 0 | 0 |
| PHÒNG A | 3 | Sản phẩm C | Nhà sản xuất Z | 20 | 3 | 60 | 500 | 30000 | 3 | Sản phẩm C | Nhà sản xuất Z | 20 | 3 | 60 | 500 | 30000 | 500 | 0 | 0 |

Kiểm tra phép tính:
10 * 2 = 20
5 * 1.5 = 7.5
20 * 3 = 60
10 * 2000 = 20000
5 * 2000 = 10000 (Số liệu minh họa không khớp do dữ kiện ĐƠN GIÁ(vnđ/kg) và THÀNH TIỀN(vnđ) tại dòng 2 chưa xác định [?])
20 * 500 = 10000 (Số liệu minh họa không khớp do dữ kiện ĐƠN GIÁ(vnđ/kg) và THÀNH TIỀN(vnđ) tại dòng 3 chưa xác định [?])

> **Lưu ý:** Các giá trị tại cột ĐƠN GIÁ(vnđ/kg) và THÀNH TIỀN(vnđ) ở các dòng sản phẩm chưa xác định [?]. Các phép tính dựa trên dữ kiện hiện có chưa thể kiểm tra đầy đủ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột PHÒNG CHỌN THẦU (đoán: ô gộp) lấy từ đâu?
Lấy từ trường name của vendor và chuyển thành chữ hoa. Nguồn: Tên phòng chọn thầu. Xem mục 7.

#### Cột STT lấy từ đâu?
Lấy từ trường index của lines. Nguồn: Số thứ tự. Xem mục 7.

#### Cột NỘI DUNG lấy từ đâu?
Lấy từ trường name của product_id thuộc object. Nguồn: Nội dung. Xem mục 7.

#### Cột NSX lấy từ đâu?
Lấy từ trường name của manufacturere_id thuộc object. Nguồn: Nhà sản xuất. Xem mục 7.

#### Cột THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) lấy từ đâu?
Lấy giá trị từ trường product_secondary_qty của đối tượng dòng. Nguồn: Số lượng vật tư yêu cầu. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Bản báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
