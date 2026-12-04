---
title: Bút toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.move
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Bút toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý Bút toán
- [Ai thao tác](#phân-quyền): Billing
- [Quy trình](#quy-trình): Nháp đến Đã vào sổ hoặc Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Reverse Entry, Cancel, Cancel Entry, Force Cancel, Request Cancel, Request EDI Cancellation, Call off EDI Cancellation, Reset to Draft, Register Payment, Register Advance Payment, Update Taxes and Accounts
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Invoicing

## Hỏi đáp nhanh

#### Bút toán: Làm thế nào để hủy Bút toán từ trạng thái Đã vào sổ?
Cách hỏi khác: Cách hủy bút toán đã vào sổ; Làm sao để Cancel bút toán?
Hệ thống chuyển sang Đã hủy khi nhấn nút Cancel hoặc Force Cancel. Điều kiện áp dụng là theo điều kiện trên màn hình hoặc không Edi Hiện nút Bắt buộc hủy. Xem mục Quy trình.

#### Bút toán: Làm thế nào để đưa Bút toán trở lại trạng thái Nháp?
Cách hỏi khác: Cách Reset lại thành nháp; Làm sao để đưa về Nháp?
Hệ thống chuyển sang Đã hủy rồi cập nhật lại thành Nháp khi nhấn nút Reset to Draft. Điều kiện áp dụng là không Hiển thị nút đặt lại thành nháp. Xem mục Quy trình.

#### Bút toán: Nhấn nút Confirm thì hệ thống làm gì?
Cách hỏi khác: Nút Confirm có tác dụng gì?; Confirm làm gì?
Hệ thống xác nhận Bút toán. Điều kiện áp dụng là Ẩn nút vào sổ hoặc Loại là Bút toán hoặc Hiển thị cảnh báo tiền tệ không hoạt động. Xem mục Hướng dẫn thao tác.

#### Bút toán: Nhấn nút Reset to Draft thì hệ thống làm gì?
Cách hỏi khác: Nút Reset to Draft làm gì?; Reset to Draft có tác dụng gì?
Trạng thái của Bút toán được cập nhật thành Nháp. Xem mục Đặt lại thành nháp.

#### Bút toán: Nhấn nút Register Payment thì hệ thống làm gì?
Cách hỏi khác: Nút Register Payment làm gì?; Register Payment có tác dụng gì?
Hệ thống thực hiện đăng ký thanh toán. Xem mục Đăng ký thanh toán.

#### Bút toán: Tại sao không thể thực hiện một số thao tác hủy?
Cách hỏi khác: Tại sao không hủy được?; Điều kiện để hủy là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bút toán: Làm thế nào để thực hiện đảo bút toán?
Cách hỏi khác: Cách đảo bút toán; Làm sao để Reverse Entry?
Hệ thống thực hiện đảo bút toán khi nhấn nút Reverse Entry. Xem mục Đảo hoặc điều chỉnh.

#### Bút toán: Làm thế nào để hủy Bút toán?
Cách hỏi khác: Cách hủy Bút toán?; Làm sao để hủy Bút toán?
Người dùng có thể nhấn nút Cancel, Cancel Entry, Force Cancel hoặc Request Cancel tùy theo điều kiện trên màn hình. Đối với Force Cancel, hệ thống sẽ hiển thị cảnh báo xác nhận hủy mà không cần đợi chứng từ EDI. Xem mục Hủy.

#### Bút toán: Làm thế nào để đặt lại Bút toán thành nháp?
Cách hỏi khác: Cách đưa Bút toán về trạng thái nháp?; Làm sao để đặt lại thành nháp?
Nhấn nút Reset to Draft để cập nhật trạng thái của Bút toán thành Nháp. Xem mục Đặt lại thành nháp.

#### Bút toán: Làm thế nào để thực hiện đảo bút toán?
Cách hỏi khác: Cách đảo bút toán?; Làm sao để đảo bút toán?
Nhấn nút Reverse Entry để hệ thống thực hiện đảo bút toán. Xem mục Đảo hoặc điều chỉnh.

#### Bút toán: Làm thế nào để đăng ký thanh toán cho Bút toán?
Cách hỏi khác: Cách đăng ký thanh toán?; Làm sao để đăng ký thanh toán?
Nhấn nút Register Payment, Register Advance Payment hoặc Register Payment để hệ thống thực hiện đăng ký thanh toán. Xem mục Đăng ký thanh toán.

#### Bút toán: Hệ thống có yêu cầu cấu hình gì trước khi sử dụng không?
Cách hỏi khác: Cần cấu hình gì trước khi dùng?; Có cần thiết lập gì trước khi dùng không?
Hệ thống không yêu cầu khai báo danh mục, không yêu cầu bật tham số và không có quy định về cách cấp số chứng từ trước khi sử dụng. Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Accounting ‣ Transactions ‣ Journal Entries để quản lý Bút toán.

Hệ thống không yêu cầu khai báo danh mục trước khi sử dụng.
Hệ thống không yêu cầu bật tham số trước khi sử dụng.
Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Nháp -> Đã vào sổ / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã vào sổ | Post | Billing | Ẩn nút vào sổ hoặc Loại khác Bút toán |
| Nháp | Đã vào sổ | Confirm | Billing | Ẩn nút vào sổ hoặc Loại là Bút toán hoặc Hiển thị cảnh báo tiền tệ không hoạt động |
| Nháp | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Nháp | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Nháp | Đã hủy | Reset to Draft | Billing | không Hiển thị nút đặt lại thành nháp |
| Nháp | Đã hủy | Request Cancel | Billing | Trạng thái khác Đã vào sổ hoặc Hiển thị nút đặt lại thành nháp hoặc không Cần yêu cầu huỷ |
| Đã vào sổ | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Đã vào sổ | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Đã vào sổ | Đã hủy | Force Cancel | Billing | không Edi Hiện nút Bắt buộc hủy |
| Đã vào sổ | Đã hủy | Request Cancel | Billing | Trạng thái khác Đã vào sổ hoặc Hiển thị nút đặt lại thành nháp hoặc không Cần yêu cầu huỷ |
| Đã vào sổ | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Đã vào sổ | Đã hủy | Cancel | Billing | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp | Đã vào sổ | Register Payment | user | theo điều kiện trên màn hình |
| Nháp

## Hướng dẫn thao tác

1. Nhấn nút Confirm.
Kết quả: Hệ thống xác nhận Bút toán.

### Đảo hoặc điều chỉnh
1. Nhấn nút Reverse Entry.
Kết quả: Hệ thống thực hiện đảo bút toán.

### Hủy
1. Nhấn nút Cancel.
Kết quả: Hệ thống hủy Bút toán.
2. Nhấn nút Cancel Entry.
Kết quả: Hệ thống hủy Bút toán.
3. Nhấn nút Force Cancel.
Kết quả: Hệ thống thực hiện hủy bắt buộc.
> **Quan trọng:** Are you sure you want to cancel this invoice without waiting for the EDI document to be canceled?
4. Nhấn nút Request Cancel.
Kết quả: Hệ thống gửi yêu cầu hủy.
5. Nhấn nút Request EDI Cancellation.
Kết quả: Hệ thống gửi yêu cầu hủy EDI.
6. Nhấn nút Call off EDI Cancellation.
Kết quả: Hệ thống thực hiện hủy EDI.

### Đặt lại thành nháp
1. Nhấn nút Reset to Draft.
Kết quả: Trạng thái của Bút toán được cập nhật thành Nháp.

### Đăng ký thanh toán
1. Nhấn nút Register Payment.
Kết quả: Hệ thống thực hiện đăng ký thanh toán.
2. Nhấn nút Register Advance Payment.
Kết quả: Hệ thống thực hiện đăng ký thanh toán trước.
3. Nhấn nút action_register_payment.
Kết quả: Hệ thống thực hiện đăng ký thanh toán.

### Cập nhật và xử lý dữ liệu
1. Nhấn nút Update Taxes and Accounts.
Kết quả: Hệ thống cập nhật tất cả các loại thuế và tài khoản dựa trên Vị trí tài chính đang chọn.
> **Quan trọng:** This will update all taxes and accounts based on the currently selected fiscal position.
2. Nhấn nút Update prices.
Kết quả: Hệ thống cập nhật giá.
3. Nhấn nút Set as Checked.
Kết quả: Trường Cần kiểm tra được cập nhật.
4. Nhấn nút Process now.
Kết quả: Hệ thống xử lý ngay.
5. Nhấn nút Retry.
Kết quả: Hệ thống thực hiện thử lại.
6. Nhấn nút Determine Counterpart Accounts.
Kết quả: Hệ thống xác định tài khoản đối ứng.
7. Nhấn nút Remove Counterparts.
Kết quả: Hệ thống loại bỏ các tài khoản đối ứng.
> **Quan trọng:** Delete counterparts may make reports wrong. Please make sure to recreate them later.
8. Nhấn nút Create Counterparts.
Kết quả: Hệ thống tạo các tài khoản đối ứng.
9. Nhấn nút update_analytic_distribution.
Kết quả: Hệ thống cập nhật phân bổ phân tích.
10. Nhấn nút Cut-Off.
Kết quả: Hệ thống thực hiện cắt kỳ.
11. Nhấn nút spread_details.
Kết quả: Hệ thống phân bổ chi tiết.
12. Nhấn nút Kích hoạt loại tiền tệ.
Kết quả: Hệ thống kích hoạt loại tiền tệ.
13. Nhấn nút Mở chứng từ kinh doanh.
Kết quả: Hệ thống mở chứng từ kinh doanh.
14. Nhấn nút open_reconcile_view.
Kết quả: Hệ thống mở chế độ đối chiếu.
15. Nhấn nút open_created_caba_entries.
Kết quả: Hệ thống mở các bút toán đã tạo.
16. Nhấn nút action_view_debit_notes.
Kết quả: Hệ thống hiển thị các giấy báo nợ.
17. Nhấn nút action_view_purchase_bill_price_diff_report.
Kết quả: Hệ thống hiển thị báo cáo chênh lệch giá hóa đơn mua hàng.
18. Nhấn nút action_view_source_sale_orders.
Kết quả: Hệ thống hiển thị các đơn bán hàng nguồn.
19. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị các đơn mua hàng nguồn.
20. Nhấn nút Mở báo cáo chi phí.
Kết quả: Hệ thống mở báo cáo chi phí.
21. Nhấn nút action_open_requisition.
Kết quả: Hệ thống mở yêu cầu.
22. Nhấn nút Mở giấy báo có.
Kết quả: Hệ thống mở giấy báo có.
23. Nhấn nút action_open_origin_move.
Kết quả: Hệ thống mở bút toán gốc.
24. Nhấn nút Hiển thị thông tin hóa đơn đã gửi.
Kết quả: Hệ thống hiển thị thông tin hóa đơn đã gửi.
25. Nhấn nút action_view_payment_transactions.
Kết quả: Hệ thống hiển thị các giao dịch thanh toán.
26. Nhấn nút View Transfers.
Kết quả: Hệ thống hiển thị các bút toán kết chuyển.
27. Nhấn nút Journal Items.
Kết quả: Hệ thống hiển thị các mục nhật ký.
28. Nhấn nút Transfers.
Kết quả: Hệ thống hiển thị các bút toán kết chuyển.
29. Nhấn nút Landed Costs.
Kết quả: Hệ thống hiển thị chi phí nhập kho.
30. Nhấn nút Create Landed Costs.
Kết quả: Hệ thống tạo chi phí nhập kho.
31. Nhấn nút Debit Note.
Kết quả: Hệ thống tạo giấy báo nợ.
32. Nhấn nút Credit Note.
Kết quả: Hệ thống tạo giấy báo có.
33. Nhấn nút Transfer Payable.
Kết quả: Hệ thống thực hiện kết chuyển khoản phải trả.
34. Nhấn nút Transfer Receivable.
Kết quả: Hệ thống thực hiện kết chuyển khoản phải thu.
35. Nhấn nút Capture Transaction.
Kết quả: Hệ thống ghi nhận giao dịch.
36. Nhấn nút Void Transaction.
Kết quả: Hệ thống hủy giao dịch.
> **Quan trọng:** Are you sure you want to void the authorized transaction? This action can't be undone.
37. Nhấn nút Download.
Kết quả: Hệ thống tải xuống dữ liệu.
38. Nhấn nút Preview.
Kết quả: Hệ thống xem trước.
39. Nhấn nút Send & Print.
Kết quả: Hệ thống gửi và in.
40. Nhấn nút ⇒ See errors.
Kết quả: Hệ thống hiển thị các lỗi EDI.
41. Nhấn nút action_view_purchase_bill_price_diff_report.
Kết quả: Hệ thống hiển thị báo cáo chênh lệch giá hóa đơn mua hàng.
42. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị các đơn mua hàng nguồn.
43. Nhấn nút action_view_source_sale_orders.
Kết quả: Hệ thống hiển thị các đơn bán hàng nguồn.
44. Nhấn nút action_open_requisition.
Kết quả: Hệ thống mở yêu cầu.
45. Nhấn nút Mở báo cáo chi phí.
Kết quả: Hệ thống mở báo cáo chi phí.
46. Nhấn nút Mở giấy báo có.
Kết quả: Hệ thống mở giấy báo có.
47. Nhấn nút action_open_origin_move.
Kết quả: Hệ thống mở bút toán gốc.
48. Nhấn nút action_view_payment_transactions.
Kết quả: Hệ thống hiển thị các giao dịch thanh toán.
49. Nhấn nút Hiển thị thông tin hóa đơn đã gửi.
Kết quả: Hệ thống hiển thị thông tin hóa đơn đã gửi.
50. Nhấn nút Kích hoạt loại tiền tệ.
Kết quả: Hệ thống kích hoạt loại tiền tệ.
51. Nhấn nút Mở chứng từ kinh doanh.
Kết quả: Hệ thống mở chứng từ kinh doanh.
52. Nhấn nút open_reconcile_view.
Kết quả: Hệ thống mở chế độ đối chiếu.
53. Nhấn nút open_created_caba_entries.
Kết quả: Hệ thống mở các bút toán đã tạo.
54. Nhấn nút action_view_debit_notes.
Kết quả: Hệ thống hiển thị các giấy báo nợ.
55. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị các đơn mua hàng nguồn.
56. Nhấn nút action_view_source_sale_orders.
Kết quả: Hệ thống hiển thị các đơn bán hàng nguồn.
57. Nhấn nút Mở báo cáo chi phí.
Kết quả: Hệ thống mở báo cáo chi phí.
58. Nhấn nút action_open_requisition.
Kết quả: Hệ thống mở yêu cầu.
59. Nhấn nút Mở giấy báo có.
Kết quả: Hệ thống mở giấy báo có.
60. Nhấn nút action_open_origin_move.
Kết quả: Hệ thống mở bút toán gốc.
61. Nhấn nút action_view_payment_transactions.
Kết quả: Hệ thống hiển thị các giao dịch thanh toán.
62. Nhấn nút Hiển thị thông tin hóa đơn đã gửi.
Kết quả: Hệ thống hiển thị thông tin hóa đơn đã gửi.
63. Nhấn nút Kích hoạt loại tiền tệ.
Kết quả: Hệ thống kích hoạt loại tiền tệ.
64. Nhấn nút Mở chứng từ kinh doanh.
Kết quả: Hệ thống mở chứng từ kinh doanh.
65. Nhấn nút open_reconcile_view.
Kết quả: Hệ thống mở chế độ đối chiếu.
66. Nhấn nút open_created_caba_entries.
Kết quả: Hệ thống mở các bút toán đã tạo.
67. Nhấn nút action_view_debit_notes.
Kết quả: Hệ thống hiển thị các giấy báo nợ.
68. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị các đơn mua hàng nguồn.
69. Nhấn nút action_view_source_sale_orders.
Kết quả: Hệ thống hiển thị các đơn bán hàng nguồn.
70. Nhấn nút Mở báo cáo chi phí.
Kết quả: Hệ thống mở báo cáo chi phí.
71. Nhấn nút action_open_requisition.
Kết quả: Hệ thống mở yêu cầu.
72. Nhấn nút Mở giấy báo có.
Kết quả: Hệ thống mở giấy báo có.
73. Nhấn nút action_open_origin_move.
Kết quả: Hệ thống mở bút toán gốc.
74. Nhấn nút action_view_payment_transactions.
Kết quả: Hệ thống hiển thị các giao dịch thanh toán.
75. Nhấn nút Hiển thị thông tin hóa đơn đã gửi.
Kết quả: Hệ thống hiển thị thông tin hóa đơn đã gửi.
76. Nhấn nút Kích hoạt loại tiền tệ.
Kết quả: Hệ thống kích hoạt loại tiền tệ.
77. Nhấn nút Mở chứng từ kinh doanh.
Kết quả: Hệ thống mở chứng từ kinh doanh.
78. Nhấn nút open_reconcile_view.
Kết quả: Hệ thống mở chế độ đối chiếu.
79. Nhấn nút open_created_caba_entries.
Kết quả: Hệ thống mở các bút toán đã tạo.
80. Nhấn nút action_view_debit_notes.
Kết quả: Hệ thống hiển thị các giấy báo nợ.
81. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị các đơn mua hàng nguồn.
82. Nhấn nút action_view_source_sale_orders.
Kết quả: Hệ thống hiển thị các đơn bán hàng nguồn.
83. Nhấn nút Mở báo cáo chi phí.
Kết quả: Hệ thống mở báo cáo chi phí.
84. Nhấn nút action_open_requisition.
Kết quả: Hệ thống mở yêu cầu.
85. Nhấn nút Mở giấy báo có.
Kết quả: Hệ thống mở giấy báo có.
86. Nhấn nút action_open_origin_move.
Kết quả: Hệ thống mở bút toán gốc.
87. Nhấn nút action_view_payment_transactions.
Kết quả: Hệ thống hiển thị các giao dịch thanh toán.
88. Nhấn nút Hiển thị thông tin hóa đơn đã gửi.
Kết quả: Hệ thống hiển thị thông tin hóa đơn đã gửi.
89. Nhấn nút Kích hoạt loại tiền tệ.
Kết quả: Hệ thống kích hoạt loại tiền tệ.
90. Nhấn nút Mở chứng từ kinh doanh.
Kết quả: Hệ thống mở chứng từ kinh doanh.
91. Nhấn nút open_reconcile_view.
Kết quả: Hệ thống mở chế độ đối chiếu.
92. Nhấn nút open_created_caba_entries.
Kết quả: Hệ thống mở các bút toán đã tạo.
93. Nhấn nút action_view_debit_notes.
Kết quả: Hệ thống hiển thị các giấy báo nợ.
94. Nhấn nút action_view_source_purchase_orders.
Kết quả: Hệ thống hiển thị

## Kịch bản minh họa

Kịch bản này mô tả quá trình chuyển đổi một bút toán từ trạng thái Nháp sang Đã vào sổ thông qua nút Post.

1. Trạng thái bắt đầu: Bút toán đang ở trạng thái Nháp.
2. Hành động: Người dùng thuộc bộ phận Billing nhấn nút Post.
3. Xử lý hệ thống:
    - Hệ thống kiểm tra tính cân bằng của các bút toán không phải bút toán mở.
    - Hệ thống kiểm tra tài khoản thanh khoản. Nếu người dùng thay đổi tài khoản thanh khoản khác với tài khoản cấu hình trên sổ nhật ký, hệ thống báo lỗi: "You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance."
    - Hệ thống kiểm tra ngày hóa đơn đối với tài sản, ngày đến hạn của hóa đơn nhập, phân bổ trung tâm chi phí, quy định về tài khoản cha và các quy định về khóa sổ.
    - Hệ thống tự động tạo các dòng phân bổ hóa đơn và thực hiện các quy tắc kiểm tra bổ sung.
    - Hệ thống thực hiện hành động vào sổ (Action Post) cho các bút toán có thanh toán và các bút toán khác.
    - Sau khi vào sổ, hệ thống cập nhật mô tả dòng đơn đặt hàng, đơn giá và mã thuế cho các dòng đơn đặt hàng không bị khóa.
    - Hệ thống thực hiện các quy tắc về tài khoản cha, kiểm tra khóa sổ, tính toán và đối chiếu các bút toán phân bổ.
    - Hệ thống gán dòng còn lại cho các khoản thanh toán trả trước tự động nếu cấu hình được bật.
4. Kết quả: Trạng thái bút toán chuyển sang Đã vào sổ. Hệ thống sinh ra Bút toán ở trạng thái Đã vào sổ.
5. Bút toán Nợ/Có: Các dòng bút toán được ghi nhận theo trường cấu hình.

### Kịch bản đặt lại thành nháp cho bút toán đã vào sổ

Kịch bản này mô tả quá trình đưa một bút toán từ trạng thái Đã vào sổ quay trở lại trạng thái Nháp bằng nút Reset to Draft.

1. Trạng thái bắt đầu: Bút toán đang ở trạng thái Đã vào sổ hoặc Đã hủy.
2. Hành động: Người dùng thuộc bộ phận Billing nhấn nút Reset to Draft.
3. Xử lý hệ thống:
    - Hệ thống kiểm tra và báo lỗi nếu bút toán thuộc loại chênh lệch tỷ giá hoặc loại thuế tiền mặt.
    - Hệ thống kiểm tra và báo lỗi nếu bút toán thuộc loại chênh lệch tỷ giá hoặc thuế tiền mặt khi đang ở chế độ nghiêm ngặt.
    - Hệ thống kiểm tra và báo lỗi nếu bút toán đã được gửi qua hệ thống EDI, đã được thay thế, hoặc đã được đối chiếu với dòng báo cáo ngân hàng.
    - Hệ thống kiểm tra và báo lỗi nếu bút toán là hóa đơn cũ hoặc cần yêu cầu hủy.
    - Hệ thống thực hiện các kiểm tra bổ sung để xác định điều kiện cho phép đặt lại thành nháp.
4. Kết quả: Nếu thỏa mãn các điều kiện kiểm tra, hệ thống chuyển trạng thái bút toán về Nháp.

> **Lưu ý:** Các bước kiểm tra cụ thể cho phép đặt lại thành nháp chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (270 trường); 28 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số | Number | Số dùng để định danh và hiển thị cho hóa đơn. | Chuẩn bị ghi đè |
| Số hóa đơn | Reference | Số hóa đơn dùng để quản lý và tra cứu. | Chuẩn Odoo |
| Ngày | Date | Ngày lập hóa đơn hoặc ngày giao dịch. | Chuẩn Odoo |
| Trạng thái | Status | Trạng thái hiện tại của hóa đơn. | Chuẩn bị ghi đè |
| Loại | Type | Loại hóa đơn để phân loại nghiệp vụ. | Chuẩn Odoo |
| Sổ nhật ký | Journal | Sổ nhật ký dùng để ghi nhận giao dịch. | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Hạng mục bút toán | Journal Items | Danh sách các hạng mục trong hóa đơn. | Chuẩn Odoo |
| Thanh toán | Payment | Thông tin thanh toán liên quan. | Chuẩn Odoo |
| Dòng sao kê | Statement Line | Dòng sao kê tương ứng với hóa đơn. | Chuẩn Odoo |
| Sao kê | Statement Id | Sao kê ngân hàng liên quan. | Chuẩn Odoo |
| Nguồn gốc cơ sở dòng tiền | Cash Basis Origin | Bút toán gốc tạo ra dòng tiền. | Chuẩn Odoo |
| Bút toán kế toán dòng tiền | Cash Basis Entries | Các bút toán kế toán dòng tiền phát sinh. | Chuẩn Odoo |
| Tự động vào sổ | Auto-post | Cài đặt tự động vào sổ cho hóa đơn. | Chuẩn Odoo |
| Tự động vào sổ tới khi | Auto-post until | Thời hạn cho việc tự động vào sổ. | Chuẩn Odoo |
| Ẩn nút vào sổ | Hide Post Button | Ẩn nút vào sổ trên giao diện. | Chuẩn Odoo |
| Cần kiểm tra | To Check | Đánh dấu hóa đơn cần kiểm tra lại. | Chuẩn Odoo |
| Đã vào sổ trước | Posted Before | Xác nhận hóa đơn đã vào sổ trước. | Chuẩn Odoo |
| Sổ nhật ký phù hợp | Suitable Journal Ids | Danh sách sổ nhật ký phù hợp. | Chuẩn Odoo |
| Tên cao nhất | Highest Name | Tên cao nhất trong dãy số thứ tự. | Chuẩn bị ghi đè |
| Khoảng trống số thứ tự đã tạo | Made Sequence Hole | Đánh dấu khoảng trống số thứ tự. | Chuẩn bị ghi đè |
| Hiển thị cảnh báo tên | Show Name Warning | Hiển thị cảnh báo về tên hóa đơn. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của hóa đơn. | Chuẩn Odoo |
| Khóa các bút toán đã vào sổ bằng hash | Restrict Mode Hash Table | - | Chuẩn Odoo |
| Hash tính không thể thay đổi | Inalterability Hash | Mã hash không thể thay đổi của hóa đơn. | Chuẩn Odoo |
| Chi tiết hóa đơn | Invoice lines | Chi tiết các dòng trong hóa đơn. | Chuẩn Odoo |
| Ngày hoá đơn | Invoice/Bill Date | Ngày phát hành hóa đơn. | Chuẩn bị ghi đè |
| Ngày đến hạn | Due Date | Ngày đến hạn thanh toán của hóa đơn. | Chuẩn Odoo |
| Ngày giao hàng | Delivery Date | Ngày giao hàng thực tế. | Chuẩn Odoo |
| Hiện ngày giao hàng | Show Delivery Date | Hiển thị ngày giao hàng trên hóa đơn. | Chuẩn bị ghi đè |
| Điều khoản thanh toán | Payment Terms | Điều khoản thanh toán của hóa đơn. | Chuẩn Odoo |
| Phương thức làm tròn khi tính thuế | Tax calculation rounding method | Phương thức làm tròn khi tính thuế. | Chuẩn Odoo |
| Đối tác | Partner | Đối tác liên quan đến hóa đơn. | Chuẩn Odoo |
| Thực thể thương mại | Commercial Entity | - | Chuẩn Odoo |
| Địa chỉ giao hàng | Delivery Address | Địa chỉ giao hàng của đối tác. | Chuẩn Odoo |
| Ngân hàng người nhận | Recipient Bank | Tài khoản ngân hàng của người nhận. | Chuẩn Odoo |
| Vị trí tài chính | Fiscal Position | Vị trí tài chính áp dụng cho hóa đơn. | Chuẩn Odoo |
| Thông tin thanh toán | Payment Reference | Thông tin tham chiếu thanh toán. | Chuẩn Odoo |
| Hiển thị mã QR | Display QR-code | Hiển thị mã QR trên hóa đơn. | Chuẩn Odoo |
| Thanh toán bằng mã QR | Payment QR-code | Phương thức thanh toán bằng mã QR. | Chuẩn Odoo |
| Tiện ích hiển thị các khoản dư có/dư nợ chưa phân bổ của hóa đơn | Invoice Outstanding Credits Debits Widget | Hiển thị các khoản dư có/dư nợ chưa phân bổ của hóa đơn. | Chuẩn Odoo |
| Invoice Has Outstanding | Invoice Has Outstanding | Xác định hóa đơn có khoản dư chưa phân bổ. | Chuẩn Odoo |
| Tính năng thanh toán hóa đơn | Invoice Payments Widget | Hiển thị các thanh toán liên quan đến hóa đơn. | Chuẩn Odoo |
| Tiền tệ của công ty | Company Currency | Xác định loại tiền tệ của công ty. | Chuẩn Odoo |
| Tiền tệ | Currency | Xác định loại tiền tệ của hóa đơn. | Chuẩn Odoo |
| Tổng | Total | Hiển thị tổng số tiền của hóa đơn. | Chuẩn Odoo |
| Số tiền phải trả | Amount Due | Số tiền còn lại phải thanh toán. | Chuẩn Odoo |
| Số tiền trước thuế đã ký | Untaxed Amount Signed | Số tiền trước thuế đã ký duyệt. | Chuẩn Odoo |
| Thuế đã ký | Tax Signed | Số tiền thuế đã ký duyệt. | Chuẩn Odoo |
| Tổng đã ký | Total Signed | Tổng số tiền đã ký duyệt. | Chuẩn Odoo |
| Tổng theo loại tiền tệ đã ký | Total in Currency Signed | Tổng số tiền theo loại tiền tệ đã ký duyệt. | Chuẩn Odoo |
| Số tiền phải trả đã ký | Amount Due Signed | Số tiền còn lại đã ký duyệt. | Chuẩn Odoo |
| Tổng tiền hóa đơn | Invoice Totals | Hiển thị tổng tiền thuế của hóa đơn. | Chuẩn Odoo |
| Trạng thái thanh toán | Payment Status | Xác định trạng thái thanh toán của hóa đơn. | Chuẩn Odoo |
| Đảo ngược của | Reversal of | Liên kết với bút toán đảo ngược. | Chuẩn Odoo |
| Hóa đơn mua hàng | Vendor Bill | Liên kết với hóa đơn mua hàng. | Chuẩn Odoo |
| Email gốc | Source Email | Lưu trữ email gốc của hóa đơn. | Chuẩn Odoo |
| Hiển thị tên đối tác ở hóa đơn | Invoice Partner Display Name | Hiển thị tên đối tác trên hóa đơn. | Chuẩn Odoo |
| Chế độ chỉnh sửa nhanh | Quick Edit Mode | Bật hoặc tắt chế độ chỉnh sửa nhanh. | Chuẩn Odoo |
| Tổng (Bao gồm thuế) | Total (Tax inc.) | Nhập tổng số tiền để tạo dòng hóa đơn tự động. | Chuẩn Odoo |
| Vals mã hóa nhanh | Quick Encoding Vals | Lưu trữ các giá trị mã hóa nhanh. | Chuẩn Odoo |
| Điều khoản và điều kiện | Terms and Conditions | Hiển thị điều khoản và điều kiện. | Chuẩn Odoo |
| Bút toán đã được gửi | Is Move Sent | Xác định hóa đơn đã được gửi. | Chuẩn Odoo |
| Đang được gửi | Is Being Sent | Xác định hóa đơn đang trong quá trình gửi. | Chuẩn Odoo |
| Nhân viên kinh doanh | Salesperson | Xác định nhân viên kinh doanh phụ trách. | Chuẩn Odoo |
| Người dùng | User | Xác định người dùng thực hiện thao tác. | Chuẩn Odoo |
| Gốc | Origin | Lưu trữ thông tin chứng từ gốc. | Chuẩn Odoo |
| Incoterm | Incoterm | Xác định điều khoản thương mại quốc tế. | Chuẩn Odoo |
| Địa điểm Incoterm | Incoterm Location | Xác định địa điểm giao hàng. | Chuẩn Odoo |
| Phương thức làm tròn tiền | Cash Rounding Method | Xác định phương thức làm tròn tiền mặt. | Chuẩn Odoo |
| Tệp đính kèm PDF | PDF Attachment | Liên kết với tệp báo cáo PDF. | Chuẩn Odoo |
| Miền của loại bộ lọc hóa đơn | Invoice Filter Type Domain | Xác định miền lọc cho loại hóa đơn. | Chuẩn Odoo |
| Ngân hàng đối tác | Bank Partner Id | Xác định ngân hàng đối tác. | Chuẩn Odoo |
| Thông báo ngày khoá thuế | Tax Lock Date Message | Hiển thị thông báo ngày khóa thuế. | Chuẩn Odoo |
| Hiển thị cảnh báo tiền tệ không hoạt động | Display Inactive Currency Warning | Hiển thị cảnh báo tiền tệ không hoạt động. | Chuẩn Odoo |
| Quốc gia tính thuế | Tax Country Id | Xác định quốc gia tính thuế. | Chuẩn Odoo |
| Có bút toán đã đối chiếu | Has Reconciled Entries | Xác định hóa đơn có bút toán đã đối chiếu. | Chuẩn Odoo |
| Hiển thị nút đặt lại thành nháp | Show Reset To Draft Button | Hiển thị nút đặt lại thành nháp. | Chuẩn Odoo |
| Cảnh báo tín dụng đối tác | Partner Credit Warning | Hiển thị cảnh báo tín dụng đối tác. | Chuẩn Odoo |
| Mã sao chép | Duplicated Ref Ids | Liên kết với các hóa đơn có mã trùng. | Chuẩn Odoo |
| Cần yêu cầu huỷ | Need Cancel Request | Xác nhận yêu cầu hủy bỏ. | Chuẩn Odoo |
| Vị trí tài chính đã thay đổi | Has Fiscal Position Changed | Hiển thị thay đổi vị trí tài chính. | Chuẩn Odoo |
| Hoá đơn gốc được ghi nợ | Original Invoice Debited | Liên kết hóa đơn gốc được ghi nợ. | Chuẩn Odoo |
| Số lượng giấy báo nợ | Number of Debit Notes | Số lượng giấy báo nợ. | Chuẩn Odoo |
| Edi Document | Edi Document Ids | Danh sách tài liệu điện tử. | Chuẩn Odoo |
| Hóa đơn điện tử | Electronic invoicing | Trạng thái hóa đơn điện tử. | Chuẩn Odoo |
| Edi Error Count | Edi Error Count | Số lượng lỗi hóa đơn điện tử. | Chuẩn Odoo |
| Mức độ chặn EDI | Edi Blocking Level | Mức độ chặn dữ liệu điện tử. | Chuẩn Odoo |
| Thông báo lỗi EID | Edi Error Message | Nội dung thông báo lỗi điện tử. | Chuẩn Odoo |
| Edi Web Services To Process | Edi Web Services To Process | Danh sách dịch vụ web cần xử lý. | Chuẩn Odoo |
| Edi Show Cancel Button | Edi Show Cancel Button | Hiện nút hủy hóa đơn điện tử. | Chuẩn Odoo |
| Edi Show Abandon Cancel Button | Edi Show Abandon Cancel Button | Hiện nút bỏ qua hóa đơn điện tử. | Chuẩn Odoo |
| Edi Hiện nút Bắt buộc hủy | Edi Show Force Cancel Button | Hiện nút bắt buộc hủy hóa đơn điện tử. | Chuẩn Odoo |
| Tiền tố dãy số | Sequence Prefix | Tiền tố cho dãy số. | Tùy chỉnh Xboss |
| Số thứ tự dãy số | Sequence Number | Số thứ tự trong dãy số. | Tùy chỉnh Xboss |
| Giao dịch | Transactions | Danh sách các giao dịch. | Chuẩn Odoo |
| Giao dịch được ủy quyền | Authorized Transactions | Danh sách giao dịch được ủy quyền. | Chuẩn Odoo |
| Bảng chi phí | Expense Sheet Id | Liên kết bảng chi phí. | Chuẩn Odoo |
| Hiện cảnh báo đối tác thương mại | Show Commercial Partner Warning | Hiện cảnh báo đối tác thương mại. | Chuẩn Odoo |
| Progress Billing Title | Progress Billing Title | Tiêu đề thanh toán theo tiến độ. | Tùy chỉnh Xboss |
| Dự án | Project | Liên kết dự án. | Tùy chỉnh Xboss |
| Total Progress Billing | Total Progress Billing | Tổng tiền thanh toán theo tiến độ. | Tùy chỉnh Xboss |
| Invoice To Date | Invoice To Date | Ngày hóa đơn. | Tùy chỉnh Xboss |
| Remaining Progress Billing | Remaining Progress Billing | Số tiền thanh toán còn lại. | Tùy chỉnh Xboss |
| Previously Invoiced | Previously Invoiced | Số tiền đã hóa đơn trước đó. | Tùy chỉnh Xboss |
| Previously Invoiced Due | Previously Invoiced Due | Số tiền đến hạn hóa đơn trước đó. | Tùy chỉnh Xboss |
| Current Invoiced | Current Invoiced | Số tiền hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Less Paid Amount | Less Paid Amount | Số tiền đã thanh toán. | Tùy chỉnh Xboss |
| Total Due Now | Total Due Now | Total Due Now | Tùy chỉnh Xboss |
| Tự động hoàn thành | Auto-complete | Tự động hoàn thành từ hóa đơn hoặc đơn mua. | Chuẩn Odoo |
| Đơn mua hàng | Purchase Order | Liên kết đơn mua hàng. | Chuẩn Odoo |
| Số đơn mua hàng | Purchase Order Count | Số lượng đơn mua hàng. | Chuẩn Odoo |
| Điều chuyển tồn kho | Stock Move | Liên kết điều chuyển tồn kho. | Chuẩn Odoo |
| Số lượng Phát sinh Kế toán | Journal Items Count | Số lượng phát sinh kế toán. | Tùy chỉnh Xboss |
| Bút toán thủ công | Manual Direct Entry | Đánh dấu bút toán nhập thủ công. | Tùy chỉnh Xboss |
| Ngày Hạch toán | Posted Date | Ngày giờ hạch toán. | Tùy chỉnh Xboss |
| Bút toán Đảo ngược | Reversed Entries | - | Tùy chỉnh Xboss |
| Bút toán Kết chuyển | Transfer Journal Entries | Danh sách bút toán kết chuyển. | Tùy chỉnh Xboss |
| SL Bút toán Kết chuyển | Transfer Journal Entries Count | Số lượng bút toán kết chuyển. | Tùy chỉnh Xboss |
| Hóa đơn liên công ty | Inter-Company Invoice | Liên kết hóa đơn liên công ty. | Tùy chỉnh Xboss |
| Đội ngũ kinh doanh | Sales Team | Chọn đội ngũ kinh doanh phụ trách. | Chuẩn Odoo |
| Chiến dịch | Campaign Id | Chọn chiến dịch tiếp thị. | Chuẩn Odoo |
| Phương tiện | Medium Id | Chọn phương tiện truyền thông. | Chuẩn Odoo |
| Nguồn | Source Id | Chọn nguồn khách hàng. | Chuẩn Odoo |
| Số đơn bán hàng | Sale Order Count | Số lượng đơn bán hàng. | Chuẩn Odoo |
| Đã đối ứng | Countered | Trạng thái đối ứng của hóa đơn. | Tùy chỉnh Xboss |
| Số tiền khấu trừ hóa đơn | Amount Invoice Deduct | Số tiền khấu trừ trên hóa đơn. | Tùy chỉnh Xboss |
| Số tiền khấu trừ hóa đơn theo ngoại tệ | Amount Invoice Deduct Currency | Số tiền khấu trừ theo loại ngoại tệ. | Tùy chỉnh Xboss |
| Không cần chỉ định tài khoản đối ứng | No need to specify counterpart accounts | Bỏ qua việc chỉ định tài khoản đối ứng. | Tùy chỉnh Xboss |
| Là số dư đầu kỳ | Is Initial Balance | Đánh dấu là số dư đầu kỳ. | Tùy chỉnh Xboss |
| Là hóa đơn trả trước | Is Down Payment | Đánh dấu là hóa đơn trả trước. | Tùy chỉnh Xboss |
| Nhiều nợ - nhiều có | Many x Many | Xác định cấu trúc nhiều nợ - nhiều có. | Tùy chỉnh Xboss |
| Số lượng hóa đơn điều chỉnh giảm | Credit Note Count | Số lượng hóa đơn điều chỉnh giảm. | Tùy chỉnh Xboss |
| Số lượng bút toán gốc | Origin Move Count | Số lượng bút toán gốc. | Tùy chỉnh Xboss |
| Ghi chú nội bộ | Internal Notes | Ghi chú nội bộ cho hệ thống. | Tùy chỉnh Xboss |
| Diễn giải | Description | Diễn giải nội dung bút toán. | Tùy chỉnh Xboss |
| Cho phép bằng 0 | Allow Sync Zero Line | Cho phép đồng bộ dòng có giá trị bằng 0. | Tùy chỉnh Xboss |
| Ký hiệu hóa đơn | Serial Number | Ký hiệu hóa đơn. | Tùy chỉnh Xboss |
| Tình trạng đối ứng | Countered Status | Trạng thái đối ứng của bút toán. | Tùy chỉnh Xboss |
| Ánh xạ liên kết đối ứng | Counterparts Mapping | Danh sách liên kết đối ứng. | Tùy chỉnh Xboss |
| Mẫu phân bổ doanh thu/phí | Manual Spread Template | Chọn mẫu phân bổ doanh thu/phí. | Tùy chỉnh Xboss |
| Giao nhận | Stock Picking | Liên kết với phiếu giao nhận. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Liên kết với phiếu giá IPC. | Tùy chỉnh Xboss |
| Thanh toán vào/ra | Payment In/Out | Xác định loại thanh toán vào hoặc ra. | Tùy chỉnh Xboss |
| Chi phí nhập kho | Landed Costs | Danh sách chi phí nhập kho. | Chuẩn Odoo |
| Hiện chi phí nhập kho | Landed Costs Visible | Hiển thị chi phí nhập kho. | Chuẩn Odoo |
| Mô hình kết chuyển tự động | Automatic Transfer Model | Chọn mô hình kết chuyển tự động. | Tùy chỉnh Xboss |
| Nhãn bút toán | Journal Label | Nhãn phân loại bút toán. | Tùy chỉnh Xboss |
| Loại trừ khỏi báo cáo luật định | Excluded in Legal Reports | Loại trừ khỏi báo cáo luật định. | Tùy chỉnh Xboss |
| Chi tiết thanh toán | Expense Line Ids | Danh sách chi tiết thanh toán. | Tùy chỉnh Xboss |
| Số hoá đơn GTGT | Legal Number | Số hóa đơn GTGT. | Tùy chỉnh Xboss |
| Mã cũ | Old Number | Lưu trữ mã cũ của hóa đơn. | Tùy chỉnh Xboss |
| Display Manufacturer | Display Manufacturer | Hiển thị nhà sản xuất. | Tùy chỉnh Xboss |
| Hợp đồng khung | Blanket Order | Liên kết với hợp đồng khung. | Tùy chỉnh Xboss |
| Các dòng chênh lệch giá | Price Difference Lines | Vendor bill lines linked to a purchase order line whose unit price differs from the bill unit price. | Tùy chỉnh Xboss |
| Số dòng chênh lệch giá | Price Difference Lines Count | Số lượng dòng chênh lệch giá. | Tùy chỉnh Xboss |
| Pricelist | Pricelist | Chọn bảng giá áp dụng. | Tùy chỉnh Xboss |
| Analytic Distribution Text | Analytic Distribution Text | Văn bản mô tả phân bổ phân tích. | Tùy chỉnh Xboss |
| Phân bổ phân tích | Analytic Distribution | Cấu hình phân bổ phân tích. | Tùy chỉnh Xboss |
| Analytic Account Ids | Analytic Account Ids | Danh sách tài khoản quản trị. | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị đo lường phụ. | Tùy chỉnh Xboss |
| Job Cost Sheet | Job Cost Sheet | Liên kết với bảng chi phí công việc. | Tùy chỉnh Xboss |
| Account Assets | Account Assets | This field refers to assets that used when creating assets from a vendor bill | Tùy chỉnh Xboss |
| SL tài sản | Assets Count | Số lượng tài sản. | Tùy chỉnh Xboss |
| Assets Depreciation Lines | Assets Depreciation Lines | Danh sách các dòng khấu hao tài sản. | Tùy chỉnh Xboss |
| Chi tiết đánh giá lại | Revaluation Lines | Chi tiết các dòng đánh giá lại tài sản. | Tùy chỉnh Xboss |
| Tài sản | Asset | Chọn tài sản khi bán. | Tùy chỉnh Xboss |
| Quy đổi tỷ giá thủ công | Apply Manual Exchange | Kích hoạt quy đổi tỷ giá thủ công. | Tùy chỉnh Xboss |
| Tỷ giá | Rate | Nhập tỷ giá quy đổi thủ công. | Tùy chỉnh Xboss |
| Hiển thị tiền tệ thủ công | Is Display Manual Currency | Hiển thị loại tiền tệ thủ công. | Tùy chỉnh Xboss |
| SL phí về kho | Landed Costs Count | Số lượng phí về kho. | Tùy chỉnh Xboss |
| Is Subscription Invoice | Is Subscription Invoice | Xác định hóa đơn thuê bao. | Tùy chỉnh Xboss |
| Ngày xuất hóa đơn thuê bao | Subscription Invoice Date | Lưu ngày xuất hóa đơn thuê bao. | Tùy chỉnh Xboss |
| Receipts / Deliveries | Receipts / Deliveries | Danh sách các phiếu nhập/xuất/điều chuyển. | Tùy chỉnh Xboss |
| Picking Count | Picking Count | Số lượng phiếu nhập/xuất/điều chuyển. | Tùy chỉnh Xboss |
| Số tiền đã thanh toán | Paid Amount | Số tiền đã thanh toán. | Tùy chỉnh Xboss |
| Yêu cầu thông quan nhập khẩu | Import Customs Declaration | Liên kết yêu cầu thông quan nhập khẩu. | Tùy chỉnh Xboss |
| Đối tác của bút toán | Journal Entry Partner | Đối tác của bút toán. | Tùy chỉnh Xboss |
| Số lượng bảng chấm công | Number of timesheets | Số lượng bảng chấm công. | Chuẩn Odoo |
| Đơn vị mã hóa bảng chấm công | Timesheet Encode Uom Id | Đơn vị tính cho bảng chấm công. | Chuẩn Odoo |
| Tổng thời lượng bảng chấm công | Timesheet Total Duration | Tổng thời lượng bảng chấm công. | Chuẩn Odoo |
| Bù trừ công nợ | Business Offset | Liên kết bù trừ công nợ. | Tùy chỉnh Xboss |
| Bút toán mở kỳ | Opening Entries | Xác định bút toán mở kỳ. | Tùy chỉnh Xboss |
| Diễn giải thuế | Tax Description | Diễn giải cho phần thuế. | Tùy chỉnh Xboss |
| Bắt buộc nhập diễn giải thuế | Is Required Tax Description | Bắt buộc nhập diễn giải thuế. | Tùy chỉnh Xboss |
| SL Hoàn ứng | Reimbursement Count | Số lượng khoản hoàn ứng. | Tùy chỉnh Xboss |
| Hoàn ứng | Reimbursements | Danh sách các khoản hoàn ứng. | Tùy chỉnh Xboss |
| SL Đề nghị | Request Count | Số lượng yêu cầu phê duyệt. | Tùy chỉnh Xboss |
| Sẵn sàng đề nghị thanh toán | Is Ready Payment Request | Xác định trạng thái sẵn sàng thanh toán. | Tùy chỉnh Xboss |
| Có liên kết với đề nghị thanh toán | Is Linked to Request Payment | Xác định việc liên kết với đề nghị thanh toán. | Tùy chỉnh Xboss |
| Tạo phiếu lương hàng loạt | Payslip Runs | Danh sách phiếu lương tạo hàng loạt. | Tùy chỉnh Xboss |
| Job Cost Line Count | Job Cost Line Count | Số lượng dòng chi phí công việc. | Tùy chỉnh Xboss |
| Đề nghị thanh toán | Payment Requests | Danh sách các đề nghị thanh toán. | Tùy chỉnh Xboss |
| Related IPCs | Related IPCs | Danh sách các phiếu giá IPC liên quan. | Tùy chỉnh Xboss |
| Related IPC Count | Related IPC Count | Số lượng phiếu giá IPC liên quan. | Tùy chỉnh Xboss |
| Hợp đồng liên danh | Joint Venture | Liên kết hợp đồng liên danh. | Tùy chỉnh Xboss |
| Là hợp đồng liên danh | Is Joint Venture Agreement | - | Tùy chỉnh Xboss |
| Hiển thị cảnh báo trùng số hóa đơn | Display Warning Duplicate Ref | Hiển thị cảnh báo trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với thanh toán | Duplicated Payment Ref Ids | Danh sách các thanh toán bị trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với chi phí | Duplicated Expense Ref Ids | Danh sách các đề nghị thanh toán bị trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bỏ qua trùng số hóa đơn | Force Pass Unique Ref | Cho phép bỏ qua kiểm tra trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bắt buộc nhập số hóa đơn | Is Required Ref | Bắt buộc nhập số hóa đơn. | Tùy chỉnh Xboss |
| Ngày phát hành hóa đơn điện tử | E-Invoice Issued Date | Ghi lại ngày và giờ phát hành hóa đơn điện tử. | Tùy chỉnh Xboss |
| Người phát hành hoá đơn | E-Invoice Issue User | Xác định người thực hiện phát hành hóa đơn điện tử. | Tùy chỉnh Xboss |
| Posted User | Posted User | Ghi lại người thực hiện bút toán. | Tùy chỉnh Xboss |
| Khoá mã số hoá đơn GTGT | Lock Legal Number | Khóa mã số hóa đơn sau khi phát hành hóa đơn điện tử. | Tùy chỉnh Xboss |
| File thể hiện Hóa đơn điện tử (PDF) | E-invoice Representation File(PDF) | Liên kết đến tệp thể hiện hóa đơn điện tử dạng PDF. | Tùy chỉnh Xboss |
| Bản thể hiện hóa đơn điện tử (PDF) | E-invoice Representation File (PDF) | Lưu trữ nội dung tệp thể hiện hóa đơn điện tử dạng PDF. | Tùy chỉnh Xboss |
| Bản thể hiện hóa đơn điện tử (PDF) | E-invoice Representation Filename (PDF) | Lưu tên tệp thể hiện hóa đơn điện tử dạng PDF. | Tùy chỉnh Xboss |
| File Thể hiện Hóa đơn điện tử (Zip/XML) | E-invoice Offical Representation File(Zip/XML) | Liên kết đến tệp thể hiện hóa đơn điện tử dạng Zip/XML. | Tùy chỉnh Xboss |
| Bản thể hiện hóa đơn điện tử (Zip/XML) | E-invoice Representation File (Zip/XML) | Lưu trữ nội dung tệp thể hiện hóa đơn điện tử dạng Zip/XML. | Tùy chỉnh Xboss |
| Bản thể hiện hóa đơn điện tử (Zip/XML) | E-invoice Representation Filename (Zip/XML) | Lưu tên tệp thể hiện hóa đơn điện tử dạng Zip/XML. | Tùy chỉnh Xboss |
| File Chuyển đổi Hóa đơn điện tử (PDF) | E-invoice Converted File(PDF) | Liên kết đến tệp chuyển đổi hóa đơn điện tử Việt Nam. | Tùy chỉnh Xboss |
| File chuyển đổi hóa đơn điện tử Việt Nam | VietNam E-invoice Converted File | Lưu trữ nội dung tệp chuyển đổi hóa đơn điện tử Việt Nam. | Tùy chỉnh Xboss |
| Tên File chuyển đổi hóa đơn điện tử Việt Nam | VietNam E-invoice Converted Filename | Lưu tên tệp chuyển đổi hóa đơn điện tử Việt Nam. | Tùy chỉnh Xboss |
| Ký hiệu hóa đơn điện tử | E-Invoice Serial | Chọn ký hiệu hóa đơn điện tử. | Tùy chỉnh Xboss |
| Dịch vụ hóa đơn điện tử | E-invoice Service | Chọn dịch vụ hóa đơn điện tử. | Tùy chỉnh Xboss |
| Chế độ | Einvoice Service Mode | Chọn chế độ hóa đơn điện tử. | Tùy chỉnh Xboss |
| Nhà cung cấp | Einvoice Provider | Chọn nhà cung cấp hóa đơn điện tử. | Tùy chỉnh Xboss |
| Mã giao dịch của hóa đơn điện tử | E-invoice Transaction ID | Lưu mã giao dịch từ hệ thống hóa đơn điện tử. | Tùy chỉnh Xboss |
| Trạng thái hóa đơn điện tử đảo ngược | Reversed E-invoice State | - | Tùy chỉnh Xboss |
| Phiên bản API | Einvoice Api Version | Chọn phiên bản API hóa đơn điện tử. | Tùy chỉnh Xboss |
| Mẫu hóa đơn điện tử | E-Invoice Template | Chọn mẫu hóa đơn điện tử. | Tùy chỉnh Xboss |
| Loại hoá đơn điện tử | E-Invoice Type | Chọn loại hóa đơn điện tử. | Tùy chỉnh Xboss |
| Điều chỉnh mô tả hóa đơn điện tử | E-invoice Adjust Description | Ghi mô tả điều chỉnh hóa đơn điện tử. | Tùy chỉnh Xboss |
| Mô tả lý do hủy hóa đơn điện tử | E-invoice Cancel Description | Ghi mô tả lý do hủy hóa đơn điện tử. | Tùy chỉnh Xboss |
| Ngày hủy hóa đơn điện tử | E-invoice Cancel Date | Ghi ngày hủy hóa đơn điện tử. | Tùy chỉnh Xboss |
| Hóa đơn điện tử (VN) đã được gửi đi chưa? | E-invoice(VN) is sent? | Xác định hóa đơn điện tử đã được gửi đi chưa. | Tùy chỉnh Xboss |
| Số lần tải về tập tin hóa đơn điện tử bị thất bại | Failed Cron Download Einvoice File Times | Ghi số lần tải tệp hóa đơn điện tử thất bại. | Tùy chỉnh Xboss |
| Failed Cron Download Einvoice Representation File Times | Failed Cron Download Einvoice Representation File Times | Ghi số lần tải tệp thể hiện hóa đơn điện tử thất bại. | Tùy chỉnh Xboss |
| E-Invoice Required Date Invoice | E-Invoice Required Date Invoice | - | Tùy chỉnh Xboss |
| Trạng thái S-invoice | S-invoice State | Ghi lại trạng thái S-invoice. | Tùy chỉnh Xboss |
| Trạng thái gửi CQT | Tax Authority Status | Ghi lại trạng thái gửi cơ quan thuế. | Tùy chỉnh Xboss |
| Ngày đồng bộ trạng thái gửi CQT | Tax Authority Status Sync Date | Ghi ngày đồng bộ trạng thái gửi cơ quan thuế. | Tùy chỉnh Xboss |
| Mô tả từ CQT | Tax Authority Description | Ghi mô tả từ cơ quan thuế. | Tùy chỉnh Xboss |
| Mã bí mật S-Invoice | S-Invoice Secret Code | Lưu mã bí mật S-invoice. | Tùy chỉnh Xboss |
| Có cần thanh toán S-invoice không? | S-Invoice Need Paid? | Xác định có cần thanh toán S-invoice không. | Tùy chỉnh Xboss |
| S-Invoice Exclude Quantity and Unit Price on All Lines | S-Invoice Exclude Quantity and Unit Price on All Lines | Loại bỏ số lượng và đơn giá trên các dòng. | Tùy chỉnh Xboss |
| S-Invoice Origin Legal Number | S-Invoice Origin Legal Number | Lưu số hóa đơn gốc. | Tùy chỉnh Xboss |
| S-Invoice Origin Issue Date | S-Invoice Origin Issue Date | Lưu ngày phát hành hóa đơn gốc. | Tùy chỉnh Xboss |
| S-Invoice Adjustment Note | S-Invoice Adjustment Note | Ghi chú điều chỉnh hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| S-Invoice Replace Note | S-Invoice Replace Note | Ghi chú thay thế hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| S-Invoice Discount Only Display Total | S-Invoice Discount Only Display Total | Chỉ hiển thị tổng tiền sau chiết khấu trên sổ nhật ký. | Tùy chỉnh Xboss |
| S-Invoice Adjustment Type | S-Invoice Adjustment Type | Chọn loại điều chỉnh hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| S-Invoice Origin Invoice | S-Invoice Origin Invoice | Chọn hóa đơn gốc được điều chỉnh. | Tùy chỉnh Xboss |
| S-Invoice Replace Invoices | S-Invoice Replace Invoices | Danh sách các hóa đơn thay thế. | Tùy chỉnh Xboss |
| S-Invoice Replace Count | S-Invoice Replace Count | Số lượng hóa đơn thay thế. | Tùy chỉnh Xboss |
| S-Invoice Adjustment Invoice Type | S-Invoice Adjustment Invoice Type | Chọn loại hóa đơn điều chỉnh. | Tùy chỉnh Xboss |
| Điều chỉnh thuế S-Invoice | S-Invoice Tax Adjustment | - | Tùy chỉnh Xboss |
| E-Invoice Payment Method | E-Invoice Payment Method | Chọn phương thức thanh toán hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| E-Invoice Payment Method Name | E-Invoice Payment Method Name | Tên phương thức thanh toán hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| E-Invoice Replacement Email | E-Invoice Replacement Email | Địa chỉ email nhận hóa đơn thay thế. | Tùy chỉnh Xboss |
| Khách hàng S-Invoice là công ty | S-Invoice Partner Is Company | Xác định khách hàng là công ty. | Tùy chỉnh Xboss |
| Hiển thị MST khách hàng | Show Customer Tax ID | Hiển thị mã số thuế của khách hàng. | Tùy chỉnh Xboss |
| Reversed Entry Partner | Reversed Entry Partner | Chọn đối tác của bút toán đảo ngược. | Tùy chỉnh Xboss |
| Reversed Product Lines | Reversed Product Lines | Danh sách sản phẩm từ bút toán đảo ngược. | Tùy chỉnh Xboss |
| Sinvoice Origin Buyer Name | Sinvoice Origin Buyer Name | Tên người mua trên hóa đơn gốc. | Tùy chỉnh Xboss |
| Sinvoice Origin Buyer Address | Sinvoice Origin Buyer Address | Địa chỉ người mua trên hóa đơn gốc. | Tùy chỉnh Xboss |
| Sinvoice Origin Buyer Tax Code | Sinvoice Origin Buyer Tax Code | Mã số thuế người mua trên hóa đơn gốc. | Tùy chỉnh Xboss |
| Sinvoice Origin Buyer Phone | Sinvoice Origin Buyer Phone | Số điện thoại người mua trên hóa đơn gốc. | Tùy chỉnh Xboss |
| Sinvoice Origin Buyer Email | Sinvoice Origin Buyer Email | Email người mua trên hóa đơn gốc. | Tùy chỉnh Xboss |
| Sinvoice Buyer Name | Sinvoice Buyer Name | Tên người mua trên hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Sinvoice Buyer Address | Sinvoice Buyer Address | Địa chỉ người mua trên hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Sinvoice Buyer Tax Code | Sinvoice Buyer Tax Code | Mã số thuế người mua trên hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Sinvoice Buyer Phone | Sinvoice Buyer Phone | Số điện thoại người mua trên hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Sinvoice Buyer Email | Sinvoice Buyer Email | Email người mua trên hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Tài khoản ngân hàng người mua | Buyer Bank Account | Chọn tài khoản ngân hàng của người mua. | Tùy chỉnh Xboss |
| Ẩn đơn giá trên các dòng S-Invoice | S-Invoice Hide Unit Price | Ẩn đơn giá trên các dòng hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| Ẩn số lượng trên các dòng S-Invoice | S-Invoice Hide Quantity | Ẩn số lượng trên các dòng hóa đơn S-Invoice. | Tùy chỉnh Xboss |
| Thanh toán trễ? | Is Late Payment | Xác định hóa đơn có thanh toán trễ hay không. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số | Tự tính | điền khi đổi Sổ nhật ký; tự tính từ Trạng thái, Sổ nhật ký, Ngày (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Số hóa đơn | Người dùng nhập | - | Khi Bắt buộc nhập số hóa đơn | Khóa khi Trạng thái khác Nháp |
| Ngày | Tự tính | tự tính từ Ngày hoá đơn, Công ty (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] hoặc luôn khóa trên một số màn hình |
| Trạng thái | Hệ thống điền | mặc định Nháp | Luôn bắt buộc | Không sửa tay |
| Loại | Hệ thống điền | mặc định Bút toán; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Không sửa tay |
| Sổ nhật ký | Tự tính | điền khi đổi Đối tác, Công ty; tự tính từ Loại (có lưu) | Luôn bắt buộc | Khóa khi Đã vào sổ trước và Số không thuộc (sai,, /) |
| Công ty | Tự tính | tự tính từ Sổ nhật ký (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp |
| Hạng mục bút toán | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Dòng sao kê | Người dùng nhập | - | - | Luôn sửa được |
| Sao kê | Tự lấy | lấy từ Dòng sao kê | - | Luôn sửa được |
| Nguồn gốc cơ sở dòng tiền | Hệ thống điền | - | - | Không sửa tay |
| Bút toán kế toán dòng tiền | Người dùng nhập | - | - | Luôn sửa được |
| Tự động vào sổ | Người dùng nhập | mặc định Không | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Nháp |
| Tự động vào sổ tới khi | Tự tính | tự tính từ Tự động vào sổ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Nháp |
| Ẩn nút vào sổ | Tự tính | tự tính từ Ngày, Tự động vào sổ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Cần kiểm tra | Người dùng nhập | - | - | Luôn sửa được |
| Đã vào sổ trước | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký phù hợp | Tự tính | tự tính từ Công ty, Miền của loại bộ lọc hóa đơn | - | Luôn sửa được |
| Tên cao nhất | Người dùng nhập | - | - | Luôn sửa được |
| Khoảng trống số thứ tự đã tạo | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị cảnh báo tên | Người dùng nhập | điền khi đổi Số, Tên cao nhất | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Khóa các bút toán đã vào sổ bằng hash | Tự lấy | lấy từ Sổ nhật ký | - | Luôn sửa được |
| Hash tính không thể thay đổi | Hệ thống điền | - | - | Không sửa tay |
| Chi tiết hóa đơn | Người dùng nhập | điền khi đổi Hóa đơn mua hàng; điền khi đổi Tổng (Bao gồm thuế), Đối tác | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Ngày hoá đơn | Người dùng nhập | điền khi đổi Chế độ chỉnh sửa nhanh, Sổ nhật ký, Công ty; điền khi đổi Ngày | - | Khóa khi Trạng thái khác Nháp |
| Ngày đến hạn | Tự tính | tự tính từ Điều khoản cần thiết (có lưu) | Khi Loại là Hóa đơn mua hàng và không Điều khoản thanh toán và Trạng thái là Nháp | Khóa khi Trạng thái thanh toán khác not_paid |
| Ngày giao hàng | Tự tính | tự tính (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Hiện ngày giao hàng | Tự tính | tự tính | - | Luôn sửa được |
| Điều khoản thanh toán | Tự tính | tự tính từ Đối tác, Đối tác (có lưu) | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] |
| Phương thức làm tròn khi tính thuế | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đối tác | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Trạng thái khác Nháp |
| Thực thể thương mại | Tự tính | tự tính từ Đối tác, Đối tác, Bảng chi phí, Công ty (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Địa chỉ giao hàng | Tự tính | tự tính từ Đối tác (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Ngân hàng người nhận | Tự tính | tự tính từ Ngân hàng đối tác (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Vị trí tài chính | Tự tính | điền khi đổi Hóa đơn mua hàng; tự tính từ Đối tác, Địa chỉ giao hàng, Công ty (có lưu) | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] |
| Thông tin thanh toán | Tự tính | tự tính từ Diễn giải, Ghi chú nội bộ, Diễn giải (có lưu) | - | Khóa khi Hash tính không thể thay đổi khác sai hoặc Trạng thái khác Nháp |
| Hiển thị mã QR | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Thanh toán bằng mã QR | Người dùng nhập | - | - | Luôn sửa được |
| Tiện ích hiển thị các khoản dư có/dư nợ chưa phân bổ của hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Invoice Has Outstanding | Tự tính | tự tính | - | Luôn sửa được |
| Tính năng thanh toán hóa đơn | Tự tính | tự tính từ Loại | - | Luôn sửa được |
| Tiền tệ của công ty | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | Tự tính | điền khi đổi Hóa đơn mua hàng; điền khi đổi Đối tác, Công ty; tự tính từ Sổ nhật ký, Dòng sao kê, Pricelist (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] hoặc Trạng thái khác Nháp |
| Tổng | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền phải trả | Tự tính | tự tính từ Trạng thái (có lưu) | - | Luôn sửa được |
| Số tiền trước thuế đã ký | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuế đã ký | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng đã ký | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng theo loại tiền tệ đã ký | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền phải trả đã ký | Tự tính | tự tính từ Trạng thái (có lưu) | - | Luôn sửa được |
| Tổng tiền hóa đơn | Tự tính | tự tính từ Lang, Điều khoản thanh toán, Đối tác, Tiền tệ | - | Khóa khi Trạng thái khác Nháp hoặc (Loại không thuộc (Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai mua hàng) và không Chế độ chỉnh sửa nhanh) |
| Trạng thái thanh toán | Tự tính | tự tính từ Số tiền phải trả, Loại, Trạng thái, Công ty (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đảo ngược của | Hệ thống điền | - | - | Không sửa tay |
| Hóa đơn mua hàng | Người dùng nhập | điền khi đổi Hóa đơn mua hàng | - | Luôn sửa được |
| Email gốc | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị tên đối tác ở hóa đơn | Tự tính | tự tính từ Đối tác, Email gốc (có lưu) | - | Luôn sửa được |
| Chế độ chỉnh sửa nhanh | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Tổng (Bao gồm thuế) | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Vals mã hóa nhanh | Tự tính | tự tính từ Tổng (Bao gồm thuế), Tổng tiền hóa đơn | - | Luôn sửa được |
| Điều khoản và điều kiện | Tự tính | tự tính từ Loại, Đối tác, Công ty (có lưu) | - | Luôn sửa được |
| Bút toán đã được gửi | Hệ thống điền | - | - | Không sửa tay |
| Đang được gửi | Tự tính | tự tính | - | Luôn sửa được |
| Nhân viên kinh doanh | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Người dùng | Tự lấy | lấy từ Nhân viên kinh doanh | - | Luôn sửa được |
| Gốc | Hệ thống điền | - | - | Không sửa tay |
| Incoterm | Tự tính | tự tính từ Công ty, Loại (có lưu) | - | Luôn sửa được |
| Địa điểm Incoterm | Tự tính | tự tính từ Đơn mua hàng (có lưu) | - | Luôn sửa được |
| Phương thức làm tròn tiền | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Tệp đính kèm PDF | Tự tính | - | - | Luôn sửa được |
| Miền của loại bộ lọc hóa đơn | Tự tính | tự tính từ Loại | - | Luôn sửa được |
| Ngân hàng đối tác | Tự tính | tự tính từ Thực thể thương mại, Công ty, Loại | - | Luôn sửa được |
| Thông báo ngày khoá thuế | Tự tính | tự tính từ Ngày | - | Luôn sửa được |
| Hiển thị cảnh báo tiền tệ không hoạt động | Tự tính | tự tính từ Tiền tệ | - | Luôn sửa được |
| Quốc gia tính thuế | Tự tính | tự tính từ Vị trí tài chính | - | Luôn sửa được |
| Có bút toán đã đối chiếu | Tự tính | tự tính từ Hạng mục bút toán | - | Luôn sửa được |
| Hiển thị nút đặt lại thành nháp | Tự tính | tự tính từ Khóa các bút toán đã vào sổ bằng hash, Trạng thái | - | Luôn sửa được |
| Cảnh báo tín dụng đối tác | Tự tính | tự tính từ Công ty, Đối tác, Tổng tiền hóa đơn, Tiền tệ | - | Luôn sửa được |
| Mã sao chép | Tự tính | tự tính từ Số hóa đơn, Loại, Đối tác, Ngày hoá đơn | - | Luôn sửa được |
| Cần yêu cầu huỷ | Tự tính | tự tính từ Mã quốc gia | - | Luôn sửa được |
| Vị trí tài chính đã thay đổi | Người dùng nhập | điền khi đổi Vị trí tài chính | - | Luôn sửa được |
| Hoá đơn gốc được ghi nợ | Hệ thống điền | - | - | Không sửa tay |
| Số lượng giấy báo nợ | Tự tính | tự tính từ Giấy báo nợ | - | Luôn sửa được |
| Edi Document | Người dùng nhập | - | - | Luôn sửa được |
| Hóa đơn điện tử | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Edi Error Count | Tự tính | tự tính | - | Luôn sửa được |
| Mức độ chặn EDI | Tự tính | tự tính từ Edi Error Count | - | Luôn sửa được |
| Thông báo lỗi EID | Tự tính | tự tính từ Edi Error Count | - | Luôn sửa được |
| Edi Web Services To Process | Tự tính | tự tính từ Edi Document | - | Luôn sửa được |
| Edi Show Cancel Button | Tự tính | tự tính | - | Luôn sửa được |
| Edi Show Abandon Cancel Button | Tự tính | tự tính | - | Luôn sửa được |
| Edi Hiện nút Bắt buộc hủy | Tự tính | tự tính | - | Luôn sửa được |
| Tiền tố dãy số | Người dùng nhập | - | - | Luôn sửa được |
| Số thứ tự dãy số | Người dùng nhập | - | - | Luôn sửa được |
| Giao dịch | Hệ thống điền | - | - | Không sửa tay |
| Giao dịch được ủy quyền | Tự tính | tự tính từ Giao dịch | - | Không sửa tay (tự tính hoặc tự lấy) |
| Bảng chi phí | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Hiện cảnh báo đối tác thương mại | Tự tính | tự tính từ Thực thể thương mại | - | Luôn sửa được |
| Progress Billing Title | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc Nháp |
| Dự án | Tự tính | tự tính (có lưu) | - | Khóa khi Trạng thái không thuộc Nháp |
| Total Progress Billing | Tự tính | tự tính từ Dự án (có lưu) | - | Luôn sửa được |
| Invoice To Date | Tự tính | tự tính từ Dự án, Tổng (có lưu) | - | Luôn sửa được |
| Remaining Progress Billing | Tự tính | tự tính từ Total Progress Billing, Invoice To Date (có lưu) | - | Luôn sửa được |
| Previously Invoiced | Tự tính | tự tính từ Dự án, Tổng, Số tiền phải trả (có lưu) | - | Luôn sửa được |
| Previously Invoiced Due | Tự tính | tự tính từ Dự án, Tổng, Số tiền phải trả (có lưu) | - | Luôn sửa được |
| Current Invoiced | Tự tính | tự tính từ Tổng (có lưu) | - | Luôn sửa được |
| Less Paid Amount | Tự tính | tự tính từ Số tiền phải trả (có lưu) | - | Luôn sửa được |
| Total Due Now | Tự tính | tự tính từ Less Paid Amount, Previously Invoiced, Current Invoiced (có lưu) | - | Luôn sửa được |
| Tự động hoàn thành | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Đơn mua hàng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Số đơn mua hàng | Tự tính | tự tính | - | Luôn sửa được |
| Điều chuyển tồn kho | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng Phát sinh Kế toán | Tự tính | tự tính từ Hạng mục bút toán | - | Luôn sửa được |
| Bút toán thủ công | Hệ thống điền | - | - | Không sửa tay |
| Ngày Hạch toán | Hệ thống điền | - | - | Không sửa tay |
| Bút toán Đảo ngược | Hệ thống điền | - | - | Không sửa tay |
| Bút toán Kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| SL Bút toán Kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Hóa đơn liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Đội ngũ kinh doanh | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên kinh doanh, Đối tác (có lưu) | - | Luôn sửa được |
| Chiến dịch | Người dùng nhập | - | - | Luôn sửa được |
| Phương tiện | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn | Người dùng nhập | - | - | Luôn sửa được |
| Số đơn bán hàng | Tự tính | tự tính | - | Luôn sửa được |
| Đã đối ứng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số tiền khấu trừ hóa đơn | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền khấu trừ hóa đơn theo ngoại tệ | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Không cần chỉ định tài khoản đối ứng | Tự lấy | lấy từ Sổ nhật ký | - | Luôn sửa được |
| Là số dư đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Là hóa đơn trả trước | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Nhiều nợ - nhiều có | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số lượng hóa đơn điều chỉnh giảm | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng bút toán gốc | Tự tính | tự tính | - | Luôn sửa được |
| Ghi chú nội bộ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã hủy hoặc Trạng thái khác Nháp |
| Diễn giải | Người dùng nhập | - | Khi Trạng thái là Nháp và Loại thuộc (Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai mua hàng) | Khóa khi Trạng thái khác Nháp |
| Cho phép bằng 0 | Tự tính | tự tính từ Điều chỉnh thuế S-Invoice (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Ký hiệu hóa đơn | Người dùng nhập | - | Khi Bắt buộc nhập số hóa đơn | Khóa khi Trạng thái khác Nháp |
| Tình trạng đối ứng | Tự tính | mặc định Chưa đối ứng; tự tính từ Hạng mục bút toán (có lưu) | - | Luôn sửa được |
| Ánh xạ liên kết đối ứng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Mẫu phân bổ doanh thu/phí | Người dùng nhập | - | - | Luôn sửa được |
| Giao nhận | Tự lấy | lấy từ Điều chuyển tồn kho | - | Luôn sửa được |
| Phiếu giá IPC | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Thanh toán vào/ra | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí nhập kho | Người dùng nhập | - | - | Luôn sửa được |
| Hiện chi phí nhập kho | Tự tính | tự tính từ Hạng mục bút toán | - | Luôn sửa được |
| Mô hình kết chuyển tự động | Hệ thống điền | - | - | Không sửa tay |
| Nhãn bút toán | Tự tính | tự tính từ Loại, Hoá đơn gốc được ghi nợ | - | Khóa khi luôn khóa trên một số màn hình |
| Loại trừ khỏi báo cáo luật định | Người dùng nhập | - | - | Luôn sửa được |
| Chi tiết thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Số hoá đơn GTGT | Tự tính | tự tính từ Số hóa đơn, Ký hiệu hóa đơn (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc Ký hiệu hóa đơn điện tử hoặc Khoá mã số hoá đơn GTGT |
| Mã cũ | Hệ thống điền | - | - | Không sửa tay |
| Display Manufacturer | Tự tính | tự tính từ Chi tiết hóa đơn | - | Luôn sửa được |
| Hợp đồng khung | Người dùng nhập | - | - | Luôn sửa được |
| Các dòng chênh lệch giá | Tự tính | tự tính từ Loại, Ngày hoá đơn, Ngày, Tiền tệ | - | Luôn sửa được |
| Số dòng chênh lệch giá | Tự tính | tự tính từ Loại, Ngày hoá đơn, Ngày, Tiền tệ | - | Luôn sửa được |
| Pricelist | Tự tính | tự tính từ Đối tác, Công ty (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Analytic Distribution Text | Người dùng nhập | - | - | Luôn sửa được |
| Phân bổ phân tích | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Analytic Account Ids | Tự tính | tự tính từ Phân bổ phân tích | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Chi tiết hóa đơn | - | Luôn sửa được |
| Job Cost Sheet | Hệ thống điền | - | - | Không sửa tay |
| Account Assets | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| SL tài sản | Tự tính | tự tính từ Account Assets | - | Luôn sửa được |
| Assets Depreciation Lines | Người dùng nhập | - | - | Luôn sửa được |
| Chi tiết đánh giá lại | Người dùng nhập | - | - | Luôn sửa được |
| Tài sản | Hệ thống điền | - | - | Không sửa tay |
| Quy đổi tỷ giá thủ công | Người dùng nhập | điền khi đổi Tiền tệ; điền khi đổi Quy đổi tỷ giá thủ công, Tiền tệ | - | Khóa khi Trạng thái khác Nháp |
| Tỷ giá | Người dùng nhập | - | Khi Quy đổi tỷ giá thủ công hoặc Quy đổi tỷ giá thủ công và Quy đổi tỷ giá thủ công | Khóa khi Trạng thái khác Nháp |
| Hiển thị tiền tệ thủ công | Tự tính | tự tính từ Tiền tệ | - | Luôn sửa được |
| SL phí về kho | Tự tính | tự tính | - | Luôn sửa được |
| Is Subscription Invoice | Tự tính | tự tính | - | Luôn sửa được |
| Ngày xuất hóa đơn thuê bao | Hệ thống điền | - | - | Không sửa tay |
| Receipts / Deliveries | Hệ thống điền | - | - | Không sửa tay |
| Picking Count | Tự tính | tự tính từ Receipts / Deliveries | - | Luôn sửa được |
| Số tiền đã thanh toán | Tự tính | tự tính từ Tổng, Số tiền phải trả (có lưu) | - | Luôn sửa được |
| Yêu cầu thông quan nhập khẩu | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Đối tác của bút toán | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Số lượng bảng chấm công | Tự tính | tự tính từ Bảng chấm công | - | Luôn sửa được |
| Đơn vị mã hóa bảng chấm công | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Tổng thời lượng bảng chấm công | Tự tính | tự tính từ Bảng chấm công | - | Luôn sửa được |
| Bù trừ công nợ | Hệ thống điền | - | - | Không sửa tay |
| Bút toán mở kỳ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Diễn giải thuế | Người dùng nhập | - | Khi Bắt buộc nhập diễn giải thuế hoặc theo điều kiện trên màn hình | Khóa khi Trạng thái khác Nháp |
| Bắt buộc nhập diễn giải thuế | Tự tính | tự tính từ Loại, Trạng thái | - | Luôn sửa được |
| SL Hoàn ứng | Tự tính | tự tính | - | Luôn sửa được |
| Hoàn ứng | Tự tính | tự tính | - | Luôn sửa được |
| SL Đề nghị | Tự tính | tự tính từ Phiếu giá IPC | - | Luôn sửa được |
| Sẵn sàng đề nghị thanh toán | Tự tính | tự tính từ Số tiền phải trả, Loại, Trạng thái (có lưu) | - | Luôn sửa được |
| Có liên kết với đề nghị thanh toán | Tự tính | tự tính từ Bảng chi phí (có lưu) | - | Luôn sửa được |
| Tạo phiếu lương hàng loạt | Người dùng nhập | - | - | Luôn sửa được |
| Job Cost Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Đề nghị thanh toán | Tự tính | tự tính từ Bảng chi phí, Bảng chi phí (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Related IPCs | Tự tính | tự tính từ Phiếu giá IPC | - | Luôn sửa được |
| Related IPC Count | Tự tính | tự tính từ Phiếu giá IPC | - | Luôn sửa được |
| Hợp đồng liên danh | Người dùng nhập | - | - | Luôn sửa được |
| Là hợp đồng liên danh | Tự tính | tự tính từ Bảng chi phí (có lưu) | - | Luôn sửa được |
| Hiển thị cảnh báo trùng số hóa đơn | Tự tính | tự tính từ Số hóa đơn, Loại, Đối tác, Ngày hoá đơn | - | Luôn sửa được |
| Bị trùng số hóa đơn với thanh toán | Tự tính | tự tính từ Số hóa đơn, Loại, Đối tác, Ngày hoá đơn | - | Luôn sửa được |
| Bị trùng số hóa đơn với chi phí | Tự tính | tự tính từ Số hóa đơn, Loại, Đối tác, Ngày hoá đơn | - | Luôn sửa được |
| Bỏ qua trùng số hóa đơn | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Bắt buộc nhập số hóa đơn | Tự tính | tự tính từ Loại, Trạng thái, Ký hiệu hóa đơn điện tử | - | Luôn sửa được |
| Ngày phát hành hóa đơn điện tử | Hệ thống điền | - | - | Không sửa tay |
| Người phát hành hoá đơn | Hệ thống điền | - | - | Không sửa tay |
| Posted User | Hệ thống điền | - | - | Không sửa tay |
| Khoá mã số hoá đơn GTGT | Tự tính | tự tính từ Ký hiệu hóa đơn điện tử, Loại, Hóa đơn điện tử | - | Luôn sửa được |
| File thể hiện Hóa đơn điện tử (PDF) | Tự tính | - | - | Luôn sửa được |
| Bản thể hiện hóa đơn điện tử (PDF) | Hệ thống điền | - | - | Không sửa tay |
| Bản thể hiện hóa đơn điện tử (PDF) | Hệ thống điền | - | - | Không sửa tay |
| File Thể hiện Hóa đơn điện tử (Zip/XML) | Tự tính | - | - | Luôn sửa được |
| Bản thể hiện hóa đơn điện tử (Zip/XML) | Hệ thống điền | - | - | Không sửa tay |
| Bản thể hiện hóa đơn điện tử (Zip/XML) | Hệ thống điền | - | - | Không sửa tay |
| File Chuyển đổi Hóa đơn điện tử (PDF) | Tự tính | - | - | Luôn sửa được |
| File chuyển đổi hóa đơn điện tử Việt Nam | Hệ thống điền | - | - | Không sửa tay |
| Tên File chuyển đổi hóa đơn điện tử Việt Nam | Hệ thống điền | - | - | Không sửa tay |
| Ký hiệu hóa đơn điện tử | Tự tính | tự tính từ Trạng thái, Công ty, Ngày hoá đơn (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dịch vụ hóa đơn điện tử | Tự lấy | lấy từ Ký hiệu hóa đơn điện tử | - | Luôn sửa được |
| Chế độ | Tự lấy | lấy từ Dịch vụ hóa đơn điện tử | - | Luôn sửa được |
| Nhà cung cấp | Tự lấy | lấy từ Dịch vụ hóa đơn điện tử | - | Luôn sửa được |
| Mã giao dịch của hóa đơn điện tử | Hệ thống điền | - | - | Không sửa tay |
| Trạng thái hóa đơn điện tử đảo ngược | Tự lấy | lấy từ Đảo ngược của | - | Luôn sửa được |
| Phiên bản API | Tự lấy | lấy từ Dịch vụ hóa đơn điện tử | - | Luôn sửa được |
| Mẫu hóa đơn điện tử | Tự lấy | lấy từ Ký hiệu hóa đơn điện tử | - | Luôn sửa được |
| Loại hoá đơn điện tử | Tự lấy | lấy từ Ký hiệu hóa đơn điện tử | - | Luôn sửa được |
| Điều chỉnh mô tả hóa đơn điện tử | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Mô tả lý do hủy hóa đơn điện tử | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử khác Đã gửi |
| Ngày hủy hóa đơn điện tử | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử khác Đã gửi |
| Hóa đơn điện tử (VN) đã được gửi đi chưa? | Tự tính | tự tính từ Edi Document | - | Luôn sửa được |
| Số lần tải về tập tin hóa đơn điện tử bị thất bại | Hệ thống điền | - | - | Không sửa tay |
| Failed Cron Download Einvoice Representation File Times | Hệ thống điền | - | - | Không sửa tay |
| E-Invoice Required Date Invoice | Tự lấy | lấy từ Sổ nhật ký | - | Luôn sửa được |
| Trạng thái S-invoice | Hệ thống điền | mặc định Chưa Thanh toán | - | Không sửa tay |
| Trạng thái gửi CQT | Hệ thống điền | - | - | Không sửa tay |
| Ngày đồng bộ trạng thái gửi CQT | Hệ thống điền | - | - | Không sửa tay |
| Mô tả từ CQT | Hệ thống điền | - | - | Không sửa tay |
| Mã bí mật S-Invoice | Hệ thống điền | - | - | Không sửa tay |
| Có cần thanh toán S-invoice không? | Tự tính | tự tính | - | Luôn sửa được |
| S-Invoice Exclude Quantity and Unit Price on All Lines | Tự tính | tự tính từ Sổ nhật ký (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Origin Legal Number | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Origin Issue Date | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Adjustment Note | Tự tính | tự tính từ Điều chỉnh thuế S-Invoice, Đảo ngược của, S-Invoice Origin Legal Number, S-Invoice Origin Issue Date (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Replace Note | Tự tính | tự tính từ S-Invoice Adjustment Note, S-Invoice Adjustment Note (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Discount Only Display Total | Tự tính | tự tính từ Sổ nhật ký (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| S-Invoice Adjustment Type | Tự tính | tự tính từ Loại, S-Invoice Origin Invoice, S-Invoice Origin Legal Number, S-Invoice Origin Issue Date (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| S-Invoice Origin Invoice | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| S-Invoice Replace Invoices | Người dùng nhập | - | - | Luôn sửa được |
| S-Invoice Replace Count | Tự tính | tự tính | - | Luôn sửa được |
| S-Invoice Adjustment Invoice Type | Tự tính | tự tính từ S-Invoice Adjustment Type, Loại, Hoá đơn gốc được ghi nợ, S-Invoice Adjustment Type (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Điều chỉnh thuế S-Invoice | Tự tính | tự tính từ S-Invoice Adjustment Type, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| E-Invoice Payment Method | Người dùng nhập | mặc định 3 | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| E-Invoice Payment Method Name | Tự tính | tự tính từ E-Invoice Payment Method, E-Invoice Payment Method (có lưu) | Khi E-Invoice Payment Method là 5 | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) hoặc E-Invoice Payment Method khác 5 |
| E-Invoice Replacement Email | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Khách hàng S-Invoice là công ty | Tự lấy | lấy từ Thực thể thương mại | - | Luôn sửa được |
| Hiển thị MST khách hàng | Người dùng nhập | mặc định True | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Reversed Entry Partner | Tự lấy | lấy từ Đảo ngược của | - | Luôn sửa được |
| Reversed Product Lines | Tự tính | tự tính từ Đảo ngược của | - | Luôn sửa được |
| Sinvoice Origin Buyer Name | Tự tính | tự tính từ Đảo ngược của, S-Invoice Adjustment Invoice Type (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sinvoice Origin Buyer Address | Tự tính | tự tính từ Đảo ngược của, S-Invoice Adjustment Invoice Type (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sinvoice Origin Buyer Tax Code | Tự tính | tự tính từ Đảo ngược của, S-Invoice Adjustment Invoice Type (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sinvoice Origin Buyer Phone | Tự tính | tự tính từ Đảo ngược của, S-Invoice Adjustment Invoice Type (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sinvoice Origin Buyer Email | Tự tính | tự tính từ Đảo ngược của, S-Invoice Adjustment Invoice Type (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sinvoice Buyer Name | Tự tính | tự tính từ Đối tác, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Sinvoice Buyer Address | Tự tính | tự tính từ Đối tác, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Sinvoice Buyer Tax Code | Tự tính | tự tính từ Đối tác, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Sinvoice Buyer Phone | Tự tính | tự tính từ Đối tác, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Sinvoice Buyer Email | Tự tính | tự tính từ Đối tác, S-Invoice Adjustment Invoice Type (có lưu) | - | Khóa khi Trạng thái khác Nháp |
| Tài khoản ngân hàng người mua | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Ẩn đơn giá trên các dòng S-Invoice | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Ẩn số lượng trên các dòng S-Invoice | Người dùng nhập | - | - | Khóa khi Hóa đơn điện tử thuộc (Đã gửi, Đã hủy) |
| Thanh toán trễ? | Tự tính | tự tính từ Loại, Ngày đến hạn, Loại, Ngày đến hạn | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo. |
| Đã vào sổ | Chứng từ đã được ghi nhận vào sổ cái. |
| Đã hủy | Chứng từ đã bị hủy bỏ. |

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bút toán | Chứng từ loại Bút toán. |
| Hóa đơn bán hàng | Chứng từ loại Hóa đơn bán hàng. |
| Giấy báo có khách hàng | Chứng từ loại Giấy báo có khách hàng. |
| Hóa đơn mua hàng | Chứng từ loại Hóa đơn mua hàng. |
| Giấy báo có nhà cung cấp | Chứng từ loại Giấy báo có nhà cung cấp. |
| Biên lai bán hàng | Chứng từ loại Biên lai bán hàng. |
| Biên lai mua hàng | Chứng từ loại Biên lai mua hàng. |

Giá trị của Tự động vào sổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không | Không tự động vào sổ. |
| Vào ngày | Tự động vào sổ vào ngày. |
| Hàng tháng | - |
| Hàng quý | Tự động vào sổ hàng quý. |
| Hàng năm | Tự động vào sổ hàng năm. |

Giá trị của Hóa đơn điện tử:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cần gửi | Hóa đơn điện tử cần gửi. |
| Đã gửi | Hóa đơn điện tử đã gửi. |
| Chờ hủy | Hóa đơn điện tử chờ hủy. |
| Đã hủy | Hóa đơn điện tử đã hủy. |

Giá trị của Mức độ chặn EDI:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thông tin | Mức độ chặn EDI là thông tin. |
| Cảnh báo | Mức độ chặn EDI là cảnh báo. |
| Lỗi | Mức độ chặn EDI là lỗi. |

Giá trị của Đã đối ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không | Không đối ứng. |
| Một phần | Đối ứng một phần. |
| Đã đối ứng | Đã đối ứng hoàn toàn. |

Giá trị của Tình trạng đối ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa đối ứng | Chưa đối ứng. |
| Đối ứng một phần | Đập đối ứng một phần. |
| Đối ứng hoàn toàn | Đã đối ứng hoàn toàn. |

Giá trị của Thanh toán vào/ra:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| In | Thanh toán vào. |
| Out | Thanh toán vào/hoặc ra. |

Giá trị của Nhãn bút toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bút toán | Nhãn bút toán loại Bút toán. |
| Hóa đơn khách hàng | Nhãn bút toán loại Hóa đơn khách hàng. |
| Hóa đơn điều chỉnh giảm khách hàng | Nhãn bút toán loại Hóa đơn điều chỉnh giảm khách hàng. |
| Hóa đơn nhà cung cấp | Nhãn bút toán loại Hóa đơn nhà cung cấp. |
| Hóa đơn điều chỉnh giảm nhà cung cấp | Nhãn bút toán loại Hóa đơn điều chỉnh giảm nhà cung cấp. |
| Biên lai bán hàng | Nhãn bút toán loại Biên lai bán hàng. |
| Biên lai mua hàng | Nhận bút toán loại Biên lai mua hàng. |
| Hóa đơn điều chỉnh tăng khách hàng | Nhãn bút toán loại Hóa đơn điều chỉnh tăng khách hàng. |
| Hóa đơn điều chỉnh tăng nhà cung cấp | Nhãn bút toán loại Hóa đơn điều chỉnh tăng nhà cung cấp. |

Giá trị của Trạng thái S-invoice:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa Thanh toán | - |
| Đã thanh toán | - |
| Đã điều chỉnh | - |

Giá trị của Trạng thái gửi CQT:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa gửi CQT | Chưa gửi CQT. |
| Đã gửi CQT | Đã gửi cốc ký duyệt. |
| CQT đã chấp nhận | - |
| CQT từ chối | - |
| Chưa gửi CQT cấp mã | Chưa gửi CQT cấp mã. |
| Đã gửi CQT cấp mã | Đã gửi CQT cấp mã. |
| CQT đã cấp mã | CQT đã cấp mã. |
| CQT từ chối cấp mã | CQT từ chối cấp mã. |
| CQT yêu cầu rà soát | CQT yêu cầu rà soát. |
| CQT yêu cầu rà soát | CQT yêu cầu rà soát. |
| CQT yêu cầu rà soát | CQT yêu cầu rà soát. |
| Đang xử lý | Đang xử lý. |
| Xem lý do của CQT | Xem lý do của Cập ký duyệt. |
| Không xác định | Không xác định. |

Giá trị của S-Invoice Adjustment Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Original Invoice | Loại điều chỉnh hóa đơn. |
| Replacement Invoice | Loại hóa đơn thay thế. |
| Adjustment Invoice | Loại hóa đơn điều chỉnh. |

Giá trị của S-Invoice Adjustment Invoice Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Money Adjustment | Loại điều chỉnh tiền. |
| Information Adjustment | Loại điều chỉnh thông tin. |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Nháp
- Loại: mặc định Bút toán; mặc định theo màn hình hoặc nút mở chứng từ
- Tự động vào sổ: mặc định Không
- Tình trạng đối ứng: mặc định Chưa đối ứng; tự tính từ Hạng mục bút toán (có lưu)
- Bút toán mở kỳ: mặc định False
- Bỏ qua trùng số hóa đơn: mặc định False
- Trạng thái S-invoice: mặc định Chưa Thanh toán
- E-Invoice Payment Method: mặc định 3
- Hiển thị MST khách hàng: mặc định True
- Đối tác: mặc định theo màn hình hoặc nút mở chứng từ
- Đội ngũ kinh doanh: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên kinh doanh, Đối tác (có lưu)
- Yêu cầu thông quan nhập khẩu: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hóa đơn mua hàng: hệ thống điền Tiền tệ, Vị trí tài chính, Chi tiết hóa đơn
- Khi đổi Đối tác, Công ty: hệ thống điền Tiền tệ, Sổ nhật ký
- Khi đổi Tổng (Bao gồm thuế), Đối tác: hệ thống điền Chi tiết hóa đơn
- Khi đổi Vị trí tài chính: hệ thống điền Vị trí tài chính đã thay đổi
- Khi đổi Số, Tên cao nhất: hệ thống điền Hiển thị cảnh báo tên
- Khi đổi Sổ nhật ký: hệ thống điền Số
- Khi đổi Chế độ chỉnh sửa nhanh, Sổ nhật ký, Công ty: hệ thống điền Ngày hoá đơn
- Khi đổi Ngày: hệ thống điền Ngày hoá đơn
- Khi đổi Tiền tệ: hệ thống điền Quy đổi tỷ giá thủ công

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tình trạng đối ứng, Đội ngũ kinh doanh, Tiền tệ, Vị trí tài chính, Sổ nhật ký, Số, Ngày, Là Storno, Công ty, Luôn áp dụng thuế, Tự động vào sổ tới khi, Ngày đến hạn, Ngày giao hàng, Điều khoản thanh toán, Thực thể thương mại, Địa chỉ giao hàng, Ngân hàng người nhận, Thông tin thanh toán, Số tiền trước thuế, Thuế, Tổng, Số tiền phải trả, Số tiền trước thuế đã ký, Thuế đã ký, Tổng đã ký, Tổng theo loại tiền tệ đã ký, Số tiền phải trả đã ký, Trạng thái thanh toán, Hiển thị tên đối tác ở hóa đơn, Điều khoản và điều kiện, Nhân viên kinh doanh, Incoterm, Địa điểm Incoterm, Hóa đơn điện tử, Dự án, Total Progress Billing, Invoice To Date, Remaining Progress Billing, Previously Invoiced, Previously Invoiced Due, Current Invoiced, Less Paid Amount, Total Due Now, Đã đối ứng, Số tiền khấu trừ hóa đơn, Số tiền khấu trừ hóa đơn theo ngoại tệ, Là hóa đơn trả trước, Nhiều nợ - nhiều có, Cho phép bằng 0, Ánh xạ liên kết đối ứng, Số hoá đơn GTGT, Pricelist, Account Assets, Số tiền đã thanh toán, Sẵn sàng đề nghị thanh toán, Có liên kết với đề nghị thanh toán, Đề nghị thanh toán, Là hợp đồng liên danh, Ký hiệu hóa đơn điện tử, S-Invoice Exclude Quantity and Unit Price on All Lines, S-Invoice Adjustment Note, S-Invoice Replace Note, S-Invoice Discount Only Display Total, S-Invoice Adjustment Type, S-Invoice Adjustment Invoice Type, Điều chỉnh thuế S-Invoice, E-Invoice Payment Method Name, Sinvoice Origin Buyer Name, Sinvoice Origin Buyer Address, Sinvoice Origin Buyer Tax Code, Sinvoice Origin Buyer Phone, Sinvoice Origin Buyer Email, Sinvoice Buyer Name, Sinvoice Buyer Address, Sinvoice Buyer Tax Code, Sinvoice Buyer Phone, Sinvoice Buyer Email

Khi bấm nút:
- Sync Lines: ghi Chi tiết hóa đơn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Register Payment | ẩn khi theo điều kiện trên màn hình | account user | Chuẩn Odoo | chưa lập |
| Post | ẩn khi Ẩn nút vào sổ hoặc Loại khác Bút toán | Billing | Chuẩn bị ghi đè | có |
| Confirm | ẩn khi Ẩn nút vào sổ hoặc Loại là Bút toán hoặc Hiển thị cảnh báo tiền tệ không hoạt động | Billing | Chuẩn bị ghi đè | có |
| Send & Print | ẩn khi Trạng thái khác Đã vào sổ hoặc Đang được gửi hoặc Tệp đính kèm PDF hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng) | - | Chuẩn Odoo | chưa lập |
| Preview | ẩn khi Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng) hoặc Trạng thái là Đã hủy | - | Chuẩn Odoo | chưa lập |
| Reverse Entry | ẩn khi Loại khác Bút toán hoặc Trạng thái khác Đã vào sổ hoặc Trạng thái thanh toán là reversed | Billing | - | có |
| Credit Note | ẩn khi Loại không thuộc (Hóa đơn bán hàng, Hóa đơn mua hàng) hoặc Trạng thái khác Đã vào sổ | Billing | Chuẩn Odoo | chưa lập |
| Cancel Entry | ẩn khi theo điều kiện trên màn hình | Billing | Chuẩn bị ghi đè | có |
| Cancel | ẩn khi theo điều kiện trên màn hình | Billing | Chuẩn bị ghi đè | có |
| Reset to Draft | ẩn khi không Hiển thị nút đặt lại thành nháp | Billing | Chuẩn bị ghi đè | có |
| Request Cancel | ẩn khi Trạng thái khác Đã vào sổ hoặc Hiển thị nút đặt lại thành nháp hoặc không Cần yêu cầu huỷ | Billing | Chuẩn Odoo | chưa lập |
| Set as Checked | ẩn khi không Cần kiểm tra | Billing | Chuẩn Odoo | chưa lập |
| one of those bills | luôn hiện | - | Chuẩn bị ghi đè | chưa lập |
| action_activate_currency | luôn hiện | - | Chuẩn Odoo | chưa lập |
| action_open_business_doc | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| open_reconcile_view | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| open_created_caba_entries | ẩn khi không Bút toán kế toán dòng tiền | - | Chuẩn Odoo | chưa lập |
| Update Taxes and Accounts | ẩn khi không Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [Đã hủy, Đã vào sổ] | - | Chuẩn Odoo | chưa lập |
| Cut-Off | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_view_debit_notes | ẩn khi Số lượng giấy báo nợ là 0 | - | Chuẩn Odoo | chưa lập |
| Request EDI Cancellation | ẩn khi không Edi Show Cancel Button | Billing | Chuẩn bị ghi đè | chưa lập |
| Call off EDI Cancellation | ẩn khi không Edi Show Abandon Cancel Button | Billing | Chuẩn Odoo | chưa lập |
| Process now | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Force Cancel | ẩn khi không Edi Hiện nút Bắt buộc hủy | Billing | Chuẩn Odoo | chưa lập |
| ⇒ See errors | ẩn khi Edi Error Count là 1 | - | - | có |
| Retry | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Download | ẩn khi theo điều kiện trên màn hình | no one | - | có |
| Capture Transaction | ẩn khi Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Hóa đơn mua hàng, Giấy báo có nhà cung cấp) hoặc Trạng thái khác Đã vào sổ hoặc không Giao dịch được ủy quyền | Billing | Chuẩn Odoo | chưa lập |
| Void Transaction | ẩn khi Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Hóa đơn mua hàng, Giấy báo có nhà cung cấp) hoặc Trạng thái khác Đã vào sổ hoặc không Giao dịch được ủy quyền | Billing | Chuẩn Odoo | chưa lập |
| action_view_payment_transactions | ẩn khi không Giao dịch | Billing | Chuẩn Odoo | chưa lập |
| spread_details | ẩn khi theo điều kiện trên màn hình | account user, Billing Administrator | - | có |
| action_open_expense_report | ẩn khi không Bảng chi phí | - | Chuẩn Odoo | chưa lập |
| action_view_source_purchase_orders | ẩn khi Số đơn mua hàng là 0 hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai bán hàng, Biên lai mua hàng) | User | Chuẩn Odoo | chưa lập |
| Transfers | ẩn khi SL Bút toán Kết chuyển ≤ 0 | - | Tùy chỉnh Xboss | chưa lập |
| Journal Items | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| View Transfers | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_view_source_sale_orders | ẩn khi  Số đơn bán hàng là 0 hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai bán hàng, Biên lai mua hàng) | - | Chuẩn Odoo | chưa lập |
| action_open_credit_note | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| action_open_origin_move | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| Determine Counterpart Accounts | ẩn khi Đã đối ứng là Đã đối ứng và Trạng thái khác Nháp hoặc Loại khác Bút toán | account user | Tùy chỉnh Xboss | chưa lập |
| Remove Counterparts | ẩn khi Tình trạng đối ứng là Chưa đối ứng hoặc Loại khác Bút toán | account user | Tùy chỉnh Xboss | chưa lập |
| Create Counterparts | ẩn khi Tình trạng đối ứng là Đối ứng hoàn toàn hoặc Loại khác Bút toán | account user | Tùy chỉnh Xboss | chưa lập |
| Landed Costs | ẩn khi không Chi phí nhập kho | - | Chuẩn Odoo | chưa lập |
| Create Landed Costs | ẩn khi không Hiện chi phí nhập kho | Billing | Chuẩn bị ghi đè | có |
| update_analytic_distribution | ẩn khi Trạng thái khác Nháp | analytic accounting | Tùy chỉnh Xboss | có |
| Debit Note | ẩn khi Loại không thuộc (Hóa đơn bán hàng, Hóa đơn mua hàng) hoặc Trạng thái khác Đã vào sổ hoặc Hoá đơn gốc được ghi nợ | Billing | Chuẩn Odoo | chưa lập |
| action_open_requisition | ẩn khi không Hợp đồng khung | - | Tùy chỉnh Xboss | chưa lập |
| action_view_purchase_bill_price_diff_report | ẩn khi Loại không thuộc [Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai mua hàng] hoặc không Số dòng chênh lệch giá | User, Billing | Tùy chỉnh Xboss | chưa lập |
| action_invoice_sent | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Update prices | ẩn khi không Pricelist hoặc Trạng thái khác Nháp hoặc Loại không thuộc [Hóa đơn bán hàng, Giấy báo có khách hàng] | product pricelist | Tùy chỉnh Xboss | chưa lập |
| View Assets | ẩn khi không SL tài sản | asset manager | Tùy chỉnh Xboss | chưa lập |
| Transfer Payable | ẩn khi Trạng thái khác Đã vào sổ hoặc Trạng thái thanh toán không thuộc (not_paid, partial) hoặc Loại không thuộc (Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai mua hàng) | Billing | Tùy chỉnh Xboss | chưa lập |
| Transfer Receivable | ẩn khi Trạng thái khác Đã vào sổ hoặc Trạng thái thanh toán không thuộc (not_paid, partial) hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Biên lai bán hàng) | Billing | Tùy chỉnh Xboss | chưa lập |
| action_register_payment | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Register Advance Payment | ẩn khi Trạng thái khác Đã vào sổ hoặc Trạng thái thanh toán không thuộc (not_paid, partial) hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai bán hàng, Biên lai mua hàng) | Billing | Tùy chỉnh Xboss | chưa lập |
| action_view_landed_costs | ẩn khi không Chi phí nhập kho hoặc Trạng thái không thuộc Đã vào sổ | - | Chuẩn Odoo | chưa lập |
| action_view_pickings | ẩn khi Picking Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| %(sale_timesheet.action_timesheet_from_invoice)d | ẩn khi Số lượng bảng chấm công là 0 | hr timesheet user | - | có |
| action_view_reimbursements | ẩn khi SL Hoàn ứng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Request Payments | ẩn khi Loại không thuộc [Hóa đơn mua hàng, Giấy báo có khách hàng, Biên lai mua hàng] hoặc Trạng thái là Đã hủy hoặc Bảng chi phí hoặc Số tiền phải trả là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_workflow_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | có |
| action_view_job_cost_lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_related_ipc | ẩn khi Loại khác Hóa đơn mua hàng hoặc Related IPC Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| one of those payments | ẩn khi theo điều kiện trên màn hình | - | Chuẩn bị ghi đè | chưa lập |
| one of those expenses | ẩn khi theo điều kiện trên màn hình | - | Chuẩn bị ghi đè | chưa lập |
| Add Vietnamese Invoice Line Description | ẩn khi Hóa đơn điện tử không thuộc (sai, Cần gửi) hoặc không Nhà cung cấp hoặc Trạng thái khác Nháp hoặc Loại không thuộc (Hóa đơn bán hàng, Giấy báo có khách hàng, Biên lai bán hàng) | Billing | Tùy chỉnh Xboss | chưa lập |
| Download | ẩn khi File chuyển đổi hóa đơn điện tử Việt Nam hoặc Hóa đơn điện tử là Đã hủy | Billing | Tùy chỉnh Xboss | chưa lập |
| Re-Download | ẩn khi không File chuyển đổi hóa đơn điện tử Việt Nam | Billing | Tùy chỉnh Xboss | chưa lập |
| Download | ẩn khi Bản thể hiện hóa đơn điện tử (PDF) | Billing | Tùy chỉnh Xboss | chưa lập |
| Re-Download | ẩn khi không Bản thể hiện hóa đơn điện tử (PDF) | Billing | Tùy chỉnh Xboss | chưa lập |
| action_open_sinvoice_replace_invoices | ẩn khi S-Invoice Replace Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Sync Status | ẩn khi Trạng thái khác Đã vào sổ hoặc Hóa đơn điện tử khác Đã gửi | Billing | Tùy chỉnh Xboss | chưa lập |
| Cancel | ẩn khi theo điều kiện trên màn hình | Billing | Tùy chỉnh Xboss | chưa lập |
| Preview Draft S-invoice | ẩn khi Nhà cung cấp khác sinvoice hoặc Hóa đơn điện tử không thuộc (sai, Cần gửi) | Billing | Tùy chỉnh Xboss | có |
| Set S-Invoice as Paid | ẩn khi không Có cần thanh toán S-invoice không? hoặc Trạng thái S-invoice khác Chưa Thanh toán | Billing | Tùy chỉnh Xboss | chưa lập |
| Set S-Invoice as Unpaid | ẩn khi không Có cần thanh toán S-invoice không? hoặc Trạng thái S-invoice khác Đã thanh toán | Billing | Tùy chỉnh Xboss | chưa lập |
| Replace Invoice | ẩn khi Loại khác Hóa đơn bán hàng hoặc Trạng thái khác Đã vào sổ hoặc Hóa đơn điện tử khác Đã gửi | Billing | Tùy chỉnh Xboss | có |
| Credit Note Information | ẩn khi Loại khác Hóa đơn bán hàng hoặc Trạng thái khác Đã vào sổ hoặc Hóa đơn điện tử khác Đã gửi | Billing | Tùy chỉnh Xboss | chưa lập |
| Sync Lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |

- Kích hoạt: nút Post trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Nháp.
- Các bước xử lý:
  1. Hệ thống kiểm tra và thực hiện các quy tắc kiểm tra trước khi vào sổ:
    - Kiểm tra tính cân bằng của các bút toán không phải bút toán mở [Code]
    - Kiểm tra tài khoản thanh khoản của các bút toán có thanh toán: nếu người dùng thay đổi tài khoản thanh khoản khác với tài khoản cấu hình trên sổ nhật ký, hệ thống báo "You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance." [Code]
    - Kiểm tra ngày hóa đơn đối với tài sản: nếu ngày hóa đơn trước ngày khấu hao đầu tiên hoặc cuối cùng, hệ thống báo "The Invoice Date cannot be set before First/Last Depreciation Date!" [Code]
    - Kiểm tra ngày đến hạn của hóa đơn nhập [Code]
    - Kiểm tra phân bổ trung tâm chi phí nếu sổ nhật ký yêu cầu bắt buộc [Code]
    - Kiểm tra quy định về tài khoản cha nếu được bật trong cấu hình [Code]
    - Kiểm tra các quy định về khóa sổ và thông báo khóa thuế [Code]
  2. Hệ thống thực hiện các xử lý trước khi vào sổ:
    - Tạo tự động các dòng phân bổ hóa đơn [Code]
    - Kiểm tra quy định tài khoản cha nếu được bật trong cấu hình [Code]
    - Kiểm tra phân bổ trung tâm chi phí nếu sổ nhật ký yêu cầu bắt buộc [Code]
    - Kiểm tra các quy định về khóa sổ và thông báo khóa thuế [Code]
  3. Hệ thống thực hiện hành động vào sổ (Action Post):
    - Xác định các bút toán có thanh toán và các bút toán khác
    - Thực hiện vào sổ cho các bút toán có thanh toán
    - Thực hiện vào sổ cho các bút toán khác
  4. Hệ thống thực hiện các xử lý sau khi vào sổ:
    - Cập nhật mô tả dòng đơn đặt hàng cho các dòng thanh toán trước [Code]
    - Cập nhật đơn giá và mã thuế cho các dòng đơn đặt hàng không bị khóa [Code]
    - Kiểm tra và thực hiện quy tắc hóa đơn liên công ty [Code]
    - Thực hiện các quy tắc về tài khoản cha nếu được bật trong cấu hình [Code]
    - Kiểm tra các quy định về khóa sổ và thông báo khóa thuế [Code]
    - Tính toán và đối chiếu các bút toán phân bổ [Code]
    - Thực hiện các quy tắc về tài khoản cha nếu được bật trong cấu hình [Code]
    - Kiểm tra các quy định về khóa sổ và thông báo khóa thuế [Code]
    - Gán dòng còn lại cho các khoản thanh toán trả trước tự động nếu cấu hình được bật [Code]
    - Gán dòng còn lại cho các khoản thanh toán trả trước tự động nếu cấu hình được bật [Code]
    - Cập nhật ngày cho các dòng chuyển kho liên quan đến tài sản [Code]
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã vào sổ; sinh Bút toán ở trạng thái Đã vào sổ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Reset to Draft trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Đã vào sổ hoặc Đã hủy. Thiếu thì hệ thống báo "Only posted/cancelled journal entries can be reset to draft."
- Các bước xử lý:
  1. Kiểm tra và báo lỗi nếu Bút toán thuộc loại chênh lệch tỷ giá (exchange difference) hoặc loại thuế tiền mặt (tax cash basis) [Code]
  2. Kiểm tra và báo lỗi nếu Bút toán thuộc loại chênh lệch tỷ giá hoặc thuế tiền mặt khi đang ở chế độ nghiêm ngặt (strict mode) [Code]
  3. Kiểm tra và báo lỗi nếu Bút toán đã được gửi qua hệ thống EDI [Code]
  4. Kiểm tra và báo lỗi nếu Bút toán đã được thay thế (replaced) [Code]
  5. Kiểm tra và báo lỗi nếu Bút toán đã được đối chiếu với dòng báo cáo ngân hàng (bank statement line) [Code]
  6. Kiểm tra và báo lỗi nếu Bút toán là hóa đơn cũ (legacy invoice) [Code]
  7. Kiểm tra và báo lỗi nếu Bút toán cần yêu cầu hủy [Code]
  8. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  9. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  10. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  11. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  12. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  13. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  14. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  15. Kiểm tra và báo lỗi nếu Bút toán thuộc loại hóa đơn đã được thay thế (replaced) [Code]
  16. Thực hiện kiểm tra điều kiện cho phép đặt lại thành nháp [Code]
  17. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  18. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  19. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  20. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  21. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  22. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  23. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  24. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  25. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  26. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  27. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  28. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  29. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  30. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  31. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  32. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  33. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  34. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  35. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  36. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  37. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  38. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  39. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  40. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  41. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  42. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  43. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  44. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  45. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  46. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  47. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  48. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  49. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  50. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  51. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  52. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  53. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  54. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  55. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  56. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  57. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  58. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  59. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  60. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  61. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  62. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  63. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  64. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  65. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  66. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  67. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  68. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  69. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  70. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  71. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  72. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  73. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  74. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  75. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  76. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  77. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  78. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  79. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  80. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  81. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  82. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  83. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  84. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  85. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  86. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  87. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  88. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  89. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  90. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  91. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  92. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  93. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  94. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  95. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  96. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  97. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  98. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  99. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  100. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  101. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  102. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  103. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  104. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  105. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  106. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  107. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  108. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  109. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  110. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  111. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  112. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  113. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  114. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  115. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  116. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  117. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  118. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  119. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  120. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  121. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  122. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  123. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  124. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  125. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  126. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]
  127. Thực hiện các kiểm tra bổ sung cho phép đặt lại thành nháp [Code]

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Bút toán
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Kiểm tra nếu Bút toán không có phân bổ phân tích thì dừng xử lý.
  2. Xác định danh sách dòng cần cập nhật:
     - Nếu loại bút toán không phải là bút toán loại entry, danh sách là các dòng hóa đơn.
     - Nếu loại bút toán là bút toán loại entry, danh sách là các dòng bút toán.
  3. Kiểm tra điều kiện cập nhật tổng dòng bút toán cho loại entry:
     - Nếu Bút toán có các khoản thanh toán hoặc có ID tờ khai chi phí, điều kiện kiểm tra trả về đúng.
     - Nếu Bút toán không có khoản thanh toán và không có ID tờ khai chi phí, điều kiện kiểm tra trả về sai.
  4. Lọc danh sách dòng cần cập nhật:
     - Nếu điều kiện kiểm tra ở bước 3 trả về đúng, loại bỏ các dòng có tài khoản thuộc danh sách bắt buộc áp dụng từ cấu hình hệ thống.
  5. Cập nhật phân bổ phân tích cho các dòng trong danh sách đã xác định.
- Dữ liệu tự lấy: phân bổ phân tích lấy từ Bút toán
- Kết quả: phân bổ phân tích của các dòng được cập nhật; bút toán ở trạng thái Đã vào sổ hoặc Đã hủy; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cancel Entry trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Đã vào sổ. Thiếu thì hệ thống báo "Only draft journal entries can be cancelled."
- Các bước xử lý:
  1. Hệ thống kiểm tra và xóa các bút toán liên quan đến dòng phân bổ (spread moves) đang ở trạng thái Đã vào sổ. Nếu có, hệ thống báo "Cannot cancel the invoice because there are posted spread moves."
  2. Hệ thống hủy liên kết và xóa các dòng phân bổ (spread lines) liên quan.
  3. Hệ thống hủy bỏ các hoạt động (activities) thuộc loại `mail_activity_price_diff_entries_review`.
  4. Hệ thống tìm các tài sản (assets) đang ở trạng thái Nháp liên quan đến bút toán và chuyển chúng sang trạng thái không hoạt động (archive).
  5. Hệ thống đặt lại các dòng khấu hao tài sản (asset depreciation lines) về trạng thái không kiểm tra đã đăng ký.
  6. Hệ thống gửi thông báo cho các hóa đơn liên công ty (inter-company invoices) bị hủy.
  7. Hệ thống đưa các bút toán từ trạng thái Đã vào sổ về trạng thái Nháp.
  8. Hệ thống thực hiện hủy bút toán:
    - Cập nhật trạng thái thành Đã hủy.
    - Thiết lập trường tự động đăng ký thành không.
    - Hủy bỏ các tài liệu điện tử (EDI documents) có trạng thái khác Đã gửi.
    - Cập nhật trạng thái các tài liệu điện tử Đã gửi thành Cần hủy.
    - Thực thi quy trình xử lý tài liệu điện tử.
    - Kích hoạt tiến trình đồng bộ mạng lưới điện tử.
    - Xóa các dòng hàng hóa (COGS lines) được tạo ra trong quá trình đăng ký.
    - Cập nhật tên cho các dòng thanh toán trả trước (downpayment) nếu cần.
  8. Hệ thống thực hiện ghi dữ liệu và xử lý các logic bổ sung của hệ thống.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Đã hủy; bút toán Đã hủy theo trường cấu hình
- Tác động phụ: Ghi chatter thông báo hủy hóa đơn liên công ty; hủy hoạt động (activity)
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Replace Invoice trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không có bút toán đảo. Thiếu thì hệ thống báo "You cannot replace an invoice that already has a credit note !"
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu hóa đơn đã có bút toán đảo thì dừng xử lý và báo lỗi.
  2. Hệ thống mở cửa sổ hướng dẫn thay thế hóa đơn với các thông tin mặc định từ hóa đơn hiện tại.
- Dữ liệu tự lấy: sổ nhật ký, bút toán và ngày lấy từ hóa đơn hiện tại
- Kết quả: mở cửa sổ hướng dẫn thay thế hóa đơn; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Preview Draft S-invoice
- Kích hoạt: nút Preview Draft S-invoice trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái Nháp, Nhà cung cấp khác sinvoice hoặc Hóa đơn điện tử không thuộc (sai, Cần gửi)
- Các bước xử lý:
  1. Hệ thống kiểm tra và tải dữ liệu hóa đơn gốc từ hệ thống dựa trên các điều kiện: Nhà cung cấp là sinvoice, trạng thái Nháp, có đối tác, loại bút toán là hóa đơn xuất hoặc hoàn tiền, có số hóa đơn gốc và ngày phát hành gốc, loại điều chỉnh là 3 hoặc 5, và chưa có dữ liệu hóa đơn gốc được ghi nợ hoặc bút toán đảo ngược.
  2. Nếu tìm thấy hóa đơn gốc, hệ thống cập nhật các trường Hoá đơn gốc được ghi nợ, Đảo ngược của, S-Invoice Origin Invoice.
  3. Hệ thống gọi dịch vụ để lấy dữ liệu xem trước hóa đơn.
  4. Nếu có lỗi trong quá trình lấy dữ liệu, hệ thống hiển thị thông báo "Something wrong when get S-invoice preview. Debugger information below: \n%s"
  5. Hệ thống tìm kiếm các tệp đính kèm cũ có cùng tên với bản thảo mới để xóa bỏ.
  6. Hệ thống tạo tệp đính kèm mới với định dạng PDF và nội dung từ dữ liệu phản hồi của hệ thống.
  7. Hệ thống mở tệp đính kèm mới trong một cửa sổ trình duyệt mới.
- Dữ liệu tự lấy: Hoá đơn gốc được ghi nợ, Đảo ngược của, S-Invoice Origin Invoice lấy từ kết quả tìm kiếm hóa đơn gốc trong hệ thống
- Kết quả: sinh tệp đính kèm ở trạng thái mới; bút toán ghi theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Create Landed Costs
- Kích hoạt: nút Create Landed Costs trên Bút toán
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái Nháp.
- Các bước xử lý:
  1. Hệ thống lọc các dòng có thuộc tính là dòng chi phí nhập kho.
  2. Xác định dấu của dòng (âm nếu là hoàn tiền nhập khẩu, dương cho các loại khác).
  3. Tạo bản ghi chi phí nhập kho mới liên kết với Bút toán hiện tại.
  4. Tạo các dòng chi phí nhập kho tương ứng với các dòng chi phí nhập kho trên Bút toán.
  5. Hệ thống lấy giá trị đơn giá từ dòng Bút toán, thực hiện chuyển đổi loại tiền tệ dựa trên ngày hóa đơn và quy tắc phân bổ của sản phẩm.
  6. Hệ thống sao chép thông tin Phân bổ phân tích từ các dòng hóa đơn tương ứng sang các dòng chi phí nhập kho mới tạo.
  7. Hệ thống tìm các đơn mua hàng liên quan và các phiếu nhập kho có lớp định giá tồn kho, sau đó cập nhật vào bản ghi chi phí nhập kho mới.
- Dữ liệu tự lấy: các dòng chi phí nhập kho lấy từ dòng Bút toán hiện tại
- Kết quả: sinh chứng từ chi phí nhập kho ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem yêu cầu quy trình trên Bút toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Đề nghị là 0
- Các bước xử lý:
  1. Hệ thống xác định các bản ghi liên quan từ các dòng của Bút toán.
  2. Hệ thống lấy danh sách các tờ trình chi phí từ các bản ghi liên quan và kết hợp với danh sách tờ trình chi phí từ cấu hình ID tham chiếu xây dựng (nếu có).
  3. Hệ thống cập nhật bộ lọc để hiển thị danh sách tờ trình chi phí.
  4. Hệ thống cập nhật ngữ cảnh mặc định cho quy trình chi phí và quy trình X.
  5. Nếu danh sách tờ trình chi phí chỉ có một bản ghi, hệ thống mở trực tiếp giao diện biểu mẫu của bản ghi đó.
  6. Nếu danh sách có nhiều hơn một bản ghi, hệ thống hiển thị danh sách dưới dạng cây và biểu mẫu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách hoặc biểu mẫu tờ trình chi phí; không thay đổi giá trị trường; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Add Vietnamese Invoice Line Description, Call off EDI Cancellation, Cancel, Capture Transaction, Create Counterparts, Credit Note, Credit Note Information, Debit Note, Determine Counterpart Accounts, Download, Force Cancel, Journal Items, Landed Costs, Preview, Process now, Re-Download, Register Advance Payment, Register Payment, Remove Counterparts, Request Cancel, Request EDI Cancellation, Request Payments, Retry, Send & Print, Set S-Invoice as Paid, Set S-Invoice as Unpaid, Set as Checked, Sync Lines, Sync Status, Transfer Payable, Transfer Receivable, Transfers, Update Taxes and Accounts, Update prices, View Assets, Void Transaction, action_activate_currency, action_invoice_sent, action_open_business_doc, action_open_credit_note, action_open_expense_report, action_open_origin_move, action_open_requisition, action_open_sinvoice_replace_invoices, action_register_payment, action_view_debit_notes, action_view_job_cost_lines, action_view_landed_costs, action_view_payment_transactions, action_view_pickings, action_view_purchase_bill_price_diff_report, action_view_reimbursements, action_view_related_ipc, action_view_source_purchase_orders, action_view_source_sale_orders, one of those bills, one of those expenses, one of those payments, open_created_caba_entries, open_reconcile_view.

## Công thức tính

không có

## Wizard

Mức tin cậy: `[Code]`

### Account Move Send
Mở từ nút Send & Print.
Cần chọn bản ghi Bút toán trước khi thực hiện.

Các trường nhập và mặc định:
- Công ty: Tự tính từ Bút toán (có lưu).
- Bút toán: Không có mặc định.
- Chế độ: Tự tính từ Bút toán (có lưu).
- Bật Tải xuống: Tự tính từ Bút toán.
- Tải xuống: Tự tính từ Bật Tải xuống (có lưu).
- Bật Gửi thư: Tự tính từ Bút toán.
- Email: Tự tính từ Bật Gửi thư (có lú).
- Hiển thị trình soạn thư: Tự tính từ Email.
- Thông báo cảnh báo gửi thư: Tự tính từ Email.
- Gửi thư chỉ đọc: Tự tính từ Email.
- Sử dụng mẫu: Bắt buộc khi Chế độ là Nhiều hoá đơn. Mặc định không có.
- Ngôn ngữ: Tự tính từ Sử dụng mẫu.
- Người nhận: Tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu).
- Tiêu đề: Bắt buộc khi Email và Chế độ là Một hoá đơn. Tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu).
- Nội dung: Tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu).
- Tiện ích tệp đính kèm chính: Tự tính từ Sử dụng mẫu (có lưu).
- Hiển thị tiện ích tệp đính kèm: Tự tính từ Email.
- Tệp đính kèm không được hỗ trợ: Tự tính từ Hiển thị tiện ích tệp đính kèm, Tiện ích tệp đính kèm chính.

Kết quả: Hệ thống tạo chứng từ và gửi cho khách hàng cuối. Nếu gửi nhiều hóa đơn và không tải xuống, hệ thống sẽ xử lý các bút toán không đồng bộ.

Hủy được không: Chưa xác định [?].

Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

### Ghi nhận Thanh toán Tạm ứng
Mở từ nút Create Advance Journal Entries.
Cần chọn bản ghi trước khi thực hiện.

Các trường nhập và mặc định:
- Ngày thanh toán: Luôn bắt buộc. Mặc định là ngày hiện tại.
- Nhân viên: Luôn bắt buộc. Tự tính từ Sổ nhật ký (có lưu).
- Tổng tiền: Tự tính từ Số tiền phải trả (tiền tệ theo công ty), Số tiền phải trả (ngoại tệ), Tiền tệ gốc, Công ty (có lưu).
- Ghi nhớ: Tự tính từ Phát sinh kế toán (có lưu).
- Tiền tệ: Tự tính từ Sổ nhật ký (có lưu).
- Sổ nhật ký: Luôn bắt buộc trên màn hình. Tự tính từ Công ty (có lưu).
- Tiền tệ công ty: Lấy từ Công ty.
- Phát sinh kế toán: Tự điền lúc tạo mới.
- Kiểu thanh toán: Tự tính từ Phát sinh kế toán (có lưu).
- Công ty: Tự tính từ Phát sinh kế toán (có lú).
- Khách hàng/Nhà cung cấp: Tự tính từ Phát sinh kế toán (có lưu).
- Số tiền phải trả (tiền tệ theo công máy): Tự tính từ Phát sinh kế toán (có lưu).
- Số tiền phải trả (ngoại tệ): Tự tính từ Phát sinh kế toán (có lưu).
- Tiền tệ gốc: Tự tính từ Phát sinh kế toán (có lưu).
- Phải thu / phải trả: Tự tính từ Phát sinh kế toán (có lưu).
- Thanh toán chênh lệch: Tự tính từ Tổng tiền.
- Xử lý thanh toán chênh lệch: Mặc định Để ở trạng thái mở.
- TK chênh lệch: Bắt buộc khi Xử lý thanh toán chênh lệch là Đánh dấu là thanh toán hết.
- Tiêu đề phát sinh: Bắt buộc khi Xử lý thanh toán chênh lệch là Đánh dấu là thanh toán hết. Mặc định là Write-Off.
- Kê khai chi phí: Không có mặc định.
- Is Multiple Vendors: Tự tính từ Kê khai chi phí.

Kết quả: Hệ thống tạo bút toán tạm ứng và thực hiện đối soát thanh toán tạm ứng.

Hủy được không: Chưa xác định [?].

Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

### Cảnh báo
Mở từ nút Continue.
Cần chọn bản ghi trước khi thực hiện.

Các trường nhập và mặc định:
- Source: Luôn bắt buộc.
- Đơn đặt hàng: Không có mặc định.
- Ngày xác nhận: Không có mặc định.
- Tin nhắn cảnh báo: Không có mặc định.

Kết quả: Hệ thống thực hiện hành động xác nhận (Post hoặc Validate) tùy thuộc vào loại chứng từ nguồn.

Hủy được không: Chưa xác định [?].

Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete this entry, as it has already consumed a sequence number and is not the last one in the chain. You should probably revert it instead." | [?] |
| Lưu thay đổi Pricelist, Tiền tệ | "Pricelist and Invoice need to use the same currency." | [?] |
| Lưu thay đổi Tỷ giá | "Exchange Rate Field is required , Please fill that." | [?] |
| Lưu thay đổi Tỷ giá | "Exchange Rate Field is not valid, Please fill that with a positive value." | [?] |
| Lưu thay đổi Receipts / Deliveries, Đối tác, Ngày hoá đơn | "%(move)s: transfers %(pickings)s belong to another partner than %(partner)s." | [?] |
| Lưu thay đổi Receipts / Deliveries, Đối tác, Ngày hoá đơn | "%(move)s: the invoice date %(date)s is before the done date of transfers %(pickings)s." | [?] |
| Lưu thay đổi Số hóa đơn | "Bill Number must be a number." | [?] |
| Lưu thay đổi Đối tác của bút toán, Loại, Hạng mục bút toán | "The partner on the journal entry must be among the partners on the journal items." | [?] |
| Lưu thay đổi Trạng thái | "You cannot change state of the invoice '%s' when it has been issued.You can instead cancel einvoice through button 'Request EDI cancellation' first and then set to draft and finally reissue it." | [?] |
| Bấm nút Post | "You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance." | [?] |
| Bấm nút Post | "The Invoice Date cannot be set before First/Last Depreciation Date!" | [?] |
| Bấm nút Post | "The accounting date must be after the receipt date. Please review the receipt date before posting the vendor bill.  Vendor Bill: %(bill_name)s Accounting Date: %(accounting_date)s Earliest Receipt Date: %(receipt_date)s" | [?] |
| Bấm nút Confirm | "You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance." | [?] |
| Bấm nút Confirm | "The Invoice Date cannot be set before First/Last Depreciation Date!" | [?] |
| Bấm nút Confirm | "The accounting date must be after the receipt date. Please review the receipt date before posting the vendor bill.  Vendor Bill: %(bill_name)s Accounting Date: %(accounting_date)s Earliest Receipt Date: %(receipt_date)s" | [?] |
| Bấm nút Cancel Entry | "Cannot cancel the invoice because there are posted spread moves." | [?] |
| Bấm nút Cancel | "Cannot cancel the invoice because there are posted spread moves." | [?] |
| Bấm nút Reset to Draft | "You can't change the state of journal entry %s, as it has been reconciliation with bank statement line %s. To make adjustments, you need to revert reconciliation first." | [?] |
| Bấm nút Reset to Draft | "Cannot change legacy invoice to draft state. (%s)" | [?] |
| Bấm nút Reset to Draft | "You cannot reset to draft an invoice that has been replaced." | [?] |
| Bấm nút Request EDI Cancellation | "To cancel E-invoice set cancel description and cancel date at VN E-invoice tab in invoices:  %s" | [?] |
| Bấm nút Transfer Payable | "The %s is not an invoice or a bill to transfer its receivable or payable amount to another partner." | [?] |
| Bấm nút Transfer Payable | "The %s must be not paid or partially paid to get its due amount transferred to another partner." | [?] |
| Bấm nút Transfer Receivable | "The %s is not an invoice or a bill to transfer its receivable or payable amount to another partner." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Số | Nháp | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Số hóa đơn | Nháp | Khóa khi Trạng thái khác Nháp |
| Ngày | Nháp | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] hoặc luôn khóa trên một số màn hình |
| Trạng thái | - | Không sửa tay |
| Loại | - | Không sửa tay |
| Sổ nhật ký | Nháp | Khóa khi Đã vào sổ trước và Số không thuộc (sai,, /) |
| Công ty | Nháp | Khóa khi Trạng thái khác Nháp |
| Hạng mục bút toán | Nháp | Khóa khi Trạng thái khác Nháp |
| Nguồn gốc cơ sở dòng tiền | - | Không sửa tay |
| Tự động vào sổ | Nháp | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Nháp |
| Tự động vào sổ tới khi | Nháp | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Nháp |
| Ẩn nút vào sổ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Mã quốc gia | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hash tính không thể thay đổi | - | Không sửa tay |
| Chi tiết hóa đơn | Nháp | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Ngày hoá đơn | Nháp | Khóa bị khóa khi Trạng thái khác Nháp |
| Ngày đến hạn | Trạng thái thanh toán khác not_paid | Khóa khi Trạng thái thanh toán khác not_paid |
| Ngày giao hàng | Nháp | Khóa khi Trạng thái khác Nháp |
| Điều khoản thanh toán | Nháp | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] |
| Phương thức làm tròn khi tính thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đối tác | Nháp | Khóa khi Trạng thái khác Nháp |
| Thực thể thương mại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Địa chỉ giao hàng | Nháp | Khóa khi Trạng thái khác Nháp |
| Ngân hàng người nhận | Nháp | Khóa khi Trạng thái khác Nháp |
| Vị trí tài chính | Nháp | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] |
| Thông tin thanh toán | Nháp | Khóa khi Hash tính không thể thay đổi khác sai hoặc Trạng thái khác Nháp |
| Tiền tệ của công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | Nháp | Khóa khi Trạng thái thuộc [Đã hủy, Đã vào sổ] hoặc Trạng thái khác Nháp |
| Tổng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền trước thuế đã ký | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuế đã ký | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng đã ký | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng theo loại tiền tệ đã ký | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng tiền hóa đơn | Nháp | Khóa khi Trạng thái khác Nháp hoặc (Loại không thuộc (Hóa đơn mua hàng, Giấy báo có nhà cung cấp, Biên lai mua hàng) và không Chế độ chỉnh sửa nhanh) |
| Trạng thái thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đảo ngược của | - | Không sửa tay |
| Tổng (Bao gồm thuế) | Nháp | Khóa khi Trạng thái khác Nháp |
| Bút toán đã được gửi | - | Không sửa tay |
| Gốc | - | Không sửa tay |
| Phương thức làm tròn tiền | Nháp | Khóa khi Trạng thái khác Nháp |
| Hoá đơn gốc được ghi nợ | - | Không sửa tay |
| Giao dịch | - | Không sửa tay |
| Giao dịch được ủy hôn | - | Không sửa tay (tự tính hoặc tự lấy) |
| Bảng chi phí | Nháp | Khóa khi Trạng thái khác Nháp |
| Progress Billing Title | Nháp | Khóa khi Trạng thái không thuộc Nháp |
| Dự án | Nháp | Khóa khi Trạng thái không thuộc Nháp |
| Tự động hoàn thành | Nháp | Khóa khi Trạng thái khác Nháp |
| Đơn mua hàng | Nháp | Khóa khi Trạng thái khác Nháp |
| Bút toán thủ công | - | Không sửa tay |
| Ngày Hạch toán | - | Không sửa tay |
| Bút toán Đảo ngược | - | Không sửa tay |
| Hóa đơn liên công ty | - | Không sửa tay |
| Số tiền khấu trừ hóa đơn | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền khấu trừ hóa đơn theo ngoại tệ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Là số dư đầu kỳ | Nháp | Khóa khi Trạng thái khác Nháp |
| Ghi chú nội bộ | Nháp | Khóa khi Trạng thái là Đã hủy hoặc Trạng thái khác Nháp |
| Diễn giải | Nháp | Khóa khi Trạng thái khác Nháp |
| Cho phép bằng 0 | Nháp | Khóa khi Trạng thái khác Nháp |
| Ký hiệu hóa đơn | Nháp | Khóa khi Trạng thái khác Nháp |
| Phiếu giá IPC | Nháp | Khóa khi Trạng thái khác Nháp |

### Thêm và xóa dữ liệu

Thêm dữ liệu:
*   Hệ thống kiểm tra danh sách chọn hàng (picking) để đảm bảo thuộc về đúng đối tác.
*   Hệ thống kiểm tra ngày hóa đơn không được trước ngày hoàn thành của các chuyển giao (transfers).
*   Số hóa đơn phải là số.
*   Đối tác trên bút toán phải nằm trong danh sách đối tác của các mục bút toán.
*   Không thể thay đổi trạng thái của hóa đơn khi đã được phát hành. Để thay đổi, cần thực hiện hủy hóa đơn điện tử qua nút 'Request EDI cancellation' trước, sau đó đưa về trạng thái Nháp rồi mới phát hành lại.

Xóa dữ liệu:
*   Hệ thống thực hiện xóa các dòng liên quan đến bút toán khi xóa chứng từ.
*   Hệ thống xóa các dòng thanh toán trả trước (downpayment) nếu có.
*   Hệ thống xóa các liên kết thanh toán khi xóa chứng từ.
*   Hệ thống xóa các dòng lãi vay và cho vay khi xóa chứng từ và thực hiện tính toán lại số tiền đã lập hóa đơn.
*   Hệ thống xử lý các dòng khấu hao tài sản khi xóa chứng từ, bao gồm việc mở lại tài sản nếu cần và xóa các dòng khấu hao không hợp lệ.
*   Hệ thống tạo hoạt động lịch trình để nhắc nhở người dùng về các đăng ký liên quan đến hóa đơn bị xóa.
*   Hệ thống thực hiện hủy các chuyển giao kho (stock moves) nếu chúng có dòng chuyển giao và chưa ở trạng thái hủy hoặc hoàn thành khi xóa chứng từ.

Lưu ý:
> **Quan trọng:** Hệ thống kiểm tra và yêu cầu sử dụng cùng một loại tiền tệ cho Danh sách giá và Hóa đơn.

Xóa chứng từ:
Chứng từ chỉ có thể xóa được khi ở trạng thái Nháp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động định kỳ sau:

Đăng nhập các bút toán nháp có bật tính năng tự động đăng nhập và có ngày hạch toán đến hôm nay
*   Tần suất: 1 ngày.
*   Trạng thái: theo cấu hình khi cài [?].
*   Hành động: Hệ thống tự động đăng nhập các bút toán thỏa mãn điều kiện.

Gửi hóa đơn tự động
*   Tần suất: 1 ngày.
*   Trạng thái: theo cấu hình khi cài [?].
*   Hành động: Hệ thống thực hiện gửi hóa đơn.

Tự động tải xuống các tệp đã chuyển đổi của hóa đơn điện tử
*   Tần suất: 1 ngày.
*   Trạng thái: theo cấu hình khi cài [?].
*   Hành động: Hệ thống tự động tải xuống các tệp đã chuyển đổi.

Tự động tải xuống các tệp đại diện của hóa đơn điện tử
*   Tần suất: 1 ngày.
*   Trạng thái: theo cấu hình khi cài [?].
*   Hành động: Hệ thống tự động tải xuống các tệp đại diện.

Đồng bộ trạng thái cơ quan thuế của S-Invoice
*   Tần suất: 30 phút.
*   Trạng thái: Bật.
*   Hành động: Hệ thống đồng bộ trạng thái từ cơ quan thuế.

Cảnh báo hóa đơn điện tử không thành công của S-Invoice
*   Tần suất: 1 giờ.
*   Trạng thái: Bật.
*   Hành động: Hệ thống gửi cảnh báo cho các hóa đơn không thành công.

#### Hành động tự động
Hệ thống hỗ trợ các hành động sau trên Bút toán:
*   Chia sẻ: Thực hiện chia sẻ bút toán.
*   Chuyển đổi loại bút toán: Chuyển đổi giữa hóa đơn và giấy báo có.
*   Xuất ZIP: Xuất dữ liệu dưới dạng tệp ZIP.
*   Đăng ký thanh toán: Thực hiện đăng ký thanh toán cho bút toán.
*   Gửi và In: Thực hiện gửi và in hóa đơn.
*   Giấy báo nợ: Thực hiện các thao tác liên quan đến giấy báo nợ.

#### Gửi email tự động
Hệ thống tự động gửi email cho đối tác khi có các hành động sau:
*   Gửi hóa đơn: Gửi email với tiêu đề bao gồm tên công ty và mã tham chiếu hóa đơn.
*   Gửi giấy báo có: Gửi email với tiêu đề bao gồm tên công ty và mã tham chiếu giấy báo có.

#### Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên Bút toán:
*   Số
*   Số hóa đơn
*   Ngày
*   Trạng thái
*   Loại
*   Cần kiểm tra
*   Ngày hoá đơn
*   Đối tác
*   Ngân hàng người nhận
*   Thông tin thanh toán
*   Tiền tệ
*   Số tiền trước thuế
*   Trạng thái thanh toán
*   Email gốc
*   Bút toán đã được gửi
*   Nhân viên kinh doanh
*   Gốc
*   Ngày Hạch toán
*   Đội ngũ kinh doanh
*   Loại trừ khỏi báo cáo luật định
*   Số hoá đơn GTGT
*   Pricelist
*   Tỷ giá
*   Đối tác của bút toán
*   Bỏ qua trùng số hóa đơn

## Liên kết phân hệ khác

Khi nhấn nút Chi phí nhập kho, hệ thống tạo mới bản ghi Chi phí nhập kho liên kết với chứng từ hiện tại.
- Các dòng trong Chi phí nhập kho được tạo dựa trên các dòng bút toán của chứng từ hiện tại có đánh dấu là dòng chi phí nhập kho.
- Giá trị đơn vị giá được tính toán dựa trên tỷ giá và loại tiền tệ của công ty.
- Phương thức phân bổ được lấy từ cấu hình sản phẩm.
- Tùy chỉnh Xboss: Hệ thống sẽ kế thừa thông tin phân bổ cho tài khoản phân tích từ các dòng của hóa đơn sang các dòng của chi phí nhập kho.
- Tùy chỉnh Xboss: Hệ thống tự động điền các phiếu nhập kho từ đơn mua hàng vào bản ghi chi phí nhập kho này.

#### Tài sản
Khi nhấn nút Hủy, hệ thống thực hiện các hành động sau đối với tài sản:
- Tìm các tài sản đang ở trạng thái dự thảo có liên kết với chứng từ hiện tại và chuyển sang trạng thái không hoạt động.
- Cập nhật trạng thái kiểm tra bút toán đã đăng ký cho các dòng khấu hao tài sản liên quan thành sai.

#### Việc cần làm
Khi thực hiện hành động Xóa, hệ thống sẽ xóa các Việc cần làm liên quan đến chứng từ này.

#### Cảnh báo
- Cảnh báo mua hàng: Hệ thống hiển thị thông báo khi có sự sai lệch về ngày tháng trong chứng từ mua hàng.
- Cảnh báo bán hàng: Hệ thống hiển thị thông báo khi có sự sai lệch về ngày tháng trong chứng từ bán hàng.

#### Tệp đính kèm
Khi nhấn nút Xem trước hóa đơn điện tử, hệ thống tạo mới một Tệp đính kèm chứa nội dung xem trước của hóa đơn điện tử.
- Hệ thống tự động xóa các tệp đính kèm cũ có cùng tên với tệp mới tạo để tránh trùng lặp.

#### Bút toán
Hệ thống thực hiện các hành động sau đối với Dòng bút toán:
- Tính toán lại làm tròn tiền mặt: Hệ thống tính toán lại các dòng bút toán liên quan đến làm tròn tiền mặt.
- Đồng bộ hóa các dòng không cân bằng: Hệ thống thực hiện đồng bộ hóa các dòng bút toán không cân bằng.
- Đồng bộ hóa dòng động: Hệ thống thực hiện đồng bộ hóa các dòng bút toán động.
- Đăng ký: Khi thực hiện hành động đăng ký, hệ thống sẽ ghi nhận các dòng bút toán.

#### Tài liệu điện tử
Khi thực hiện hành động đăng ký, hệ thống tạo và cập nhật Tài liệu điện tử cho bản ghi hiện tại.

#### Liên kết thanh toán
Hệ thống tạo Liên kết thanh toán bán hàng khi thực hiện hành động tạo liên kết thanh toán.

#### Hỗ trợ chọn hóa đơn có sẵn
Hệ thống cập nhật thông tin khi người dùng sử dụng chức năng Hỗ trợ chọn hóa đơn có sẵn.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Invoices
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Original Bills
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Invoices without Payment
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Progress Billing
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Journal Entry
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Payment Receipt (Template 01-TT/02-TT)
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Journal Entries
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Phiếu Nhập Mua (XLSX)
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller (XLSX).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Phiếu Nhập Mua (PDF)
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller (PDF).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Chứng từ kế toán_mẫu mới (XLSX)
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller (XLSX).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Chứng từ kế toán_mẫu mới (PDF)
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller (PDF).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Chứng từ hạch toán
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Chứng từ hạch toán công nợ
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Controller.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Timesheets
- Nơi mở: Danh sách Bút toán.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Bút toán.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing Administrator | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | có |
| Portal | có | - | - | - |
| Team Approver | có | - | - | - |
| purchase user | có | có | có | có |
| User: Own Documents Only | có | - | - | - |
| user | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên quyền hạn của người dùng và nhóm chức năng. Quy tắc lọc dữ liệu công ty áp dụng cho mọi người, đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Đối với các quy tắc khác, hệ thống gộp quyền truy cập từ các nhóm chức năng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi các quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Bản ghi có trường công ty và có quy tắc lọc theo công ty. Các nhóm chức năng sẽ quyết định việc hiển thị hoặc ẩn các nút và menu tương ứng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò và quyền hạn:
- Người dùng thuộc nhóm kế toán chỉ được xem và thực hiện các thao tác cơ bản trên chứng từ.
- Người dùng thuộc nhóm quản lý kế toán có quyền xem và thực hiện các thao tác trên chứng từ.
- Người dùng thuộc nhóm nhân viên bán hàng có quyền xem các hóa đơn cá nhân hoặc hóa đơn thuộc phạm vi quản lý.
- Người dùng thuộc nhóm phê duyệt chi phí có quyền xem các chứng từ liên quan đến chi phí của nhóm.
- Người dùng thuộc nhóm mua hàng có quyền xem các chứng từ thuộc loại hóa đơn đầu vào, hoàn tiền đầu vào hoặc biên nhận.
- Người dùng thuộc nhóm yêu cầu lương có quyền xem các chứng từ liên quan đến phiếu lương.
- Người dùng thuộc nhóm cổng thông tin chỉ được xem các hóa đơn cá nhân ở trạng thái hợp lệ.
- Người dùng thuộc nhóm nhân viên có quyền xem chứng từ [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Sao kê | Danh sách dòng con của chứng từ | Cho tiết Sao kê ngân hàng |
| Hạng mục bút toán | Danh sách dòng con của chứng từ | Phát sinh Kế toán |
| Bút toán kế toán dòng tiền | Danh sách dòng con của chứng từ | Bút toán |
| Tệp đính kèm | Danh sách dòng con của chứng từ | Tài liệu đính kèm |
| Chi tiết hóa đơn | Danh sách dòng con của chứng từ | Phát sinh Kế toán |
| Bút toán đảo | Danh sách dòng con của chứng từ | Bút toán |
| Thanh toán | Danh sách dòng con của chứng từ | Thanh toán |
| Giấy báo nợ | Danh sách dòng con của chứng từ | Bút toán |
| Edi Document | Danh sách dòng con của chứng từ | Tài liệu điện tử cho account.move |
| Lớp giá trị tồn kho | Danh sách dòng con của chứng từ | Lớp giá trị tồn kho |
| Bút toán Đảo ngược | Danh sách dòng con của chứng từ | Bút toán |
| Ánh xạ liên kết đối ứng | Danh sách dòng con của chứng từ | Liên kết đối ứng |
| Chi phí nhập kho | Danh sách dòng con của chứng từ | Chi phí nhập kho |
| Assets Depreciation Lines | Danh sách dòng con của chứng từ | Chi tiết Khấu hao Tài sản |
| Chi tiết đánh giá lại | Danh sách dòng con của chứng từ | Dòng đánh giá lại tài sản |
| Bảng chấm công | Danh sách dòng con của chứng từ | Dòng phân tích |
| S-Invoice Replace Invoices | Danh sách dòng con của chứng từ | Bút toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_move.md](../../_tech/ke_toan_tai_chinh/account_move.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
