---
title: Thanh toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.payment
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chưa thanh toán sang Thanh toán một phần hoặc Đã thanh toán
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Get Outstanding, Mở sổ nhật ký đích, button_open_invoices, button_open_statement_lines, button_open_journal_entry, Transfers, Xem giải ngân khoản vay, Xem hoàn tiền, Mở báo cáo chi phí, Refund, Reset To Draft, Cancel, Request Cancel, Mark as Sent, Unmark as Sent, Generate Number, Add, one of those bills, one of those payments, one of those expenses
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Invoicing, Banking & Cash, Employees

## Hỏi đáp nhanh

#### Thanh toán: Làm thế nào để lấy số cho chứng từ?
Cách hỏi khác: Cách tạo số cho thanh toán; Cách lấy số chứng từ
Nhấn nút Generate Number. Hệ thống hiển thị thông báo xác nhận và tạo số cho chứng từ sau khi người dùng nhấn xác nhận.
Xem mục Lấy số chứng từ.

#### Thanh toán: Làm thế nào để lấy các dòng bút toán chờ thanh toán?
Cách hỏi khác: Cách lấy dòng bút toán chờ; Lấy dữ liệu bút toán chờ
Nhấn nút Get Outstanding. Hệ thống cập nhật dữ liệu vào trường Các dòng bút toán chờ thanh toán.
Xem mục Lấy các dòng bút toán chờ thanh toán.

#### Thanh toán: Làm thế nào để hủy chứng từ?
Cách hỏi khác: Cách hủy thanh toán; Hủy chứng từ như thế nào
Nhấn nút Cancel. Chứng từ chuyển sang trạng thái đã hủy.
Xem mục Hủy chứng từ.

#### Thanh toán: Làm thế nào để đưa chứng từ về bản nháp?
Cách hỏi khác: Cách reset thanh toán về bản nháp; Đưa về bản nháp như thế nào
Nhấn nút Reset To Draft. Chứng từ trở về trạng thái bản nháp.
Xem mục Đưa về bản nháp.

#### Thanh toán: Tại sao không thể xóa chứng từ?
Cách hỏi khác: Tại sao không xóa được; Điều kiện xóa chứng từ
Chứng từ chỉ có thể xóa khi ở trạng thái Chưa thanh toán.
Xem mục Xóa chứng từ.

#### Tự động điền: Trường Các dòng bút toán chờ thanh toán lấy từ đâu?
Cách hỏi khác: Các dòng bút toán chờ thanh toán lấy từ đâu; Có sửa được trường Các dòng bút toán chờ thanh toán không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Phân hệ khác: Xác nhận thanh toán ảnh hưởng đến các phân hệ nào?
Cách hỏi khác: Xác nhận thanh toán có liên quan đến những gì; Khi xác nhận thanh toán hệ thống làm gì?
Khi xác nhận thanh toán, hệ thống sẽ thực hiện các hành động tự động sau: Tạo Giao dịch Thanh toán nếu thanh toán đó có mã định danh thanh toán và chưa có giao dịch thanh toán đi kèm. Hệ thống thực hiện các nghiệp vụ kế toán như Đối soát đối tác, Đối soát dòng thanh toán, Đối soát bảng chi phí và Đối soát tạm ứng nhân viên. Hệ thống cũng thực hiện các nghiệp vụ bổ sung như Phân bổ thanh toán thay, Xác nhận nhập khẩu, Ghi nhớ tài khoản vay và Kiểm tra quy định.
Xem mục Liên kết phân hệ khác.

#### Thanh toán: Phân hệ khác: Hệ thống xử lý chênh lệch tỷ giá như thế nào?
Cách hỏi khác: Cách xử lý chênh lệch tỷ giá; Hệ thống tự động tính tỷ giá như thế nào?
Nếu thanh toán thỏa mãn các điều kiện: Có giao dịch thanh toán, đơn vị tiền tệ của giao dịch thanh toán khác với đơn vị tiền tệ của thanh toán, trạng thái là Nháp, loại đối tác là Khách hàng và loại thanh toán là Thu vào, hệ thống sẽ tính toán chênh lệch tỷ giá. Nếu có chênh lệch, hệ thống tự động tạo và xác nhận bút toán chênh lệch tỷ giá. Sau đó, hệ thống cập nhật tham chiếu cho bút toán chênh lệch này bằng tên của thanh toán.
Xem mục Liên kết phân hệ khác.

#### Thanh toán: Phân hệ khác: Hệ thống thực hiện đối soát tạm ứng nhân viên như thế nào?
Cách hỏi khác: Đối soát tạm ứng nhân viên như thế nào?
Hệ thống thực hiện đối soát tạm ứng nhân viên và tự động chuyển trạng thái đối soát sang Đã hoàn thành nếu số dư bằng 0.
Xem mục Liên kết phân hệ khác.

#### Thanh toán: Phân hệ khác: Hệ thống xử lý các đơn mua hàng liên quan như thế nào?
Cách hỏi khác: Theo dõi đơn mua hàng như thế nào?
Hệ thống thực hiện tác động phụ là theo dõi các đơn mua hàng liên quan khi người dùng kích hoạt hành động Đăng ký thanh toán trên chứng từ.
Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mở chứng từ tại các đường dẫn sau:
- Invoicing ‣ Customers ‣ Payments
- Invoicing ‣ Vendors ‣ Payments
- Invoicing ‣ Banking & Cash ‣ Internal Transfers
- Invoicing ‣ Employees ‣ Receivables Payments
- Invoicing ‣ Employees ‣ Payables Payments

Các danh mục cần khai báo trước:
- Bút toán
- Tài khoản người nhận
- Thanh toán chuyển khoản nội bộ kết hợp
- Phương thức thanh toán
- Tiền tệ
- Khách hàng/Nhà cung cấp
- Tài khoản chờ thanh toán
- Tài khoản đích
- Sổ nhật ký đích
- Giao dịch thanh toán
- Token thanh toán đã lưu
- Thanh toán gốc
- Tự động điền
- Loại thanh toán
- Loại
- Đối tượng thụ hưởng
- TK thụ hưởng
- Nhân viên
- Borrow Contract
- Hợp đồng Vay
- Yêu cầu mua hàng
- Sale Id
- Purchase Id
- Tài khoản Thu hộ / Chi hộ
- Đề nghị tạm ứng

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Chưa thanh toán -> Thanh toán một phần / Đã thanh toán

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chưa thanh toán | Thanh toán một phần | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chưa thanh toán | Đã thanh toán | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chưa thanh toán | Chưa thanh toán | Confirm | Chưa xác định [?] | Luôn |
| Chưa thanh toán | Chưa thanh toán | Get Outstanding | Chưa xác định [?] | Luôn |
| Chưa thanh toán | Chưa thanh toán | Mở sổ nhật ký đích | Chưa xác định [?] | Luôn |
| Chưa thanh toán | Chưa thanh toán | button_open_invoices | Chưa xác định [?] | Hóa đơn đã đối chiếu là 0 |
| Chưa thanh toán | Chưa thanh toán | Mở hóa đơn | Chưa xác định [?] | Hóa đơn thanh toán đã đối chiếu là 0 |
| Chưa thanh toán | Chưa thanh toán | button_open_statement_lines | Chưa xác định [?] | Dòng sao kê đã đối chiếu là 0 |
| Chưa thanh toán | Chưa thanh toán | button_open_journal_entry | Chưa xác định [?] | Luôn |
| Chưa thanh toán | Chưa thanh toán | Transfers | Chưa xác định [?] | Luôn |
| Chưa thanh toán | Chưa thanh toán | Xem giải ngân khoản vay | Chưa xác định [?] | Loan Disbursement Count là 0 |
| Chưa thanh toán | Chưa thanh toán | Xem hoàn tiền | Chưa xác định [?] | Số hoàn tiền là 0 |
| Chưa thanh toán | Chưa thanh toán | Mở báo cáo chi phí | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Refund | Chưa xác định [?] | Khoản hiện có để hoàn tiền ≤ 0 |
| Chưa thanh toán | Chưa thanh toán | Reset To Draft | Billing | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Cancel | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Request Cancel | Billing | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Mark as Sent | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Unmark as Sent | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Generate Number | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Add | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those bills | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those payments | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those expenses | Chưa xác định [?] | Theo điều kiện trên màn hình |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Nhấn nút Confirm.
2. Hệ thống tự động cập nhật trường Nhân viên.
3. Chứng từ chuyển sang trạng thái đã xác nhận.

### Lấy số chứng từ
1. Nhấn nút Generate Number.
2. Hệ thống hiển thị thông báo xác nhận: "Are you sure you want to generate the number for this payment? Please ensure Payment date and Journal are set correctly."
3. Nhấn xác nhận để hệ thống tạo số cho chứng từ.

### Lấy các dòng bút toán chờ thanh toán
1. Nhấn nút Get Outstanding.
2. Hệ thống cập nhật dữ liệu vào trường Các dòng bút toán chờ thanh toán.

### Hủy chứng từ
1. Nhấn nút Cancel.
2. Chứng từ chuyển sang trạng thái đã hủy.

### Yêu cầu hủy
1. Nhấn nút Request Cancel.
2. Hệ thống gửi yêu cầu hủy chứng từ.

### Đưa về bản nháp
1. Nhấn nút Reset To Draft.
2. Chứng từ trở về trạng thái bản nháp.

### Đánh dấu đã gửi
1. Nhấn nút Mark as Sent.
2. Hệ thống cập nhật trạng thái đã gửi.

### Bỏ đánh dấu đã gửi
1. Nhấn nút Unmark as Sent.
2. Hệ thống cập nhật trạng thái chưa gửi.

### Xem các hóa đơn thanh toán đã đối chiếu là 0
1. Nhấn nút Xem các hóa đơn thanh toán đã đối chiếu là 0.
2. Hệ thống hiển thị danh sách hóa đơn thanh toán đã đối chiếu là 0.

### Xem các hóa đơn đã đối chiếu là 0
1. Nhấn nút Xem các hóa đơn đã đối chiếu là 0.
2. Hệ thống hiển thị danh sách hóa đơn đã đối chiếu là 0.

### Xem các dòng sao kê đã đối chiếu là 0
1. Nhấn nút Xem các dòng sao kê đã đối chiếu là 0.
2. Hệ thống hiển thị danh sách dòng sao kê đã đối chiếu là 0.

### Xem bút toán nhật ký
1. Nhấn nút Xem bút toán nhật ký.
2. Hệ thống hiển thị bút toán nhật ký.

### Xem các khoản hoàn tiền
1. Nhấn nút Xem các khoản hoàn tiền.
2. Hệ thống hiển thị danh sách các khoản hoàn tiền khi số hoàn tiền là 0.

### Hoàn tiền
1. Nhấn nút Refund.
2. Hệ thống thực hiện hoàn tiền khi Khoản hiện có để hoàn tiền ≤ 0.

### Xem báo cáo chi phí
1. Nhấn nút Xem báo cáo chi phí.
2. Hệ thống hiển thị báo cáo chi phí.

### Xem các khoản giải ngân cho vay
1. Nhấn nút Xem các khoản giải ngân cho vay.
2. Hệ thống hiển thị danh sách các khoản giải ngân cho vay khi Loan Disbursement Count là 0.

### Xem chuyển khoản
1. Nhấn nút Transfers.
2. Hệ thống hiển thị thông tin chuyển khoản.

### Mở sổ nhật ký đích
1. Nhấn nút Mở sổ nhật ký đích.
2. Hệ thống mở sổ nhật ký đích.

### Thêm dòng
1. Nhấn nút Add.
2. Hệ thống thêm dòng mới vào chứng từ.

### Xem các khoản thanh toán
1. Nhấn nút one of those payments.
2. Hệ thống hiển thị các khoản thanh toán.

### Xem các khoản chi phí
1. Nhấn nút one of those expenses.
2. Hệ thống hiển thị các khoản chi phí.

### Xem các hóa đơn đó
1. Nhấn nút one of those bills.
2. Hệ thống hiển thị các hóa đơn đó.

## Kịch bản minh họa

Kịch bản này mô tả quy trình xác nhận một khoản thanh toán đơn giản từ trạng thái Chưa thanh toán.

1. Người dùng tạo một bản ghi Thanh toán với trạng thái Chưa thanh toán.
2. Người dùng nhấn nút Confirm để xác nhận thanh toán.
3. Hệ thống kiểm tra các quy tắc về tài khoản cha và các quy định về khóa ngày thuế, khóa sổ nhật ký.
4. Hệ thống thực hiện các nghiệp vụ tự động:
    *   Tạo Giao dịch Thanh toán nếu chưa có giao dịch đi kèm.
    *   Thực hiện đối soát cho các dòng trong Dòng thanh toán nếu có dòng bút toán tương ứng.
    *   Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha dựa trên cấu hình hệ thống.
5. Hệ thống ghi nhận trạng thái mới cho bản ghi.

Số liệu minh họa:
*   Số tiền thanh toán: 1.000.000 VNĐ.
*   Trạng thái ban đầu: Chưa thanh toán.
*   Trạng thái sau khi xác nhận: Đã thanh toán (hoặc Thanh toán một phần tùy vào số tiền thực tế).
*   Bút toán Nợ/Có: Hệ thống tự động tạo dựa trên các trường cấu hình của loại thanh toán.

### Kịch bản thanh toán có chênh lệch tỷ giá

Kịch bản này áp dụng khi thanh toán cho đối tác là Khách hàng và có sự khác biệt về đơn vị tiền tệ.

1. Người dùng tạo bản ghi Thanh toán với trạng thái Nháp, loại đối tác là Khách hàng và loại thanh toán là Thu vào.
2. Người dùng nhập dữ liệu cho Giao dịch Thanh toán với đơn vị tiền tệ khác với đơn vị tiền tệ của bản ghi Thanh toán.
3. Người dùng nhấn nút Confirm để xác nhận.
4. Hệ thống kiểm tra điều kiện và thực hiện các bước sau:
    *   Tính toán chênh lệch tỷ giá giữa đơn vị tiền tệ của Giao dịch Thanh toán và bản ghi Thanh toán.
    *   Tự động tạo và xác nhận bút toán chênh lệch tỷ giá.
    *   Cập nhật tham chiếu cho bút toán chênh lệch này bằng tên của bản ghi Thanh toán.
    *   Thực hiện đối soát đối tác cho các dòng có số tiền phân bổ khác 0.
    *   Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha dựa trên cấu hình hệ thống.
5. Hệ thống cập nhật trạng thái và hoàn tất quy trình.

Số liệu minh họa:
*   Số tiền thanh toán: 100 USD.
*   Đơn vị tiền tệ giao dịch: 100 EUR.
*   Trạng thái ban đầu: Nháp.
*   Bút toán Nợ/Có: Hệ thống tự động tạo dựa trên các trường cấu hình và tính toán chênh lệch tỷ giá.

> **Quan trọng:** Hệ thống không cho phép xác nhận thanh toán nếu:
> *   Thanh toán là chuyển khoản nội bộ nhưng không đúng đối tác công ty.
> *   Có tham chiếu đã bị xóa.
> *   Vừa có dòng thanh toán vừa có dòng đối tác.
> *   Đơn vị nhận thanh toán yêu cầu xác thực ngân hàng nhưng chưa được xác thực.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (94 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bút toán | Journal Entry | Liên kết với bút toán kế toán. | Chuẩn Odoo |
| Đã đối chiếu | Is Reconciled | Hiển thị trạng thái đã đối chiếu. | Chuẩn Odoo |
| Đã khớp với sao kê ngân hàng | Is Matched With a Bank Statement | Hiển thị trạng thái đã khớp với sao kê. | Chuẩn Odoo |
| Ngân hàng đối tác khả dụng | Available Partner Bank Ids | Danh sách ngân hàng đối tác khả dụng. | Chuẩn Odoo |
| Tài khoản người nhận | Recipient Bank Account | Chọn tài khoản ngân hàng của người nhận. | Chuẩn Odoo |
| Chuyển tiền nội bộ | Internal Transfer | Đánh dấu giao dịch chuyển tiền nội bộ. | Chuẩn bị ghi đè |
| URL mã QR | QR Code URL | Hiển thị mã QR thanh toán. | Chuẩn Odoo |
| Thanh toán chuyển khoản nội bộ kết hợp | Paired Internal Transfer Payment Id | Liên kết với thanh toán chuyển khoản nội bộ. | Chuẩn Odoo |
| Phương thức thanh toán | Payment Method | Chọn phương thức thanh toán cụ thể. | Chuẩn Odoo |
| Dòng phương thức thanh toán khả dụng | Available Payment Method Line Ids | Danh sách phương thức thanh toán khả dụng. | Chuẩn Odoo |
| Sổ nhật ký khả dụng | Available Journal Ids | Danh sách sổ nhật ký khả dụng. | Chuẩn Odoo |
| Số tiền | Amount | Số tiền giao dịch. | Chuẩn bị ghi đè |
| Loại thanh toán | Payment Type | Chọn loại thanh toán. | Chuẩn Odoo |
| Kiểu Đối tác | Partner Type | Chọn kiểu đối tác. | Chuẩn bị ghi đè |
| Diễn giải thanh toán (Nội dung) | Payment Reference (Memo) | Nội dung diễn giải thanh toán. | Chuẩn bị ghi đè |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Chuẩn Odoo |
| Khách hàng/Nhà cung cấp | Customer/Vendor | Chọn khách hàng hoặc nhà cung cấp. | Chuẩn Odoo |
| Tài khoản chờ thanh toán | Outstanding Account | Chọn tài khoản chờ thanh toán. | Chuẩn bị ghi đè |
| Tài khoản đích | Destination Account | Chọn tài khoản đích. | Chuẩn bị ghi đè |
| Sổ nhật ký đích | Destination Journal | Chọn sổ nhật ký đích. | Chuẩn Odoo |
| # Hóa đơn đã đối chiếu | # Reconciled Invoices | Số lượng hóa đơn đã đối chiếu. | Chuẩn Odoo |
| Loại hóa đơn đã đối chiếu | Reconciled Invoices Type | Loại hóa đơn đã đối chiếu. | Chuẩn Odoo |
| # Hóa đơn thanh toán đã đối chiếu | # Reconciled Bills | Số lượng hóa đơn thanh toán đã đối chiếu. | Chuẩn Odoo |
| # Dòng sao kê đã đối chiếu | # Reconciled Statement Lines | Số lượng dòng sao kê đã đối chiếu. | Chuẩn Odoo |
| Mã | Payment Method Code | Mã định danh phương thức thanh toán. | Chuẩn Odoo |
| Hiển thị tài khoản ngân hàng đối tác | Show Partner Bank Account | Cài đặt hiển thị tài khoản ngân hàng. | Chuẩn Odoo |
| Yêu cầu tài khoản ngân hàng đối tác | Require Partner Bank Account | Cài đặt yêu cầu tài khoản ngân hàng. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của giao dịch. | Chuẩn Odoo |
| Số tiền đã ký | Amount Signed | Số tiền đã ký của giao dịch. | Chuẩn Odoo |
| Số tiền theo tiền tệ của công ty đã ký | Amount Company Currency Signed | Số tiền theo tiền tệ công ty. | Chuẩn Odoo |
| Giao dịch thanh toán | Payment Transaction | Liên kết với giao dịch thanh toán. | Chuẩn Odoo |
| Token thanh toán đã lưu | Saved Payment Token | Lưu trữ token thanh toán. | Chuẩn Odoo |
| Khoản hiện có để hoàn tiền | Amount Available For Refund | Số tiền hiện có để hoàn tiền. | Chuẩn Odoo |
| Token thanh toán phù hợp | Suitable Payment Token Ids | Danh sách token thanh toán phù hợp. | Chuẩn Odoo |
| Sử dụng phương thức thanh toán điện tử | Use Electronic Payment Method | Đánh dấu sử dụng phương thức thanh toán điện tử. | Chuẩn Odoo |
| Thanh toán gốc | Source Payment | Liên kết với thanh toán gốc. | Chuẩn Odoo |
| Số hoàn tiền | Refunds Count | Số lượng giao dịch hoàn tiền. | Chuẩn Odoo |
| Ghi chú nội bộ | Internal Notes | Ghi chú nội bộ cho giao dịch. | Tùy chỉnh Xboss |
| Các dòng bút toán chờ thanh toán | Outstanding Journal Items | Danh sách các dòng bút toán chờ thanh toán. | Tùy chỉnh Xboss |
| Cho phép lấy công nợ chưa thanh toán | Allow Get Outstanding | Cho phép lấy công nợ chưa thanh toán. | Tùy chỉnh Xboss |
| Tự động điền | Auto-complete | Tự động điền từ các dòng định khoản của sổ nhật ký. | Tùy chỉnh Xboss |
| Các dòng công nợ khả dụng | Available Outstanding Line Ids | Danh sách các dòng công nợ chưa thanh toán có thể chọn. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Chọn loại thanh toán từ danh sách có sẵn. | Tùy chỉnh Xboss |
| Các dòng loại thanh toán khả dụng | Available Payment Type Line Ids | - | Tùy chỉnh Xboss |
| Loại | Type | Loại thanh toán của chứng từ. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Số tham chiếu hoặc tên tệp đính kèm của chứng từ gốc. | Tùy chỉnh Xboss |
| Số lượng các khoản chưa thanh toán | Count Outstanding | Số lượng các khoản chưa thanh toán. | Tùy chỉnh Xboss |
| Đối tượng thụ hưởng | Beneficiary | Chọn đối tượng nhận tiền hoặc nhận hàng. | Tùy chỉnh Xboss |
| TK thụ hưởng | Beneficiary Account Number | Chọn tài khoản ngân hàng của người thụ hưởng. | Tùy chỉnh Xboss |
| Thay đổi người thụ hưởng | Is Alternative Beneficiary | Đánh dấu nếu thay đổi người thụ hưởng. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên thực hiện giao dịch. | Tùy chỉnh Xboss |
| Đơn mua | Purchases Orders | Danh sách các đơn mua hàng liên quan. | Tùy chỉnh Xboss |
| Số chứng từ gốc | No. of Origin | Số chứng từ gốc hiển thị trên bản in. | Tùy chỉnh Xboss |
| Người nộp / nhận | Recipient / Payer | Tên người nộp hoặc người nhận tiền. | Tùy chỉnh Xboss |
| Chi tiết thanh toán | Payment Details | Chi tiết các dòng định khoản thanh toán. | Tùy chỉnh Xboss |
| Hiển thị chi tiết thanh toán | Show Payment Lines | Hiển thị bảng chi tiết thanh toán. | Tùy chỉnh Xboss |
| Gợi ý các dòng | Suggest Lines | Tự động gợi ý các dòng chưa đối soát. | Tùy chỉnh Xboss |
| Chuyển trực tiếp | Is Direct | Đánh dấu chuyển tiền trực tiếp nội bộ. | Tùy chỉnh Xboss |
| Borrow Contract | Borrow Contract | Chọn hợp đồng vay. | Tùy chỉnh Xboss |
| Hợp đồng Vay | Lending Contract | Chọn hợp đồng cho vay. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Purchase Requisition | Chọn yêu cầu mua hàng liên quan. | Tùy chỉnh Xboss |
| Sale Id | Sale Id | - | Tùy chỉnh Xboss |
| Purchase Id | Purchase Id | Chọn đơn mua hàng liên quan. | Tùy chỉnh Xboss |
| Thanh toán Thu hộ / Chi hộ | On-Behalf Payment | Đánh dấu thanh toán thay cho đối tác khác. | Tùy chỉnh Xboss |
| Chi tiết Thu hộ / Chi hộ | On-behalf payment distribution | Chi tiết phân bổ thanh toán thu hộ/chi hộ. | Tùy chỉnh Xboss |
| Tài khoản Thu hộ / Chi hộ | On-behalf Account | Chọn tài khoản cho thanh toán thu hộ/chi hộ. | Tùy chỉnh Xboss |
| Thanh toán Thu hộ / Chi hộ khả dụng | Has Valid On-behalf Payment Distributions | Xác nhận có phân bổ thanh toán thu hộ/chi hộ. | Tùy chỉnh Xboss |
| Tạo dòng điều chỉnh cho thanh toán thu hộ / chi hộ | Create On-behalf Payment Write Off | Tạo dòng điều chỉnh cho thanh toán thu hộ/chi hộ. | Tùy chỉnh Xboss |
| Trạng thái thanh toán thu hộ / chi hộ | On-behalf Payback Status | Trạng thái thanh toán thu hộ/chi hộ. | Tùy chỉnh Xboss |
| Mã khế ước | Disbursement Code | Mã khế ước giải ngân. | Tùy chỉnh Xboss |
| Địa chỉ người thụ hưởng | Beneficiary Address | Địa chỉ của người thụ hưởng. | Tùy chỉnh Xboss |
| Đề nghị tạm ứng | Employee Advance | Chọn đề nghị tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Đối soát tạm ứng | Employee Advance Reconcile | Chọn đối soát tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Advice line | Advice line | - | Tùy chỉnh Xboss |
| Bank debit advice | Bank debit advice | - | Tùy chỉnh Xboss |
| Generated from a bank debit advice | Generated from a bank debit advice | Đánh dấu thanh toán tạo từ thông báo báo nợ. | Tùy chỉnh Xboss |
| Quy đổi tỷ giá thủ công | Apply Manual Exchange | Kích hoạt quy đổi tỷ giá thủ công. | Tùy chỉnh Xboss |
| Tỷ giá | Rate | - | Tùy chỉnh Xboss |
| Hiển thị tiền tệ thủ công | Is Display Manual Currency | Hiển thị loại tiền tệ quy đổi thủ công. | Tùy chỉnh Xboss |
| Phương thức thanh toán chi phí | Expense Payment Mode | Chọn phương thức thanh toán cho chi phí. | Tùy chỉnh Xboss |
| Sẵn sàng thanh toán | Is Ready Payment | Xác định trạng thái sẵn sàng thanh toán. | Tùy chỉnh Xboss |
| Dòng phân bổ | Allocation Lines | Lưu trữ danh sách dòng phân bổ thanh toán. | Tùy chỉnh Xboss |
| Đề nghị thanh toán | Approval Ref | Liên kết với đề nghị thanh toán. | Tùy chỉnh Xboss |
| Phiếu thanh toán | Payments | Lưu trữ danh sách phiếu thanh toán. | Tùy chỉnh Xboss |
| Loại | Workflow Type | Chọn loại quy trình. | Tùy chỉnh Xboss |
| Có liên kết với đề nghị thanh toán | Is Linked to Request Payment | Xác định có liên kết với đề nghị thanh toán hay không. | Tùy chỉnh Xboss |
| Giải ngân vay | Loan Disbursement | Liên kết với giải ngân vay. | Tùy chỉnh Xboss |
| Từ giải ngân vay | From Loan Disbursement | Xác định nếu thanh toán này từ giải ngân vay. | Tùy chỉnh Xboss |
| Loan Disbursement Count | Loan Disbursement Count | Số lượng giải ngân vay. | Tùy chỉnh Xboss |
| Hiển thị cảnh báo trùng số hóa đơn | Display Warning Duplicate Ref | Xác định việc hiển thị cảnh báo trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn | Duplicated Ref Ids | Lường trữ danh sách các bản ghi bị trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với chi phí | Duplicated Expense Ref Ids | Lưu trữ danh sách các bản ghi bị trùng số hóa đơn với chi phí. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với hóa đơn mua hàng | Duplicated Bill Ref Ids | Lưu trữ danh sách các bản ghi bị trùng số hóa đơn với hóa đơn mua hàng. | Tùy chỉnh Xboss |
| Bỏ qua trùng số hóa đơn | Force Pass Unique Ref | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Bút toán | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Đã đối chiếu | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Đã khớp với sao kê ngân hàng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Ngân hàng đối tác khả dụng | Tự tính | tự tính từ Khách hàng/Nhà cung cấp, Company id, Loại thanh toán, Sổ nhật ký đích | - | Luôn sửa được |
| Tài khoản người nhận | Tự tính | tự tính từ Ngân hàng đối tác khả dụng, Journal id (có lưu) | Khi Yêu cầu tài khoản ngân hàng đối tác và không Chuyển tiền nội bộ | Luôn sửa được |
| Chuyển tiền nội bộ | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| URL mã QR | Tự tính | tự tính từ Tài khoản người nhận, Số tiền, Tham chiếu, Tiền tệ | - | Luôn sửa được |
| Thanh toán chuyển khoản nội bộ kết hợp | Người dùng nhập | - | - | Luôn sửa được |
| Phương thức thanh toán | Tự tính | tự tính từ Dòng phương thức thanh toán khả dụng (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Dòng phương thức thanh toán khả dụng | Tự tính | tự tính từ Loại thanh toán, Journal id, Tiền tệ | - | Luôn sửa được |
| Sổ nhật ký khả dụng | Tự tính | tự tính từ Loại thanh toán | - | Luôn sửa được |
| Số tiền | Tự tính | điền khi đổi Đơn mua, Tiền tệ, Date; điền khi đổi Khách hàng/Nhà cung cấp; điền khi đổi Kiểu Đối tác; điền khi đổi Chi tiết thanh toán; tự tính (có lưu) | - | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình |
| Loại thanh toán | Người dùng nhập | mặc định Nhận; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Kiểu Đối tác | Tự tính | mặc định Khách hàng; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Tài khoản đích, Loại thanh toán (có lưu) | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Diễn giải thanh toán (Nội dung) | Tự tính | tự tính từ Các dòng bút toán chờ thanh toán (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Tiền tệ | Tự tính | điền khi đổi Đơn mua, Tiền tệ, Date; tự tính từ Journal id (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Khách hàng/Nhà cung cấp | Tự tính | điền khi đổi Đơn mua, Tiền tệ, Date; tự tính từ Chuyển tiền nội bộ, Kiểu Đối tác, Nhân viên (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Tài khoản chờ thanh toán | Tự tính | tự tính từ Journal id, Loại thanh toán, Phương thức thanh toán (có lưu) | - | Luôn sửa được |
| Tài khoản đích | Tự tính | tự tính từ Journal id, Khách hàng/Nhà cung cấp, Kiểu Đối tác, Chuyển tiền nội bộ (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Sổ nhật ký đích | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình |
| # Hóa đơn đã đối chiếu | Tự tính | tự tính | - | Luôn sửa được |
| Loại hóa đơn đã đối chiếu | Tự tính | tự tính | - | Luôn sửa được |
| # Hóa đơn thanh toán đã đối chiếu | Tự tính | tự tính | - | Luôn sửa được |
| # Dòng sao kê đã đối chiếu | Tự tính | tự tính | - | Luôn sửa được |
| Mã | Tự lấy | lấy từ Phương thức thanh toán | - | Luôn sửa được |
| Hiển thị tài khoản ngân hàng đối tác | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Yêu cầu tài khoản ngân hàng đối tác | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Số tiền đã ký | Tự tính | tự tính từ Số tiền, Loại thanh toán | - | Luôn sửa được |
| Số tiền theo tiền tệ của công ty đã ký | Tự tính | tự tính từ Amount total signed, Loại thanh toán (có lưu) | - | Luôn sửa được |
| Giao dịch thanh toán | Hệ thống điền | - | - | Không sửa tay |
| Token thanh toán đã lưu | Người dùng nhập | điền khi đổi Khách hàng/Nhà cung cấp, Phương thức thanh toán, Journal id | - | Khóa khi theo điều kiện trên màn hình |
| Khoản hiện có để hoàn tiền | Tự tính | tự tính | - | Luôn sửa được |
| Token thanh toán phù hợp | Tự tính | tự tính từ Phương thức thanh toán | - | Luôn sửa được |
| Sử dụng phương thức thanh toán điện tử | Tự tính | tự tính từ Phương thức thanh toán | - | Luôn sửa được |
| Thanh toán gốc | Tự lấy | lấy từ Giao dịch thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số hoàn tiền | Tự tính | tự tính | - | Luôn sửa được |
| Ghi chú nội bộ | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Các dòng bút toán chờ thanh toán | Người dùng nhập | điền khi đổi Tự động điền | - | Khóa khi theo điều kiện trên màn hình |
| Cho phép lấy công nợ chưa thanh toán | Tự tính | tự tính từ Tài khoản đích, Tài khoản đích, Tài khoản đích, Đề nghị tạm ứng | - | Luôn sửa được |
| Tự động điền | Người dùng nhập | điền khi đổi Tự động điền | - | Khóa khi theo điều kiện trên màn hình |
| Các dòng công nợ khả dụng | Tự tính | tự tính từ Loại thanh toán, Khách hàng/Nhà cung cấp, Company id, Tài khoản đích | - | Luôn sửa được |
| Loại thanh toán | Tự tính | tự tính từ Các dòng loại thanh toán khả dụng, Chuyển tiền nội bộ (có lưu) | Khi theo điều kiện trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Các dòng loại thanh toán khả dụng | Tự tính | tự tính từ Loại thanh toán, Journal id | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Loại thanh toán | - | Luôn sửa được |
| Tham chiếu | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Số lượng các khoản chưa thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Đối tượng thụ hưởng | Tự tính | tự tính từ Loại thanh toán, Khách hàng/Nhà cung cấp, Loại thanh toán, Khách hàng/Nhà cung cấp (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| TK thụ hưởng | Tự tính | tự tính từ Loại thanh toán, Tài khoản người nhận, Đối tượng thụ hưởng, Loại thanh toán (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Thay đổi người thụ hưởng | Tự tính | tự tính từ Đối tượng thụ hưởng, Khách hàng/Nhà cung cấp, Loại thanh toán, Đối tượng thụ hưởng (có lưu) | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | Khi Kiểu Đối tác là Nhân viên | Khóa khi theo điều kiện trên màn hình |
| Đơn mua | Người dùng nhập | điền khi đổi Khách hàng/Nhà cung cấp; điền khi đổi Kiểu Đối tác | - | Khóa khi theo điều kiện trên màn hình |
| Số chứng từ gốc | Người dùng nhập | - | - | Luôn sửa được |
| Người nộp / nhận | Tự tính | tự tính từ Khách hàng/Nhà cung cấp (có lưu) | - | Luôn sửa được |
| Chi tiết thanh toán | Tự tính | điền khi đổi Khách hàng/Nhà cung cấp, Loại thanh toán, Gợi ý các dòng; tự tính (có lưu) | - | Khóa khi theo điều kiện trên màn hình hoặc Từ giải ngân vay |
| Hiển thị chi tiết thanh toán | Tự tính | tự tính từ Chuyển tiền nội bộ, Các dòng bút toán chờ thanh toán, Thanh toán Thu hộ / Chi hộ, Chuyển tiền nội bộ | - | Luôn sửa được |
| Gợi ý các dòng | Người dùng nhập | - | - | Luôn sửa được |
| Chuyển trực tiếp | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Borrow Contract | Hệ thống điền | - | - | Không sửa tay |
| Hợp đồng Vay | Hệ thống điền | - | - | Không sửa tay |
| Yêu cầu mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Sale Id | Người dùng nhập | - | - | Luôn sửa được |
| Purchase Id | Người dùng nhập | - | - | Luôn sửa được |
| Thanh toán Thu hộ / Chi hộ | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình hoặc trạng thái posted, cancel |
| Chi tiết Thu hộ / Chi hộ | Người dùng nhập | điền khi đổi Thanh toán Thu hộ / Chi hộ | - | Khóa khi trạng thái posted, cancel |
| Tài khoản Thu hộ / Chi hộ | Tự tính | tự tính từ Thanh toán Thu hộ / Chi hộ, Khách hàng/Nhà cung cấp (có lưu) | - | Luôn sửa được |
| Thanh toán Thu hộ / Chi hộ khả dụng | Tự tính | tự tính từ Thanh toán Thu hộ / Chi hộ | - | Luôn sửa được |
| Tạo dòng điều chỉnh cho thanh toán thu hộ / chi hộ | Tự tính | tự tính từ Thanh toán Thu hộ / Chi hộ khả dụng, Tài khoản Thu hộ / Chi hộ, Tài khoản đích | - | Luôn sửa được |
| Trạng thái thanh toán thu hộ / chi hộ | Tự tính | tự tính từ Thanh toán Thu hộ / Chi hộ (có lưu) | - | Luôn sửa được |
| Mã khế ước | Tự tính | tự tính từ Giải ngân vay (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Địa chỉ người thụ hưởng | Tự tính | tự tính từ TK thụ hưởng, Đối tượng thụ hưởng, TK thụ hưởng, Đối tượng thụ hưởng (có lưu) | - | Khóa khi theo điều kiện trên màn hình |
| Đề nghị tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Đối soát tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Advice line | Người dùng nhập | - | - | Luôn sửa được |
| Bank debit advice | Tự lấy | lấy từ Advice line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Generated from a bank debit advice | Người dùng nhập | - | - | Luôn sửa được |
| Quy đổi tỷ giá thủ công | Người dùng nhập | điền khi đổi Tiền tệ; điền khi đổi Quy đổi tỷ giá thủ công, Tiền tệ | - | Khóa khi theo điều kiện trên màn hình |
| Tỷ giá | Người dùng nhập | - | Khi Quy đổi tỷ giá thủ công | Khóa khi theo điều kiện trên màn hình |
| Hiển thị tiền tệ thủ công | Tự tính | tự tính từ Tiền tệ | - | Luôn sửa được |
| Phương thức thanh toán chi phí | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Sẵn sàng thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Dòng phân bổ | Người dùng nhập | - | - | Luôn sửa được |
| Đề nghị thanh toán | Tự tính | tự tính từ Phiếu thanh toán (có lưu) | - | Luôn sửa được |
| Phiếu thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Có liên kết với đề nghị thanh toán | Tự tính | tự tính từ Phiếu thanh toán (có lưu) | - | Luôn sửa được |
| Giải ngân vay | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Từ giải ngân vay | Tự tính | tự tính từ Giải ngân vay | - | Luôn sửa được |
| Loan Disbursement Count | Tự tính | tự tính từ Giải ngân vay | - | Luôn sửa được |
| Hiển thị cảnh báo trùng số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn với chi phí | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn với hóa đơn mua hàng | Tự tính | tự tính | - | Luôn sửa được |
| Bỏ qua trùng số hóa đơn | Người dùng nhập | mặc định False | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Gửi | Thanh toán gửi đi. |
| Nhận | Thanh toán nhận về. |

Giá trị của Kiểu Đối tác:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khách hàng | Đối tác là khách hàng. |
| Nhà cung cấp | - |
| Nhân viên | Nhân viên. |

Giá trị của Loại hóa đơn đã đối chiếu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giấy báo có | Giấy báo có. |
| Hóa đơn | Hóa đơn. |

Giá trị của Trạng thái thanh toán thu hộ / chi hộ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa thanh toán | Chưa thanh toán. |
| Thanh toán một phần | Thanh toán một phần. |
| Đã thanh toán | Đã thanh toán. |

## Giá trị tự động điền

Lúc tạo mới:
- Loại thanh toán: mặc định Nhận; mặc định theo màn hình hoặc nút mở chứng từ
- Kiểu Đối tác: mặc định Khách hàng; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Tài khoản đích, Loại thanh toán (có lưu)
- Bỏ qua trùng số hóa đơn: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Khách hàng/Nhà cung cấp, Phương thức thanh toán, Journal id: hệ thống điền Token thanh toán đã lưu
- Khi đổi Tự động điền: hệ thống điền Các dòng bút toán chờ thanh toán
- Khi đổi Đơn mua, Tiền tệ, Date: hệ thống điền Số tiền, Khách hàng/Nhà cung cấp
- Khi đổi Khách hàng/Nhà cung cấp: hệ thống điền Số tiền, Đơn mua
- Khi đổi Kiểu Đối tác: hệ thống điền Số tiền, Đơn mua
- Khi đổi Chi tiết thanh toán: hệ thống điền Số tiền
- Khi đổi Khách hàng/Nhà cung cấp, Loại thanh toán, Gợi ý các dòng, Tiền tệ, Company id: hệ thống điền Chi tiết thanh toán
- Khi đổi Thanh toán Thu hộ / Chi hộ: hệ thống điền Chi tiết Thu hộ / Chi hộ
- Khi đổi Tiền tệ: hệ thống điền Quy đổi tỷ giá thủ công

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Kiểu Đối tác, Số tiền, Tiền tệ, Khách hàng/Nhà cung cấp, Chi tiết thanh toán, Đã đối chiếu, Đã khớp với sao kê ngân hàng, Tài khoản người nhận, Phương thức thanh toán, Diễn giải thanh toán (Nội dung), Tài khoản chờ thanh toán, Tài khoản đích, Số tiền theo tiền tệ của công ty đã ký, Loại thanh toán, Đối tượng thụ hưởng, TK thụ hưởng, Thay đổi người thụ hưởng, Người nộp / nhận, Tài khoản Thu hộ / Chi hộ, Trạng thái thanh toán thu hộ / chi hộ, Mã khế ước, Địa chỉ người thụ hưởng, Đề nghị thanh toán, Có liên kết với đề nghị thanh toán

Khi bấm nút:
- Confirm: ghi Nhân viên
- Get Outstanding: ghi Các dòng bút toán chờ thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | - | Chuẩn bị ghi đè | có |
| Reset To Draft | ẩn khi theo điều kiện trên màn hình | Billing | Chuẩn bị ghi đè | có |
| Cancel | ẩn khi theo điều kiện trên màn hình | - | Chuẩn bị ghi đè | có |
| Request Cancel | ẩn khi theo điều kiện trên màn hình | Billing | Chuẩn Odoo | chưa lập |
| Mark as Sent | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| Unmark as Sent | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| action_open_destination_journal | luôn hiện | - | Chuẩn Odoo | chưa lập |
| button_open_invoices | ẩn khi # Hóa đơn đã đối chiếu là 0 | - | Chuẩn Odoo | chưa lập |
| button_open_bills | ẩn khi # Hóa đơn thanh toán đã đối chiếu là 0 | - | Chuẩn Odoo | chưa lập |
| button_open_statement_lines | ẩn khi # Dòng sao kê đã đối chiếu là 0 | - | Chuẩn Odoo | chưa lập |
| button_open_journal_entry | luôn hiện | account user, Show Accounting Features - Readonly | Chuẩn Odoo | chưa lập |
| Refund | ẩn khi Khoản hiện có để hoàn tiền ≤ 0 | Billing | Chuẩn Odoo | chưa lập |
| action_view_refunds | ẩn khi Số hoàn tiền là 0 | - | Chuẩn Odoo | chưa lập |
| action_open_expense_report | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| Get Outstanding | luôn hiện | - | Tùy chỉnh Xboss | có |
| Add | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Transfers | luôn hiện | account user, Show Accounting Features - Readonly | Tùy chỉnh Xboss | có |
| Generate Number | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| action_view_loan_disbursements | ẩn khi Loan Disbursement Count là 0 | loan user | Tùy chỉnh Xboss | chưa lập |
| one of those bills | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| one of those payments | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| one of those expenses | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Confirm trên Thanh toán / khi lưu
- Ai được chạy: [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái không phải là Đã thanh toán, Thanh toán một phần, hoặc Chưa thanh toán. Thiếu thì hệ thống báo "To record payments with [?], the recipient bank account must be manually validated. You should go on the partner bank account in order to validate it." [Code]
- Các bước xử lý:
  1. Kiểm tra và gán lại trường Nhân viên nếu có dữ liệu nhưng loại đối tác không phải là Nhân viên.
  2. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  3. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  4. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  5. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  6. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  7. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  8. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Parent Account) dựa trên cấu hình hệ thống.
  9. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  10. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  11. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  12. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  13. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  14. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  15. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  16. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  17. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  18. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  19. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  20. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  21. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  22. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  23. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  24. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  25. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  26. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  27. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  28. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  29. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  30. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  31. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  32. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  33. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  34. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  35. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  36. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  37. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  38. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  39. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  40. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  41. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  42. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  43. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  44. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  45. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  46. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  47. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  48. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  49. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  50. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  51. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  52. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  53. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  54. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  55. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  56. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  57. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  58. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  59. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  60. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  61. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  62. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  63. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  64. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  65. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  66. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  67. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  68. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  69. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  70. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  71. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  72. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  73. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  74. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  75. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  76. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  77. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  78. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  79. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  80. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  81. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  82. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  83. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  84. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  85. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  86. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  87. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  88. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  89. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  90. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  91. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  92. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  93. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  94. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  95. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  96. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  97. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  98. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  99. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  100. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  101. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  102. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình hệ thống.
  103. Kiểm tra và thực hiện các quy tắc kiểm tra tài khoản cha (Payment) dựa trên cấu hình

#### Generate Number
- Kích hoạt: nút Generate Number trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái và dữ liệu bắt buộc chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các bản ghi Thanh toán có Ngày, có Chứng từ kế toán và đang ở trạng thái Dự thảo.
  2. Hệ thống kiểm tra nếu Chứng từ kế toán chưa có số hoặc số là "/" và có Nhật ký kèm theo có chuỗi số.
  3. Hệ thống lấy số tiếp theo từ chuỗi số với ngữ cảnh ngày của Thanh toán và đối tượng là Chứng từ kế toán.
  4. Hệ thống cập nhật số cho Chứng từ kế toán.
  5. Nếu cấu hình không cho phép sửa đổi Nhật ký sau khi tạo mã, hệ thống đánh dấu trường Đã đăng trước.
  6. Hệ thống gửi thông báo "Generated Number: [Số mới]" vào nhật ký hoạt động.
  7. Hệ thống thực hiện đảo ngược số cho Nhật ký.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường tên của Chứng từ kế toán đổi giá trị; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Reset To Draft
- Kích hoạt: nút Reset To Draft trên Thanh toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Chưa thanh toán, Thanh toán một phần, Đã thanh toán.
- Các bước xử lý:
  1. Chuyển trạng thái thanh toán sang dự thảo.
  2. Chuyển trạng thái các chứng từ chuyển khoản liên quan sang dự thảo.
  3. Xóa các chứng từ chuyển khoản liên quan.
  4. Xác định các thanh toán đã vào sổ có dòng chi tiết tài khoản đối soát.
  5. Thực hiện lại quy trình cho các tài nguyên liên quan đến các thanh toán này.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái thanh toán chuyển về dự thảo; các chứng từ chuyển khoản liên quan bị xóa; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Loại bỏ các bản ghi đối chiếu từ các dòng liên quan
  2. Chuyển trạng thái thanh toán sang trạng thái Đã hủy
  3. Hủy các chứng từ chuyển tiền liên quan
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thanh toán đổi thành Đã hủy; sinh chứng từ ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới thanh toán dựa trên dữ liệu nhập vào.
  2. Hệ thống kiểm tra và đồng bộ hóa các dòng định khoản của bút toán liên quan đến thanh toán.
  3. Nếu thanh toán có các dòng thanh toán, hệ thống bỏ qua bước đồng bộ hóa bút toán mặc định.
  4. Nếu thanh toán không có các dòng thanh toán, hệ thống thực hiện đồng bộ hóa và kiểm tra tính hợp lệ của bút toán:
     - Bút toán phải luôn bao gồm: một dòng định khoản liên quan đến tài khoản thanh toán/thu nhận và một hoặc nhiều dòng định khoản liên quan đến tài khoản phải thu/phải trả.
     - Nếu không thỏa mãn, hệ thống báo lỗi: "The journal entry [tên bút toán] reached an invalid state relative to its payment. To be consistent, the journal entry must always contains: - one journal item involving the outstanding payment/receipts account. - one or more journal items involving a receivable/payable account."
  5. Nếu thanh toán được thực hiện thay mặt cho người khác, hệ thống kiểm tra các dòng có số dư bằng 0 và xóa bỏ chúng để đảm bảo bút toán cân bằng.
  6. Nếu thanh toán có tham chiếu thanh toán và khác với mô tả của bút toán, hệ thống cập nhật mô tả của bút toán bằng giá trị của tham chiếu thanh toán.
  7. Hệ thống cập nhật các trường lưu trữ đồng thời giữa thanh toán và bút toán (ví dụ: Ngân hàng đối tác).
  8. Nếu không có dòng định khoản nào được cung cấp, hệ thống tự động tạo các dòng định khoản mặc định dựa trên cấu hình thanh toán.
- Dữ liệu tự lấy: không có
- Kết quả: sinh chứng từ Thanh toán ở trạng thái Chưa thanh toán; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Get Outstanding
- Kích hoạt: nút Get Outstanding trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Thanh toán phải có loại thanh toán, đối tác, công ty và tài khoản đích. Thiếu thì hệ thống không thực hiện hành động [Code]
- Các bước xử lý:
  1. Hệ thống xác định các dòng bút toán chờ thanh toán dựa trên công ty, loại tiền tệ, đối tác, loại thanh toán và tài khoản đích.
  2. Hệ thống xóa các dòng đối ứng hiện tại.
  3. Hệ thống thêm các dòng đối ứng mới từ danh sách bút toán chờ thanh toán tìm được.
- Dữ liệu tự lấy: Các dòng bút toán chờ thanh toán lấy từ hệ thống dựa trên các điều kiện cấu hình
- Kết quả: Các dòng bút toán chờ thanh toán được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### one of those bills
- Kích hoạt: nút one of those bills trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động dựa trên loại chứng từ được chọn trong ngữ cảnh:
     - Nếu là hóa đơn (bill), hệ thống mở hành động hóa đơn với bộ lọc các hóa đơn được chọn.
     - Nếu là thanh toán (payment), hệ thống mở hành động thanh toán với bộ lọc các thanh toán được chọn.
     - Nếu là chi phí (expense), hệ thống mở hành động yêu cầu phê duyệt chi phí với bộ lọc các yêu cầu phê duyệt được chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Transfers trên Thanh toán
- Ai được chạy: user có quyền kế toán, Show Accounting Features - Readonly. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị các bút toán chuyển khoản.
  2. Nếu số lượng bút toán chuyển khoản khác 1, hệ thống lọc danh sách bút toán thuộc thanh toán hiện tại.
  3. Nếu số lượng bút toán chuyển khoản bằng 1, hệ thống hiển thị biểu mẫu của bút toán chuyển khoản đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Mark as Sent, Refund, Request Cancel, Unmark as Sent, action_open_destination_journal, action_open_expense_report, action_view_loan_disbursements, action_view_refunds, button_open_bills, button_open_invoices, button_open_journal_entry, button_open_statement_lines.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Đơn mua | "The partner on payment '%s' and the purchase order should be the same." | [?] |
| Lưu thay đổi Chi tiết thanh toán, Số tiền | "Payment Amount of the payment %s must be equal to the summary of its lines amount" | [?] |
| Lưu thay đổi Chi tiết Thu hộ / Chi hộ, Số tiền, Tiền tệ | "The total on-behalf payment amount must not be greater than the payment amount." | [?] |
| Lưu thay đổi Thanh toán Thu hộ / Chi hộ, Chi tiết Thu hộ / Chi hộ | "You checked the On-Behalf Payment option but did not specify a partner of which the payment was made on-behalf. Please specify one." | [?] |
| Lưu thay đổi Tỷ giá | "Exchange Rate Field is required , Please fill that." | [?] |
| Lưu thay đổi Tỷ giá | "Exchange Rate Field is not valid, Please fill that with a positive value." | [?] |
| Lưu thay đổi Các dòng bút toán chờ thanh toán | "A payment requisition for this bill is already in process. Please refrain from creating a duplicate payment." | [?] |
| Bấm nút Confirm | "Internal Transfer must partner is company and vice versa." | [?] |
| Bấm nút Confirm | "Reference have been delete ! Please choose other reference to pay !" | [?] |
| Bấm nút Confirm | "You cannot post a payment with both payment lines and counterparty lines. Remove the lines in payment lines or counterparty lines before posting." | [?] |
| Bấm nút Confirm | "The Bill Reference must be unique within the current fiscal year. Please verify it before posting." | [?] |
| Lưu thay đổi Phương thức thanh toán | "Please define a payment method line on your payment." | [?] |
| Lưu thay đổi Phương thức thanh toán | "The selected payment method is not available for this payment, please select the payment method again." | [?] |
| Bấm nút Confirm | "To record payments with %s, the recipient bank account must be manually validated. You should go on the partner bank account in order to validate it." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The payment amount cannot be negative." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Bút toán | - | Không sửa tay |
| Chuyển tiền nội bộ | - | Khóa khi theo điều kiện trên màn hình |
| Phương thức thanh toán | - | Khóa khi theo điều kiện trên màn hình |
| Số tiền | - | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình |
| Loại thanh toán | - | Khóa khi theo điều kiện trên màn hình |
| Kiểu Đối tác | - | Khóa khi theo điều kiện trên màn hình |
| Diễn giải thanh toán (Nội dung) | - | Khóa khi theo điều kiện trên màn hình |
| Tiền tệ | - | Khóa khi theo điều kiện trên màn hình |
| Khách hàng/Nhà cung cấp | - | Khóa khi theo điều kiện trên màn hình |
| Tài khoản đích | - | Khóa khi theo điều kiện trên màn hình |
| Sổ nhật ký đích | - | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình |
| Giao dịch thanh toán | - | Không sửa tay |
| Token thanh toán đã lưu | - | Khóa khi theo điều kiện trên màn hình |
| Thanh toán gốc | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ghi chú nội bộ | - | Khóa khi theo điều kiện trên màn hình |
| Các dòng bút toán chờ thanh toán | - | Khóa khi theo điều kiện trên màn hình |
| Tự động điền | - | Khóa khi theo điều kiện trên màn hình |
| Tham chiếu | - | Khóa khi theo điều kiện trên màn hình |
| Đối tượng thụ hưởng | - | Khóa khi theo điều kiện trên màn hình |
| TK thụ hưởng | - | Khóa khi theo điều kiện trên màn hình |
| Nhân viên | - | Khóa khi theo điều kiện trên màn hình |
| Đơn mua | - | Khóa khi theo điều kiện trên màn hình |
| Chi tiết thanh toán | - | Khóa khi theo điều kiện trên màn hình hoặc Từ giải ngân vay |
| Chuyển trực tiếp | - | Khóa khi theo điều kiện trên màn hình |
| Borrow Contract | - | Không sửa tay |
| Hợp đồng Vay | - | Không sửa tay |
| Thanh toán Thu hộ / Chi hộ | - | Khóa khi theo điều kiện trên màn hình hoặc trạng thái posted, cancel |
| Chi tiết Thu hộ / Chi hộ | - | Khóa khi trạng thái posted, cancel |
| Mã khế ước | - | Khóa khi theo điều kiện trên màn hình |
| Địa chỉ người thụ hưởng | - | Khóa khi theo điều kiện trên màn hình |
| Bank debit advice | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quy đổi tỷ giá thủ công | - | Khóa khi theo điều kiện trên màn hình |
| Tỷ giá | - | Khóa khi theo điều kiện trên màn hình |
| Giải ngân vay | - | Khóa khi luôn khóa trên một số màn hình |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm dòng mới khi trạng thái là Chưa thanh toán.
- Hệ thống cho phép xóa dòng khi trạng thái là Chưa thanh toán.

Xóa chứng từ:
- Chứng từ chỉ có thể xóa khi ở trạng thái Chưa thanh toán.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống thực hiện hành động Đăng ký thanh toán khi người dùng thực hiện hành động này trên chứng từ.

Hệ thống gửi email với tiêu đề [Tên công ty] Payment Receipt (Ref [Số tham chiếu]) đến đối tác liên quan.

Hệ thống theo dõi các thay đổi sau trên chứng từ:
* Tài khoản người nhận
* Chuyển tiền nội bộ
* Phương thức
* Loại thanh toán
* Kiểu Đối tác
* Diễn giải thanh toán (Nội dung)
* Khách hàng/Nhà cung cấp
* Số tiền đã ký
* Loại
* Đối tượng thụ hưởng
* TK thụ hưởng
* Tỷ giá
* Bỏ qua trùng số hóa đơn

Hệ thống thực hiện các tác động phụ sau khi đăng ký thanh toán:
* Tạo thanh toán chuyển tiền nội bộ đi kèm
* Theo dõi các đơn mua hàng liên quan
* Buộc tạo số tự động

> **Lưu ý:** Các hành động tự động và tác động phụ được thực hiện khi người dùng kích hoạt hành động Đăng ký thanh toán trên chứng từ Thanh toán.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện xác nhận Thanh toán, hệ thống sẽ thực hiện các hành động tự động sau:

#### Tạo Giao dịch Thanh toán
Khi xác nhận thanh toán, hệ thống sẽ tạo Giao dịch Thanh toán nếu thanh toán đó có mã định danh thanh toán và chưa có giao dịch thanh toán đi kèm.

#### Bút toán và Đối soát
Hệ thống thực hiện các nghiệp vụ kế toán sau khi xác nhận:
*   Đối soát đối tác: Đối với các thanh toán có dòng đối tác, hệ thống tự động thực hiện đối soát cho các dòng có số tiền phân bổ khác 0.
*   Đối soát dòng thanh toán: Hệ thống tự động đối soát cho các dòng trong Dòng thanh toán nếu chúng có dòng bút toán tương ứng và chưa được đối soát.
*   Đối soát bảng chi phí: Hệ thống thực hiện đối soát bảng chi phí và cập nhật phân bổ cho các dòng bút toán nếu có bảng chi phí liên quan.
*   Đối soát tạm ứng nhân viên: Hệ thống thực hiện đối soát tạm ứng nhân viên và tự động chuyển trạng thái đối soát sang Đã hoàn thành nếu số dư bằng 0.

#### Xử lý chênh lệch tỷ giá
Nếu thanh toán thỏa mãn các điều kiện sau:
*   Có giao dịch thanh toán.
*   Đơn vị tiền tệ của giao dịch thanh toán khác với đơn vị tiền tệ của thanh toán.
*   Trạng thái là Nháp.
*   Loại đối tác là Khách hàng.
*   Loại thanh toán là Thu vào.

Hệ thống sẽ tính toán chênh lệch tỷ giá. Nếu có chênh lệch, hệ thống tự động tạo và xác nhận bút toán chênh lệch tỷ giá. Sau đó, hệ thống cập nhật tham chiếu cho bút toán chênh lệch này bằng tên của thanh toán.

#### Các nghiệp vụ bổ sung khác
*   Phân bổ thanh toán thay: Hệ thống tạo bút toán phân bổ cho các thanh toán có phân bổ thanh toán thay hợp lệ.
*   Xác nhận nhập khẩu: Nếu thanh toán có liên kết với tờ khai nhập khẩu tùy chỉnh và tờ khai đó đã được thanh toán với trạng thái Xác nhận, hệ thống sẽ tự động chuyển trạng thái tờ khai sang Đã hoàn thành.
*   Ghi nhớ tài khoản vay: Hệ thống thực hiện ghi nhớ các tài khoản vay sau khi thanh toán được xác nhận.
*   Kiểm tra quy định: Hệ thống kiểm tra các quy định về khóa ngày thuế, khóa sổ nhật ký và kiểm tra các tài khoản cha trước khi cho phép xác nhận.

> **Quan trọng:** Hệ thống không cho phép xác nhận thanh toán nếu:
> *   Thanh toán là chuyển khoản nội bộ nhưng không đúng đối tác công ty.
> *   Có tham chiếu đã bị xóa.
> *   Vừa có dòng thanh toán vừa có dòng đối tác.
> *   Đơn vị nhận thanh toán yêu cầu xác thực ngân hàng nhưng chưa được xác thực.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Payment Receipt
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: qweb-pdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### Payment Receipt (Template 01-TT/02-TT)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: qweb-pdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC chung (BIDV, SHB, VCB, VTB) (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Agribank (A4)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - BIDV (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - BVBank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - MB Bank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - MBV (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Nam A Bank (A4)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - OCB (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - PGBank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Sacombank (A4)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - SHB (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Techcombank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - TPBank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Vietcombank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Vietinbank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - VIB (A4)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - VPBank (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - Indovina (A4)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### UNC - NCB (A5)
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: fillpdf
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### Phiếu Chi
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: controller
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

### Phiếu Thu
*   Nơi mở: Danh sách Thanh toán
*   Người xem: Không có
*   Tham số lọc: Không có
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có
*   Định dạng: controller
*   Khổ giấy: Không có
*   In nhiều bản ghi: Không có
*   Ngôn ngữ in: Không có
*   Lưu bản in thành tệp đính kèm: Không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | có |
| User: Own Documents Only | có | - | - | - |
| User | có | - | - | - |
| loan user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc công ty áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm để có quyền truy cập.
Các nhóm người dùng như Nhân viên bán hàng, Nhân viên mua hàng và Người dùng khoản vay đều có quyền Xem thanh toán. Nhóm Kế toán hóa đơn có quyền Đọc, Ghi, Tạo và Xóa thanh toán. Hệ thống ẩn các nút Reset To Draft, Request Cancel, Refund và Transfers đối với các nhóm không được cấp quyền. Một số chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền như Đăng bài, Đồng bộ khoản chi từ thanh toán nháp và Ghi chú giải ngân.
Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các dòng bút toán chờ thanh toán | Danh sách dòng con của chứng từ | Đối ứng thanh toán |
| Chi tiết thanh toán | Danh sách dòng con của chứng từ | Chi tiết thanh toán |
| Chi tiết Thu hộ / Chi hộ | Danh sách dòng con của chứng từ | Thu hộ / chi hộ |
| Dòng phân bổ | Danh sách dòng con của chứng từ | Dòng phân bổ thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_payment.md](../../_tech/ke_toan_tai_chinh/account_payment.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
