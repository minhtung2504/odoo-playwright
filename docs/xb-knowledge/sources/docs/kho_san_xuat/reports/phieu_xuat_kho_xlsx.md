---
title: Phiếu Xuất Kho (XLSX)
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_phieu_xuat_kho_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Xuất Kho (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Xuất Kho (XLSX) được sử dụng để quản lý và lưu trữ thông tin hàng hóa xuất kho từ kho của doanh nghiệp. Nhân viên kho và bộ phận quản lý sản xuất sử dụng báo cáo này để đối chiếu số lượng thực tế xuất kho với yêu cầu đề xuất. Dữ liệu báo cáo được lấy từ các chứng từ xuất kho trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_phieu_xuat_kho.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ dữ liệu của các phiếu xuất kho.

*   Dữ liệu được lấy từ các phiếu xuất kho.
*   Mỗi phiếu xuất kho được chọn sẽ sinh ra các dòng tương ứng với các mặt hàng có trong phiếu.
*   Các dòng dữ liệu được lọc dựa trên các trường thông tin trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các ô gộp được thiết lập để hiển thị thông tin chung cho các cột liên quan.

Phần thân
Báo cáo hiển thị danh sách các dòng vật tư dựa trên thứ tự chứng từ được chọn. Mỗi dòng bao gồm 8 cột dữ liệu:
- STT
- TÊN VẬT TƯ
- MÃ VT
- ĐVT
- SỐ LƯỢNG / YÊU CẦU
- SỐ LƯỢNG / THỰC XUẤT
- GIÁ
- TIỀN

Phần cuối
Báo cáo hiển thị dòng TỔNG CỘNG và các thông tin bổ sung như bang_chu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT / A | - | `index + 1` | Số thứ tự của dòng vật tư. | Lấy giá trị index + 1. | Số thứ tự (index + 1) | [Code] |
| TÊN VẬT TƯ / B | - | `line.product_id.name or ''` | Tên của vật tư. | Lấy giá trị line.product_id.name hoặc chuỗi rỗng. | Tên vật tư (line.product_id.name) | [Code] |
| MÃ VT / C | - | `line.product_id.default_code or ''` | Mã vật tư hoặc mã hàng hóa | Lấy từ trường Mã mặc định của sản phẩm | Mã vật tư hoặc mã hàng hóa (Mã mặc định) | [Code] |
| ĐVT / D | - | `line.product_uom.name or ''` | Đơn vị tính của vật tư. | Lấy giá trị line.product_uom.name hoặc chuỗi rỗng. | Đơn vị tính (line.product_uom.name) | [Code] |
| SỐ LƯỢNG / YÊU CẦU / 1 | - | `data['_tools_']['demand_qty'](line)` | Số lượng yêu cầu của vật tư. | Lấy từ hàm demand_qty (line). | Số lượng yêu cầu (data[_tools_][demand_qty](line)) | [Code] |
| SỐ LƯỢNG / THỰC XUẤT / 2 | - | `line.quantity` | Số lượng thực tế xuất kho. | Lấy từ trường quantity (line). | Số lượng thực xuất (line.quantity) | [Code] |
| GIÁ / 3 | - | `data['_tools_']['unit_cost'](line)` | Đơn giá của vật tư. | Lấy từ hàm unit_cost (line). | Giá (data[_tools_][unit_cost](line)) | [Code] |
| TIỀN / 4 | - | `data['_tools_']['line_value'](line)` | Thành tiền của vật tư. | Lấy từ hàm line_value (line). | Tiền (data[_tools_][line_value](line)) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT / A | TÊN VẬT TƯ / B | MÃ VT / C | ĐVT / D | SỐ LƯỢNG / YÊU CẦU / 1 | SỐ LƯỢNG / THỰC XUẤT / 2 | GIÁ / 3 | TIỀN / 4 |
|---|---|---|---|---|---|---|---|
| 1 | Bút bi | BP001 | Cái | 10 | 10 | 5000 | 50000 |
| 2 | Giấy A4 | GP002 | Ram | 5 | 5 | 100000 | 500000 |
| 3 | Bút chì | BC003 | Cây | 20 | 15 | 2000 | 30000 |

Kiểm tra phép tính:
Số lượng yêu cầu (10) * Giá (5000) = Tiền (50000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT / A lấy từ đâu?
Lấy giá trị index + 1. Nguồn: Số thứ tự (index + 1). Xem mục 7.

#### Cột TÊN VẬT TƯ / B lấy từ đâu?
Lấy giá trị line.product_id.name hoặc chuỗi rỗng. Nguồn: Tên vật tư. Xem mục 7.

#### Cột MÃ VT / C lấy từ đâu?
Lấy từ trường Mã mặc định của sản phẩm. Nguồn: Mã vật tư hoặc mã hàng hóa (Mã mặc định). Xem mục 7.

#### Cột ĐVT / D lấy từ đâu?
Lấy giá trị line.product_uom.name hoặc chuỗi rỗng. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột SỐ LƯỢNG / YÊU CẦU / 1 lấy từ đâu?
Lấy từ hàm demand_qty (line). Nguồn: Số lượng yêu cầu). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
