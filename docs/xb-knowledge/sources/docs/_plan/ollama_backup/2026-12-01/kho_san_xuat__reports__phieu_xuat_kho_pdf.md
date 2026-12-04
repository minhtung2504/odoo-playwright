---
title: Phiếu Xuất Kho (PDF)
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_phieu_xuat_kho_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu Xuất Kho (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Xuất Kho (PDF) được sử dụng để quản lý và lưu trữ thông tin hàng hóa xuất kho từ kho của doanh nghiệp. Nhân viên kho và bộ phận quản lý sản xuất sử dụng báo cáo này để đối chiếu số lượng thực tế và kiểm soát việc xuất hàng. Dữ liệu báo cáo được lấy từ các chứng từ xuất kho trong hệ thống.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `index + 1` | Số thứ tự của dòng hàng | Số thứ tự tăng dần | Số thứ tự (`index`) |
| TÊN VẬT TƯ | TÊN VẬT TƯ | `line.product_id.name` | Tên của sản phẩm xuất kho | Lấy từ tên sản phẩm | Tên sản phẩm (`product_id.name`) |
| MÃ VT | MÃ VT | `line.product_id.default_code` | Mã định danh của vật tư | Lấy từ mã mặc định của sản phẩm | Mã vật tư (`product_id.default_code`) |
| ĐVT | ĐVT | `line.product_uom.name` | Đơn vị tính của sản phẩm | Lấy từ tên đơn vị tính | Đơn vị tính (`product_uom.name`) |
| 1 | 1 | `demand_qty` | Số lượng yêu cầu | Lấy từ công cụ tính toán yêu cầu | Số lượng yêu cầu (`demand_qty`) |
| 2 | 2 | `quantity` | Số lượng thực xuất | Lấy từ số lượng thực tế trên chứng từ | Số lượng (`quantity`) |
| 3 | 3 | `unit_cost` | Đơn giá xuất | Lấy từ công cụ tính toán đơn giá | Đơn giá (`unit_cost`) |
| 4 | 4 | `line_value` | Thành tiền | Lấy từ công cụ tính toán thành tiền | Thành tiền (`line_value`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: pdf (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ loại Phiếu xuất kho.
*   Hệ thống lọc các dòng dữ liệu dựa trên các điều kiện: trạng thái, công ty, khoảng ngày và loại tài khoản.
*   Các dòng không thỏa mãn điều kiện lọc hoặc không thuộc loại Phiếu xuất kho sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu hiển thị bao gồm thông tin sản phẩm, đơn vị tính, số lượng yêu cầu, số lượng thực xuất, đơn giá và thành tiền.
*   Các thông tin bổ sung như người nhận, địa chỉ, lý do xuất kho và kho/địa điểm được lấy từ dữ liệu của phiếu.
*   Tổng cộng của phiếu được tính toán dựa trên dữ liệu của các dòng sản phẩm trong phiếu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin mẫu số 02 - VT, bao gồm các thông tin về Ban hành theo Thông tư số 200/2014/TT-BTC, Bộ phận và Ngày của Bộ Tài chính.

Nội dung báo cáo được chia thành các khối chính:
- Thông tin chung: Bao gồm PHIẾU XUẤT KHO, STT, TÊN VẬT TƯ, MÃ VT, ĐVT, SỐ LƯỢNG, GIÁ, TIỀN, YÊU CẦU, THỰC XUẤT.
- Thông tin chi tiết: Hiển thị danh sách các mặt hàng xuất kho với các cột A, B, C, D và 1, 2, 3, 4.
- Thông tin bổ sung: Bao gồm TỔNG CỘNG, Số chứng từ gốc kèm theo, Ngày, tháng, năm, Người lập phiếu, Người nhận hàng, Thủ kho, Kế toán trưởng và Giám đốc.

Thứ tự sắp xếp các dòng trong báo cáo được quy định như sau:
1. Thông tin mẫu và tiêu đề báo cáo.
2. Thông tin chung về phiếu xuất.
3. Danh sách chi tiết vật tư (hàng thân 17).
4. Tổng cộng và các thông tin bổ sung.
5. Phần ký tên của các bên liên quan.

Dòng tổng nằm ở vị trí cuối cùng của báo cáo, hiển thị tại mục TỔNG CỘNG và các thông tin bổ sung.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| A | - | `index + 1` | [?] | [?] | [?] | [?] |
| B | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| C | - | `line.product_id.default_code or ''` | [?] | [?] | [?] | [?] |
| D | - | `line.product_uom.name or ''` | [?] | [?] | [?] | [?] |
| 1 | - | `data['_tools_']['demand_qty'](line)` | [?] | [?] | [?] | [?] |
| 2 | - | `line.quantity` | [?] | [?] | [?] | [?] |
| 3 | - | `data['_tools_']['unit_cost'](line)` | [?] | [?] | [?] | [?] |
| 4 | - | `data['_tools_']['line_value'](line)` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phiếu Xuất Kho (PDF) hiển thị danh sách các mặt hàng được xuất kho trong một chứng từ cụ thể. Báo cáo này cho phép người dùng kiểm tra số lượng thực tế xuất, đơn giá và tổng giá trị của từng dòng hàng.

#### Các cột hiển thị trong báo cáo

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| A | - | `index + 1` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| B | - | `line.product_id.name or ''` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| C | - | `line.product_id.default_code or ''` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| D | - | `line.product_uom.name or ''` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| 1 | - | `data['_tools_']['demand_qty'](line)` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| 2 | - | `line.quantity` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| 3 | - | `data['_tools_']['unit_cost'](line)` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| 4 | - | `data['_tools_']['line_value'](line)` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| A | B | C | D | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | SP001 | Cái | 10 | 10 | 100 | 1000 |
| 2 | Sản phẩm B | SP002 | Cái | 5 | 5 | 200 | 1000 |
| 3 | Sản phẩm C | SP003 | Cái | 2 | 2 | 500 | 1000 |

Kiểm tra phép tính:
10 (Số lượng) * 100 (Đơn giá) = 1000 (Tổng giá trị)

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
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
