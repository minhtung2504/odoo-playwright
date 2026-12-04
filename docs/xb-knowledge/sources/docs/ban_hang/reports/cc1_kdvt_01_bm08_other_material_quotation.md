---
title: [CC1-KDVT-01-BM08] Other Material Quotation
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:report_cc1_sale_quotation
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT-01-BM08] Other Material Quotation

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để lập và gửi báo giá cho các loại vật tư khác. Nhân viên bán hàng sử dụng báo cáo này để trích xuất dữ liệu từ các đơn hàng bán hàng (Sale Order).

### Báo cáo dùng để làm gì
Báo cáo dùng để tạo mẫu báo giá vật tư khác (Other Material Quotation) phục vụ cho việc gửi cho khách hàng. Nhân viên bán hàng sử dụng báo cáo này để lấy dữ liệu từ các đơn hàng bán hàng.

### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `line.name` | Số thứ tự | Lấy từ tên dòng | Tên dòng (`line.name`) |
| Mã sản phẩm | Mã sản phẩm | `line.product_id.default_code` | Mã định danh sản phẩm | Lấy từ mã mặc định của sản phẩm | Mã mặc định (`product_id.default_code`) |
| Tên sản phẩm | Tên sản phẩm | `line.product_id.name` | Tên gọi của sản phẩm | Lấy từ tên sản phẩm | Tên sản phẩm (`product_id.name`) |
| Diễn giải | Diễn giải | `line.name` | Mô tả chi tiết | Lấy từ tên dòng | Tên dòng (`line.name`) |
| Qui cách & Thương hiệu | Qui cách & Thương hiệu | `line.brand_manufacturer_id.name` | Thông tin thương hiệu | Lấy từ tên nhà sản xuất thương hiệu | Tên nhà sản xuất thương hiệu (`brand_manufacturer_id.name`) |
| Đơn vị | Đơn vị | `line.product_uom.name` | Đơn vị tính | Lấy từ tên đơn vị tính | Tên đơn vị tính (`product_uom.name`) |
| Đơn giá(VNĐ) | Đơn giá(VNĐ) | `line.price_unit` | Giá bán trên một đơn vị | Lấy từ đơn giá | Đơn giá (`line.price_unit`) |
| Khối lượng | Khối lượng | `line.product_uom_qty` | Số lượng đặt hàng | Lấy từ số lượng đơn vị tính | Số lượng đơn vị tính (`line.product_uom_qty`) |
| Thành tiền(VNĐ) | Thành tiên(VNĐ) | `line.price_subtotal` | Thành tiền | Lấy từ tổng tiền dòng | Tổng tiền dòng (`line.price_subtotal`) |
| Ghi chú | Ghi chú | `line.name` | Ghi chú bổ sung | Lấy từ tên dòng | Tên dòng (`line.name`) |
| Tổng giá trị | Tổng giá trị | `data._object_.amount_untaxed` | Tổng giá trị chưa thuế | Lấy từ tổng tiền chưa thuế của đơn hàng | Tổng tiền chưa thuế (`amount_untaxed`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu cc1_sale_order_quotation.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ đơn bán hàng.
*   Mỗi chứng từ được chọn ra các dòng sản phẩm thuộc đơn hàng đó.
*   Dòng con có loại hiển thị là phần mục hoặc ghi chú sẽ bị ẩn.
*   Dòng con không có hình ảnh sản phẩm (kích thước 128) và không phải loại hiển thị phần mục hoặc ghi chú sẽ bị ẩn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề, các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị bao gồm:
- Thông tin chung: ..., Ngày ... tháng ... năm 20......, THƯ BÁO GIÁ.
- Các nhóm tiêu đề gộp: STT, Mã sản phẩm, Tên sản phẩm, Diễn giải, Qui cách & Thương hiệu, Đơn vị, Đơn giá(VNĐ), Khối lượng, Thành tiền(VNĐ), Ghi chú, Tổng giá trị.
- Các thông tin bổ sung: *Ghi chú:, Liên hệ đặt hàng:, XÁC NHẬN CỦA BÊN MUA.

Phần thân của báo cáo được sinh ra từ vòng lặp các dòng sản phẩm trong đơn hàng. Báo cáo hiển thị các dòng dựa trên thứ tự chứng từ được chọn. Các loại dòng được xử lý như sau:
- Dòng sản phẩm: Hiển thị khi dòng không phải là dòng ghi chú hoặc dòng phân đoạn và không có hình ảnh sản phẩm (128x128).
- Dòng sản phẩm có hình ảnh: Hiển thị khi dòng không phải là dòng ghi chú hoặc dòng phân đoạn và có hình ảnh sản phẩm (512x512).
- Dòng phân đoạn: Hiển thị khi dòng có loại hiển thị là `line_section`.
- Dòng ghi chú: Hiển thị khi dòng có loại hiển thị là `line_note`.

Phần cuối của báo cáo hiển thị các thông tin tổng hợp và xác nhận.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `line.name` | Số thứ tự của dòng sản phẩm | Lấy từ trường tên dòng (line.name) | Số của dòng (line.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Sử dụng bộ dữ liệu sau để minh họa cách hiển thị và tính toán trên báo cáo. Các số liệu là số liệu minh họa.

| STT | Số của dòng (line.name) |
|---|---|
| 1 | Sản phẩm A |
| 2 | Sản phẩm B |
| 3 | Sản phẩm C |

Phép tính kiểm tra: 1 + 1 = 2 (Số thứ tự của dòng sản phẩm tăng dần từ 1).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ trường tên dòng (line.name). Nguồn: Số của dòng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
