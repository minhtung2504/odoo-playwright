---
title: Contract Amendment
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: xb_sale_amendment:action_report_sale_amendment
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Contract Amendment

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phụ lục hợp đồng (Contract Amendment) được sử dụng để ghi lại các thay đổi về sản phẩm, số lượng và các điều khoản khác trong một đơn hàng hiện có. Nhân viên bán hàng và bộ phận quản lý đơn hàng sử dụng báo cáo này để đối chiếu sự khác biệt giữa trạng thái trước và sau khi điều chỉnh. Dữ liệu của báo cáo được lấy từ các chứng từ phụ lục hợp đồng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ sửa đổi hợp đồng.
*   Vòng lặp qua các dòng của chứng từ sửa đổi hợp đồng (`line_ids`) để sinh dòng cho bảng sản phẩm.
*   Dòng con được lọc theo chỉ số dòng (`line_index`) để hiển thị tương ứng với số lượng dòng tối đa của các bảng trước và sau khi sửa đổi.
*   Điều kiện ẩn/hiện không được xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề sau:
- Hợp đồng gốc: Số hợp đồng gốc, Ngày sửa đổi.
- Khách hàng: Tên khách hàng, Phiên bản, Lý do thay đổi.

#### Phần thân
Báo cáo hiển thị danh sách các dòng thay đổi với các cột: Số thứ tự, Sản phẩm, Số lượng cũ, Số lượng mới, Thay đổi, Ghi chú.

Báo cáo hiển thị bảng so sánh giữa trước và sau khi sửa đổi với các nhóm tiêu đề gộp:
- Trước khi sửa đổi (BEFORE ADDENDUM)
- Sau khi sửa đổi (AFTER ADDENDUM)
- Sản phẩm
- Số lượng
- Thành tiền

Các dòng được hiển thị theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | `t-out=line_index + 1` | Số thứ tự của dòng sản phẩm. | Lấy chỉ số của dòng trong danh sách dòng sản phẩm cộng 1. | Số thứ tự dòng (line_index) | [Code] |
| Product | Product | `t-field=line.name` | Tên sản phẩm. | Lấy từ trường Tên sản phẩm (line.name). | Tên sản phẩm (line.name) | [Code] |
| Old Qty | Old Qty | - | Số lượng cũ. | Lấy từ trường Số lượng cũ (line.old_qty). | Số lượng cũ (line.old_qty) | [Code] |
| New Qty | New Qty | - | Số lượng mới. | Lấy từ trường Số lượng mới (line.new_qty). | Số lượng mới (line.new_qty) | [Code] |
| Change | Change | - | Cho biết sự thay đổi về số lượng. | Tính bằng cách lấy giá trị qty_delta của dòng sản phẩm. | Sự thay đổi (line.qty_delta) | [Code] |
| Note | Note | - | Cho biết ghi chú của dòng sản phẩm. | Lấy từ trường change_reason của dòng sản phẩm. | Ghi chú (line.change_reason) | [Code] |
| BEFORE ADDENDUM | BEFORE ADDENDUM | - | Cho biết thông tin sản phẩm trước khi bổ sung. | Lấy từ danh sách snapshot_before của bản ghi. | Trước khi bổ sung (snapshot_before) | [Code] |
| AFTER ADDENDUM | AFTER ADDENDUM | - | Cho biết thông tin sản phẩm sau khi bổ sung. | Lấy từ danh sách snapshot_after của bản ghi. | Sau khi bổ sung (snapshot_after) | [Code] |
| Product | Product | - | Sản phẩm trong bảng BEFORE ADDENDUM | Lấy từ danh sách sản phẩm trước khi sửa đổi | Tên sản phẩm (product_name) | [Code] |
| Qty | Qty | - | Số lượng trong bảng BEFORE ADDENDUM | Lấy từ trường product_uom_qty | Số lượng (product_uom_qty) | [Code] |
| Subtotal | Subtotal | - | Thành tiền trong bảng BEFORE ADDENTUM | Lấy từ trường price_subtotal | Thành tiền (price_subtotal) | [Code] |
| Product | Product | - | Sản phẩm trong bảng AFTER ADDENDUM | Lấy từ danh sách sản phẩm sau khi sửa đổi | Tên sản phẩm (product_name) | [Code] |
| Qty | Qty | - | Số lượng sản phẩm. | Lấy từ trường sản phẩm. | Số lượng (line.qty_delta) | [Code] |
| Subtotal | Subtotal | - | Thành tiền. | Lấy từ trường thành tiền. | Thành tiền (line.price_subtotal) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| # | Product | Old Qty | New Qty | Change | Note | BEFORE ADDENDUM | AFTER ADDENDUM | Product | Qty | Subtotal | Product | Qty | Subtotal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | 15 | 5 | Cần thêm | 10 | 15 | Sản phẩm A | 10 | 100 | Sản phẩm A | 15 | 150 |
| 2 | Sản phẩm B | 5 | 2 | -3 | Giảm số lượng | 5 | 2 | Sản phẩm B | 5 | 50 | Sản phẩm B | 2 | 20 |
| 3 | Sản phẩm C | 20 | 20 | 0 | Giữ nguyên | 20 | 20 | Sản phẩm C | 20 | 200 | Sản phẩm C | 20 | 200 |

Phép tính kiểm tra:
Old Qty (10) + Change (5) = New Qty (15)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột # lấy từ đâu?
Lấy chỉ số của dòng trong danh sách dòng sản phẩm cộng 1. Nguồn: Số thứ tự dòng. Xem mục 7.

#### Cột Product lấy từ đâu?
Lấy từ trường Tên sản phẩm (line.name). Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Old Qty lấy từ đâu?
Lấy từ trường Số lượng cũ (line.old_qty). Nguồn: Số lượng cũ. Xem mục 7.

#### Cột New Qty lấy từ đâu?
Lấy từ trường Số lượng mới (line.new_qty). Nguồn: Số lượng mới. Xem mục 7.

#### Cột Change lấy từ đâu?
Tính bằng cách lấy giá trị qty_delta của dòng sản phẩm. Nguồn: Sự thay đổi. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
