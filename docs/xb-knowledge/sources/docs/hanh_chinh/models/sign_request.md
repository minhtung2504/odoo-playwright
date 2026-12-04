---
title: Yêu cầu chữ ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.request
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Yêu cầu chữ ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống cho phép tạo yêu cầu chữ ký và gửi cho người ký.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp -> Đã gửi -> Đã ký xong / Bị từ chối / Đã huỷ / Đã hết hạn
- [Trường và công thức chính](#công-thức-tính): Số lượng yêu cầu: Tổng số lượng các mục yêu cầu ký. Số lượng đang chờ: Số lượng các mục yêu cầu ký có trạng thái là đã gửi. Số lượng đã hoàn tất: Tổng số lượng yêu cầu - Số lượng đang chờ. Tiến độ: Số lượng đã hoàn tất / Số lượng yêu cầu. Ngày hoàn tất: Ngày ký của mục yêu cầu ký có ngày ký gần nhất nếu không có mục nào đang chờ. Cần chữ ký của tôi: Có hoặc không dựa trên việc kiểm tra mục yêu cầu ký thuộc về người dùng hiện tại và có trạng thái đã gửi. Nhắc nhở: Số lượng nhắc nhở * (1 nếu Đơn vị nhắc nhở là ngày thì là 1, nếu không phải là 1/24).
- [Nút chính](#nút-bấm-và-chức-năng): Resend: Gửi lại thông báo nhắc nhở và cập nhật Nhắc nhở cuối cùng và Số lần nhắc lại. Sign: Mở giao diện ký cho các yêu cầu chữ ký đã xác định. Download: Tạo tệp đính kèm hoàn thiện và trả về đường dẫn tải xuống hoặc file nén. Cancel: Cập nhật trạng thái thành Đã huỷ và thực hiện huỷ cho các mục yêu cầu chữ ký liên quan. Preview: Mở giao diện ký dựa trên thông tin định danh của chứng từ. Tạo mới: Thiết lập các thẻ của yêu cầu chữ ký dựa đến mẫu chữ ký và gửi quyền truy cập chữ ký.
- [Chặn chính](#quy-tắc-chặn): Bấm nút Download hoặc Download Document khi không chọn chứng từ hệ thống báo You should select at least one document to download.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu chữ ký: Làm thế nào để hủy một yêu cầu chữ ký?
Cách hỏi khác: Hủy yêu cầu; Nút Cancel
Hệ thống cập nhật trạng thái thành **Đã huỷ** và vô hiệu hóa các quyền truy cập. Khi nhấn nút **Cancel**, hệ thống cập nhật trường **Mã truy cập** và **Trạng thái** thành **Đã huỷ**, thực hiện huỷ cho các mục yêu cầu chữ ký liên quan, xóa các hoạt động cho người ký thuộc nhóm người dùng ký và tạo bản ghi nhật ký với hành động huỷ. Lưu ý: Hệ thống giữ lại tất cả các chữ ký đã hoàn thành của yêu cầu này và vô hiệu hóa mọi quyền truy cập đã gửi. Xem mục **Cancel**.

#### Yêu cầu chữ ký: Tại sao không thể tải xuống tài liệu?
Cách hỏi khác: Lỗi tải xuống; Không bấm được nút Download
Hệ thống yêu cầu chọn ít nhất một chứng từ để tải xuống. Nếu không chọn chứng từ nào, hệ thống báo lỗi "You should select at least one document to download." Xem mục **Quy tắc chặn**.

#### Yêu cầu chữ ký: Nút Sign hiển thị trong trường hợp nào?
Cách hỏi khác: Khi nào hiện nút Sign; Điều kiện hiện nút Sign
Nút **Sign** hiển thị khi trạng thái không phải là **Đã gửi** hoặc khi không cần chữ ký của người dùng. Xem mục **Quy trình**.

#### Yêu cầu chữ ký: Làm thế nào để xem trước nội dung yêu cầu chữ ký?
Cách hỏi khác: Xem trước; Nút Preview
Hệ thống mở giao diện ký dựa trên thông tin định danh của chứng từ. Khi nhấn nút **Preview**, hệ thống lọc các mục yêu cầu trong danh sách mục yêu cầu của chứng từ dựa trên điều kiện: không có đối tác hoặc có đối tác là người dùng hiện tại và trạng thái là **Đã gửi**. Xem mục **Preview**.

#### Yêu cầu chữ ký: Làm thế nào để tải xuống tài liệu khi có nhiều chứng từ?
Cách hỏi khác: Tải xuống nhiều file; Download nhiều chứng từ
Hệ thống trả về đường dẫn tải xuống dạng file nén (zip). Khi nhấn nút **Download**, nếu chọn từ 2 chứng từ trở lên, hệ thống trả về đường dẫn tải xuống dạng file nén (zip). Xem mục **Download**.

#### Yêu cầu chữ ký: Làm thế nào để ký ngay khi chưa chia sẻ liên kết?
Cách hỏi khác: Ký ngay; Nút Sign Now
Hệ thống cho phép thực hiện ký ngay khi không có **Chia sẻ liên kết**. Nhấn nút **Sign Now** khi trạng thái không phải là **Chia sẻ liên kết**. Xem mục **Ký và Chia sẻ**.

#### Yêu cầu chữ ký: Làm thế nào để dừng chia sẻ liên kết?
Cách hỏi khác: Dừng chia sẻ; Nút Stop Sharing
Hệ thống dừng chia sẻ liên kết khi trạng thái không phải là **Đã chia sẻ**. Nhấn nút **Stop Sharing** khi trạng thái khác **Đã chia sẻ**. Xem mục **Ký và Chia sẻ**.

#### Yêu cầu chữ ký: Cách tính trường Cần chữ ký của tôi?
Cách hỏi khác: Làm sao biết có cần chữ ký của tôi không?; Kiểm tra trường Cần chữ ký của tôi.
Hệ thống kiểm tra xem có mục yêu cầu ký nào thuộc về người dùng hiện tại, có trạng thái 'đã gửi' và đã gửi email hay không.
Xem mục Công thức tính.

#### Yêu cầu chữ ký: Cách tính trường Nhắc nhở?
Cách hỏi khác: Công thức tính nhắc nhở là gì?; Tính trường Nhắc nhở thế nào?
**Nhắc nhở** được tính bằng [Số lượng nhắc nhở] * (1 nếu Đơn vị nhắc nhở là 'ngày' thì là 1, nếu không phải là 1/24).
Xem mục Công thức tính.

#### Yêu cầu chữ ký: Trường Nhắc nhở cuối cùng và Số lần nhắc lại lấy từ đâu?
Cách hỏi khác: Nút Resend cập nhật trường nào?; Nhấn Resend thì hệ thống lấy dữ liệu gì?
Khi nhấn nút **Resend**, hệ thống cập nhật **Nhắc nhở cuối cùng** là thời điểm hiện tại và tăng **Số lần nhắc lại** lên 1 đơn vị.
Xem mục Nút bấm và chức năng > Resend.

#### Yêu cầu chữ ký: Trường Mã truy cập lấy từ đâu khi hủy yêu cầu?
Cách hỏi khác: Khi bấm Cancel lấy Mã truy cập ở đâu?; Mã truy cập lấy từ đâu?
**Mã truy cập** lấy từ hàm tạo mã truy cập mặc định.
Xem mục Nút bấm và chức năng > Cancel.

#### Yêu cầu chữ ký: Hệ thống có ghi nhận lịch sử khi hủy yêu cầu không?
Cách hỏi khác: Hủy yêu cầu có lưu lịch sử không?; Khi hủy có ghi lại gì không?
Khi thực hiện hủy yêu cầu, hệ thống cập nhật trạng thái thành **Đã hủy**, hủy các hoạt động dành cho người ký và ghi nhận hành động hủy vào **Lịch sử truy cập yêu cầu chữ ký**.
Xem mục Liên kết phân hệ khác > Ghi nhận lịch sử và trạng thái.

#### Yêu cầu chữ ký: Hệ thống có gửi thông báo khi thực hiện gửi thư điện tử không?
Cách hỏi khác: Gửi thư điện tử có thông báo không?; Có gửi thông báo khi gửi email không?
Hệ thống gửi thông báo qua **Chứng từ khác** khi thực hiện gửi thư điện tử.
Xem mục Liên kết phân hệ khác > Gửi thông báo và tệp đính kèm.

#### Yêu cầu chữ ký: Dữ liệu trên báo cáo Activity Logs lấy từ đâu?
Cách hỏi khác: Báo cáo Activity Logs lấy dữ liệu từ đâu?; Nguồn dữ liệu của Activity Logs là gì?
Nguồn dữ liệu là dữ liệu từ **Yêu cầu chữ ký**.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Sign ‣ Documents ‣ All documents.

Các danh mục cần khai báo trước:
- Mẫu
- Công ty được sử dụng để liên lạc
- Mẫu email ký số
- Mẫu email ký số hoàn tất tài liệu
- Yêu cầu cha
- Source Company

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã gửi -> Đã ký xong / Bị từ chối / Đã huỷ / Đã hết hạn

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

Các bước chính của chức năng:
1. Người gửi tạo yêu cầu chữ ký và gửi cho người ký.
2. Người ký nhận được thông báo và thực hiện ký.
3. Hệ thống cập nhật trạng thái dựa trên hành động của người ký.
4. Người gửi có thể gửi lại nhắc nhở hoặc tải xuống tài liệu.

Nút **Resend** gửi lại thông báo nhắc nhở. Khi nhấn nút này, hệ thống cập nhật trường **Nhắc nhở cuối cùng** và **Số lần nhắc lại**.
Nút **Stop Sharing** dừng chia sẻ liên kết khi trạng thái không phải là **Đã chia sẻ**.
Nút **Sign Now** cho phép ký ngay khi không có **Chia sẻ liên kết**.
Nút **Preview** cho phép xem trước nội dung.
Nút **Download** cho phép tải xuống tài liệu khi trạng thái không phải là **Đã ký xong**.
Nút **Cancel** cho phép hủy yêu cầu khi trạng thái không thuộc **Đã gửi** hoặc **Đã ký xong**. Hệ thống hiển thị xác nhận: This will keep all the already completed signature of this request and disable every sent access, are you sure?
Nút **Sign** hiển thị khi không **Cần chữ ký của tôi** hoặc **Trạng thái khác Đã gửi**. [Code]

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu All documents, Waiting for me hoặc My requests.
2. Chọn tạo mới yêu cầu chữ ký.
3. Nhập thông tin vào các trường bắt buộc: Mẫu và Tên tài liệu.
4. Hệ thống lưu bản ghi mới.

### Xem trước và Tải xuống
1. Chọn yêu cầu chữ ký cần xem.
2. Nhấn nút Preview để xem nội dung.
3. Nhấn nút Download để tải xuống tài liệu.
4. Nhấn nút Download Document nếu trạng thái hiện tại khác Đã ký xong.

### Ký và Chia sẻ
1. Nhấn nút Sign Now khi trạng thái không phải là Chia sẻ liên kết.
2. Nhấn nút sign khi trạng thái không phải là Cần chữ ký của tôi hoặc Đã gửi.
3. Nhấn nút Stop Sharing khi trạng thái khác Đã chia sẻ.

### Gửi lại nhắc nhở
1. Nhấn nút Resend.
2. Hệ thống cập nhật trường Nhắc nhở cuối cùng và Số lần nhắc lại.

### Hủy yêu cầu
1. Nhấn nút Cancel.
2. Hệ thống hiển thị thông báo xác nhận: "This will keep all the already completed signature of this request and disable every sent access, are you sure?".
3. Hệ thống thực hiện hủy khi trạng thái không thuộc Đã gửi hoặc Đã ký xong.

## Kịch bản minh họa

Kịch bản này mô tả quá trình người gửi gửi lại thông báo nhắc nhở cho một yêu cầu chữ ký đang ở trạng thái Đã gửi.

1. Người gửi chọn yêu cầu chữ ký có trạng thái Đã gửi.
2. Người gửi nhấn nút Resend.
3. Hệ thống kiểm tra tính hợp lệ của người gửi.
4. Hệ thống lấy các mục yêu cầu chữ ký tiếp theo và thực hiện gửi quyền truy cập chữ ký.
5. Hệ thống cập nhật trường Nhắc nhở cuối cùng là thời điểm hiện tại.
6. Hệ thống tăng trường Số lần nhắc lại lên 1 đơn vị.
7. Hệ thống ghi lại nội dung vào phần bình luận.

Kết quả:
*   Trạng thái yêu cầu giữ nguyên là Đã gửi.
*   Trường Nhắc nhở cuối cùng và Số lần nhắc lại được cập nhật.
*   Không có chứng từ mới được sinh ra.
*   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản tải xuống tài liệu đính kèm

Kịch bản này mô tả quá trình người dùng tải xuống các chứng từ liên quan đến yêu cầu chữ ký khi trạng thái không phải là Đã ký xong.

1. Người dùng chọn ít nhất một chứng từ trong yêu cầu chữ ký.
2. Người dùng nhấn nút Download.
3. Hệ thống kiểm tra các chứng từ được chọn.
4. Nếu chứng từ chưa có tệp đính kèm hoàn thiện, hệ thống thực hiện tạo tệp đính kèm hoàn thiện.
5. Hệ thống xác định số lượng chứng từ được chọn.
6. Nếu chọn 1 chứng từ, hệ thống trả về đường dẫn tải xuống cho chứng từ đó.
7. Nếu chọn từ 2 chứng từ trở lên, hệ thống trả về đường dẫn tải xuống dạng file nén (zip).

Kết quả:
*   Người dùng nhận được đường dẫn tải xuống.
*   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các bút toán hoặc phiếu kho liên quan đến kế toán, kho, dự án và lương chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (43 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mẫu | Template | Chọn mẫu chữ ký để áp dụng cho yêu cầu. | Tùy chỉnh Xboss |
| Chủ đề email | Email Subject | Nhập tiêu đề cho nội dung email. | Tùy chỉnh Xboss |
| Tên tài liệu | Document Name | Đặt tên cho tài liệu gửi đi. | Tùy chỉnh Xboss |
| Token bảo mật | Security Token | - | Tùy chỉnh Xboss |
| Chia sẻ liên kết | Share Link | - | Tùy chỉnh Xboss |
| Người ký | Signers | Danh sách người ký và thông tin liên quan. | Tùy chỉnh Xboss |
| Trạng thái | State | Theo dõi trạng thái hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Tài liệu đã hoàn thành | Completed Document | Lưu trữ tài liệu sau khi hoàn tất. | Tùy chỉnh Xboss |
| Gửi yêu cầu | Sent Requests | Số lượng yêu cầu đang chờ xử lý. | Tùy chỉnh Xboss |
| Chữ ký đã hoàn thành | Completed Signatures | Số lượng chữ ký đã hoàn thành. | Tùy chỉnh Xboss |
| Chữ ký được yêu cầu | Requested Signatures | Tổng số chữ ký được yêu cầu. | Tùy chỉnh Xboss |
| Mức độ | Progress | Theo dõi tiến độ thực hiện. | Tùy chỉnh Xboss |
| Ký tên đã bắt đầu | Signature Started | Xác nhận việc ký tên đã bắt đầu. | Tùy chỉnh Xboss |
| Tính toàn vẹn của yêu cầu Chữ ký | Integrity of the Sign request | Kiểm tra tính toàn vẹn của yêu cầu. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Đánh dấu yêu cầu đang hoạt động. | Tùy chỉnh Xboss |
| Yêu thích của | Favorite of | Danh sách người dùng yêu thích. | Tùy chỉnh Xboss |
| Màu sắc | Color | - | Tùy chỉnh Xboss |
| Yêu cầu thông tin mục | Request Item Infos | - | Tùy chỉnh Xboss |
| Ngày hoạt động cuối cùng | Last Action Date | Thời điểm hoạt động cuối cùng của yêu cầu. | Tùy chỉnh Xboss |
| Ngày hoàn tất | Completion Date | Ngày hoàn tất việc ký. | Tùy chỉnh Xboss |
| Công ty được sử dụng để liên lạc | Company used for communication | Chọn công ty dùng để liên lạc. | Tùy chỉnh Xboss |
| Nhật ký | Logs | Xem lịch sử các hoạt động liên quan. | Tùy chỉnh Xboss |
| Thẻ | Tags | Gán các thẻ phân loại cho yêu cầu. | Tùy chỉnh Xboss |
| Sao chép tới | Copy to | Danh sách người nhận bản sao. | Tùy chỉnh Xboss |
| sign.message | sign.message | Nội dung thông báo hoặc trao đổi. | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | Danh sách các tệp đính kèm. | Tùy chỉnh Xboss |
| Tài liệu đã hoàn thành | Completed Documents | Danh sách tệp đính kèm của tài liệu hoàn thành. | Tùy chỉnh Xboss |
| Cần chữ ký của tôi | Need My Signature | - | Tùy chỉnh Xboss |
| Có hiệu lực đến | Valid Until | Thời hạn có hiệu lực của yêu cầu. | Tùy chỉnh Xboss |
| Nhắc nhở | Reminder | - | Tùy chỉnh Xboss |
| Đơn vị nhắc nhở | Reminder Unit | Chọn đơn vị thời gian nhắc nhở. | Tùy chỉnh Xboss |
| Nhắc nhở | Reminder Count | Số lần nhắc nhở tự động. | Tùy chỉnh Xboss |
| Nhắc nhở cuối cùng | Last reminder | Thời điểm nhắc nhở cuối cùng. | Tùy chỉnh Xboss |
| Source Request Model | Source Request Model | - | Tùy chỉnh Xboss |
| Source Request ID | Source Request ID | - | Tùy chỉnh Xboss |
| To Check | To Check | Kích hoạt kiểm tra lỗi cho yêu cầu. | Tùy chỉnh Xboss |
| Mẫu email ký số | Signature Email Template | Chọn mẫu email gửi yêu cầu ký. | Tùy chỉnh Xboss |
| Mẫu email ký số hoàn tất tài liệu | Signature Completed Document Email Template | Chọn mẫu email thông báo hoàn tất. | Tùy chỉnh Xboss |
| Yêu cầu cha | Parent Request | Liên kết với yêu cầu cha. | Tùy chỉnh Xboss |
| Yêu cầu phụ thuộc | Depend Requests | Danh sách các yêu cầu phụ thuộc. | Tùy chỉnh Xboss |
| Source Company | Source Company | - | Tùy chỉnh Xboss |
| Nhân viên nhận bản sao (Email riêng tư) | Copy to (Employees) | Nhận bản sao qua email riêng tư khi văn bản được ký hoặc từ chối. | Tùy chỉnh Xboss |
| Số lần nhắc lại | Reminder Times | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mẫu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Chủ đề email | Người dùng nhập | - | - | Luôn sửa được |
| Tên tài liệu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Token bảo mật | Hệ thống điền | mặc định _default_access_token | Luôn bắt buộc | Không sửa tay |
| Chia sẻ liên kết | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Người ký | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Người dùng nhập | mặc định Đã gửi | - | Khóa khi luôn khóa trên một số màn hình |
| Tài liệu đã hoàn thành | Hệ thống điền | - | - | Không sửa tay |
| Gửi yêu cầu | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chữ ký đã hoàn thành | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chữ ký được yêu cầu | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Mức độ | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Ký tên đã bắt đầu | Tự tính | tự tính | - | Luôn sửa được |
| Tính toàn vẹn của yêu cầu Chữ ký | Tự tính | điền khi đổi Mức độ, Ký tên đã bắt đầu; tự tính | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Yêu thích của | Người dùng nhập | - | - | Luôn sửa được |
| Màu sắc | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu thông tin mục | Tự tính | tự tính | - | Luôn sửa được |
| Ngày hoạt động cuối cùng | Tự lấy | lấy từ chứng từ liên quan | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày hoàn tất | Tự tính | tự tính | - | Luôn sửa được |
| Công ty được sử dụng để liên lạc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhật ký | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Sao chép tới | Tự tính | tự tính | - | Luôn sửa được |
| sign.message | Người dùng nhập | - | - | Luôn sửa được |
| Tệp đính kèm | Hệ thống điền | - | - | Không sửa tay |
| Tài liệu đã hoàn thành | Hệ thống điền | - | - | Không sửa tay |
| Cần chữ ký của tôi | Tự tính | tự tính từ Uid | - | Khóa khi luôn khóa trên một số màn hình |
| Có hiệu lực đến | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] |
| Nhắc nhở | Tự tính | tự tính từ Nhắc nhở, Đơn vị nhắc nhở (có lưu) | - | Luôn sửa được |
| Đơn vị nhắc nhở | Người dùng nhập | mặc định Ngày | - | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] |
| Nhắc nhở | Người dùng nhập | mặc định 0 | - | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] |
| Nhắc nhở cuối cùng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Source Request Model | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Source Request ID | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| To Check | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu email ký số | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu email ký số hoàn tất tài liệu | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu cha | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu phụ thuộc | Người dùng nhập | - | - | Luôn sửa được |
| Source Company | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên nhận bản sao (Email riêng tư) | Người dùng nhập | - | - | Luôn sửa được |
| Số lần nhắc lại | Người dùng nhập | mặc định 0 | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã chia sẻ | Đã gửi link chia sẻ cho người ký |
| Đã gửi | - |
| Đã ký xong | Chứng từ đã được ký đầy đủ |
| Bị từ chối | Người ký từ chối yêu cầu ký |
| Đã huỷ | Chứng từ bị hủy bỏ |
| Đã hết hạn | Chứng từ yêu cầu ký bị hết hạn |

Giá trị của Đơn vị nhắc nhở:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | - |
| Giờ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Token bảo mật: mặc định _default_access_token
- Trạng thái: mặc định Đã gửi
- Đang hoạt động: mặc định True
- Công ty được sử dụng để liên lạc: mặc định tính lúc tạo mới [Code]
- Đơn vị nhắc nhở: mặc định Ngày
- Nhắc nhở: mặc định 0
- Nhắc nhở cuối cùng: mặc định tính lúc tạo mới [Code]
- Số lần nhắc lại: mặc định 0

Khi chọn hoặc đổi trường trên form:
- Khi đổi Mức độ, Ký tên đã bắt đầu: hệ thống điền Tính toàn vẹn của yêu cầu Chữ ký

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Source Request ID (gán thêm khi lưu mới), Source Request Model (gán thêm khi lưu mới), Gửi yêu cầu, Chữ ký đã hoàn thành, Chữ ký được yêu cầu, Nhắc nhở

Khi bấm nút:
- Resend: ghi Nhắc nhở cuối cùng, Số lần nhắc lại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Resend | luôn hiện | - | Tùy chỉnh Xboss | có |
| Download | luôn hiện | - | Tùy chỉnh Xboss | có |
| Stop Sharing | ẩn khi Trạng thái khác Đã chia sẻ | - | - | có |
| sign | ẩn khi không Cần chữ ký của tôi hoặc Trạng thái khác Đã gửi | - | Tùy chỉnh Xboss | có |
| Preview | luôn hiện | - | Tùy chỉnh Xboss | có |
| Download Document | ẩn khi Trạng thái khác Đã ký xong | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái không thuộc (Đã gửi, Đã ký xong) | - | Tùy chỉnh Xboss | có |
| Sign Now | ẩn khi không Chia sẻ liên kết | - | Tùy chỉnh Xboss | có |

#### Resend
- Kích hoạt: nút Resend trên Yêu cầu chữ ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đã gửi.
- Các bước xử lý:
  1. Hệ thống kiểm tra tính hợp lệ của người gửi.
  2. Hệ thống lấy các mục yêu cầu chữ ký tiếp theo và thực hiện gửi quyền truy cập chữ ký.
  3. Hệ thống cập nhật Nhắc nhở cuối cùng là thời điểm hiện tại.
  4. Hệ thống tăng Số lần nhắc lại lên 1 đơn vị.
- Dữ liệu tự lấy: không có
- Kết quả: Nhắc nhở cuối cùng và Số lần nhắc lại được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút sign trên Yêu cầu chữ ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không phải Đã gửi hoặc không Cần chữ ký của tôi.
- Các bước xử lý:
  1. Hệ thống xác định danh sách các yêu cầu chữ ký cần ký dựa trên người dùng hiện tại hoặc các yêu cầu không có đối tác hoặc yêu cầu có trạng thái Đã gửi và có đối tác là người dùng hiện tại.
  2. Hệ thống mở giao diện ký cho các yêu cầu chữ ký đã xác định.
  3. Hệ thống thiết lập quyền chỉnh sửa mẫu dựa trên việc mẫu không bị đóng và phương thức xác thực của vai trò không phải là ký của tôi.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Download
- Kích hoạt: nút Download trên Yêu cầu chữ ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chọn ít nhất một chứng từ. Thiếu thì hệ thống báo "You should select at least one document to download."
- Các bước xử lý:
  1. Hệ thống kiểm tra các chứng từ được chọn
  2. Nếu chứng từ chưa có tệp đính kèm hoàn thiện, hệ thống thực hiện tạo tệp đính kèm hoàn thiện
  3. Hệ thống xác định số lượng chứng từ được chọn
  4. Nếu chọn 1 chứng từ, hệ thống trả về đường dẫn tải xuống cho chứng từ đó
  5. Nếu chọn từ 2 chứng từ trở lên, hệ thống trả về đường dẫn tải xuống dạng file nén (zip)
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Yêu cầu chữ ký
- Ai được chạy: không xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Đã gửi, Đã ký xong).
- Các bước xử lý:
  1. Cập nhật trường Mã truy cập và Trạng thái thành Đã huỷ.
  2. Thực hiện huỷ cho các mục yêu cầu chữ ký liên quan.
  3. Xóa các hoạt động cho người ký thuộc nhóm người dùng ký.
  4. Tạo bản ghi nhật ký với hành động huỷ.
- Dữ liệu tự lấy: Mã truy cập lấy từ hàm tạo mã truy cập mặc định
- Kết quả: Trạng thái đổi thành Đã huỷ; sinh bản ghi nhật ký ở trạng thái Đã huỷ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: xóa hoạt động cho người ký; ghi nhật ký hành động
- Hoàn tác: không hoàn tác được
> **Quan trọng:** Hệ thống sẽ giữ lại tất cả các chữ ký đã hoàn thành của yêu cầu này và vô hiệu hóa mọi quyền truy cập đã gửi, bạn có chắc chắn không?

#### Preview
- Kích hoạt: nút Preview trên Yêu cầu chữ ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lọc các mục yêu cầu trong danh sách mục yêu cầu của chứng từ dựa trên điều kiện: không có đối tác hoặc có đối tác là người dùng hiện tại và trạng thái là Đã gửi.
  2. Hệ thống mở giao diện ký dựa trên thông tin định danh của chứng từ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: yêu cầu chữ ký phải có ít nhất một mục yêu cầu chữ ký. Thiếu thì hệ thống báo "A valid sign request needs at least one sign request item"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái sẵn sàng của mẫu chữ ký
  2. Hệ thống kiểm tra sự tồn tại của các mục yêu cầu chữ ký
  3. Hệ thống thiết lập các thẻ của yêu cầu chữ ký dựa trên mẫu chữ ký
  4. Hệ thống cập nhật mô hình và ID của tệp đính kèm
  5. Hệ thống đăng ký nhận thông báo cho các đối tác liên quan đến các mục yêu cầu chữ ký
  6. Hệ thống ghi lại nhật ký hành động tạo mới
  7. Hệ thống gửi quyền truy cập chữ ký nếu không có yêu cầu bỏ qua gửi email
- Dữ liệu tự lấy: Thẻ lấy từ mẫu chữ ký
- Kết quả: tạo mới yêu cầu chữ ký ở trạng thái Đã chia sẻ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi nhật ký hành động; gửi quyền truy cập chữ ký; đăng ký nhận thông báo
- Hoàn tác: không hoàn tác được

## Công thức tính

Số lượng yêu cầu
*   Số lượng yêu cầu: Tổng số lượng các mục yêu cầu ký.
*   Số lượng đang chờ: Số lượng các mục yêu cầu ký có trạng thái là 'đã gửi'.
*   Số lượng đã hoàn tất: Số lượng yêu cầu = Tổng số lượng yêu cầu - Số lượng đang chờ.

Tiến độ
*   Tiến độ: [Số lượng đã hoàn tất] / [Số lượng yêu cầu]
*   Ngày hoàn tất: Ngày ký của mục yêu cầu ký có ngày ký gần nhất, nếu không có mục nào đang chờ.

Cần chữ ký của tôi
*   Cần chữ ký của tôi: Có hoặc không. Hệ thống kiểm tra xem có mục yêu cầu ký nào thuộc về người dùng hiện tại, có trạng thái 'đã gửi' và đã gửi email hay không.

Nhắc nhở
*   Nhắc nhở: [Số lượng nhắc nhở] * (1 nếu Đơn vị nhắc nhở là 'ngày' thì là 1, nếu không phải là 1/24).

Tính toàn vẹn của yêu cầu Chữ ký
*   Không có.

Các trường hợp biên
*   Ngày hoàn tất: Nếu có mục đang chờ, trường này sẽ không hiển thị giá trị.
*   Chia sẻ liên kết: Chỉ hiển thị khi trạng thái là 'đã chia sẻ'.

Ví dụ minh họa
*   Số liệu minh họa: Một yêu cầu có 5 mục yêu cầu ký. Trong đó có 2 mục đang chờ.
*   Kết quả:
    *   Số lượng yêu cầu: 5
    *   Số lượng đang chờ: 2
    *   Số lượng đã hoàn tất: 3
    *   Tiến độ: 3 / 5
    *   Cần chữ ký của tôi: Có (nếu người dùng hiện tại là người cần ký trong 2 mục đang chờ).

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Download | "You should select at least one document to download." | [?] |
| Bấm nút Download Document | "You should select at least one document to download." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mẫu | Khóa khi luôn khóa trên một số màn hình | - |
| Tên tài liệu | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | - |
| Token bảo mật | Không sửa tay | - |
| Chia sẻ liên kết | Khóa khi luôn khóa trên một số màn hình | - |
| Người ký | Khóa khi luôn khóa trên một số màn hình | - |
| Trạng thái | Khóa khi luôn khóa trên một số màn hình | - |
| Tài liệu đã hoàn thành | Không sửa tay | - |
| Mức độ | Khóa khi luôn khóa trên một số màn hình | - |
| Ngày hoạt động cuối cùng | Không sửa tay (tự tính hoặc tự lấy) | - |
| Nhật ký | Khóa khi luôn khóa trên một số màn hình | - |
| Tệp đính kèm | Không sửa tay | - |
| Cần chữ ký của tôi | Khóa khi luôn khóa trên một số màn hình | - |
| Có hiệu lực đến | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] | - |
| Đơn vị nhắc nhở | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] | - |
| Nhắc nhở | Khóa khi Trạng thái không thuộc [Đã chia sẻ, Đã gửi] | - |

Chi tiết thêm/xóa:
- Hệ thống chưa xác định [?] quy định về việc thêm hoặc xóa dữ liệu.

Xóa chứng từ:
- Hệ thống thực hiện hành động khi Trạng thái là Đã hết hạn.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện gửi email nhắc nhở ký duyệt định kỳ.

Cấu hình tự động
*   Nhiệm vụ: Gửi thư nhắc nhở ký duyệt.
*   Tần suất: 1 giờ một lần.
*   Trạng thái hoạt động: theo cấu hình khi cài [?].
*   Bản ghi tác động: Yêu cầu chữ ký.
*   Hành động: Gửi email nhắc nhở.
*   Xử lý lỗi: chưa xác định [?].

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
*   Trạng thái
*   Có hiệu lực đến

Tác động phụ
Hệ thống thực hiện các hành động sau khi có sự thay đổi:
*   Từ chối: Loại bỏ hoạt động.
*   Ký: Đăng tin nhắn.
*   Hủy: Loại bỏ hoạt động.
*   Gửi tài liệu hoàn tất: Đăng tin nhắn.
*   Lập lịch hoạt động: Lập lịch hoạt động.
*   Đẩy thông báo hết hạn: Đăng tin nhắn.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các hành động trên Yêu cầu chữ ký, hệ thống tự động ghi nhận và tạo các dữ liệu liên quan đến lịch sử và thông báo.

#### Ghi nhận lịch sử và trạng thái
Khi tạo mới hoặc hủy Yêu cầu chữ ký, hệ thống tự động ghi lại vào Lịch sử truy cập yêu cầu chữ ký.
Khi thực hiện hủy Yêu cầu chữ ký, hệ thống thực hiện các hành động sau:
*   Cập nhật trạng thái của yêu cầu thành Đã hủy.
*   Hủy các hoạt động dành cho người ký.
*   Ghi nhận hành động hủy vào Lịch sử truy cập yêu cầu chữ ký.

#### Gửi thông báo và tệp đính kèm
*   Hệ thống gửi thông báo qua Chứng từ khác khi thực hiện gửi thư điện tử.
*   Hệ thống tạo Tệp đính kèm khi thực hiện hành động hoàn tất chứng từ.

> **Lưu ý:** Các bút toán hoặc phiếu kho liên quan đến kế toán, kho, dự án và lương chưa được xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Activity Logs
Mở tại menu Activity Logs trong mục Yêu cầu chữ ký.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: dữ liệu từ Yêu cầu chữ ký.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| sign user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị ký duyệt có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng ký duyệt có quyền tạo bản ghi mới nhưng không có quyền xem hay chỉnh sửa bản ghi hiện có [Code].

Quy tắc lọc bản ghi áp dụng cho nhóm Người dùng ký duyệt như sau:
- Người gửi chỉ quản lý được các bản ghi do chính họ tạo ra.
- Người ký hoặc người theo dõi quản lý được các bản ghi có chứa thông tin đối tác của họ.
- Người gửi chỉ quản lý được các bản ghi chưa ở trạng thái Đã ký.

Hệ thống không có trường Công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty. Các nút như Gửi lại được giới hạn cho nhóm Quản trị ký duyệt. Các chức năng như lấy liên kết chia sẻ, tạo bản ghi, kiểm tra vai trò người ký, chuyển đến tài liệu có thể ký, từ chối, hủy, gửi tài liệu đã hoàn tất, lấy phông chữ, tạo tài liệu đã hoàn tất, gửi thư thông báo và đẩy thông báo hết hạn được thực thi vượt phân quyền.

> **Lưu ý:** Quy tắc lọc bản ghi của nhóm Người dùng ký duyệt được gộp dựa trên các điều kiện đồng thời.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Người ký | Danh sách dòng con của chứng từ | Mục yêu cầu chữ ký |
| Nhật ký | Danh sách dòng con của chứng từ | Lịch sử truy cập yêu cầu chữ ký |
| Yêu cầu phụ thuộc | Danh sách dòng con của chứng từ | Yêu cầu chữ ký |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/sign_request.md](../../_tech/hanh_chinh/sign_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
