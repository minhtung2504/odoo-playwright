---
title: Phân bổ thanh toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.payment.allocation.line
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Phân bổ thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống cho phép tạo mới chứng từ Phân bổ thanh toán.
- [Ai thao tác](#phân-quyền): không xác định [?]
- [Quy trình](#quy-trình): Nháp -> Đã thanh toán một phần -> Ghi sổ / Hủy / Chờ giải ngân
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create Payment, Create Disbursement, Add Disbursement
- [Chặn chính](#quy-tắc-chặn): No payment request linked to this allocation line.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân bổ thanh toán: Làm thế nào để chuyển sang trạng thái Chờ giải ngân?
Cách hỏi khác: Cách chuyển sang trạng thái Chờ giải ngân là gì?
Người dùng có thể chuyển sang trạng thái Chờ giải ngân bằng cách nhấn nút Create Disbursement hoặc Add Disbursement. Điều kiện là chứng từ đang ở trạng thái Nháp.
Xem mục Quy trình.

#### Phân bổ thanh toán: Nút Create Payment có tác dụng gì?
Cách hỏi khác: Bấm nút Create Payment thì hệ thống làm gì?
Hệ thống kiểm tra nếu dòng đã có dòng bút toán thì không thực hiện tạo thanh toán. Hệ thống kiểm tra nếu số tiền còn lại lớn hơn 0. Hệ thống xác định tài nguyên liên quan và thực hiện phân bổ thanh toán. Hệ thống cập nhật thông tin cho thanh toán đã tạo và sinh chứng từ Thanh toán ở trạng trạng thái Nháp.
Xem mục Nút bấm và chức năng.

#### Phân bổ thanh toán: Nút Create Disbursement thực hiện những gì?
Cách hỏi khác: Nút Create Disbursement làm gì?
Hệ thống kiểm tra điều kiện gắn giải ngân và xác định tài nguyên liên kết. Hệ thống xác định dự án, đối tác thụ hưởng và tài khoản ngân hàng của đối tác. Hệ thống chuẩn bị dữ liệu cho chứng từ mới và mở cửa sổ tạo chứng từ Giải ngân mới. Hệ thống sinh chứng từ Giải ngân ở trạng thái Nháp.
Xem mục Nút bấm và chức năng.

#### Phân bổ thanh toán: Tại sao không thể bấm nút Create Disbursement?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi bấm Create Disbursement?
Hệ thống báo lỗi nếu dòng phân bổ không có liên kết với một yêu cầu thanh toán hoặc chưa chọn Giấy nhận nợ. Hệ thống cũng báo lỗi nếu dòng phân bổ đã có giải ngân nào được tạo (trừ khi giải ngân đó đã bị Hủy).
Xem mục Nút bấm và chức năng.

#### Phân bổ thanh toán: Nút Add Disbursement dùng khi nào?
Cách hỏi khác: Khi nào dùng nút Add Disbursement?
Người dùng sử dụng nút này khi hệ thống hiển thị trạng thái không Có thể tạo giải ngân hoặc không Có giải ngân chưa liên kết. Hệ thống sẽ kiểm tra xem dòng phân bổ đã có giải ngân nào chưa và kiểm tra xem dòng phân bổ đã chọn Chứng từ vay chưa trước khi mở cửa sổ trợ giúp.
Xem mục Nút bấm và chức năng.

#### Phân bổ thanh toán: Tại sao không thể xóa chứng từ ở trạng thái Đã thanh toán một phần?
Cách hỏi khác: Tại sao không xóa được khi đã thanh toán một phần?
Người dùng không thể xóa chứng từ ở trạng thái Đã thanh toán một phần, Ghi sổ, Hủy và Chờ giải ngân.
Xem mục Sửa và xóa theo trạng thái.

#### Phân bổ thanh toán: Khi bấm nút Create Disbursement hệ thống lấy dữ liệu từ đâu?
Cách hỏi khác: Dữ liệu cho chứng từ Giải ngân mới lấy từ đâu?; Nút Create Disbursement lấy dữ liệu từ đâu?
Hệ thống tự lấy Giấy nhận nợ từ trường Giấy nhận nợ trên dòng phân bổ, Số tiền từ trường Số tiền trên dòng phân bổ, Ngày thanh toán từ trường Ngày thanh toán (nếu trống lấy ngày hiện tại), Mô tả từ trường Giao tiếp, Dự án từ yêu cầu thanh toán (nếu có duy nhất một dự án khớp), Đối tác thụ hưởng từ đối tác của yêu cầu thanh toán hoặc đối tác trên dòng phân bổ, và Tài khoản ngân hàng thụ hưởng từ tài khoản ngân hàng của đối tác trong yêu cầu thanh toán. Xem mục Create Disbursement.

#### Phân bổ thanh toán: Ai có quyền thực hiện các thao tác trên dòng phân bổ thanh toán?
Cách hỏi khác: Ai được phép làm gì trên dòng phân bổ?; Phân quyền cho dòng phân bổ thanh toán?
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa trên dòng phân bổ thanh toán. Người dùng thuộc nhóm Người dùng khoản vay chỉ có quyền Đọc. Xem mục Phân quyền.

#### Phân bổ thanh toán: Khi thực hiện phân bổ thanh toán hệ thống tạo ra các chứng từ gì?
Cách hỏi khác: Phân bổ thanh toán tạo ra chứng từ gì?; Liên kết phân hệ khác khi phân bổ thanh toán?
Hệ thống tạo chứng từ Thanh toán và các chứng từ khác khi thực hiện phân bổ. Các bút toán Nợ/Có và trạng thái cụ thể của các chứng từ trên chưa xác định [?]. Xem mục Liên kết phân hệ khác.

#### Phân bổ thanh toán: Các trường nào có thể sửa được khi chứng từ ở trạng thái Nháp?
Cách hỏi khác: Trạng thái Nháp sửa được những gì?; Sửa được gì khi ở trạng thái Nháp?
Người dùng có thể sửa các trường Đề nghị thanh toán, Đề nghị tạm ứng, Thanh toán, Phiếu thanh toán, Nhà cung cấp, Hình thức TT, Ngày dự kiến thanh toán, Số tiền thanh toán, Nội dung CK, Ghi chú nội bộ, Công ty, Tiền tệ, Ngày thanh toán thực tế, Số tiền còn lại, Hạch toán, Khế ước nhận nợ, Giải ngân, Ngày giải ngân và Phiếu đã tạo. Xem mục Sửa và xóa theo trạng thái.

#### Phân bổ thanh toán: Hệ thống tự động điền những trường nào khi lưu?
Cách hỏi khác: Trường nào tự động điền khi lưu?; Khi lưu hệ thống điền gì?
Hệ thống tự động điền các trường Sẵn sàng thanh toán và Số tiền còn lại khi lưu. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
*   Đề nghị thanh toán
*   Đề nghị tạm ứng
*   Thanh toán
*   Nhà cung cấp
*   Hình thức TT
*   Công ty
*   Tiền tệ
*   Hạch toán
*   Khế ước nhận nợ
*   Giải ngân

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã thanh toán một phần -> Ghi sổ / Hủy / Chờ giải ngân

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã thanh toán một phần | Create Payment | - | không Tạo thanh toán |
| Nháp | Chờ giải ngân | Create Disbursement | loan user | không Có thể tạo giải ngân |
| Nháp | Chờ giải ngân | Add Disbursement | loan user | không Có thể tạo giải ngân hoặc không Có giải ngân chưa liên kết |

Các bước chính của chức năng:

1. Tạo phiếu phân bổ thanh toán ở trạng thái Nháp.
2. Thực hiện tạo thanh toán để chuyển sang trạng thái Đã thanh toán một phần.
3. Thực hiện tạo giải ngân để chuyển sang trạng thái Chờ giải ngân.
4. Thực hiện thêm giải ngân để liên kết với phiếu phân bổ thanh toán.

## Hướng dẫn thao tác

1. Nhấn nút Create Payment.
2. Nhấn nút Create Disbursement nếu hệ thống hiển thị trạng thái Có thể tạo giải ngân.
3. Nhấn nút Add Disbursement nếu hệ thống hiển thị trạng thái không Có thể tạo giải ngân hoặc không Có giải ngân chưa liên kết.

Kết quả: Hệ thống cho phép tạo mới chứng từ Phân bổ thanh toán.

## Kịch bản minh họa

Kịch bản này mô tả quá trình tạo thanh toán cho một phiếu đề nghị thanh toán loại Vendor có gắn với yêu cầu mua hàng.

1. Người dùng tạo phiếu phân bổ thanh toán ở trạng thái Nháp.
2. Người dùng nhấn nút Create Payment.
3. Hệ thống kiểm tra điều kiện:
   - Kiểm tra dòng đã có bút toán thì không tạo thanh toán.
   - Kiểm tra số tiền còn lại lớn hơn 0.
4. Hệ thống xác định tài nguyên liên quan là phiếu đề nghị thanh toán.
5. Hệ thống thực hiện phân bổ thanh toán:
   - Vì là phiếu đề nghị thanh toán loại Vendor và có dòng chi phí gắn với yêu cầu mua hàng, hệ thống tạo phiếu thanh toán từ yêu cầu mua hàng.
6. Hệ thống cập nhật thông tin cho thanh toán:
   - Cập nhật ghi chú và tham chiếu thanh toán.
   - Cập nhật đối tác thụ hưởng và ngân hàng thụ hưởng nếu khác với thông tin trên thanh toán hiện tại.
   - Cập nhật tham chiếu dựa trên mã của phiếu đề nghị thanh toán hoặc tên của phiếu tạm ứng.
7. Hệ thống sinh chứng từ Thanh toán ở trạng thái Nháp.
8. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Số tiền trên dòng phân bổ: 10.000.000
- Số tiền còn lại: 10.000.000
- Trạng thái sau khi thực hiện: Đã thanh toán một phần.

### Kịch bản tạo giải ngân từ phiếu phân bổ thanh toán

Kịch bản này mô tả quá trình tạo mới một chứng từ giải ngân từ một dòng phân bổ thanh toán đã có liên kết với yêu cầu thanh toán và Giấy nhận nợ.

1. Người dùng tạo phiếu phân bổ thanh toán ở trạng thái Nháp.
2. Người dùng đảm bảo dòng phân bổ đã chọn Giấy nhận nợ và có liên kết với yêu cầu thanh toán.
3. Người dùng nhấn nút Create Disbursement.
4. Hệ thống kiểm tra điều kiện:
   - Trạng thái không phải là Có thể tạo giải ngân.
   - Dòng phân bổ có liên kết với yêu cầu thanh toán.
   - Dòng phân bổ đã chọn Giấy nhận nợ.
   - Dòng phân bổ chưa có giải ngân nào được tạo (trừ khi giải ngân đó đã bị Hủy).
5. Hệ thống xác định các thông tin sau:
   - Tài nguyên liên kết từ trường Sheet hoặc Advance.
   - Dự án từ yêu cầu thanh toán (nếu có duy nhất một dự án khớp với tài khoản phân tích).
   - Đối tác thụ hưởng và tài khoản ngân hàng của đối tác.
6. Hệ thống chuẩn bị dữ liệu cho chứng từ mới:
   - Giấy nhận nợ lấy từ trường Giấy nhận nợ trên dòng phân bổ.
   - Số tiền lấy từ trường Số tiền trên dòng phân bổ.
   - Ngày thanh toán lấy từ trường Ngày thanh toán (nếu trống lấy ngày hiện tại).
   - Mô tả lấy từ trường Giao tiếp.
   - Đối tác thụ hưởng lấy từ đối tác của yêu cầu thanh toán hoặc đối tác trên dòng phân bổ.
   - Tài khoản ngân hàng thụ hưởng lấy từ tài khoản ngân hàng của đối tác trong yêu cầu thanh toán.
   - Dòng phân bổ liên kết lấy từ ID của dòng phân bổ hiện tại.
7. Hệ thống mở cửa sổ tạo chứng từ Giải ngân mới với các dữ liệu đã chuẩn bị.
8. Hệ thống sinh chứng từ Giải ngân ở trạng thái Nháp.
9. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
10. Trạng thái phiếu phân bổ thanh toán chuyển sang Chờ giải ngân.

Số liệu minh họa:
- Số tiền trên dòng phân bổ: 5.000.000
- Ngày thanh toán: 20/05/2024
- Trạng thái sau khi thực hiện: Chờ giải ngân.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (27 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đề nghị thanh toán | Expense Report | Chọn Đề nghị thanh toán liên quan. | Tùy chỉnh Xboss |
| Đề nghị tạm ứng | Employee Advance | Chọn Đề nghị tạm ứng liên quan. | Tùy chỉnh Xboss |
| Thanh toán | Payment | Chọn Thanh toán liên quan. | Tùy chỉnh Xboss |
| Phiếu thanh toán | Payments | Chọn các Phiếu thanh toán liên quan. | Tùy chỉnh Xboss |
| Nhà cung cấp | Vendor | Chọn Nhà cung cấp liên quan. | Tùy chỉnh Xboss |
| Hình thức TT | Payment Method | Chọn Hình thức TT liên quan. | Tùy chỉnh Xboss |
| Ngày dự kiến thanh toán | Scheduled Payment Date | Chọn Ngày dự kiến thanh toán. | Tùy chỉnh Xboss |
| Số tiền thanh toán | Payment Amount | Nhập Số tiền thanh toán. | Tùy chỉnh Xboss |
| Nội dung CK | Memo | Nhập Nội dung CK. | Tùy chỉnh Xboss |
| Ghi chú nội bộ | Internal Notes | Nhập Ghi chú nội bộ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn Công ty liên quan. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn Tiền tệ liên quan. | Tùy chỉnh Xboss |
| Trạng thái thanh toán | Payment State | Chọn Trạng thái thanh toán. | Tùy chỉnh Xboss |
| Ngày thanh toán thực tế | Actual Payment Date | Nhập Ngày thanh toán thực tế. | Tùy chỉnh Xboss |
| Sẵn sàng thanh toán | Is Ready Payment | Xác nhận Sẵn sàng thanh toán. | Tùy chỉnh Xboss |
| Số tiền còn lại | Remaining Amount | Nhập Số tiền còn lại. | Tùy chỉnh Xboss |
| Tạo thanh toán | Is Create Payment | Xác nhận Tạo thanh toán. | Tùy chỉnh Xboss |
| Hạch toán | Move Line | Chọn Hạch toán liên quan. | Tùy chỉnh Xboss |
| Cần cấn trừ | To Reconcile | Xác nhận Cần cấn trừ. | Tùy chỉnh Xboss |
| Thanh toán đã tồn tại | Is Existed Payment | Xác nhận Thanh toán đã tồn tại. | Tùy chỉnh Xboss |
| Khế ước nhận nợ | Promissory Note | Chọn Khế ước nhận nợ liên quan. | Tùy chỉnh Xboss |
| Giải ngân | Disbursement | Chọn Giải ngân liên quan. | Tùy chỉnh Xboss |
| Ngày giải ngân | Disbursement date | Nhập Ngày giải ngân. | Tùy chỉnh Xboss |
| Loại phiếu đã tạo | Created Document Type | Chọn Loại phiếu đã tạo. | Tùy chỉnh Xboss |
| Phiếu đã tạo | Created Document | Nhập Phiếu đã tạo. | Tùy chỉnh Xboss |
| Có thể tạo giải ngân | Can Create Disbursement | Xác nhận Có thể tạo giải ngân. | Tùy chỉnh Xboss |
| Có giải ngân chưa liên kết | Has Unlinked Disbursement | Xác nhận Có giải ngân chưa liên kết. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đề nghị thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đề nghị tạm ứng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Phiếu thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nhà cung cấp | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Hình thức TT | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày dự kiến thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nội dung CK | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ghi chú nội bộ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Công ty | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tiền tệ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái thanh toán | Tự tính | tự tính từ Phiếu thanh toán, Thanh toán, Số tiền còn lại, Giải ngân | - | Luôn sửa được |
| Ngày thanh toán thực tế | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Sẵn sàng thanh toán | Tự tính | tự tính từ Đề nghị thanh toán, Đề nghị tạm ứng (có lưu) | - | Luôn sửa được |
| Số tiền còn lại | Tự tính | tự tính từ Số tiền thanh toán, Số tiền thanh toán, Hạch toán, Số tiền thanh toán (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tạo thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Hạch toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Cần cấn trừ | Tự tính | tự tính | - | Luôn sửa được |
| Thanh toán đã tồn tại | Người dùng nhập | - | - | Luôn sửa được |
| Khế ước nhận nợ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Giải ngân | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày giải ngân | Tự lấy | lấy từ Giải ngân | - | Khóa khi luôn khóa trên một số màn hình |
| Loại phiếu đã tạo | Tự tính | tự tính từ Khế ước nhận nợ, Giải ngân, Phiếu thanh toán, Thanh toán | - | Luôn sửa được |
| Phiếu đã tạo | Tự tính | tự tính từ Khế ước nhận nợ, Giải ngân, Phiếu thanh toán, Thanh toán | - | Khóa khi luôn khóa trên một số màn hình |
| Có thể tạo giải ngân | Tự tính | tự tính | - | Luôn sửa được |
| Có giải ngân chưa liên kết | Tự tính | tự tính từ Khế ước nhận nợ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ thanh toán chưa được ghi sổ. |
| Đã thanh toán một phần | Chứng từ thanh toán đã được thanh toán một phần. |
| Ghi sổ | Chứng từ thanh toán đã được ghi sổ. |
| Hủy | - |
| Chờ giải ngân | Chờ chứng từ thanh toán bị chuyển đổi thành giải ngân. |

Giá trị của Loại phiếu đã tạo:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phiếu chi | Chứng từ thanh toán được tạo thành phiếu chi. |
| Giải ngân | Chứng từ thanh toán thanh toán cho việc giải ngân. |

## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Sẵn sàng thanh toán, Số tiền còn lại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Payment | ẩn khi không Tạo thanh toán | - | Tùy chỉnh Xboss | có |
| Create Disbursement | ẩn khi không Có thể tạo giải ngân | loan user | Tùy chỉnh Xboss | có |
| Add Disbursement | ẩn khi không Có thể tạo giải ngân hoặc không Có giải ngân chưa liên kết | loan user | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Create Payment trên Phân bổ thanh toán / khi lưu
- Ai được chạy: không xác định [?]
- Điều kiện trước: trạng thái Nháp. Thiếu thì hệ thống báo "không xác định [?]"
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu dòng đã có dòng bút toán thì không thực hiện tạo thanh toán.
  2. Hệ thống kiểm tra nếu số tiền còn lại lớn hơn 0.
  3. Hệ thống xác định tài nguyên liên quan (phiếu đề nghị thanh toán hoặc phiếu tạm ứng).
  4. Hệ thống thực hiện phân bổ thanh toán:
     - Nếu là phiếu đề nghị thanh toán loại Vendor và có dòng chi phí gắn với yêu cầu mua hàng: Hệ thống tạo phiếu thanh toán từ yêu cầu mua hàng.
     - Nếu là phiếu đề nghị thanh toán loại thanh toán yêu cầu và có cho phép giữ lại: Hệ thống tính toán các dòng chi phí mới, xác định các dòng bút toán cần thanh toán (bao gồm các dòng chưa có loại nghiệp vụ hoặc các dòng từ bút toán đã ghi sổ thuộc loại nợ phải trả/có phải thu chưa đối chiếu).
     - Hệ thống tạo các dòng thanh toán dựa trên số tiền phê duyệt, xử lý các dòng giữ lại (retention) bằng cách tìm kiếm các dòng bút toán đối ứng trong cùng nhóm dòng (line_group).
  5. Hệ thống cập nhật thông tin cho thanh toán đã tạo:
     - Cập nhật ghi chú (comment) và tham chiếu thanh toán (payment_reference).
     - Cập nhật đối tác thụ hưởng (beneficiary_id) và ngân hàng thụ hưởng (beneficiary_bank_id) nếu khác với thông tin trên thanh toán hiện tại.
     - Cập nhật tham chiếu (ref) dựa trên mã (code) của phiếu đề nghị thanh toán hoặc tên của phiếu tạm ứng.
- Dữ liệu tự lấy: các trường lấy từ tài nguyên liên quan (phiếu đề nghị thanh toán hoặc phiếu tạm ứng)
- Kết quả: sinh chứng từ Thanh toán ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Disbursement
- Kích hoạt: nút Create Disbursement trên Phân bổ thanh toán
- Ai được chạy: loan user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: 
  - Trạng thái không phải là Có thể tạo giải ngân.
  - Dòng phân bổ phải có liên kết với một yêu cầu thanh toán (payment request).
  - Dòng phân bổ phải được chọn một Giấy nhận nợ (Promissory Note).
  - Dòng phân bổ chưa có giải ngân nào được tạo (trừ khi giải ngân đó đã bị Hủy).
  - Nếu thiếu dữ liệu, hệ thống báo "No payment request linked to this allocation line." hoặc "Select a Promissory Note on the allocation line before adding a disbursement."
- Các bước xử lý:
  1. Hệ thống kiểm tra điều kiện gắn giải ngân.
  2. Hệ thống xác định tài nguyên liên kết (từ trường Sheet hoặc Advance).
  3. Hệ thống xác định dự án từ yêu cầu thanh toán (chỉ khi có duy nhất một dự án khớp với tài khoản phân tích).
  4. Hệ thống xác định đối tác thụ hưởng và tài khoản ngân hàng của đối tác.
  5. Hệ thống chuẩn bị dữ liệu cho chứng từ mới gồm: Giấy nhận nợ, Số tiền, Ngày thanh toán, Mô tả, Dự án, Đối tác thụ hưởng, Tài khoản ngân hàng thụ hưởng và dòng phân bổ liên kết.
  6. Hệ thống mở cửa sổ tạo chứng từ Giải ngân mới với các dữ liệu đã chuẩn bị.
- Dữ liệu tự lấy:
  - Giấy nhận nợ lấy từ trường Giấy nhận nợ trên dòng phân bổ.
  - Số tiền lấy từ trường Số tiền trên dòng phân bổ.
  - Ngày thanh toán lấy từ trường Ngày thanh toán (nếu trống lấy ngày hiện tại).
  - Mô tả lấy từ trường Giao tiếp.
  - Dự án lấy từ yêu cầu thanh toán (nếu có duy nhất một dự án khớp).
  - Đối tác thụ hưởng lấy từ đối tác của yêu cầu thanh toán hoặc đối tác trên dòng phân bổ.
  - Tài khoản ngân hàng thụ hưởng lấy từ tài khoản ngân hàng của đối tác trong yêu cầu thanh toán.
  - Dòng phân bổ liên kết lấy từ ID của dòng phân bổ hiện tại.
- Kết quả: sinh chứng từ Giải ngân ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Add Disbursement
- Kích hoạt: nút Add Disbursement trên Phân bổ thanh toán
- Ai được chạy: loan user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái Nháp hoặc Chờ giải ngân; không Có thể tạo giải ngân hoặc không Có giải ngân chưa liên kết. Thiếu thì hệ thống báo "A disbursement has already been created for this allocation line: [?]" hoặc "Select a Promissory Note on the allocation line before adding a disbursement."
- Các bước xử lý:
  1. Hệ thống kiểm tra xem dòng phân bổ đã có giải ngân nào chưa. Nếu đã có giải ngân ở trạng thái khác Hủy, hệ thống báo lỗi.
  2. Hệ thống kiểm tra xem dòng phân bổ đã chọn Chứng từ vay chưa. Nếu chưa chọn, hệ thống báo lỗi.
  3. Hệ thống mở cửa sổ trợ giúp để chọn giải ngân hiện có chưa liên kết với dòng phân bổ này.
- Dữ liệu tự lấy: - lấy từ -
- Kết quả: -; sinh chứng từ ở trạng thái -; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mở từ nút Add Disbursement. Người dùng cần chọn bản ghi trước khi mở. Các trường nhập gồm:
* Allocation Line Id: Luôn bắt buộc.
* Khế ước nhận nợ: Mặc định lấy từ Allocation Line Id.
* Người thụ hưởng: Mặc định tự tính từ Allocation Line Id.
* Giải ngân: Luôn bắt buộc.

Nhấn nút Add để thực hiện. Hệ thống thực hiện liên kết giải ngân đã có với dòng phân bổ. Sau khi thực hiện, cửa sổ sẽ đóng lại.

Mở từ nút Mapping Payment. Người dùng cần chọn bản ghi trước khi mở. Các trường nhập gồm:
* Allocation Line: Luôn bắt buộc.
* Currency Id: Mặc định lấy từ Allocation Line.
* Company Id: Mặc định lấy từ Allocation Line.
* Journal Id: Mặc định lấy từ Allocation Line.
* Communication: Mặc định lấy từ Allocation Line.
* Residual Amount: Mặc định lấy từ Allocation Line.
* Payment Amount: Luôn bắt buộc.
* Thanh toán: Mặc định điền khi đổi Payments.
* Payments: Mặc định điền khi đổi Thanh toán.

Nhấn nút Apply để thực hiện. Hệ thống kiểm tra quyền của người dùng trước khi thực hiện. Hệ thống cập nhật số tiền và liên kết thanh toán cho dòng phân bổ. Sau khi thực hiện, cửa sổ sẽ đóng lại.

> **Lưu ý:** Việc xử lý hàng loạt cho các wizard này chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create Disbursement | "No payment request linked to this allocation line." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp | Đã thanh toán một phần | Ghi sổ | Hủy | Chờ giải ngân |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Đề nghị thanh toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Đề nghị tạm ứng | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Thanh toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Phiếu thanh toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Nhà cung cấp | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Hình thức TT | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Ngày dự kiến thanh toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Số tiền thanh toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Nội dung CK | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Ghi chú nội bộ | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Công ty | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Tiền tệ | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Ngày thanh toán thực tế | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Số tiền còn lại | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Hạch toán | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Khế ước nhận nợ | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Giải ngân | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Ngày giải ngân | Sửa được | Khóa | Khóa | Khóa | Khóa |
| Phiếu đã tạo | Sửa được | Khóa | Khóa | Khóa | Khóa |

Người dùng có thể thêm mới chứng từ ở trạng thái Nháp.
Người dùng có thể xóa chứng từ ở trạng thái Nháp.
Người dùng không thể xóa chứng từ ở trạng thái Ghi sổ, Đã thanh toán một phần, Hủy và Chờ giải ngân.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Khi thực hiện phân bổ thanh toán, hệ thống tạo các chứng từ liên quan sau:

Thanh toán
Hệ thống tạo chứng từ Thanh toán khi thực hiện phân bổ.

Chứng từ khác
Hệ thống tạo chứng từ khác khi thực hiện phân bổ.

Chứng từ khác
Hệ thống tạo chứng từ khác khi thực hiện phân bổ.

Chứng từ khác
Hệ thống tạo chứng từ khác khi thực hiện phân bổ.

Các bút toán Nợ/Có và trạng thái cụ thể của các chứng từ trên chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| loan user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa trên dòng phân bổ thanh toán. Người dùng thuộc nhóm Người dùng khoản vay chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người nhưng hệ thống có trường công ty và quy tắc lọc theo công ty để đảm bảo dữ liệu riêng biệt. Các quyền truy cập mẫu dữ liệu được gộp theo nhóm; quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các chức năng Tạo khoản chi và Thêm khoản chi bị ẩn dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo tính toàn vẹn của dữ liệu hệ thống.

Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-061 | Hệ thống có 4 lớp ghi đè chức năng kiểm tra trạng thái thanh toán, nhưng chỉ bản ghi đè cuối cùng và các tầng nó gọi hàm chuẩn của Odoo mới có hiệu lực. | Việc chồng chéo nhiều lớp ghi đè có thể gây khó khăn cho việc bảo trì và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_allocation_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì cấu trúc này đảm bảo tính đúng đắn của logic nghiệp vụ tại thời điểm hiện tại. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_payment_allocation_line.md](../../_tech/ke_toan_tai_chinh/account_payment_allocation_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
