---
title: [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tạo mẫu thư báo giá và xác nhận đơn hàng cho mặt hàng thép (Trading). Nhân viên kinh doanh sử dụng báo cáo này để gửi cho khách hàng sau khi thương thảo về sản phẩm. Dữ liệu báo cáo được lấy từ các chứng từ đơn hàng.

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
*   Dòng con thuộc loại ghi chú báo giá được lọc theo nội dung.
*   Nội dung của dòng con thuộc loại ghi chú báo giá được hiển thị dựa trên điều kiện nội dung.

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
Báo cáo hiển thị các dòng tổng sau:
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
Báo cáo này hiển thị thông tin chi tiết về báo giá vật liệu thép trong giao dịch thương mại. Người dùng có thể xem báo cáo dưới dạng PDF để gửi cho khách hàng hoặc xem trực tiếp trên hệ thống để kiểm tra thông tin.

#### Các bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Khoảng thời gian: Lọc dữ liệu dựa trên ngày lập báo giá.
- Nhân viên bán hàng: Lọc báo giá theo người phụ trách.
- Trạng thái báo giá: Lọc theo trạng thái hiện tại của báo giá.
- Khách hàng: Lọc báo giá cho từng khách hàng cụ thể.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không áp dụng.
- Dòng phát sinh: Lọc các dòng báo giá trong khoảng thời gian và điều kiện đã chọn.
- Dòng tổng: Tổng hợp các dòng phát sinh theo các tiêu chí lọc.
- Cuối kỳ: Không áp dụng.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu nhanh chóng, hỗ trợ cuộn trang và xem nhanh các thông tin cơ bản.
- In PDF: Định dạng chuẩn để gửi cho khách hàng, hiển thị đầy đủ các cột và thông tin chi tiết của báo giá.
- Xuất Excel: Cho phép tính toán và xử lý dữ liệu sâu hơn trên bảng tính.

Các hình thức xem báo cáo có sự khác biệt về:
- Định dạng số âm: PDF và Excel hiển thị số âm theo quy chuẩn kế toán.
- Cột hiển thị: PDF hiển thị đầy đủ các cột trong báo cáo, trong khi màn hình có thể ẩn bớt các cột ít quan trọng để tối ưu không gian.

#### Bảng cột


#### Ví dụ số liệu minh họa
Bảng sau hiển thị cách trình bày dữ liệu trên báo cáo với các thông số giả định.

| Tên sản phẩm - diễn giải | Số cây/cuộn | Chiều dài (m) | Barem(Kg/cây) | Khối lượng tạm tính (Kg) | Đơn giá (đ/kg) | Thành tiền |
|---|---|---|---|---|---|---|
| Thép cuộn A | 10 | 50 | 500 | 5000 | 10000 | 50000000 |
| Thép cây B | 5 | 6 | 1000 | 5000 | 12000 | 60000000 |

Kiểm tra phép tính:
5000 (Khối lượng tạm tính) * 10000 (Đơn giá) = 50000000 (Thành tiền)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì không có bộ lọc và in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng số dư?
Buyện báo cáo không có dòng số dư vì không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
