---
title: Yêu cầu phê duyệt
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.approval.request
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Yêu cầu phê duyệt

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý các yêu cầu phê duyệt
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp, Đang chạy, Đã xác nhận, Chờ ký, Hoàn tất, Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Move to Next Step, Change assignees, Gửi phiếu duyệt, Add step, Change assignees trên yêu cầu phê duyệt đang chạy
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu phê duyệt: Nút Change assignees làm gì?
Cách hỏi khác: Nút Change assignees dùng để làm gì; Chức năng của nút Change assignees
Nút này dùng để cập nhật người chịu trách nhiệm xử lý cho yêu cầu phê duyệt.
Điều kiện: Nút chỉ hiển thị khi trạng thái không thuộc Đang chạy, Đã xác nhận hoặc loại yêu cầu cho phép đổi người được giao.
Xem mục Thay đổi người được giao.

#### Yêu cầu phê duyệt: Tại sao không bấm được nút Change assignees?
Cách hỏi khác: Tại sao không thấy nút đổi người được giao; Tại sao không cho đổi người được giao
Hệ thống ẩn nút này khi trạng thái yêu cầu thuộc Đang chạy, Đã xác nhận hoặc loại yêu cầu không cho phép đổi người được giao.
Xem mục Thay đổi người được giao.

#### Yêu cầu phê duyệt: Nút Move to Next Step xử lý thế nào?
Cách hỏi khác: Nút Move to Next Step hoạt động ra sao; Chức năng của nút Move to Next Step
Hệ thống thực hiện phê duyệt bước hoặc chuyển đổi trạng thái tùy theo trạng thái hiện tại của yêu cầu.
Ví dụ: Nếu trạng thái là Đã xác nhận, hệ thống kiểm tra người dùng hiện tại có phải người được chỉ định cho giai đoạn xác nhận không, nếu đúng sẽ chuyển sang Chờ ký.
Xem mục Nút bấm và chức năng.

#### Yêu cầu phê duyệt: Tại sao hệ thống báo "Your current step is not in progress."?
Cách hỏi khác: Tại sao báo không có bước đang chạy; Lỗi Your current step is not in progress
Hệ thống báo lỗi này khi trạng thái không phải Đang chạy và không phải Đã xác nhận hoặc Chờ ký, hoặc khi hệ thống không xác định được bước hiện tại của người dùng hoặc bước đó không ở trạng thái Đang chạy.
Xem mục Nút bấm và chức năng.

#### Yêu cầu phê duyệt: Làm thế nào để thêm bước trình ký?
Cách hỏi khác: Cách thêm bước mới; Thêm bước vào quy trình phê duyệt
Người dùng nhấn nút Add step để thêm bước mới vào quy trình của yêu cầu.
Các thông tin bắt buộc bao gồm Tên bước, Người được giao và SLA (mặc định là 24.0).
Xem mục Wizard.

#### Yêu cầu phê duyệt: Làm thế nào để gửi phiếu duyệt?
Cách hỏi khác: Cách gửi yêu cầu phê duyệt; Gửi phiếu duyệt như thế nào
Người dùng nhấn nút Gửi phiếu duyệt để hệ thống thực hiện gửi yêu cầu dựa trên chính sách và nguồn bước đã chọn.
Các trường bắt buộc bao gồm Yêu cầu, Nguồn bước và Chế độ trình tự.
Xem mục Wizard.

#### Yêu cầu phê duyệt: Các trường tự điền khi gửi phiếu duyệt
Cách hỏi khác: Các trường tự lấy từ đâu khi gửi phiếu duyệt?; Các trường tự động điền khi gửi phiếu duyệt?
Các trường như Loại, Chính sách bước khi gửi, Số bước tùy chỉnh tối thiểu, Hiện lựa chọn nguồn, Hiện bảng quy trình, Hiện bảng tùy chỉnh, Các bước quy trình, Bước tùy chỉnh, HTML chặn gửi, Có thể gửi và Type Workflow Mode đều được tự điền hoặc lấy từ các trường liên quan. Xem mục Gửi phiếu duyệt.

#### Yêu cầu phê duyệt: Các trường tự điền khi thêm bước trình ký
Cách hỏi khác: Các trường tự lấy từ đâu khi thêm bước trình ký?; Các trường tự động điền khi thêm bước trình ký?
Các trường như Tên bước (mặc định Extra review), Số thứ tự bước, Hiển thị trên báo cáo phê duyệt và Request Workflow Mode được tự điền hoặc lấy từ các trường liên quan. Xem mục Thêm bước trình ký.

#### Các trường tự điền khi đổi người được giao trên yêu cầu phê duyệt đang chạy
Cách hỏi khác: Các trường tự lấy từ đâu khi đổi người được giao?; Các trường tự động điền khi đổi người được giao?
Các trường như Trạng thái, Công ty, Miền người dùng người xử lý, Sau tất cả bước phê duyệt, Người được giao bước, Người xác nhận hiện tại và Người ký hiện tại được tự điền hoặc lấy từ các trường liên quan. Xem mục Đổi người được giao trên yêu cầu phê duyệt đang chạy.

#### Yêu cầu phê duyệt: Ai có quyền thực hiện nút Move to Next Step?
Cách hỏi khác: Ai được bấm nút Move to Next Step?; Ai có quyền chạy Move to Next Step?
Chưa xác định [?]. Xem mục Move to Next Step.

#### Yêu cầu phê duyệt: Hệ thống tự động thực hiện những gì?
Cách hỏi khác: Các tác vụ tự động là gì?; Hệ thống tự động chạy những gì?
Hệ thống thực hiện các tác vụ tự động định kỳ như XB Approval Timeout Auto Move để chuyển bước tự động khi hết thời gian và XB Approval SLA Multi Reminder để gửi nhắc nhở về cam kết mức độ dịch vụ (SLA). Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Requests để quản lý các yêu cầu phê duyệt.

Các danh mục cần khai báo trước:
- Công ty
- Loại
- Người dùng yêu cầu
- Phòng ban người tạo
- Tài liệu PDF
- Bước hiện tại
- Người thao tác hiện tại
- Người dùng bước runtime
- Người xác nhận (yêu cầu)
- Người ký (yêu cầu)
- Lịch SLA (đóng băng)
- Danh mục
- Tài liệu chính
- Vòng vòng đời hiện tại

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đang chạy -> Đã xác nhận -> Chờ ký -> Hoàn tất / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đang chạy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã xác nhận | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã xác nhận | Chờ ký | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ ký | Hoàn tất | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ ký | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Nháp | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Requests.
2. Nhấn nút Move to Next Step để bắt đầu quy trình.
3. Điền các thông tin bắt buộc gồm: Công ty, Tên, Loại, Người dùng yêu cầu.
4. Hệ thống ghi nhận yêu cầu phê duyệt mới.

### Thay đổi người được giao
1. Kiểm tra trạng thái hiện tại của yêu cầu.
2. Nhấn nút Change assignees khi trạng thái không thuộc Đang chạy, Đã xác nhận hoặc loại yêu cầu không cho phép đổi người được giao.
3. Chọn người được giao mới cho yêu cầu.
4. Hệ thống cập nhật người chịu trách nhiệm xử lý.

> **Lưu ý:** Nút **Change assignees** chỉ hiển thị khi thỏa mãn điều kiện về trạng thái và loại yêu cầu.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản phê duyệt bước đang chạy

Kịch bản này mô tả quá trình người dùng thực hiện phê duyệt khi yêu cầu đang ở trạng thái Đang chạy.

1. Người dùng mở yêu cầu phê duyệt đang ở trạng thái Đang chạy.
2. Người dùng nhấn nút Move to Next Step.
3. Hệ thống kiểm tra điều kiện: trạng thái là Đang chạy và thuộc quy trình phê duyệt.
4. Hệ thống thực hiện phê duyệt bước.
5. Hệ thống ghi nhật ký hành động.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.

> **Lưu ý:** Các bút toán kế toán, phiếu kho hoặc dữ liệu lương không được xác định trong dữ kiện hiện tại.

### Kịch bản chuyển đổi từ Đã xác nhận sang Chờ ký

Kịch bản này mô tả quá trình chuyển đổi trạng thái khi người dùng thực hiện hành động trên yêu cầu đã được xác nhận.

1. Người dùng mở yêu cầu phê duyệt ở trạng thái Đã xác nhận.
2. Người dùng nhấn nút Move to Next Step.
3. Hệ thống kiểm tra người dùng hiện tại có phải là người được chỉ định cho giai đoạn xác nhận hay không.
4. Hệ thống chuyển đổi trạng thái từ Đã xác nhận sang Chờ ký.
5. Hệ thống ghi nhật ký hành động.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.

### Kịch bản hoàn tất yêu cầu từ trạng thái Chờ ký

Kịch bản này mô tả quá trình hoàn tất yêu cầu khi người dùng thực hiện hành động ký.

1. Người dùng mở yêu cầu phê duyệt ở trạng thái Chờ ký.
2. Người dùng nhấn nút Move to Next Step.
3. Hệ thống kiểm tra người dùng hiện tại có phải là người được chỉ định cho giai đoạn ký hay không.
4. Hệ thống cập nhật trạng thái thành Hoàn tất.
5. Hệ thống xóa người dùng hiện tại và bước hiện tại.
6. Hệ thống ghi nhận hành động ký và gửi thông báo hoàn tất.
7. Hệ thống ghi nhật ký hành động.
8. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.
9. Hệ thống gửi email thông báo hoàn tất.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (69 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company | Xác định công ty chủ quản của yêu cầu. | Tùy chỉnh Xboss |
| Công ty được chia sẻ | Shared companies | Xác định các công ty được phép chia sẻ. | Tùy chỉnh Xboss |
| Công ty bảo mật | Security companies | Xác định các công ty được bảo mật. | Tùy chỉnh Xboss |
| Tên công ty chia sẻ | Shared company names | Hiển thị tên các công ty được chia sẻ. | Tùy chỉnh Xboss |
| Participant users | Participant users | Xác định danh sách người tham gia xử lý. | Tùy chỉnh Xboss |
| Tên | Name | Tên của yêu cầu phê duyệt. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh của yêu cầu. | Tùy chỉnh Xboss |
| Tham chiếu tài liệu | Document reference | Số tham chiếu tài liệu bên ngoài. | Tùy chỉnh Xboss |
| Thẻ | Tags | Gắn thẻ cho yêu cầu phê duyệt. | Tùy chỉnh Xboss |
| Loại | Type Id | Xác định loại quy trình phê duyệt. | Tùy chỉnh Xboss |
| Loại cho phép thêm bước | Type allows Add Step | Cho phép thêm bước vào quy trình. | Tùy chỉnh Xboss |
| Loại quy trình cho phép xem trước tệp chính | Type allows primary file preview | Cho phép xem trước tệp chính. | Tùy chỉnh Xboss |
| Loại cho phép đổi người được giao | Type allows Change Assignees | Cho phép thay đổi người được giao. | Tùy chỉnh Xboss |
| Người dùng yêu cầu | Request User Id | Xác định người tạo yêu cầu. | Tùy chỉnh Xboss |
| Phòng ban người tạo | Requester department | Xác định phòng ban của người tạo. | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Tài liệu PDF | PDF Document | Liên kết đến tệp PDF đính kèm. | Tùy chỉnh Xboss |
| Tải PDF | Upload PDF | Tải lên tệp PDF mới. | Tùy chỉnh Xboss |
| Tên tệp PDF tải lên | Upload PDF filename | Tên của tệp PDF tải lên. | Tùy chỉnh Xboss |
| Các bước | Steps | Danh sách các bước trong quy trình. | Tùy chỉnh Xboss |
| Bước hiện tại | Current Step Id | Xác định bước đang xử lý hiện tại. | Tùy chỉnh Xboss |
| Người thao tác hiện tại | Current actor | Xác định người đang xử lý hiện tại. | Tùy chỉnh Xboss |
| Mã QR | QR Code | Hình ảnh mã QR của yêu cầu. | Tùy chỉnh Xboss |
| Mã chia sẻ | Share Token | Mã định danh cho việc chia sẻ. | Tùy chỉnh Xboss |
| Hết hạn chia sẻ lúc | Share Expire At | Thời điểm hết hạn của liên kết chia sẻ. | Tùy chỉnh Xboss |
| URL chia sẻ | Share Url | Đường dẫn chia sẻ của yêu cầu. | Tùy chỉnh Xboss |
| Bình luận | Comment Ids | Danh sách các bình luận. | Tùy chỉnh Xboss |
| Nhật ký kiểm toán | Audit Log Ids | Danh sách nhật ký kiểm toán. | Tùy chỉnh Xboss |
| Nguồn bước | Step origin | Xác định nguồn tạo các bước. | Tùy chỉnh Xboss |
| Tên bước runtime | Runtime Step Name | Tên bước đang chạy. | Tùy chỉnh Xboss |
| Người dùng bước runtime | Runtime Step User | Người dùng xử lý bước runtime. | Tùy chỉnh Xboss |
| SLA bước runtime (giờ) | Runtime Step SLA (Hours) | Thời gian cam kết xử lý bước. | Tùy chỉnh Xboss |
| Người xác nhận (yêu cầu) | Confirmation assignee (request) | Người phụ trách xác nhận yêu cầu. | Tùy chỉnh Xboss |
| Người ký (yêu cầu) | Signing assignee (request) | Người phụ trách ký duyệt yêu cầu. | Tùy chỉnh Xboss |
| Sau tất cả bước (đóng băng khi gửi) | After all steps (frozen at submit) | Quy trình sau khi hoàn tất các bước. | Tùy chỉnh Xboss |
| Miền người dùng người xử lý | Assignee user domain | Quy định quyền truy cập của người xử lý. | Tùy chỉnh Xboss |
| Lịch SLA (đóng băng) | SLA calendar (frozen) | Lịch làm việc áp dụng cho SLA. | Tùy chỉnh Xboss |
| Màu | Color | Màu sắc đại diện cho loại yêu cầu. | Tùy chỉnh Xboss |
| Tóm tắt | Summary | Nội dung tóm tắt trên giao diện Kanban. | Tùy chỉnh Xboss |
| Mục bước Kanban | Kanban Step Items | Danh sách các mục hiển thị trên Kanban. | Tùy chỉnh Xboss |
| Bước vòng trước Kanban | Kanban Prior Round Steps | Hiển thị nhóm bước trước đó trên Kanban. | Tùy chỉnh Xboss |
| Bước trước Kanban (mở rộng) | Kanban Prior Steps (expand) | Hiển thị các bước trước đó trên Kanban. | Tùy chỉnh Xboss |
| Vòng vòng đời Kanban | Kanban lifecycle round | Số thứ tự vòng vòng đời hiện tại. | Tùy chỉnh Xboss |
| Kanban hiện vòng trước | Kanban show prior rounds | Hiển thị các vòng trước đó trên Kanban. | Tùy chỉnh Xboss |
| Bước hiện tại quá hạn Kanban | Kanban current step overdue | Đánh dấu bước hiện tại đã quá hạn. | Tùy chỉnh Xboss |
| Dải quá hạn Kanban | Kanban overdue ribbon | Nhãn hiển thị cho bước quá hạn. | Tùy chỉnh Xboss |
| Mục thẻ Kanban | Kanban Tag Items | Danh sách các mục thẻ Kanban. | Tùy chỉnh Xboss |
| Số bình luận | Comment Count | Số lượng bình luận hiện có. | Tùy chỉnh Xboss |
| Danh mục | Category Id | Phân loại tài liệu phê duyệt. | Tùy chỉnh Xboss |
| Xem trước PDF | PDF Preview | Xem trước nội dung PDF. | Tùy chỉnh Xboss |
| Người dùng có thể hủy | User can cancel | Xác định quyền hủy của người dùng. | Tùy chỉnh Xboss |
| Có thể gửi (UI) | Can Submit Ui | Xác định quyền gửi yêu cầu. | Tùy chỉnh Xboss |
| Có thể chia sẻ (UI) | Can Share Ui | Xác định quyền chia sẻ tài liệu. | Tùy chỉnh Xboss |
| Có thể thêm bước (UI) | Can Add Step Ui | Xác định quyền thêm bước quy trình. | Tùy chỉnh Xboss |
| Có thể trả về (UI) | Can Return Ui | Xác định quyền trả về yêu cầu. | Tùy chỉnh Xboss |
| Có thể mở sổ đăng ký tài liệu (UI) | Can Open Document Registry Ui | - | Tùy chỉnh Xboss |
| Có thể xem trước (UI) | Can Preview Ui | Xác định quyền xem trước tài liệu. | Tùy chỉnh Xboss |
| Có thể in (UI) | Can Print Ui | Xác định quyền in tài liệu. | Tùy chỉnh Xboss |
| URL iframe PDF biểu mẫu | Form PDF iframe URL | Đường dẫn xem trước biểu mẫu PDF. | Tùy chỉnh Xboss |
| Sổ đăng ký tài liệu | Document registry | Danh sách các sổ đăng ký tài liệu. | Tùy chỉnh Xboss |
| Số sổ đăng ký tài liệu | Document Registry Count | Số lượng sổ đăng ký tài liệu. | Tùy chỉnh Xboss |
| Tài liệu chính | Primary document | Liên kết đến tài liệu chính. | Tùy chỉnh Xboss |
| URL xem trước chính | Primary preview URL | Đường dẫn xem trước tài liệu chính. | Tùy chỉnh Xboss |
| Loại quy trình cho phép trả về | Type allows return | Xác định loại quy trình cho phép trả về. | Tùy chỉnh Xboss |
| Người trả về theo loại quy trình | Type return officers | Danh sách người được quyền trả về. | Tùy chỉnh Xboss |
| Các vòng vòng đời | Lifecycle rounds | Danh sách các vòng vòng đời. | Tùy chỉnh Xboss |
| Vòng vòng đời hiện tại | Current lifecycle round | Vòng vòng đời hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Các sự kiện trả về | Return events | - | Tùy chỉnh Xboss |
| Chế độ quy trình (đóng băng) | Workflow mode (frozen) | Chế độ quy trình tại thời điểm gửi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; điền khi đổi Loại | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Công ty được chia sẻ | Hệ thống điền | điền khi đổi Loại | - | Không sửa tay |
| Công ty bảo mật | Tự tính | tự tính từ Công ty, Công ty được chia sẻ, Is multi company (có lưu) | - | Luôn sửa được |
| Tên công ty chia sẻ | Tự tính | tự tính từ Công ty được chia sẻ | - | Luôn sửa được |
| Participant users | Tự tính | tự tính từ Người dùng yêu cầu, Các bước, Người xác nhận (yêu cầu), Người ký (yêu cầu) (có lưu) | - | Luôn sửa được |
| Tên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái thuộc (Hoàn tất, Đã hủy) hoặc luôn khóa trên một số màn hình |
| Mã | Người dùng nhập | mặc định New; gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tham chiếu tài liệu | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc (Hoàn tất, Đã hủy) |
| Thẻ | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc (Hoàn tất, Đã hủy) |
| Loại | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Loại cho phép thêm bước | Tự lấy | lấy từ Loại | - | Luôn sửa được |
| Loại quy trình cho phép xem trước tệp chính | Tự lấy | lấy từ Loại | - | Luôn sửa được |
| Loại cho phép đổi người được giao | Tự lấy | lấy từ Loại | - | Luôn sửa được |
| Người dùng yêu cầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Phòng ban người tạo | Hệ thống điền | - | - | Không sửa tay |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Khóa khi luôn khóa trên một số màn hình |
| Tài liệu PDF | Người dùng nhập | gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình |
| Tải PDF | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Tên tệp PDF tải lên | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Các bước | Người dùng nhập | - | - | Luôn sửa được |
| Bước hiện tại | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Người thao tác hiện tại | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Mã QR | Hệ thống điền | - | - | Không sửa tay |
| Mã chia sẻ | Hệ thống điền | - | - | Không sửa tay |
| Hết hạn chia sẻ lúc | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| URL chia sẻ | Tự tính | tự tính từ Mã chia sẻ | - | Khóa khi luôn khóa trên một số màn hình |
| Bình luận | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nhật ký kiểm toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nguồn bước | Hệ thống điền | - | - | Không sửa tay |
| Tên bước runtime | Người dùng nhập | mặc định Extra review | - | Luôn sửa được |
| Người dùng bước runtime | Người dùng nhập | - | - | Luôn sửa được |
| SLA bước runtime (giờ) | Người dùng nhập | mặc định 24.0 | - | Luôn sửa được |
| Người xác nhận (yêu cầu) | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Người ký (yêu cầu) | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sau tất cả bước (đóng băng khi gửi) | Hệ thống điền | - | - | Không sửa tay |
| Miền người dùng người xử lý | Tự tính | tự tính từ Is multi company, Công ty, Công ty được chia sẻ, Công ty bảo mật | - | Luôn sửa được |
| Lịch SLA (đóng băng) | Hệ thống điền | - | - | Không sửa tay |
| Màu | Tự tính | tự tính từ Loại | - | Luôn sửa được |
| Tóm tắt | Tự tính | tự tính từ Loại, Trạng thái, Bước hiện tại | - | Luôn sửa được |
| Mục bước Kanban | Tự tính | tự tính từ Trạng thái, Chế độ quy trình (đóng băng), Vòng vòng đời hiện tại, Bước hiện tại | - | Luôn sửa được |
| Bước vòng trước Kanban | Tự tính | tự tính từ Trạng thái, Chế độ quy trình (đóng băng), Vòng vòng đời hiện tại, Bước hiện tại | - | Luôn sửa được |
| Bước trước Kanban (mở rộng) | Tự tính | tự tính từ Trạng thái, Chế độ quy trình (đóng băng), Vòng vòng đời hiện tại, Bước hiện tại | - | Luôn sửa được |
| Vòng vòng đời Kanban | Tự tính | tự tính từ Trạng thái, Chế độ quy trình (đóng băng), Vòng vòng đời hiện tại, Bước hiện tại | - | Luôn sửa được |
| Kanban hiện vòng trước | Tự tính | tự tính từ Trạng thái, Chế độ quy trình (đóng băng), Vòng vòng đời hiện tại, Bước hiện tại | - | Luôn sửa được |
| Bước hiện tại quá hạn Kanban | Tự tính | tự tính từ Trạng thái, Bước hiện tại, Bình luận | - | Luôn sửa được |
| Dải quá hạn Kanban | Tự tính | tự tính từ Trạng thái, Bước hiện tại, Bình luận | - | Luôn sửa được |
| Mục thẻ Kanban | Tự tính | tự tính từ Thẻ, Công ty | - | Luôn sửa được |
| Số bình luận | Tự tính | tự tính từ Bình luận | - | Luôn sửa được |
| Danh mục | Tự lấy | lấy từ Loại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Xem trước PDF | Tự lấy | lấy từ Tài liệu PDF | - | Không sửa tay (tự tính hoặc tự lấy) |
| Người dùng có thể hủy | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Người thao tác hiện tại | - | Luôn sửa được |
| Có thể gửi (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể chia sẻ (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể thêm bước (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể trả về (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể mở sổ đăng ký tài liệu (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể xem trước (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| Có thể in (UI) | Tự tính | tự tính từ Uid, Trạng thái, Người dùng yêu cầu, Tài liệu PDF | - | Luôn sửa được |
| URL iframe PDF biểu mẫu | Tự tính | tự tính từ Uid, URL xem trước chính, Tài liệu chính, Sổ đăng ký tài liệu | - | Luôn sửa được |
| Sổ đăng ký tài liệu | Người dùng nhập | - | - | Luôn sửa được |
| Số sổ đăng ký tài liệu | Tự tính | tự tính từ Sổ đăng ký tài liệu | - | Luôn sửa được |
| Tài liệu chính | Tự tính | tự tính từ Sổ đăng ký tài liệu (có lưu) | - | Luôn sửa được |
| URL xem trước chính | Tự tính | tự tính từ Tài liệu PDF, Bình luận, Tài liệu chính, Sổ đăng ký tài liệu | - | Luôn sửa được |
| Loại quy trình cho phép trả về | Tự lấy | lấy từ Loại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Người trả về theo loại quy trình | Tự lấy | lấy từ Loại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Các vòng vòng đời | Người dùng nhập | - | - | Luôn sửa được |
| Vòng vòng đời hiện tại | Người dùng nhập | - | - | Luôn sửa được |
| Các sự kiện trả về | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ quy trình (đóng băng) | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo. |
| Đang chạy | Chứng từ đang trong quá trình xử lý. |
| Đã xác nhận | Chứng từ đã được xác nhận. |
| Chờ ký | Chứng từ đang chờ người ký. |
| Hoàn tất | Chứng từ đã hoàn thành. |
| Đã hủy | Chứng từ đã bị hủy. |

Giá trị của Nguồn bước:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Từ quy trình | Các bước được thiết lập sẵn trong quy trình. |
| Tùy chỉnh trên yêu cầu | Các bước được thiết lập riêng cho yêu cầu này. |

Giá trị của Sau tất cả bước (đóng băng khi gửi):

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Kết thúc khi tất cả bước hoàn tất (legacy) | Kết thúc quy trình khi tất cả các bước hoàn tất. |
| Sau tất cả bước, chuyển sang ký (chọn người ký) | Sau tất cả bước, chuyển sang bước ký (chập nhật người ký). |
| Sau tất cả bước, yêu cầu xác nhận, rồi chuyển sang ký | Sau tất cả bước, yêu cầu xác nhận trước khi chuyển sang bước ký. |

Giá trị của Chế độ quy trình (đóng băng):

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Xin ý kiến | Quy trình dùng để xin ý kiến. |
| Phê duyệt chính thức | Quan hệ quy trình phê duyệt chính thức. |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; điền khi đổi Loại
- Mã: mặc định New; gán thêm khi lưu mới
- Người dùng yêu cầu: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Tên bước runtime: mặc định Extra review
- SLA bước runtime (giờ): mặc định 24.0

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại: hệ thống điền Công ty, Công ty được chia sẻ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty (gán thêm khi lưu mới), Mã (gán thêm khi lưu mới), Tài liệu PDF (gán thêm khi lưu mới), Tải PDF (gán thêm khi lưu mới), Tên tệp PDF tải lên (gán thêm khi lưu mới), Công ty bảo mật, Participant users, Tài liệu chính

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi không Có thể gửi (UI) | - | Tùy chỉnh Xboss | chưa lập |
| Preview | ẩn khi không Có thể xem trước (UI) | - | Tùy chỉnh Xboss | chưa lập |
| Documents | ẩn khi không Có thể mở sổ đăng ký tài liệu (UI) | - | Tùy chỉnh Xboss | chưa lập |
| Move to Next Step | ẩn khi luôn | - | Tùy chỉnh Xboss | có |
| Add step | ẩn khi không Có thể thêm bước (UI) | - | Tùy chỉnh Xboss | có |
| Change assignees | ẩn khi Trạng thái không thuộc (Đang chạy, Đã xác nhận) hoặc không Loại cho phép đổi người được giao | Approval Document User | Tùy chỉnh Xboss | có |
| Return | ẩn khi không Có thể trả về (UI) | Approval Document User | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái thuộc (Hoàn tất, Đã hủy) hoặc không Người dùng có thể hủy | - | Tùy chỉnh Xboss | có |
| Share Link | ẩn khi không Có thể chia sẻ (UI) | - | Tùy chỉnh Xboss | có |
| Cancel Share Link | ẩn khi không Có thể chia sẻ (UI) hoặc không Mã chia sẻ | - | Tùy chỉnh Xboss | có |
| Skip | ẩn khi theo điều kiện trên màn hình | Approval Document Admin | - | có |
| Print Summary PDF | ẩn khi không Có thể in (UI) | - | Tùy chỉnh Xboss | có |

#### Move to Next Step
- Kích hoạt: nút Move to Next Step trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đang chạy và là quy trình phê duyệt. Nếu không phải trạng thái Đang chạy và không phải trạng thái Đã xác nhận hoặc Chờ ký, hệ thống báo "Your current step is not in progress."
- Các bước xử lý:
  1. Nếu trạng thái là Đang chạy và là quy trình phê duyệt: thực hiện phê duyệt bước.
  2. Nếu trạng thái là Đã xác nhận:
    - Kiểm tra người dùng hiện tại có phải là người được chỉ định cho giai đoạn xác nhận hay không. Nếu không, hệ thống báo "Only current assignee can perform this action."
    - Chuyển đổi từ Đã xác nhận sang Chờ ký.
  3. Nếu trạng thái là Chờ ký:
    - Kiểm tra người dùng hiện tại có phải là người được chỉ định cho giai đoạn ký hay không. Nếu không, hệ thống báo "Only current assignee can perform this action."
    - Cập nhật trạng thái thành Hoàn tất, xóa người dùng hiện tại và bước hiện tại.
    - Ghi nhận hành động ký và gửi thông báo hoàn tất.
  4. Nếu trạng thái khác:
    - Xác định bước hiện tại của người dùng. Nếu không có bước nào hoặc bước không ở trạng thái Đang chạy, hệ thống báo "Your current step is not in progress."
    - Kiểm tra bình luận của người dùng cho bước hiện tại. Nếu không có, hệ thống báo "Please add a comment before agreeing with comment."
    - Đánh dấu bước hiện tại là hoàn tất với nội dung "Agreed with comment by [tên người dùng]".
    - Kích hoạt bước tiếp theo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi tùy theo điều kiện; ghi nhật ký hành động; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email thông báo hoàn tất; ghi nhật ký hành động
- Hoàn tác: không hoàn tác được

#### Print Summary PDF
- Kích hoạt: nút Print Summary PDF trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: phải có tài liệu chính được thiết lập. Thiếu thì hệ thống báo "No primary document is set for this request. Open Documents and set a primary document before printing the summary PDF."
- Các bước xử lý:
  1. Hệ thống đồng bộ hóa danh mục tài liệu liên quan đến yêu cầu.
  2. Kiểm tra sự tồn tại của tài liệu chính.
  3. Tạo bản ghi tạm thời cho cửa sổ tùy chọn in.
  4. Mở cửa sổ tùy chọn in với giao diện biểu mẫu trong cửa sổ mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh cửa sổ tùy chọn in; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Return
- Kích hoạt: nút Return trên Yêu cầu phê duyệt
- Ai được chạy: Approval Document User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Đã xác nhận hoặc Chờ ký; Loại yêu cầu phải cho phép trả về; Luồng sau phê duyệt không được đóng băng; Người dùng phải nằm trong danh sách người được phép trả về của loại yêu cầu. Thiếu thì hệ thống báo "You do not have permission to return this request."
- Các bước xử lý:
  1. Kiểm tra quyền thực thi của người dùng đối với yêu cầu hiện tại.
  2. Mở cửa sổ yêu cầu trả về với tiêu đề bao gồm mã và tên của yêu cầu.
- Dữ liệu tự lấy: ID yêu cầu lấy từ yêu cầu hiện tại; ID vòng đời lấy từ yêu cầu hiện tại
- Kết quả: mở cửa sổ yêu cầu trả về; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Change assignees
- Kích hoạt: nút Change assignees trên Yêu cầu phê duyệt
- Ai được chạy: Approval Document User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Đang chạy hoặc Đã xác nhận; Loại cho phép đổi người được giao phải được bật. Thiếu thì hệ thống báo "You can only change assignees while the request is still in progress.", "This workflow does not allow changing assignees on its requests.", hoặc "You do not have permission to change assignees on this request."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu có nằm trong nhóm Đang chạy hoặc Đã xác nhận hay không.
  2. Hệ thống kiểm tra loại quy trình có cho phép thay đổi người được giao trên yêu cầu hay không.
  3. Hệ thống kiểm tra người dùng hiện tại có thuộc nhóm quyền Approval Document User hay không.
  4. Hệ thống mở cửa sổ trợ giúp thay đổi người được giao.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ trợ giúp thay đổi người được giao; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Add step
Mức tin cậy: [UI]

#### Thêm bước
- Kích hoạt: nút Add step trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đang chạy hoặc Đã xác nhận. Loại quy trình phải cho phép thêm bước. Người dùng phải có quyền thêm bước. Thiếu thì hệ thống báo "You can only add a step while the request is in progress or in confirmation.", "This process does not allow adding steps in the current state.", "You do not have permission to add steps."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu.
  2. Hệ thống kiểm tra cấu hình cho phép thêm bước của loại quy trình.
  3. Hệ thống kiểm tra quyền của người dùng hiện tại.
  4. Hệ thống mở cửa sổ trượt để thực hiện thêm bước phê duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh cửa sổ trần (wizard) để thêm bước phê duyệt
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Share Link
- Kích hoạt: nút Share Link trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Người dùng phải là người yêu cầu, người phê duyệt hoặc quản trị viên.
  - Phải có tệp đính kèm PDF.
  - Nếu không thỏa mãn điều kiện quyền: hệ thống báo "Only requester or approval users can manage share link."
  - Nếu không có tệp đính kèm: hệ thống báo "Please attach a PDF before creating a share link."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng hiện tại đối với yêu cầu.
  2. Hệ thống kiểm tra sự tồn tại của tệp đính kèm PDF.
  3. Hệ thống mở cửa sổ thiết lập liên kết chia sẻ (Share Link Setup).
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh cửa sổ thiết lập liên kết chia sẻ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Cancel Share Link
- Kích hoạt: nút Cancel Share Link trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Không Có thể chia sẻ (UI) hoặc không Mã chia sẻ
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền quản lý liên kết chia sẻ của người dùng.
  2. Nếu người dùng không có quyền, hệ thống báo "Only requester or approval users can manage share link."
  3. Nếu yêu cầu đang có Mã chia sẻ, hệ thống gửi thông báo "Public share link disabled." vào nhật ký hoạt động (chatter) của yêu cầu.
  4. Hệ thống xóa bỏ Mã chia sẻ và thời hạn chia sẻ của yêu cầu.
- Dữ liệu tự lấy: không có
- Kết quả: trường Mã chia sẻ và thời hạn chia sẻ đổi giá trị thành trống; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi thông báo "Public share link disabled." vào nhật ký hoạt động (chatter) của yêu cầu
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Yêu cầu phê duyệt
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái phải thuộc (Nháp, Đang chạy, Đã xác nhận, Chờ ký). Nếu không thỏa mãn hệ thống báo "You do not have permission to cancel this request in its current state."
- Các bước xử lý:
  1. Kiểm tra quyền hủy của người dùng dựa trên trạng thái hiện tại và vai trò của người dùng.
  2. Cập nhật trạng thái yêu cầu thành Đã hủy.
  3. Cập nhật trạng thái các bước đang chờ hoặc đang xử lý thành Bỏ qua.
  4. Ghi nhật ký hành động hủy yêu cầu.
- Dữ liệu tự lấy: Không có
- Kết quả: Trạng thái đổi thành Đã hủy; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: Ghi nhật ký hành động vào hệ thống
- Hoàn tác: không hoàn tác được

> **Lưu ý:** Người dùng chỉ được phép hủy khi yêu cầu đang ở trạng thái Nháp, Đang chạy, Đã xác nhận hoặc Chờ ký. Các tài khoản khách chỉ được nhắc đến (mention-only guests) không có quyền hủy.

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Documents, Preview, Submit.

## Công thức tính

không có

## Wizard

Gửi phiếu duyệt
Mở từ nút: Gửi phiếu duyệt
Cần chọn bản ghi: Yêu cầu
Các trường nhập và mặc định:
- Yêu cầu: Luôn bắt buộc
- Loại: Mặc định lấy từ Yêu cầu
- Chính sách bước khi gửi: Mặc định lấy từ Loại
- Số bước tùy chỉnh tối thiểu: Mặc định lấy từ Loại
- Nguồn bước: Luôn bắt buộc, mặc định tự điền lúc tạo mới
- Hiện lựa chọn nguồn: Mặc định tự tính từ Nguồn bước, Chính sách bước khi gửi
- Hiện bảng quy trình: Mặc định tự tính từ Nguồn bước, Chính sách bước khi gửi
- Hiện bảng tùy chỉnh: Mặc định tự tính từ Nguồn bước, Chính sách bước khi gửi
- Các bước quy trình: Mặc định tự điền lúc tạo mới
- Bước tùy chỉnh: Mặc định tự điền lúc tạo mới
- Chế độ trình tự: Luôn bắt buộc, mặc định Tự động tăng trình tự (không song song)
- HTML chặn gửi: Mặc định tự tính từ Yêu cầu
- Có thể gửi: Mặc định tự tính từ Yêu cầu
- Type Workflow Mode: Mặc định lấy từ Loại

Kết quả: Hệ thống thực hiện gửi yêu cầu dựa trên chính sách và nguồn bước đã chọn.
Hủy được không: Chưa xác định [?]
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?]

Thêm bước trình ký
Mở từ nút: Add step
Cần chọn bản ghi: Yêu cầu
Các trường nhập và mặc định:
- Yêu cầu: Luôn bắt buộc
- Tên bước: Luôn bắt buộc, mặc định Extra review; điền khi đổi Người được giao
- Người được giao: Luôn bắt buộc
- SLA (giờ): Luôn bắt buộc, mặc định 24.0
- Số thứ tự bước: Luôn bắt buộc trên màn hình, mặc định tự tính từ Yêu cầu (có lưu)
- Hiển thị trên báo cáo phê duyệt: Mặc định True
- Request Workflow Mode: Mặc định lấy từ Yêu cầu

Kết quả: Hệ thống thêm bước mới vào quy trình của yêu cầu.
Hủy được không: Chưa xác định [?]
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?]

Đổi người được giao trên yêu cầu phê duyệt đang chạy
Mở từ nút: Change assignees
Cần chọn bản ghi: Yêu cầu
Các trường nhập và mặc định:
- Yêu cầu: Luôn bắt buộc
- Trạng thái: Mặc định lấy từ Yêu cầu
- Công ty: Mặc định lấy từ Yêu cầu
- Miền người dùng người xử lý: Mặc định lấy từ Yêu cầu
- Sau tất cả bước phê duyệt: Mặc định lấy từ Yêu cầu
- Người được giao bước: Mặc định tự điền lúc tạo mới; điền khi đổi Yêu cầu
- Đổi người xác nhận: Mặc định False
- Người xác nhận hiện tại: Mặc định tự điền lúc tạo mới; điền khi đổi Yêu cầu
- Người xác nhận mới: Bắt buộc khi Đổi người xác nhận
- Đổi người ký: Mặc định False
- Người ký hiện tại: Mặc định tự điền lúc tạo mới; điền khi đổi Yêu cầu
- Người ký mới: Bắt buộc khi Đổi người ký

Kết quả: Hệ thống cập nhật người được giao, người xác nhận hoặc người ký cho các bước đang chạy.
Hủy được không: Chưa xác định [?]
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?]

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Move to Next Step | "Only current assignee can perform this action." | [?] |
| Bấm nút Move to Next Step | "Your current step is not in progress." | [?] |
| Bấm nút Move to Next Step | "Please add a comment before agreeing with comment." | [?] |
| Bấm nút Add step | "You can only add a step while the request is in progress or in confirmation." | [?] |
| Bấm nút Add step | "This process does not allow adding steps in the current state." | [?] |
| Bấm nút Add step | "You do not have permission to add steps." | [?] |
| Bấm nút Change assignees | "You can only change assignees while the request is still in progress." | [?] |
| Bấm nút Change assignees | "This workflow does not allow changing assignees on its requests." | [?] |
| Bấm nút Change assignees | "You do not have permission to change assignees on this request." | [?] |
| Bấm nút Return | "You do not have permission to return this request." | [?] |
| Bấm nút Cancel | "You do not have permission to cancel this request in its current state." | [?] |
| Bấm nút Share Link | "Only requester or approval users can manage share link." | [?] |
| Bấm nút Share Link | "Please attach a PDF before creating a share link." | [?] |
| Bấm nút Cancel Share Link | "Only requester or approval users can manage share link." | [?] |
| Bấm nút Print Summary PDF | "No primary document is set for this request. Open Documents and set a primary document before printing the summary PDF." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Luôn khóa trên một số màn hình | Khóa |
| Công ty được chia sẻ | Không sửa tay | Khóa |
| Tên | Hoàn tất, Đã hủy | Khóa |
| Mã | Luôn khóa trên một số màn hình | Khóa |
| Tham chiếu tài liệu | Hoàn tất, Đã hủy | Khóa |
| Thẻ | Hoàn tất, Đã hủy | Khóa |
| Loại | Luôn khóa trên một số màn hình | Khóa |
| Người dùng yêu cầu | Luôn khóa trên một số màn hình | Khóa |
| Phòng ban người tạo | Không sửa tay | Khóa |
| Trạng thái | Luôn khóa trên một số màn hình | Khóa |
| Tài liệu PDF | Luôn khóa trên một số màn hình | Khóa |
| Bước hiện tại | Luôn khóa trên một số màn hình | Khóa |
| Người thao tác hiện tại | Luôn khóa trên một số màn hình | Khóa |
| Mã QR | Không sửa tay | Khóa |
| Mã chia sẻ | Không sửa tay | Khóa |
| Hết hạn chia sẻ lúc | Luôn khóa trên một số màn hình | Khóa |
| URL chia sẻ | Luôn khóa trên một số màn hình | Khóa |
| Bình luận | Luôn khóa trên một số màn hình | Khóa |
| Nhật ký kiểm toán | Luôn khóa trên một số màn hình | Khóa |
| Nguồn bước | Không sửa tay | Khóa |
| Người xác nhận (yêu cầu) | Luôn khóa trên một số màn hình | Khóa |
| Người ký (yêu cầu) | Luôn khóa trên một số màn hình | Khóa |
| Sau tất cả bước (đóng băng khi gửi) | Không sửa tay | Khóa |
| Lịch SLA (đóng băng) | Không sửa tay | Khóa |
| Danh mục | Không sửa tay (tự tính hoặc tự lấy) | Khóa |
| Xem trước PDF | Không sửa tay (tự tính hoặc tự lấy) | Khóa |
| Loại quy trình cho phép trả về | Không sửa tay (tự tính hoặc tự lấy) | Khóa |
| Người trả về theo loại quy trình | Không sửa tay (tự tính hoặc tự lấy) | Khóa |
| Chế độ quy trình (đóng băng) | Không sửa tay | Khóa |

Chi tiết thêm/xóa:
*   Thêm: Chưa xác định [?].

Xóa chứng từ:
*   Chứng từ chỉ có thể xóa khi ở trạng thái Nháp.
*   Người dùng chỉ có thể xóa yêu cầu phê duyệt thuộc quyền sở hữu của chính mình khi ở trạng thái Nháp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động định kỳ cho Yêu cầu phê duyệt thông qua các tiến trình chạy ngầm:

XB Approval Timeout Auto Move
*   Tần suất: 5 phút.
*   Trạng thái: Đang hoạt động.
*   Hành động: Thực hiện chuyển bước tự động khi hết thời gian quy định.

XB Approval SLA Multi Reminder
*   Tần suất: 10 phút.
*   Trạng thái: Đang hoạt động.
*   Hành động: Gửi nhắc nhở đa tầng về cam kết mức độ dịch vụ (SLA).

Các tác vụ này được cấu hình theo cấu hình khi cài [?].

#### Thông báo qua Email
Hệ thống gửi thông báo qua Email cho các sự kiện sau:
*   Your turn: Thông báo đến lượt xử lý của người dùng.
*   SLA reminder: Nhắc nhở về thời hạn xử lý.
*   Return from confirm/sign: Thông báo trả lại từ bước xác nhận hoặc ký duyệt.
*   Return during approval: Thông báo trả lại trong quá trình phê duyệt.
*   New comment: Thông báo có bình luận mới.
*   Completed: Thông báo hoàn thành.
*   Agree / opinion: Thông báo đồng ý hoặc đưa ra ý kiến.
*   Returned for rework: Thông báo yêu cầu làm lại.
*   Cancelled (disagree): Thông báo hủy do không đồng ý.

#### Hành động tự động và tác động phụ
Hệ thống thực hiện các hành động tự động sau để đảm bảo luồng nghiệp vụ:
*   Thông báo nhắc nhở bước: Gửi thông báo nhắc nhở cho người dùng.
*   Thông báo liên kết chia sẻ: Gửi thông báo khi kích hoạt hoặc vô hiệu hóa liên kết chia sẻ.
*   Thông báo trả lại cho người yêu cầu: Gửi thông báo cho người dùng liên quan khi yêu cầu được trả lại để làm lại.
*   Gửi email theo mẫu quy trình: Gửi email dựa trên mẫu quy trình phê duyệt.

#### Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên chứng từ:
*   Tên
*   Mã
*   Tham chiếu tài liệu
*   Loại
*   Trạng thái
*   Hết hạn chia sẻ lúc

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động sau khi người dùng tương tác với Yêu cầu phê duyệt:

#### Tạo và cập nhật tệp đính kèm
Hệ thống cho phép người dùng tải lên, cập nhật và tải xuống các tệp đính kèm liên quan đến yêu cầu phê duyệt.
- Tệp đính kèm: Được tạo hoặc cập nhật khi người dùng thực hiện các thao tác xem trước bình luận, tải lên tệp hoặc tải xuống tài liệu nén.
- Tùy chọn in Tóm tắt phê duyệt (thử): Hệ thống kiểm tra xem có Tài liệu chính được thiết lập hay không trước khi mở trình duyệt in. Nếu không có tài liệu chính, hệ thống hiển thị thông báo lỗi.

#### Quản lý bước phê duyệt
Hệ thống tự động quản lý các bước trong quy trình phê duyệt:
- Bước yêu cầu phê duyệt: Hệ thống tạo mới hoặc cập nhật các bước dựa trên cấu hình tùy chỉnh, loại yêu cầu hoặc các hành động bổ sung bước vào cuối quy trình.
- Vòng vòng đời yêu cầu phê duyệt: Hệ thống cập nhật vòng đời khi thực hiện hành động trả về.
- Sự kiện trả về phê duyệt: Hệ thống ghi nhận sự kiện khi hành động trả về được thực hiện.

#### Thông báo và việc cần làm
Hệ thống tự động tạo các Việc cần làm để nhắc nhở hoặc thông báo cho người dùng:
- Việc cần làm: Được tạo khi hệ thống lập lịch hoạt động cho bước phê duyệt, nhắc nhở bước hoặc khi đến lượt người dùng thực hiện.
- Nhật ký kiểm toán phê duyệt: Hệ thống ghi lại lịch sử hành động để phục vụ việc kiểm tra.

#### Bình luận và phản hồi
- Bình luận phê duyệt: Hệ thống ghi nhận bình luận khi người dùng thực hiện hành động trả về, ghi nhận lý do không đồng ý hoặc khi thực hiện các thao tác xem trước.

> **Lưu ý:** Các bút toán kế toán, phiếu kho hoặc dữ liệu lương không được xác định trong dữ kiện hiện tại.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Báo cáo Tổng hợp phê duyệt
* Đường dẫn menu: không có
* Người xem: không có
* Tham số lọc: không có
* Nguồn dữ liệu: không có
* Điều kiện chọn dòng: không có
* Định dạng: HTML
* Khổ giấy: paperformat_xb_approval_summary
* In nhiều bản ghi: không có
* Ngôn ngữ in: không có
* Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Approval Document User | có | có | có | có |
| Approval Document Admin | có | có | có | có |
| user | có | có | có | có |

Hệ thống áp dụng cơ chế phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của nhóm và các nhóm con kế thừa. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với đa công ty, hệ thống có trường công ty và quy tắc lọc theo công ty. Người dùng thuộc nhóm quản trị có quyền xem toàn bộ bản ghi. Người dùng thuộc nhóm duyệt đơn được xem bản ghi thuộc quyền sở hữu, người được chỉ định, hoặc thuộc cùng phòng ban. Các nút Thay đổi người được chỉ định, Trả lại, và Bỏ qua được giới hạn cho nhóm cụ thể. Hệ thống có các chức năng chạy vượt phân quyền để xử lý dữ liệu đa công ty và kiểm tra quyền truy cập.

Vai trò quản trị có quyền xem toàn bộ dữ liệu. [?]
Vai trò người dùng duyệt đơn có quyền xem dữ liệu theo quy tắc lọc của nhóm. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các bước | Danh sách dòng con của chứng từ | Bước yêu cầu phê duyệt |
| Bình luận | Danh sách dòng con của chứng từ | Bình luận phê duyệt |
| Nhật ký kiểm toán | Danh sách dòng con của chứng từ | Nhật ký kiểm toán phê duyệt |
| Sổ đăng ký tài liệu | Danh sách dòng con của chứng từ | Tài liệu yêu cầu phê duyệt |
| Các vòng vòng đời | Danh sách dòng con của chứng từ | Vòng vòng đời yêu cầu phê duyệt |
| Các sự kiện trả về | Danh sách dòng con của chứng từ | Sự kiện trả về phê duyệt |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-011 | Hệ thống sử dụng tham chiếu cứng đến loại hoạt động Todo để tạo hoạt động nhắc nhở cho bước phê duyệt. Việc sử dụng tham chiếu cứng có thể gây lỗi nếu loại hoạt động này bị xóa hoặc thay đổi trong hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/xb_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic xử lý nhắc nhở cho bước phê duyệt là chức năng nghiệp vụ riêng biệt của Xboss. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/xb_approval_request.md](../../_tech/hanh_chinh/xb_approval_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
