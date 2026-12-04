---
title: project.work.package
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.work.package
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# project.work.package

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Gói công việc là chứng từ dùng để quản lý các gói công việc.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Draft -> Đã xác nhận -> Sent / Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Cancel, Send by Email, Reset to Draft
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### project.work.package: Gói công việc: Bấm nút Confirm thì hệ thống làm gì?
Cách hỏi khác: Nút Confirm có tác dụng gì?; Xác nhận gói công việc
Hệ thống chuyển trạng thái gói công việc sang Đã xác nhận. Trạng thái Stage của bản ghi sẽ được cập nhật tương ứng.
Xem mục Confirm.

#### project.work.package: Gói công việc: Làm thế nào để đưa gói công việc về trạng thái bản thảo?
Cách hỏi khác: Cách Reset về Draft; Đưa về bản thảo như thế nào?
Nhấn nút Reset to Draft trên bản ghi đang ở trạng thái Đã xác nhận, Sent hoặc Đã hủy. Hệ thống sẽ cập nhật trường Stage về Draft.
Xem mục Reset to Draft.

#### project.work.package: Gói công việc: Nút Send by Email có tác dụng gì?
Cách hỏi khác: Gửi email bằng nút Send by Email; Nút gửi email
Hệ thống chuyển trạng thái sang Sent và mở cửa sổ soạn thảo email với các cấu hình mặc định như Model gói công việc, Danh sách ID gói công việc được chọn và Chế độ soạn thảo là bình luận.
Xem mục Send by Email.

#### project.work.package: Gói công việc: Tại sao không thể sửa tên gói công việc khi nó đã được xác nhận?
Cách hỏi khác: Khóa sửa tên khi Đã xác nhận; Tại sao không cho sửa thông tin?
Các trường Name, Date, Responsible User, Project, Work Package Lines và Khách hàng bị khóa khi trạng thái thuộc nhóm Đã xác nhận hoặc Sent.
Xem mục Sửa và xóa theo trạng thái.

#### project.work.package: Gói công việc: Bấm nút Cancel thì hệ thống xử lý thế nào?
Cách hỏi khác: Nút Cancel làm gì?; Hủy gói công việc
Hệ thống cập nhật trường Stage thành Đã hủy. Bản ghi sẽ được sinh ra ở trạng thái Đã hủy.
Xem mục Cancel.

#### project.work.package: Gói công việc: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào mặc định khi tạo mới?; Các trường tự động điền là gì?
Hệ thống tự động điền các trường sau: Date, Company, Responsible User và Stage mặc định là Draft.
Xem mục Giá trị tự động điền.

#### project.work.package: Gói công việc: Khi chọn Dự án thì hệ thống tự điền trường nào?
Cách hỏi khác: Đổi Project thì hiện gì?; Chọn dự án tự điền gì?
Khi đổi Project, hệ thống tự điền trường Khách hàng.
Xem mục Giá trị tự động điền.

#### project.work.package: Gói công việc: Ai có quyền xóa gói công việc?
Cách hỏi khác: Ai được phép xóa?; Quyền xóa gói công việc?
Người dùng thuộc vai trò Người dùng dự án có quyền đọc, ghi, tạo và xóa bản ghi gói công việc.
Xem mục Phân quyền.

#### project.work.package: Gói công việc: Tại sao không xóa được gói công việc ở trạng thái Đã xác nhận?
Cách hỏi khác: Tại sao báo lỗi khi xóa?; Điều kiện xóa gói công việc?
Hệ thống chỉ cho phép xóa chứng từ khi ở trạng thái Draft. Nếu không phải trạng thái Draft, hệ thống sẽ báo lỗi "You can not delete record which is not in draft state.".
Xem mục Xóa.

#### project.work.package: Gói công việc: Nút Send by Email có tác động gì đến trạng thái?
Cách hỏi khác: Nhấn gửi email thì trạng thái đổi thế nào?; Gửi email đổi trạng thái gì?
Hệ thống chuyển trạng thái sang Sent và mở cửa sổ soạn thảo email với các cấu hình mặc định.
Xem mục Send by Email.

#### project.work.package: Gói công việc: Các trường nào bị khóa khi gói công việc ở trạng thái Sent?
Cách hỏi khác: Trạng thái Sent khóa những gì?; Không sửa được gì khi gửi?
Các trường Name, Date, Responsible User, Project, Work Package Lines và Khách hàng bị khóa khi trạng thái thuộc nhóm Đã xác nhận hoặc Sent.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Jobs ‣ Job Orders ‣ Work Packages để quản lý các gói công việc.

Hệ thống tự động cấp số chứng từ theo định dạng JOB/PACKAGE/xxxx. Số thứ tự được quản lý riêng cho loại chứng từ này.

Các trường bắt buộc phải nhập khi tạo mới:
* Tên
* Ngày
* Người chịu trách nhiệm
* Dự án
* Khách hàng

Các trường cần chọn danh mục:
* Công ty
* Người chịu trách nhiệm
* Dự án
* Khách hàng

## Quy trình

Draft -> Đã xác nhận -> Sent / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Draft | Đã xác nhận | Confirm | - | Trạng thái Draft |
| Draft | Đã hủy | Cancel | - | Trạng thái Draft |
| Draft, Đã xác nhận | Sent | Send by Email | - | - |
| Sent, Đã xác nhận, Đã hủy | Draft | Reset to Draft | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Work Packages.
2. Chọn Work Packages để tạo mới.
3. Nhập các thông tin bắt buộc:
    - Name
    - Date
    - Responsible User
    - Project
    - Khách hàng
4. Nhấn Save.
Kết quả: Hệ thống tạo mới bản ghi với số thứ tự tự động theo định dạng JOB/PACKAGE/xxxx.

### Xác nhận
1. Chọn bản ghi ở trạng thái Draft.
2. Nhấn nút Confirm.
Kết quả: Hệ thống cập nhật trường Stage.

### Hủy
1. Chọn bản ghi ở trạng thái Draft.
2. Nhấn nút Cancel.
Kết quả: Hệ thống cập nhật trường Stage.

### Gửi qua Email
1. Chọn bản ghi ở trạng thái Draft hoặc Confirm.
2. Nhấn nút Send by Email.
Kết quả: Hệ thống cập nhật trường Stage.

### Đưa về bản thảo
1. Chọn bản ghi ở trạng thái Sent, Confirm hoặc Cancel.
2. Nhấn nút Reset to Draft.
Kết quả: Hệ thống cập nhật trường Stage.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản gửi gói công việc qua email

Kịch bản này mô tả quy trình từ lúc khởi tạo gói công việc đến khi gửi thông báo cho đối tác.

1. Người dùng tạo gói công việc mới với trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận. Hệ thống tự động cập nhật trạng thái và ghi nhận bút toán Nợ/Có theo trường cấu hình.
3. Người dùng nhấn nút Send by Email. Hệ thống thực hiện các bước sau:
   - Chuyển trạng thái gói công việc sang Sent.
   - Mở cửa sổ soạn thảo email với các cấu hình mặc định:
     - Loại nội dung mặc định là gói công việc.
     - Danh sách ID gói công việc được chọn.
     - Sử dụng mẫu email nếu có.
     - Chế độ soạn thảo là bình luận.
     - Đánh dấu đã gửi.
     - Ép gửi email.
   - Hệ thống lấy dữ liệu trường Stage từ dữ liệu hiện tại.
   - Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Gói công việc: Gói A
- Trạng thái ban đầu: Draft
- Trạng thái sau khi xác nhận: Đã xác nhận
- Trạng thái sau khi gửi: Sent

### Kịch bản hủy và đưa về bản thảo

Kịch bản này mô tả việc hủy một gói công việc đã được xác nhận và đưa về trạng thái chờ xử lý.

1. Người dùng tạo gói công việc ở trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.
3. Người dùng nhấn nút Cancel để chuyển trạng thái sang Đã hủy.
4. Người dùng nhấn nút Reset to Draft. Hệ thống thực hiện các bước sau:
   - Chuyển trạng thái của gói công việc về Draft.
   - Cập nhật giá trị trường Stage.
   - Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Gói công việc: Gói B
- Trạng thái ban đầu: Draft
- Trạng thái sau khi xác nhận: Đã xác nhận
- Trạng thái sau khi hủy: Đã hủy
- Trạng thái sau khi reset: Draft

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của mục này. | Tùy chỉnh Xboss |
| Date | Date | Ngày thực hiện. | Tùy chỉnh Xboss |
| Company | Company | Công ty quản lý. | Tùy chỉnh Xboss |
| Responsible User | Responsible User | Người chịu trách nhiệm. | Tùy chỉnh Xboss |
| Project | Project | Dự án liên quan. | Tùy chỉnh Xboss |
| Work Package Lines | Work Package Lines | Danh sách các gói công việc. | Tùy chỉnh Xboss |
| Number | Number | - | Tùy chỉnh Xboss |
| Khách hàng | Customer | - | Tùy chỉnh Xboss |
| Stage | Stage | Trạng thái hiện tại. | Tùy chỉnh Xboss |
| Internal Notes | Internal Notes | Ghi chú nội bộ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Company | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Responsible User | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Project | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Work Package Lines | Người dùng nhập | - | - | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Number | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Khách hàng | Người dùng nhập | điền khi đổi Project | Luôn bắt buộc | Khóa khi Stage thuộc (Đã xác nhận, Sent) |
| Stage | Người dùng nhập | mặc định Draft | - | Luôn sửa được |
| Internal Notes | Người dùng nhập | - | - | Khóa khi Stage thuộc (Đã xác nhận, Sent) |

### Trường lựa chọn

Giá trị của Stage:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Chứng từ đang trong quá trình soạn thảo. |
| Đã xác nhận | Chứng từ đã được phê duyệt. |
| Sent | Chứng từ đã được gửi đi. |
| Đã hủy | Chứng từ đã bị hủy bỏ. |

## Giá trị tự động điền

Lúc tạo mới:
- Date: mặc định tính lúc tạo mới [Code]
- Company: mặc định tính lúc tạo mới [Code]
- Responsible User: mặc định tính lúc tạo mới [Code]
- Stage: mặc định Draft

Khi chọn hoặc đổi trường trên form:
- Khi đổi Project: hệ thống điền Khách hàng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Number (gán thêm khi lưu mới)

Khi bấm nút:
- Send by Email: ghi Stage
- Confirm: ghi Stage
- Cancel: ghi Stage
- Reset to Draft: ghi Stage

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send by Email | Trạng thái Draft, Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Confirm | Trạng thái Draft | - | Tùy chỉnh Xboss | có |
| Cancel | Trạng thái Draft | - | Tùy chỉnh Xboss | có |
| Reset to Draft | Trạng thái Sent, Đã xác nhận, Đã hủy | - | Tùy chỉnh Xboss | có |

#### Send by Email
- Kích hoạt: nút Send by Email trên gói công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Draft hoặc Đã xác nhận
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái sang Sent
  2. Hệ thống mở cửa sổ soạn thảo email với các cấu hình mặc định:
     - Model mặc định là gói công việc
     - Danh sách ID gói công việc được chọn
     - Sử dụng mẫu email nếu có
     - Chế độ soạn thảo là bình luận
     - Đánh dấu đã gửi
     - Ép gửi email
- Dữ liệu tự lấy: Stage lấy từ dữ liệu hiện tại
- Kết quả: trạng thái đổi thành Sent; sinh cửa sổ soạn thảo email; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên gói công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đã xác nhận, Sent, Đã hủy.
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái của gói công việc về Draft.
- Dữ liệu tự lấy: -
- Kết quả: trường Stage đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên gói công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Draft. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái gói công việc sang Đã xác nhận
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Stage đổi giá trị; sinh gói công việc ở trạng trạng thái Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên gói công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Draft. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái gói công việc sang Đã hủy
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Stage đổi giá trị thành Đã hủy; sinh gói công việc ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: không có
- Điều kiện trước: trạng thái Draft. Thiếu thì hệ thống báo "You can not delete record which is not in draft state."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của gói công việc.
  2. Nếu không phải trạng thái Draft, hệ thống dừng xử lý và báo lỗi.
  3. Nếu hợp lệ, hệ thống thực hiện xóa bản ghi.
- Dữ liệu tự lấy: không có
- Kết quả: xóa bản ghi; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự từ chuỗi số của gói công việc.
  2. Hệ thống cập nhật số thứ tự vào dữ liệu tạo mới.
- Dữ liệu tự lấy: Số lấy từ chuỗi số của gói công việc
- Kết quả: Số được cập nhật; sinh gói công việc ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Trình soạn thảo email được mở từ nút Send by Email.

Người dùng cần chọn bản ghi trước khi mở trình soạn thảo này.

Các trường nhập và giá trị mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
- Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Thông báo chính: Giá trị mặc định chưa xác định [?].
- Sử dụng mẫu: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ.
- Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Bố cục email thông báo: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
- Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lú).
- Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
- Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
- Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
- Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
- ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Miền hiệu lực: Giá trị mặc định chưa xác định [?].
- Người phụ trách: Giá trị mặc định chưa xác định [?].
- Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lưu).
- Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu).
- Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
- Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu).

Kết quả:
- Nút Save cập nhật trường Tệp đính kèm.
- Nút Cancel cập nhật trường Tiêu đề.
- Nút Send hiển thị khi bản ghi là một nhật ký.
- Nút Log hiển thị khi bản ghi không là một nhật ký.
- Nút Save Template hiển thị theo điều kiện trên màn hình và cập nhật trường Tiêu đề.

Người dùng có thể hủy thao tác bằng nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Name | Draft | Cho phép sửa |
| Name | Đã xác nhận | Khóa |
| Name | Sent | Khóa |
| Name | Đã hủy | Cho phép sửa |
| Date | Draft | Cho phép sửa |
| Date | Đã xác nhận | Khóa |
| Date | Sent | Khóa |
| Date | Đã hủy | Cho phép sửa |
| Company | Draft | Không sửa tay |
| Company | Đã xác nhận | Không sửa tay |
| Company | Sent | Không sửa tay |
| Company | Đã hủy | Không sửa tay |
| Responsible User | Draft | Cho phép sửa |
| Responsible User | Đã xác nhận | Khóa |
| Responsible User | Sent | Khóa |
| Responsible User | Đã hủy | Cho phép sửa |
| Project | Draft | Cho phép sửa |
| Project | Đã xác nhận | Khóa |
| Project | Sent | Khóa |
| Project | Đã hủy | Cho phép sửa |
| Work Package Lines | Draft | Cho phép sửa |
| Work Package Lines | Đã xác nhận | Khóa |
| Work Package Lines | Sent | Khóa |
| Work Package Lines | Đã hủy | Cho phép sửa |
| Number | Draft | Không sửa tay |
| Number | Đã xác nhận | Không sửa tay |
| Number | Sent | Không sửa tay |
| Number | Đã hủy | Không sửa tay |
| Khách hàng | Draft | Cho phép sửa |
| Khách hàng | Đã xác nhận | Khóa |
| Khách hàng | Sent | Khóa |
| Khách hàng | Đã hủy | Cho phép sửa |
| Internal Notes | Draft | Cho phép sửa |
| Internal Notes | Đã xác nhận | Khóa |
| Internal Notes | Sent | Khóa |
| Internal Notes | Đã hủy | Cho phép sửa |

Chi tiết điều kiện:
*   Thêm/Sửa: Các trường Name, Date, Responsible User, Project, Work Package Lines, Khách hàng và Internal Notes bị khóa khi trạng thái thuộc nhóm Đã xác nhận hoặc Sent.
*   Xóa: Hệ thống chỉ cho phép xóa chứng từ khi ở trạng thái Draft.

> **Quan trọng:** Hệ thống ngăn chặn việc xóa chứng từ nếu trạng thái khác với Draft.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Work Package
Mở tại: Danh sách Gói công việc.
Người xem: Chưa xác định [?].
Tham số lọc: Chưa xác định [?].
Nguồn dữ liệu: Gói công việc.
Điều kiện chọn dòng: Chưa xác định [?].
Định dạng: PDF.
Khổ giấy: Chưa xác định [?].
In nhiều bản ghi: Chưa xác định [?].
Ngôn ngữ in: Chưa xác định [?].
Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án chỉ thấy các bản ghi có ID người dùng trùng với ID của chính họ. Quy tắc lọc cho Quản lý dự án chưa xác định [?]. Quy tắc đa công ty áp dụng cho mọi người cho phép xem bản ghi không có công ty hoặc thuộc các công ty đang chọn.

Quyền truy cập mẫu dữ liệu được gộp qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò Người dùng dự án có quyền đọc, ghi, tạo và xóa bản ghi gói công việc. Vai trò Quản lý dự án chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_work_package.md](../../_tech/du_an_thi_cong/project_work_package.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
