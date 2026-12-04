---
title: abstract.loan.payment
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.payment
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# abstract.loan.payment

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo đến Khớp đến Đã vào sổ hoặc Huỷ
- [Trường và công thức chính](#công-thức-tính): Tiền tệ dựa trên Sổ Nhật ký Thanh toán, Công ty và hệ thống
- [Nút chính](#nút-bấm-và-chức-năng): Post, Set to Draft, Cancel
- [Chặn chính](#quy-tắc-chặn): Số tiền phải dương, sổ nhật ký phải tương thích công ty, trạng thái phải đúng khi thực hiện hành động
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### abstract.loan.payment: Chứng từ thanh toán: Tại sao không thể bấm nút Set to Draft?
Cách hỏi khác: Lỗi khi bấm Set to Draft; Tại sao không cho chuyển về Dự thảo?
Hệ thống báo lỗi "You can not set payment as Draft while its state is not Cancelled" nếu trạng thái hiện tại của chứng từ không phải là Huỷ. Hệ thống dừng xử lý nếu điều kiện này không thỏa mãn. Xem mục Set to Draft.

#### abstract.loan.payment: Chứng từ thanh toán: Làm thế nào để hủy một chứng từ thanh toán?
Cách hỏi khác: Cách hủy thanh toán; Hủy chứng từ như thế nào?
Người dùng chọn chứng từ có trạng thái không thuộc (Khớp, Đã vào sổ) và nhấn nút Cancel. Hệ thống đưa bút toán liên quan về trạng thái Dự thảo, hủy và xóa bút toán liên quan trước khi cập nhật trạng thái thành Huỷ. Xem mục Cancel.

#### abstract.loan.payment: Chứng từ thanh toán: Tại sao hệ thống báo lỗi khi bấm nút Cancel?
Cách hỏi khác: Lỗi khi bấm Cancel; Tại sao không cho hủy?
Hệ thống báo lỗi "You may not be able to cancel the payment '%s' while its state is neither Matched nor Posted." nếu trạng thái hiện tại của chứng từ không phải là Khớp hoặc Đã vào sổ. Xem mục Cancel.

#### abstract.loan.payment: Chứng từ thanh toán: Nút Post có tác dụng gì?
Cách hỏi khác: Bấm nút Post thì hệ thống làm gì?; Chức năng của nút Post?
Hệ thống kiểm tra sự khớp đúng của số tiền, xác định loại thanh toán dựa trên loại đối tác và loại hợp đồng, sau đó tạo chứng từ thanh toán và thực hiện ghi sổ. Hệ thống cập nhật mã định danh, tên và chuyển trạng thái chứng từ hiện tại thành Đã vào sổ. Xem mục Post.

#### abstract.loan.payment: Chứng từ thanh toán: Tại sao không thể lưu thay đổi cho Tổng thanh toán?
Cách hỏi khác: Lỗi khi lưu Tổng thanh toán; Tại sao không cho sửa số tiền?
Hệ thống báo lỗi "The payment amount must be strictly positive." vì hệ thống kiểm tra số tiền thanh toán phải là số dương. Xem mục Quy tắc chặn.

#### abstract.loan.payment: Chứng từ thanh toán: Tại sao không thể lưu thay đổi cho Sổ Nhật ký Thanh toán hoặc Công ty?
Cách hỏi khác: Lỗi khi chọn Sổ Nhật ký; Tại sao không cho đổi Công ty?
Hệ thống báo lỗi "%(journal)s is not compatible with %(company)s." vì hệ thống kiểm tra sổ nhật ký phải tương thích với công ty. Xem mục Quy tắc chặn.

#### abstract.loan.payment: Chứng từ thanh toán: Làm thế nào để xóa một chứng từ thanh toán?
Cách hỏi khác: Cách xóa chứng từ; Xóa thanh toán như thế nào?
Người dùng chỉ có thể xóa chứng từ khi chứng từ đang ở trạng thái Dự thảo. Nếu không ở trạng thái Dự thảo, hệ thống báo lỗi "You may not be able to delete the payment '%s' while its state is not Draft". Xem mục Sửa và xóa theo trạng thái.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Hệ thống xác định Kiểu Phương thức Thanh toán như thế nào?
Cách hỏi khác: Cách lấy Kiểu Phương thức Thanh toán?; Quy tắc chọn kiểu thanh toán?
Hệ thống xác định Kiểu Phương thức Thanh toán dựa trên danh sách Phương thức thanh toán hiện có. Nếu có Phương thức thanh toán hiện có, hệ thống lấy Phương thức Thanh toán đầu tiên trong danh sách. Nếu không có Phương thức thanh toán hiện có, hệ thống kiểm tra dòng thanh toán dựa trên loại giao dịch (Nhập hoặc Xuất) của Sổ Nhật ký Thanh toán và lấy Phương thức Thanh toán đầu tiên.
Xem mục Công thức tính.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Trường Tiền tệ và Ngày thanh toán tự động điền giá trị gì khi tạo mới?
Cách hỏi khác: Khi tạo mới Tiền tệ và Ngày thanh toán là gì?; Giá trị mặc định khi tạo mới?
Tiền tệ mặc định tính lúc tạo mới từ Sổ Nhật ký Thanh toán, Công ty (có lưu). Ngày thanh toán mặc định là ngày hiện tại (fields.Date.context_today).
Xem mục Giá trị tự động điền.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Hệ thống xác định trạng thái Ẩn Phương thức Thanh toán dựa trên điều kiện nào?
Cách hỏi khác: Làm sao biết Phương thức Thanh toán bị ẩn?; Quy tắc ẩn phương thức thanh toán?
Hệ thống xác định dựa trên loại giao dịch và cấu hình của Sổ Nhật ký Thanh toán. Nếu không chọn Sổ Nhật ký Thanh toán, hệ thống mặc định hiển thị trạng thái Ẩn Phương thức Thanh toán là Đúng. Nếu loại giao dịch là Nhập, hệ thống kiểm tra các Phương thức Thanh toán thuộc dòng thanh toán nhập của Sổ Nhật ký Thanh toán. Nếu loại giao dịch không phải Nhập, hệ thống kiểm tra các Phương thức Thanh toán thuộc dòng thanh toán xuất của Sổ Nhật ký Thanh toán. Nếu mã của Phương thức Thanh toán đầu tiên trong danh sách kiểm tra là "thủ công", hệ thống xác định trạng thái Ẩn Phương thức Thanh toán là Đúng.
Xem mục Công thức tính.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Nút Post thực hiện những nghiệp vụ gì?
Cách hỏi khác: Bấm nút Post thì hệ thống làm gì?; Quy trình xử lý khi bấm Post?
Hệ thống so sánh số tiền trên chứng từ với số tiền khớp. Nếu không khớp hoàn toàn, hệ thống báo "Payments that are not fully matched may not be able to get posted." Hệ thống xác định loại đối tác và loại hợp đồng để xác định loại thanh toán. Hệ thống tạo chứng từ thanh toán dựa trên loại đối tác, loại thanh toán và đơn hàng vay tương ứng. Hệ thống thực hiện ghi sổ cho chứng từ thanh toán vừa tạo. Hệ thống cập nhật mã định danh và tên của chứng từ thanh toán vào chứng từ hiện tại. Hệ thống cập nhật trạng thái chứng từ hiện tại thành Đã vào sổ.
Xem mục Nút bấm và chức năng.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Người dùng có thể sửa hoặc xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Trạng thái nào cho phép sửa/xóa?; Khi nào được sửa chứng từ?
Người dùng có thể thêm hoặc sửa chứng từ khi ở trạng thái Dự thảo. Người dùng có thể xóa chứng từ khi ở trạng thái Dự thảo.
Xem mục Sửa và xóa theo trạng thái.

#### abstract.loan.payment: Sổ Nhật ký Thanh toán: Hệ thống báo lỗi gì khi bấm nút Set to Draft nếu trạng thái không phải là Huỷ?
Cách hỏi khác: Lỗi khi Set to Draft là gì?; Tại sao không Set to Draft được?
Hệ thống báo lỗi "You can not set payment as Draft while its state is not Cancelled" và dừng xử lý.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.

Các danh mục cần khai báo trước:
*   Kiểu Phương thức Thanh toán
*   Đối tác
*   Tiền tệ
*   Sổ Nhật ký Thanh toán
*   Công ty
*   Bút toán sổ nhật ký

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Dự thảo -> Khớp -> Đã vào sổ / Huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Dự thảo | Set to Draft | - | Tình trạng khác Huỷ |
| Dự thảo | Khớp | - | - | Chưa xác định [?] |
| Khớp | Đã vào sổ | Post | - | Tình trạng không thuộc (Dự thảo, Khớp) |
| Dự thảo | Huỷ | Cancel | - | Tình trạng không thuộc (Khớp, Đã vào sổ) |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn loại chứng từ thanh toán.
2. Nhập các thông tin bắt buộc:
    - Kiểu thanh toán
    - Kiểu Đối tác
    - Tổng thanh toán
    - Tiền tệ
    - Ngày thanh toán
    - Sổ Nhật ký Thanh toán
3. Nhấn nút Post để hoàn tất.
Kết quả: Chứng từ được chuyển sang trạng thái sau khi bấm nút Post.

### Hủy
1. Chọn chứng từ có trạng thái không thuộc (Khớp, Đã vào sổ).
2. Nhấn nút Cancel.
Kết quả: Chứng từ chuyển sang trạng thái Huỷ.

### Set to Draft
1. Chọn chứng từ có trạng thái khác Huỷ.
2. Nhấn nút Set to Draft.
Kết quả: Chứng từ chuyển về trạng thái Dự thảo.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản thanh toán và ghi sổ

Kịch bản này mô tả quy trình từ lúc tạo thanh toán đến khi hoàn tất ghi sổ cho một khoản vay.

1. Người dùng tạo chứng từ thanh toán với trạng thái Dự thảo.
2. Người dùng thực hiện thao tác Khớp chứng từ. (Trạng thái chuyển sang Khớp - chưa xác định [?]).
3. Người dùng nhấn nút Post để ghi sổ.
4. Hệ thống kiểm tra số tiền trên chứng từ và số tiền khớp. Giả sử số tiền khớp hoàn toàn.
5. Hệ thống xác định loại đối tác và loại hợp đồng để xác định loại thanh toán:
   - Ví dụ: Đối tác là khách hàng (customer) và có liên kết với khoản hoàn trả cho (lend refund), hệ thống xác định loại thanh toán là inbound (nhận tiền).
6. Hệ thống tạo chứng từ thanh toán dựa trên loại đối tác, loại thanh toán và đơn hàng vay tương ứng.
7. Hệ thống thực hiện ghi sổ cho chứng từ thanh toán vừa tạo.
8. Hệ thống cập nhật mã định danh và tên của chứng từ thanh toán vào chứng từ hiện tại.
9. Hệ thống cập nhật trạng thái chứng từ hiện tại thành Đã vào sổ.
10. Hệ thống sinh chứng từ thanh toán ở trạng thái Đã vào sổ.

Kết quả:
- Trạng thái chứng từ chuyển thành Đã vào sổ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản hủy thanh toán

Kịch bản này mô tả quy trình hủy một chứng từ thanh toán khi đang ở trạng thái Khớp.

1. Người dùng nhấn nút Cancel trên chứng từ đang ở trạng thái Khớp.
2. Hệ thống kiểm tra trạng thái của thanh toán.
3. Hệ thống đưa bút toán liên quan về trạng thái Dự thảo.
4. Hệ thống huỷ bút toán liên quan.
5. Hệ thống xóa bút toán liên quan với tùy chọn xóa cưỡng bức.
6. Hệ thống cập nhật trạng thái thanh toán thành Huỷ.

Kết quả:
- Trạng thái chứng từ chuyển thành Huỷ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống chỉ cho phép thực hiện nút **Cancel** khi chứng từ không ở trạng thái **Khớp** hoặc **Đã vào sổ**.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (16 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tham chiếu | Ref. | Dùng để định danh và tham chiếu chứng từ. | Tùy chỉnh Xboss |
| Tình trạng | Status | Theo dõi trạng thái của chứng từ. | Tùy chỉnh Xboss |
| Kiểu thanh toán | Payment Type | Xác định loại hình thanh toán. | Tùy chỉnh Xboss |
| Kiểu Phương thức Thanh toán | Payment Method Type | Chọn phương thức thanh toán cụ thể. | Tùy chỉnh Xboss |
| Mã | Payment Method Code | Dùng để điều chỉnh giao diện theo kiểu thanh toán. | Tùy chỉnh Xboss |
| Kiểu Đối tác | Partner Type | Phân loại đối tác là bên cho vay hay bên vay. | Tùy chỉnh Xboss |
| Đối tác | Partner | Đối tác liên quan đến giao dịch. | Tùy chỉnh Xboss |
| Tổng thanh toán | Payment Amount | Ghi nhận số tiền thanh toán. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn đơn vị tiền tệ cho giao dịch. | Tùy chỉnh Xboss |
| Ngày thanh toán | Payment Date | Ngày thực hiện giao dịch thanh toán. | Tùy chỉnh Xboss |
| Ghi nhớ | Memo | Ghi lại thông tin bổ sung hoặc ghi chú. | Tùy chỉnh Xboss |
| Sổ Nhật ký Thanh toán | Payment Journal | Chọn sổ nhật ký để ghi nhận thanh toán. | Tùy chỉnh Xboss |
| Công ty | Company | Xác định công ty quản lý giao dịch. | Tùy chỉnh Xboss |
| Ẩn Phương thức Thanh toán | Hide Payment Method | Ẩn phương thức thanh toán khi chỉ có một lựa chọn. | Tùy chỉnh Xboss |
| Bút toán sổ nhật ký | Journal Entry | Liên kết với bút toán sổ nhật ký. | Tùy chỉnh Xboss |
| Phương thức thanh toán hiện có | Available Payment Methods | Danh sách phương thức thanh toán khả dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tham chiếu | Hệ thống điền | mặc định Draft Payment | - | Không sửa tay |
| Tình trạng | Hệ thống điền | mặc định Dự thảo | - | Không sửa tay |
| Kiểu thanh toán | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Kiểu Phương thức Thanh toán | Tự tính | tự tính từ Phương thức thanh toán hiện có, Kiểu thanh toán, Sổ Nhật ký Thanh toán (có lưu) | - | Khóa khi Tình trạng khác Dự thảo |
| Mã | Tự lấy | lấy từ Kiểu Phương thức Thanh toán | - | Luôn sửa được |
| Kiểu Đối tác | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Đối tác | Người dùng nhập | - | Khi Kiểu thanh toán thuộc (Thu Tiền, Chi Tiền) | Khóa khi Tình trạng khác Dự thảo |
| Tổng thanh toán | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Tiền tệ | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Sổ Nhật ký Thanh toán, Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Ngày thanh toán | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ghi nhớ | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Sổ Nhật ký Thanh toán | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Công ty | Người dùng nhập | - | - | Luôn sửa được |
| Ẩn Phương thức Thanh toán | Tự tính | tự tính từ Kiểu thanh toán, Sổ Nhật ký Thanh toán | - | Luôn sửa được |
| Bút toán sổ nhật ký | Hệ thống điền | - | - | Không sửa tay |
| Phương thức thanh toán hiện có | Tự tính | tự tính từ Sổ Nhật ký Thanh toán, Kiểu thanh toán | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ dự thảo |
| Khớp | Chứng từ đã được đối soát |
| Đã vào sổ | Chứng từ đã được ghi sổ |
| Huỷ | Chứng từ đã bị hủy |

Giá trị của Kiểu thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chi Tiền | - |
| Thu Tiền | - |

Giá trị của Kiểu Đối tác:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Người cho vay | - |
| Người vay | - |

## Giá trị tự động điền

Lúc tạo mới:
- Tham chiếu: mặc định Draft Payment
- Tình trạng: mặc định Dự thảo
- Tiền tệ: mặc định tính lúc tạo mới [Code]; tự tính từ Sổ Nhật ký Thanh toán, Công ty (có lưu)
- Ngày thanh toán: mặc định fields.Date.context_today

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tiền tệ, Kiểu Phương thức Thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Set to Draft | ẩn khi Tình trạng khác Huỷ | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc (Khớp, Đã vào sổ) | - | Tùy chỉnh Xboss | có |
| Post | ẩn khi Tình trạng không thuộc (Dự thảo, Khớp) | - | Tùy chỉnh Xboss | có |

#### Post
- Kích hoạt: nút Post trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc (Dự thảo, Khớp)
- Các bước xử lý:
  1. Hệ thống so sánh số tiền trên chứng từ với số tiền khớp. Nếu không khớp hoàn toàn, hệ thống báo "Payments that are not fully matched may not be able to get posted."
  2. Hệ thống xác định loại đối tác và loại hợp đồng để xác định loại thanh toán:
     - Nếu là nhà cung cấp (supplier):
       - Nếu có liên kết với khoản vay nhận (borrow disbursement): loại thanh toán là inbound (nhận tiền).
       - Nếu có liên kết với khoản hoàn trả nhận (borrow refund): loại thanh toán là outbound (chi tiền).
     - Nếu là khách hàng (customer):
       - Nếu có liên kết với khoản cho vay (lend disbursement): loại thanh toán là outbound (chi tiền).
       - Nếu có liên kết với khoản hoàn trả cho (lend refund): loại thanh toán là inbound (nhận tiền).
  3. Hệ thống tạo chứng từ thanh toán dựa trên loại đối tác, loại thanh toán và đơn hàng vay tương ứng.
  4. Hệ thống thực hiện ghi sổ cho chứng từ thanh toán vừa tạo.
  5. Hệ thống cập nhật mã định danh và tên của chứng từ thanh toán vào chứng từ hiện tại.
  6. Hệ thống cập nhật trạng thái chứng từ hiện tại thành Đã vào sổ.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã vào sổ; sinh chứng từ thanh toán ở trạng thái Đã vào sổ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Huỷ. Thiếu thì hệ thống báo "You can not set payment as Draft while its state is not Cancelled"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của chứng từ.
  2. Nếu trạng thái không phải là Huỷ, hệ thống báo lỗi và dừng xử lý.
  3. Nếu trạng thái là Huỷ, hệ thống cập nhật trạng thái thành Dự thảo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc (Khớp, Đã vào sổ). Thiếu thì hệ thống báo "You may not be able to cancel the payment '%s' while its state is neither Matched nor Posted."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của thanh toán
  2. Hệ thống đưa bút toán liên quan về trạng thái Dự thảo
  3. Hệ thống huỷ bút toán liên quan
  4. Hệ thống xóa bút toán liên quan với tùy chọn xóa cưỡng bức
  5. Hệ thống cập nhật trạng thái thanh toán thành Huỷ
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Huỷ; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Tiền tệ
Hệ thống xác định Tiền tệ dựa trên thứ tự ưu tiên sau:
1. Tiền tệ của Sổ Nhật ký Thanh toán.
2. Tiền tệ của Công ty.
3. Tiền tệ của công ty hiện tại trên hệ thống.
[Code]

Ẩn Phương thức Thanh toán
Hệ thống xác định trạng thái Ẩn Phương thức Thanh toán dựa trên loại giao dịch và cấu hình của Sổ Nhật ký Thanh toán:
- Nếu không chọn Sổ Nhật ký Thanh toán, hệ thống mặc định hiển thị trạng thái Ẩn Phương thức Thanh toán là Đúng.
- Nếu loại giao dịch là Nhập, hệ thống kiểm tra các Phương thức Thanh toán thuộc dòng thanh toán nhập của Sổ Nhật ký Thanh toán.
- Nếu loại giao dịch không phải Nhập, hệ thống kiểm tra các Phương thức Thanh toán thuộc dòng thanh toán xuất của Sổ Nhật ký Thanh toán.
- Nếu mã của Phương thức Thanh toán đầu tiên trong danh sách kiểm tra là "thủ công", hệ thống xác định trạng thái Ẩn Phương thức Thanh toán là Đúng.
[Code]

Phương thức thanh toán hiện có
Hệ thống xác định Phương thức thanh toán hiện có dựa trên Sổ Nhật ký Thanh toán:
- Nếu Sổ Nhật ký Thanh toán có cấu hình các Phương thức Thanh toán cho phép, hệ thống lấy danh sách đó.
- Nếu không, hệ thống lấy tất cả các Phương thức Thanh toán có loại là Nhập.
[Code]

Kiểu Phương thức Thanh toán
Hệ thống xác định Kiểu Phương thức Thanh toán dựa trên danh sách Phương thức thanh toán hiện có:
- Nếu có Phương thức thanh toán hiện có, hệ thống lấy Phương thức Thanh toán đầu tiên trong danh sách.
- Nếu không có Phương thức thanh toán hiện có, hệ thống kiểm tra dòng thanh toán dựa trên loại giao dịch (Nhập hoặc Xuất) của Sổ Nhật ký Thanh toán và lấy Phương thức Thanh toán đầu tiên.
[Code]

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Tổng thanh toán | "The payment amount must be strictly positive." | [?] |
| Lưu thay đổi Sổ Nhật ký Thanh toán, Công ty | "%(journal)s is not compatible with %(company)s." | [?] |
| Lưu | "You may not be able to delete the payment '%s' while its state is not Draft" | [?] |
| Bấm nút Set to Draft | "You can not set payment as Draft while its state is not Cancelled" | [?] |
| Bấm nút Cancel | "You may not be able to cancel the payment '%s' while its state is neither Matched nor Posted." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Dự thảo | Khớp | Đã vào sổ | Huỷ |
| :--- | :--- | :--- | :--- | :--- |
| Tham chiếu | Cho phép | Không sửa tay | Không sửa tay | Không sửa tay |
| Tình trạng | Cho phép | Không sửa tay | Không sửa tay | Không sửa tay |
| Kiểu thanh toán | Cho phép | Khóa | Khóa | Khóa |
| Kiểu Phương thức Thanh toán | Cho phép | Khóa | Khóa | Khóa |
| Kiểu Đối tác | Cho phép | Khóa | Khóa | Khóa |
| Đối tác | Cho phép | Khóa | Khóa | Khóa |
| Tổng thanh toán | Cho phép | Khóa | Khóa | Khóa |
| Ngày thanh toán | Cho phép | Khóa | Khóa | Khóa |
| Ghi nhớ | Cho phép | Khóa | Khóa | Khóa |
| Sổ Nhật ký Thanh toán | Cho phép | Khóa | Khóa | Khóa |
| Bút toán sổ nhật ký | Cho phép | Không sửa tay | Không sửa tay | Không sửa tay |

Người dùng có thể thêm hoặc sửa chứng từ khi ở trạng thái Dự thảo.

Người dùng có thể xóa chứng từ khi ở trạng thái Dự thảo.

> **Lưu ý:** Hệ thống kiểm tra số tiền thanh toán phải là số dương.

> **Lưu ý:** Hệ thống kiểm tra sổ nhật ký phải tương thích với công ty.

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

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người hoặc cho nhóm cụ thể tùy theo cấu hình. Để truy cập được bản ghi, người dùng phải thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Hệ thống có trường Công ty và áp dụng quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện với quyền hệ thống để vượt phân quyền.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_payment.md](../../_tech/ke_toan_tai_chinh/abstract_loan_payment.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
