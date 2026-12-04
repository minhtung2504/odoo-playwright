---
title: [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập mẫu báo giá cho các mặt hàng thép và các loại vật tư khác trong hoạt động thương mại. Nhân viên bán hàng sử dụng báo cáo này để gửi cho khách hàng dựa trên dữ liệu từ đơn hàng bán. Báo cáo lấy số liệu từ chứng từ đơn hàng bán.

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
*   Mỗi đơn bán hàng được chọn sẽ sinh ra các dòng dựa trên danh sách dòng sản phẩm của đơn hàng đó.
*   Hệ thống lọc bỏ các dòng có loại hiển thị là phần mục hoặc ghi chú.
*   Các dòng sản phẩm khác sẽ được hiển thị trên báo cáo.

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
Phần thân báo cáo hiển thị các dòng dữ liệu từ đơn hàng. Báo cáo hiển thị 12 cột dữ liệu bao gồm:
- Mã sản phẩm
- Tên sản phẩm
- Diễn giải
- Đvt
- Barem (Kg/cây)
- Số cây/ bó
- Khối lượng
- Đơn giá(đ/kg)
- Thành tiền
- Ghi chú
- bó/cuộn
- cây
- kg

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã sản phẩm | - | `line.name or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Bộ dữ liệu gốc
| Mã sản phẩm | Số lượng | Đơn giá | Thành tiền |
|---|---|---|---|
| SP001 | 10 | 100 | 1000 |
| SP002 | 5 | 200 | 1000 |

Thay đổi kết quả theo bộ lọc
| Bộ lọc | Mã sản phẩm | Số lượng | Đơn giá | Thành tiền |
|---|---|---|---|---|
| Không chọn lọc | SP001 | 10 | 100 | 1000 |
| Không chọn lọc | SP002 | 5 | 200 | 1000 |
| Chọn SP001 | SP001 | 10 | 100 | 1000 |
| Chọn SP002 | SP002 | 5 | 200 | 1000 |

Kiểm tra phép tính
10 + 100 = 110 (Số lượng + Đơn giá = Thành tiền)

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
