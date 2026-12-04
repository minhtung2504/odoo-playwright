---
title: Phiếu Xuất Kho (PDF)
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_phieu_xuat_kho_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Xuất Kho (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Xuất Kho (PDF) được sử dụng để ghi nhận và lưu trữ thông tin hàng hóa xuất kho từ kho của doanh nghiệp. Nhân viên kho và bộ phận quản lý kho sử dụng báo cáo này để đối chiếu số lượng thực tế xuất với yêu cầu đề xuất. Dữ liệu của báo cáo được lấy từ các chứng từ xuất kho trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_phieu_xuat_kho.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Phiếu Xuất Kho (PDF) được in từ chứng từ xuất kho.
Mẫu in duyệt qua danh sách các dòng sản phẩm liên quan đến chứng từ được chọn để sinh ra các dòng hiển thị trên báo cáo.
Các dòng sản phẩm được lọc dựa trên dữ liệu từ chứng từ và các thông tin liên quan đến sản phẩm.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm các thông tin:
- Mẫu số 02 - VT (Ban hành theo Thông tư số 200/2014/TT-BTC, Bộ phận: ..........................., Ngày 22/12/2014 của Bộ Tài chính).
- PHIẾU XUẤT KHO.
- Các hàng tiêu đề bao gồm: STT, TÊN VẬT TƯ, MÃ VT, ĐVT, SỐ LƯỢNG, GIÁ, TIỀN, YÊU CẦU, THỰC XUẤT, A, B, C, D, 1, 2, 3, 4.
- Các thông tin bổ sung: TỔNG CỘNG, Số chứng từ gốc kèm theo, Người lập phiếu, Người nhận hàng, Thủ kho, Kế toán trưởng, Giám đốc.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng vật tư.
- Số lượng cột: 8 cột.
- Các nhóm tiêu đề gộp: A, B, C, D, 1, 2, 3, 4.
- Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

#### Phần cuối
Phần cuối báo cáo hiển thị dòng TỔNG CỘNG và các thông tin chữ ký:
- Người lập phiếu, Người nhận hàng, Thủ kho, Kế toán trưởng, Giám đốc.
- Các dòng chữ ký tương ứng: (Ký, họ tên).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT / A | - | `index + 1` | Số thứ tự của dòng vật tư. | Lấy giá trị index + 1. | Số thứ tự (index + 1) | [Code] |
| TÊN VẬT TƯ / B | - | `line.product_id.name or ''` | Tên của vật tư. | Lấy giá trị product_id.name hoặc chuỗi rỗng. | Tên vật tư (product_id.name) | [Code] |
| MÃ VT / C | - | `line.product_id.default_code or ''` | Mã của vật tư. | Lấy giá trị product_id.default_code hoặc chuỗi rỗng. | Mã vật tư (product_id.default_code) | [Code] |
| ĐVT / D | - | `line.product_uom.name or ''` | Đơn vị tính của vật tư. | Lấy giá trị product_uom.name hoặc chuỗi rỗng. | Đơn vị tính (product_uom.name) | [Code] |
| SỐ LƯỢNG / YÊU CẦU / 1 | - | `data['_tools_']['demand_qty'](line)` | Số lượng yêu cầu cho từng mặt hàng. | Lấy từ hàm demand_qty (line). | Số lượng yêu cầu (data[_tools_][demand_qty](line)) | [Code] |
| SỐ LƯỢNG / THỰC XUẤT / 2 | - | `line.quantity` | Số lượng thực tế xuất kho. | Lấy từ trường quantity (line). | Số lượng thực xuất (line.quantity) | [Code] |
| GIÁ / 3 | - | `data['_tools_']['unit_cost'](line)` | Đơn giá của mặt hàng. | Lấy từ hàm unit_cost (line). | Giá (data[_tools_][unit_cost](line)) | [Code] |
| TIỀN / 4 | - | `data['_tools_']['line_value'](line)` | Thành tiền của mặt hàng. | Lấy từ hàm line_value (line). | Tiền (data[_tools_][line_value](line)) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phiếu Xuất Kho (PDF) hiển thị danh sách các mặt hàng được xuất kho kèm theo thông tin chi tiết về đơn vị tính, mã vật tư và số lượng yêu cầu so với thực tế.

#### Bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: Chưa xác định [?].
- Dòng phát sinh: Chưa xác định [?].
- Dòng tổng: Chưa xác định [?].
- Cuối kỳ: Chưa xác định [?].
- Cột hiển thị: Chưa xác định [?].

#### Cột báo cáo


#### So sánh các cách xuất
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu tương tự như báo cáo PDF.
- In PDF: Hiển thị dữ liệu theo định dạng báo cáo PDF.
- Xuất Excel: Hiển thị dữ liệu tương tự như báo cáo PDF.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| STT / A | TÊN VẬT TƯ / B | MÃ VT / C | ĐVT / D | SỐ LƯỢNG / YÊU CẦU / 1 | SỐ LƯỢNG / THỰC XUẤT / 2 | GIÁ / 3 | TIỀN / 4 |
|---|---|---|---|---|---|---|---|
| 1 | Laptop | LT001 | Cái | 10 | 10 | 1000 | 10000 |
| 2 | Chuột | CH002 | Cái | 5 | 5 | 200 | 1000 |
| 3 | Bàn phím | PB003 | Cái | 2 | 2 | 500 | 1000 |

Phép tính kiểm tra: 10 * 1000 = 10000.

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
Lấy giá trị product_id.name hoặc chuỗi rỗng. Nguồn: Tên vật tư. Xem mục 7.

#### Cột MÃ VT / C lấy từ đâu?
Lấy giá trị product_id.default_code hoặc chuỗi rỗng. Nguồn: Mã vật tư. Xem mục 7.

#### Cột ĐVT / D lấy từ đâu?
Lấy giá trị product_uom.name hoặc chuỗi rỗng. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột SỐ LƯỢNG / YÊU CẦU / 1 lấy từ đâu?
Lấy từ hàm demand_qty (line). Nguồn: Số lượng yêu cầu). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
