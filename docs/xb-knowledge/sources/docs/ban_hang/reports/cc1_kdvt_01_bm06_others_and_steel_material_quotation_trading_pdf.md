---
title: [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập mẫu báo giá cho các loại vật tư thép và các sản phẩm khác trong hoạt động thương mại. Nhân viên bán hàng sử dụng báo cáo này để gửi cho khách hàng nhằm cung cấp thông tin về giá cả, quy cách và điều kiện giao nhận hàng hóa. Dữ liệu báo cáo được trích xuất từ các dòng sản phẩm trong đơn hàng bán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_cc1_bao_gia_vat_tu_thep_va_khac_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ Đơn bán.
*   Hệ thống thực hiện vòng lặp qua các dòng của đơn bán để sinh ra các dòng dữ liệu trên báo cáo.
*   Các dòng có loại hiển thị là `line_section` hoặc `line_note` bị ẩn khỏi báo cáo.
*   Các dòng không thuộc loại `line_note` và `line_section` được lọc để hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm các thông tin:
*   CC1-KDVT-01-BM06
*   TP.HCM, ngày …. tháng …. năm 20…..
*   THƯ BÁO GIÁ
*   Kính gửi:
*   Công trình:
*   Mã sản phẩm
*   Tên sản phẩm
*   Diễn giải
*   Đvt
*   Barem (Kg/cây)
*   Số cây/ bó
*   Khối lượng
*   Đơn giá(đ/kg)
*   Thành tiền
*   Ghi chú
*   bó/cuộn
*   cây
*   kg
*   Cộng
*   VAT
*   Tổng cộng
*   Tiêu chuẩn:
*   Theo tiêu chuẩn của Nhà Sản Xuất.
*   Phương thức giao nhận:
*   + Bên mua thông báo kế hoạch nhận hàng trước 01-03 ngày.
*   + Thép cuộn: Trọng lượng theo phiếu cân của nhà sản xuất.
*   + Thép cây: Trọng lượng theo barem quốc tế công bố của nhà sản xuất.
*   Hiệu lực báo giá:
*   Tiến độ và ngày giao hàng:
*   Theo thỏa thuận và Bên bán sẽ thông báo chi tiết cho Bên mua.
*   Nơi giao hàng:
*   Thanh toán:
*   Liên hệ đặt hàng:
*   XÁC NHẬN CỦA BÊN MUA

Các hàng tiêu đề cột và ô gộp được thiết lập dựa trên các nhãn tĩnh và cấu trúc mẫu báo cáo.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng sản phẩm từ đơn hàng.
*   Số cột: 13 cột.
*   Các nhóm tiêu đề gộp: Không có nhóm tiêu đề gộp.

Các dòng dữ liệu được hiển thị theo thứ tự chứng từ được chọn. Hệ thống kiểm tra điều kiện hiển thị để loại bỏ các dòng ghi chú hoặc phân đoạn nếu không cần thiết:
*   Chỉ hiển thị các dòng không phải là dòng ghi chú hoặc dòng phân đoạn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã sản phẩm | - | `line.name or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Mã sản phẩm |
|---|
| SP001 |
| SP002 |
| SP003 |

Phép tính kiểm tra:
Số lượng (SP001) + Số lượng (SP002) = Tổng số lượng (SP003)

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa. Do dữ kiện chưa xác định [?], các thông tin về ý nghĩa, cách tính và nguồn của cột Mã sản phẩm chưa được mô tả.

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
