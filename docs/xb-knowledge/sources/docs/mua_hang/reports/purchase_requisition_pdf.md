---
title: Purchase Requisition PDF
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:report_purchase_requisition_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Purchase Requisition PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để in phiếu yêu cầu vật tư dưới dạng tệp PDF. Nhân viên phụ trách mua hàng hoặc quản lý kho sử dụng báo cáo này để trình duyệt phê duyệt các yêu cầu vật tư dựa trên dữ liệu từ chứng từ Phiếu yêu cầu vật tư.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu purchase_requisition_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ yêu cầu mua vật tư.
Hệ thống duyệt qua danh sách các dòng sản phẩm trong yêu cầu mua vật tư để sinh ra các dòng hiển thị trên báo cáo.
Mẫu in sử dụng các điều kiện để hiển thị các nội dung tương ứng với loại yêu cầu là Trong kế hoạch được duyệt, Phát sinh hoặc Đột xuất.
Các dòng sản phẩm được lọc và hiển thị dựa trên các thông tin về sản phẩm, đơn vị tính và khối lượng trong yêu cầu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các thông tin hiển thị bao gồm:
- Tên công ty (viết hoa)
- Địa chỉ liên hệ
- Số điện thoại và Fax
- Website và Email
- Ngày yêu cầu (định dạng Ngày ... tháng ... năm ...)
- Tên phiếu yêu cầu
- Bộ phận yêu cầu
- Lý do yêu cầu
- Dự án yêu cầu
- Địa điểm yêu cầu
- Mã công việc
- Ngày nhận
- Người đề xuất
- Người phê duyệt
- Ban chỉ huy công trình
- Quản lý dự án

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng vật tư. Các cột hiển thị bao gồm:
1. STT
2. TÊN VẬT TƯ/ QUY CÁC CHỦNG LOẠI
3. MÔ TẢ
4. ĐVT
5. KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ
6. KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC
7. KHỐI LƯỢNG / CÒN LẠI
8. KHỐI LƯỢNG / YÊU CẦU KỲ NÀY
9. KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY
10. %HAO HỤT
11. NHÀ CUNG CẤP

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo kết thúc bằng dòng Ghi chú.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | [?] | [?] | [?] | [?] |
| TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI | - | `requisition_line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| MÔ TẢ | - | `'' if requisition_line.product_id.name == requisition_line.description else requisition_line.description` | [?] | [?] | [?] | [?] |
| ĐVT | - | `requisition_line.uom.name or ''` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ | - | `data.plan_qty[requisition_line.id].contract_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC | - | `data.plan_qty[requisition_line.id].previous_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / CÒN LẠI | - | `data.plan_qty[requisition_line.id].remaining_qty` | Thể hiện khối lượng còn lại của mặt hàng trong yêu cầu mua hàng. | Lấy giá trị từ trường Khối lượng còn lại của mặt hàng trong yêu cầu mua hàng. | Khối lượng còn lại (plan_qty[requisition_line.id].remaining_qty) | [Code] |
| KHỐI LƯỢNG / YÊU CẦU KỲ NÀY | - | `data.plan_qty[requisition_line.id].current_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY | - | `data.plan_qty[requisition_line.id].cumulative_qty` | [?] | [?] | [?] | [?] |
| %HAO HỤT | - | `data.plan_qty[requisition_line.id].loss_percent` | [?] | [?] | [?] | [?] |
| NHÀ CUNG CẤP | - | `'\n'.join(["- %s" % p.name for p in requisition_line.mapped('partner_id')])` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Purchase Requisition PDF hiển thị chi tiết danh mục vật tư, quy cách và khối lượng yêu cầu trong các yêu cầu mua hàng.

#### Các bộ lọc
*   Đầu kỳ: Lọc các dòng dữ liệu có ngày lập trước hoặc bằng ngày bắt đầu chọn.
*   Dòng phát sinh: Lọc các dòng có ngày lập nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc chọn.
*   Dòng tổng: Tổng hợp dữ liệu theo các tiêu chí nhóm (như loại vật tư hoặc nhà cung cấp) trong khoảng thời gian chọn.
*   Cuối kỳ: Lọc các dòng dữ liệu có ngày lập sau hoặc bằng ngày kết thúc chọn.
*   Cột hiển thị: Hiển thị các cột được cấu hình trong báo cáo.

#### So sánh các hình thức xem báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu dạng lưới, hỗ trợ xem nhanh các thông tin cơ bản của yêu cầu mua hàng.
*   Xuất Excel: Xuất dữ liệu ra file Excel với định dạng bảng tính, hỗ trợ tính toán và xử lý dữ liệu ngoại tuyến.
*   In PDF: Xuất báo cáo định dạng PDF để lưu trữ hoặc gửi qua email. Báo cáo PDF hiển thị đầy đủ các cột và định dạng theo mẫu chuẩn của hệ thống.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| STT | TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI | MÔ TẢ | ĐVT | KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ | KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC | KHỐI LƯỢNG / CÒN LẠI | KHỐI LƯỢNG / YÊU CẦU KỲ NÀY | KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY | %HAO HỤT | NHÀ CUNG CẤP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Vật liệu A | Mô tả A | Cái | 100 | 50 | 50 | 20 | 70 | 10% | Nhà cung cấp X |

Kiểm tra phép tính:
50 (KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC) + 20 (KHỐI LƯỢNG / YÊU CẦU KỲ NÀY) = 70 (KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột KHỐI LƯỢNG / CÒN LẠI lấy từ đâu?
Lấy giá trị từ trường Khối lượng còn lại của mặt hàng trong yêu cầu mua hàng. Nguồn: Khối lượng còn lại. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
