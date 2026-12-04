---
title: Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports:l10n_vn.c119.02gtgt
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) được sử dụng để tổng hợp và liệt kê các hóa đơn, chứng từ mua hàng hóa và dịch vụ phục vụ cho việc kê khai thuế GTGT. Kế toán sử dụng báo cáo này để kiểm tra số liệu mua vào theo từng loại hàng hóa và thuế suất. Dữ liệu được lấy từ các chứng từ mua hàng và hóa đơn đầu vào trong kỳ báo cáo.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print Pdf | Không kiểm tra | - |
| Xuất Excel | Print Excel | Ngày từ và Ngày đến là bắt buộc | - |
| Xem báo cáo trực tiếp | View report | Không kiểm tra | - |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | Lọc theo Công ty | Lọc dữ liệu theo đơn vị quản lý. |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Kiểu | month | [?] | [?] |
| Tháng (ẩn theo điều kiện) | 1 | [?] | [?] |
| Quý (ẩn theo điều kiện) | I | [?] | [?] |
| Tài khoản phân tích | - | [?] | [?] |
| Đối tác | - | [?] | [?] |
| Mẫu báo cáo | standard | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống chưa xác định [?] cách lọc dữ liệu dựa trên khoảng thời gian này, và hệ thống chưa xác định [?] ảnh hưởng của nó lên các dòng phát sinh hoặc tổng cộng. Để tránh sai sót, cần kiểm tra lại cách hệ thống xử lý ngày bắt đầu và ngày kết thúc trong báo cáo.
*   Kiểu và Tháng: Hệ thống chưa xác định [?] cách lọc dữ liệu theo kiểu và tháng, và hệ thống chưa xác định [?] ảnh hưởng của chúng đến dữ liệu hiển thị. Cần xác nhận cách hệ thống lọc dữ liệu theo các tiêu chí này để đảm bảo báo cáo chính xác.
*   Quý và Tháng: Hệ thống chưa xác định [?] cách lọc dữ liệu theo quý và tháng, và hệ thống chưa xác định [?] ảnh hưởng của chúng đến các dòng tổng hoặc cuối kỳ. Cần kiểm tra cách hệ thống kết hợp các bộ lọc thời gian này để tránh hiển thị sai dữ liệu.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ mua vào dựa trên các thông tin cấu hình trong báo cáo.
*   Hệ thống lọc dữ liệu dựa trên khoảng ngày từ trường Ngày bắt đầu đến Ngày kết thúc.
*   Dữ liệu được lọc theo loại tài khoản và các điều kiện lọc từ báo cáo.
*   Các dòng dữ liệu được lấy từ nội dung báo cáo sau khi đã qua xử lý chuẩn hóa.
*   Các dòng không thuộc các loại tài khoản hoặc không có trong cấu hình mẫu của báo cáo sẽ bị loại bỏ.
*   Dữ liệu hiển thị bao gồm số tiền chưa thuế và tiền thuế tương ứng với từng loại hàng hóa, dịch vụ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các tiêu đề nhóm dựa trên loại hàng hóa và dịch vụ. Nội dung báo cáo được chia thành các khối dựa trên các loại hàng hóa sau:
*   Hàng hóa và dịch vụ chịu thuế GTGT cho sản xuất, kinh doanh đủ điều kiện khấu trừ thuế GTGT.
*   Hàng hóa và dịch vụ miễn thuế GTGT cho sản xuất, kinh doanh.
*   Hàng hóa và dịch vụ chịu thuế và miễn thuế GTGT cho sản xuất, kinh doanh đủ điều kiện khấu trừ thuế GTGT.
*   Hàng hóa và dịch vụ cho các dự án đầu tư đủ điều kiện khấu trừ thuế GTGT.

Thứ tự sắp xếp của các dòng dữ liệu trong mỗi nhóm được đánh số thứ tự tăng dần. Mỗi nhóm đều có dòng tổng nằm ở cuối mỗi nhóm để hiển thị tổng số tiền chưa thuế và tổng thuế của nhóm đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No | `sequence` | Số thứ tự của dòng báo cáo. | Lấy từ trường sequence. | Số thứ tự (sequence) | [Code] |
| Ký hiệu mẫu hóa đơn | Invoice Form | `invoice_form` | Ký hiệu mẫu hóa đơn được sử dụng. | Lấy từ trường invoice_form. | Ký hiệu mẫu hóa đơn (invoice_form) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | Ký hiệu hóa đơn của từng dòng. | Lấy từ trường serial_no. | Ký hiệu hóa đơn (serial_no) | [Code] |
| Số hóa đơn | Invoice No | `invoice_no` | Số của hóa đơn. | Lấy từ trường invoice_no. | Số hóa đơn (invoice_no) | [Code] |
| Ngày, tháng năm phát hành | Date | `accounting_date` | Ngày phát hành hóa đơn hoặc chứng từ mua vào. | Lấy từ trường ngày phát hành. | Ngày phát hành (accounting_date) | [Code] |
| Nhà cung cấp | Vendor | `vendor` | [?] | Lấy từ trường nhà cung cấp. | Nhà cung cấp (vendor) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | [?] | Lấy từ trường mã số thuế. | Mã số thuế (tax_id) | [Code] |
| Mặt hàng | Goods | `goods` | [?] | Lấy từ trường mặt hàng. | Mặt hàng (goods) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị của hàng hóa dịch vụ trước khi tính thuế. | Lấy từ trường untaxed_amount. | Giá trị trước thuế (untaxed_amount) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | Tỷ lệ thuế suất áp dụng cho hàng hóa dịch vụ. | Lấy từ trường tax_rate. | Thuế suất (tax_rate) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Số tiền thuế GTGT. | Lấy từ trường taxes. | Giá trị thuế (taxes) | [Code] |
| Note | Note | `note` | Ghi chú cho dòng dữ liệu. | Lấy từ trường note. | Ghi chú (note) | [?] |
| STT | No | `sequence` | Số thứ tự của dòng báo cáo. | Lấy từ trường sequence. | Số thứ tự (sequence) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | Ký hiệu của hóa đơn. | Lấy từ trường serial_no. | Ký hiệu hóa đơn (serial_no) | [Code] |
| Số hóa đơn | Invoice No | `invoice_no` | Số của hóa đơn. | Lấy từ trường invoice_no. | Số hóa đơn (invoice_no) | [Code] |
| Ngày, tháng năm phát hành | Date | `invoice_date` | Ngày phát hành hóa đơn. | Lấy từ trường invoice_date. | Ngày phát hành (invoice_date) | [Code] |
| Nhà cung cấp | Vendor | `vendor` | Tên nhà cung cấp. | Lấy từ dữ liệu dòng. | Tên nhà cung cấp (vendor) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | [?] | Lấy từ dữ liệu dòng. | Mã số thuế (tax_id) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | [?] | Lấy từ dữ liệu dòng. | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | [?] | Lấy từ dữ liệu dòng. | Giá trị thuế (taxes) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | Cho biết tỷ lệ thuế suất. | Lấy từ dữ liệu dòng báo cáo. | Thuế suất (tax_rate) | [?] |
| Note | Note | `note` | Ghi chú bổ sung cho báo cáo | Lấy từ trường Note | Ghi chú bổ sung cho báo cáo (Note) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Dòng tổng được tính toán dựa trên dữ liệu từ các dòng dữ liệu chi tiết trong từng nhóm hàng hóa, dịch vụ.
- Công thức: Tổng cộng các giá trị tại trường Số tiền chưa thuế và Tổng thuế của các dòng dữ liệu thuộc cùng một nhóm.
- Quy tắc làm tròn: Chưa xác định [?].
- Quy tắc ngày: Chưa xác định [?].

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT).

Hệ thống cung cấp các tùy chọn xuất báo cáo sau:
*   Xem trực tiếp: Xem dữ liệu trên giao diện web.
*   In PDF: Xuất báo cáo định dạng PDF.
*   Xuất Excel: Xuất báo cáo định dạng Excel.

### Bảng cột



### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| STT | Ký hiệu mẫu hóa đơn | Ký hiệu hóa đơn | Số hóa đơn | Ngày, tháng năm phát hành | Nhà cung cấp | Mã số thuế | Mặt hàng | Giá trị trước thuế | Thuế suất | Giá trị thuế | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 000001 | HD001 | 01/01/2024 | NCC A | 123456 | Sản phẩm A | 1000000 | 10% | 100000 | Ghi chú 1 |
| 2 | 1 | 000002 | HD002 | 02/01/2024 | NCC B | 654321 | Sản phẩm B | 2000000 | 8% | 160000 | Ghi chú 2 |
| 3 | 1 | 000003 | HD003 | 03/01/2024 | NCC C | 999999 | Sản phẩm C | 500000 | 10% | 50000 | Ghi chú 3 |

Phép tính kiểm tra:
1000000 + 100000 = 1100000 (Giá trị trước thuế + Giá trị thuế = Tổng thanh toán)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ trường untaxed_amount. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ trường taxes. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ dữ liệu dòng. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ dữ liệu dòng. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột STT lấy từ đâu?
Lấy từ trường sequence. Nguồn: Số thứ tự (sequence). Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Hệ thống chưa xác định [?] cách lọc dữ liệu dựa trên Từ ngày và Đến ngày, hoặc các tiêu chí Kiểu, Tháng, Quý.

#### Vì sao số tổng cộng khác số tổng cuối cùng?
Dòng tổng được tính toán dựa trên dữ liệu từ các dòng dữ liệu chi tiết trong từng nhóm hàng hóa, dịch vụ. Quy tắc làm tròn và quy tắc ngày chưa xác định [?].

#### Vì sao báo cáo thiếu dòng?
Hệ thống chưa xác định [?] cách lọc dữ liệu dựa trên các bộ lọc Công ty, Từ ngày, Đến ngày, Kiểu, Tháng, Quý, Tài khoản phân tích, Đối tác, và Mẫu báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
