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
Báo cáo Phụ lục hợp đồng (Contract Amendment) được sử dụng để ghi lại các thay đổi về sản phẩm, số lượng và lý do điều chỉnh so với đơn hàng gốc. Nhân viên bán hàng và bộ phận quản lý đơn hàng sử dụng báo cáo này để lưu trữ lịch sử thay đổi và làm cơ sở đối chiếu giữa các phiên bản đơn hàng. Dữ liệu của báo cáo được lấy từ các chứng từ Phụ lục hợp đồng.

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
*   Vòng lặp qua các dòng của chứng từ sửa đổi hợp đồng để sinh ra các dòng trong bảng sản phẩm.
*   Dòng con được lọc theo chỉ số dòng để hiển thị tương ứng với số thứ tự trong bảng.
*   Dòng con được lọc theo giá trị tối đa của số dòng trong các danh sách trước và sau khi sửa đổi để đảm bảo hiển thị đủ số hàng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Contract Amendment được thiết kế để hiển thị thông tin chi tiết về việc thay đổi hợp đồng, bao gồm thông tin định danh, lý do thay đổi và bảng so sánh chi tiết giữa các điều khoản trước và sau khi bổ sung.

#### Phần đầu
Phần đầu của báo cáo hiển thị các thông tin cơ bản của chứng từ bao gồm:
- Số hợp đồng gốc
- Ngày bổ sung
- Khách hàng
- Phiên bản
- Lý do thay đổi

Các thông tin này được trình bày trong các hàng đơn lẻ với nhãn tương ứng.

#### Phần thân
Phần thân của báo cáo hiển thị danh sách các dòng thay đổi. Báo cáo hiển thị các cột sau:
- Số thứ tự
- Sản phẩm
- Số lượng cũ
- Số lượng mới
- Thay đổi
- Ghi chú

Dữ liệu được hiển thị theo thứ tự của các chứng từ được chọn.

Báo cáo còn có một phần so sánh bổ sung với các nhóm tiêu đề gộp:
- BEFORE ADDENDUM (bao gồm cột Sản phẩm, Số lượng, Thành tiền)
- AFTER ADDENDUM (bao gồm cột Sản phẩm, Số lượng, Thành tiền)

Phần này hiển thị dữ liệu từ các bản chụp trước và sau khi bổ sung.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | `t-out=line_index + 1` | Số thứ tự của dòng sản phẩm. | Lấy từ chỉ số của vòng lặp dòng sản phẩm. | Số thứ tự (line_index) | [Code] |
| Product | Product | `t-field=line.name` | Tên sản phẩm. | Lấy từ trường Tên sản phẩm (line.name). | Tên sản phẩm (line.name) | [Code] |
| Old Qty | Old Qty | - | Số lượng cũ. | Lấy từ trường Số lượng cũ (line.old_qty). | Số lượng cũ (line.old_qty) | [Code] |
| New Qty | New Qty | - | Số lượng mới. | Lấy từ trường Số lượng mới (line.new_qty). | Số lượng mới (line.new_qty) | [Code] |
| Change | Change | - | Cho biết sự thay đổi về số lượng. | Tính bằng cách lấy giá trị qty_delta từ dòng sản phẩm. | Sự thay đổi (line.qty_delta) | [Code] |
| Note | Note | - | Cho biết ghi chú của dòng sản phẩm. | Lấy từ trường change_reason của dòng sản phẩm. | Ghi chú (line.change_reason) | [Code] |
| BEFORE ADDENDUM | BEFORE ADDENDUM | - | Cho biết thông tin sản phẩm trước khi sửa đổi. | Lấy từ danh sách snapshot_before của bản sửa đổi. | Thông tin trước sửa đổi (snapshot_before) | [Code] |
| AFTER ADDENDUM | AFTER ADDENDUM | - | Cho biết thông tin sản phẩm sau khi sửa đổi. | Lấy từ danh sách snapshot_after của bản sửa đổi. | Thông tin sau sửa đổi (snapshot_after) | [Code] |
| Product | Product | - | Tên sản phẩm trong bảng BEFORE ADDENDUM. | Lấy từ trường product_name trong snapshot_before. | Tên sản phẩm (product_name) | [Code] |
| Qty | Qty | - | Số lượng sản phẩm trong bảng BEFORE ADDENDUM. | Lấy từ trường product_uom_qty trong snapshot_before. | Số lượng (product_uom_qty) | [Code] |
| Subtotal | Subtotal | - | Thành tiền của sản phẩm trong bảng BEFORE ADDENDUM. | Lấy từ trường price_subtotal trong snapshot_before. | Thành tiền (price_subtotal) | [Code] |
| Product | Product | - | Tên sản phẩm trong bảng AFTER ADDENDUM. | Lấy từ trường product_name trong snapshot_after. | Tên sản phẩm (product_name) | [Code] |
| Qty | Qty | - | Số lượng sản phẩm. | Lấy từ trường sản phẩm (line.product_uom_qty). | Số lượng sản phẩm (line.product_uom_qty) | [Code] |
| Subtotal | Subtotal | - | Thành tiền. | Lấy từ trường thành tiền (line.price_subtotal). | Thành tiền (line.price__subtotal) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Sử dụng bộ dữ liệu mẫu dưới đây để kiểm tra cách hệ thống tính toán và hiển thị các giá trị trong báo cáo Contract Amendment.

Bộ dữ liệu gốc (số liệu minh họa):
- Sản phẩm A: Số lượng cũ là 10, Số lượng mới là 15. Sự thay đổi là 5. Ghi chú là "Tăng số lượng".
- Trước khi sửa đổi: Sản phẩm A có số lượng 10, Thành tiền là 100.
- Sau khi sửa đổi: Sản phẩm A có số lượng 15, Thành tiền là 150.

Bảng so sánh kết quả theo bộ lọc:

| # | Product | Old Qty | New Qty | Change | Note | BEFORE ADDENDUM | AFTER ADDENDUM | Product | Qty | Subtotal | Product | Qty | Subtotal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | 15 | 5 | Tăng số lượng | 10 | 150 | Sản phẩm A | 15 | 150 | Sản phẩm A | 15 | 150 |

Kiểm tra phép tính:
10 + 5 = 15

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột # lấy từ đâu?
Lấy từ chỉ số của vòng lặp dòng sản phẩm. Nguồn: Số thứ tự. Xem mục 7.

#### Cột Product lấy từ đâu?
Lấy từ trường Tên sản phẩm (line.name). Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Old Qty lấy từ đâu?
Lấy từ trường Số lượng cũ (line.old_qty). Nguồn: Số lượng cũ. Xem mục 7.

#### Cột New Qty lấy từ đâu?
Lấy từ trường Số lượng mới (line.new_qty). Nguồn: Số lượng mới. Xem mục 7.

#### Cột Change lấy từ đâu?
Tính bằng cách lấy giá trị qty_delta từ dòng sản phẩm. Nguồn: Sự thay đổi. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
