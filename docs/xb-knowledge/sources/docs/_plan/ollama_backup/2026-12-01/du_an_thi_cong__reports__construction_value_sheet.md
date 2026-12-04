---
title: Construction Value Sheet
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:construction_value_sheet_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Construction Value Sheet

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tính toán giá trị xây lắp hoàn thành được sử dụng để quản lý và theo dõi khối lượng công việc đã thực hiện trong quá trình thi công. Báo cáo này dành cho bộ phận quản lý dự án và bộ phận kinh tế để kiểm soát tiến độ thanh toán và giá trị nghiệm thu. Dữ liệu được trích xuất từ các chứng từ nghiệm thu công việc xây lắp.

### Bảng cột

| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| STT / (1) | STT / (1) | - | `line.level` | Số thứ tự cấp bậc của hạng mục | Lấy từ cấp độ của dòng | Cấp độ của dòng (`line.level`) |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | - | `line.description` | Mô tả chi tiết hạng mục công việc | Lấy từ mô tả của dòng | Mô tả của dòng (`line.description`) |
| ĐVT | ĐVT | - | - | Đơn vị tính | - | Chưa xác định [?] |
| THEO HỢP ĐỒNG | THEO HỢP ĐỒNG | - | - | Khối lượng quy định trong hợp đồng | - | Chưa xác định [?] |
| KHỐI LƯỢNG THANH TOÁN | KHỐI LƯỢNG THANH TOÁN | - | - | Khối lượng được nghiệm thu thanh toán | - | Chưa xác định [?] |
| GIÁ TRỊ THANH TOÁN | GIÁ TRỊ THANH TOÁN | - | - | Thành tiền của khối lượng thanh toán | - | Chưa xác định [?] |
| ĐÁNHGIÁ % | ĐÁNHGIÁ % | - | - | Tỷ lệ phần trăm đánh giá | - | Chưa xác định [?] |
| KHỐILƯỢNG | KHỐILƯỢNG | - | - | Khối lượng thực tế | - | Chưa xác định [?] |
| ĐƠNGIÁ | ĐƠNGIÁ | - | - | Đơn giá áp dụng | - | Chưa xác định [?] |
| THÀNHTIỀN | THÀNHTIỀN | - | - | Thành tiền thực tế | - | Chưa xác định [?] |
| KỲTRƯỚC | KỲTRƯỚC | - | - | Giá trị thực hiện của kỳ trước | - | Chưa xác định [?] |
| KỲNÀY | KỲNÀY | - | - | Giá trị thực hiện của kỳ này | - | Chưa xác định [?] |
| CỘNGDỒN | CỘNGDỒN | - | - | Tổng giá trị cộng dồn | - | Chưa xác định [?] |
| KỲTRƯỚC | KỲTRƯỚC | - | - | Thuế của kỳ trước | - | Chưa xác định [?] |
| KỲNÀY | KỲNÀY | - | - | Thuế của kỳ này | - | Chưa xác định [?] |
| CỘNGDỒN | CỘNGDỒN | - | - | Tổng thuế cộng dồn | - | Chưa xác định [?] |
| KỲTRƯỚC | KỲTRƯỚC | - | - | Tổng cộng sau VAT của kỳ trước | - | Chưa xác định [?] |
| KỲNÀY | KỲNÀY | - | - | Tổng cộng sau VAT của kỳ này | - | Chưa xác định [?] |
| CỘNGDỒN | CỘNGDỒN | - | - | Tổng cộng sau VAT cộng dồn | - | Chưa xác định [?] |
| Tổng cộng | Tổng cộng | - | - | Tổng cộng cuối cùng | - | Chưa xác định [?] |
| Thuế VAT | Thuế VAT | - | - | Thuế GTGT | - | Chưa xác định [?] |
| Tổng cộng sau VAT | Tổng cộng sau VAT | - | - | Tổng cộng sau thuế | - | Chưa xác định [?] |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu construction_value_sheet_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ loại Báo cáo thanh toán giữa các đơn vị thi công.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các dòng trong bảng khối lượng công việc (`boq_line_ids`).
*   Hệ thống lọc và hiển thị các dòng dựa trên loại hiển thị (`display_type`):
    *   Các dòng có loại hiển thị là `line_section` sẽ được hiển thị.
    *   Các dòng có loại hiển thị là `line_note` sẽ được hiển thị.
    *   Các dòng không thuộc loại `line_note` và `line_section` sẽ được hiển thị.
*   Các dòng con được lọc dựa trên điều kiện loại hiển thị của từng dòng trong danh sách dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các thông tin bao gồm:
- BIỂU MẪU: CC1-KSCPHĐ-02-F5
- BẢNG TÍNH TOÁN GIÁ TRỊ XÂY LẮP HOÀN THÀNH
- Căn cứ Phụ lục Hợp đồng số:………………………….Ngày…..tháng…...năm……
- Các hàng tiêu đề cột: STT, HẠNG MỤC CÔNG VIỆC, TÊN CÔNG VIỆC, ĐVT, THEO HỢP ĐỒNG, KHỐI LƯỢNG THANH TOÁN, GIÁ TRỊ THANH TOÁN, ĐÁNHGIÁ %, KHỐILƯỢNG, ĐƠNGIÁ, THÀNHTIỀN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN, (1), (2), (3), (4), (5), (6)=(4)*(5), (7), (8), (9)=(7)+(8), (10)=(5)*(7), (11)=(5)*(8), (12)=(10)+(11), (13)=(12)/(6), #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, #VALUE!, Tổng cộng, #VALUE!, Thuế VAT, Tổng cộng sau VAT, #VALUE!, ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., ……, ngày …. tháng ….năm …., [Trưởng P.KSCPHĐ ký chính thứcChuyên viên Tổ kinh tế P.KSCPHĐ ký nháy], [GĐ BĐHDA ký chính thứcVà đóng dấu (nếu BĐHDA có dấu riêng)], [Ký chính thức và đóng dấu]

#### Phần thân
Phần thân báo cáo được sinh ra từ vòng lặp các dòng dữ liệu của danh mục công việc. Các dòng được hiển thị dựa trên điều kiện loại hiển thị:
- Các dòng không phải loại ghi chú hoặc loại phân đoạn sẽ được hiển thị.
- Thứ tự hiển thị của các dòng tuân theo thứ tự chứng từ được chọn.

Báo cáo hiển thị các nhóm tiêu đề gộp và 3 nhóm cột chính:
- Nhóm 1: Gồm các cột từ (1) đến (5).
- Nhóm 2: Gồm các cột từ (6) đến (12).
- Nhóm 3: Gồm các cột từ (13) đến cuối.

#### Phần cuối
Báo cáo bao gồm các dòng tổng và thông tin ký duyệt:
- Dòng tổng cộng.
- Các thông tin về ngày tháng và chữ ký của Trưởng P.KSCPHĐ, Chuyên viên Tổ kinh tế, GĐ BĐHDA và các chữ ký liên quan khác.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT / (1) | - | `line.level or ''` | [?] | [?] | [?] | [?] |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | - | `line.description or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Construction Value Sheet.

| STT / (1) | HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) |
|---|---|
| 1 | Đào móng |
| 2 | Xây tường |
| 3 | Lát gạch |

Phép tính: 1 + 1 + 1 = 3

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
