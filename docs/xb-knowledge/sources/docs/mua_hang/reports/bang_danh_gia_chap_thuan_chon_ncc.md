---
title: Bảng đánh giá & chấp thuận chọn NCC
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:bang_danh_gia_va_chap_thuan_chon_ncc_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng đánh giá & chấp thuận chọn NCC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng đánh giá & chấp thuận chọn NCC được sử dụng để tổng hợp và phê duyệt các nhà cung cấp cho vật tư dự án. Bộ phận mua hàng và quản lý dự án sử dụng báo cáo này để đối chiếu báo giá, quy cách kỹ thuật và đơn giá từ các nhà cung cấp khác nhau. Dữ liệu được trích xuất từ các chứng từ yêu cầu mua vật tư.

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
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên danh sách các dòng liên quan đến vật tư.
*   Hệ thống kiểm tra điều kiện hiển thị dựa trên loại hiển thị của dòng như dòng chi tiết, dòng tổng phụ, dòng thuế hoặc dòng tổng.
*   Các dòng con được lọc dựa trên các trường dữ liệu liên quan đến quy cách và trọng lượng vật tư.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp. Các nhóm tiêu đề gộp bao gồm:
- PHÒNG CHỌN THẦU
- DỰ ÁN
- A. TỔNG HỢP BÁO GIÁ
- B. ĐIỀU KIỆN THƯƠNG MẠI

Phần thân của báo cáo được sinh ra từ vòng lặp các dòng dữ liệu. Báo cáo hiển thị 10 cột với các nhóm nội dung:
- STT
- NỘI DUNG
- NSX
- THÔNG TIN / YÊU CẦU VẬT TƯ (Cây)
- THÔNG TIN / QUY CÁCH / Barem(kg/cây)
- THÔNG TIN / Trọng lượng(kg)
- ĐƠN GIÁ(vnđ/kg)
- THÀNH TIỀN(vnđ)

Thứ tự các dòng hiển thị dựa trên thứ tự chứng từ được chọn. Các dòng được phân loại dựa trên loại hiển thị bao gồm: dòng chi tiết, dòng tổng phụ, dòng thuế và dòng tổng.

Phần cuối của báo cáo bao gồm các dòng tổng và các thông tin bổ sung như:
- TỔNG CỘNG
- VAT
- PHÍ DỰ PHÒNG CHẬM THANH TOÁN 15 NGÀY ĐÃ CỘNG TRONG GIÁ

> **Lưu ý:** Các cột tại vị trí 9 của các hàng thân 16 và 19 chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| PHÒNG CHỌN THẦU (đoán: ô gộp) | - | `(v.name or '').upper()` | Cho biết tên phòng chọn thầu. | Lấy từ trường name của vendor và chuyển thành chữ hoa. | Tên phòng chọn thầu (v.name) | [Code] |
| STT | - | `l.index` | Cho biết số thứ tự. | Lấy từ trường index của dòng. | Số thứ tự (l.index) | [Code] |
| NỘI DUNG | - | `l.object.product_id.name or ''` | Cho biết nội dung sản phẩm. | Lấy từ trường name của product_id. | Nội dung (l.object.product_id.name) | [Code] |
| NSX | - | `l.object.manufacturere_id.name or ''` | Cho biết nhà sản xuất. | Lấy từ trường name của manufacturere_id. | Nhà sản xuất (l.object.manufacturere_id.name) | [Code] |
| THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | - | `l.object.product_secondary_qty or 0` | Cho biết số lượng yêu cầu vật tư tính theo đơn vị cây. | Lấy giá trị từ trường product_secondary_qty của đối tượng dòng. | Số lượng yêu cầu vật tư (product_secondary_qty) | [Code] |
| THÔNG TIN / QUY CÁCH / Barem(kg/cây) | - | `l.barem_ratio` | Cho biết tỷ lệ Barem tính theo đơn vị kg trên mỗi cây. | Lấy giá trị từ trường barem_ratio của đối tượng dòng. | Tỷ lệ Barem (barem_ratio) | [Code] |
| THÔNG TIN / Trọng lượng(kg) | - | `l.object.qty or 0` | Cho biết trọng lượng của vật tư tính theo đơn vị kg. | Lấy giá trị từ trường qty của đối tượng dòng. | Trọng lượng (qty) | [Code] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, {` | Cho biết đơn giá của vật tư tính theo đơn vị vnđ trên mỗi kg. | Lấy giá trị từ trường giá đơn vị của dòng dựa trên ID nhà cung cấp. | Đơn giá (l.get(v.id)) | [?] |
| THÀNH TIỀN(vnđ) | - | `l.get(v.id, {` | Cho biết tổng tiền của mặt hàng. | Lấy giá trị từ danh sách dòng dựa trên ID của nhà cung cấp. | THÀNH TIỀN(vnđ) (l.get(v.id, {) | [Code] |
| STT | - | `l.index` | Cho biết số thứ tự của dòng. | Lấy chỉ số của danh sách dòng. | STT (l.index) | [Code] |
| NỘI DUNG | - | `l.object.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy tên sản phẩm từ đối tượng dòng. | NỘI DUNG (l.object.product_id.name) | [Code] |
| NSX | - | `l.object.manufacturere_id.name or ''` | Cho biết tên nhà sản xuất. | Lấy tên nhà sản xuất từ đối tượng dòng. | NSX (l.object.manufacturere_id.name) | [Code] |
| THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | - | `l.object.product_secondary_qty or 0` | Cho biết số lượng yêu cầu vật tư tính theo đơn vị cây. | Lấy từ trường product_secondary_qty của đối tượng trong dòng. | Số lượng yêu cầu vật tư (product_secondary_qty) | [Code] |
| THÔNG TIN / QUY CÁCH / Barem(kg/cây) | - | `l.barem_ratio` | Cho biết tỷ lệ Barem tính theo đơn vị kg trên mỗi cây. | Lấy từ trường barem_ratio của đối tượng trong dòng. | Tỷ lệ Barem (barem_ratio) | [Code] |
| THÔNG TIN / Trọng lượng(kg) | - | `l.object.qty or 0` | Cho biết trọng lượng của vật tư tính theo đơn vị kg. | Lấy từ trường qty của đối tượng trong dòng. | Trọng lượng (qty) | [Code] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, {` | [?] | [?] | [?] | [?] |
| THÀNH TIỀN(vnđ) | - | `l.get(v.id, {` | [?] | [?] | [?] | [?] |
| ĐƠN GIÁ(vnđ/kg) | - | `l.get(v.id, 0)` | Đơn giá của vật tư trong yêu cầu mua hàng | Lấy giá trị từ trường Đơn giá (vnđ/kg) của vật tư. | Đơn giá (vnđ/kg) (nhan) | [Code] |
| (cột 9) | - | `l.get(v.id, 0)` | [?] | [?] | [?] | [?] |
| (cột 9) | - | `l.get(v.id, 0)` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| PHÒNG CHỌN THẦU | STT | NỘI DUNG | NSX | THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) | THÔNG TIN / QUY CÁCH / Barem(kg/cây) | THÔNG TIN / Trọng lượng(kg) | ĐƠN GIÁ(vnđ/kg) | THÀNH TIỀN(vnđ) |
|---|---|---|---|---|---|---|---|---|
| PHÒNG MUA | 1 | Sắt đặc | Công ty A | 10 | 1.5 | 15 | 100,000 | 1,500,000 |
| PHÒNG MUA | 2 | Thép cuộn | Công ty B | 5 | 2.0 | 10 | 200,000 | 2,000,000 |

Phép tính kiểm tra:
10 * 1.5 * 100,000 = 1,500,000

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
Lấy từ trường index của dòng. Nguồn: Số thứ tự. Xem mục 7.

#### Cột NỘI DUNG lấy từ đâu?
Lấy từ trường name của product_id. Nguồn: Nội dung. Xem mục 7.

#### Cột NSX lấy từ đâu?
Lấy từ trường name của manufacturere_id. Nguồn: Nhà sản xuất. Xem mục 7.

#### Cột THÔNG TIN / YÊU CẦU VẬT TƯ (Cây) lấy từ đâu?
Lấy giá trị từ trường product_secondary_qty của đối tượng dòng. Nguồn: Số lượng yêu cầu vật tư. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
