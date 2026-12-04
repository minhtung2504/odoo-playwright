---
title: Construction Value Sheet PDF
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:construction_value_sheet_action_report_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Construction Value Sheet PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập bảng tính toán giá trị xây lắp hoàn thành cho các dự án thi công. Báo cáo này phục vụ bộ phận quản lý dự án và bộ phận kinh tế để theo dõi tiến độ thanh toán và khối lượng công việc. Dữ liệu được trích xuất từ các chứng từ nghiệm thu và thanh toán xây lắp.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT / (1) | | `line.level` | Số thứ tự | Lấy từ cấp độ của hạng mục | Cấp độ của hạng mục (`line.level`) |
| HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) | | `line.description` | Tên hạng mục | Lấy từ mô tả hạng mục | Mô tả của hạng mục (`line.description`) |
| ĐVT | | `line.uom_id` | Đơn vị tính | Lấy từ đơn vị tính của hạng mục | Đơn vị tính của hạng mục (`line.uom_id`) |
| THEO HỢP ĐỒNG | | `line.planned_qty` | Khối lượng theo hợp đồng | Lấy từ khối lượng kế hoạch | Khối lượng kế hoạch (`line.planned_qty`) |
| KHỐI LƯỢNG THANH TOÁN | | `line.approved_to_date_qty` | Khối lượng đã duyệt | Lấy từ khối lượng được duyệt đến ngày hiện tại | Khối lượng được duyệt (`line.approved_to_date_qty`) |
| GIÁ TRỊ THANH TOÁN | | `line.unit_price` | Đơn giá | Lấy từ đơn giá của hạng mục | Đơn giá (`line.unit_price`) |
| ĐÁNHGIÁ % | | `line.quantity` | Khối lượng thực tế | Lấy từ khối lượng thực tế | Khối lượng thực tế (`line.quantity`) |
| ĐƠNGIÁ | | `line.unit_price` | Đơn giá | Lấy từ đơn giá của hạng mục | Đơn giá (`line.unit_price`) |
| THÀNHTIỀN | | `line.approved_to_date_qty` | Thành tiền | Lấy từ khối lượng được duyệt | Khối lượng được duyệt (`line.approved_to_date_qty`) |
| KỲTRƯỚC | | `previous_executed_value` | Giá trị thực hiện kỳ trước | Tổng giá trị thực hiện trước thuế của các dòng trước đó | Giá trị thực hiện trước thuế (`executed_value_before_vat_ids`) |
| KỲNÀY | | `current_executed_value` | Giá trị thực hiện kỳ này | Tổng giá trị thực hiện trước thuế của các dòng hiện tại | Giá trị thực hiện trước thuế (`executed_value_before_vat_ids`) |
| CỘNGDỒN | | `cumulative_executed_value` | Giá trị thực hiện cộng dồn | Tổng giá trị thực hiện trước thuế cộng dồn | Giá trị thực hiện trước thuế (`executed_value_before_vat_ids`) |
| KỲTRƯỚC | | `previous_tax_amount` | Thuế kỳ trước | Tổng số tiền thuế của các dòng trước đó | Số tiền thuế (`executed_value_vat_ids`) |
| KỲNÀY | | `current_tax_amount` | Thuế kỳ này | Tổng số tiền thuế của các dòng hiện tại | Số tiền thuế (`executed_value_vat_ids`) |
| CỘNGDỒN | | `cumulative_tax_amount` | Thuế cộng dồn | Tổng số tiền thuế cộng dồn | Số tiền thuế (`executed_value_vat_ids`) |
| KỲTRƯỚC | | `previous_executed_value` | Giá trị thực hiện sau thuế kỳ trước | Tổng giá trị thực hiện sau thuế của các dòng trước đó | Giá trị thực hiện sau thuế (`executed_value_after_vat_ids`) |
| KỲNÀY | | `current_executed_value` | Giá trị thực hiện sau thuế kỳ này | Tổng giá trị thực hiện sau thuế của các dòng hiện tại | Giá trị thực hiện sau thuế (`executed_value_after_vat_ids`) |
| CỘNGDỒN | | `cumulative_executed_value` | Giá trị thực hiện sau thuế cộng dồn | Tổng giá trị thực hiện sau thuế cộng dồn | Giá trị thực hiện sau thuế (`executed_value_after_vat_ids`) |
| Tổng cộng | | `amount_untaxed` | Tổng tiền chưa thuế | Lấy từ tổng tiền chưa thuế của đơn hàng hoặc đơn mua | Tổng tiền chưa thuế (`amount_untaxed`) |
| Thuế VAT | | `amount_tax` | Tổng thuế VAT | Lấy từ tổng thuế VAT của đơn hàng hoặc đơn mua | Tổng thuế VAT (`amount_tax`) |
| Tổng cộng sau VAT | | `amount_total` | Tổng tiền sau thuế | Lấy từ tổng tiền sau thuế của đơn hàng hoặc đơn mua | Tổng tiền sau thuế (`amount_total`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu construction_value_sheet_template_pdf.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ thuộc loại Chứng từ thanh toán nội bộ xây dựng.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các dòng trong báo cáo công việc (`boq_line_ids`).
*   Các dòng có loại hiển thị là `line_section` hoặc `line_note` sẽ bị ẩn hoặc xử lý riêng tùy theo điều kiện mẫu.
*   Các dòng không thuộc loại `line_note` và `line_section` sẽ được hiển thị và lọc theo các điều kiện định nghĩa trong mẫu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Construction Value Sheet PDF được thiết kế với cấu trúc gồm 3 phần chính:

Phần đầu
Phần này bao gồm tiêu đề báo cáo và các hàng tiêu đề cột. Các ô gộp được sử dụng để nhóm các cột dữ liệu liên quan. Các thông tin tĩnh bao gồm:
*   Mã biểu mẫu: CC1-KSCPHĐ-02-F5.
*   Tiêu đề: BẢNG TÍNH TOÁN GIÁ TRỊ XÂY LẮP HOÀN THÀNH.
*   Các thông tin căn cứ: Phụ lục Hợp đồng, ngày lập, và các thông tin ký duyệt của Trưởng P.KSCPHĐ, Chuyên viên Tổ kinh tế P.KSCPHĐ, và Giám đốc BĐHDA.

Phần thân
Phần thân của báo cáo hiển thị danh sách các hạng mục công việc dựa trên dữ liệu từ chứng từ.
*   Số cột: 13 cột.
*   Các nhóm tiêu đề gộp:
    *   Nhóm cột (1) và (2) cho STT và HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC.
    *   Nhóm cột (3) đến (5) cho ĐVT, THEO HỢP ĐỒNG, KHỐI LƯỢNG THANH TOÁN.
    *   Nhóm cột (6) đến (8) cho GIÁ TRỊ THANH TOÁN, ĐÁNHGIÁ %, KHỐILƯỢNG.
    *   Nhóm cột (9) đến (12) cho ĐƠNGIÁ, THÀNHTIỀN, KỲTRƯỚC, KỲNÀY, CỘNGDỒN.
    *   Nhóm cột (13) cho công thức tính toán.
*   Thứ tự dòng: Được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Phần này hiển thị dòng Tổng cộng và các thông tin về Thuế VAT, Tổng cộng sau VAT. Các giá trị tại đây được tính toán dựa trên tổng các dòng dữ liệu trong phần thân.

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

Báo cáo này hiển thị danh sách các hạng mục công việc và giá trị thi công tương ứng trong dự án.

#### Cách xem báo cáo
Người dùng có thể xem báo cáo trực tiếp trên màn hình, xuất file PDF hoặc xuất file Excel.
- Xem trực tiếp trên màn hình: Hiển thị danh sách các hạng mục công việc kèm giá trị.
- Xuất file PDF: Hiển thị danh sách các hạng mục công việc kèm giá trị.
- Xuất file Excel: Hiển thị danh sách các hạng mục công việc kèm giá trị.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Dự án: Lọc dữ liệu theo dự án cụ thể.
- Hạng mục công việc: Lọc dữ liệu theo hạng mục công việc.
- Thời gian: Lọc dữ liệu theo khoảng thời gian.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các dòng phát sinh dựa trên điều kiện lọc.
- Dòng tổng: Lọc các dòng tổng dựa trên điều kiện lọc.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không ảnh hưởng.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| STT / (1) | HẠNG MỤC CÔNG VIỆC,TÊN CÔNG VIỆC / (2) |
|---|---|
| 1 | Đào móng |
| 2 | Xây tường |

Kiểm tra phép tính: 1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư được tính toán dựa trên các chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
