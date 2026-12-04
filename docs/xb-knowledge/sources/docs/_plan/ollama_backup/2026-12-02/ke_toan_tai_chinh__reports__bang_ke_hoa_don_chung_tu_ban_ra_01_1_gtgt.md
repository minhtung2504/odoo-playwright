---
title: Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports:l10n_vn.c119.01gtgt
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) được sử dụng để tổng hợp dữ liệu hóa đơn và chứng từ bán ra phục vụ việc kê khai thuế GTGT. Nhân viên kế toán sử dụng báo cáo này để kiểm tra và đối chiếu số liệu bán ra từ các chứng từ phát sinh trong kỳ. Dữ liệu được lấy từ các bút toán và hóa đơn bán hàng có phát sinh trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | View report | Không kiểm tra | Xem trực tiếp trên giao diện hệ thống. |
| In PDF | Print Pdf | Không kiểm tra | Xuất file định dạng PDF. |
| Xuất Excel | Print Excel | Ngày từ và Ngày đến là bắt buộc | Xuất file định dạng Excel. |

> **Lưu ý:** Khi thực hiện xuất Excel, hệ thống yêu cầu bắt buộc phải nhập đầy đủ thông tin Ngày từ và Ngày đến. Nếu thiếu thông tin này, hệ thống sẽ hiển thị thông báo lỗi.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty | Công ty đang chọn | Lọc theo Công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Kiểu | month | [?] | [?] |
| Tháng (ẩn theo điều kiện) | 1 | [?] | [?] |
| Quý (ẩn theo điều kiện) | I | [?] | [?] |
| Mẫu báo cáo | standard | [?] | [?] |
| Nhóm theo số hóa đơn | Bật | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Công ty và Từ ngày/Đến ngày: Khi chọn Công ty, hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Tuy nhiên, vì các thông tin về lọc theo Từ ngày và Đến ngày chưa xác định [?], người dùng cần kiểm tra kỹ sự kết hợp giữa Công ty và khoảng thời gian để đảm bảo dữ liệu hiển thị đúng kỳ kế toán.
*   Công ty và Kiểu: Khi chọn Công ty, hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Vì thông tin về lọc theo Kiểu chưa xác định [?], người dùng cần lưu ý cách hệ thống gộp nhóm dữ liệu khi chọn loại báo cáo khác nhau.
*   Công ty và Nhóm theo số hóa đơn: Khi chọn Công ty, hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Vì thông tin về Nhóm theo số hóa đơn chưa xác định [?], người dùng cần kiểm tra xem việc bật hoặc tắt tính năng này có làm thay đổi cách hiển thị các dòng phát sinh hay không.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán có liên quan đến việc bán hàng hóa, dịch vụ.
*   Hệ thống lọc các loại thuế thuộc nhóm thuế bán hàng (`type_tax_use` là `sale`) và có thuộc tính thuế GTGT (`is_vat` là `True`).
*   Dữ liệu được lọc dựa trên khoảng ngày từ ngày bắt đầu đến ngày kết thúc do người dùng chọn trên giao diện.
*   Hệ thống chỉ lấy các dòng dữ liệu có mã số thuế và thông tin hóa đơn hợp lệ từ nội dung báo cáo.
*   Các dòng không thuộc nhóm thuế bán hàng hoặc không có thông tin hóa đơn sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được nhóm theo nhóm thuế để hiển thị tiêu đề và các dòng chi tiết cho từng loại thuế.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng tiêu đề nhóm thuế. Nội dung báo cáo được chia thành các khối dựa trên nhóm thuế (Tax Group). Mỗi nhóm thuế bao gồm tiêu đề nhóm và các dòng dữ liệu chi tiết của hóa đơn, chứng từ bán ra thuộc nhóm đó.

Thứ tự sắp xếp các dòng dữ liệu trong mỗi nhóm là theo số thứ tự (Sequence) được định nghĩa trong hệ thống. Dòng tổng của mỗi nhóm thuế nằm ngay sau các dòng dữ liệu thuộc nhóm đó.

> **Lưu ý:** Hệ thống tự động tính toán và hiển thị tiêu đề nhóm thuế dựa trên loại thuế và số thứ tự của nhóm. Nếu một nhóm thuế thuộc loại miễn thuế, tiêu đề sẽ hiển thị là "NO VAT Taxable Goods & Services". Các nhóm thuế khác hiển thị kèm theo số tiền thuế tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No | `sequence` | Số thứ tự của dòng dữ liệu | Lấy từ biến sequence tăng dần trong vòng lặp dữ liệu | Số thứ tự (sequence) | [Code] |
| Ký hiệu mẫu hóa đơn | Invoice Form | `invoice_form` | [?] | [?] | [?] | [?] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | [?] | [?] | [?] | [?] |
| Số hóa đơn | Invoice No | `invoice_no` | [?] | [?] | [?] | [?] |
| Ngày, tháng năm phát hành | Date | `accounting_date` | [?] | [?] | [?] | [?] |
| Khách hàng | Customer | `customer` | Tên khách hàng | Lấy từ dữ liệu báo cáo | Tên khách hàng (customer) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | Mã số thuế của khách hàng | Lấy từ dữ liệu báo cáo | Mã số thuế (tax_id) | [Code] |
| Mặt hàng | Goods | `goods` | Tên mặt hàng | Chưa xác định [?] | Mặt hàng (goods) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị hàng hóa trước thuế | Lấy từ dữ liệu báo cáo | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Giá trị thuế | Lấy từ dữ liệu báo cáo | Giá trị thuế (taxes) | [Code] |
| Note | Note | `note` | Ghi chú cho dòng dữ liệu. | Lấy từ trường note. | Ghi chú (note) | [Code] |
| STT | No | `sequence` | Số thứ tự của dòng dữ liệu. | Tính bằng cách tăng dần từ 1 cho mỗi dòng dữ liệu. | Số thứ tự (sequence) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | Ký hiệu hóa đơn. | Lấy từ trường serial_no. | Ký hiệu hóa đơn (serial_no) | [Code] |
| Số hóa đơn | Invoice No | `invoice_no` | Số hóa đơn. | Lấy từ trường invoice_no. | Số hóa đơn (invoice_no) | [Code] |
| Ngày, tháng năm phát hành | Date | `invoice_date` | Ngày, tháng năm phát hành. | Lấy từ trường invoice_date. | Ngày, tháng năm phát hành (invoice_date) | [Code] |
| Khách hàng | Customer | `customer` | Tên khách hàng | Lấy từ dữ liệu hóa đơn | Tên khách hàng (customer) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | Mã số thuế của khách hàng | Lấy từ dữ liệu hóa đơn | Mã số thuế (tax_id) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị hàng hóa dịch vụ trước thuế | Lấy từ dữ liệu hóa đơn | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Số tiền thuế | Lấy từ dữ liệu hóa đơn | Số tiền thuế (taxes) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | Thuế suất | Lấy từ dữ liệu hóa đơn nếu có | Thuế suất (tax_rate) | [Code] |
| Loại điều chỉnh | S-Invoice Adjustment Type | `sinvoice_adjustment_type` | Loại điều chỉnh của hóa đơn điện tử. | Lấy từ dữ liệu hàng hóa dịch vụ chịu thuế GTGT. | Loại điều chỉnh của hóa đơn điện tử (sinvoice_adjustment_type) | [Code] |
| Note | Note | `note` | Ghi chú cho hóa đơn. | Lấy từ dữ liệu hàng hóa dịch vụ chịu thuế GTGT. | Ghi chú cho hóa đơn (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Ký hiệu mẫu hóa đơn | Ký hiệu hóa đơn | Số hóa đơn | Ngày, tháng năm phát hành | Khách hàng | Mã số thuế | Mặt hàng | Giá trị trước thuế | Giá trị thuế | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mẫu 01 | 000001 | HD001 | 01/01/2024 | Công ty A | 0123456789 | Sản phẩm X | 100.000 | 10.000 | Giao hàng |
| 2 | Mẫu 01 | 000002 | HD002 | 02/01/2024 | Công ty B | 9876543210 | Sản phẩm Y | 200.000 | 20.000 | Giao hàng |
| 3 | Mẫu 01 | 000003 | HD003 | 03/01/2024 | Công ty C | 1122334455 | Sản phẩm Z | 300.000 | 30.000 | Giao hàng |

Số liệu minh họa:
100.000 (Giá trị trước thuế) + 10.000 (Giá trị thuế) = 110.000 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ dữ liệu báo cáo. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ dữ liệu báo cáo. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ dữ liệu hóa đơn. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ dữ liệu hóa đơn. Nguồn: Số tiền thuế (taxes). Xem mục 7.

#### Cột STT lấy từ đâu?
Lấy từ biến sequence tăng dần trong vòng lặp dữ liệu. Nguồn: Số thứ tự (sequence). Xem mục 7.

#### Vì sao số liệu báo cáo bị thay đổi khi chọn Công ty?
Hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng.

#### Vì sao báo cáo thiếu hoặc thừa dòng khi chọn Công ty và Từ ngày/Đến ngày?
Thông tin về lọc theo Từ ngày và Đến ngày chưa xác định [?].

#### Vì sao báo cáo thay đổi khi chọn Công ty và Kiểu?
Thông tin về lọc theo Kiểu chưa xác định [?].

#### Vì sao báo cáo thay đổi khi chọn Công ty và Nhóm theo số hóa đơn?
Thông tin về Nhóm theo số hóa đơn chưa xác định [?].

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
