---
title: Phiếu Xuất Kho (XLSX)
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:act_report_phieu_xuat_kho_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu Xuất Kho (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Xuất Kho (XLSX) được sử dụng để tổng hợp và xuất dữ liệu hàng hóa xuất kho định kỳ hoặc theo yêu cầu của bộ phận Kho và Sản xuất. Báo cáo này giúp quản lý viên theo dõi số lượng thực xuất, đơn giá và thành tiền của từng mặt hàng dựa trên dữ liệu từ các chứng từ xuất kho.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: xlsx (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ xuất kho.
*   Hệ thống lọc các dòng dữ liệu dựa trên các điều kiện của báo cáo và các trường khóa bao gồm: `bang_chu`, `co`, `dia_chi`, `dia_diem`, `kho`, `ly_do`, `nam`, `ngay`, `nguoi_nhan`, `no`, `pad`, `phieu`, `so`, `thang`, `tong_cong`.
*   Dữ liệu được lấy từ các trường thuộc đối tượng chứng từ và các công cụ hỗ trợ (`_tools_`).
*   Các dòng không khớp với báo cáo hoặc không thuộc phạm vi dữ liệu của báo cáo sẽ bị loại bỏ.
*   Chưa xác định [?] các điều kiện loại trừ cụ thể cho từng loại tài khoản hoặc trạng thái chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phiếu Xuất Kho (XLSX) hiển thị thông tin chi tiết về việc xuất hàng hóa từ kho. Báo cáo được chia thành các khối nội dung chính bao gồm: thông tin chung của phiếu xuất (ngày, số phiếu, người nhận, lý do...), thông tin kho và địa điểm, và bảng chi tiết các mặt hàng xuất.

Dữ liệu trong báo cáo được sắp xếp theo thứ tự dòng của các mặt hàng trong chứng từ. Dòng tổng cộng nằm ở cuối bảng chi tiết mặt hàng (dòng 22).

| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | STT | - | `index + 1` | Số thứ tự của mặt hàng | Số thứ tự tăng dần | `index` |
| 2 | TÊN VẬT TƯ | - | `line.product_id.name` | Tên sản phẩm xuất | Lấy từ tên sản phẩm | Sản phẩm (`product_id.name`) |
| 3 | MÃ VT | - | `line.product_id.default_code` | Mã định danh vật tư | Lấy từ mã mặc định | Sản phẩm (`product_id.default_code`) |
| 4 | ĐVT | - | `line.product_uom.name` | Đơn vị tính | Lấy từ đơn vị tính | Sản phẩm (`product_uom.name`) |
| 5 | 1 | - | `demand_qty` | Số lượng yêu cầu | Lấy từ công cụ tính toán | Công cụ (`demand_qty`) |
| 6 | 2 | - | `quantity` | Số lượng thực xuất | Lấy từ số lượng thực tế | Chứng từ (`quantity`) |
| 7 | 3 | - | `unit_cost` | Đơn giá | Lấy từ công cụ tính toán | Công cụ (`unit_cost`) |
| 8 | 4 | - | `line_value` | Thành tiền | Lấy từ công cụ tính toán | Công cụ (`line_value`) |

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

| STT | Sản phẩm | Mã sản phẩm | Đơn vị tính | Số lượng yêu cầu | Số lượng xuất | Đơn giá | Thành tiền |
|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | SP001 | Cái | 10 | 10 | 100 | 1000 |
| 2 | Sản phẩm B | SP002 | Cái | 5 | 5 | 200 | 1000 |
| 3 | Sản phẩm C | SP003 | Cái | 20 | 20 | 50 | 1000 |

Kiểm tra phép tính:
Số lượng xuất (5) * Đơn giá (200) = Thành tiền (1000)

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
