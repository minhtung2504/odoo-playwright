---
title: Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports:l10n_vn.c119.01gtgt
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) được sử dụng để tổng hợp danh mục hàng hóa, dịch vụ bán ra và số thuế GTGT phải nộp theo từng loại thuế suất. Nhân viên kế toán sử dụng báo cáo này để phục vụ việc kê khai thuế định kỳ. Dữ liệu báo cáo được lấy từ các chứng từ bán hàng và hóa đơn trong kỳ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Xem báo cáo | Không kiểm tra | Hiển thị trên giao diện báo cáo của hệ thống. |
| In PDF | In PDF | Không kiểm tra | Xuất dữ liệu ra định dạng PDF. |
| Xuất Excel | Xuất Excel | Ngày từ và Ngày đến là bắt buộc | Xuất dữ liệu ra định dạng Excel. |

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
*   Công ty: Hệ thống lọc theo Công ty, ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Để đảm bảo chính xác, người dùng cần chọn đúng công ty quản lý dữ liệu hóa đơn trước khi thực hiện lọc các điều kiện khác.
*   Từ ngày và Đến ngày: Chưa xác định [?] và chưa xác định [?].
*   Kiểu, Tháng, Quý, Mẫu báo cáo và Nhóm theo số hóa đơn: Chưa xác định [?] và chưa xác định [?].

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán có liên quan đến việc bán hàng và xuất hóa đơn.
*   Hệ thống lọc các loại thuế thuộc nhóm thuế bán hàng (`type_tax_use` là `sale`) và có thuộc tính thuế GTGT (`is_vat` là `True`).
*   Dữ liệu được lấy dựa trên khoảng ngày từ ngày bắt đầu đến ngày kết thúc được chọn trong báo cáo.
*   Các dòng dữ liệu được nhóm theo nhóm thuế (`tax_group_id`) để hiển thị tiêu đề cho từng nhóm hàng hóa, dịch vụ chịu thuế.
*   Các dòng không thuộc nhóm thuế bán hàng hoặc không có thuộc tính thuế GTGT sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu hiển thị bao gồm số hóa đơn, ngày hóa đơn, khách hàng, mã số thuế, số tiền chưa thuế, số thuế và loại điều chỉnh hóa đơn điện tử.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung về kỳ báo cáo và các điều kiện lọc dữ liệu. Nội dung chính của báo cáo được chia thành các nhóm dựa trên Nhóm thuế (Tax Group).

Mỗi nhóm thuế sẽ hiển thị một dòng tiêu đề định danh (ví dụ: "1. VAT Taxable Goods & Services"). Dưới mỗi dòng tiêu đề là danh sách các dòng dữ liệu chi tiết của hóa đơn và chứng từ bán ra thuộc nhóm thuế đó.

Thứ tự sắp xếp của các dòng dữ liệu trong mỗi nhóm được thực hiện theo số thứ tự nội bộ của nhóm. Các dòng tổng của từng nhóm thuế được hiển thị ngay sau danh sách dữ liệu của nhóm đó.

Các nhóm thuế được sắp xếp theo thứ tự xuất hiện trong hệ thống. Tổng cộng cuối cùng của báo cáo được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình nhóm thuế.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No | `sequence` | Số thứ tự của dòng trong báo cáo. | Tăng dần từ 1. | Số thứ tự (sequence) | [Code] |
| Ký hiệu mẫu hóa đơn | Invoice Form | `invoice_form` | Ký hiệu mẫu hóa đơn được sử dụng. | Lấy từ dữ liệu dòng báo cáo. | Ký hiệu mẫu hóa đơn (invoice_form) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | Ký hiệu của hóa đơn. | Lấy từ dữ liệu dòng báo cáo. | Ký hiệu hóa đơn (serial_no) | [Code] |
| Số hóa đơn | Invoice No | `invoice_no` | Số của hóa đơn. | Lấy từ dữ liệu dòng báo cáo. | Số hóa đơn (invoice_no) | [Code] |
| Ngày, tháng năm phát hành | Date | `accounting_date` | Ngày phát hành hóa đơn. | Lấy từ trường invoice_date. | Ngày phát hành hóa đơn (invoice_date) | [Code] |
| Khách hàng | Customer | `customer` | Tên khách hàng. | Lấy từ trường customer. | Tên khách hàng (customer) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | Mã số thuế của khách hàng. | Lấy từ trường tax_id. | Mã số thuế (tax_id) | [Code] |
| Mặt hàng | Goods | `goods` | Tên mặt hàng. | Lấy từ trường goods. | Mặt hàng (goods) | [?] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị của hàng hóa dịch vụ trước thuế | Lấy từ trường untaxed_amount trong dữ liệu dòng | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Giá trị thuế của hàng hóa dịch vụ | Lấy từ trường taxes trong dữ liệu dòng | Giá trị thuế (taxes) | [Code] |
| Note | Note | `note` | Ghi chú cho dòng dữ liệu | Lấy từ trường note trong dữ liệu dòng | Ghi chú (note) | [Code] |
| STT | No | `sequence` | Số thứ tự của dòng dữ liệu | Tính bằng cách tăng dần sequence trong vòng lặp dữ liệu | Số thứ tự (sequence) | [Code] |
| Ký hiệu hóa đơn | Serial No | `serial_no` | Ký hiệu của hóa đơn. | Lấy từ dữ liệu hóa đơn. | Ký hiệu hóa đơn (serial_no) | [Code] |
| Số hóa đơn | Invoice No | `invoice_no` | Số của hóa đơn. | Lấy từ dữ liệu hóa đơn. | Số hóa đơn (invoice_no) | [Code] |
| Ngày, tháng năm phát hành | Date | `invoice_date` | Ngày phát hành hóa đơn. | Lấy từ dữ liệu hóa đơn. | Ngày, tháng năm phát hành (invoice_date) | [Code] |
| Khách hàng | Customer | `customer` | Tên khách hàng. | Lấy từ dữ liệu khách hàng. | Khách hàng (customer) | [Code] |
| Mã số thuế | Tax Id | `tax_id` | Mã số thuế của khách hàng. | Lấy từ dữ liệu dòng báo cáo. | Mã số thuế (tax_id) | [Code] |
| Giá trị trước thuế | Untaxed Amount | `untaxed_amount` | Giá trị của hàng hóa dịch vụ trước thuế. | Lấy từ dữ liệu dòng báo cáo. | Giá trị trước thuế (untaxed_amount) | [Code] |
| Giá trị thuế | Taxes | `taxes` | Giá trị thuế của hàng hóa dịch vụ. | Lấy từ dữ liệu dòng báo cáo. | Giá trị thuế (taxes) | [Code] |
| Thuế suất | Tax Rate | `tax_rate` | Thuế suất của hàng hóa dịch vụ. | Lấy từ dữ liệu dòng báo cáo nếu có. | Thuế suất (tax_rate) | [Code] |
| Loại điều chỉnh | S-Invoice Adjustment Type | `sinvoice_adjustment_type` | Loại điều chỉnh của hóa đơn. | Lấy từ dữ liệu dòng báo cáo. | Loại điều chỉnh của hóa đơn (sinvoice_adjustment_type) | [Code] |
| Note | Note | `note` | Ghi chú của hóa đơn. | Lấy từ dữ liệu dòng báo cáo. | Ghi chú của hóa đơn (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại đường dẫn: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT).

Hệ thống cung cấp các tùy chọn xuất báo cáo sau:
*   Xem trực tiếp: Xem báo cáo ngay trên giao diện phần mềm.
*   In PDF: Xuất báo cáo ra định dạng tệp PDF.
*   Xuất Excel: Xuất báo cáo ra định dạng tệp Excel.

### Cột báo cáo



### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| STT | Ký hiệu mẫu hóa đơn | Ký hiệu hóa đơn | Số hóa đơn | Ngày, tháng năm phát hành | Khách hàng | Mã số thuế | Mặt hàng | Giá trị trước thuế | Giá trị thuế | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HD01 | HD01-001 | HD01-001 | 01/01/2024 | Công ty A | 0123456789 | Sản phẩm A | 100.000 | 10.000 | Giao hàng |
| 2 | HD01 | HD01-002 | HD01-002 | 02/01/2024 | Công ty B | 0987654321 | Sản phẩm B | 200.000 | 20.000 | Giao hàng |
| 3 | HD01 | HD01-003 | HD01-003 | 03/01/2024 | Công ty C | 1122334455 | Sản phẩm C | 300.000 | 30.000 | Giao hàng |

Phép tính kiểm tra:
100.000 (Giá trị trước thuế) + 10.000 (Giá trị thuế) = 110.000 (Tổng thanh toán)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ trường untaxed_amount trong dữ liệu dòng. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ trường taxes trong dữ liệu dòng. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột Giá trị trước thuế lấy từ đâu?
Lấy từ dữ liệu dòng báo cáo. Nguồn: Giá trị trước thuế. Xem mục 7.

#### Cột Giá trị thuế lấy từ đâu?
Lấy từ dữ liệu dòng báo cáo. Nguồn: Giá trị thuế (taxes). Xem mục 7.

#### Cột STT lấy từ đâu?
Tăng dần từ 1. Nguồn: Số thứ tự (sequence). Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Người dùng cần chọn đúng Công ty quản lý dữ liệu hóa đơn trước khi lọc các điều kiện khác vì hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng.

#### Vì sao số dư đầu kỳ khác với số liệu thực tế?
Người dùng cần chọn đúng Công ty quản lý dữ liệu hóa đơn vì hệ thống lọc theo Công ty và ảnh hưởng đến số dư đầu kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
