---
title: Khoản Lãi
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.interest
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Khoản Lãi

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Khoản Lãi là chứng từ dùng để quản lý và tính toán các khoản lãi phát sinh từ các khoản vay.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới Khoản Lãi, xác nhận, hủy hoặc xuất hóa đơn tùy theo trạng thái và điều kiện hệ thống.
- [Trường và công thức chính](#công-thức-tính): Tổng tiền bằng Lãi suất hàng ngày nhân Thời lượng và Số tiền khoản vay.
- [Nút chính](#nút-bấm-và-chức-năng): Nút Xuất hóa đơn, Confirm, Cancel, Xem hóa đơn và nút tạo mới tự động.
- [Chặn chính](#quy-tắc-chặn): Hệ thống chặn trùng lặp thời gian, loại lãi suất không phù hợp và các trạng thái không hợp lệ.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khoản Lãi: Làm thế nào để đưa bản ghi về trạng thái dự thảo?
Cách hỏi khác: Đưa về dự thảo như thế nào?; Cách đưa bản ghi về trạng thái dự thảo?
Nhấn nút Set to Draft khi mở bản ghi Khoản Lãi ở trạng thái khác Đã hủy. Hệ thống sẽ đưa bản ghi về trạng thái dự thảo.
Xem mục Đưa về dự thảo.

#### Khoản Lãi: Làm thế nào để xác nhận một bản ghi Khoản Lãi?
Cách hỏi khác: Xác nhận khoản lãi như thế nào?; Cách xác nhận bản ghi?
Nhấn nút Confirm khi mở bản ghi Khoản Lãi ở trạng thái khác dự thảo. Hệ thống sẽ cập nhật trạng thái bản ghi và sinh chứng từ ở trạng trạng thái Xác nhận.
Xem mục Xác nhận.

#### Khoản Lãi: Làm thế nào để xem danh sách hóa đơn?
Cách hỏi khác: Xem hóa đơn như thế nào?; Cách xem hóa đơn?
Nhấn nút Xem hóa đơn khi mở bản ghi Khoản Lãi có SL Hóa đơn là 0. Hệ thống sẽ hiển thị danh sách hóa đơn hoặc mở giao diện biểu mẫu nếu chỉ có 1 hóa đơn.
Xem mục Xem hóa đơn.

#### Khoản Lãi: Tại sao không thể xác nhận bản ghi Khoản Lãi?
Cách hỏi khác: Tại sao không bấm được nút Confirm?; Lỗi không xác nhận được?
Hệ thống yêu cầu trạng thái giải ngân liên kết phải thuộc trạng thái Đã thanh toán hoặc Đã hoàn tiền và trạng thái của đơn hàng liên kết phải là Xác nhận. Nếu không thỏa mãn, hệ thống sẽ hiển thị thông báo lỗi tương ứng.
Xem mục Confirm.

#### Khoản Lãi: Tại sao không thể hủy bản ghi Khoản Lãi?
Cách hỏi khác: Tại sao không cho phép hủy?; Lỗi không hủy được?
Hệ thống yêu cầu bản ghi phải ở trạng thái không thuộc (confirmed, paid). Nếu bản ghi đang ở trạng thái Paid và có hóa đơn liên quan ở trạng thái Paid, bạn phải đặt lại tất cả hóa đơn liên quan về trạng thái Open trước khi hủy.
Xem mục Cancel.

#### Khoản Lãi: Tại sao không thể lưu thay đổi thời gian?
Cách hỏi khác: Tại sao không lưu được ngày?
Hệ thống không cho phép tạo hoặc sửa đổi Khoản Lãi nếu thời gian từ Ngày đến ngày trùng với một khoản lãi hiện có. Hệ thống sẽ hiển thị thông báo yêu cầu kiểm tra lại giá trị Ngày.
Xem mục Quy tắc chặn.

#### Khoản Lãi: Làm thế nào để tính Tổng tiền?
Cách hỏi khác: Cách tính tổng tiền?; Công thức tính tổng tiền?
Tổng tiền được tính bằng Lãi suất hàng ngày * Thời lượng * Số tiền khoản vay. Ví dụ: Nếu Số tiền khoản vay là 100.000.000, Lãi suất hàng ngày là 0,05 và Thời lượng là 30, thì Tổng tiền là 150.000.000.
Xem mục Công thức tính.

#### Khoản Lãi: Thời lượng được tính như thế nào?
Cách hỏi khác: Cách tính thời lượng; Thời lượng tính thế nào?
Thời lượng = Số ngày giữa Từ Ngày và Đến ngày + 1.
Ví dụ minh họa:
Từ Ngày: 01/01/2023
Đến ngày: 05/01/2023
Thời lượng: 5
Xem mục Công thức tính.

#### Khoản Lãi: Lãi suất hàng ngày lấy từ đâu?
Cách hỏi khác: Cách tính lãi suất hàng ngày; Lãi suất hàng ngày lấy từ đâu?
Hệ thống gọi hàm tính toán dựa trên Kiểu Lãi suất, Từ Ngày, Đến ngày và Các dòng Lãi suất thả nổi.
Nếu Kiểu Lãi suất là cố định, hệ thống lấy từ cấu hình của loại lãi suất.
Nếu Kiểu Lãi suất là thả nổi và có Các dòng Lãi suất thả nổi, hệ thống lấy từ dòng lãi suất tương ứng.
Ví dụ minh họa:
Kiểu Lãi suất: Cố định
Lãi suất cố định: 10%
Từ Ngày: 01/01/2023
Đến ngày: 31/01/2023
Lãi suất hàng ngày: 0,0032 (số liệu minh họa)
Xem mục Công thức tính.

#### Khoản Lãi: Chờ Xuất hoá đơn tính như thế nào?
Cách hỏi khác: Công thức tính chờ xuất hóa đơn; Chờ xuất hóa đơn tính thế nào?
Chờ Xuất hoá đơn = Tổng tiền - Đã Xuất hoá đơn.
Ví dụ minh họa:
Tổng tiền: 1.000.000
Đã Xuất hoá đơn: 800.000
Chờ Xuất hoá đơn: 200.000
Xem mục Công thức tính.

#### Khoản Lãi: Các trường nào có thể chỉnh sửa sau khi xác nhận?
Cách hỏi khác: Sau khi xác nhận có sửa được gì không?; Chỉnh sửa sau xác nhận
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Ai có quyền thực hiện các thao tác trên Khoản Lãi?
Cách hỏi khác: Phân quyền cho Khoản Lãi; Ai được làm?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Khoản Lãi: Hệ thống có ghi sổ sang phân hệ nào không?
Cách hỏi khác: Ghi sổ sang kế toán hay kho; Liên kết phân hệ khác
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Để bắt đầu sử dụng chức năng Khoản Lãi, người dùng cần thực hiện các thiết lập sau:

Danh mục cần khai báo
Người dùng cần khai báo các danh mục sau:
*   Kiểu Lãi suất
*   Các dòng Lãi suất thả nổi
*   Đối tác

Tham số cần bật
không có

Cách cấp số chứng từ
không có

Đường dẫn menu
không có

## Quy trình

Mức tin cậy: [Code]

Nháp -> Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã hủy | Cancel | - | Tình trạng không thuộc (confirmed, paid) |
| Tình trạng khác Đã hủy | Nháp | Set to Draft | - | - |
| Tình trạng khác draft | - | Confirm | - | - |
| Đã xuất đủ Hoá đơn hoặc Tình trạng khác confirmed | - | Tạo hóa đơn | - | - |
| SL Hóa đơn là 0 | - | Xem hóa đơn | - | - |

Chưa xác định [?] trạng thái cho các nút Confirm, Tạo hóa đơn, Xem hóa đơn và Set to Draft.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn mục Khoản Lãi và nhấn nút tạo mới.
2. Nhập các thông tin bắt buộc:
   - Kiểu Lãi suất
   - Từ Ngày
   - Đến ngày
3. Nhấn nút Lưu.
Kết quả: Hệ thống tạo mới bản ghi Khoản Lãi với các thông tin đã nhập.

### Xác nhận
1. Mở bản ghi Khoản Lãi ở trạng thái khác dự thảo.
2. Nhấn nút Confirm.
Kết quả: Hệ thống cập nhật trạng thái bản ghi.

### Hủy
1. Mở bản ghi Khoản Lãi ở trạng thái không thuộc (confirmed, paid).
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển bản ghi sang trạng thái Đã hủy.

### Đưa về dự thảo
1. Mở bản ghi Khoản Lãi ở trạng thái khác Đã hủy.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống đưa bản ghi về trạng thái dự thảo.

### Xuất hóa đơn
1. Mở bản ghi Khoản Lãi ở trạng thái Đã xuất đủ Hoá đơn hoặc Tình trạng khác confirmed.
2. Nhấn nút Xuất hóa đơn.
Kết quả: Hệ thống thực hiện nghiệp vụ xuất hóa đơn.

### Xem hóa đơn
1. Mở bản ghi Khoản Lãi có SL Hóa đơn là 0.
2. Nhấn nút Xem hóa đơn.
Kết quả: Hệ thống hiển thị danh sách hóa đơn.

## Kịch bản minh họa

Kịch bản này mô tả quá trình từ khi tạo mới một Khoản Lãi cho đến khi xác nhận thành công.

1. Khởi tạo: Người dùng tạo mới Khoản Lãi với các thông tin sau (số liệu minh họa):
    *   Số tiền khoản vay: 100.000.000
    *   Lãi suất hàng ngày: 0,05
    *   Từ Ngày: 01/01/2023
    *   Đến ngày: 31/01/2023
2. Hệ thống tự điền:
    *   Thời lượng: 5 (Tính từ 01/01/2023 đến 31/01/2023, tính cả ngày đầu và ngày cuối).
    *   Tổng tiền: 150.000.000 (Tính bằng Lãi suất hàng ngày * Thời lượng * Số tiền khoản vay).
3. Xác nhận: Người dùng nhấn nút Confirm.
    *   Hệ thống kiểm tra trạng thái giải ngân liên kết phải là Đã thanh toán hoặc Đã hoàn tiền và trạng thái đơn hàng liên kết phải là Xác nhận.
    *   Trạng thái Khoản Lãi chuyển sang Xác nhận.
    *   Hệ thống sinh chứng từ ở trạng thái Xác nhận.
    *   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản hủy Khoản Lãi

Kịch bản này mô tả quá trình hủy một Khoản Lãi đang ở trạng thái Dự thảo.

1. Khởi tạo: Người dùng tạo mới Khoản Lãi và để ở trạng thái Dự thảo.
2. Hủy bỏ: Người dùng nhấn nút Cancel.
3. Hệ thống xử lý:
    *   Hệ thống kiểm tra điều kiện trạng thái không thuộc (Xác nhận, Đã thanh toán).
    *   Hệ thống cập nhật trạng thái Khoản Lãi thành Đã hủy.
    *   Hệ thống sinh chứng từ ở trạng thái Đã hủy.
    *   Hệ thống thực hiện hủy các hóa đơn liên quan.
    *   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống chưa xác định [?] trạng thái cho các nút Confirm, Tạo hóa đơn, Xem hóa đơn và Set to Draft.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (16 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tình trạng | State | Hiển thị trạng thái hiện tại của bản ghi. | Tùy chỉnh Xboss |
| Kiểu Lãi suất | Interest Rate Type | Chọn loại lãi suất áp dụng cho khoản vay. | Tùy chỉnh Xboss |
| Kiểu Nội bộ | Internal Type | Phân loại nội bộ cho loại lãi suất. | Tùy chỉnh Xboss |
| Số tiền khoản vay | Loan Amount | Số tiền gốc của khoản vay. | Tùy chỉnh Xboss |
| Từ Ngày | Date From | Ngày bắt đầu tính lãi. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Ngày kết thúc tính lãi. | Tùy chỉnh Xboss |
| Thời lượng | Duration (days) | Số ngày tính lãi dựa trên loại lãi suất. | Tùy chỉnh Xboss |
| Lãi suất hàng ngày | Daily Rate | Lãi suất áp dụng cho mỗi ngày. | Tùy chỉnh Xboss |
| Các dòng Lãi suất thả nổi | Floating Rate Line | Liên kết với các dòng lãi suất thả nổi. | Tùy chỉnh Xboss |
| Tổng tiền | Amount | Tổng tiền lãi được tính toán tự động. | Tùy chỉnh Xboss |
| Đã Xuất hoá đơn | Invoiced Amount | Số tiền lãi đã xuất hóa đơn. | Tùy chỉnh Xboss |
| Chờ Xuất hoá đơn | To Invoice Amount | Số tiền lãi còn chờ xuất hóa đơn. | Tùy chỉnh Xboss |
| Đã xuất đủ Hoá đơn | Fully Invoiced | Đánh dấu đã xuất hóa đơn đầy đủ. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | Danh sách các hóa đơn liên quan. | Tùy chỉnh Xboss |
| SL Hóa đơn | Invoices Count | Số lượng hóa đơn đã phát hành. | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác liên quan đến khoản vay. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tình trạng | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu Lãi suất | Tự tính | tự tính từ Đến ngày (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác draft |
| Kiểu Nội bộ | Tự lấy | lấy từ Kiểu Lãi suất | - | Luôn sửa được |
| Số tiền khoản vay | Người dùng nhập | - | - | Khóa khi Tình trạng khác draft |
| Từ Ngày | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác draft |
| Đến ngày | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác draft |
| Thời lượng | Tự tính | tự tính từ Từ Ngày, Đến ngày, Kiểu Lãi suất (có lưu) | - | Luôn sửa được |
| Lãi suất hàng ngày | Tự tính | tự tính từ Từ Ngày, Đến ngày, Kiểu Lãi suất, Các dòng Lãi suất thả nổi (có lưu) | - | Luôn sửa được |
| Các dòng Lãi suất thả nổi | Tự tính | tự tính từ Từ Ngày, Đến ngày, Kiểu Lãi suất (có lưu) | Khi Kiểu Nội bộ là floating | Luôn sửa được |
| Tổng tiền | Tự tính | tự tính từ Số tiền khoản vay, Lãi suất hàng ngày, Thời lượng (có lưu) | - | Luôn sửa được |
| Đã Xuất hoá đơn | Người dùng nhập | - | - | Luôn sửa được |
| Chờ Xuất hoá đơn | Tự tính | tự tính từ Tổng tiền, Đã Xuất hoá đơn (có lưu) | - | Luôn sửa được |
| Đã xuất đủ Hoá đơn | Tự tính | tự tính từ Chờ Xuất hoá đơn (có lưu) | - | Luôn sửa được |
| Hoá đơn | Người dùng nhập | - | - | Luôn sửa được |
| SL Hóa đơn | Tự tính | tự tính từ Hoá đơn | - | Luôn sửa được |
| Đối tác | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã hủy | - |

## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Kiểu Lãi suất, Thời lượng, Lãi suất hàng ngày, Các dòng Lãi suất thả nổi, Tổng tiền, Chờ Xuất hoá đơn, Đã xuất đủ Hoá đơn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Tình trạng khác Đã hủy | - | - | có |
| action_invoice | ẩn khi Đã xuất đủ Hoá đơn hoặc Tình trạng khác confirmed | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc (confirmed, paid) | - | Tùy chỉnh Xboss | có |
| action_view_invoices | ẩn khi SL Hóa đơn là 0 | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xuất hóa đơn trên Khoản Lãi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Khoản Lãi phải có dòng chưa được xuất hóa đơn hoàn toàn. Nếu không có dòng nào thỏa mãn, hệ thống báo "No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views..."
- Các bước xử lý:
  1. Hệ thống lọc các dòng chưa được xuất hóa đơn hoàn toàn.
  2. Hệ thống mở cửa sổ hướng dẫn xuất hóa đơn với dữ liệu các dòng chưa xuất hóa đơn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Khoản Lãi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Dự thảo.
- Các bước xử lý:
  1. Kiểm tra trạng thái giải ngân liên kết với Khoản Lãi phải thuộc trạng thái Đã thanh toán hoặc Đã hoàn tiền. Nếu không thỏa mãn, hệ thống báo "You may not be able to confirm an interest if its associated disbursement is neither in Paid state nor in Refunded state."
  2. Kiểm tra trạng thái của đơn hàng liên kết với Khoản Lãi phải là Xác nhận. Nếu không thỏa mãn, hệ thống báo "You may not be able to confirm the interest '%s' while its contract (Ref.: %s) is not in Confirmed state."
  3. Thực thi các bước xác nhận mặc định của hệ thống.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái Khoản Lãi chuyển sang Xác nhận; sinh chứng từ ở trạng thái Xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Khoản Lãi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc (confirmed, paid). Thiếu thì hệ thống báo "You may be able to cancel a Loan Interest which is either in Confirmed or Paid state only"
- Các bước xử lý:
  1. Kiểm tra nếu trạng thái là Paid và có hóa đơn liên quan ở trạng thái Paid, hệ thống báo "You must reset all the related invoices to the Open state before you can cancel the Loan Interest."
  2. Kiểm tra nếu trạng thái không thuộc (confirmed, paid), hệ thống báo "You may be able to cancel a Loan Interest which is either in Confirmed or Paid state only"
  3. Cập nhật trạng thái của Khoản Lãi thành Đã hủy
  4. Thực hiện hủy các hóa đơn liên quan
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã hủy; sinh chứng từ ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem hóa đơn trên Khoản Lãi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Hóa đơn là 0
- Các bước xử lý:
  1. Hệ thống xác định số lượng hóa đơn liên quan
  2. Nếu số lượng hóa đơn lớn hơn 1, hệ thống mở cửa sổ hiển thị danh sách hóa đơn với bộ lọc theo danh sách ID hóa đơn hiện có
  3. Nếu số lượng hóa đơn bằng 1, hệ thống mở giao diện biểu mẫu của hóa đơn đó
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự cho trường Tên
  2. Hệ thống thực hiện tạo mới chứng từ
- Dữ liệu tự lấy: Tên lấy từ hàm lấy số thứ tự
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Tổng tiền
*   Công thức: Tổng tiền = Lãi suất hàng ngày * Thời lượng * Số tiền khoản vay.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Nếu không có Từ Ngày, Đến ngày hoặc Kiểu Lãi suất, Thời lượng sẽ bằng 0.
    *   Nếu Số tiền khoản vay bằng 0, Tổng tiền bằng 0.
*   Ví dụ minh họa:
    *   Số tiền khoản vay: 100.000.000
    *   Lãi suất hàng ngày: 0,05
    *   Thời lượng: 30
    *   Tổng tiền: 150.000.000

Lãi suất hàng ngày
*   Công thức: Hệ thống gọi hàm tính toán dựa trên Kiểu Lãi suất, Từ Ngày, Đến ngày và Các dòng Lãi suất thả nổi.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Nếu không có Kiểu Lãi suất, Từ Ngày hoặc Đến ngày, Lãi suất hàng ngày bằng 0.
    *   Nếu Kiểu Lãi suất là cố định, hệ thống lấy từ cấu hình của loại lãi suất.
    *   Nếu Kiểu Lãi suất là thả nổi và có Các dòng Lãi suất thả nổi, hệ thống lấy từ dòng lãi suất tương ứng.
*   Ví dụ minh họa:
    *   Kiểu Lãi suất: Cố định
    *   Lãi suất cố định: 10%
    *   Từ Ngày: 01/01/2023
    *   Đến ngày: 31/01/2023
    *   Lãi suất hàng ngày: 0,0032 (số liệu minh họa)

Thời lượng
*   Công thức: Thời lượng = Số ngày giữa Từ Ngày và Đến ngày + 1.
*   Làm tròn: Không có.
*   Ngày: Tính cả ngày đầu và ngày cuối.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Nếu không có Từ Ngày, Đến ngày hoặc Kiểu Lãi suất, Thời lượng bằng 0.
    *   Nếu Thời lượng lớn hơn số ngày trong năm, hệ thống giới hạn bằng số ngày trong năm.
    *   Nếu Kiểu Lãi suất là theo tháng, chu kỳ lãi suất là hàng tháng và Thời lượng lớn hơn số ngày trong tháng, hệ thống giới hạn bằng số ngày trong tháng.
*   Ví dụ minh họa:
    *   Từ Ngày: 01/01/2023
    *   Đến ngày: 05/01/2023
    *   Thời lượng: 5

Đã xuất đủ Hoá đơn
*   Công thức: Nếu Chờ Xuất hoá đơn bằng 0 thì Đã xuất đủ Hoá đơn là True.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Trạng thái không phải là 'Nháp' hoặc 'Hủy', nếu Chờ Xuất hoá đơn bằng 0 thì hệ thống xác định là đã xuất đủ.
*   Ví dụ minh họa:
    *   Chờ Xuất hoá đơn: 0
    *   Trạng thái: Đã xác nhận
    *   Đã xuất đủ Hoá đơn: True

SL Hoá đơn
*   Công thức: Đếm số lượng bản ghi trong danh sách Hoá đơn.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Nếu không có Hoá đơn, SL Hoá đơn bằng 0.
*   Ví dụ minh họa:
    *   Số lượng bản ghi Hoá đơn: 2
    *   SL Hoá đơn: 2

Chờ Xuất hoá đơn
*   Công thức: Chờ Xuất hoá đơn = Tổng tiền - Đã Xuất hoá đơn.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Chưa xác định [?].
*   Ví dụ minh họa:
    *   Tổng tiền: 1.000.000
    *   Đã Xuất hoá đơn: 800.000
    *   Chờ Xuất hoá đơn: 200.000

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Từ Ngày, Đến ngày, Disbursement id | "You may not be able to create a Loan Interest for the period from %s to %s that overlaps the existing interest %s (Date From: %s; Date To: %s). Please review the values for Date From and Date To" | [?] |
| Lưu thay đổi Kiểu Lãi suất, Các dòng Lãi suất thả nổi | "Rate type '%s' is not a floating rate type. The interest line should not associate with a floating rate line." | [?] |
| Bấm nút Confirm | "You may not be able to confirm an interest if its associated disbursement is neither in Paid state nor in Refunded state." | [?] |
| Bấm nút Confirm | "You may not be able to confirm the interest '%s' while its contract (Ref.: %s) is not in Confirmed state." | [?] |
| Bấm nút action_invoice | "No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views..." | [?] |
| Bấm nút Cancel | "You may be able to cancel a Loan Interest which is either in Confirmed or Paid state only" | [?] |
| Bấm nút Cancel | "You must reset all the related invoices to the Open state before you can cancel the Loan Interest." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Date From must not be later than Date To!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Kiểu Lãi suất | Khác dự thảo | Khóa |
| Số tiền khoản vay | Khác dự thảo | Khóa |
| Từ Ngày | Khác dự thảo | Khóa |
| Đến ngày | Khác dự thảo | Khóa |

Các trường Kiểu Lãi suất, Số tiền khoản vay, Từ Ngày và Đến ngày chỉ cho phép chỉnh sửa khi chứng từ ở trạng thái dự thảo.

Hệ thống chưa xác định [?] điều kiện xóa chứng từ.

> **Lưu ý:** Khi tạo mới hoặc chỉnh sửa, hệ thống kiểm tra sự trùng lặp thời gian. Nếu thời gian từ Ngày đến ngày trùng với một khoản lãi hiện có, hệ thống hiển thị thông báo yêu cầu kiểm tra lại giá trị Từ Ngày và Đến ngày.

> **Quan trọng:** Hệ thống kiểm tra loại lãi suất. Nếu loại lãi suất không phải là loại lãi suất thả nổi, hệ thống không cho phép gán dòng lãi với dòng lãi thả nổi.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-099 | Hệ thống hiển thị danh sách hóa đơn khi có nhiều hóa đơn liên quan, và hiển thị hóa đơn đơn lẻ khi chỉ có một hóa đơn liên quan. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_interest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này giúp cải thiện trải nghiệm người dùng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_interest.md](../../_tech/ke_toan_tai_chinh/abstract_loan_interest.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
