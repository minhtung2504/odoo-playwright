---
title: [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tạo mẫu thư báo giá và xác nhận đơn hàng cho mặt hàng thép (Trading). Nhân viên kinh doanh sử dụng báo cáo này để gửi cho khách hàng nhằm cung cấp thông tin chi tiết về sản phẩm và các điều kiện thương mại. Dữ liệu báo cáo được lấy từ chứng từ Đơn hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_bao_gia_thep_trading.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ đơn hàng.
*   Mỗi chứng từ được chọn ra các dòng sản phẩm trong đơn hàng.
*   Dòng nội dung ghi chú được hiển thị dựa trên điều kiện nội dung.
*   Các dòng sản phẩm được lọc theo điều kiện nội dung.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm tiêu đề THƯ BÁO GIÁ & XÁC NHẬN ĐƠN HÀNG, thông tin Kính gửi:, và các hàng tiêu đề cột gồm: Tên sản phẩm - diễn giải, Số cây/cuộn, Chiều dài (m), Barem(Kg/cây), Khối lượng tạm tính (Kg), Đơn giá (đ/kg), Thành tiền, Ghi chú.

Phần thân
Báo cáo hiển thị các dòng từ danh sách sản phẩm trong đơn hàng. Các cột hiển thị bao gồm:
- Tên sản phẩm - diễn giải
- Số cây/cuộn
- Chiều dài (m)
- Barem(Kg/cây)
- Khối lượng tạm tính (Kg)
- Đơn giá (đ/kg)
- Thành tiền
- Ghi chú

Ngoài ra, báo cáo hiển thị các dòng ghi chú bổ sung dựa trên điều kiện nội dung ghi chú. Các cột hiển thị bao gồm:
- [?]
- [?]

Phần cuối
Báo cáo hiển thị các dòng tổng kết bao gồm:
- Tổng Cộng (Chưa VAT)
- Thuế VAT
- Tổng Cộng (Bao gồm VAT)

Báo cáo kết thúc với các phần xác nhận: XÁC NHẬN CỦA BÊN MUA và XÁC NHẬN CỦA BÊN BÁN.

Thứ tự các dòng hiển thị tuân theo thứ tự của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên sản phẩm - diễn giải | - | `line.product_template_id.name or ''` | [?] | [?] | [?] | [?] |
| Tên sản phẩm - diễn giải | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Số cây/cuộn | - | `line.secondary_qty if line.use_secondary_unit else ''` | [?] | [?] | [?] | [?] |
| Chiều dài (m) | - | `line.product_template_id.length if line.product_template_id.length > 0 else ''` | [?] | [?] | [?] | [?] |
| Barem(Kg/cây) | - | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else '-'` | [?] | [?] | [?] | [?] |
| Khối lượng tạm tính (Kg) | - | `line.product_uom_qty or ''` | [?] | [?] | [?] | [?] |
| Đơn giá (đ/kg) | - | `line.price_unit or '-'` | [?] | [?] | [?] | [?] |
| Thành tiền | - | `line.price_subtotal or ''` | [?] | [?] | [?] | [?] |
| Ghi chú | - | `line.note or ''` | [?] | [?] | [?] | [?] |
| (cột 2) | - | `line.note_type_id.name or ''` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.content or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo báo giá thép cho phép xem danh sách các sản phẩm kèm theo thông tin chi tiết về quy cách và đơn giá.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Kho thời gian: Lọc dữ liệu trong khoảng thời gian chọn.
- Kho hàng: Lọc dữ liệu theo kho hàng cụ thể.
- Nhân viên bán hàng: Lọc dữ liệu theo nhân viên phụ trách.
- Trạng thái: Lọc dữ liệu theo trạng thái báo giá.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các dòng báo giá trong khoảng thời gian và điều kiện chọn.
- Dòng tổng: Tổng hợp các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không thay đổi.

#### Bảng cột


#### So sánh cách xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dưới dạng lưới, hỗ trợ cuộn trang và xem nhanh.
- In PDF: Định dạng cố định cho việc in ấn, hiển thị đầy đủ các cột và dòng tổng.
- Xuất Excel: Xuất toàn bộ dữ liệu báo cáo ra file Excel để xử lý dữ liệu rời.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Tên sản phẩm - diễn giá | Số cây/cuộn | Chiều dài (m) | Barem(Kg/cây) | Khối lượng tạm tính (Kg) | Đơn giá (đ/kg) | Thành tiền |
|---|---|---|---|---|---|---|
| Thép cuộn A | 10 | 50 | 500 | 5000 | 15000 | 75000000 |
| Thép cuộn B | 5 | 60 | 600 | 3000 | 16000 | 48000000 |

Phép tính kiểm tra: 5000 * 15000 = 75000000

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
