---
title: Material Purchase Order
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:material_purchase_order_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Material Purchase Order

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đơn đặt hàng vật tư được sử dụng để quản lý và lưu trữ thông tin chi tiết về việc mua sắm vật tư của đơn vị. Bộ phận mua hàng và quản lý kho sử dụng báo cáo này để theo dõi danh mục sản phẩm, số lượng, đơn giá và các điều kiện giao nhận hàng hóa. Dữ liệu báo cáo được trích xuất từ các chứng từ Đơn đặt hàng vật tư.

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

*   Báo cáo được in từ mẫu đơn đặt hàng.
*   Mỗi đơn đặt hàng được chọn sẽ sinh ra các dòng dựa trên danh sách dòng của đơn hàng.
*   Các dòng có loại hiển thị là `line_section` hoặc `line_note` sẽ được xử lý riêng theo điều kiện hiển thị của mẫu.
*   Các dòng không thuộc loại `line_note` và `line_section` sẽ được lọc và hiển thị theo điều kiện `line.display_type not in ['line_note','line_section']`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Material Purchase Order được thiết kế với cấu trúc gồm các phần sau:

#### Phần đầu
Phần đầu của báo cáo bao gồm các thông tin cố định và thông tin chung của đơn đặt hàng:
- Tiêu đề báo cáo: ĐƠN ĐẶT HÀNG.
- Các hàng tiêu đề và thông tin định danh: Kính gửi:, (V/v:, Địa chỉ:, DĐ:, Đề nghị cấp cho công trình:, Địa điểm:, Ngày nhận hàng:, Theo phiếu yêu cầu ngày:.
- Các thông tin về đơn vị: ĐƠN ĐẶT HÀNG (tên công ty), Địa chỉ, Số điện thoại, Địa chỉ điện tử, Mã số thuế.
- Thông tin đối tác: Tên đối tác, Địa chỉ liên hệ, Số điện thoại.
- Thông tin dự án và ngày tháng: Tên dự án, Địa điểm dự án, Ngày đặt hàng, Ngày yêu cầu.

#### Phần thân
Phần thân của báo cáo hiển thị danh sách sản phẩm và các chi tiết liên quan đến đơn hàng:
- Danh sách sản phẩm: Hiển thị các cột STT, Sản Phẩm, Diễn giải, Xuất Xứ, Nhãn Hiệu, ĐVT, Số Lượng, Đơn giá, Thành Tiền.
- Các dòng thông tin bổ sung: Hiển thị các dòng ghi chú hoặc phân đoạn dựa trên loại dòng sản phẩm.
- Các nhóm tổng phụ: Hiển thị các nhóm tổng tiền theo loại thuế hoặc nhóm sản phẩm.
- Các dòng thông tin bổ sung khác: Hiển thị các dòng ghi chú hoặc thông tin bổ sung khác tùy theo cấu hình.

#### Phần cuối
Phần cuối của báo cáo bao gồm các thông tin tổng kết và xác nhận:
- Tổng cộng: Tổng Cộng, Thành Tiền.
- Ghi chú bổ sung: Ghi chú : Khi giao hàng phải kèm theo chứng chỉ xuất xưởng và tem / phiếu kiểm định (nếu có), \*, \*\*.
- Thông tin phê duyệt: XÁC NHẬN BÊN BÁN, DUYỆT, (ký tên và đóng dấu).
- Thông tin người thực hiện: (ký tên và đóng dấu).

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `line.name or ''` | Số thứ tự của dòng hàng trong đơn mua hàng | Lấy giá trị từ trường Tên dòng hàng | Tên dòng hàng (line.name) | [Code] |
| (cột 11) | - | `subtotal['amount'] or 0` | [?] | [?] | [?] | [?] |
| (cột 7) | - | `amount_by_group['tax_group_name']` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `amount_by_group['tax_group_amount'] or 0` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Người dùng có thể xem báo cáo đơn mua hàng vật tư để theo dõi chi tiết các mặt hàng, số lượng và đơn giá trong quá trình mua hàng.

Cách xem trực tiếp trên màn hình:
1. Truy cập menu báo cáo đơn mua hàng vật tư.
2. Hệ thống hiển thị danh sách các dòng hàng kèm theo các thông tin về đơn giá, số lượng và tổng tiền.

Cách xuất file PDF/Excel:
1. Nhấn nút Xuất trên giao diện báo cáo.
2. Hệ thống sẽ xuất dữ liệu tương ứng với các cột đã định nghĩa trong báo cáo.

So sánh giữa các hình thức xem:
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu đang hiện hữu trên giao diện.
- Xuất PDF/Excel: Hiển thị các cột theo cấu hình báo cáo, bao gồm các cột (cột 11) và (cột 7) tùy thuộc vào cấu hình hiển thị.

#### Bộ lọc báo cáo

Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: Lọc dữ liệu từ thời điểm bắt đầu của kỳ báo cáo.
- Dòng phát sinh: Lọc các dòng có sự thay đổi hoặc phát sinh trong kỳ.
- Dòng tổng: Lọc các dòng tổng hợp của nhóm hàng hoặc loại hàng.
- Cuối kỳ: Lọc dữ liệu tại thời điểm kết thúc kỳ báo cáo.
- Cột hiển thị: Lọc các cột dữ liệu cần xem trên báo cáo.

#### Ví dụ số liệu minh họa

Ví dụ số liệu minh họa cho báo cáo đơn mua hàng vật tư với các dữ liệu giả định.

| STT | (cột 11) | (cột 7) | (cột 11) |
|---|---|---|---|
| 1 | 0 | 0 | 0 |

Kiểm tra phép tính:
0 + 0 = 0

> **Lưu ý:** Các cột (cột 11) và (cột 7) hiện chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị từ trường Tên dòng hàng. Nguồn: Tên dòng hàng. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
