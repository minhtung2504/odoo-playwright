---
title: construction.change.order
linh_vuc: Dự án & Thi công
loai: chung_tu
model: construction.change.order
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# construction.change.order

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đơn thay đổi xây dựng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Draft -> Đã xác nhận -> Approved -> Customer Approved -> Hoàn tất (tất toán) / Đã hủy / Rejected
- [Trường và công thức chính](#công-thức-tính): Tổng tiền chưa thuế = Tổng các dòng con (Giá chưa thuế); Tổng thuế = Tổng các dòng con (Thuế); Tổng tiền = Tổng tiền chưa thuế + Tổng thuế; Tổng = Tổng các dòng con (Giá chưa thuế); Tổng tiền hợp đồng sau thay đổi = Tổng tiền hợp đồng gốc + Tổng tiền
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Customer Approve, Done, Reject, Cancel, Set To Draft, Create Quotation, Create Customer Contract, Contracts, Sale Orders, Send by Email, Xem trước thay đổi đơn hàng
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### construction.change.order: Đơn hàng thay đổi: Làm thế nào để từ chối đơn hàng thay đổi?
Cách hỏi khác: Từ chối đơn hàng; Reject
Nhấn nút Reject để cập nhật trạng thái thành Rejected. Điều kiện là trạng thái hiện tại không thuộc (Đã xác nhận, Approved). Xem mục Từ chối.

#### construction.change.order: Đơn hàng thay đổi: Tại sao không thể xóa đơn hàng khi đang ở trạng thái Đã xác nhận?
Cách hỏi khác: Lỗi xóa đơn hàng; Không xóa được
Hệ thống chỉ cho phép xóa chứng từ khi trạng thái là Draft hoặc Đã hủy. Xem mục Sửa và xóa theo trạng thái.

#### construction.change.order: Đơn hàng thay đổi: Nút Done có tác dụng gì?
Cách hỏi khác: Nút Hoàn tất; Done
Nhấn nút Done để hệ thống gán người thực hiện vào trường Người hoàn tất, gán ngày hiện tại vào trường Ngày hoàn tất và chuyển trạng thái sang Hoàn tất (tất toán). Điều kiện là trạng thái khác Customer Approved. Xem mục Done.

#### construction.change.order: Đơn hàng thay đổi: Làm thế nào để xác nhận đơn hàng?
Cách hỏi khác: Xác nhận đơn hàng; Confirm
Nhấn nút Confirm để hệ thống cập nhật các trường Người xác nhận, Ngày xác nhận và trạng thái Đã xác nhận. Lưu ý: Nút Confirm yêu cầu chứng từ phải có dòng sản phẩm mới cho phép xác nhận. Xem mục Xác nhận.

#### construction.change.order: Đơn hàng thay đổi: Làm thế nào để gửi thông tin đơn hàng qua Email?
Cách hỏi khác: Gửi Email; Send by Email
Nhấn nút Send by Email để hệ thống gửi thông tin qua Email. Xem mục Gửi qua Email.

#### construction.change.order: Đơn hàng thay đổi: Làm thế nào để xem trước các thay đổi của đơn hàng?
Cách hỏi khác: Xem trước thay đổi; Xem trước thay đổi đơn hàng
Nhấn nút Xem trước thay đổi đơn hàng để hệ thống hiển thị bản xem trước thay đổi đơn hàng. Xem mục Xem trước thay đổi đơn hàng.

#### construction.change.order: Đơn hàng thay đổi: Làm thế nào để tính tổng tiền hợp đồng sau thay đổi?
Cách hỏi khác: Tính tổng tiền hợp đồng; Tổng tiền hợp đồng sau thay đổi
Hệ thống cộng giá trị hợp đồng gốc với tổng tiền của đơn hàng hiện tại. Ví dụ số liệu minh họa: Tổng tiền hợp đồng gốc: 500.000, Tổng tiền: 300.000, Tổng tiền hợp đồng sau thay đổi: 800.000. Xem mục Tổng tiền hợp đồng sau thay đổi.

#### construction.change.order: Lệnh Thay Đổi: Tổng tiền được tính như thế nào?
Cách hỏi khác: Công thức tính tổng tiền; Tính tổng tiền thế nào?
Tổng tiền bằng Tổng tiền chưa thuế + Tổng thuế. Hệ thống cộng tổng giá trị chưa thuế và tổng thuế để ra tổng tiền cuối cùng.
Ví dụ số liệu minh họa:
- Tổng tiền chưa thuế: 300.000
- Tổng thuế: 30.000
- Tổng tiền: 330.000
Xem mục Công thức tính.

#### construction.change.order: Lệnh Thay Đổi: Tổng tiền hợp đồng sau thay đổi được tính như thế nào?
Cách hỏi khác: Công thức tính tổng tiền hợp đồng sau thay đổi; Tính tổng tiền hợp đồng sau thay đổi thế nào?
Tổng tiền hợp đồng sau thay đổi bằng Tổng tiền hợp đồng gốc + Tổng tiền. Hệ thống cộng giá trị hợp đồng gốc với tổng tiền của đơn hàng hiện tại.
Ví dụ số liệu minh họa:
- Tổng tiền hợp đồng gốc: 500.000
- Tổng tiền: 300.000
- Tổng tiền hợp đồng sau thay đổi: 800.000
Xem mục Công thức tính.

#### construction.change.order: Lệnh Thay Đổi: Ai có quyền nhấn nút Reject?
Cách hỏi khác: Ai được phép từ chối đơn hàng; Quyền từ chối đơn hàng?
Quản lý dự án được quyền thực hiện.
Xem mục Nút bấm và chức năng.

#### construction.change.order: Lệnh Thay Đổi: Nút Done lấy dữ liệu từ đâu và cập nhật những gì?
Cách hỏi khác: Nút Done tự động lấy thông tin gì; Khi nhấn Done hệ thống cập nhật gì?
Người hoàn tất lấy từ người dùng hiện tại; Ngày hoàn tất lấy từ ngày hiện tại. Hệ thống gán người thực hiện vào trường Người hoàn tất, gán ngày hiện tại vào trường Ngày hoàn tất và chuyển trạng thái sang Hoàn tất (tất toán).
Xem mục Nút bấm và chức năng.

#### construction.change.order: Lệnh Thay Đổi: Các trường nào bị khóa khi trạng thái là Hoàn tất (tất toán)?
Cách hỏi khác: Những trường nào không cho sửa khi đã hoàn tất?
Các trường Reason for Change, Note, Terms and Conditions bị khóa.
Xem mục Sửa và xóa theo trạng thái.

#### construction.change.order: Lệnh Thay Đổi: Số liệu trên báo cáo In Lệnh Thay Đổi lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo In Lệnh Thay Đổi?
Nguồn dữ liệu lấy từ Lệnh Thay Đổi.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Jobs ‣ Change Orders ‣ Change Orders.

Các danh mục cần khai báo trước:
*   Khách hàng
*   Company
*   Project
*   Job Order
*   Contract/Analytic Account
*   Currency
*   Responsible User / Person
*   Approved By
*   Customer Approved
*   Confirmed By
*   Closed By
*   Guarantor One
*   Guarantor Two
*   Pricelist
*   Sales Quotation
*   Sign By
*   Nhà thầu phụ
*   Main Customer Contract Link

Cách cấp số chứng từ: không có.

## Quy trình

Draft -> Đã xác nhận -> Approved -> Customer Approved -> Hoàn tất (tất toán) / Đã hủy / Rejected

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Draft | Đã xác nhận | Confirm | project user | Trạng thái khác Draft |
| Đã xác nhận | Approved | Approve | project manager | Trạng thái khác Đã xác nhận |
| Approved | Customer Approved | Customer Approve | project manager | Trạng thái khác Approved |
| Customer Approved | Hoàn tất (tất toán) | Done | - | Trạng thái khác Customer Approved |
| Đã xác nhận, Approved | Rejected | Reject | project manager | Trạng thái không thuộc (Đã xác nhận, Approved) |
| Draft | Đã hủy | Cancel | - | Trạng thái khác Draft |
| Đã hủy, Rejected | Draft | Set To Draft | - | Trạng thái không thuộc (Đã hủy, Rejected) |
| Khác Hoàn tất (tất toán) hoặc Is Sale order khác sai | - | Create Quotation | project manager | - |
| Luôn | - | Contracts | - | - |
| Luôn | - | Sale Orders | - | - |
| Không thuộc (Approved, Customer Approved, Hoàn tất (tất toán)) | - | Send by Email | - | - |
| Không thuộc (Approved, Customer Approved, Hoàn tất (tất toán)) | - | Xem trước thay đổi đơn hàng | - | - |
| Luôn | - | Create Customer Contract | project manager | - |

> **Lưu ý:** Nút Confirm yêu cầu chứng từ phải có dòng sản phẩm mới cho phép xác nhận.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Nhấn nút Confirm.
2. Hệ thống cập nhật các trường Người xác nhận, Ngày xác nhận và trạng thái Đã xác nhận.

### Phê duyệt
1. Nhấn nút Approve.
2. Hệ thống cập nhật các trường Người phê duyệt, Ngày phê duyệt và trạng thái Approved.

### Xác nhận của khách hàng
1. Nhấn nút Customer Approve.
2. Hệ thống cập nhật các trường Khách hàng đã xác nhận, Ngày khách hàng xác nhận và trạng trị Customer Approved.

### Hoàn tất
1. Nhấn nút Done.
2. Hệ thống cập nhật các trường Người hoàn tất, Ngày hoàn tất và trạng thái Customer Approved.

### Từ chối
1. Nhấn nút Reject.
2. Hệ thống cập nhật trạng thái Rejected.

### Hủy
1. Nhấn nút Cancel.
2. Hệ thống cập nhật trạng thái Đã hủy.

### Đưa về bản thảo
1. Nhấn nút Set To Draft.
2. Hệ thống cập nhật trạng thái Draft.

### Tạo báo giá
1. Nhấn nút Create Quotation.
2. Hệ thống cập nhật trường Là đơn hàng, Báo giá bán hàng.

### Tạo hợp đồng khách hàng
1. Nhấn nút Create Customer Contract.
2. Hệ thống cập nhật trường Là đơn hàng, Báo giá bán hàng.

### Xem hợp đồng
1. Nhấn nút Contracts.
2. Hệ thống hiển thị thông tin hợp đồng.

### Xem đơn hàng
1. Nhấn nút Sale Orders.
2. Hệ thống hiển thị thông tin đơn hàng.

### Gửi qua Email
1. Nhấn nút Send by Email.
2. Hệ thống gửi thông tin qua Email.

### Xem trước thay đổi đơn hàng
1. Nhấn nút Xem trước thay đổi đơn hàng.
2. Hệ thống hiển thị bản xem trước thay đổi đơn hàng.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ lúc tạo đơn thay đổi xây dựng cho đến khi hoàn tất tất toán.

1. Người dùng tạo đơn thay đổi xây dựng với trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
   - Điều kiện: Đơn hàng phải có dòng sản phẩm mới.
   - Hệ thống tự điền: Chưa xác định [?].
3. Quản lý dự án nhấn nút Approve để chuyển trạng thái sang Approved.
   - Hệ thống tự điền: Chưa xác định [?].
4. Quản lý dự án nhấn nút Customer Approve để chuyển trạng thái sang Customer Approved.
   - Hệ thống tự điền: Chưa xác định [?].
5. Người dùng nhấn nút Done để chuyển trạng thái sang Hoàn tất (tất toán).
   - Hệ thống tự điền:
     - Người hoàn tất: Người dùng hiện tại.
     - Ngày hoàn tất: Ngày hiện tại.
   - Bút toán: Nợ/Có theo trường cấu hình.
6. Hệ thống tự động thực hiện các hành động sau:
   - Tạo báo giá.
   - Tạo đơn hàng.
   - Tạo hợp đồng khách hàng.
   - Tạo hợp đồng.
   - Gửi email.
   - Xem trước thay đổi đơn hàng.

Số liệu minh họa:
- Dòng 1: Giá chưa thuế 100.000, Thuế 10.000.
- Dòng 2: Giá chưa thuế 200.000, Thuế 20.000.
- Tổng tiền chưa thuế: 300.000.
- Tổng thuế: 30.000.
- Tổng tiền: 330.000.
- Tổng tiền hợp đồng gốc: 500.000.
- Tổng tiền: 300.000.
- Tổng tiền hợp đồng sau thay đổi: 800.000.

### Kịch bản từ chối đơn thay đổi

Kịch bản này mô tả quy trình khi đơn thay đổi xây dựng không được phê duyệt và bị từ chối.

1. Người dùng tạo đơn thay đổi xây dựng với trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Quản lý dự án nhấn nút Reject để từ chối đơn hàng.
   - Điều kiện: Trạng thái đơn hàng không thuộc (Đã xác nhận, Approved).
   - Hệ thống tự điền: Chưa xác định [?].
   - Kết quả: Trạng thái đơn hàng chuyển sang Rejected.
   - Bút toán: Nợ/Có theo trường cấu hình.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (43 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| State | State | - | Tùy chỉnh Xboss |
| Number | Number | - | Tùy chỉnh Xboss |
| Create Date | Create Date | - | Tùy chỉnh Xboss |
| Khách hàng | Customer | - | Tùy chỉnh Xboss |
| Company | Company | - | Tùy chỉnh Xboss |
| Project | Project | - | Tùy chỉnh Xboss |
| Job Order | Job Order | - | Tùy chỉnh Xboss |
| Contract/Analytic Account | Contract/Analytic Account | - | Tùy chỉnh Xboss |
| Reason for Change | Reason for Change | - | Tùy chỉnh Xboss |
| Change order line | Change order line | - | Tùy chỉnh Xboss |
| Currency | Currency | - | Tùy chỉnh Xboss |
| Responsible User / Person | Responsible User / Person | - | Tùy chỉnh Xboss |
| Total | Total | - | Tùy chỉnh Xboss |
| Note | Note | - | Tùy chỉnh Xboss |
| Terms and Conditions | Terms and Conditions | - | Tùy chỉnh Xboss |
| Approved By | Approved By | - | Tùy chỉnh Xboss |
| Approved Date | Approved Date | - | Tùy chỉnh Xboss |
| Customer Approved | Customer Approved | - | Tùy chỉnh Xboss |
| Customer Approved Date | Customer Approved Date | - | Tùy chỉnh Xboss |
| Confirmed By | Confirmed By | - | Tùy chỉnh Xboss |
| Confirmed Date | Confirmed Date | - | Tùy chỉnh Xboss |
| Closed By | Closed By | - | Tùy chỉnh Xboss |
| Closed Date | Closed Date | - | Tùy chỉnh Xboss |
| Guarantor One | Guarantor One | - | Tùy chỉnh Xboss |
| Guarantor Two | Guarantor Two | - | Tùy chỉnh Xboss |
| Original Contract Amount | Original Contract Amount | - | Tùy chỉnh Xboss |
| Total Contract Amount All Change | Total Contract Amount All Change | - | Tùy chỉnh Xboss |
| Original Job Completion Date | Original Job Completion Date | - | Tùy chỉnh Xboss |
| New Estimation Completion Date | New Estimation Completion Date | - | Tùy chỉnh Xboss |
| Is Sale order | Is Sale order | - | Tùy chỉnh Xboss |
| Pricelist | Pricelist | - | Tùy chỉnh Xboss |
| Untaxed Amount | Untaxed Amount | - | Tùy chỉnh Xboss |
| Taxes | Taxes | - | Tùy chỉnh Xboss |
| Amount Total | Amount Total | - | Tùy chỉnh Xboss |
| Sales Quotation | Sales Quotation | - | Tùy chỉnh Xboss |
| Signature | Signature | - | Tùy chỉnh Xboss |
| Sign On | Sign On | - | Tùy chỉnh Xboss |
| Sign By | Sign By | - | Tùy chỉnh Xboss |
| Security Token | Security Token | - | Tùy chỉnh Xboss |
| Is Subcontractor Change Order | Is Subcontractor Change Order | - | Tùy chỉnh Xboss |
| Nhà thầu phụ | Subcontractor | Chọn nhà thầu phụ thực hiện công việc. | Tùy chỉnh Xboss |
| Main Customer Contract Link | Main Customer Contract Link | Liên kết với đơn bán hàng cho khách hàng. | Tùy chỉnh Xboss |
| Appendix Version | Appendix Version | Số phiên bản của phụ lục này trong hợp đồng khách hàng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| State | Hệ thống điền | mặc định Draft | - | Không sửa tay |
| Number | Người dùng nhập | gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Create Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Khách hàng | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Project | Luôn bắt buộc | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Company | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Project | Người dùng nhập | - | Luôn bắt buộc | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Job Order | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Contract/Analytic Account | Người dùng nhập | điền khi đổi Project | Luôn bắt buộc | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Reason for Change | Người dùng nhập | - | - | Khóa khi State là Hoàn tất (tất toán) |
| Change order line | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Currency | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Responsible User / Person | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Total | Tự tính | tự tính từ Change order line (có lưu) | - | Luôn sửa được |
| Note | Người dùng nhập | - | - | Khóa khi State thuộc [Hoàn tất (tất toán), Đã hủy] |
| Terms and Conditions | Người dùng nhập | - | - | Khóa khi State thuộc [Hoàn tất (tất toán), Đã hủy] |
| Approved By | Hệ thống điền | - | - | Không sửa tay |
| Approved Date | Hệ thống điền | - | - | Không sửa tay |
| Customer Approved | Hệ thống điền | - | - | Không sửa tay |
| Customer Approved Date | Hệ thống điền | - | - | Không sửa tay |
| Confirmed By | Hệ thống điền | - | - | Không sửa tay |
| Confirmed Date | Hệ thống điền | - | - | Không sửa tay |
| Closed By | Hệ thống điền | - | - | Không sửa tay |
| Closed Date | Hệ thống điền | - | - | Không sửa tay |
| Guarantor One | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Guarantor Two | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Original Contract Amount | Người dùng nhập | - | - | Luôn sửa được |
| Total Contract Amount All Change | Tự tính | tự tính từ Original Contract Amount, Amount Total (có lưu) | - | Luôn sửa được |
| Original Job Completion Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| New Estimation Completion Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Is Sale order | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Pricelist | Người dùng nhập | điền khi đổi Khách hàng | Luôn bắt buộc | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Untaxed Amount | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Taxes | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Amount Total | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sales Quotation | Hệ thống điền | - | - | Không sửa tay |
| Signature | Hệ thống điền | - | - | Không sửa tay |
| Sign On | Hệ thống điền | - | - | Không sửa tay |
| Sign By | Hệ thống điền | - | - | Không sửa tay |
| Security Token | Người dùng nhập | mặc định _default_access_token | - | Luôn sửa được |
| Is Subcontractor Change Order | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Nhà thầu phụ | Người dùng nhập | - | - | Khóa khi State thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| Main Customer Contract Link | Người dùng nhập | - | - | Luôn sửa được |
| Appendix Version | Hệ thống điền | mặc định V1 | - | Không sửa tay |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Trạng thái dự thảo |
| Đã xác nhận | Trạng thái đã được xác nhận |
| Approved | Trạng thái đã được phê duyệt |
| Customer Approved | Trạng thái đã được khách hàng phê duyệt |
| Rejected | Trạng thái bị từ chối |
| Hoàn tất (tất toán) | Trạng thái hoàn tất (tất toán) |
| Đã hủy | Trạng thái đã bị hủy |

## Giá trị tự động điền

Lúc tạo mới:
- State: mặc định Draft
- Create Date: mặc định tính lúc tạo mới [Code]
- Khách hàng: mặc định tính lúc tạo mới [Code]; điền khi đổi Project
- Company: mặc định tính lúc tạo mới [Code]
- Currency: mặc định tính lúc tạo mới [Code]
- Responsible User / Person: mặc định tính lúc tạo mới [Code]
- Original Job Completion Date: mặc định tính lúc tạo mới [Code]
- New Estimation Completion Date: mặc định tính lúc tạo mới [Code]
- Is Sale order: mặc định False
- Security Token: mặc định _default_access_token
- Appendix Version: mặc định V1

Khi chọn hoặc đổi trường trên form:
- Khi đổi Project: hệ thống điền Khách hàng, Contract/Analytic Account
- Khi đổi Khách hàng: hệ thống điền Pricelist

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Number (gán thêm khi lưu mới), Total, Total Contract Amount All Change, Untaxed Amount, Taxes, Amount Total

Khi bấm nút:
- Confirm: ghi Confirmed By, Confirmed Date, State
- Approve: ghi Approved By, Approved Date, State
- Customer Approve: ghi Customer Approved, Customer Approved Date, State
- Done: ghi Closed By, Closed Date, State
- Reject: ghi State
- Cancel: ghi State
- Set To Draft: ghi State
- Create Quotation: ghi Is Sale order, Sales Quotation
- Create Customer Contract: ghi Is Sale order, Sales Quotation

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi State khác Draft | project user | Tùy chỉnh Xboss | có |
| Approve | ẩn khi State khác Đã xác nhận | project manager | Tùy chỉnh Xboss | có |
| Customer Approve | ẩn khi State khác Approved | project manager | Tùy chỉnh Xboss | có |
| Done | ẩn khi State khác Customer Approved | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi State không thuộc (Đã xác nhận, Approved) | project manager | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi State khác Draft | - | Tùy chỉnh Xboss | có |
| Set To Draft | ẩn khi State không thuộc (Đã hủy, Rejected) | - | Tùy chỉnh Xboss | có |
| Create Quotation | ẩn khi State khác Hoàn tất (tất toán) hoặc Is Sale order khác sai | project manager | Tùy chỉnh Xboss | có |
| Contracts | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Sale Orders | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Send by Email | ẩn khi State không thuộc (Approved, Customer Approved, Hoàn tất (tất toán)) | - | Tùy chỉnh Xboss | chưa lập |
| preview_change_order_custom | ẩn khi State không thuộc (Approved, Customer Approved, Hoàn tất (tất toán)) | - | Tùy chỉnh Xboss | chưa lập |
| Create Customer Contract | ẩn khi luôn | project manager | Tùy chỉnh Xboss | có |

#### Reject
- Kích hoạt: nút Reject trên đơn thay đổi xây dựng
- Ai được chạy: quản lý dự án. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Đã xác nhận, Approved). Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Rejected
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set To Draft
- Kích hoạt: nút Set To Draft trên đơn hàng thay đổi xây dựng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Đã hủy, Rejected)
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái đơn hàng sang Draft
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Draft; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Đơn thay đổi xây dựng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Customer Approved.
- Các bước xử lý:
  1. Hệ thống gán người thực hiện vào trường Người hoàn tất
  2. Hệ thống gán ngày hiện tại vào trường Ngày hoàn tất
  3. Hệ thống chuyển trạng thái sang Hoàn tất (tất toán)
- Dữ liệu tự lấy: Người hoàn tất lấy từ người dùng hiện tại; Ngày hoàn tất lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Hoàn tất (tất toán)
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Customer Approve
- Kích hoạt: nút Customer Approve trên Đơn thay đổi xây dựng
- Ai được chạy: quản lý dự án. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Approved.
- Các bước xử lý:
  1. Hệ thống gán người phê duyệt vào trường Phê duyệt khách hàng
  2. Hệ thống cập nhật ngày phê duyệt khách hàng là ngày hiện tại
  3. Hệ thống chuyển trạng thái sang Phê duyệt khách hàng
- Dữ liệu tự lấy: Phê duyệt khách hàng lấy từ người dùng hiện tại; Ngày phê duyệt khách hàng lấy từ ngày hiện tại
- Kết quả: Phê duyệt khách hàng đổi giá trị; Trạng thái đổi giá trị; sinh Đơn thay đổi xây dựng ở trạng thái Customer Approved; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Quotation
- Kích hoạt: nút Create Quotation trên đơn hàng xây dựng
- Ai được chạy: project manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Hoàn tất (tất toán) hoặc Is Sale order khác sai.
- Các bước xử lý:
  1. Hệ thống tạo mới đơn hàng bán với các thông tin: đối tác, nguồn gốc từ đơn hàng xây dựng, tài khoản phân tích, bảng giá và điều khoản thanh toán.
  2. Hệ thống tạo các dòng sản phẩm cho đơn hàng bán dựa trên danh sách dòng sản phẩm của đơn hàng xây dựng.
  3. Hệ thống cập nhật trạng thái đơn hàng xây dựng.
  4. Hệ thống chuyển hướng người dùng đến giao diện đơn hàng bán vừa tạo.
- Dữ liệu tự lấy: đối tác lấy từ đối tác, nguồn lấy từ tên đơn hàng xây dựng, tài khoản phân tích lấy từ tài khoản phân tích, bảng giá lấy từ bảng giá, điều khoản thanh toán lấy từ điều khoản thanh toán của đối tác.
- Kết quả: Is Sale order đổi giá trị thành True; sinh đơn hàng bán ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên đơn thay đổi
- Ai được chạy: project user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: đơn thay đổi phải có dòng sản phẩm. Thiếu thì hệ thống báo "You can not confirm change order without line."
- Các bước xử lý:
  1. Hệ thống kiểm tra đơn thay đổi có dòng sản phẩm hay không
  2. Hệ thống gán người xác nhận là người dùng hiện tại
  3. Hệ thống gán ngày xác nhận là ngày hiện tại
  4. Hệ thống chuyển trạng thái đơn thành Đã xác nhận
- Dữ liệu tự lấy: Người xác nhận lấy từ người dùng hiện tại; Ngày xác nhận lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Đã xác nhận; sinh đơn thay đổi ở trạng thái Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên đơn thay đổi xây dựng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Draft.
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái đơn sang Đã hủy.
- Dữ liệu tự lấy: không có
- Kết quả: trường State đổi giá trị thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Đơn thay đổi xây dựng
- Ai được chạy: quản lý dự án. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống gán người phê duyệt là người đang thực hiện thao tác
  2. Hệ thống cập nhật ngày phê duyệt là ngày hiện tại
  3. Hệ thống chuyển trạng thái sang Approved
- Dữ liệu tự lấy: Người phê duyệt lấy từ người dùng hiện tại; Ngày phê duyệt lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Approved; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Contracts, Sale Orders, Send by Email, preview_change_order_custom.

## Công thức tính

Mức tin cậy: [Code]

Tổng tiền chưa thuế
Công thức: Tổng tiền chưa thuế = Tổng các dòng con (Giá chưa thuế).
Hệ thống tính tổng giá trị của các dòng sản phẩm trong đơn hàng trước khi cộng thuế.
Số liệu minh họa:
- Dòng 1: 100.000
- Dòng 2: 200.000
- Tổng tiền chưa thuế: 300.000

Tổng thuế
Công thức: Tổng thuế = Tổng các dòng con (Thuế).
Hệ thống tính tổng giá trị thuế của các dòng sản phẩm trong đơn hàng.
Số liệu minh họa:
- Dòng 1: 10.000
- Dòng 2: 20.000
- Tổng thuế: 30.000

Tổng tiền
Công thức: Tổng tiền = Tổng tiền chưa thuế + Tổng thuế.
Hệ thống cộng tổng giá trị chưa thuế và tổng thuế để ra tổng tiền cuối cùng.
Số liệu minh họa:
- Tổng tiền chưa thuế: 300.000
- Tổng thuế: 30.000
- Tổng tiền: 330.000

Tổng
Công thức: Tổng = Tổng các dòng con (Giá chưa thuế).
Hệ thống cộng tổng giá trị của các dòng sản phẩm trong đơn hàng.
Số liệu minh họa:
- Dòng 1: 100.000
- Dòng 2: 200.000
- Tổng: 300.000

Tổng tiền hợp đồng sau thay đổi
Công thức: Tổng tiền hợp đồng sau thay đổi = Tổng tiền hợp đồng gốc + Tổng tiền.
Hệ thống cộng giá trị hợp đồng gốc với tổng tiền của đơn hàng hiện tại.
Số liệu minh họa:
- Tổng tiền hợp đồng gốc: 500.000
- Tổng tiền: 300.000
- Tổng tiền hợp đồng sau thay đổi: 800.000

Không có công thức cho trường Thuế.

## Wizard

Trình soạn thảo email được mở từ nút Send by Email.

Người dùng cần chọn bản ghi trước khi mở trình soạn thảo này.

Các trường nhập và giá trị mặc định:
* Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
* Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
* Thông báo chính: Giá trị mặc định chưa xác định [?].
* Sử dụng mẫu: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ.
* Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
* Bố cục email thông báo: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
* Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lú).
* Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
* Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
* Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
* Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
* Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
* ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
* Miền hiệu lực: Giá trị mặc định chưa xác định [?].
* Người phụ trách: Giá trị mặc định chưa xác định [?].
* Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
* Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
* Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
* Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lưu).
* Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
* Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
* Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu).
* Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
* Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
* Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu).

Kết quả:
* Nút Send hiển thị khi trường Là một nhật ký được chọn.
* Nút Log hiển thị khi trường Là một nhật ký không được chọn.
* Nút Save Template hiển thị theo điều kiện trên màn hình, cập nhật trường Tiêu đề.
* Nút Save luôn hiển thị, cập nhật trường Tệp đính kèm.
* Nút Cancel luôn hiển thị, cập nhật trường Tiêu đề.

Người dùng có thể hủy thao tác bằng nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Confirm | "You can not confirm change order without line." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code+View]

### Sửa và xóa theo trạng thái

Hệ thống quy định quyền chỉnh sửa và xóa chứng từ dựa trên trạng thái hiện tại. Bảng dưới đây thể hiện các trường dữ liệu bị khóa khi chứng từ chuyển sang các trạng thái cụ thể.

| Nhóm trường | Trạng thái bị khóa |
| :--- | :--- |
| **State**, **Company**, **Currency**, **Responsible User / Person**, **Approved By**, **Approved Date**, **Customer Approved**, **Customer Approved Date**, **Confirmed By**, **Confirmed Date**, **Closed By**, **Closed Date**, **Sales Quotation**, **Signature**, **Sign On**, **Sign By**, **Appendix Version** | Không sửa tay |
| **Number** | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình [?] |
| **Create Date**, **Khách hàng**, **Project**, **Job Order**, **Contract/Analytic Account**, **Change order line**, **Guarantor One**, **Guarantor Two**, **Original Job Completion Date**, **New Estimation Completion Date**, **Pricelist**, **Is Subcontractor Change Order**, **Nhà thầu phụ** | Khóa khi trạng thái thuộc [Customer Approved, Rejected, Hoàn tất (tất toán), Đã hủy] |
| **Reason for Change** | Khóa khi trạng thái là Hoàn tất (tất toán) |
| **Note**, **Terms and Conditions** | Khóa khi trạng thái thuộc [Hoàn tất (tất toán), Đã hủy] |
| **Untaxed Amount**, **Taxes**, **Amount Total** | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa dữ liệu

*   Thêm: Người dùng có thể thêm mới chứng từ ở bất kỳ trạng thái nào.
*   Xóa: Hệ thống chỉ cho phép xóa chứng từ khi trạng thái là Draft hoặc Đã hủy.

> **Quan trọng:** Nếu cố gắng xóa chứng từ ở các trạng thái khác như Đã xác nhận, Approved, Customer Approved, Rejected, Hoàn tất (tất toán), hệ thống sẽ báo lỗi và ngăn chặn hành động xóa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động (Server Action) và không có tác động phụ nào khác.

Hệ thống gửi email với tiêu đề: (Tên công ty)(Ref (Số chứng từ hoặc n/a)) - Signature Request.
Người nhận: không có.

Hệ thống ghi theo dõi các thay đổi sau trên chứng từ:
*   Trạng thái
*   Số tiền chưa thuế
*   Tổng số tiền

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [Code]

### In Lệnh Thay Đổi
Mở tại: Danh sách Lệnh Thay Đổi.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu: Lệnh Thay Đổi.
Điều kiện chọn dòng: Không có.
Định dạng: PDF.
Khổ giấy: Không có.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên quyền truy cập của người dùng. Quy tắc lọc cho phép người dùng chỉ thấy dữ liệu thuộc công ty đang chọn. Đối với các bản ghi liên quan đến cổng thông tin, người dùng chỉ thấy dữ liệu thuộc quyền sở hữu cá nhân hoặc nhà thầu phụ. Hệ thống gộp quyền truy cập từ cấp độ mẫu dữ liệu và các nhóm quyền. Các quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi có trường Công ty và áp dụng quy tắc lọc theo công ty. Một số nút như Xác nhận, Phê duyệt, Phê duyệt khách hàng, Từ chối, Tạo báo giá và Tạo hợp đồng khách hàng bị ẩn hoặc giới hạn theo nhóm. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò của người dùng thuộc nhóm cổng thông tin có quyền xem, chỉnh sửa và xóa nhưng không được tạo mới [?].

> **Lưu ý:** Quy tắc lọc cho nhà thầu phụ áp dụng cho các bản ghi có trường Nhà thầu phụ tùy chỉnh.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Change order line | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-012 | Trường Security Token hiện không có trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến các nghiệp vụ chính của đơn hàng thay đổi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_change_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích bảo mật hoặc tích hợp hệ thống. |
| HT-DA-013 | Trường Phiên bản phụ lục không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_change_order.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/construction_change_order.md](../../_tech/du_an_thi_cong/construction_change_order.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
