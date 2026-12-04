---
title: CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:action_print_cc1_picking_qweb
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để làm biên bản giao nhận hàng hóa giữa các bên liên quan. Nhân viên kho và bộ phận sản xuất sử dụng báo cáo này để xác nhận việc bàn giao và tiếp nhận hàng hóa thực tế. Dữ liệu báo cáo được lấy từ các chứng từ xuất nhập kho và các thông tin liên quan đến đối tác giao nhận.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-pdf (kiểu báo cáo qweb-pdf). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu được lấy từ các chứng từ loại Phiếu xuất kho.
*   Hệ thống lấy các dòng dữ liệu từ danh sách các dòng chuyển kho không kèm gói hàng [?].
*   Dữ liệu hiển thị bao gồm thông tin sản phẩm, số lượng, đơn vị tính và các thông tin liên quan đến đối tác vận chuyển, bên giao và bên nhận.
*   Các dòng dữ liệu được lọc dựa trên danh sách các chứng từ được chọn trong báo cáo.
*   Dữ liệu được lấy từ các trường thông tin của chứng từ như ngày thực hiện, tên chứng từ, đối tác liên quan và các thông tin bổ sung từ đơn bán hàng hoặc đơn mua hàng nếu có.
*   Các dòng không thuộc danh sách chuyển kho không kèm gói hàng sẽ bị loại bỏ khỏi danh sách hiển thị của bảng hàng hóa.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Biên bản giao nhận hàng hóa được thiết kế để hiển thị thông tin chi tiết về việc bàn giao hàng hóa giữa các bên liên quan.

#### Khối thông tin chung
Báo cáo bắt đầu bằng các thông tin định danh và thông tin liên hệ của các bên:
*   Đại diện bên vận chuyển: Hiển thị tên, chức vụ và số điện thoại của người đại diện đơn vị vận chuyển.
*   Đại diện bên giao: Hiển thị thông tin người đại diện bên giao hàng.
*   Đại diện bên nhận: Hiển thị thông tin người đại diện bên nhận hàng.

#### Khối nội dung chính
Phần nội dung chính của báo cáo bao gồm các thông tin về chứng từ và danh mục hàng hóa:
*   Thông tin chứng từ: Hiển thị tên chứng từ, ngày lập, và các thông tin liên quan đến đơn hàng hoặc đơn mua hàng.
*   Danh mục hàng hóa: Hiển thị danh sách hàng hóa bao gồm:
    *   Số thứ tự (STT)
    *   Chủng loại hàng hóa
    *   Số lượng
    *   Đơn vị tính (ĐVT)
    *   Ghi chú
*   Tổng cộng: Dòng tổng cộng nằm ở cuối danh sách hàng hóa để hiển thị tổng số lượng của các mặt hàng.

#### Thứ tự sắp xếp
Các dòng dữ liệu trong báo cáo được sắp xếp theo trường Số thứ tự (STT).

#### Các mục bổ sung
Báo cáo bao gồm các mục cố định để xác nhận chất lượng và quy trình:
*   Giấy chứng nhận chất lượng sản phẩm
*   Giấy chứng nhận xuất xưởng
*   Biên bản giao nhận
*   Phiếu cân

> **Lưu ý:** Các mục bổ sung này được hiển thị cố định trong báo cáo để phục vụ việc kiểm tra và xác nhận tại thời điểm giao nhận.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-esc=stt ; t-value=stt+1` | Số thứ tự của dòng hàng hóa. | Lấy giá trị biến stt cộng thêm 1. | Số thứ tự (stt) | [Code] |
| Chủng loại hàng hóa | Chủng loại hàng hóa | `t-field=line.product_id.display_name` | Tên loại hàng hóa được giao. | Lấy từ trường hiển thị của sản phẩm. | Tên hiển thị sản phẩm (product_id.display_name) | [Code] |
| Số lượng | Số lượng | `t-field=line.product_uom_qty` | Số lượng hàng hóa giao. | Lấy từ trường số lượng sản phẩm. | Số lượng sản phẩm (product_uom_qty) | [Code] |
| ĐVT | ĐVT | `t-field=line.product_uom` | Đơn vị tính của hàng hóa. | Lấy từ trường đơn vị tính. | Đơn vị tính (product_uom) | [Code] |
| Ghi chú | Ghi chú | - | Nội dung ghi chú cho hàng hóa. | Lấy từ trường ghi chú. | Chưa xác định [?] | [?] |
| Tổng cộng | Tổng cộng | - | [?] | Tính tổng từ trường product_uom_qty của các dòng sản phẩm. | Tổng cộng (total) | [Code] |
| STT | STT | `1` | [?] | Tăng dần từ 1 cho mỗi dòng sản phẩm. | STT (stt) | [Code] |
| Tên chứng từ | Tên chứng từ | `Giấy chứng nhận chất lượng sản phẩm` | [?] | Lấy từ danh sách cố định trong mẫu in. | Tên chứng từ (Giấy chứng nhận chất lượng sản phẩm, Giấy chứng nhận xuất xưởng, Biên bản giao nhận, Phiếu cân) | [Code] |
| Đã bàn giao | Đã bàn giao | - | [?] | Chưa xác định [?] | Đã bàn giao | [?] |
| Ghi chú | Ghi chú | - | [?] | Lấy từ trường Ghi chú của chứng từ. | Ghi chú | [Code] |
| ĐẠI DIỆN BÊN VẬN CHUYỂN | ĐẠI DIỆN BÊN VẬN CHUYỂN | - | [?] | Lấy tên đại diện từ trường delivery_rep.name hoặc delivery_rep.represent tùy theo loại đối tác. | Đại diện bên vận chuyển (delivery_rep.name) | [Code] |
| ĐẠI DIỆN BÊN GIAO | ĐẠI DIỆN BÊN GIAO | - | [?] | Lấy tên đại diện từ trường received_rep.name hoặc received_rep.represent tùy theo loại đối tác. | Đại diện bên giao (received_rep.name) | [Code] |
| ĐẠI DIỆN BÊN NHẬN | ĐẠI DIỆN BÊN NHẬN | - | [?] | Lấy tên đại diện từ trường received_rep.name hoặc received_rep.represent tùy theo loại đối tác. | Đại diện bên nhận (received_rep.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Ghi chú |
|---|---|---|---|---|
| 1 | Máy tính xách tay | 10 | Cái | Giao đủ số lượng |
| 2 | Chuột máy tính | 10 | Cái | Giao đủ số lượng |
| **Tổng cộng** | | **20** | | |

Kiểm tra phép tính:
10 + 10 = 20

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
Lấy từ trường hiển thị của sản phẩm. Nguồn: Tên hiển thị sản phẩm. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường số lượng sản phẩm. Nguồn: Số lượng sản phẩm. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường đơn vị tính. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Ghi chú lấy từ đâu?
Lấy từ trường ghi chú. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Bản báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
