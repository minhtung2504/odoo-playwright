---
title: Purchase Requisition PDF
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_requisition_report:report_purchase_requisition_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Purchase Requisition PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập và quản lý phiếu yêu cầu vật tư trong quá trình mua hàng. Báo cáo này phục vụ bộ phận mua hàng và quản lý dự án để theo dõi số lượng vật tư yêu cầu, kế hoạch và thực tế phát sinh. Dữ liệu được lấy từ các chứng từ yêu cầu vật tư đã được phê duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu purchase_requisition_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ yêu cầu mua vật tư.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng tương ứng với danh sách các dòng yêu cầu vật tư của chứng từ đó.
*   Hệ thống kiểm tra và hiển thị các nội dung dựa trên loại yêu cầu bao gồm: trong kế hoạch được duyệt, phát sinh, và đột xuất.
*   Các dòng con được lọc dựa trên các điều kiện về loại yêu cầu và các thông tin liên quan đến vật tư trong danh sách yêu cầu.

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
Phần thân báo cáo hiển thị danh sách các dòng vật tư với 12 cột dữ liệu:
1. STT
2. TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI
3. MÔ TẢ
4. ĐV T
5. KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ
6. KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC
7. KHỐI LƯỢNG / CÒN LẠI
8. KHỐI LƯỢNG / YÊU CẦU KỲ NÀY
9. KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY
10. %HAO HỤT
11. NHÀ CUNG CẤP
12. GHI CHÚ

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo kết thúc bằng dòng Ghi chú.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | [?] | [?] | [?] | [?] |
| TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI | - | `requisition_line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| MÔ TẢ | - | `'' if requisition_line.product_id.name == requisition_line.description else requisition_line.description` | Hiển thị mô tả sản phẩm nếu tên sản phẩm khác với mô tả sản phẩm. | Nếu tên sản phẩm bằng với mô tả sản phẩm thì để trống. Nếu tên sản phẩm khác với mô tả sản phẩm thì lấy giá trị từ trường Mô tả sản phẩm. | Mô tả sản phẩm (description) | [Code] |
| ĐVT | - | `requisition_line.uom.name or ''` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ | - | `data.plan_qty[requisition_line.id].contract_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC | - | `data.plan_qty[requisition_line.id].previous_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / CÒN LẠI | - | `data.plan_qty[requisition_line.id].remaining_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / YÊU CẦU KỲ NÀY | - | `data.plan_qty[requisition_line.id].current_qty` | [?] | [?] | [?] | [?] |
| KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY | - | `data.plan_qty[requisition_line.id].cumulative_qty` | [?] | [?] | [?] | [?] |
| %HAO HỤT | - | `data.plan_qty[requisition_line.id].loss_percent` | [?] | [?] | [?] | [?] |
| NHÀ CUNG CẤP | - | `'\n'.join(["- %s" % p.name for p in requisition_line.mapped('partner_id')])` | Danh sách các nhà cung cấp liên quan đến các mặt hàng yêu cầu mua. | Hệ thống lấy danh sách tên các nhà cung cấp từ các dòng sản phẩm trong yêu cầu mua. | Tên nhà cung cấp (requisition_line.mapped('partner_id')) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | TÊN VẬT TƯ/ QUY CÁCH CHỦNG LOẠI | MÔ TẢ | ĐVT | KHỐI LƯỢNG / THEO HỢP ĐỒNG/ THIẾT KẾ | KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC | KHỐI LƯỢNG / CÒN LẠI | KHỐI LƯỢNG / YÊU CẦU KỲ NÀY | KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY | %HAO HỤT | NHÀ CUNG CẤP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Máy tính xách tay | Cấu hình Core i7 | Cái | 100 | 50 | 50 | 10 | 60 | 0 | Công ty A |
| 2 | Chuột máy tính | Loại không dây | Cái | 100 | 80 | 20 | 20 | 100 | 0 | Công ty B |
| 3 | Bàn phím | Cơ học | Cái | 100 | 0 | 100 | 50 | 50 | 0 | Công ty A |

Phép tính kiểm tra:
50 (KHỐI LƯỢNG / LŨY KẾ ĐẾN HẾT KỲ TRƯỚC) + 10 (KHỐI LƯỢNG / YÊU CẦU KỲ NÀY) = 60 (KHỐI LƯỢNG / LŨY KẾ ĐẾN KÌ NÀY)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột MÔ TẢ lấy từ đâu?
Nếu tên sản phẩm bằng với mô tả sản phẩm thì để trống. Nếu tên sản phẩm khác với mô tả sản phẩm thì lấy giá trị từ trường Mô tả sản phẩm. Nguồn: Mô tả sản phẩm (description). Xem mục 7.

#### Cột NHÀ CUNG CẤP lấy từ đâu?
Hệ thống lấy danh sách tên các nhà cung cấp từ các dòng sản phẩm trong yêu cầu mua. Nguồn: Tên nhà cung cấp). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
B.áo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
