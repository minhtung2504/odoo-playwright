---
title: [CC1-KDVT-01-BM08] Other Material Quotation
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:report_cc1_sale_quotation
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT-01-BM08] Other Material Quotation

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để lập và gửi báo giá cho các loại vật tư khác. Nhân viên bán hàng sử dụng báo cáo này để trích xuất thông tin từ đơn hàng bán hàng (Sale Order).

### Báo cáo dùng để làm gì
Báo cáo dùng để tạo mẫu báo giá vật tư khác (Other Material Quotation) phục vụ cho việc gửi tới khách hàng. Nhân viên bán hàng sử dụng báo cáo này để tổng hợp thông tin sản phẩm, đơn giá và khối lượng từ các dòng sản phẩm trong đơn hàng bán hàng. Dữ liệu được lấy từ các chứng từ đơn hàng bán hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu cc1_sale_order_quotation.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ đơn hàng.
*   Mỗi chứng từ được chọn ra các dòng sản phẩm tương ứng.
*   Dòng con có loại hiển thị là phần mục hoặc ghi chú sẽ bị ẩn.
*   Dòng con không có hình ảnh sản phẩm sẽ bị ẩn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề, các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị bao gồm:
- Nhãn tĩnh: .................., Ngày ... tháng ... năm 20......, THƯ BÁO GIÁ, STT, Mã sản phẩm, Tên sản phẩm, Diễn giải, Qui cách & Thương hiệu, Đơn vị, Đơn giá(VNĐ), Khối lượng, Thành tiền(VNĐ), Ghi chú, Tổng giá trị, *Ghi chú:, Liên hệ đặt hàng:, XÁC NHẬN CỦA BÊN MUA.
- Các nhóm tiêu đề gộp:
    - Nhóm thông tin đơn vị (bao gồm địa chỉ, điện thoại, fax, website, email).
    - Nhóm thông tin dự án và đội nhóm.
    - Nhóm thông tin sản phẩm (bao gồm mã sản phẩm, tên sản phẩm, quy cách, đơn vị, đơn giá, khối lượng, thành tiền).
    - Nhóm thông tin tổng hợp (bao gồm tổng giá trị và các ghi chú bổ sung).

Phần thân của báo cáo được sinh ra từ vòng lặp các dòng sản phẩm trong đơn hàng. Báo cáo hiển thị các dòng dựa trên các điều kiện sau:
- Hiển thị dòng sản phẩm khi loại hiển thị không phải là ghi chú hoặc phân đoạn và sản phẩm có hình ảnh.
- Hiển thị dòng sản phẩm khi loại hiển thị không phải là ghi chú hoặc phân đoạn và sản phẩm có hình ảnh kích thước 512.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự của chứng từ được chọn.

Số lượng cột hiển thị trong báo cáo là 11 cột.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `line.name` | Số thứ tự của dòng sản phẩm | Lấy từ trường tên dòng (line.name) | Tên dòng (line.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Sử dụng bộ dữ liệu mẫu dưới đây để kiểm tra cách hệ thống tính toán và hiển thị các dòng trong báo cáo.

Dữ liệu gốc:
- Dòng 1: Sản phẩm A, Số thứ tự 1
- Dòng 2: Sản phẩm B, Số thứ tự 2

Thay đổi kết quả theo bộ lọc:

| STT | Sản phẩm A | Sản phẩm B |
|---|---|---|
| 1 | - | - |
| 2 | - | - |

Kiểm tra phép tính:
1 + 1 = 2 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ trường tên dòng (line.name). Nguồn: Tên dòng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
