---
title: CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:action_print_cc1_picking_qweb
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập Biên bản giao nhận hàng hóa giữa các bên liên quan trong quy trình kho và sản xuất. Nhân viên kho hoặc quản lý kho sử dụng báo cáo này để xác nhận việc bàn giao hàng hóa thực tế. Dữ liệu báo cáo được lấy từ các chứng từ xuất kho và nhập kho.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ loại Phiếu xuất kho.

*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các dòng hàng hóa liên quan (`move_ids_without_package`).
*   Các dòng con được lọc và hiển thị dựa trên danh sách sản phẩm và số lượng trong chứng từ.
*   Các thông tin về đại diện bên vận chuyển, bên giao và bên nhận chỉ hiển thị khi có dữ liệu tương ứng trong hệ thống.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề và ô gộp sau:
- Thông tin đơn vị vận chuyển: Gồm các trường Đại diện bên vận chuyển, Đại diện bên giao, Đại diện bên nhận.
- Thông tin đơn vị nhận: Gồm các trường Tên đơn vị nhận, Đại diện đơn vị nhận, Số điện thoại, Email.
- Thông tin đơn vị giao: Gồm các trường Tên đơn vị giao, Đại diện đơn vị giao, Số điện thoại, Email.
- Bảng danh mục chứng từ: Gồm các hàng cố định:
  1. Giấy chứng nhận chất lượng sản phẩm
  2. Giấy chứng nhận xuất xưởng
  3. Biên bản giao nhận
  4. Phiếu cân
  5. (Trống)
  6. (Trống)

Phần thân
Báo cáo hiển thị danh sách hàng hóa dựa trên dữ liệu từ chứng từ được chọn.
- Số lượng cột: 6 cột.
- Các nhóm tiêu đề gộp:
  - Nhóm hàng hóa: Gồm các cột STT, Chủng loại hàng hóa, Số lượng, ĐVT, Ghi chú, Tổng cộng.
- Thứ tự dòng: Theo thứ tự chứng từ được chọn.

Phần cuối
Báo cáo hiển thị dòng tổng cho nhóm hàng hóa.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-esc=stt ; t-value=stt+1` | Số thứ tự của dòng hàng hóa. | Lấy giá trị biến stt cộng thêm 1. | Số thứ tự (stt) | [Code] |
| Chủng loại hàng hóa | Chủng loại hàng hóa | `t-field=line.product_id.display_name` | Tên của sản phẩm hoặc hàng hóa. | Lấy từ trường display_name của sản phẩm. | Tên hiển thị của sản phẩm (product_id.display_name) | [Code] |
| Số lượng | Số lượng | `t-field=line.product_uom_qty` | Số lượng hàng hóa thực tế. | Lấy từ trường product_uom_qty. | Số lượng (product_uom_qty) | [Code] |
| ĐVT | ĐVT | `t-field=line.product_uom` | Đơn vị tính của hàng hóa. | Lấy từ trường product_uom. | Đơn vị tính (product_uom) | [Code] |
| Ghi chú | Ghi chú | - | Cho biết nội dung ghi chú của từng dòng hàng hóa. | Lấy từ trường Ghi chú trên dòng hàng hóa. | Ghi chú (line.product_uom.description) | [?] |
| Tổng cộng | Tổng cộng | - | Cho biết tổng số lượng hàng hóa. | Tính tổng cộng cho các dòng hàng hóa. | Tổng cộng (total) | [Code] |
| STT | STT | `1` | Cho biết số thứ tự của dòng hàng hóa. | Tính bằng cách lấy số thứ tự cộng thêm 1. | Số thứ tự (stt+1) | [Code] |
| Tên chứng từ | Tên chứng từ | `Giấy chứng nhận chất lượng sản phẩm` | Cho biết tên loại chứng từ đi kèm. | Lấy từ danh sách cố định trong mẫu in. | Tên chứng từ (Giấy chứng nhận chất lượng sản phẩm) | [Code] |
| Đã bàn giao | Đã bàn giao | - | Cho biết trạng thái bàn giao của các loại giấy tờ kèm theo. | Lấy từ dữ liệu mẫu in của bảng giấy tờ kèm theo. | Trạng thái bàn giao (t-esc) | [Code] |
| Ghi chú | Ghi chú | - | Cho biết nội dung ghi chú của hàng hóa. | Lấy từ trường Ghi chú trên dòng hàng hóa. | Ghi chú (t-field) | [Code] |
| ĐẠI DIỆN BÊN VẬN CHUYỂN | ĐẠI DIỆN BÊN VẬN CHUYỂN | - | Cho biết thông tin đại diện bên vận chuyển. | Lấy từ trường tên, chức vụ, số điện thoại, email của đại diện bên vận chuyển. | Đại diện bên vận chuyển (delivery_rep) | [Code] |
| ĐẠI DIỆN BÊN GIAO | ĐẠI DIỆN BÊN GIAO | - | Cho biết thông tin đại diện bên giao. | Lấy từ trường tên, chức vụ, số điện thoại, email của đại diện bên giao. | Đại diện bên giao (received_rep) | [Code] |
| ĐẠI DIỆN BÊN NHẬN | ĐẠI DIỆN BÊN NHẬN | - | Cho biết tên đại diện bên nhận hàng. | Lấy tên đại diện từ trường đại diện hoặc tên nếu không phải là công ty. | Tên đại diện của người nhận (received_rep.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Ghi chú |
|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | Cái | Giao đủ |
| 2 | Sản phẩm B | 5 | Cái | Giao thiếu |
| 3 | Tổng cộng | 15 | - | - |

Phép tính kiểm tra: 10 + 5 = 15

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị biến stt cộng thêm 1. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Chủng loại hàng hóa lấy từ đâu?
Lấy từ trường display_name của sản phẩm. Nguồn: Tên hiển thị của sản phẩm. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường product_uom_qty. Nguồn: Số lượng. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường product_uom. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Ghi chú lấy từ đâu?
Lấy từ trường Ghi chú trên dòng hàng hóa. Nguồn: Ghi chú. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Bản báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
