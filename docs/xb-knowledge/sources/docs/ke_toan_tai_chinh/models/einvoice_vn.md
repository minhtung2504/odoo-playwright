---
title: Hóa đơn đầu vào
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: vendor.inbound.bill
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Hóa đơn đầu vào

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý hóa đơn đầu vào
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chưa đối soát đến Khớp hoặc Lệch số tiền hoặc Chưa có hóa đơn trong sổ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Match PO, Receive, Create Bill, Approve, Reject, Reset to Review, Xem đơn hàng, Auto Match Receipts (FIFO)
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kho, Kế toán, Tệp đính kèm

## Hỏi đáp nhanh

#### Hóa đơn đầu vào: Nút Match PO có tác dụng gì?
Cách hỏi khác: Nút Match PO dùng để làm gì?; Chức năng của Match PO
Hệ thống thực hiện khớp nối với đơn mua hàng. Xem mục **Match PO**.

#### Hóa đơn đầu vào: Làm thế nào để khớp nối hóa đơn với phiếu nhập kho tự động?
Cách hỏi khác: Nút Auto Match Receipts (FIFO) dùng để làm gì?
Nhấn nút **Auto Match Receipts (FIFO)** để hệ thống tự động khớp nối với phiếu nhập kho theo phương pháp nhập trước xuất trước. Xem mục **Auto Match Receipts (FIFO)**.

#### Hóa đơn đầu vào: Tại sao không thể nhấn nút Receive?
Cách hỏi khác: Tại sao không nhận được hàng?
Hệ thống yêu cầu hóa đơn phải có liên kết với Đơn mua hàng (PO) và phải ở trạng thái **Đã duyệt** hoặc **Đã xác nhận**. Nếu không thỏa mãn, hệ thống báo lỗi "This invoice is not linked to any Purchase Order (PO)." hoặc "You must approve this bill before receiving goods or creating receipts." Xem mục **Receive**.

#### Hóa đơn đầu vào: Tại sao không thể duyệt hóa đơn?
Cách hỏi khác: Tại sao nút Approve không hoạt động?
Hệ thống chỉ cho phép duyệt hóa đơn khi trạng thái hiện tại là **Chờ kiểm tra**. Nếu không thỏa mãn, hệ thống báo lỗi "Only bills under review can be approved." Xem mục **Approve**.

#### Hóa đơn đầu vào: Làm thế nào để từ chối hóa đơn?
Cách hỏi khác: Cách bấm nút Reject?
Nhấn nút **Reject** và xác nhận thông báo **Reject this bill? Its quantities will no longer be reserved on the PO.** Hệ thống cập nhật trạng thái thành **Từ chối**. Xem mục **Từ chối**.

#### Hóa đơn đầu vào: Làm thế nào để đưa hóa đơn về trạng thái kiểm tra?
Cách hỏi khác: Cách Reset to Review?
Nhấn nút **Reset to Review** để hệ thống đưa hóa đơn về trạng thái **Kiểm tra**. Xem mục **Đưa về kiểm tra**.

#### Hóa đơn đầu vào: Tại sao không thể tạo hóa đơn khi nhấn nút Create Bill?
Cách hỏi khác: Lỗi khi tạo hóa đơn là gì?
Hệ thống báo lỗi nếu các dòng được chọn không khớp với Đơn mua hàng hoặc không có số lượng xác nhận. Xem mục **Create Bill**.

#### Hóa đơn đầu vào: Làm thế nào để khớp hóa đơn với đơn mua hàng?
Cách hỏi khác: Cách khớp hóa đơn với đơn mua hàng?; Làm sao để khớp với PO?
Nhấn nút Match PO để hệ thống thực hiện khớp nối với đơn mua hàng.
Xem mục Match PO.

#### Hóa đơn đầu vào: Làm thế nào để tự động khớp hóa đơn với phiếu nhập kho?
Cách hỏi khác: Cách dùng Auto Match Receipts (FIFO)?; Tự động khớp phiếu nhập như thế nào?
Nhấn nút Auto Match Receipts (FIFO) để hệ thống tự động khớp nối với phiếu nhập kho theo phương pháp nhập trước xuất trước.
Xem mục Auto Match Receipts (FIFO).

#### Hóa đơn đầu vào: Hệ thống có cho phép tạo phiếu nhập kho từ hóa đơn không?
Cách hỏi khác: Có thể tạo phiếu nhập từ hóa đơn đầu vào không?; Liên kết với kho như thế nào?
Hệ thống cho phép tạo phiếu nhập kho từ Hóa đơn đầu vào khi trạng thái hóa đơn là Đã phê duyệt hoặc Đã xác nhận, hóa đơn chưa liên kết với phiếu nhập kho nào đang ở trạng thái khác Đã hủy và các dòng hàng hóa được chọn khớp với các dòng trong đơn mua hàng. Khi thực hiện, hệ thống sẽ tạo mới Phiếu kho và Dịch chuyển kho dựa trên số lượng đã xác nhận.
Xem mục Liên kết phân hệ khác.

#### Hóa đơn đầu vào: Hệ thống có cho phép tạo chứng từ kế toán từ hóa đơn không?
Cách hỏi khác: Tạo bút toán từ hóa đơn đầu vào như thế nào?; Liên kết với kế toán?
Hệ thống cho phép tạo Bút toán hoặc hóa đơn từ Hóa đơn đầu vào với các điều kiện: trạng thái hóa đơn là Đã phê duyệt hoặc Đã xác nhận, chưa có Bút toán hoặc hóa đơn liên kết, các dòng hàng hóa được chọn khớp với đơn mua hàng, thỏa mãn điều kiện tính chất có thể lập hóa đơn và số lượng hàng hóa được chọn là số lượng đã xác nhận. Hệ thống tự động tạo Bút toán hoặc hóa đơn với loại chứng từ là Hóa đơn mua vào, gán cho đối tác từ đơn mua hàng và tự động phân bổ thuế.
Xem mục Liên kết phân hệ khác.

#### Hóa đơn đầu vào: Ai có quyền thực hiện nút Reject?
Cách hỏi khác: Ai được bấm nút Từ chối?; Phân quyền nút Reject?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Reject.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Purchase ‣ Control ‣ Inbound Bills hoặc Invoicing ‣ Vendors ‣ Inbound Bills để quản lý hóa đơn đầu vào.

Các danh mục cần khai báo trước bao gồm:
*   Công ty
*   Dịch vụ hóa đơn điện tử
*   Tiền tệ
*   File PDF hóa đơn
*   Hóa đơn
*   Vendor Partner
*   Yêu cầu OCR
*   PDF hóa đơn OCR
*   Đơn mua hàng

Cách cấp số chứng từ: không có.

## Quy trình

Chưa đối soát -> Khớp / Lệch số tiền / Chưa có hóa đơn trong sổ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chưa đối soát | - | Match PO | - | - |
| Chưa đối soát | - | Receive | - | Trạng thái không thuộc (Đã duyệt, Đã xác nhận) |
| Chưa đối soát | - | Create Bill | - | Hóa đơn hoặc Trạng thái không thuộc (Đã duyệt, Đã xác nhận) |
| - | - | Approve | - | Trạng thái khác Chờ kiểm tra |
| - | - | Reject | - | Trạng thái không thuộc (Chờ kiểm tra, Đã duyệt) |
| - | - | Reset to Review | - | Trạng thái khác Đã từ chối |
| - | - | Xem đơn hàng | - | - |
| - | - | Auto Match Receipts (FIFO) | - | - |

> **Lưu ý:** Các trường thông tin về người thực hiện và điều kiện cụ thể cho các nút bấm chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Inbound Bills.
2. Chọn tạo mới hóa đơn đầu vào.
3. Nhập thông tin vào trường Công ty.
4. Nhấn nút Create Bill để khởi tạo hóa đơn.
Kết quả: Hệ thống tạo mới hóa đơn đầu vào với trạng thái ban đầu.

### Match PO
1. Nhấn nút Match PO.
Kết quả: Hệ thống thực hiện khớp nối với đơn mua hàng.

### Auto Match Receipts (FIFO)
1. Nhấn nút Auto Match Receipts (FIFO).
Kết quả: Hệ thống tự động khớp nối với phiếu nhập kho theo phương pháp nhập trước xuất trước.

### Xem phiếu nhập
1. Nhấn nút Xem phiếu nhập.
Kết quả: Hệ thống hiển thị thông tin phiếu nhập.

### Nhận hàng
1. Nhấn nút Receive.
Kết quả: Trạng thái hóa đơn thay đổi.

### Duyệt hóa đơn
1. Nhấn nút Approve.
Kết quả: Trạng thái hóa đơn thay đổi.

### Từ chối
1. Nhấn nút Reject.
2. Xác nhận thông báo: Reject this bill? Its quantities will no longer be reserved on the PO.
Kết quả: Trạng thái hóa đơn thay đổi.

### Đưa về kiểm tra
1. Nhấn nút Reset to Review.
Kết quả: Hệ thống đưa hóa đơn về trạng thái kiểm tra.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo hóa đơn mua vào từ đơn mua hàng

Kịch bản này mô tả quy trình từ khi có hóa đơn đầu vào đến khi hệ thống tự động tạo hóa đơn mua vào dựa trên đơn mua hàng.

1. Người dùng tạo Hóa đơn đầu vào với trạng thái Đã duyệt và liên kết với Đơn mua hàng.
2. Người dùng chọn các dòng hàng hóa cần lập hóa đơn và nhấn nút Create Bill.
3. Hệ thống kiểm tra các điều kiện sau:
   - Trạng thái hóa đơn phải là Đã duyệt hoặc Khớp.
   - Hóa đơn chưa có chứng từ liên quan.
   - Các dòng được chọn phải khớp với dòng trong Đơn mua hàng.
   - Loại hóa đơn phải là bình thường hoặc điều chỉnh.
   - Các dòng được chọn phải có số lượng xác nhận lớn hơn 0.
4. Hệ thống tự động lấy thông tin đối tác từ Đơn mua hàng và khởi tạo chứng từ mới với các thông tin:
   - Loại chứng từ: Hóa đơn mua vào.
   - Đối tác: Lấy từ Đơn mua hàng.
   - Mã tham chiếu, số seri, ngày hóa đơn, loại tiền tệ, công ty và danh sách dòng hóa đơn.
5. Hệ thống tự động phân bổ thuế và tạo Bút toán hoặc hóa đơn với loại chứng từ là Hóa đơn mua vào.
6. Kết quả: Hệ thống sinh chứng từ ở trạng thái chưa xác định [?]. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Đơn mua hàng: 10 sản phẩm A.
- Hóa đơn đầu vào: Xác nhận 10 sản phẩm A.
- Nút Create Bill: Chọn 10 sản phẩm A.
- Kết quả: Hệ thống tạo hóa đơn mua vào cho 10 sản phẩm A.

### Kịch bản nhận hàng từ hóa đơn đầu vào

Kịch bản này mô tả quy trình nhận hàng và cập nhật kho từ một hóa đơn đầu vào đã được phê duyệt.

1. Người dùng tạo Hóa đơn đầu vào với trạng thái Đã phê duyệt và liên kết với Đơn mua hàng.
2. Người dùng chọn các dòng hàng hóa và nhấn nút Receive.
3. Hệ thống kiểm tra các điều kiện sau:
   - Hóa đơn có liên kết với Đơn mua hàng.
   - Trạng thái hóa đơn thuộc (Đã phê duyệt, Đã xác nhận).
   - Hóa đơn chưa liên kết với phiếu nhập kho nào.
   - Các dòng được chọn có số lượng xác nhận lớn hơn 0 và khớp với dòng đơn mua hàng.
   - Nhà cung cấp có cấu hình vị trí kho.
4. Hệ thống lọc các dòng sản phẩm lưu kho (loại trừ dòng dịch vụ) có chọn và có số lượng xác nhận lớn hơn 0.
5. Hệ thống cập nhật hoặc tạo phiếu nhập kho mới cho các số lượng xác nhận.
6. Kết quả: Trạng thái hóa đơn thay đổi; hệ thống sinh phiếu nhập kho ở trạng thái chưa xác định [?]; bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Đơn mua hàng: 10 sản phẩm A (loại lưu kho).
- Hóa đơn đầu vào: Xác nhận 10 sản phẩm A.
- Nút Receive: Chọn 10 sản phẩm A.
- Kết quả: Hệ thống cập nhật/tạo phiếu nhập kho cho 10 sản phẩm A.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (47 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company | Xác định công ty chủ quản của hóa đơn. | Tùy chỉnh Xboss |
| Dịch vụ hóa đơn điện tử | E-Invoice Service | Chọn dịch vụ hóa đơn điện tử đang sử dụng. | Tùy chỉnh Xboss |
| Mã hóa đơn bên nhà cung cấp dịch vụ | Provider Invoice Reference | Mã hóa đơn do nhà cung cấp dịch vụ cấp. | Tùy chỉnh Xboss |
| Ký hiệu | Serial Number | Ký hiệu của hóa đơn. | Tùy chỉnh Xboss |
| Số hóa đơn | Bill Number | Số hóa đơn. | Tùy chỉnh Xboss |
| Ngày hóa đơn | Bill Date | Ngày phát hành hóa đơn. | Tùy chỉnh Xboss |
| Loại hóa đơn | Bill Type | Loại hóa đơn. | Tùy chỉnh Xboss |
| Số hóa đơn gốc | Origin Invoice Number | Số hóa đơn gốc dùng để điều chỉnh hoặc thay thế. | Tùy chỉnh Xboss |
| Mã số thuế | Tax ID | Mã số thuế của đối tác. | Tùy chỉnh Xboss |
| Nhà cung cấp / Nhà thầu | Vendor | Tên nhà cung cấp hoặc nhà thầu. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ của hóa đơn. | Tùy chỉnh Xboss |
| Tổng tiền chưa thuế | Untaxed Amount | Tổng số tiền trước thuế. | Tùy chỉnh Xboss |
| Tổng tiền thuế | Tax Amount | Tổng số tiền thuế. | Tùy chỉnh Xboss |
| Chiết khấu | Discount | Số tiền chiết khấu. | Tùy chỉnh Xboss |
| Tổng thành tiền | Total Amount | Tổng thành tiền của hóa đơn. | Tùy chỉnh Xboss |
| Chi tiết hóa đơn | Invoice Lines | Danh sách chi tiết các dòng hóa đơn. | Tùy chỉnh Xboss |
| File PDF hóa đơn | Invoice PDF | Tệp PDF đính kèm của hóa đơn. | Tùy chỉnh Xboss |
| Đã xác nhận không có PDF | PDF Confirmed Missing | Xác nhận nhà cung cấp không có tệp PDF. | Tùy chỉnh Xboss |
| Cảnh báo | Warning | Các cảnh báo cần xử lý thủ công khi nhập hóa đơn. | Tùy chỉnh Xboss |
| Hóa đơn | Linked Bill | Liên kết với bút toán hoặc hóa đơn kế toán. | Tùy chỉnh Xboss |
| Chi phí | Linked Expenses | Danh sách các khoản chi phí liên quan. | Tùy chỉnh Xboss |
| Hồ sơ thanh toán | Payment Requests | Danh sách hồ sơ thanh toán liên quan. | Tùy chỉnh Xboss |
| Tình trạng đối soát | Reconciliation Status | Trạng thái đối soát của hóa đơn. | Tùy chỉnh Xboss |
| Chênh lệch | Difference | Số tiền chênh lệch giữa các hóa đơn. | Tùy chỉnh Xboss |
| Vendor Partner | Vendor Partner | Thông tin đối tác khớp với mã số thuế. | Tùy chỉnh Xboss |
| Ký hiệu - Số hóa đơn | Legal Number | Chuỗi ký hiệu và số hóa đơn. | Tùy chỉnh Xboss |
| File XML hóa đơn | Invoice XML File | Tệp XML của hóa đơn. | Tùy chỉnh Xboss |
| Mã của cơ quan thuế | Tax Authority Code | Mã số của cơ quan thuế. | Tùy chỉnh Xboss |
| Ngày ký | Signed Date | Ngày ký hóa đơn. | Tùy chỉnh Xboss |
| Ngày cơ quan thuế cấp mã | Tax Authority Approved Date | Ngày cơ quan thuế cấp mã. | Tùy chỉnh Xboss |
| Kết quả kiểm tra của cơ quan thuế | Tax Review Result | Trạng thái kiểm tra của cơ quan thuế. | Tùy chỉnh Xboss |
| Chi tiết kiểm tra của cơ quan thuế | Tax Review Detail | Chi tiết kết quả kiểm tra của cơ quan thuế. | Tùy chỉnh Xboss |
| Mô tả lỗi | Error Description | Mô tả các lỗi phát sinh. | Tùy chỉnh Xboss |
| Yêu cầu OCR | OCR Request | Liên kết với yêu cầu OCR hóa đơn. | Tùy chỉnh Xboss |
| PDF hóa đơn OCR | OCR Invoice PDF | Tệp PDF dùng cho quá trình OCR. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Order | Liên kết với đơn mua hàng. | Tùy chỉnh Xboss |
| Phiếu giao nhận / trả hàng | Receipts / Returns | Danh sách các phiếu giao nhận hoặc trả hàng. | Tùy chỉnh Xboss |
| Số phiếu giao nhận / trả hàng | Receipt / Return Count | Số lượng phiếu giao nhận hoặc trả hàng. | Tùy chỉnh Xboss |
| Lệch số tiền | Amount Mismatch | Cảnh báo khi có sự lệch lệch số tiền. | Tùy chỉnh Xboss |
| Nghi trùng hóa đơn | Suspected Duplicate Bill | Cảnh báo nghi ngờ trùng lặp hóa đơn. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái xử lý của hệ thống OCR. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Xác định thứ tự của chứng từ. | Tùy chỉnh Xboss |
| Loại chứng từ | Document Type | Phân loại loại chứng từ. | Tùy chỉnh Xboss |
| Có dòng chưa khớp | Has Unmatched Lines | Đánh dấu việc có dòng dữ liệu chưa khớp. | Tùy chỉnh Xboss |
| Số dòng chưa khớp | Unmatched Lines Count | - | Tùy chỉnh Xboss |
| Trạng thái khớp | Match Status | Xác định trạng thái khớp của các dòng dữ liệu. | Tùy chỉnh Xboss |
| Tiền trước thuế (tính từ các dòng) | Amount Untaxed (Computed From Lines) | Tính toán tổng tiền trước thuế từ các dòng dữ liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Dịch vụ hóa đơn điện tử, Dịch vụ hóa đơn điện tử, Đơn mua hàng (có lưu) | Luôn bắt buộc | Không sửa tay (tự tính hoặc tự lấy) |
| Dịch vụ hóa đơn điện tử | Hệ thống điền | - | - | Không sửa tay |
| Mã hóa đơn bên nhà cung cấp dịch vụ | Hệ thống điền | - | - | Không sửa tay |
| Ký hiệu | Hệ thống điền | - | - | Không sửa tay |
| Số hóa đơn | Hệ thống điền | - | - | Không sửa tay |
| Ngày hóa đơn | Hệ thống điền | - | - | Không sửa tay |
| Loại hóa đơn | Hệ thống điền | - | - | Không sửa tay |
| Số hóa đơn gốc | Hệ thống điền | - | - | Không sửa tay |
| Mã số thuế | Hệ thống điền | - | - | Không sửa tay |
| Nhà cung cấp / Nhà thầu | Hệ thống điền | - | - | Không sửa tay |
| Tiền tệ | Hệ thống điền | - | - | Không sửa tay |
| Tổng tiền chưa thuế | Hệ thống điền | - | - | Không sửa tay |
| Tổng tiền thuế | Hệ thống điền | - | - | Không sửa tay |
| Chiết khấu | Hệ thống điền | - | - | Không sửa tay |
| Tổng thành tiền | Hệ thống điền | - | - | Không sửa tay |
| Chi tiết hóa đơn | Người dùng nhập | - | - | Luôn sửa được |
| File PDF hóa đơn | Hệ thống điền | - | - | Không sửa tay |
| Đã xác nhận không có PDF | Hệ thống điền | - | - | Không sửa tay |
| Cảnh báo | Tự tính | tự tính từ Vendor Partner, Tổng tiền chưa thuế, Tiền tệ | - | Luôn sửa được |
| Hóa đơn | Hệ thống điền | - | - | Không sửa tay |
| Chi phí | Hệ thống điền | - | - | Không sửa tay |
| Hồ sơ thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Tình trạng đối soát | Hệ thống điền | mặc định Chưa đối soát | - | Không sửa tay |
| Chênh lệch | Hệ thống điền | - | - | Không sửa tay |
| Vendor Partner | Tự tính | tự tính từ Mã số thuế, Công ty | - | Luôn sửa được |
| Ký hiệu - Số hóa đơn | Tự tính | tự tính từ Ký hiệu, Số hóa đơn (có lưu) | - | Luôn sửa được |
| File XML hóa đơn | Người dùng nhập | - | - | Luôn sửa được |
| Mã của cơ quan thuế | Hệ thống điền | - | - | Không sửa tay |
| Ngày ký | Hệ thống điền | - | - | Không sửa tay |
| Ngày cơ quan thuế cấp mã | Hệ thống điền | - | - | Không sửa tay |
| Kết quả kiểm tra của cơ quan thuế | Hệ thống điền | - | - | Không sửa tay |
| Chi tiết kiểm tra của cơ quan thuế | Hệ thống điền | - | - | Không sửa tay |
| Mô tả lỗi | Hệ thống điền | - | - | Không sửa tay |
| Yêu cầu OCR | Hệ thống điền | - | - | Không sửa tay |
| PDF hóa đơn OCR | Hệ thống điền | - | - | Không sửa tay |
| Đơn mua hàng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Chờ kiểm tra hoặc Hóa đơn hoặc Số phiếu giao nhận / trả hàng |
| Phiếu giao nhận / trả hàng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số phiếu giao nhận / trả hàng | Tự tính | tự tính từ Phiếu giao nhận / trả hàng | - | Luôn sửa được |
| Lệch số tiền | Tự tính | tự tính từ Tổng tiền chưa thuế, Ký hiệu, Số hóa đơn, Vendor Partner | - | Luôn sửa được |
| Nghi trùng hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định Chờ kiểm tra | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Loại chứng từ | Người dùng nhập | mặc định Bill | - | Luôn sửa được |
| Có dòng chưa khớp | Tự tính | tự tính từ Tổng tiền chưa thuế, Ký hiệu, Số hóa đơn, Vendor Partner | - | Luôn sửa được |
| Số dòng chưa khớp | Tự tính | tự tính từ Tổng tiền chưa thuế, Ký hiệu, Số hóa đơn, Vendor Partner | - | Luôn sửa được |
| Trạng thái khớp | Tự tính | tự tính từ Tổng tiền chưa thuế, Ký hiệu, Số hóa đơn, Vendor Partner (có lưu) | - | Luôn sửa được |
| Tiền trước thuế (tính từ các dòng) | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |

### Trường lựa chọn

Giá trị của Loại hóa đơn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hóa đơn GTGT | Hóa đơn giá trị gia tăng |
| Hóa đơn thay thế | Hóa đơn thay thế |
| Hóa đơn điều chỉnh | Hóa đơn điều chỉnh |
| Hóa đơn đã bị thay thế | Hóa đơn đã bị thay thế |
| Hóa đơn đã bị điều chỉnh | Hóa đơn đã bị điều chỉnh |
| Hóa đơn bị hủy | Hóa đơn bị hủy |

Giá trị của Tình trạng đối soát:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa đối soát | Chưa đối soát |
| Khớp | Khớp |
| Lệch số tiền | Lệch số tiền |
| Chưa có hóa đơn trong sổ | Chưa có hóa đơn trong sổ |

Giá trị của Kết quả kiểm tra của cơ quan thuế:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hợp lệ | Hợp lệ |
| Cảnh báo | Cảnh báo |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chờ kiểm tra | Chường trình chờ kiểm tra |
| Đã duyệt | Đã duyệt |
| Đã xác nhận | - |
| Đã từ chối | Đã từ chối |

Giá trị của Trạng thái khớp:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khớp | Khớp |
| Dòng chưa khớp | Dòng chưa hàng khớp |
| Lệch số tiền | Lệch soát bị lặp |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]; tự tính từ Dịch vụ hóa đơn điện tử, Dịch vụ hóa đơn điện tử, Đơn mua hàng (có lưu)
- Tình trạng đối soát: mặc định Chưa đối soát
- Trạng thái: mặc định Chờ kiểm tra
- Thứ tự: mặc định 1
- Loại chứng từ: mặc định Bill

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty, Ký hiệu - Số hóa đơn, Trạng thái khớp, Tiền trước thuế (tính từ các dòng)

Khi bấm nút:
- Receive: ghi Trạng thái
- Approve: ghi Trạng thái
- Reject: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Match PO | luôn hiện | - | Tùy chỉnh Xboss | có |
| Receive | ẩn khi Trạng thái không thuộc (Đã duyệt, Đã xác nhận) | - | Tùy chỉnh Xboss | có |
| Create Bill | ẩn khi Hóa đơn hoặc Trạng thái không thuộc (Đã duyệt, Đã xác nhận) | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái khác Chờ kiểm tra | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi Trạng thái không thuộc (Chờ kiểm tra, Đã duyệt) | - | Tùy chỉnh Xboss | có |
| Reset to Review | ẩn khi Trạng thái khác Đã từ chối | - | Tùy chỉnh Xboss | có |
| action_view_pickings | luôn hiện | - | Tùy chỉnh Xboss | có |
| Auto Match Receipts (FIFO) | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Reject
- Kích hoạt: nút Reject trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Chờ kiểm tra, Đã duyệt). Thiếu thì hệ thống báo "Confirmed bills already have receipts or a Vendor Bill and cannot be rejected."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu hóa đơn đã ở trạng thái Đã duyệt thì báo lỗi và dừng xử lý.
  2. Hệ thống cập nhật Trạng thái thành Từ chối.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Bill
- Kích hoạt: nút Create Bill trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đã duyệt hoặc Khớp; không được có hóa đơn đã được tạo cho hóa đơn này; phải liên kết với Đơn mua hàng (PO); các dòng được chọn phải khớp với dòng trong Đơn mua hàng; loại hóa đơn phải là bình thường hoặc điều chỉnh; các dòng được chọn phải có số lượng xác nhận lớn hơn 0.
- Các bước xử lý:
  1. Kiểm tra trạng thái phê duyệt của hóa đơn.
  2. Kiểm tra xem hóa đơn đã có chứng từ liên quan chưa.
  3. Kiểm tra sự tồn tại của Đơn mua hàng liên kết.
  4. Lọc các dòng được chọn nhưng chưa khớp với dòng trong Đơn mua hàng.
  5. Kiểm tra loại hóa đơn (không cho phép loại điều chỉnh thay thế).
  6. Kiểm tra số lượng xác nhận của các dòng được chọn.
  7. Lấy thông tin đối tác từ Đơn mua hàng.
  8. Khởi tạo chứng từ với các thông tin: loại chứng từ là hóa đơn mua vào, đối tác, mã tham chiếu, số seri, ngày hóa đơn, loại tiền tệ, công ty và danh sách dòng hóa đơn.
- Dữ liệu tự lấy: các trường lấy từ cấu hình
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu chọn các dòng không khớp với Đơn mua hàng hoặc không có số lượng xác nhận.

#### Receive
- Kích hoạt: nút Receive trên Hóa đơn đầu vào
- Ai được chạy: [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Đã duyệt, Đã xác nhận). Thiếu thì hệ thống báo "This invoice is not linked to any Purchase Order (PO)."
- Các bước xử lý:
  1. Kiểm tra hóa đơn có liên kết với Đơn mua hàng (PO) hay không.
  2. Kiểm tra trạng thái hóa đơn phải thuộc (đã duyệt, đã xác nhận). Nếu không báo "You must approve this bill before receiving goods or creating receipts."
  3. Kiểm tra hóa đơn đã liên kết với phiếu nhập kho nào chưa. Nếu đã có báo "This bill is already linked to receipt(s) %s. Validate or cancel them instead of creating another one."
  4. Kiểm tra số lượng xác nhận của các dòng được chọn. Nếu thiếu báo "Enter the confirmed quantity (in the PO unit) of these selected line(s), or uncheck them:\n- %s"
  5. Kiểm tra các dòng được chọn có khớp với dòng đơn mua hàng nào không. Nếu không khớp báo "Cannot receive goods!\nThere are %d selected line(s) not matched with any PO line:\n- %s\n\nPlease select corresponding PO lines or uncheck (✓) to exclude before receiving."
  6. Kiểm tra nhà cung cấp có cấu hình vị trí kho hay không. Nếu không báo "Vendor has no stock location configured."
  7. Lọc các dòng sản phẩm lưu kho (loại trừ dòng dịch vụ) có chọn và có số lượng xác nhận lớn hơn 0.
  8. Cập nhật hoặc tạo phiếu nhập kho mới cho các số lượng xác nhận.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi giá trị; sinh phiếu nhập kho ở trạng thái [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Auto Match Receipts (FIFO)
- Kích hoạt: nút Auto Match Receipts (FIFO) trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Hóa đơn đầu vào phải được liên kết với Đơn mua hàng (PO). Nếu không có, hệ thống báo "This invoice is not linked to any Purchase Order (PO)."
Hóa đơn đầu vào phải có các dòng hóa đơn được chọn và có liên kết với dòng đơn mua hàng. Nếu không có, hệ thống báo "No matched PO lines to reconcile with receipts."
- Các bước xử lý:
  1. Hệ thống xác định các dòng hóa đơn cần đối soát dựa trên số lượng xác nhận hoặc số lượng của dòng hóa đơn.
  2. Hệ thống tìm kiếm các phiếu nhập kho có trạng thái Đã hoàn thành, thuộc cùng nhà cung cấp và cùng công ty.
  3. Hệ thống lọc các phiếu nhập có mã loại là Nhập hoặc Xuất.
  4. Hệ thống lọc các phiếu nhập có liên kết với các dòng đơn mua hàng trong hóa đơn hoặc chưa có hóa đơn đầu vào nào liên kết.
  5. Hệ thống duyệt qua danh sách các phiếu nhập theo thứ tự ngày hoàn thành tăng dần và ID tăng dần.
  6. Hệ thống kiểm tra và gán các phiếu nhập vào hóa đơn theo nguyên tắc Nhập trước Xuất trước (FIFO) cho đến khi đủ số lượng của các dòng đơn mua hàng.
  7. Hệ thống cập nhật các phiếu nhập đã khớp vào hóa đơn.
- Dữ liệu tự lấy: các dòng hóa đơn lấy từ danh sách dòng hóa đơn của hóa đơn hiện tại
- Kết quả: cập nhật trạng thái các phiếu nhập; ghi sổ theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Chờ kiểm tra. Hệ thống báo "Only bills under review can be approved." nếu không thỏa mãn.
- Các bước xử lý:
  1. Kiểm tra hóa đơn có thuộc trạng thái Chờ kiểm tra hay không.
  2. Kiểm tra các dòng được chọn có khớp với dòng đơn mua hay không. Nếu có dòng không khớp, hệ thống báo "Cannot approve bill [Số hóa đơn]! There are [Số lượng] selected line(s) not matched with any PO line: [Tên dòng] Please select corresponding PO lines or uncheck (✓) to exclude them if they are non-PO expenses."
  3. Kiểm tra số lượng đã xác nhận.
  4. Cập nhật Trạng thái thành đã duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phiếu nhập kho trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở danh sách các phiếu nhập kho liên kết với hóa đơn này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Review
- Kích hoạt: nút Reset to Review trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã từ chối.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái OCR thành Chưa đối soát.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái OCR đổi thành Chưa đối soát; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Match PO
- Kích hoạt: nút Match PO trên Hóa đơn đầu vào
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các dòng sản phẩm trên hóa đơn cần đối soát (không phải dòng hiển thị hoặc dòng phân đoạn).
  2. Hệ thống lấy danh sách các dòng đơn mua hàng (không phải dòng hiển thị).
  3. Hệ thống tìm kiếm các dòng đơn mua hàng khớp với mã sản phẩm trên hóa đơn.
  4. Các dòng khớp hoàn toàn được gán với điểm số 100.0.
  5. Đối với các dòng chưa khớp, hệ thống tính toán điểm số dựa trên mô tả và tên sản phẩm.
  6. Hệ thống lọc các ứng viên có điểm số đạt ngưỡng quy định.
  7. Hệ thống gán các dòng sản phẩm với đơn mua hàng có điểm số cao nhất và chưa được sử dụng.
  8. Hệ thống gán các dòng sản phẩm còn lại với các đơn mua hàng còn lại dựa trên điểm số giảm dần.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái hóa đơn thay đổi dựa trên kết quả đối soát (Khớp, Lệch số tiền, Chưa có hóa đơn trong sổ hoặc Chưa đối soát); bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Receive | "This invoice is not linked to any Purchase Order (PO)." | [?] |
| Bấm nút Receive | "You must approve this bill before receiving goods or creating receipts." | [?] |
| Bấm nút Receive | "This bill is already linked to receipt(s) %s. Validate or cancel them instead of creating another one." | [?] |
| Bấm nút Receive | "Cannot receive goods! There are %d selected line(s) not matched with any PO line: - %s  Please select corresponding PO lines or uncheck (✓) to exclude before receiving." | [?] |
| Bấm nút Receive | "Vendor has no stock location configured." | [?] |
| Bấm nút Receive | "Confirmed quantity (%s) for '%s' exceeds PO remaining quantity (%s)." | [?] |
| Bấm nút Create Bill | "You must approve this bill before creating a Vendor Bill." | [?] |
| Bấm nút Create Bill | "A Vendor Bill has already been created for this invoice: %s" | [?] |
| Bấm nút Create Bill | "This invoice is not linked to any Purchase Order (PO)." | [?] |
| Bấm nút Create Bill | "Cannot create Vendor Bill! There are %d selected line(s) not matched with any PO line: - %s  Please select corresponding PO lines or uncheck (✓) to exclude before creating the bill." | [?] |
| Bấm nút Create Bill | "No lines are selected to create a Vendor Bill." | [?] |
| Bấm nút Approve | "Only bills under review can be approved." | [?] |
| Bấm nút Approve | "Cannot approve bill %s! There are %d selected line(s) not matched with any PO line: - %s  Please select corresponding PO lines or uncheck (✓) to exclude them if they are non-PO expenses." | [?] |
| Bấm nút Reject | "Confirmed bills already have receipts or a Vendor Bill and cannot be rejected." | [?] |
| Bấm nút Auto Match Receipts (FIFO) | "This invoice is not linked to any Purchase Order (PO)." | [?] |
| Bấm nút Auto Match Receipts (FIFO) | "No matched PO lines to reconcile with receipts." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "This e-invoice has already been stored for this service." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Dịch vụ hóa đơn điện tử | Tất cả | Không sửa tay |
| Mã hóa đơn bên nhà cung cấp dịch vụ | Tất cả | Không sửa tay |
| Ký hiệu | Tất cả | Không sửa tay |
| Số hóa đơn | Tất cả | Không sửa tay |
| Ngày hóa đơn | Tất cả | Không sửa tay |
| Loại hóa đơn | Tất cả | Không sửa tay |
| Số hóa đơn gốc | Tất cả | Không sửa tay |
| Mã số thuế | Tất cả | Không sửa tay |
| Nhà cung cấp / Nhà thầu | Tất cả | Không sửa tay |
| Tiền tệ | Tất cả | Không sửa tay |
| Tổng tiền chưa thuế | Tất cả | Không sửa tay |
| Tổng tiền thuế | Tất cả | Không sửa tay |
| Chiết khấu | Tất cả | Không sửa tay |
| Tổng thành tiền | Tất cả | Không sửa tay |
| File PDF hóa đơn | Tất cả | Không sửa tay |
| Đã xác nhận không có PDF | Tất cả | Không sửa tay |
| Hóa đơn | Tất cả | Không sửa tay |
| Chi phí | Tất cả | Không sửa tay |
| Tình trạng đối soát | Tất cả | Không sửa tay |
| Chênh lệch | Tất cả | Không sửa tay |
| Mã của cơ quan thuế | Tất cả | Không sửa tay |
| Ngày ký | Tất cả | Không sửa tay |
| Ngày cơ quan thuế cấp mã | Tất cả | Không sửa tay |
| Kết quả kiểm tra của cơ quan thuế | Tất cả | Không sửa tay |
| Chi tiết kiểm tra của cơ quan thuế | Tất cả | Không sửa tay |
| Mô tả lỗi | Tất cả | Không sửa tay |
| Yêu cầu OCR | Tất cả | Không sửa tay |
| PDF hóa đơn OCR | Tất cả | Không sửa tay |
| Đơn mua hàng | Khác Chờ kiểm tra, Hóa đơn, Số phiếu giao nhận / trả hàng | Khóa |
| Phiếu giao nhận / trả hàng | Luôn khóa trên một số màn hình | Khóa |
| Tiền trước thuế (tính từ các dòng) | Luôn khóa trên một số màn hình | Khóa |

Chi tiết thêm/xóa:
- Hệ thống không cho phép thêm hoặc xóa dòng hóa đơn đối với người dùng thuộc nhóm mua hàng. [Code]

Xóa chứng từ:
- Hệ thống cho phép xóa chứng từ khi thực hiện lệnh xóa. [Code]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống không có hành động tự động.

Hệ thống không gửi email tự động.

Hệ thống không có tác động phụ.

Hệ thống không có theo dõi thay đổi cho các trường Đơn mua hàng và Trạng thái.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

#### Kho
Hệ thống cho phép tạo phiếu nhập kho từ Hóa đơn đầu vào khi thỏa mãn các điều kiện sau:
- Trạng thái của Hóa đơn đầu vào phải là Đã phê duyệt hoặc Đã xác nhận.
- Hóa đơn đầu vào chưa được liên kết với bất kỳ phiếu nhập kho nào đang ở trạng thái khác Đã hủy.
- Các dòng hàng hóa được chọn phải khớp với các dòng trong đơn mua hàng.

Khi thực hiện tạo phiếu nhập kho, hệ thống sẽ tạo mới Phiếu kho và Dịch chuyển kho dựa trên số lượng đã xác nhận.

> **Lưu ý:** Nếu chọn các dòng hàng không khớp với đơn mua hàng, hệ thống sẽ báo lỗi và yêu cầu chọn lại hoặc bỏ chọn trước khi nhận hàng.

#### Kế toán
Hệ thống hỗ trợ tạo các loại chứng từ kế toán từ Hóa đơn đầu vào:

Bút toán hoặc hóa đơn
Hệ thống cho phép tạo Bút toán hoặc hóa đơn từ Hóa đơn đầu vào với các điều kiện:
- Trạng thái của Hóa đơn đầu vào phải là Đã phê duyệt hoặc Đã xác nhận.
- Hóa đơn đầu vào chưa có Bút toán hoặc hóa đơn liên kết.
- Các dòng hàng hóa được chọn phải khớp với các dòng trong đơn mua hàng.
- Hóa đơn đầu vào phải thỏa mãn điều kiện về tính chất có thể lập hóa đơn.
- Số lượng hàng hóa được chọn phải là số lượng đã xác nhận.

Hệ thống tự động tạo Bút toán hoặc hóa đơn với loại chứng từ là Hóa đơn mua vào, gán cho đối tác từ đơn mua hàng và tự động phân bổ thuế.

Chứng từ khác
Hệ thống cho phép tạo các loại chứng từ sau:
- Chứng từ khác
- Chứng từ đảo

Bút toán hoặc hóa đơn (Kết hợp)
Hệ thống cho phép tạo Bút toán hoặc hóa đơn từ Hóa đơn đầu vào thông qua chức năng tạo hóa đơn mua hàng kết hợp.

#### Tệp đính kèm
Hệ thống cho phép tạo Tệp đính kèm từ Hóa đơn đầu vào.

Chưa xác định [?] các liên kết đến phân hệ Dự án và Lương.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | có | - | - |
| Billing Administrator | có | có | có | có |
| User | có | có | - | - |
| Administrator | có | có | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi để đảm bảo người dùng chỉ thấy dữ liệu thuộc công ty đang chọn. Quy tắc này áp dụng cho mọi người dùng. Hệ thống gộp quyền truy cập dựa trên nhóm người dùng, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi hóa đơn nhà cung cấp có trường công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng như nhập dữ liệu và tạo hóa đơn nhà cung cấp được thực hiện vượt phân quyền. Vai trò quản lý mua hàng có quyền đọc và ghi hóa đơn nhà cung cấp [Code]. Vai trò quản lý kế toán có quyền đọc, ghi, tạo và xóa hóa đơn nhà cung cấp [Code]. Vai trò người dùng mua hàng có quyền đọc và ghi hóa đơn nhà cung cấp [Code]. Vai trò người dùng kế toán có quyền đọc và ghi hóa đơn nhà cung cấp [Code]. Các quyền cụ thể của từng vai trò khác ngoài các quyền trên chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết hóa đơn | Danh sách dòng con của chứng từ | Dòng hóa đơn đầu vào |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-002 | Hệ thống sử dụng quyền hệ thống để cập nhật trạng thái đơn hàng sau khi nhập dữ liệu từ OCR, nhằm đảm bảo quy trình phê duyệt và khớp lệnh trước khi tạo hóa đơn. | Việc sử dụng quyền hệ thống ở đây là cần thiết để cập qua các bước kiểm tra của Odoo chuẩn nhằm đảm bảo tính toàn vẹn của dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
| HT-KT-003 | Hệ thống kiểm tra trạng thái phê duyệt của hóa đơn OCR trước khi tạo hóa đơn nhà cung cấp. Hệ thống yêu cầu hóa đơn phải ở trạng thái phê duyệt hoặc xác nhận trước khi thực hiện hành động tạo hóa đơn. | Đảm bảo quy trình phê duyệt hóa đơn OCR trước khi ghi nhận hóa trình toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kiểm tra logic nghiệp vụ quan trọng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/vendor_inbound_bill.md](../../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
