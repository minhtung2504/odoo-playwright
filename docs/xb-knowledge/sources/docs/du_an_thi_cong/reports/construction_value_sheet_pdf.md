---
title: Construction Value Sheet PDF
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:construction_value_sheet_action_report_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Construction Value Sheet PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập bảng tính toán giá trị xây lắp hoàn thành cho các đơn vị thi công và quản lý dự án. Báo cáo này được sử dụng bởi bộ phận quản lý dự án và bộ phận kinh tế để theo dõi tiến độ thanh toán và khối lượng công việc thực tế. Dữ liệu được trích xuất từ các chứng từ nghiệm thu và thanh toán trong hệ thống.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT / (1) | - | `line.level` | Số thứ tự | Lấy từ cấp độ của hạng mục | Cấp độ hạng mục (`line.level`) |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | - | `line.description` | Mô tả công việc | Lấy từ mô tả hạng mục | Mô tả hạng mục (`line.description`) |
| ĐVT | - | - | Đơn vị tính | Chưa xác định [?] | Chưa xác định [?] |
| THEO HỢP ĐỒNG | - | - | Khối lượng theo hợp đồng | Chưa xác định [?] | Chưa xác định [?] |
| KHỐI LƯỢNG THANH TOÁN | - | - | Khối lượng thanh toán | Chưa xác định [?] | Chưa xác định [?] |
| GIÁ TRỊ THANH TOÁN | - | - | Giá trị thanh toán | Chưa xác định [?] | Chưa xác định [?] |
| ĐÁNHGIÁ % | - | - | Tỷ lệ đánh giá | Chưa xác định [?] | Chưa xác định [?] |
| KHỐILƯỢNG | - | - | Khối lượng thực tế | Chưa xác định [?] | Chưa xác định [?] |
| ĐƠNGIÁ | - | - | Đơn giá | Chưa xác định [?] | Chưa xác định [?] |
| THÀNHTIỀN | - | - | Thành tiền | Chưa xác định [?] | Chưa xác định [?] |
| KỲTRƯỚC | - | - | Giá trị kỳ trước | Chưa xác định [?] | Chưa xác định [?] |
| KỲNÀY | - | - | Giá trị kỳ này | Chưa xác định [?] | Chưa xác định [?] |
| CỘNGDỒN | - | - | Giá trị cộng dồn | Chưa xác định [?] | Chưa xác định [?] |
| (1) | - | `line.level` | Số thứ tự | Lấy từ cấp độ của hạng mục | Cấp độ hạng mục (`line.level`) |
| (2) | - | `line.description` | Mô tả công việc | Lấy từ mô tả hạng mục | Mô tả hạng mục (`line.description`) |
| (3) | - | - | Đơn vị tính | Chưa xác định [?] | Chưa xác định [?] |
| (4) | - | - | Khối lượng theo hợp đồng | Chưa xác định [?] | Chưa xác định [?] |
| (5) | - | - | Giá trị thanh toán | Chưa xác định [?] | Chưa xác định [?] |
| (6)=(4)*(5) | - | - | Thành tiền | Nhân khối lượng theo hợp đồng với giá trị thanh toán | Chưa xác định [?] |
| (7) | - | - | Khối lượng thực tế | Chưa xác định [?] | Chưa xác định [?] |
| (8) | - | - | Đơn giá | Chưa xác định [?] | Chưa xác định [?] |
| (9)=(7)+(8) | - | - | Tổng cộng | Cộng khối lượng thực tế và đơn giá | Chưa xác định [?] |
| (10)=(5)*(7) | - | - | Giá trị thanh toán | Nhân giá trị thanh toán với khối lượng thực tế | Chưa xác định [?] |
| (11)=(5)*(8) | - | - | Giá trị thanh toán | Nhân giá trị thanh toán với đơn giá | Chưa xác định [?] |
| (12)=(10)+(11) | - | - | Tổng cộng | Cộng giá trị thanh toán (10) và (11) | Chưa xác định [?] |
| (13)=(12)/(6) | - | - | Tỷ lệ đánh giá | Chia tổng cộng (12) cho thành tiền (6) | Chưa xác định [?] |
| Thuế VAT | - | - | Thuế giá trị gia tăng | Chưa xác định [?] | Chưa xác định [?] |
| Tổng cộng sau VAT | - | - | Tổng cộng sau thuế | Chưa xác định [?] | Chưa xác định [?] |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu construction_value_sheet_template_pdf.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ loại Chứng từ thanh toán giữa các đơn vị thi công.
*   Vòng lặp sinh dòng dựa trên danh sách các dòng trong đơn vị sản phẩm (`boq_line_ids`) của chứng từ được chọn.
*   Điều kiện `line.display_type` được sử dụng để ẩn hoặc hiện các dòng thuộc loại `line_section` và `line_note`.
*   Các dòng con được lọc dựa trên điều kiện `line.display_type` không thuộc loại `line_note` và `line_section`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề BIỂU MẪU: CC1-KSCPHĐ-02-F5, BẢNG TÍNH TOÁN GIÁ TRỊ XÂY LẮP HOÀN THÀNH và các thông tin căn cứ phụ lục hợp đồng. Các hàng tiêu đề cột bao gồm: STT, HẠNG MỤC CÔNG VIỆC, TÊN CÔNG VIỆC, ĐVT, THEO HỢP ĐỒNG, KHỐI LƯỢNG THANH TOÁN, GIÁ TRỊ THANH TOÁN, ĐÁNHGIÁ %, KHỐILƯỢNG, ĐƠNGIÁ, THÀNHTIỀN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN (lặp lại cho các nhóm cột tương ứng). Các ô gộp được thiết lập cho các nhóm cột như KỲTRƯỚC, KỲNÀY, CỘNGDỒN.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên danh sách hạng mục công việc. Hệ thống lọc và hiển thị các dòng dựa trên loại hiển thị:
- Các dòng thuộc loại line_section và line_note được hiển thị riêng biệt.
- Các dòng khác được hiển thị dựa trên dữ liệu của hạng mục công việc.

Thứ tự dòng hiển thị tuân theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo bao gồm dòng Tổng cộng và các dòng tính toán tổng cho các cột KỲTRƯỚC, KỲNÀY, CỘNGDỒN của các nhóm dữ liệu tương ứng. Các thông tin về ngày tháng và các vị trí ký tên của Trưởng P.KSCPHĐ, Chuyên viên Tổ kinh tế P.KSCPHĐ, GĐ BĐHDA và Ký chính thức và đóng dấu được hiển thị ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT / (1) | - | `line.level or ''` | [?] | [?] | [?] | [?] |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | - | `line.description or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Báo cáo Giá trị thi công (Construction Value Sheet PDF)

Báo cáo này hiển thị giá trị thi công của các hạng mục công việc trong dự án.

#### Các bộ lọc
*   Thời gian: Lọc dữ liệu trong khoảng thời gian được chọn.
*   Dự án: Lọc dữ liệu theo dự án cụ thể.
*   Hạng mục công việc: Lọc dữ liệu theo hạng mục công việc cụ thể.

#### Hiển thị trên màn hình
Báo cáo hiển thị danh sách các hạng mục công việc kèm theo giá trị thi công.

#### Xuất Excel
Báo cáo xuất ra file Excel bao gồm các cột:
*   STT / (1)
*   HẠNG MỤC CÔNG VIỆI,TÊN CÔNG VIỆC / (2)

#### In PDF
Báo cáo xuất ra file PDF bao gồm các cột:
*   STT / (1)
*   HẠNG MỤC CÔNG VIỆI,TÊN CÔNG VIỆC / (2)

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| STT / (1) | HẠNG MỤC CÔNG VIỆI,TÊN CÔNG VIỆC / (2) |
|---|---|
| 1 | Đào móng |
| 2 | Xây tường |

Phép tính kiểm tra: 1 + 1 = 2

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
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
