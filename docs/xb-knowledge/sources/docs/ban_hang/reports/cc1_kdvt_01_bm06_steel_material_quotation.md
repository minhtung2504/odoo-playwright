---
title: [CC1-KDVT-01-BM06] Steel Material Quotation
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT-01-BM06] Steel Material Quotation

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo [CC1-KDVT-01-BM06] Steel Material Quotation được sử dụng để lập và gửi báo giá cho các loại vật tư thép. Nhân viên kinh doanh sử dụng báo cáo này để trích xuất dữ liệu từ đơn hàng bán hàng, trình bày theo mẫu báo giá chuẩn của công ty.

### Bảng cột
| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| Mã sản phẩm (không hiện) | Product Code | `name` | `line.name` | Mã định danh của sản phẩm | Lấy từ tên của dòng sản phẩm | Tên của dòng (`line.name`) |
| Tên sản phẩm | Product Name | `name` | `line.name` | Tên gọi của sản phẩm | Lấy từ tên của dòng sản phẩm | Tên của dòng (`line.name`) |
| Diễn giải | Description | `name` | `line.name` | Nội dung mô tả chi tiết | Lấy từ tên của dòng sản phẩm | Tên của dòng (`line.name`) |
| Đvt | Unit of Measure | `name` | `line.product_uom.name` | Đơn vị tính của sản phẩm | Lấy từ tên đơn vị đo lường | Tên đơn vị đo lường (`line.product_uom.name`) |
| Barem (Kg/cây) | Barem (Kg/unit) | `secondary_qty` | `line.secondary_qty` | Định mức trọng lượng trên mỗi đơn vị | Lấy từ số lượng phụ | Số lượng phụ (`line.secondary_qty`) |
| Số cây/ bó | Quantity | `product_uom_qty` | `line.product_uom_qty` | Số lượng sản phẩm | Lấy từ số lượng đơn vị đo lường | Số lượng đơn vị đo lường (`line.product_uom_qty`) |
| Khối lượng | Weight | `qty` | `line.product_packaging_qty` | Tổng trọng lượng sản phẩm | Lấy từ số lượng đóng gói sản phẩm | Số lượng đóng gói sản phẩm (`line.product_packaging_qty`) |
| Đơn giá(đ/kg) | Unit Price | `price_unit` | `line.price_unit` | Đơn giá trên mỗi đơn vị | Lấy từ đơn giá sản phẩm | Đơn giá (`line.price_unit`) |
| Thành tiền | Subtotal | `price_subtotal` | `line.price_subtotal` | Tổng tiền của dòng sản phẩm | Lấy từ tổng tiền của dòng sản phẩm | Tổng tiền của dòng sản phẩm (`line.price_subtotal`) |
| Ghi chú | Note | `note` | `data['_object_'].note` | Ghi chú bổ sung | Lấy từ nội dung ghi chú của đơn hàng | Nội dung ghi chú (`data['_object_'].note`) |
| bó/cuộn | Packaging | `packaging_id` | `line.product_packaging_id.qty` | Quy cách đóng gói | Lấy từ số lượng đóng gói sản phẩm | Số lượng đóng gói sản phẩm (`line.product_packaging_id.qty`) |
| cây | Unit | `product_uom` | `line.product_uom.name` | Đơn vị sản phẩm | Lấy từ tên đơn vị đo lường | Tên đơn vị đo lường (`line.product_uom.name`) |
| kg | Weight Unit | `secondary_qty` | `line.secondary_qty` | Đơn vị trọng lượng | Lấy từ số lượng phụ | Số lượng phụ (`line.secondary_qty`) |
| Cộng | Total | `amount_untaxed` | `data['_object_'].amount_untaxed` | Tổng tiền chưa thuế | Lấy từ tổng tiền chưa thuế của đơn hàng | Tổng tiền chưa thuế (`data['_object_'].amount_untaxed`) |
| VAT | Tax | `amount_tax` | `data['_object_'].amount_tax` | Thuế GTGT | Lấy từ số tiền thuế của đơn hàng | Số tiền thuế (`data['_object_'].amount_tax`) |
| Tổng cộng | Total Amount | `amount_total` | `data['_object_'].amount_total` | Tổng tiền thanh toán | Lấy từ tổng tiền của đơn hàng | Tổng tiền (`data['_object_'].amount_total`) |

> **Lưu ý:** Các cột hiển thị trong báo cáo được lấy từ dữ liệu của đơn hàng bán hàng.

### So sánh các phương thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dựa trên cấu hình hiển thị của hệ thống.
- In PDF: Xuất báo cáo theo mẫu mẫu in `CC1-KDVT-01-BM06`. Định dạng văn bản và bảng biểu tuân thủ theo mẫu chuẩn.
- Xuất Excel: Xuất dữ liệu ra file `.xlsx`. Các cột và dòng được giữ nguyên cấu trúc như mẫu báo giá nhưng định dạng ô và công thức tính toán được chuyển đổi sang định dạng Excel.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu tmp_cc1_bao_gia_vat_tu_thep.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu nào được đưa vào báo cáo:

*   Báo cáo được trích xuất từ Đơn hàng.
*   Hệ thống duyệt qua danh sách các dòng trong đơn hàng để sinh ra các dòng hiển thị trên báo cáo.
*   Các dòng có loại hiển thị là phần mục (line_section) hoặc ghi chú (line_note) sẽ bị ẩn khỏi báo cáo.
*   Các dòng không thuộc loại ghi chú hoặc phần mục sẽ được hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và ô gộp tại các vị trí sau:
- Thông tin chung: Bao gồm tên báo cáo, địa điểm, ngày lập, tiêu đề "THƯ BÁO GIÁ" và mục "Kính gửi".
- Thông tin công trình: Hiển thị nội dung tại mục "Công trình".
- Thông tin đơn vị: Hiển thị các thông tin về Công ty (Tên, Địa chỉ, Số điện thoại, Fax, Website, Email).
- Thông tin dự án: Hiển thị tên dự án và bộ phận bán hàng.
- Thông tin hiệu lực và giao hàng: Bao gồm Hiệu lực báo giá, Tiến độ và ngày giao hàng, Nơi giao hàng, Thanh toán và Liên hệ đặt hàng.
- Xác nhận: Mục "XÁC NHẬN CỦA BÊN MUA".

#### Phần thân
Phần thân báo cáo hiển thị danh sách sản phẩm dựa trên vòng lặp dòng của đơn hàng. Các dòng được hiển thị theo thứ tự chứng từ được chọn.
- Nhóm sản phẩm: Hiển thị các cột thông tin bao gồm: Mã sản phẩm, Tên sản phẩm, Diễn giải, Đvt, Barem (Kg/cây), Số cây/ bó, Khối lượng, Đơn giá(đ/kg), Thành tiền và Ghi chú.
- Điều kiện hiển thị:
  - Chỉ hiển thị các dòng có loại hiển thị không phải là `line_section` hoặc `line_note`.
  - Các dòng thuộc loại `line_section` hoặc `line_note` sẽ bị ẩn khỏi danh sách sản phẩm.

#### Phần cuối
Báo cáo hiển thị các dòng tổng và thông tin bổ sung:
- Tổng cộng: Hiển thị tổng số lượng, tổng khối lượng và tổng thành tiền.
- Thuế và Tổng cộng: Hiển thị giá trị VAT và Tổng cộng.
- Ghi chú bổ sung: Hiển thị nội dung tại mục "Ghi chú" của đơn hàng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã sản phẩm | - | `line.name or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Ví dụ
Ví dụ số liệu minh họa cho báo cáo báo giá vật liệu thép.

| Mã sản phẩm |
|---|
| SP001 |
| SP002 |
| SP003 |

Phép tính kiểm tra:
Số lượng (SP001) + Số lượng (SP002) = Số lượng (SP003)
Số liệu minh họa: 1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
