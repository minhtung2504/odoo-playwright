---
title: [CC1-KDVT-01-BM06] Steel Material Quotation
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT-01-BM06] Steel Material Quotation

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập báo giá vật tư thép cho khách hàng. Nhân viên kinh doanh sử dụng báo cáo này để trích xuất dữ liệu từ đơn hàng bán hàng. Báo cáo lấy số liệu từ các dòng sản phẩm trong đơn hàng bán hàng.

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

*   Báo cáo được in từ chứng từ Đơn bán.
*   Mỗi đơn bán được chọn sẽ sinh ra các dòng dựa trên vòng lặp qua các dòng của đơn bán.
*   Hệ thống ẩn các dòng có loại hiển thị là phần mục hoặc ghi chú.
*   Các dòng không phải loại ghi chú hoặc phần mục sẽ được hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và ô gộp tại các vị trí sau:
- Thông tin đơn vị: Hiển thị tên công ty (viết hoa), địa chỉ, số điện thoại và email.
- Thông tin báo giá: Hiển thị mã dự án, tên dự án, tên bộ phận bán hàng và thông tin liên hệ đặt hàng.
- Thông tin hiệu lực và giao hàng: Hiển thị hiệu lực báo giá, tiến độ và ngày giao hàng, nơi giao hàng và phương thức thanh toán.
- Thông tin xác nhận: Khu vực dành cho xác nhận của bên mua.

#### Phần thân
Phần thân báo cáo hiển thị danh sách sản phẩm dựa trên các dòng trong đơn hàng. Hệ thống lọc bỏ các dòng thuộc loại ghi chú hoặc phân đoạn để chỉ hiển thị các dòng sản phẩm thực tế.
- Số cột: 12 cột.
- Nhóm tiêu đề gộp: Các cột được nhóm theo các tiêu đề: Mã sản phẩm, Tên sản phẩm, Diễn giải, Đvt, Barem (Kg/cây), Số cây/ bó, Khối lượng, Đơn giá(đ/kg), Thành tiền, Ghi chú, bó/cuộn, cây, kg.
- Thứ tự dòng: Các dòng hiển thị theo thứ tự của chứng từ được chọn.

#### Phần cuối
Báo cáo hiển thị các dòng tổng sau:
- Cộng: Tổng khối lượng.
- VAT: Thuế giá trị gia tăng.
- Tổng cộng: Tổng số tiền cuối cùng.
- Ghi chú: Hiển thị nội dung ghi chú của đơn hàng.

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
*Lưu ý: Do dữ kiện chưa xác định các trường dữ liệu và cách tính cho báo cáo này, các giá trị và phép tính trên chỉ mang tính chất minh họa cấu trúc bảng.*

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
