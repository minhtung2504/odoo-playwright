---
title: Sổ nhật ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.journal
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Sổ nhật ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Sổ nhật ký không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): 1. Tạo mới sổ nhật ký bằng nút Tạo mới. 2. Cấu hình sổ nhật ký ngân hàng bằng nút Cấu hình sổ nhật ký ngân hàng. 3. Tạo giao dịch mới bằng nút Giao dịch mới. 4. Tạo hóa đơn nhà cung cấp bằng nút Tạo hóa đơn nhà cung cấp. 5. Mở đối soát bằng nút Mở đối soát. 6. Thực hiện thiết lập bằng nút SETUP.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Mở đối chiếu trên Sổ nhật ký: mở giao diện đối chiếu; bút toán Nợ/Có theo ghi theo trường cấu hình Tạo dòng nhật ký nhanh trên Sổ nhật ký: mở giao diện tạo dòng nhật ký nhanh; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình Tạo mới Sổ nhật ký trên Sổ nhật ký: mở cửa sổ tạo mới Sổ nhật ký với loại bút toán mặc định dựa trên loại chứng từ hiện tại; sinh Sổ nhật ký ở trạng thái chưa xác định [?] Cấu hình sổ nhật ký ngân hàng trên Sổ nhật ký: gọi chức năng thiết lập tài khoản ngân hàng của công ty Tạo hóa đơn nhà cung cấp trên Sổ nhật ký: sinh cửa sổ nhập hóa đơn nhà cung cấp; chưa xác định [?] Tự động khi tạo mới: điền loại sổ nhật ký là Tổng hợp nếu đang nhập dữ liệu từ tệp tin; xác định công ty quản lý sổ nhật ký; điền các giá trị còn thiếu cho sổ nhật ký; tạo mới mã số định danh cho sổ nhật ký; tạo mới mã số định danh cho hoàn tiền nếu có cấu hình; tạo mới sổ nhật ký với các dữ liệu đã được bổ sung
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Dãy số bút toán: "Entry Sequence is not allowed for %(company_name)s." Lưu thay đổi Dãy số giấy báo Có / điều chỉnh giảm, Dãy số bút toán, Công ty: "On journal '%s', the same sequence is used as Entry Sequence and Credit Note Entry Sequence." Lưu thay đổi Loại, Tên dòng trên hóa đơn điện tử, Tuỳ chọn gửi mail/portal cho hóa đơn điện tử: "E-Invoice Item must be required for journal %s. Please input E-Invoice Item for journal %s. or Disable E-Invoice" Lưu thay đổi Loại, Tên dòng trên hóa đơn điện tử, Tuỳ chọn gửi mail/portal cho hóa đơn điện tử: "E-Invoice Send Mail/Portal option must be required for journal %s. Please input E-Invoice Send Mail/Portal option for journal %s. or Disable E-Invoice" Lưu thay đổi Tài khoản được phép: "Some journal items already exist in this journal but with other accounts than the allowed ones." Lưu thay đổi Loại, Tài khoản ngân hàng: "The bank account of a bank journal must belong to the same company (%s)." Lưu thay đổi Loại, Tài khoản ngân hàng: "The holder of a journal's bank account must be become the company (%s)." Lưu thay đổi Công ty: "You can't change the company of your journal since there are some journal entries linked to it." Lưu thay đổi Loại, Tài khoản mặc định: "The type of the journal's default credit/debit account shouldn't be 'receivable' or 'payable'." Lưu thay đổi Phương thức thanh toán nhận về, Phương thức thanh toán gửi đi: "Some payment methods supposed to be unique already exists somewhere else. (%s)" Lưu thay đổi Phương thức thanh toán nhận về, Phương thức thanh toán gửi đi: "You can't have two payment method lines of the same payment type (%s) and with the same name (%s) on a single journal." Lưu thay đổi Đang hoạt động: "You can not archive a journal containing draft journal entries. To proceed: 1/ click on the top-right button 'Journal Entries' from this journal form 2/ then filter on 'Draft' entries 3/ select them all and post or delete them through the action menu" Lưu: "You must first deactivate a payment provider before deleting its journal. Linked providers: %s" Lưu (ràng buộc cơ sở dữ liệu): "Journal codes must be unique per company."
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Sổ nhật ký: Tại sao không thể xóa sổ nhật ký?
Cách hỏi khác: Không xóa được sổ nhật ký; Lỗi không xóa được sổ nhật ký
Hệ thống không cho phép xóa sổ nhật ký khi có các bút toán liên kết. Hệ thống cũng không cho phép xóa sổ nhật ký nếu có các bút toán đang ở trạng thái Cần hủy hoặc Cần gửi liên kết với định dạng EDI đang bị bỏ chọn. Xem mục Sửa và xóa theo trạng thái.

#### Sổ nhật ký: Làm thế nào để xóa sổ nhật ký khi có bút toán ở trạng thái Dự thảo?
Cách hỏi khác: Xóa sổ nhật ký có bút toán dự thảo; Xử lý bút toán dự thảo khi xóa sổ nhật ký
Người dùng chọn nút Bút toán ở góc trên bên phải, lọc các bút toán Dự thảo, sau đó chọn tất cả và thực hiện các thao tác Đăng ký hoặc Xóa từ menu hành động. Hệ thống không cho phép lưu trữ sổ nhật ký có chứa các bút toán ở trạng thái Dự thảo. Xem mục Sửa và xóa theo trạng thái.

#### Sổ nhật ký: Nút Mở đối chiếu có tác dụng gì?
Cách hỏi khác: Nút Mở đối chiếu làm gì?; Chức năng nút Mở đối chiếu
Hệ thống mở giao diện đối chiếu dựa trên loại sổ nhật ký. Nếu loại sổ nhật ký không phải là ngân hàng (bank) hoặc tiền mặt (cash), hệ thống mở giao diện Danh sách dòng bút toán với bộ lọc: đã đăng, chưa đối chiếu, nhóm theo tài khoản và nhóm theo đối tác. Nếu loại sổ nhật ký là ngân hàng hoặc tiền mặt, hệ thống mở giao diện Đối chiếu ngân hàng với bộ lọc: dòng bút toán thuộc sổ nhật ký hiện tại, trạng thái đã đăng và chưa đối chiếu. Xem mục Nút bấm và chức năng.

#### Sổ nhật ký: Nút Tạo mới Sổ nhật ký trên Sổ nhật ký làm gì?
Cách hỏi khác: Nút Tạo mới Sổ nhật ký; Chức năng nút Tạo mới Sổ nhật ký
Hệ thống mở cửa sổ tạo mới Sổ nhật ký với loại bút toán mặc định dựa trên loại chứng từ hiện tại. Nếu loại chứng từ là bán hàng, loại bút toán mặc định là hoàn tiền nếu có yêu cầu hoàn tiền, ngược lại là hóa đơn bán hàng. Nếu loại chứng từ là mua hàng, loại bút toán mặc định là hoàn tiền nếu có yêu cầu hoàn tiền, ngược lại là hóa đơn mua hàng. Nếu loại chứng từ khác, loại bút toán mặc định là bút toán và hiển thị chế độ không có ngày đến hạn. Xem mục Nút bấm và chức năng.

#### Sổ nhật ký: Tại sao không thể lưu thay đổi loại tài khoản mặc định cho nợ/có?
Cách hỏi khác: Lỗi không cho đổi tài khoản mặc định; Tại sao không sửa được tài khoản mặc định
Hệ thống không cho phép thay đổi loại tài khoản mặc định cho nợ/có của sổ nhật ký nếu thuộc loại 'phải thu' hoặc 'phải trả'. Xem mục Sửa và xóa theo trạng thái.

#### Sổ nhật ký: Nút Tạo hóa đơn nhà cung cấp trên Sổ nhật ký có tác dụng gì?
Cách hỏi khác: Nút Tạo hóa đơn nhà cung cấp; Chức năng nút Tạo hóa đơn nhà cung cấp
Hệ thống xác nhận bước hướng dẫn thiết lập hóa đơn, tạo mới một bản ghi trong cửa sổ nhập hóa đơn nhà cung cấp và mở cửa sổ mới hiển thị biểu mẫu nhập hóa đơn nhà cung cấp. Xem mục Nút bấm và chức năng.

#### Sổ nhật ký: Tại sao không thể có hai dòng phương thức thanh toán trùng tên và cùng loại?
Cách hỏi khác: Lỗi trùng phương thức thanh toán; Tại sao không cho tạo phương thức thanh toán trùng?
Hệ thống không cho phép có hai dòng phương thức thanh toán trùng tên và cùng loại trên một sổ nhật ký. Xem mục Quy tắc chặn.

#### Sổ nhật ký: Ai có quyền chỉnh sửa và tạo mới sổ nhật ký?
Cách hỏi khác: Ai được quyền tạo mới sổ nhật ký?; Ai có quyền chỉnh sửa sổ nhật ký?
Nhóm quản lý kế toán có quyền chỉnh sửa và tạo mới sổ nhật ký. Các nhóm khác như nhân viên bán hàng, quản lý mua hàng và quản lý kho chỉ có quyền xem. Các nhóm người dùng khác như phê duyệt chi phí hoặc người dùng khoản vay chỉ có quyền xem sổ nhật ký. Xem mục Phân quyền.

#### Sổ nhật ký: Hệ thống tự lấy dữ liệu gì khi tạo mới sổ nhật ký?
Cách hỏi khác: Dữ liệu nào được tự động lấy khi tạo mới?; Tự động lấy gì khi tạo mới sổ nhật ký?
Công ty lấy từ cấu hình hệ thống. Sổ nhật ký lấy từ ID của chứng từ hiện tại khi nhấn nút Tạo mới Sổ nhật ký trên Sổ nhật ký. Xem mục Nút bấm và chức năng.

#### Sổ nhật ký: Có thể sửa đổi thông tin nào trên sổ nhật ký không?
Cách hỏi khác: Sửa được gì trên sổ nhật ký?; Những thông tin nào không cho sửa?
Tiền tệ không thể sửa vì thuộc Trường chỉ xem. Công ty không sửa tay. Mã quốc gia không sửa tay (tự tính hoặc tự lấy). Chủ tài khoản không sửa tay (tự tính hoặc tự lấy). Nhóm sổ nhật ký không thể sửa khi bị khóa trên một số màn hình. Chủ tài khoản không thể sửa khi Tài khoản ngân hàng. Xem mục Sửa và xóa theo trạng thái.

#### Sổ nhật ký: Hệ thống có cho phép xóa sổ nhật ký khi nào?
Cách hỏi khác: Khi nào không được xóa sổ nhật ký?; Điều kiện xóa sổ nhật ký?
Sổ nhật ký không thể xóa khi có các bút toán liên kết. Hệ thống không cho phép thay đổi Công ty của sổ nhật ký nếu đã có các bút toán liên kết với sổ nhật ký đó. Hệ thống không cho phép lưu trữ sổ nhật ký có chứa các bút toán ở trạng thái Dự thảo. Xem mục Sửa và xóa theo trạng thái.

#### Sổ nhật ký: Hệ thống có liên kết với phân hệ nào khác không?
Cách hỏi khác: Có liên kết với kho hay dự án không?; Liên kết phân hệ khác?
Hệ thống hỗ trợ tạo hóa đơn nhà cung cấp thông qua nút Nhập trên bảng điều khiển nếu chưa có hóa đơn nào được tạo. Các chức năng liên kết khác bao gồm tạo bút toán hoặc hóa đơn từ tệp đính kèm, tạo dãy số cho các chứng từ và điền các giá trị còn thiếu cho tài khoản. Các hành vi liên kết với kho, dự án, lương hoặc các bút toán Nợ/Có cụ thể chưa xác định [?]. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập đường dẫn Invoicing ‣ Configuration ‣ Accounting ‣ Journals để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
*   Tài khoản mặc định
*   Tài khoản tạm thời
*   Tiền tệ
*   Công ty
*   Tài khoản lãi
*   Tài khoản lỗ
*   Chủ tài khoản
*   Tài khoản ngân hàng
*   Ngân hàng
*   Lên lịch hoạt động
*   Người dùng hoạt động
*   Bí danh
*   Dãy số bút toán
*   Dãy số giấy báo Có / điều chỉnh giảm
*   Chủ tài khoản
*   Chi nhánh
*   TK phải trả/phải thu mặc định
*   Ký hiệu hóa đơn điện tử
*   Dịch vụ hóa đơn điện tử
*   Mẫu hóa đơn điện tử
*   Loại hoá đơn điện tử
*   S-Invoice Exchange User

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Sổ nhật ký không có trường trạng thái.

### Các bước chính của chức năng

1. Tạo mới sổ nhật ký bằng nút Tạo mới.
2. Cấu hình sổ nhật ký ngân hàng bằng nút Cấu hình sổ nhật ký ngân hàng.
3. Tạo giao dịch mới bằng nút Giao dịch mới.
4. Tạo hóa đơn nhà cung cấp bằng nút Tạo hóa đơn nhà cung cấp.
5. Mở đối soát bằng nút Mở đối soát.
6. Thực hiện thiết lập bằng nút SETUP.

> **Lưu ý:** Nút **SETUP** chỉ hiển thị dựa trên điều kiện trên màn hình.

## Hướng dẫn thao tác

1. Chọn nút Tạo mới.
2. Nhập các thông tin bắt buộc:
    - Tên sổ nhật ký
    - Mã viết tắt
    - Loại
    - Loại nội dung
    - Tiêu chuẩn nội dung
    - Công ty
3. Nhấn nút để lưu thông tin.
Kết quả: Hệ thống tạo mới sổ nhật ký với các thông tin đã nhập.

### Cấu hình sổ nhật ký ngân hàng
1. Chọn nút Cấu hình sổ nhật ký ngân hàng.
2. Thực hiện các thiết lập cần thiết trên màn hình.
Kết quả: Hệ thống cập nhật cấu hình cho sổ nhật ký ngân hàng.

### Giao dịch mới
1. Chọn nút Giao dịch mới.
2. Nhập thông tin giao dịch.
Kết quả: Hệ thống khởi tạo giao dịch mới.

### Tạo hóa đơn nhà cung cấp
1. Chọn nút Tạo hóa đơn nhà cung cấp.
2. Nhập thông tin hóa đơn.
Kết quả: Hệ thống tạo mới hóa đơn nhà cung cấp.

### Đối soát
1. Chọn nút Mở đối soát.
2. Thực hiện các thao tác đối soát.
Kết quả: Hệ thống mở giao diện đối soát.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo mới Sổ nhật ký từ tệp tin

Kịch bản này mô tả quá trình hệ thống tự động bổ sung thông tin khi người dùng nhập dữ liệu từ tệp tin.

1. Người dùng thực hiện nhập dữ liệu từ tệp tin cho Sổ nhật ký.
2. Hệ thống kiểm tra mã sổ nhật ký: nếu không có mã sổ nhật ký, hệ thống tự điền loại sổ nhật ký là Tổng hợp.
3. Hệ thống xác định công ty quản lý sổ nhật ký từ cấu hình hệ thống.
4. Hệ thống kiểm tra và điền các giá trị còn thiếu cho Sổ nhật ký.
5. Hệ thống kiểm tra mã số định danh: nếu không có mã số định danh, hệ thống tự tạo mới mã số định danh cho Sổ nhật ký.
6. Hệ thống kiểm tra loại sổ nhật ký: nếu là Bán hàng hoặc Mua hàng và có cấu hình cho phép sử dụng mã số định danh hoàn tiền, hệ thống tự tạo mới mã số định danh cho hoàn tiền.
7. Hệ thống tạo mới Sổ nhật ký với các dữ liệu đã được bổ sung.

Số liệu minh họa:
- Loại sổ nhật ký: Tổng hợp
- Công ty quản lý: Công ty A
- Mã số định danh: [?]
- Trạng thái Sổ nhật ký: chưa xác định [?]
- Bút toán Nợ/Có: theo trường cấu hình

### Kịch bản mở giao diện Đối chiếu ngân hàng

Kịch bản này mô tả cách hệ thống hiển thị dữ liệu khi người dùng nhấn nút Mở đối chiếu trên một Sổ nhật ký loại ngân hàng hoặc tiền mặt.

1. Người dùng chọn Sổ nhật ký có loại là ngân hàng hoặc tiền mặt.
2. Người dùng nhấn nút Mở đối chiếu.
3. Hệ thống kiểm tra loại sổ nhật ký và xác định là loại ngân hàng hoặc tiền mặt.
4. Hệ thống mở giao diện Đối chiếu ngân hàng.
5. Hệ thống lọc các dòng bút toán thuộc sổ nhật ký hiện tại, có trạng thái đã đăng và chưa đối chiếu.

Số liệu minh họa:
- Loại sổ nhật ký: ngân hàng
- Dòng bút toán hiển thị: các dòng thuộc sổ nhật ký hiện tại, trạng thái đã đăng và chưa đối chiếu
- Bút toán Nợ/Có: theo trường cấu hình

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (73 trường); 8 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên sổ nhật ký | Journal Name | Tên sổ nhật ký dùng để định danh sổ nhật ký. | Chuẩn Odoo |
| Mã viết tắt | Short Code | Mã viết tắt dùng để hiển thị và làm tiền tố cho bút toán. | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của sổ nhật ký. | Chuẩn Odoo |
| Loại | Type | Phân loại sổ nhật ký như bán hàng, mua hàng, tiền mặt, ngân hàng. | Chuẩn Odoo |
| Tài khoản được phép | Allowed accounts | Danh sách các tài khoản được phép sử dụng. | Chuẩn Odoo |
| Loại tài khoản mặc định | Default Account Type | Loại tài khoản mặc định cho sổ nhật ký. | Chuẩn Odoo |
| Tài khoản mặc định | Default Account | Tài khoản mặc định được sử dụng. | Chuẩn Odoo |
| Tài khoản tạm thời | Suspense Account | Tài khoản tạm thời dùng cho các giao dịch ngân hàng. | Chuẩn Odoo |
| Khóa các bút toán đã vào sổ bằng hash | Lock Posted Entries with Hash | Khóa các bút toán đã vào sổ bằng mã băm. | Chuẩn Odoo |
| Số thứ tự | Sequence | Số thứ tự hiển thị sổ nhật ký trên bảng điều khiển. | Chuẩn Odoo |
| Loại nội dung | Communication Type | Loại nội dung hiển thị trên hóa đơn khách hàng. | Chuẩn Odoo |
| Tiêu chuẩn nội dung | Communication Standard | Tiêu chuẩn nội dung cho các loại tham chiếu. | Chuẩn Odoo |
| Tiền tệ | Currency | Đơn vị tiền tệ sử dụng cho sổ nhật ký. | Chuẩn Odoo |
| Công ty | Company | Công ty quản lý sổ nhật ký này. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của sổ nhật ký. | Chuẩn Odoo |
| Dùng dãy số riêng cho điều chỉnh giảm | Dedicated Credit Note Sequence | Dùng dãy số riêng cho các bút toán điều chỉnh giảm. | Chuẩn bị ghi đè |
| Số thứ tự thanh toán riêng | Dedicated Payment Sequence | Dùng dãy số riêng cho các giao dịch thanh toán. | Chuẩn Odoo |
| Phương thức thanh toán nhận về | Inbound Payment Methods | Các phương thức thanh toán nhận về. | Chuẩn Odoo |
| Phương thức thanh toán gửi đi | Outbound Payment Methods | Các phương thức thanh toán gửi đi. | Chuẩn Odoo |
| Tài khoản lãi | Profit Account | Tài khoản ghi nhận lợi nhuận khi chênh lệch quỹ. | Chuẩn Odoo |
| Tài khoản lỗ | Loss Account | Tài khoản ghi nhận lỗ khi chênh lệch quỹ. | Chuẩn Odoo |
| Chủ tài khoản | Account Holder | Chủ tài khoản quản lý sổ nhật ký. | Chuẩn Odoo |
| Tài khoản ngân hàng | Bank Account | Tài khoản ngân hàng liên kết với sổ nhật ký. | Chuẩn Odoo |
| Cầu nối ngân hàng | Bank Feeds | Cách thức đăng ký các bản sao kê ngân hàng. | Chuẩn Odoo |
| Ngân hàng | Bank Id | Ngân hàng quản lý sổ nhật ký. | Chuẩn Odoo |
| Lên lịch hoạt động | Schedule Activity | Lên lịch hoạt động tự động cho các khoản phải thu. | Chuẩn Odoo |
| Người dùng hoạt động | Activity User | Người dùng chịu trách nhiệm thực hiện hoạt động. | Chuẩn Odoo |
| Tóm tắt hoạt động | Activity Summary | Nội dung tóm tắt cho hoạt động tự động. | Chuẩn Odoo |
| Bí danh | Alias Id | Bí danh dùng để gửi email hóa đơn riêng biệt. | Chuẩn Odoo |
| Nhóm sổ nhật ký | Journal Groups | Nhóm sổ nhật ký quản lý. | Chuẩn Odoo |
| Phương thức thanh toán khả dụng | Available Payment Method Ids | Các phương thức thanh toán khả dụng. | Chuẩn Odoo |
| Mã phương thức thanh toán đã chọn | Selected Payment Method Codes | Mã phương thức thanh toán đã chọn. | Chuẩn Odoo |
| Hiển thị trường bí danh | Display Alias Fields | Hiển thị trường bí danh trên giao diện. | Chuẩn Odoo |
| Báo cáo tổng quan Kanban | Kanban Dashboard | Dữ liệu báo cáo tổng quan Kanban. | Chuẩn Odoo |
| Biểu đồ bảng điều khiển Kanban | Kanban Dashboard Graph | Dữ liệu biểu đồ bảng điều khiển Kanban. | Chuẩn Odoo |
| Hoạt động dữ liệu Json | Json Activity Data | Dữ liệu hoạt động định dạng JSON. | Chuẩn Odoo |
| Hiển thị sổ nhật ký trên bảng điều khiển | Show journal on dashboard | Hiển thị sổ nhật ký trên bảng điều khiển. | Chuẩn Odoo |
| Mã màu | Color Index | Mã màu sắc cho sổ nhật ký. | Chuẩn Odoo |
| Có khoảng trống số thứ tự | Has Sequence Holes | Kiểm tra xem có khoảng trống số thứ tự không. | Chuẩn bị ghi đè |
| Hóa đơn điện tử | Electronic invoicing | Các định dạng hóa đơn điện tử. | Chuẩn Odoo |
| Edi tương thích | Compatible Edi Ids | Chọn định dạng EDI hỗ trợ cho các bút toán trong sổ nhật ký này. | Chuẩn Odoo |
| Dãy số bút toán | Entry Sequence | Dùng để tạo số bút toán cho sổ nhật ký. | Tùy chỉnh Xboss |
| Dãy số giấy báo Có / điều chỉnh giảm | Credit Note Entry Sequence | Dùng để tạo số bút toán cho các giấy báo Có. | Tùy chỉnh Xboss |
| BIC/Swift Code | BIC/Swift Code | Chọn mẫu lệnh thanh toán của ngân hàng. | Tùy chỉnh Xboss |
| Không cần chỉ định tài khoản đối ứng | No Need To Specify Counterpart Accounts | - | Tùy chỉnh Xboss |
| Loại thu | Inbound Payment Types | Cấu hình các loại thu. | Tùy chỉnh Xboss |
| Loại chi | Outbound Payment Types | Cấu hình các loại chi. | Tùy chỉnh Xboss |
| Trường chỉ xem | Field Readonly | - | Tùy chỉnh Xboss |
| Chủ tài khoản | Account Holder | Chọn chủ tài khoản ngân hàng. | Tùy chỉnh Xboss |
| Chi nhánh | Bank Branch | Chọn chi nhánh ngân hàng. | Tùy chỉnh Xboss |
| TK phải trả/phải thu mặc định | Default Payable/Receivable Account | Thiết lập tài khoản phải trả/phải thu mặc định cho sổ nhật ký. | Tùy chỉnh Xboss |
| Nhật ký vay | Loan Journal | Allocation lines paid from this journal can select a promissory note. | Tùy chỉnh Xboss |
| Sổ nhật ký tạm ứng nhân viên? | Employee Advance Journal? | Sổ nhật ký tạm ứng nhân viên. | Tùy chỉnh Xboss |
| Cho phép bắt buộc phân tích theo cột | Allow Enforce Analytic | Cho phép bắt buộc phân tích theo cột. | Tùy chỉnh Xboss |
| Model Control | Model Control | - | Tùy chỉnh Xboss |
| Cho phép tạo bút toán từ IPC | Allow create journal entry for IPC | - | Tùy chỉnh Xboss |
| IPC Type | IPC Type | - | Tùy chỉnh Xboss |
| Tên dòng trên hóa đơn điện tử | E-Invoice Item | Chọn giữa tên sản phẩm hoặc mô tả dòng hóa đơn cho hóa đơn điện tử. | Tùy chỉnh Xboss |
| Vô hiệu hoá hóa đơn điện tử qua email | Disable Send E-Invoice PDF by email | Vô hiệu hóa việc gửi hóa đơn điện tử qua email. | Tùy chỉnh Xboss |
| Thay thế ký tự xuống dòng ở tên dòng của hóa đơn điện tử | E-invoice item name new line replacement | Thay thế ký tự xuống dòng trong tên dòng hóa đơn điện tử. | Tùy chỉnh Xboss |
| Tuỳ chọn gửi mail/portal cho hóa đơn điện tử | E-Invoice Send Mail/Portal option | Tùy chọn gửi mail/portal cho hóa đơn điện tử. | Tùy chỉnh Xboss |
| Hóa đơn Điều chỉnh giảm | E-Invoice Credit Note option | Chọn cách xuất hóa đơn điều chỉnh giảm. | Tùy chỉnh Xboss |
| Tính toán đơn giá với chiết khấu | E-Invoice price unit discount computation | Chọn cách tính đơn giá khi có chiết khấu. | Tùy chỉnh Xboss |
| Thông tin ngân hàng hóa đơn điện tử | E-invoice Bank Info. | Hiển thị thông tin ngân hàng trên hóa đơn điện tử. | Tùy chỉnh Xboss |
| Ký hiệu hóa đơn điện tử | E-Invoice Serial | Thiết lập ký hiệu hóa đơn điện tử. | Tùy chỉnh Xboss |
| Dịch vụ hóa đơn điện tử | Einvoice Service Id | - | Tùy chỉnh Xboss |
| Mẫu hóa đơn điện tử | E-Invoice Template | Chọn mẫu hóa đơn điện tử đã đăng ký. | Tùy chỉnh Xboss |
| Loại hoá đơn điện tử | E-Invoice Type | Chọn loại hóa đơn điện tử. | Tùy chỉnh Xboss |
| E-Invoice Required Date Invoice | E-Invoice Required Date Invoice | Yêu cầu ngày hóa đơn khi đăng ký hóa đơn khách hàng. | Tùy chỉnh Xboss |
| S-Invoice Push Seller Info | S-Invoice Push Seller Info | Đẩy thông tin người bán lên S-Invoice khi xuất hóa đơn. | Tùy chỉnh Xboss |
| S-Invoice Exchange User | S-Invoice Exchange User | Chọn người dùng thực hiện trao đổi với S-Invoice. | Tùy chỉnh Xboss |
| S-Invoice Exclude Quantity and Unit Price on All Lines | S-Invoice Exclude Quantity and Unit Price on All Lines | Loại bỏ số lượng và đơn giá trên tất cả dòng S-Invoice. | Tùy chỉnh Xboss |
| S-Invoice Discount Only Display Total | S-Invoice Discount Only Display Total | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên sổ nhật ký | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã viết tắt | Tự tính | tự tính từ Loại, Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Loại | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tài khoản được phép | Người dùng nhập | - | - | Luôn sửa được |
| Loại tài khoản mặc định | Tự tính | tự tính từ Loại, Loại | - | Luôn sửa được |
| Tài khoản mặc định | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Luôn sửa được |
| Tài khoản tạm thời | Tự tính | tự tính từ Công ty, Loại (có lưu) | Khi Loại thuộc (Ngân hàng, Tiền mặt) | Luôn sửa được |
| Khóa các bút toán đã vào sổ bằng hash | Người dùng nhập | - | - | Luôn sửa được |
| Số thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Loại nội dung | Người dùng nhập | mặc định Dựa trên hoá đơn | Luôn bắt buộc | Luôn sửa được |
| Tiêu chuẩn nội dung | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Người dùng nhập | - | - | Khóa khi currency_id thuộc Trường chỉ xem |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Mã quốc gia | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dùng dãy số riêng cho điều chỉnh giảm | Người dùng nhập | mặc định True; điền khi đổi Loại | - | Luôn sửa được |
| Số thứ tự thanh toán riêng | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Phương thức thanh toán nhận về | Tự tính | tự tính từ Loại, Tiền tệ (có lưu) | - | Luôn sửa được |
| Phương thức thanh toán gửi đi | Tự tính | tự tính từ Loại, Tiền tệ (có lưu) | - | Luôn sửa được |
| Tài khoản lãi | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản lỗ | Người dùng nhập | - | - | Luôn sửa được |
| Chủ tài khoản | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tài khoản ngân hàng | Người dùng nhập | - | - | Luôn sửa được |
| Cầu nối ngân hàng | Người dùng nhập | mặc định undefined | Khi Loại là Ngân hàng | Luôn sửa được |
| Ngân hàng | Tự lấy | lấy từ Tài khoản ngân hàng | - | Luôn sửa được |
| Lên lịch hoạt động | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Người dùng hoạt động | Người dùng nhập | - | - | Luôn sửa được |
| Tóm tắt hoạt động | Người dùng nhập | - | - | Luôn sửa được |
| Bí danh | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm sổ nhật ký | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Phương thức thanh toán khả dụng | Tự tính | tự tính từ Phương thức thanh toán gửi đi, Phương thức thanh toán nhận về | - | Luôn sửa được |
| Mã phương thức thanh toán đã chọn | Tự tính | tự tính từ Phương thức thanh toán gửi đi, Phương thức thanh toán nhận về | - | Luôn sửa được |
| Hiển thị trường bí danh | Tự tính | tự tính | - | Luôn sửa được |
| Báo cáo tổng quan Kanban | Tự tính | tự tính | - | Luôn sửa được |
| Biểu đồ bảng điều khiển Kanban | Tự tính | tự tính từ Current Statement Balance | - | Luôn sửa được |
| Hoạt động dữ liệu Json | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị sổ nhật ký trên bảng điều khiển | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mã màu | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Có khoảng trống số thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Hóa đơn điện tử | Tự tính | tự tính từ Loại, Công ty (có lưu) | - | Luôn sửa được |
| Edi tương thích | Tự tính | tự tính từ Loại, Công ty | - | Luôn sửa được |
| Dãy số bút toán | Tự tính | gán thêm khi lưu mới; tự tính từ Công ty, Loại, Công ty, Loại (có lưu) | - | Luôn sửa được |
| Dãy số giấy báo Có / điều chỉnh giảm | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| BIC/Swift Code | Người dùng nhập | - | - | Luôn sửa được |
| Không cần chỉ định tài khoản đối ứng | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Loại thu | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Loại chi | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Trường chỉ xem | Tự tính | tự tính | - | Luôn sửa được |
| Chủ tài khoản | Tự tính | tự tính từ Tài khoản ngân hàng, Tài khoản ngân hàng (có lưu) | - | Khóa khi Tài khoản ngân hàng |
| Chi nhánh | Tự tính | tự tính từ Tài khoản ngân hàng, Tài khoản ngân hàng (có lưu) | - | Luôn sửa được |
| TK phải trả/phải thu mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký vay | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký tạm ứng nhân viên? | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép bắt buộc phân tích theo cột | Người dùng nhập | - | - | Luôn sửa được |
| Model Control | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép tạo bút toán từ IPC | Người dùng nhập | - | - | Luôn sửa được |
| IPC Type | Người dùng nhập | - | - | Luôn sửa được |
| Tên dòng trên hóa đơn điện tử | Người dùng nhập | mặc định Mô tả dòng hoá đơn | - | Luôn sửa được |
| Vô hiệu hoá hóa đơn điện tử qua email | Người dùng nhập | - | - | Luôn sửa được |
| Thay thế ký tự xuống dòng ở tên dòng của hóa đơn điện tử | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tuỳ chọn gửi mail/portal cho hóa đơn điện tử | Người dùng nhập | mặc định Phiên bản thể hiện | Khi Loại là Bán hàng và không Vô hiệu hoá hóa đơn điện tử qua email | Luôn sửa được |
| Hóa đơn Điều chỉnh giảm | Người dùng nhập | mặc định Đơn giá | - | Luôn sửa được |
| Tính toán đơn giá với chiết khấu | Người dùng nhập | mặc định Không bao gồm Chiết khấu | Luôn bắt buộc | Luôn sửa được |
| Thông tin ngân hàng hóa đơn điện tử | Người dùng nhập | - | - | Luôn sửa được |
| Ký hiệu hóa đơn điện tử | Người dùng nhập | - | - | Luôn sửa được |
| Dịch vụ hóa đơn điện tử | Tự lấy | lấy từ Ký hiệu hóa đơn điện tử | - | Luôn sửa được |
| Mẫu hóa đơn điện tử | Tự tính | tự tính từ Ký hiệu hóa đơn điện tử (có lưu) | - | Luôn sửa được |
| Loại hoá đơn điện tử | Tự tính | tự tính từ Mẫu hóa đơn điện tử (có lưu) | - | Luôn sửa được |
| E-Invoice Required Date Invoice | Người dùng nhập | mặc định True | - | Luôn sửa được |
| S-Invoice Push Seller Info | Người dùng nhập | mặc định True | - | Luôn sửa được |
| S-Invoice Exchange User | Người dùng nhập | - | - | Luôn sửa được |
| S-Invoice Exclude Quantity and Unit Price on All Lines | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| S-Invoice Discount Only Display Total | Người dùng nhập | mặc định True | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bán hàng | Bán hàng |
| Mua hàng | Mua hàng |
| Tiền mặt | Tiền mặt |
| Ngân hàng | Ngân hàng |
| Thông tin khác | Thông tin khác |

Giá trị của Loại nội dung:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mở | Mở |
| Dựa trên khách hàng | Dựa trên khách hàng |
| Dựa trên hoá đơn | - |

Giá trị của Tiêu chuẩn nội dung:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Odoo | Odoo |
| Châu Âu | Châu hàng |

Giá trị của IPC Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Recoveries | - |
| Deductions | - |
| Retentions (Warranty) | - |
| Retentions (Settlement) | - |

Giá trị của Tên dòng trên hóa đơn điện tử:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mô tả dòng hoá đơn | Mô tả dòng hoá đơn |
| Tên sản phẩm | Tên sản phẩm |

Giá trị của Tuỳ chọn gửi mail/portal cho hóa đơn điện tử:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phiên bản thể hiện | Phiên bản thể hiện |
| Phiên bản chuyển đổi | Phiên bản chuyển đổi |

Giá trị của Hóa đơn Điều chỉnh giảm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đơn giá | Đơn giá |
| Số lượng | Số lượng |

Giá trị của Tính toán đơn giá với chiết khấu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không bao gồm Chiết khấu | Không bao gồm Chiết khấu |
| Bao gồm Chiết khấu | Bao gồm Chiết khấu |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Số thứ tự: mặc định 10
- Loại nội dung: mặc định Dựa trên hoá đơn
- Tiêu chuẩn nội dung: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]
- Dùng dãy số riêng cho điều chỉnh giảm: mặc định True; điền khi đổi Loại
- Cầu nối ngân hàng: mặc định undefined
- Lên lịch hoạt động: mặc định False
- Hiển thị sổ nhật ký trên bảng điều khiển: mặc định True
- Mã màu: mặc định 0
- Không cần chỉ định tài khoản đối ứng: mặc định True
- Tên dòng trên hóa đơn điện tử: mặc định Mô tả dòng hoá đơn
- Thay thế ký tự xuống dòng ở tên dòng của hóa đơn điện tử: mặc định tính lúc tạo mới [Code]
- Tuỳ chọn gửi mail/portal cho hóa đơn điện tử: mặc định Phiên bản thể hiện
- Hóa đơn Điều chỉnh giảm: mặc định Đơn giá
- Tính toán đơn giá với chiết khấu: mặc định Không bao gồm Chiết khấu
- E-Invoice Required Date Invoice: mặc định True
- S-Invoice Push Seller Info: mặc định True
- S-Invoice Discount Only Display Total: mặc định True

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại: hệ thống điền Dùng dãy số riêng cho điều chỉnh giảm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Dãy số giấy báo Có / điều chỉnh giảm (gán thêm khi lưu mới), Dãy số bút toán (gán thêm khi lưu mới), Dãy số bút toán, Mã viết tắt, Tài khoản tạm thời, Số thứ tự thanh toán riêng, Phương thức thanh toán nhận về, Phương thức thanh toán gửi đi, Hóa đơn điện tử, Loại thu, Loại chi, Chủ tài khoản, Chi nhánh, Mẫu hóa đơn điện tử, Loại hoá đơn điện tử, S-Invoice Exclude Quantity and Unit Price on All Lines

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_create_new | luôn hiện | Billing | Chuẩn Odoo | có |
| action_configure_bank_journal | luôn hiện | Billing | Chuẩn Odoo | có |
| action_new_transaction | luôn hiện | Billing | Chuẩn bị ghi đè | có |
| action_create_vendor_bill | luôn hiện | Billing | Chuẩn Odoo | có |
| %(action_account_moves_all_a)d | luôn hiện | - | - | có |
| SETUP | ẩn khi theo điều kiện trên màn hình | system | - | có |
| action_open_reconcile | luôn hiện | account user | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Mở đối chiếu trên Sổ nhật ký
- Ai được chạy: account user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra loại sổ nhật ký:
     - Nếu loại sổ nhật ký không phải là ngân hàng (bank) hoặc tiền mặt (cash), hệ thống mở giao diện Danh sách dòng bút toán với bộ lọc: đã đăng, chưa đối chiếu, nhóm theo tài khoản và nhóm theo đối tác.
     - Nếu loại sổ nhật ký là ngân hàng hoặc tiền mặt, hệ thống mở giao diện Đối chiếu ngân hàng với bộ lọc: dòng bút toán thuộc sổ nhật ký hiện tại, trạng thái đã đăng và chưa đối chiếu.
- Dữ liệu tự lấy: sổ nhật ký lấy từ sổ nhật ký hiện tại
- Kết quả: mở giao diện đối chiếu; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Tạo dòng nhật ký nhanh trên Sổ nhật ký
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra loại sổ nhật ký.
  2. Nếu loại sổ nhật ký là tiền mặt hoặc ngân hàng, hệ thống mở giao diện tạo dòng nhật ký nhanh.
  3. Nếu loại sổ nhật ký khác, hệ thống mở giao diện tạo dòng nhật ký chuẩn của Odoo.
- Dữ liệu tự lấy: default_journal_id lấy từ Sổ nhật ký
- Kết quả: chưa xác định [?]; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu không có mã sổ nhật ký, hệ thống sẽ điền loại sổ nhật ký là "Tổng hợp" (general) nếu đang thực hiện nhập dữ liệu từ tệp tin.
  2. Hệ thống xác định công ty quản lý sổ nhật ký.
  3. Hệ thống kiểm tra và điền các giá trị còn thiếu cho sổ nhật ký.
  4. Hệ thống kiểm tra nếu không có mã số định danh, hệ thống sẽ tạo mới mã số định danh cho sổ nhật ký.
  5. Hệ thống kiểm tra nếu loại sổ nhật ký là "Bán hàng" hoặc "Mua hàng" và có cấu hình cho phép sử dụng mã số định danh hoàn tiền, hệ thống sẽ tạo mới mã số định danh cho hoàn tiền.
  6. Hệ thống thực hiện tạo mới sổ nhật ký với các dữ liệu đã được bổ sung.
- Dữ liệu tự lấy: công ty lấy từ cấu hình hệ thống
- Kết quả: sinh Sổ nhật ký ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Tạo hóa đơn nhà cung cấp trên Sổ nhật ký
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác nhận bước hướng dẫn thiết lập hóa đơn.
  2. Hệ thống tạo mới một bản ghi trong cửa sổ nhập hóa đơn nhà cung cấp.
  3. Hệ thống mở cửa sổ mới hiển thị biểu mẫu nhập hóa đơn nhà cung cấp.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh cửa sổ nhập hóa đơn nhà cung cấp; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Tạo mới Sổ nhật ký trên Sổ nhật ký
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ tạo mới Sổ nhật ký với loại bút toán mặc định dựa trên loại chứng từ hiện tại.
  2. Nếu loại chứng từ là bán hàng, loại bút toán mặc định là hoàn tiền nếu có yêu cầu hoàn tiền, ngược lại là hóa đơn bán hàng.
  3. Nếu loại chứng từ là mua hàng, loại bút toán mặc định là hoàn tiền nếu có yêu cầu hoàn tiền, ngược lại là hóa đơn mua hàng.
  4. Nếu loại chứng từ khác, loại bút toán mặc định là bút toán và hiển thị chế độ không có ngày đến hạn.
- Dữ liệu tự lấy: sổ nhật ký lấy từ ID của chứng từ hiện tại
- Kết quả: sinh Sổ nhật ký ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cấu hình sổ nhật ký ngân hàng trên Sổ nhật ký
- Ai được chạy: Billing. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống gọi chức năng thiết lập tài khoản ngân hàng của công ty
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Dãy số bút toán | "Entry Sequence is not allowed for %(company_name)s." | [?] |
| Lưu thay đổi Dãy số giấy báo Có / điều chỉnh giảm, Dãy số bút toán, Công ty | "On journal '%s', the same sequence is used as Entry Sequence and Credit Note Entry Sequence." | [?] |
| Lưu thay đổi Loại, Tên dòng trên hóa đơn điện tử, Tuỳ chọn gửi mail/portal cho hóa đơn điện tử | "E-Invoice Item must be required for journal %s. Please input E-Invoice Item for journal %s. or Disable E-Invoice" | [?] |
| Lưu thay đổi Loại, Tên dòng trên hóa đơn điện tử, Tuỳ chọn gửi mail/portal cho hóa đơn điện tử | "E-Invoice Send Mail/Portal option must be required for journal %s. Please input E-Invoice Send Mail/Portal option for journal %s. or Disable E-Invoice" | [?] |
| Lưu thay đổi Tài khoản được phép | "Some journal items already exist in this journal but with other accounts than the allowed ones." | [?] |
| Lưu thay đổi Loại, Tài khoản ngân hàng | "The bank account of a bank journal must belong to the same company (%s)." | [?] |
| Lưu thay đổi Loại, Tài khoản ngân hàng | "The holder of a journal's bank account must be the company (%s)." | [?] |
| Lưu thay đổi Công ty | "You can't change the company of your journal since there are some journal entries linked to it." | [?] |
| Lưu thay đổi Loại, Tài khoản mặc định | "The type of the journal's default credit/debit account shouldn't be 'receivable' or 'payable'." | [?] |
| Lưu thay đổi Phương thức thanh toán nhận về, Phương thức thanh toán gửi đi | "Some payment methods supposed to be unique already exists somewhere else. (%s)" | [?] |
| Lưu thay đổi Phương thức thanh toán nhận về, Phương thức thanh toán gửi đi | "You can't have two payment method lines of the same payment type (%s) and with the same name (%s) on a single journal." | [?] |
| Lưu thay đổi Đang hoạt động | "You can not archive a journal containing draft journal entries.  To proceed: 1/ click on the top-right button 'Journal Entries' from this journal form 2/ then filter on 'Draft' entries 3/ select them all and post or delete them through the action menu" | [?] |
| Lưu | "You must first deactivate a payment provider before deleting its journal. Linked providers: %s" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Journal codes must be unique per company." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tiền tệ | Khóa khi thuộc Trường chỉ xem | Không thể sửa |
| Công ty | - | Không sửa tay |
| Mã quốc gia | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chủ tài khoản | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nhóm sổ nhật ký | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Chủ tài khoản | Khóa khi Tài khoản ngân hàng | Không thể sửa |

Thông tin thêm và xóa:
- Hệ thống không cho phép lưu trữ sổ nhật ký có chứa các bút toán ở trạng thái Dự thảo. Để thực hiện, người dùng cần chọn nút Bút toán ở góc trên bên phải, lọc các bút toán Dự thảo, sau đó chọn tất cả và thực hiện các thao tác Đăng ký hoặc Xóa từ menu hành động.
- Hệ thống không cho phép xóa sổ nhật ký nếu có các bút toán đang ở trạng thái Cần hủy hoặc Cần gửi liên kết với định dạng EDI đang bị bỏ chọn.
- Hệ thống không cho phép thay đổi Công ty của sổ nhật ký nếu đã có các bút toán liên kết với sổ nhật ký đó.
- Hệ thống không cho phép thay đổi loại tài khoản mặc định cho nợ/có của sổ nhật ký nếu thuộc loại 'phải thu' hoặc 'phải trả'.
- Hệ thống không cho phép có hai dòng phương thức thanh toán trùng tên và cùng loại trên một sổ nhật ký.
- Hệ thống không cho phép sử dụng cùng một số thứ tự cho cả Số thứ tự bút toán và Số thứ tự giấy báo có.
- Hệ thống yêu cầu nhập Mục hóa đơn điện tử hoặc tùy chọn Gửi thư/Cổng thông tin hóa đơn điện tử nếu chức năng hóa đơn điện tử được bật.

Thông tin xóa:
- Sổ nhật ký không thể xóa khi có các bút toán liên kết.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống hỗ trợ tạo hóa đơn nhà cung cấp thông qua nút Nhập trên bảng điều khiển nếu chưa có hóa đơn nào được tạo.

Khi người dùng nhấn nút Nhập, hệ thống thực hiện các bước sau:
1. Xác nhận bước thiết lập hóa đơn trong quy trình hướng dẫn.
2. Tạo cửa sổ hướng dẫn tải lên hóa đơn.
3. Hiển thị giao diện nhập hóa đơn lần đầu.

> **Lưu ý:** Hệ thống thực hiện các hành động này khi chưa có hóa đơn nào được tạo trong hệ thống.

Các chức năng liên kết khác:
- Tạo bút toán hoặc hóa đơn từ tệp đính kèm.
- Tạo dãy số cho các chứng từ.
- Điền các giá trị còn thiếu cho tài khoản.

Các hành vi liên kết với kho, dự án, lương hoặc các bút toán Nợ/Có cụ thể chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |
| Billing | có | - | - | - |
| Team Approver | có | - | - | - |
| user | có | - | - | - |
| purchase user | có | - | - | - |
| purchase manager | có | - | - | - |
| Administrator | có | - | - | - |
| User: Own Documents Only | có | - | - | - |
| user | có | - | - | - |
| loan user | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên công ty đang chọn cho mọi người dùng. Quy tắc này được gộp từ quyền truy cập của model và các nhóm quyền. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Model có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền như kiểm tra số thứ tự, lấy dữ liệu biểu đồ và tạo hóa đơn nhà cung cấp.

Nhóm quản lý kế toán có quyền chỉnh sửa và tạo mới sổ nhật ký, trong khi các nhóm khác như nhân viên bán hàng, quản lý mua hàng và quản lý kho chỉ có quyền xem. Các nhóm người dùng khác như phê duyệt chi phí hoặc người dùng khoản vay chỉ có quyền xem sổ nhật ký.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò khác ngoài các nhóm trên chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phương thức thanh toán nhận về | Danh sách dòng con của chứng từ | Phương thức thanh toán |
| Phương thức thanh toán gửi đi | Danh sách dòng con của chứng từ | Phương thức thanh toán |
| Loại thu | Danh sách dòng con của chứng từ | Dòng loại thanh toán |
| Loại chi | Danh sách dòng con của chứng từ | Dòng loại thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_journal.md](../../_tech/ke_toan_tai_chinh/account_journal.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
