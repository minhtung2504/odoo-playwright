---
title: Purchase addendum
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: xb_purchase_amendment:action_report_purchase_amendment
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Purchase addendum

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phụ lục mua hàng (Purchase addendum) được sử dụng để ghi lại các thay đổi về số lượng, sản phẩm hoặc các điều khoản khác so với đơn mua hàng gốc. Bộ phận mua hàng và quản lý kho sử dụng báo cáo này để đối chiếu sự khác biệt giữa các phiên bản đơn hàng. Dữ liệu báo cáo được trích xuất từ các chứng từ phụ lục mua hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ chứng từ bổ sung đơn hàng.
- Vòng lặp qua các dòng của chứng từ bổ sung đơn hàng để sinh ra các dòng trong bảng sản phẩm.
- Các dòng con được lọc theo danh sách ảnh chụp trước (`snapshot_before`) và ảnh chụp sau (`snapshot_after`) của chứng từ bổ sung đơn hàng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề cố định để hiển thị thông tin chung của chứng từ:
- Số đơn hàng gốc
- Ngày sửa đổi
- Nhà cung cấp
- Phiên bản
- Lý do thay đổi

Các thông tin này được trình bày trong các hàng riêng biệt trước khi vào danh sách chi tiết.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng sản phẩm với các cột:
- Số thứ tự
- Sản phẩm
- Số lượng cũ
- Số lượng mới
- Thay đổi
- Ghi chú

Dữ liệu được hiển thị dựa trên danh sách các dòng của chứng từ sửa đổi. Thứ tự hiển thị tuân theo thứ tự của các chứng từ được chọn.

Báo cáo còn có một phần hiển thị so sánh giữa trạng thái trước và sau khi sửa đổi với các nhóm tiêu đề gộp:
- TRƯỚC KHI SỬA ĐỔI
- SAU KHI SỬA ĐỔI
- Sản phẩm
- Số lượng đặt hàng
- Thành tiền

Phần này hiển thị thông tin so sánh giữa hai trạng thái dựa trên dữ liệu snapshot của hệ thống.

#### Phần cuối
Chưa xác định [?] các dòng tổng hoặc các thông tin bổ sung ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | `t-out=line_index + 1` | Số thứ tự của dòng sản phẩm. | Lấy chỉ số của dòng trong danh sách sản phẩm. | Số thứ tự (line_index) | [Code] |
| Product | Product | `t-field=line.product_id` | Tên sản phẩm. | Lấy từ trường Sản phẩm (product_id). | Sản phẩm (product_id) | [Code] |
| Old qty | Old qty | `t-field=line.old_qty` | Số lượng cũ. | Lấy từ trường Số lượng cũ (old_qty). | Số lượng cũ (old_qty) | [Code] |
| New qty | New qty | `t-field=line.new_qty` | Số lượng mới. | Lấy từ trường Số lượng mới (new_qty). | Số lượng mới (new_qty) | [Code] |
| Change | Change | `t-out='%.2f' % line.qty_delta ; t-out='%.2f' % line.qty_delta` | Số lượng thay đổi | Lấy giá trị từ trường Số lượng thay đổi trên dòng sản phẩm. | Số lượng thay đổi (qty_delta) | [Code] |
| Note | Note | `t-field=line.change_reason` | [?] | [?] | [?] | [?] |
| BEFORE ADDENDUM | BEFORE ADDENDUM | - | [?] | [?] | [?] | [?] |
| AFTER ADDENDUM | AFTER ADDENDUM | - | Trạng thái sau khi bổ sung phụ lục hợp đồng mua hàng. | Chưa xác định [?]. | Trạng thái sau khi bổ sung phụ lục hợp đồng mua hàng (nhan). | [?] |
| Product | Product | - | [?] | [?] | [?] | [?] |
| Ordered qty | Ordered qty | - | Số lượng đặt hàng | Chưa xác định [?] | Số lượng đặt hàng (Ordered qty) | [?] |
| Subtotal | Subtotal | - | [?] | [?] | [?] | [?] |
| Product | Product | - | [?] | [?] | [?] | [?] |
| Ordered qty | Ordered qty | - | Số lượng đặt hàng. | Lấy từ trường product_qty của snapshot_after. | Số lượng đặt hàng (product_qty) | [Code] |
| Subtotal | Subtotal | - | Thành tiền. | Lấy từ trường price_subtotal của snapshot_after. | Thành tiền (price_subtotal) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| # | Product | Old qty | New qty | Change | Note | BEFORE ADDENDUM | AFTER ADDENDUM | Product | Ordered qty | Subtotal | Product | Ordered qty | Subtotal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | 15 | 5 | Ghi chú 1 | Trạng thái 1 | Trạng thái 2 | Sản phẩm A | 20 | 100 | Sản phẩm A | 20 | 100 |
| 2 | Sản phẩm B | 5 | 10 | 5 | Ghi chú 2 | Trạng thái 1 | Trạng thái 2 | Sản phẩm B | 15 | 150 | Sản phẩm B | 15 | 150 |
| 3 | Sản phẩm C | 20 | 25 | 5 | Ghi chú 3 | Trạng thái 1 | Trạng thái 2 | Sản phẩm C | 30 | 300 | Sản phẩm C | 30 | 300 |

Phép tính kiểm tra: 10 + 5 = 15

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột # lấy từ đâu?
Lấy chỉ số của dòng trong danh sách sản phẩm. Nguồn: Số thứ tự. Xem mục 7.

#### Cột Product lấy từ đâu?
Lấy từ trường Sản phẩm (product_id). Nguồn: Sản phẩm. Xem mục 7.

#### Cột Old qty lấy từ đâu?
Lấy từ trường Số lượng cũ (old_qty). Nguồn: Số lượng cũ. Xem mục 7.

#### Cột New qty lấy từ đâu?
Lấy từ trường Số lượng mới (new_qty). Nguồn: Số lượng mới. Xem mục 7.

#### Cột Change lấy từ đâu?
Lấy giá trị từ trường Số lượng thay đổi trên dòng sản phẩm. Nguồn: Số lượng thay đổi. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và hiển thị theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
