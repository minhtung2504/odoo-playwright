---
title: Account Move Send
linh_vuc: Kế toán & Tài chính
loai: wizard
model: account.move.send
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Account Move Send

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác nghiệp vụ trên chứng từ và nhấn nút Send & Print để gửi và in chứng từ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Send & Print trên Account Move Send dùng để gửi và in hóa đơn.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi bấm nút Send & Print nếu chưa chọn mẫu email cho chế độ gửi nhiều hóa đơn.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Account Move Send: Nút Send & Print có tác dụng gì?
Cách hỏi khác: Chức năng nút Send & Print; Bấm nút Send & Print hệ thống làm gì
Hệ thống kiểm tra chế độ gửi và cấu hình gửi email để thực hiện gửi và in chứng từ. Nếu gửi nhiều hóa đơn và không chọn tải xuống, hệ thống thiết lập thông tin gửi trên các hóa đơn và kích hoạt tiến trình gửi trong nền. Hệ thống sinh tài liệu hóa đơn và bút toán Nợ/Có theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### Account Move Send: Hệ thống tự động điền những thông tin nào khi lưu?
Cách hỏi khác: Các trường tự động điền; Lưu chứng từ tự điền gì
Hệ thống tự động điền các trường Công ty, Chế độ, Tải xuống, Email, Người nhận, Tiêu đề, Nội dung, Tiện ích tệp đính kèm chính khi lưu. Xem mục Giá trị tự động điền.

#### Account Move Send: Tại sao không thể chỉnh sửa trường Email?
Cách hỏi khác: Không sửa được Email; Chỉnh sửa Email khi nào
Trường Email không thể chỉnh sửa khi chứng từ ở trạng thái Gửi thư chỉ đọc. Xem mục Sửa và xóa theo trạng thái.

#### Account Move Send: Account mò Send: Hệ thống xử lý thế nào nếu gửi đơn lẻ hoặc gửi đồng bộ?
Cách hỏi khác: Quy trình gửi đơn lẻ; Cách gửi đồng bộ
Hệ thống lấy thông tin cấu hình từ cửa sổ gửi hóa đơn, tạo các tài liệu hóa đơn và quản lý lỗi phát sinh trong quá trình tạo tài liệu. Hệ thống thực hiện các bước xử lý bổ sung nếu có lỗi hoặc thành công. Xem mục Nút bấm và chức năng.

#### Account Move Send: Hệ thống có tạo tệp đính kèm không?
Cách hỏi khác: Liên kết tệp đính kèm; Tạo tệp đính kèm hóa đơn
Hệ thống tạo hoặc ghi dữ liệu vào tệp đính kèm thông qua các quy trình liên kết chứng từ hóa đơn, tạo báo cáo động và tạo chứng từ thay thế cho hóa đơn. Các hành động này diễn ra khi hệ thống thực thi các logic liên kết tương ứng với chứng từ hóa đơn. Xem mục Liên kết tệp đính kèm.

#### Account Move Send: Send & Print: Điều kiện gì để gửi nhiều hóa đơn?
Cách hỏi khác: Lỗi khi gửi nhiều hóa đơn; Chọn mẫu email cho hóa đơn
Nếu chọn chế độ gửi nhiều hóa đơn và có chọn gửi email thì phải chọn mẫu email. Nếu thiếu, hệ thống báo "Please select a mail template to send multiple invoices."
Xem mục Quy tắc chặn.

#### Account Move Send: Email: Có thể sửa email khi đã gửi không?
Cách hỏi khác: Chỉnh sửa email trạng thái Gửi thư chỉ đọc; Sửa email sau khi gửi
Không thể sửa trường Email khi chứng từ ở trạng thái Gửi thư chỉ đọc.
Xem mục Sửa và xóa theo trạng thái.

#### Account Move Send: Phân quyền: Nhân viên bán hàng có quyền gì với hóa đơn?
Cách hỏi khác: Quyền của nhân viên bán hàng; Nhân viên bán hàng được làm gì?
Nhân viên bán hàng có quyền đọc, ghi và tạo hóa đơn nhưng không được xóa. Họ chỉ thấy các hóa đơn thuộc quyền quản lý cá nhân hoặc hóa đơn không có người phụ trách.
Xem mục Phân quyền.

#### Account Move Send: Phân quyền: Quản trị viên bán hàng có quyền gì?
Cách hỏi khác: Quyền của quản trị viên bán hàng; Quản trị viên bán hàng được xem gì?
Quản trị viên bán hàng có quyền xem tất cả hóa đơn loại xuất hóa đơn và hoàn tiền.
Xem mục Phân quyền.

#### Account Move Send: Giá trị tự động điền: Những trường nào tự động điền khi lưu?
Cách hỏi khác: Trường tự động điền khi lưu; Các trường tự lấy khi lưu
Các trường Công ty, Chế độ, Tải xuống, Email, Người nhận, Tiêu đề, Nội dung, Tiện ích tệp đính kèm chính sẽ tự động điền khi lưu.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện các thao tác nghiệp vụ trên chứng từ.
2. Người dùng nhấn nút Send & Print để gửi và in chứng từ.

## Hướng dẫn thao tác

1. Nhấn nút Send & Print.
2. Hệ thống thực hiện gửi và in chứng từ.

Kết quả: Chứng từ được gửi và in.

## Kịch bản minh họa

Mức tin cậy: [?]

### Gửi nhiều hóa đơn đồng bộ

Kịch bản này áp dụng khi người dùng chọn chế độ gửi nhiều hóa đơn và thực hiện gửi đồng bộ.

1. Người dùng chọn các hóa đơn cần gửi và thiết lập thông tin cấu hình tại cửa sổ gửi hóa đơn.
2. Người dùng nhấn nút Send & Print.
3. Hệ thống lấy thông tin cấu hình từ cửa sổ gửi hóa đơn.
4. Hệ thống tạo các tài liệu hóa đơn.
5. Hệ thống quản lý lỗi phát sinh trong quá trình tạo tài liệu.
6. Hệ thống thực hiện các bước xử lý bổ sung nếu có lỗi hoặc thành công.
7. Hệ thống sinh tài liệu hóa đơn và thực hiện gửi email.
8. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Số lượng hóa đơn chọn gửi: 5 hóa đơn.
- Các giá trị cấu hình: lấy từ cửa sổ gửi hóa đơn.
- Bút toán Nợ/Có: ghi nhận theo trường cấu hình.

> **Lưu ý:** Các hành động liên kết với các phân hệ kế toán, kho, dự án, lương hoặc các bút toán Nợ/Có cụ thể chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company Id | Chọn công ty quản lý dữ liệu. | Chuẩn Odoo |
| Bút toán | Move Ids | Xem danh sách các bút toán liên quan. | Chuẩn Odoo |
| Chế độ | Mode | Chọn chế độ hoạt động của nghiệp vụ. | Chuẩn Odoo |
| Bật Tải xuống | Enable Download | Kích hoạt tính năng tải xuống. | Chuẩn Odoo |
| Tải xuống | Download | Chọn thực hiện tải xuống. | Chuẩn Odoo |
| Bật Gửi thư | Enable Send Mail | Kích hoạt tính năng gửi thư. | Chuẩn Odoo |
| Email | Email | Chọn thực hiện gửi thư. | Chuẩn Odoo |
| Hiển thị trình soạn thư | Display Mail Composer | Hiển thị trình soạn thảo thư. | Chuẩn Odoo |
| Thông báo cảnh báo gửi thư | Send Mail Warning Message | - | Chuẩn Odoo |
| Gửi thư chỉ đọc | Send Mail Readonly | Thiết lập chế độ chỉ đọc khi gửi thư. | Chuẩn Odoo |
| Sử dụng mẫu | Use template | Chọn mẫu thư có sẵn. | Chuẩn Odoo |
| Ngôn ngữ | Lang | Chọn ngôn ngữ gửi thư. | Chuẩn Odoo |
| Người nhận | Recipients | Chọn danh sách người nhận. | Chuẩn Odoo |
| Tiêu đề | Subject | Nhập tiêu đề thư. | Chuẩn Odoo |
| Nội dung | Contents | Nhập nội dung thư. | Chuẩn Odoo |
| Tiện ích tệp đính kèm chính | Mail Attachments Widget | - | Chuẩn Odoo |
| Hiển thị tiện ích tệp đính kèm | Display Attachments Widget | Hiển thị tiện ích tệp đính kèm. | Chuẩn Odoo |
| Tệp đính kèm không được hỗ trợ | Attachments Not Supported | - | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Tự tính | tự tính từ Bút toán (có lưu) | - | Luôn sửa được |
| Bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ | Tự tính | tự tính từ Bút toán (có lưu) | - | Luôn sửa được |
| Bật Tải xuống | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| Tải xuống | Tự tính | tự tính từ Bật Tải xuống (có lưu) | - | Luôn sửa được |
| Bật Gửi thư | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| Email | Tự tính | tự tính từ Bật Gửi thư (có lưu) | - | Khóa khi Gửi thư chỉ đọc |
| Hiển thị trình soạn thư | Tự tính | tự tính từ Email | - | Luôn sửa được |
| Thông báo cảnh báo gửi thư | Tự tính | tự tính từ Email | - | Luôn sửa được |
| Gửi thư chỉ đọc | Tự tính | tự tính từ Email | - | Luôn sửa được |
| Sử dụng mẫu | Người dùng nhập | - | Khi Chế độ là Nhiều hoá đơn | Luôn sửa được |
| Ngôn ngữ | Tự tính | tự tính từ Sử dụng mẫu | - | Luôn sửa được |
| Người nhận | Tự tính | tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu) | - | Luôn sửa được |
| Tiêu đề | Tự tính | tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu) | Khi Email và Chế độ là Một hoá đơn | Luôn sửa được |
| Nội dung | Tự tính | tự tính từ Sử dụng mẫu, Ngôn ngữ (có lưu) | - | Luôn sửa được |
| Tiện ích tệp đính kèm chính | Tự tính | tự tính từ Sử dụng mẫu (có lưu) | - | Luôn sửa được |
| Hiển thị tiện ích tệp đính kèm | Tự tính | tự tính từ Email | - | Luôn sửa được |
| Tệp đính kèm không được hỗ trợ | Tự tính | tự tính từ Hiển thị tiện ích tệp đính kèm, Tiện ích tệp đính kèm chính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Chế độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Một hoá đơn | Cho phép lập hoá đơn cho một đơn hàng |
| Nhiều hoá đơn | Cho phép lập hoá đơn cho nhiều đơn hàng |

## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty, Chế độ, Tải xuống, Email, Người nhận, Tiêu đề, Nội dung, Tiện ích tệp đính kèm chính

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send & Print | luôn hiện | - | Chuẩn Odoo | có |

#### Send & Print
- Kích hoạt: nút Send & Print trên Account Move Send
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Nếu chế độ gửi là gửi nhiều hóa đơn và có chọn gửi email thì phải chọn mẫu email. Thiếu thì hệ thống báo "Please select a mail template to send multiple invoices."
- Các bước xử lý:
  1. Hệ thống kiểm tra chế độ gửi và cấu hình gửi email.
  2. Nếu gửi nhiều hóa đơn và không chọn tải xuống, hệ thống thiết lập thông tin gửi trên các hóa đơn và kích hoạt tiến trình gửi trong nền.
  3. Nếu gửi đồng bộ hoặc gửi đơn lẻ, hệ thống thực hiện các bước sau:
     - Lấy thông tin cấu hình từ cửa sổ gửi hóa đơn.
     - Tạo các tài liệu hóa đơn.
     - Quản lý lỗi phát sinh trong quá trình tạo tài liệu.
     - Thực hiện các bước xử lý bổ sung nếu có lỗi hoặc thành công.
- Dữ liệu tự lấy: các giá trị cấu hình từ cửa sổ gửi hóa đơn
- Kết quả: sinh tài liệu hóa đơn; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email, tạo tài liệu hóa đơn
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Send & Print | "Please select a mail template to send multiple invoices." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Email | Gửi thư chỉ đọc | Không thể sửa |

Chi tiết điều kiện:
*   Trường Email không thể chỉnh sửa khi chứng từ ở trạng thái Gửi thư chỉ đọc.
*   Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
*   Chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

Hệ thống thực hiện các hành động liên kết sau khi phát sinh chứng từ:

### Liên kết tệp đính kèm
Hệ thống tạo hoặc ghi dữ liệu vào tệp đính kèm thông qua các quy trình:
- Liên kết chứng từ hóa đơn.
- Tạo báo cáo động.
- Tạo chứng từ thay thế cho hóa đơn.

Các hành động này diễn ra khi hệ thống thực thi các logic liên kết tương ứng với chứng từ hóa đơn.

> **Lưu ý:** Các hành động liên kết với các phân hệ kế toán, kho, dự án, lương hoặc các bút toán Nợ/Có cụ thể chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing | có | có | có | có |
| User: Own Documents Only | có | có | có | - |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm kế toán chỉ có quyền đọc và chỉnh sửa hóa đơn. Nhân viên bán hàng chỉ thấy các hóa đơn thuộc quyền quản lý cá nhân hoặc hóa đơn không có người phụ trách. Quản trị viên bán hàng có quyền xem tất cả hóa đơn loại xuất hóa đơn và hoàn tiền.

Quy tắc lọc bản ghi áp dụng cho mọi người trong nhóm. Hệ thống gộp quyền từ các nhóm khác nhau; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống có trường Công ty và áp dụng quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo luồng nghiệp vụ.

Nhóm kế toán có quyền đọc, ghi, tạo và xóa hóa đơn. Nhân viên bán hàng có quyền đọc, ghi và tạo hóa đơn nhưng không được xóa. Quản trị viên bán hàng có quyền đọc hóa đơn. Các quyền cụ thể khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-052 | Hệ thống thay đổi logic gửi hóa đơn điện tử tại Việt Nam bằng cách bỏ qua hàm chuẩn của Odoo khi xử lý file đính kèm. Việc này được thực hiện để đảm bảo các tệp tin hóa đơn điện tử được gán đúng vị trí và cập nhật trạng thái gửi hóa đơn. | Thay đổi hành vi chuẩn của Odoo để đáp ứng yêu cầu nghiệp vụ đặc thù của Việt Nam. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_move_send.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi logic nghiệp vụ bắt buộc. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_move_send.md](../../_tech/ke_toan_tai_chinh/account_move_send.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
