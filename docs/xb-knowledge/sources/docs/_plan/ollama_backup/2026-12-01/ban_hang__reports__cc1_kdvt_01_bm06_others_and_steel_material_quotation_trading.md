---
title: [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập mẫu báo giá cho các loại vật tư thép và các loại vật tư khác trong hoạt động thương mại. Nhân viên kinh doanh sử dụng báo cáo này để gửi cho khách hàng. Dữ liệu báo cáo được lấy từ chứng từ Đơn bán hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_cc1_bao_gia_vat_tu_thep_va_khac_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ Đơn bán hàng.
*   Mỗi đơn bán hàng được chọn sẽ sinh ra các dòng tương ứng với các dòng sản phẩm trong đơn hàng đó.
*   Các dòng có loại hiển thị là phần mục hoặc ghi chú sẽ bị ẩn khỏi báo cáo.
*   Các dòng sản phẩm không phải loại ghi chú hoặc phần mục sẽ được lọc và hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các thông tin bao gồm:
- CC1-KDVT-01-BM06, TP.HCM, ngày …. tháng …. năm 20….., THƯ BÁO GIÁ
- Kính gửi:
- Công trình:
- Mã sản phẩm, Tên sản phẩm, Diễn giải, Đvt, Barem (Kg/cây), Số cây/ bó, Khối lượng, Đơn giá(đ/kg), Thành tiền, Ghi chú, bó/cuộn, cây, kg
- Cộng, VAT, Tổng cộng
- Tiêu chuẩn: Theo tiêu chuẩn của Nhà Sản Xuất.
- Phương thức giao nhận: + Bên mua thông báo kế hoạch nhận hàng trước 01-03 ngày., + Thép cuộn: Trọng lượng theo phiếu cân của nhà sản xuất., + Thép cây: Trọng lượng theo barem quốc tế công bố của nhà sản xuất.
- Hiệu lực báo giá:
- Tiến độ và ngày giao hàng: Theo thỏa thuận và Bên bán sẽ thông báo chi tiết cho Bên mua.
- Nơi giao hàng:
- Thanh toán:
- Liên hệ đặt hàng:
- XÁC NHẬN CỦA BÊN MUA

#### Phần thân
Phần thân báo cáo hiển thị các dòng sản phẩm dựa trên vòng lặp qua các dòng của đơn hàng. Báo cáo hiển thị 12 cột dữ liệu:
1. Mã sản phẩm
2. Tên sản phẩm
3. Diễn giải
4. Đvt
5. Barem (Kg/cây)
6. Số cây/ bó
7. Khối lượng
8. Đơn giá(đ/kg)
9. Thành tiền
10. Ghi chú
11. bó/cuộn
12. cây
13. kg

Các dòng được hiển thị theo thứ tự chứng từ được chọn. Hệ thống loại bỏ các dòng thuộc loại ghi chú hoặc phân đoạn để chỉ hiển thị các dòng sản phẩm thực tế.

#### Phần cuối
Báo cáo bao gồm các dòng tổng sau:
- Cộng
- VAT
- Tổng cộng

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

Kiểm tra phép tính:
Số lượng sản phẩm (3) = SP001 + SP002 + SP003.

> **Lưu ý:** Các thông tin về ý nghĩa, cách tính và nguồn của cột Mã sản phẩm chưa xác định [?].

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
