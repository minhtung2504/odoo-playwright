---
title: Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports:l10n_vn.c119.02gtgt
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) được sử dụng để tổng hợp và liệt kê các hóa đơn, chứng từ mua hàng hóa và dịch vụ phục vụ cho việc kê khai thuế GTGT. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số liệu mua vào theo từng loại hàng hóa và thuế suất. Dữ liệu được trích xuất từ các chứng từ mua vào trong kỳ dựa trên các điều kiện lọc về thời gian và loại hàng hóa. Báo cáo này tuân thủ mẫu biểu quy định tại mẫu 01-2/GTGT.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Xem báo cáo | Không kiểm tra | Hiển thị trên giao diện người dùng thông qua `account_report`. |
| In PDF | In PDF | Không kiểm tra | Xuất dữ liệu định dạng PDF dựa trên cấu hình báo cáo. |
| Xuất Excel | Xuất Excel | Ngày bắt đầu và Ngày kết thúc là bắt buộc | Hệ thống kiểm tra và báo lỗi nếu thiếu thông tin ngày. Dữ liệu được xuất ra định dạng XLSX. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | Lọc theo Công ty | Lọc dữ liệu theo Công ty. |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Kiểu | month | [?] | [?] |
| Tháng (ẩn theo điều kiện) | 1 | [?] | [?] |
| Quý (ẩn theo điều kiện) | I | [?] | [?] |
| Tài khoản phân tích | - | [?] | [?] |
| Đối tác | - | [?] | [?] |
| Mẫu báo cáo | standard | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày không được chọn: Hệ thống chưa xác định [?] cách lọc dữ liệu khi thiếu khoảng thời gian, có thể dẫn đến việc hiển thị toàn bộ dữ liệu hoặc không có dữ liệu nào. Để tránh lỗi, luôn chọn khoảng thời gian cụ thể.
*   Kiểu và Tháng hoặc Quý: Hệ thống chưa xác định [?] cách kết hợp giữa kiểu báo cáo và đơn vị thời gian khi cả hai đều được chọn. Cần kiểm tra kỹ sự tương quan giữa loại báo cáo và kỳ lập báo cáo để đảm bảo số liệu chính xác.
*   Công ty và Đối tác: Khi chọn cả hai, hệ thống lọc dữ liệu theo Công ty và Đối tác. Để tránh bỏ sót dữ liệu, hãy đảm bảo chọn đúng Công ty quản lý đối tác đó trước khi lọc theo tên đối tác.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng dữ liệu trong nội dung báo cáo được trích xuất từ wizard Báo cáo thuế GTGT.
*   Hệ thống lọc dữ liệu dựa trên các tùy chọn từ wizard bao gồm khoảng ngày từ Ngày bắt đầu đến Ngày kết thúc và các điều kiện lọc khác từ phương thức `_get_report_filter_options`.
*   Các dòng dữ liệu được chuẩn hóa qua hàm `_c119_02gtgt_normalize_row` trước khi đưa vào báo cáo.
*   Dữ liệu hiển thị bao gồm các nhóm hàng hóa dịch vụ dựa trên cấu hình từ `account.chart.template`.
*   Các dòng không thuộc các loại hàng hóa dịch vụ được định nghĩa trong `tag_titles` sẽ bị loại bỏ khỏi báo cáo.
*   Hệ thống tính toán tổng tiền chưa thuế và tổng thuế cho từng nhóm hàng hóa dịch vụ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các tiêu đề nhóm dựa trên loại hàng hóa và dịch vụ. Nội dung báo cáo được chia thành các khối dựa trên các loại hàng hóa sau:
*   Hàng hóa và dịch vụ chịu thuế GTGT gộp cho sản xuất, kinh doanh được khấu trừ thuế GTGT.
*   Hàng hóa và dịch vụ không chịu thuế GTGT cho sản xuất, kinh doanh.
*   Hàng hóa và dịch vụ chịu thuế và không chịu thuế GTGT cho sản xuất, kinh doanh được khấu trừ thuế GTGT.
*   Hàng hóa và dịch vụ cho các dự án đầu tư được khấu trừ thuế GTGT.

Thứ tự sắp xếp của các nhóm này được xác định bởi biến `sequence_vat` bắt đầu từ 1.

Mỗi nhóm hàng hóa bao gồm các dòng dữ liệu chi tiết và một dòng tổng cho nhóm đó. Dòng tổng hiển thị tổng số tiền chưa thuế và tổng thuế của nhóm tương ứng.

Các dòng tổng của từng nhóm được cộng dồn để tạo thành tổng cộng cuối cùng của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No | `sequence` | Số thứ tự của dòng báo cáo | Tăng dần từ 1 cho mỗi dòng dữ liệu | Số thứ tự (sequence) | [Code] |
| Ký hiệu mẫu hóa đơn | Invoice Form | `invoice_form` | [?] | [?] | [?] | [?] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | [?] | [?] | [?] | [?] |
| Số hóa đơn | Invoice No | `invoice_no` | [?] | [?] | [?] | [?] |
| Ngày, tháng năm phát hành | Date | `accounting_date` | [?] | [?] | [?] | [?] |
| Nhà cung cấp | Vendor | `vendor` | [?] | Lấy từ dữ liệu báo cáo | Tên nhà cung cấp (vendor) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | [?] | Lấy từ dữ liệu báo báo cáo | Mã số thuế (tax_id) | [Code] |
| Mặt hàng | Goods | `goods` | [?] | Lấy từ dữ liệu báo cáo | Mặt hàng (goods) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | [?] | Tổng cộng giá trị trước thuế của các mặt hàng trong cùng một nhóm | Giá trị trước thuế (untaxed_amount) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | [?] | [?] | Thuế suất (tax__rate) | [Code] |
| Giá trị thuế | Taxes | `taxes` | [?] | Lấy từ trường taxes trong dữ liệu dòng báo cáo. | Giá trị thuế (taxes) | [Code] |
| Note | Note | `note` | [?] | Lấy từ trường note trong dữ liệu dòng báo cáo. | Ghi chú (note) | [?] |
| STT | No | `sequence` | [?] | Lấy từ trường sequence trong dữ liệu dòng báo cáo. | Số thứ tự (sequence) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | [?] | Lấy từ trường serial_no trong dữ liệu dòng báo cáo. | Ký hiệu hóa đơn (serial_no) | [?] |
| Số hóa đơn | Invoice No | `invoice_no` | [?] | Lấy từ trường invoice_no trong dữ liệu dòng báo cáo. | Số hóa đơn (invoice_no) | [?] |
| Ngày, tháng năm phát hành | Date | `invoice_date` | Ngày, tháng năm phát hành | Lấy từ trường Ngày, tháng năm phát hành (invoice_date) | Ngày, tháng năm phát hành (invoice_date) | [Code] |
| Nhà cung cấp | Vendor | `vendor` | Nhà cung cấp | Lấy từ trường Nhà cung cấp (vendor) | Nhà cung cấp (vendor) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | Mã số thuế | Lấy từ trường Mã số thuế (tax_id) | Mã số thuế (tax_id) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị trước thuế | Lấy từ trường Giá trị trước thuế (untaxed_amount) | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Giá trị thuế | Lấy từ trường Giá trị thuế (taxes) | Giá trị thuế (taxes) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | Thuế suất | Lấy từ dữ liệu báo cáo | Thuế suất (tax_rate) | [?] |
| Note | Note | `note` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Dòng tổng được tính toán cho từng nhóm hàng hóa, dịch vụ dựa trên các loại thuế và điều kiện loại trừ.
- Tổng số tiền chưa thuế: Tổng cộng của cột Số tiền chưa thuế trong nhóm hàng hóa tương ứng.
- Tổng tiền thuế: Tổng cộng của cột Tiền thuế trong nhóm hàng hóa tương ứng.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Quy tắc làm tròn
Chưa xác định [?].

Quy tắc ngày
Dữ liệu được lọc dựa trên khoảng thời gian từ ngày bắt đầu đến ngày kết thúc được chọn trong báo cáo.

## 9. Ví dụ
| STT | Ký hiệu mẫu hóa đơn | Ký hiệu hóa đơn | Số hóa đơn | Ngày, tháng năm phát hành | Nhà cung cấp | Mã số thuế | Mặt hàng | Giá trị trước thuế | Thuế suất | Giá trị thuế | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mẫu A | 12345 | HD001 | 01/01/2024 | Công ty A | 0101234567 | Laptop | 10,000,000 | 10% | 1,000,000 | |
| 2 | Mẫu A | 12346 | HD002 | 02/01/2024 | Công ty B | 0102345678 | Chuột | 500,000 | 10% | 50,000 | |
| 3 | Mẫu B | 54321 | HD003 | 03/01/2024 | Công ty A | 0101234567 | Bàn phím | 1,000,000 | 10% | 100,000 | |

Phép tính kiểm tra:
Giá trị trước thuế (10,000,000) + Giá trị thuế (1,000,000) = Tổng thanh toán (11,000,000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giá trị trước thuế lấy từ đâu?
Tổng cộng giá trị trước thuế của các mặt hàng trong cùng một nhóm. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ trường taxes trong dữ liệu dòng báo cáo. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ trường Giá trị trước thuế (untaxed_amount). Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ trường Giá trị thuế (taxes). Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột STT lấy từ đâu?
Tăng dần từ 1 cho mỗi dòng dữ liệu. Nguồn: Số thứ tự (sequence). Xem mục 7.

#### Vì sao báo cáo thiếu dữ liệu khi chọn Công ty và Đối tác?
Hệ thống lọc dữ liệu theo cả Công ty và Đối tác. Cần chọn đúng Công ty quản lý đối tác đó trước khi lọc theo tên đối tác.

#### Vì sao báo cáo không hiển thị dữ liệu khi không chọn Từ ngày và Đến ngày?
Hệ thống chưa xác định [?] cách lọc dữ liệu khi thiếu khoảng thời gian. Người dùng cần chọn khoảng thời gian cụ thể để tránh lỗi.

#### Vì sao dòng tổng của nhóm hàng hóa, dịch vụ không khớp với tổng số tiền chưa thuế?
Dòng tổng được tính toán cho từng nhóm hàng hóa, dịch vụ dựa trên các loại thuế và luôn điều kiện loại trừ.

#### Vì sao báo cáo thiếu dòng tổng riêng cho Số dư đầu kỳ và Số dư cuối kỳ?
Số dư đầu kỳ và Số dư cuối kỳ không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
