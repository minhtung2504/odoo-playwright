---
title: Thanh toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.payment
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Thanh toán dùng để quản lý các giao dịch thanh toán và đối chiếu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chưa thanh toán sang Thanh toán một phần hoặc Đã thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Get Outstanding, Open Invoices, Open Bills, Open Statement Lines, View Loan Disbursements, View Refunds, Open Journal Entry, Transfers, Open Destination Journal, Cancel, Request Cancel, Reset To Draft, Refund, Mark as Sent, Unmark as Sent, Add, Open Expense Report.
- [Chặn chính](#quy-tắc-chặn): Hệ thống cho phép thêm và xóa dòng khi chứng từ ở trạng thái Chưa thanh toán.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thanh toán: Làm thế nào để lấy các dòng bút toán chờ thanh toán?
Cách hỏi khác: Lấy dòng bút toán chờ thanh toán
Nhấn nút Get Outstanding. Hệ thống cập nhật trường Các dòng bút toán chờ thanh toán.
Xem mục Lấy các dòng bút toán chờ thanh toán.

#### Thanh toán: Làm thế nào để xem các loại chứng từ liên quan?
Cách hỏi khác: Xem hóa đơn liên quan; Xem giải ngân khoản vay
Nhấn các nút tương ứng tùy vào điều kiện:
- Nhấn nút Open Invoices khi Hóa đơn đã đối chiếu là 0.
- Nhấn nút Open Bills khi Hóa đơn thanh toán đã đối chiếu là 0.
- Nhấn nút Open Statement Lines khi Dòng sao kê đã đối chiếu là 0.
- Nhấn nút View Loan Disbursements khi Loan Disbursement Count là 0.
- Nhấn nút View Refunds khi Số hoàn tiền là 0.
Xem mục Xem các loại chứng từ liên quan.

#### Thanh toán: Làm thế nào để hủy hoặc đưa chứng từ về trạng thái nháp?
Cách hỏi khác: Hủy chứng từ thanh toán; Đặt lại trạng thái nháp
Nhấn nút Cancel để hủy chứng từ. Nhấn nút Request Cancel để yêu cầu hủy. Nhấn nút Reset To Draft để đưa chứng từ về trạng thái nháp.
Xem mục Hủy và đặt lại trạng thái.

#### Thanh toán: Làm thế nào để thực hiện hoàn tiền?
Cách hỏi khác: Cách hoàn tiền
Nhấn nút Refund khi Khoản hiện có để hoàn tiền ≤ 0.
Xem mục Hoàn tiền.

#### Thanh toán: Tại sao không thể xóa chứng từ?
Cách hỏi khác: Điều kiện xóa chứng từ
Chứng từ chỉ có thể xóa khi ở trạng thái Chưa thanh toán.
Xem mục Xóa chứng từ.

#### Thanh toán: Tại sao hệ thống không cho phép ghi sổ?
Cách hỏi khác: Lỗi không ghi sổ được; Tại sao không ghi sổ
Hệ thống kiểm tra các điều kiện sau và ngăn chặn nếu không thỏa mãn:
- Tài khoản ngân hàng của đối tác chưa được xác thực thủ công.
- Đối tác của chuyển khoản nội bộ không phải là công ty (hoặc ngược lại).
- Các tham chiếu đã bị xóa.
- Chứng từ có cả Dòng thanh toán và Đối tác (phải xóa bớt một trong hai).
- Hệ thống đang cấu hình khóa ghi sổ và có thông báo khóa ngày thuế.
Xem mục Các quy tắc kiểm tra và ràng buộc.

#### Thanh toán: Tự động điền: Trường Bank debit advice lấy từ đâu?
Cách hỏi khác: Bank debit advice lấy từ đâu; Có sửa được Bank debit advice không?
Trường Bank debit advice được hệ thống tự tính hoặc tự lấy. Trường này không cho phép sửa tay.
Xem mục Sửa và xóa thanh toán theo trạng thái.

#### Phân hệ khác: Khi xác nhận thanh toán hệ thống ghi sổ gì?
Cách hỏi khác: Xác nhận thanh toán có ghi sổ gì không?
Hệ thống thực hiện ghi sổ cho chứng từ Thanh toán. Hệ thống tự động thực hiện đối chiếu cho các dòng có trong phần Đối tác nếu có giá trị phân bổ khác không phải 0. Hệ thống tự động tạo và ghi sổ bút toán chênh lệch tỷ giá nếu thuộc loại khách hàng, trạng thái Nháp, loại thanh toán là Thu vào và có sự khác biệt về tỷ giá.
Xem mục Tạo Bút toán và Hóa đơn.

#### Thanh toán: Phân hệ khác: Hệ thống có tự động đối chiếu tạm ứng không?
Cách hỏi khác: Có tự động đối chiếu tạm ứng không?
Nếu chứng từ có liên kết với đối chiếu tạm ứng nhân viên, hệ thống sẽ thực hiện đối chiếu và tự động chuyển trạng thái đối chiếu sang Xong nếu số dư bằng 0.
Xem mục Tạo Bút toán và Hóa đơn.

#### Thanh toán: Phân hệ khác: Hệ thống có xử lý phiếu chi phí không?
Cách hỏi khác: Có xử lý phiếu chi phí không?
Hệ thống thực hiện đối chiếu phiếu chi phí. Nếu chứng từ có liên kết với phiếu chi phí và không có dòng thanh toán nhưng có phân bổ phân tích, hệ thống sẽ cập nhật phân bổ phân tích cho các dòng của bút toán.
Xem mục Tạo Bút toán và Hóa đơn.

#### Thanh toán: Báo cáo: Số trên báo cáo Payment Receipt lấy từ đâu?
Cách hỏi khác: Báo cáo Payment Receipt lấy dữ liệu từ đâu?
Dữ liệu từ chứng từ Thanh toán.
Xem mục Payment Receipt.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập các menu sau để quản lý chứng từ Thanh toán:
- Invoicing ‣ Customers ‣ Payments
- Invoicing ‣ Vendors ‣ Payments
- Invoicing ‣ Banking & Cash ‣ Internal Transfers
- Invoicing ‣ Employees ‣ Receivables Payments
- Invoicing ‣ Employees ‣ Payables Payments

Các danh mục cần khai báo trước:
- Bút toán
- Loại thanh toán
- Kiểu Đối tác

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
| Chưa thanh toán | Chưa thanh toán | Xem hoàn tiền | Chưa xác định [?] | Số hoàn tiền là 0 |
| Chưa thanh toán | Chưa thanh toán | Mở báo cáo chi phí | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Xem giải ngân khoản vay | Chưa xác định [?] | Loan Disbursement Count là 0 |
| Chưa thanh toán | Chưa thanh toán | Reset To Draft | Billing | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Cancel | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Request Cancel | Billing | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Mark as Sent | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Unmark as Sent | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Refund | Billing | Khoản hiện có để hoàn tiền ≤ 0 |
| Chưa thanh toán | Chưa thanh toán | Generate Number | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | Add | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those bills | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those payments | Chưa xác định [?] | Theo điều kiện trên màn hình |
| Chưa thanh toán | Chưa thanh toán | one of those expenses | Chưa xác định [?] | Theo điều kiện trên màn hình |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Nhấn nút Confirm.
2. Hệ thống cập nhật trường Nhân viên.
3. Chứng từ chuyển sang trạng thái đã xác nhận.

### Lấy số chứng từ
1. Nhấn nút Generate Number.
2. Hệ thống hiển thị thông báo xác nhận: "Are you sure you want to generate the number for this payment? Please ensure Payment date and Journal are set correctly."
3. Hệ thống tạo số cho chứng từ thanh toán.

### Lấy các dòng bút toán chờ thanh toán
1. Nhấn nút Get Outstanding.
2. Hệ thống cập nhật trường Các dòng bút toán chờ thanh toán.

### Xem các loại chứng từ liên quan
1. Nhấn nút Open Invoices khi Hóa đơn đã đối chiếu là 0.
2. Nhấn nút Open Bills khi Hóa đơn thanh toán đã đối chiếu là 0.
3. Nhấn nút Open Statement Lines khi Dòng sao kê đã đối chiếu là 0.
4. Nhấn nút View Loan Disbursements khi Loan Disbursement Count là 0.
5. Nhấn nút View Refunds khi Số hoàn tiền là 0.

### Xem chi tiết bút toán và chuyển khoản
1. Nhấn nút Open Journal Entry để xem bút toán.
2. Nhấn nút Transfers để xem các chuyển khoản.
3. Nhấn nút Open Destination Journal để mở sổ nhật ký đích.

### Hủy và đặt lại trạng thái
1. Nhấn nút Cancel để hủy chứng từ.
2. Nhấn nút Request Cancel để yêu cầu hủy.
3. Nhấn nút Reset To Draft để đưa chứng từ về trạng thái nháp.

### Hoàn tiền
1. Nhấn nút Refund khi Khoản hiện có để hoàn tiền ≤ 0.

### Gửi và nhận thông báo
1. Nhấn nút Mark as Sent để đánh dấu đã gửi.
2. Nhấn nút Unmark as Sent để bỏ đánh dấu đã gửi.

### Các thao tác khác
1. Nhấn nút Add để thêm dữ liệu.
2. Nhấn nút Open Expense Report để mở báo cáo chi phí.
3. Nhấn nút one of those bills [?].
4. Nhấn nút one of those payments [?].
5. Nhấn nút one of those expenses [?].

## Kịch bản minh họa

Kịch bản này mô tả quá trình từ khi tạo chứng từ thanh toán cho đến khi hoàn tất ghi sổ.

Các bước thực hiện:
1. Tạo chứng từ Thanh toán với trạng thái Dự thảo.
2. Nhập các thông tin cần thiết bao gồm Ngày thanh toán, Bút toán và các dòng thanh toán.
3. Nhấn nút Generate Number để hệ thống tự động tạo số thứ tự cho bút toán dựa trên Ngày thanh toán và chuỗi số hiện tại.
4. Nhấn nút Confirm để thực hiện ghi sổ.

Kết quả hệ thống:
*   Trạng thái: Chuyển sang Đã thanh toán.
*   Chứng từ sinh ra: Hệ thống sinh bút toán ở trạng thái Đã ghi sổ.
*   Bút toán Nợ/Có: Hệ thống tự động ghi sổ dựa trên các trường cấu hình trên chứng từ.
*   Hành động liên kết:
    *   Hệ thống kiểm tra và tạo Giao dịch Thanh toán nếu có mã thanh toán (payment token) nhưng chưa có giao dịch.
    *   Hệ thống thực hiện đối chiếu cho các dòng có trong phần Đối tác nếu có giá trị phân bổ khác không phải 0.
    *   Nếu chứng từ thuộc loại khách hàng, trạng thái Nháp, loại thanh toán là Thu vào và có sự khác biệt về tỷ giá, hệ thống tự động tạo và ghi sổ bút toán chênh lệch tỷ giá.
    *   Hệ thống tự động tạo bút toán phân bổ nếu có các bản ghi phân bổ thanh toán hợp lệ chưa được xác nhận.
    *   Hệ thống thực hiện đối chiếu và chuyển trạng thái sang Xong cho đối chiếu tạm ứng nhân viên nếu số dư bằng 0.
    *   Hệ thống thực hiện đối chiếu phiếu chi phí và cập nhật phân bổ phân tích cho các dòng của bút toán.
    *   Hệ thống tự động chuyển trạng thái tờ khai nhập khẩu sang Xong nếu tờ khai đã được thanh toán với trạng thái Xác nhận.

Số liệu minh họa:
*   Số tiền thanh toán: 1.000.000 VNĐ.
*   Ngày thanh toán: 01/01/2024.
*   Bút toán: [Số tự động sinh].

### Kịch bản hoàn tác trạng thái thanh toán

Kịch bản này mô tả việc đưa một chứng từ đã thanh toán trở về trạng thái dự thảo để chỉnh sửa.

Các bước thực hiện:
1. Chọn chứng từ Thanh toán đang ở trạng thái Chưa thanh toán, Thanh toán một phần hoặc Đã thanh toán.
2. Nhấn nút Reset To Draft.

Kết quả hệ thống:
*   Trạng thái: Chuyển về Dự thảo.
*   Chứng từ liên quan: Các chứng từ liên quan bị xóa và trạng thái của chúng được chuyển về Dự thảo.
*   Quy trình: Hệ thống mở lại quy trình cho các tài nguyên liên quan đến các thanh toán đã vào sổ có dòng dữ liệu liên quan đến tài khoản phải trả nhân viên.
*   Bút toán Nợ/Có: Hệ thống cập nhật dựa trên trường cấu hình.

> **Quan trọng:** Các bút toán được tạo tự động sẽ sử dụng tài khoản được cấu hình trên các trường tương ứng của chứng từ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (94 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bút toán | Journal Entry | Liên kết với bút toán kế toán. | Chuẩn Odoo |
| Đã đối chiếu | Is Reconciled | Cho biết thanh toán đã được đối chiếu chưa. | Chuẩn Odoo |
| Đã khớp với sao kê ngân hàng | Is Matched With a Bank Statement | Cho biết thanh toán đã khớp với sao kê ngân hàng chưa. | Chuẩn Odoo |
| Ngân hàng đối tác khả dụng | Available Partner Bank Ids | Danh sách tài khoản ngân hàng của đối tác khả dụng. | Chuẩn Odoo |
| Tài khoản người nhận | Recipient Bank Account | Chọn tài khoản ngân hàng của người nhận. | Chuẩn Odoo |
| Chuyển tiền nội bộ | Internal Transfer | Đánh dấu giao dịch chuyển tiền nội bộ. | Chuẩn bị ghi đè |
| URL mã QR | QR Code URL | Hiển thị mã QR để thanh toán. | Chuẩn Odoo |
| Thanh toán chuyển khoản nội bộ kết hợp | Paired Internal Transfer Payment Id | Liên kết với thanh toán chuyển khoản nội bộ kết hợp. | Chuẩn Odoo |
| Phương thức thanh toán | Payment Method | Chọn phương thức thanh toán cụ thể. | Chuẩn Odoo |
| Dòng phương thức thanh toán khả dụng | Available Payment Method Line Ids | Danh sách các phương thức thanh toán khả dụng. | Chuẩn Odoo |
| Sổ nhật ký khả dụng | Available Journal Ids | Danh sách các sổ nhật ký khả dụng. | Chuẩn Odoo |
| Số tiền | Amount | Số tiền của giao dịch thanh toán. | Chuẩn bị ghi đè |
| Loại thanh toán | Payment Type | Chọn loại thanh toán (thu hoặc chi). | Chuẩn Odoo |
| Kiểu Đối tác | Partner Type | Xác định kiểu đối tác của giao dịch. | Chuẩn bị ghi đè |
| Diễn giải thanh toán (Nội dung) | Payment Reference (Memo) | - | Chuẩn bị ghi đè |
| Tiền tệ | Currency | Chọn loại tiền tệ cho thanh toán. | Chuẩn Odoo |
| Khách hàng/Nhà cung cấp | Customer/Vendor | Chọn khách hàng hoặc nhà cung cấp. | Chuẩn Odoo |
| Tài khoản chờ thanh toán | Outstanding Account | Chọn tài khoản chờ thanh toán. | Chuẩn bị ghi đè |
| Tài khoản đích | Destination Account | Chọn tài khoản đích cho thanh toán. | Chuẩn bị ghi đè |
| Sổ nhật ký đích | Destination Journal | Chọn sổ nhật ký đích cho thanh toán. | Chuẩn Odoo |
| # Hóa đơn đã đối chiếu | # Reconciled Invoices | Số lượng hóa đơn đã đối chiếu. | Chuẩn Odoo |
| Loại hóa đơn đã đối chiếu | Reconciled Invoices Type | Loại hóa đơn đã đối chiếu. | Chuẩn Odoo |
| # Hóa đơn thanh toán đã đối chiếu | # Reconciled Bills | Số lượng hóa đơn thanh toán đã đối chiếu. | Chuẩn Odoo |
| # Dòng sao kê đã đối chiếu | # Reconciled Statement Lines | Số lượng dòng sao kê đã đối chiếu. | Chuẩn Odoo |
| Mã | Payment Method Code | Mã định danh phương thức thanh toán. | Chuẩn Odoo |
| Hiển thị tài khoản ngân hàng đối tác | Show Partner Bank Account | Hiển thị tài khoản ngân hàng đối tác. | Chuẩn Odoo |
| Yêu cầu tài khoản ngân hàng đối tác | Require Partner Bank Account | Yêu cầu nhập tài khoản ngân hàng đối tác. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của giao dịch. | Chuẩn Odoo |
| Số tiền đã ký | Amount Signed | Số tiền đã ký của giao dịch. | Chuẩn Odoo |
| Số tiền theo tiền tệ của công ty đã ký | Amount Company Currency Signed | Số tiền theo tiền tệ công ty đã ký. | Chuẩn Odoo |
| Giao dịch thanh toán | Payment Transaction | Liên kết với giao dịch thanh toán. | Chuẩn Odoo |
| Token thanh toán đã lưu | Saved Payment Token | Token thanh toán đã lưu. | Chuẩn Odoo |
| Khoản hiện có để hoàn tiền | Amount Available For Refund | Số tiền hiện có để hoàn tiền. | Chuẩn Odoo |
| Token thanh toán phù hợp | Suitable Payment Token Ids | Danh sách các token thanh toán phù hợp. | Chuẩn Odoo |
| Sử dụng phương thức thanh toán điện tử | Use Electronic Payment Method | Đánh dấu sử dụng phương thức thanh toán điện tử. | Chuẩn Odoo |
| Thanh toán gốc | Source Payment | Liên kết với thanh toán gốc của khoản hoàn tiền. | Chuẩn Odoo |
| Số hoàn tiền | Refunds Count | Số lượng khoản hoàn tiền. | Chuẩn Odoo |
| Ghi chú nội bộ | Internal Notes | Ghi chú nội bộ cho giao dịch. | Tùy chỉnh Xboss |
| Các dòng bút toán chờ thanh toán | Outstanding Journal Items | Danh sách các dòng đối ứng thanh toán. | Tùy chỉnh Xboss |
| Cho phép lấy công nợ chưa thanh toán | Allow Get Outstanding | Cho phép lấy công nợ chưa thanh toán. | Tùy chỉnh Xboss |
| Tự động điền | Auto-complete | Tự động điền từ các dòng định khoản của sổ nhật ký. | Tùy chỉnh Xboss |
| Các dòng công nợ khả dụng | Available Outstanding Line Ids | Chọn các dòng công nợ chưa thanh toán từ danh sách khả dụng. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Chọn loại thanh toán từ danh sách các dòng loại thanh toán. | Tùy chỉnh Xboss |
| Các dòng loại thanh toán khả dụng | Available Payment Type Line Ids | Chọn các dòng loại thanh toán khả dụng từ danh sách. | Tùy chỉnh Xboss |
| Loại | Type | - | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Ghi số tham chiếu cho chứng từ gốc. | Tùy chỉnh Xboss |
| Số lượng các khoản chưa thanh toán | Count Outstanding | Số lượng các khoản chưa thanh toán. | Tùy chỉnh Xboss |
| Đối tượng thụ hưởng | Beneficiary | Chọn đối tượng thụ hưởng cho thanh toán. | Tùy chỉnh Xboss |
| TK thụ hưởng | Beneficiary Account Number | Chọn tài khoản ngân hàng của người thụ hưởng. | Tùy chỉnh Xboss |
| Thay đổi người thụ hưởng | Is Alternative Beneficiary | Đánh dấu nếu thay đổi người thụ hưởng. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên thực hiện thanh toán. | Tùy chỉnh Xboss |
| Đơn mua | Purchases Orders | Chọn các đơn mua hàng liên quan. | Tùy chỉnh Xboss |
| Số chứng từ gốc | No. of Origin | Ghi số chứng từ gốc để hiển thị trên bản in. | Tùy chỉnh Xboss |
| Người nộp / nhận | Recipient / Payer | Ghi tên người nộp hoặc người nhận. | Tùy chỉnh Xboss |
| Chi tiết thanh toán | Payment Details | Ghi chi tiết các dòng thanh toán. | Tùy chỉnh Xboss |
| Hiển thị chi tiết thanh toán | Show Payment Lines | Hiển thị bảng chi tiết thanh toán. | Tùy chỉnh Xboss |
| Gợi ý các dòng | Suggest Lines | Tự động gợi ý các dòng chưa thanh toán. | Tùy chỉnh Xboss |
| Chuyển trực tiếp | Is Direct | - | Tùy chỉnh Xboss |
| Borrow Contract | Borrow Contract | Chọn hợp đồng vay. | Tùy chỉnh Xboss |
| Hợp đồng Vay | Lending Contract | Chọn hợp đồng cho vay. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Purchase Requisition | Chọn yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Sale Id | Sale Id | - | Tùy chỉnh Xboss |
| Purchase Id | Purchase Id | - | Tùy chỉnh Xboss |
| Thanh toán Thu hộ / Chi hộ | On-Behalf Payment | Đánh dấu nếu thanh toán thay cho đối tác khác. | Tùy chỉnh Xboss |
| Chi tiết Thu hộ / Chi hộ | On-behalf payment distribution | Ghi chi tiết thanh toán thu hộ hoặc chi hộ. | Tùy chỉnh Xboss |
| Tài khoản Thu hộ / Chi hộ | On-behalf Account | Chọn tài khoản cho thanh toán thu hộ hoặc chi hộ. | Tùy chỉnh Xboss |
| Thanh toán Thu hộ / Chi hộ khả dụng | Has Valid On-behalf Payment Distributions | - | Tùy chỉnh Xboss |
| Tạo dòng điều chỉnh cho thanh toán thu hộ / chi hộ | Create On-behalf Payment Write Off | Tạo dòng điều chỉnh cho thanh toán thu hộ hoặc chi hộ. | Tùy chỉnh Xboss |
| Trạng thái thanh toán thu hộ / chi hộ | On-behalf Payback Status | - | Tùy chỉnh Xboss |
| Mã khế ước | Disbursement Code | Ghi mã khế ước cho việc giải ngân. | Tùy chỉnh Xboss |
| Địa chỉ người thụ hưởng | Beneficiary Address | Ghi địa chỉ của người thụ hưởng. | Tùy chỉnh Xboss |
| Đề nghị tạm ứng | Employee Advance | Chọn đề nghị tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Đối soát tạm ứng | Employee Advance Reconcile | Chọn đối soát tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Advice line | Advice line | - | Tùy chỉnh Xboss |
| Bank debit advice | Bank debit advice | - | Tùy chỉnh Xboss |
| Generated from a bank debit advice | Generated from a bank debit advice | Đánh dấu nếu thanh toán được tạo từ thông báo báo nợ. | Tùy chỉnh Xboss |
| Quy đổi tỷ giá thủ công | Apply Manual Exchange | Kích hoạt quy đổi tỷ giá thủ công. | Tùy chỉnh Xboss |
| Tỷ giá | Rate | Nhập tỷ giá quy đổi thủ công. | Tùy chỉnh Xboss |
| Hiển thị tiền tệ thủ công | Is Display Manual Currency | Hiển thị loại tiền tệ quy đổi thủ công. | Tùy chỉnh Xboss |
| Phương thức thanh toán chi phí | Expense Payment Mode | Chọn phương thức thanh toán cho chi phí. | Tùy chỉnh Xboss |
| Sẵn sàng thanh toán | Is Ready Payment | Xác định trạng thái sẵn sàng thanh toán. | Tùy chỉnh Xboss |
| Dòng phân bổ | Allocation Lines | Lưu trữ danh sách các dòng phân bổ thanh toán. | Tùy chỉnh Xboss |
| Đề nghị thanh toán | Approval Ref | Liên kết với đề nghị thanh toán. | Tùy chỉnh Xboss |
| Phiếu thanh toán | Payments | Lưu trữ danh sách các phiếu thanh toán. | Tùy chỉnh Xboss |
| Loại | Workflow Type | Chọn loại quy trình. | Tùy chỉnh Xboss |
| Có liên kết với đề nghị thanh toán | Is Linked to Request Payment | Xác định xem có liên kết với đề nghị thanh toán hay không. | Tùy chỉnh Xboss |
| Giải ngân vay | Loan Disbursement | Liên kết với giải ngân vay. | Tùy chỉnh Xboss |
| Từ giải ngân vay | From Loan Disbursement | Xác định nếu chứng từ này từ giải ngân vay. | Tùy chỉnh Xboss |
| Loan Disbursement Count | Loan Disbursement Count | Số lượng giải ngân vay. | Tùy chỉnh Xboss |
| Hiển thị cảnh báo trùng số hóa đơn | Display Warning Duplicate Ref | Xác định việc hiển thị cảnh báo trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn | Duplicated Ref Ids | Lưu trữ danh sách các chứng từ bị trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với chi phí | Duplicated Expense Ref Ids | - | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với hóa đơn mua hàng | Duplicated Bill Ref Ids | Lưu trữ danh sách các chứng từ bị trùng số hóa lừa mua hàng. | Tùy chỉnh Xboss |
| Bỏ qua trùng số hóa đơn | Force Pass Unique Ref | Xác định việc bỏ qua cảnh báo trùng số hóa đơn. | Tùy chỉnh Xboss |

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
| Gửi | Thanh toán cho nhà cung cấp hoặc dịch vụ. |
| Nhận | Nhận tiền từ khách hàng hoặc dịch vụ. |

Giá trị của Kiểu Đối tác:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khách hàng | Đối tác kinh doanh bán hàng. |
| Nhà cung cấp | Đối tác cung cấp hàng hóa/dịch vụ. |
| Nhân viên | Đối tác nội bộ thuộc nhân sự. |

Giá trị của Loại hóa đơn đã đối chiếu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giấy báo có | Chứng từ nhận tiền. |
| Hóa đơn | Chứng từ xuất hóa đơn. |

Giá trị của Trạng thái thanh toán thu hộ / chi hộ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa thanh toán | Chứng từ chưa được thanh toán. |
| Thanh toán một phần | Chứng từ bị thanh toán một phần. |
| Đã thanh toán | Chứng từ đã được thanh toán hoàn tất. |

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
- Điều kiện trước: Trạng thái phải là Chưa thanh toán, Thanh toán một phần hoặc Đã thanh toán. Thiếu thì hệ thống báo "To record payments with [?], the recipient bank account must be manually validated. You should go on the partner bank account in order to validate it."
- Các bước xử lý:
  1. Kiểm tra nếu là chuyển khoản nội bộ, đối tác phải là công ty và ngược lại.
  2. Kiểm tra các tham chiếu liên quan, nếu bị xóa hệ thống báo "Reference have been delete ! Please choose other reference to pay !".
  3. Kiểm tra nếu có cả dòng thanh toán và dòng đối tác, hệ thống báo "You cannot post a payment with both payment lines and counterparty lines. Remove the lines in payment lines or counterparty lines before posting."
  4. Kiểm tra và xác thực phân bổ phân tích cho các dòng thanh toán.
  5. Kiểm tra cấu hình tài khoản cha và thực hiện kiểm tra trước khi ghi sổ.
  6. Kiểm tra và gán lại trường Nhân viên nếu đối tác không phải là nhân viên.
  7. Kiểm tra ngày khóa sổ thuế và thông báo khóa sổ nếu có.
  8. Thực hiện ghi sổ thanh toán.
  9. Kiểm tra và xử lý các giao dịch thanh toán qua token.
  10. Kiểm tra và xử lý các thanh toán cần giao dịch.
  11. Kiểm tra và xử lý các thanh toán đã hoàn tất giao dịch.
  12. Kiểm tra và hủy các thanh toán chưa hoàn tất giao dịch.
  13. Kiểm tra và xử lý các thanh toán có sự chênh lệch tỷ giá (đối với khách hàng và loại thanh toán vào).
  14. Tạo bút toán chênh lệch tỷ giá và ghi sổ.
  15. Cập nhật tham chiếu cho các dòng chênh lệch tỷ giá.
  16. Thực hiện đối soát các dòng thanh toán với các dòng chênh lệch tỷ giá.
  17. Kiểm tra và thực hiện các bước xử lý chuyển khoản nội bộ.
  18. Kiểm tra và thực hiện các bước xử lý thanh toán cho bên thứ ba.
  19. Kiểm tra và thực hiện các bước xử lý phân bổ thanh toán cho bên thứ ba.
  20. Kiểm tra và thực hiện các bước xử lý đối soát tiền tạm ứng của nhân viên.
  21. Thực hiện ghi nhớ các tài khoản cho vay.
  22. Thực hiện đối soát các dòng thanh toán với các dòng đối ứng.
- Dữ liệu tự lấy: Nhân viên lấy từ [?]
- Kết quả: Trạng thái đổi thành Đã thanh toán; sinh bút toán ở trạng thái Đã ghi sổ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate Number
- Kích hoạt: nút Generate Number trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Dự thảo, có Ngày thanh toán và Có bút toán. Thiếu thì hệ thống báo "Are you sure you want to generate the number for this payment? Please ensure Payment date and Journal are set correctly."
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có Ngày thanh toán, có bút toán và đang ở trạng thái Dự thảo.
  2. Hệ thống kiểm tra nếu tên bút toán trống hoặc là "/" và có nhật ký kèm theo chuỗi số.
  3. Hệ thống lấy số tiếp theo từ chuỗi số dựa trên Ngày thanh toán và bút toán hiện tại.
  4. Hệ thống cập nhật tên bút toán mới.
  5. Nếu cấu hình không cho phép sửa đổi sau khi tạo mã, hệ thống đánh dấu bút toán là đã đăng trước.
  6. Hệ thống gửi thông báo "Generated Number: [Số mới]" vào nhật ký hoạt động.
  7. Hệ thống thực hiện đảo ngược tên bút toán.
- Dữ liệu tự lấy: tên lấy từ chuỗi số của nhật ký
- Kết quả: tên bút toán đổi giá trị; sinh chứng từ ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Reset To Draft
- Kích hoạt: nút Reset To Draft trên Thanh toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Chưa thanh toán, Thanh toán một phần, Đã thanh toán.
- Các bước xử lý:
  1. Chuyển trạng thái thanh toán sang dự thảo.
  2. Chuyển trạng thái các chứng từ liên quan sang dự thảo.
  3. Xóa các chứng từ liên quan.
  4. Xác định các thanh toán đã vào sổ có dòng dữ liệu liên quan đến tài khoản phải trả nhân viên.
  5. Thực hiện mở lại quy trình cho các tài nguyên liên quan đến các thanh toán đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thanh toán chuyển về dự thảo; các chứng từ liên quan bị xóa; quy trình của tài nguyên liên quan được mở lại; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Loại bỏ các bút toán đối chiếu từ các dòng của thanh toán.
  2. Chuyển trạng thái thanh toán sang trạng thái Đã hủy.
  3. Hủy các chứng từ chuyển khoản liên quan đến thanh toán.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thanh toán đổi thành Đã hủy; sinh chứng từ ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới chứng từ Thanh toán.
  2. Hệ thống kiểm tra và đồng bộ hóa các dòng định khoản của chứng từ với dữ liệu thanh toán.
  3. Nếu dữ liệu thanh toán có dòng định khoản bổ sung, hệ thống sẽ bỏ qua bước đồng bộ hóa mặc định.
  4. Nếu dữ liệu thanh toán không có dòng định khoản bổ sung, hệ thống thực hiện đồng bộ hóa và kiểm tra tính hợp lệ của chứng từ:
     - Chứng từ phải luôn bao gồm: một dòng định khoản liên quan đến tài khoản thanh toán/thu nhận và một hoặc nhiều dòng định khoản liên quan đến tài khoản phải thu/phải trả.
     - Nếu không thỏa mãn, hệ thống báo lỗi: "The journal entry %s reached an invalid state relative to its payment. To be consistent, the journal entry must always contains: - one journal item involving the outstanding payment/receipts account. - one or more journal items involving a receivable/payable account."
  5. Hệ thống cập nhật phân bổ tài khoản phân tích cho các dòng định khoản nếu có sự thay đổi.
  6. Nếu thanh toán được thực hiện thay mặt cho người khác, hệ thống kiểm tra và xóa các dòng định khoản có số dư bằng 0.
  7. Nếu thanh toán có tham chiếu thanh toán khác với mô tả của chứng từ, hệ thống cập nhật mô tả của chứng từ bằng giá trị tham chiếu thanh toán.
- Dữ liệu tự lấy: không có
- Kết quả: sinh chứng từ Thanh toán ở trạng thái Chưa thanh toán; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Get Outstanding
- Kích hoạt: nút Get Outstanding trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Thanh toán phải có đầy đủ thông tin loại thanh toán, đối tác, công ty và tài khoản đích. Nếu thiếu hệ thống không thực hiện hành động.
- Các bước xử lý:
  1. Hệ thống kiểm tra các thông tin bắt buộc của chứng từ.
  2. Hệ thống tìm các dòng bút toán có trạng thái chờ thanh toán dựa trên công ty, loại tiền tệ, đối tác và loại thanh toán của chứng từ.
  3. Hệ thống xóa các dòng đối ứng hiện tại trên chứng từ.
  4. Hệ thống thêm các dòng đối ứng mới từ danh sách bút toán chờ thanh toán tìm được vào chứng từ.
- Dữ liệu tự lấy: Các dòng bút toán chờ thanh toán lấy từ danh sách bút toán của hệ thống dựa trên các tiêu chí cấu hình của chứng từ.
- Kết quả: Các dòng bút toán chờ thanh toán được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### one of those bills
- Kích hoạt: nút Một trong những hóa đơn trên Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động dựa trên loại hóa đơn được chọn trong ngữ cảnh.
  2. Nếu là hóa đơn (bill), hệ thống mở danh sách hóa đơn với bộ lọc theo danh sách hóa đơn được sao chép.
  3. Nếu là khoản thanh toán (payment), hệ thống mở danh sách khoản thanh toán với bộ lọc theo danh sách tham chiếu được sao chép.
  4. Nếu là chi phí (expense), hệ thống mở danh sách yêu cầu phê duyệt với bộ lọc theo danh sách chi phí được sao chép.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Transfers trên Thanh toán
- Ai được chạy: user có quyền truy cập tính năng kế toán, Show Accounting Features - Readonly. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện hiển thị các bút toán chuyển khoản.
  2. Nếu số lượng bút toán chuyển khoản khác 1, hệ thống hiển thị danh sách các bút toán chuyển khoản.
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
- Hệ thống cho phép thêm dòng mới khi chứng từ ở trạng thái Chưa thanh toán.
- Hệ thống cho phép xóa dòng khi chứng từ ở trạng thái Chưa thanh toán.

Xóa chứng từ:
- Chứng từ chỉ có thể xóa khi ở trạng thái Chưa thanh toán.

> **Lưu ý:** Hệ thống thực hiện kiểm tra các điều kiện sau khi lưu:
- Yêu cầu xác định phương thức thanh toán trên chứng từ.
- Đảm bảo đối tác trên chứng từ thanh toán trùng với đơn mua.
- Số tiền thanh toán phải bằng tổng số tiền của các dòng thanh toán.
- Tổng số tiền thanh toán thay cho người khác không được lớn hơn số tiền thanh toán.
- Yêu cầu xác định đối tác khi chọn tùy chọn Thanh toán thay cho người khác.
- Yêu cầu nhập và nhập giá trị dương cho trường Tỷ giá quy đổi.
- Kiểm tra trùng lặp yêu cầu thanh toán cho cùng một hóa đơn.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Lịch chạy tự động
Không có.

Hành động tự động
Hệ thống thực hiện hành động Đăng ký thanh toán cho các bản ghi được chọn.

Thông báo qua Email
Hệ thống gửi thông báo với tiêu đề: [Tên công ty] Payment Receipt (Ref [Số tham chiếu]) đến đối tác.

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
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

Tác động phụ
Hệ thống thực hiện các hành động sau khi có thông báo:
* Tạo thanh toán chuyển tiền nội bộ đi kèm.
* Theo dõi các đơn mua hàng liên quan.
* Buộc tạo số tự động.

## Liên kết phân hệ khác

Khi thực hiện xác nhận chứng từ Thanh toán, hệ thống sẽ thực hiện các hành động liên kết và tự động tạo chứng từ/giao dịch sau:

### Tạo Giao dịch Thanh toán
Khi xác nhận chứng từ Thanh toán, hệ thống kiểm tra nếu chứng từ có mã thanh toán (payment token) nhưng chưa có giao dịch thanh toán thì sẽ tự động tạo Giao dịch Thanh toán.

### Tạo Bút toán và Hóa đơn
Khi xác nhận chứng từ Thanh toán, hệ thống sẽ thực hiện các hành động sau:
*   Định khoản: Hệ thống thực hiện ghi sổ cho chứng từ Thanh toán.
*   Đối chiếu: Hệ thống tự động thực hiện đối chiếu cho các dòng có trong phần Đối tác (counterpart) nếu có giá trị phân bổ khác không phải 0.
*   Xử lý chênh lệch tỷ giá: Nếu chứng từ Thanh toán thuộc loại khách hàng, trạng thái là Nháp, loại thanh toán là Thu vào và có sự khác biệt về tỷ giá giữa tiền tệ của giao dịch và tiền tệ của hệ thống, hệ thống sẽ tự động tạo và ghi sổ bút toán chênh lệch tỷ giá.
*   Phân bổ thanh toán: Nếu chứng từ có các bản ghi phân bổ thanh toán hợp lệ và chưa có trạng thái Đã xác nhận hoặc Đã ghi sổ trên các bút toán chuyển khoản, hệ thống sẽ tự động tạo bút toán phân bổ.
*   Đối chiếu tạm ứng: Nếu chứng từ có liên kết với đối chiếu tạm ứng nhân viên, hệ thống sẽ thực hiện đối chiếu và tự động chuyển trạng thái đối chiếu sang Xong nếu số dư bằng 0.
*   Xử lý phiếu chi phí: Hệ thống thực hiện đối chiếu phiếu chi phí. Nếu chứng từ có liên kết với phiếu chi phí và không có dòng thanh toán nhưng có phân bổ phân tích, hệ thống sẽ cập nhật phân bổ phân tích cho các dòng của bút toán.
*   Xử lý nhập khẩu: Nếu chứng từ có liên kết với tờ khai nhập khẩu tùy chỉnh và tờ khai này đã được thanh toán với trạng thái Xác nhận, hệ thống sẽ tự động chuyển trạng thái tờ khai sang Xong.

### Các quy tắc kiểm tra và ràng buộc
Hệ thống thực hiện kiểm tra các điều kiện sau trước khi cho phép ghi sổ:
*   Xác thực tài khoản: Nếu yêu cầu tài khoản ngân hàng của đối tác nhưng tài khoản đó chưa được xác thực thủ công, hệ thống sẽ ngăn chặn việc ghi sổ.
*   Chuyển khoản nội bộ: Đối tác của chuyển khoản nội bộ phải là công ty và ngược lại.
*   Tham chiếu: Nếu các tham chiếu đã bị xóa, hệ thống sẽ yêu cầu chọn tham chiếu khác.
*   Dòng thanh toán và Đối tác: Không cho phép ghi sổ nếu chứng từ có cả Dòng thanh toán và Đối tác. Hệ thống sẽ yêu cầu xóa bớt một trong hai loại trước khi ghi sổ.
*   Khóa ngày thuế: Nếu hệ thống cấu hình khóa ghi sổ và có thông báo khóa ngày thuế, hệ thống sẽ hiển thị thông báo và ngăn chặn việc ghi sổ.
*   Nhân viên: Nếu chứng từ có liên kết với nhân viên nhưng loại đối tác không phải là nhân viên, hệ thống sẽ xóa liên kết với nhân viên trước khi ghi sổ.

> **Quan trọng:** Các bút toán được tạo tự động sẽ sử dụng tài khoản được cấu hình trên các trường tương ứng của chứng từ.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Payment Receipt
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: qweb-pdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### Payment Receipt (Template 01-TT/02-TT)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: qweb-pdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC chung (BIDV, SHB, VCB, VTB) (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Agribank (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - BIDV (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - BVBank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - MB Bank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - MBV (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Nam A Bank (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - OCB (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - PGBank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Sacombank (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - SHB (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Techcombank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - TPBank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Vietcombank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Vietinbank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - VIB (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - VPBank (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Indovina (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - NCB (A5)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

### UNC - Sacombank (A4)
*   Nơi mở: Tại chứng từ Thanh toán.
*   Người xem: Không xác định [?].
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Thanh toán.
*   Định dạng: fillpdf.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | có |
| User: Own Documents Only | có | - | - | - |
| User | có | - | - | - |
| loan user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc công ty áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; nếu một người thuộc nhiều nhóm, quyền sẽ là tổng hợp của các nhóm đó. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các nhóm người dùng như Nhân viên bán hàng, Nhân viên mua hàng và Người dùng khoản vay đều có quyền xem thanh toán. Nhóm hóa đơn có quyền đọc, ghi, tạo và xóa. Các nút như Hoàn tiền, Chuyển khoản và Đặt lại bản thảo được giới hạn theo nhóm. Một số chức năng chạy vượt phân quyền để xử lý nghiệp vụ hệ thống.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò chưa xác định [?].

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
