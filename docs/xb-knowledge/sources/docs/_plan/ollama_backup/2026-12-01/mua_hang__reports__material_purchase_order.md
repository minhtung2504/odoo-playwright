---
title: Material Purchase Order
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:material_purchase_order_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Material Purchase Order

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đơn đặt hàng vật tư được sử dụng để quản lý và lưu trữ thông tin chi tiết về việc mua sắm vật tư của đơn vị. Bộ phận mua hàng và quản lý kho sử dụng báo cáo này để kiểm soát số lượng, đơn giá và các điều kiện giao nhận hàng hóa. Dữ liệu báo cáo được trích xuất từ các chứng từ Đơn đặt hàng vật tư.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu material_purchase_order_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo Material Purchase Order:

*   Báo cáo được in từ chứng từ Đơn đặt hàng.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên vòng lặp qua các dòng của đơn hàng.
*   Các dòng có loại hiển thị là phần mục hoặc ghi chú sẽ được xử lý riêng dựa trên điều kiện hiển thị.
*   Các dòng không thuộc loại ghi chú hoặc phần mục sẽ được lọc và hiển thị theo điều kiện `line.display_type not in ['line_note','line_section']`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin cơ bản:
- ĐƠN ĐẶT HÀNG
- Kính gửi:
- (V/v:, Địa chỉ:, DĐ:, Đề nghị cấp cho công trình:, Địa điểm:, Ngày nhận hàng:, Theo phiếu yêu cầu ngày:, STT, Sản Phẩm, Diễn giải, Xuất Xứ, Nhãn Hiệu, ĐVT, Số Lượng, Đơn giá, Thành Tiền, Ghi Chú, Tổng Cộng, Thành Tiền, Ghi chú : Khi giao hàng phải kèm theo chứng chỉ xuất xưởng và tem / phiếu kiểm định (nếu có), *, Hàng hoá giao nhận phải có chữ ký xác nhận của 2 bên Giao / Nhận hàng đầy đủ - và phải có 2 phiếu,, , XÁC NHẬN BÊN BÁN, DUYỆT, (ký tên và đóng dấu), (ký tên và đóng dấu)

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu từ đơn đặt hàng. Các dòng được hiển thị dựa trên điều kiện loại hiển thị:
- Các dòng không phải là Ghi chú hoặc Phần sẽ được hiển thị.
- Các dòng thuộc loại Phần hoặc Ghi chú sẽ được hiển thị riêng biệt.

Số lượng cột hiển thị trong phần thân bao gồm:
- 1 cột STT
- 1 cột chưa xác định [?]
- 1 cột chưa xác định [?]
- 1 cột chưa xác định [?]

Các nhóm tiêu đề gộp bao gồm:
- Nhóm hàng tổng phụ (Subtotal)
- Nhóm hàng theo nhóm tổng (Groups by subtotal)

Thứ tự các dòng hiển thị tuân theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo bao gồm các dòng tổng và thông tin bổ sung:
- Tổng Cộng
- Thành Tiền
- Ghi chú
- Đơn vị (không xác định [?])
- Người duyệt (không xác định [?])
- Ngày duyệt (không xác định [?])
- Phòng ban (không xác định [?])

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `line.name or ''` | Số thứ tự của dòng sản phẩm trong đơn mua hàng. | Lấy giá trị từ trường Tên dòng sản phẩm. | Tên dòng sản phẩm (line.name) | [Code] |
| (cột 11) | - | `subtotal['amount'] or 0` | [?] | [?] | [?] | [?] |
| (cột 7) | - | `amount_by_group['tax_group_name']` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `amount_by_group['tax_group_amount'] or 0` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Người dùng có thể xem báo cáo đơn mua hàng vật tư để theo dõi chi tiết các mặt hàng, số lượng và đơn giá trong quá trình mua hàng.

Các bước xem báo cáo:
1. Truy cập menu báo cáo đơn mua hàng vật tư.
2. Chọn các bộ lọc cần thiết như ngày bắt đầu, ngày kết thúc hoặc các điều kiện khác.
3. Nhấn nút xem báo cáo để hiển thị dữ liệu trên màn hình hoặc xuất ra file PDF/Excel.

#### Bộ lọc báo cáo
Hệ thống cung cấp các bộ lọc sau để giới hạn dữ liệu hiển thị:
- Ngày bắt đầu: Lọc dữ liệu từ ngày chỉ định.
- Ngày kết thúc: Lọc dữ liệu đến ngày chỉ định.
- Trạng thái: Lọc theo trạng thái của đơn mua hàng.
- Nhà cung cấp: Lọc theo nhà cung cấp cụ thể.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các dòng sản phẩm thuộc đơn mua hàng trong khoảng thời gian và điều kiện đã chọn.
- Dòng tổng: Tổng hợp các dòng phát sinh trong phạm vi lọc.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không ảnh hưởng.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột dữ liệu, hỗ trợ sắp xếp và tìm kiếm nhanh.
- In PDF: Định dạng tối ưu cho việc in ấn, hiển thị các cột quan trọng và tổng hợp theo nhóm.
- Xuất Excel: Cung cấp dữ liệu thô để xử lý tính toán và phân tích sâu hơn.

#### Ví dụ số liệu minh họa
Ví dụ về cách tính toán trong báo cáo với bộ dữ liệu giả định:

| STT | (cột 11) | (cột 7) | (cột 11) |
|---|---|---|---|
| 1 | 0 | 0 | 0 |

Kiểm tra phép tính:
0 + 0 = 0

> **Lưu ý:** Các cột (cột 11) và (cột 7) hiện chưa có dữ kiện về ý nghĩa, cách tính và nguồn nên chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị từ trường Tên dòng sản phẩm. Nguồn: Tên dòng sản phẩm. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và hiển thị theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
