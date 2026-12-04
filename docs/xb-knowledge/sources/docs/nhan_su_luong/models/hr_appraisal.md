---
title: Đánh giá nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.appraisal
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Đánh giá nhân viên

Đánh giá nhân viên là chứng từ dùng để ghi nhận kết quả làm việc và năng lực của nhân viên trong kỳ đánh giá. Bộ phận nhân sự và quản lý trực tiếp sử dụng để theo dõi tiến độ hoàn thành mục tiêu và phản hồi của các bên. Chứng từ bao gồm các trạng thái như Chờ xác nhận, Chờ thực hiện, Đã gửi đến N, Chờ N+1 xác nhận, Hoàn tất và Đã hủy.

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đánh giá nhân viên
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chờ xác nhận, Chờ thực hiện, Đã gửi đến N, Chờ N+1 xác nhận, Hoàn tất, Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Mark as Done, Cancel, Reopen, Send by email, Ask Feedback, Start performance appraisal, Goals, Employee Appraisals, Calendar Event, Survey Inputs, Return
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Năng lực nhân viên, Yêu cầu phản hồi để đánh giá, Kết quả KPI

## Hỏi đáp nhanh

#### Đánh giá nhân viên: Làm thế nào để hủy một bản ghi đánh giá?
Cách hỏi khác: Cách hủy đánh giá; Hủy chứng từ.
Nhấn nút Cancel. Hệ thống cập nhật trạng thái Đã hủy nếu Trạng thái hiện tại khác Chờ thực hiện hoặc người dùng hiện tại không thuộc Người dùng cấp quản lý và không Là quản lý.
Xem mục Hủy.

#### Đánh giá nhân viên: Làm thế nào để mở lại một bản ghi đã hoàn tất?
Cách hỏi khác: Cách Reopen; Mở lại đánh giá.
Nhấn nút Reopen. Hệ thống cập nhật trạng thái nếu Trạng thái hiện tại khác Hoàn tất và khác Đã hủy hoặc người dùng hiện tại không thuộc Người dùng cấp quản lý và không Là quản lý.
Xem mục Mở lại.

#### Đánh giá nhân viên: Làm thế nào để yêu cầu phản hồi từ nhân viên?
Cách hỏi khác: Cách gửi yêu cầu phản hồi; Ask Feedback.
Nhấn nút Ask Feedback. Hệ thống thực hiện yêu cầu phản hồi khi Trạng thái khác Chờ thực hiện.
Xem mục Gửi phản hồi.

#### Đánh giá nhân viên: Làm thế nào để gửi thông tin đánh giá qua email?
Cách hỏi khác: Gửi email đánh giá; Send by email.
Nhấn nút Send by email. Hệ thống gửi thông tin qua email khi Trạng thái khác Chờ xác nhận.
Xem mục Gửi qua email.

#### Đánh giá nhân viên: Tại sao không thể xóa chứng từ?
Cách hỏi khác: Tại sao không xóa được; Lỗi không xóa được chứng từ.
Chứng từ chỉ có thể xóa khi ở trạng thái Chờ xác nhận.
Xem mục Xóa chứng từ.

#### Đánh giá nhân viên: Trường nào không được sửa khi ở trạng thái Chờ xác nhận?
Cách hỏi khác: Trường nào bị khóa khi đang chờ xác nhận; Có thể sửa gì khi đang chờ xác nhận?
Các trường Nhân viên, Quản lý, Năng lực, Điểm chỉ số, Điểm đánh giá KPI, Điểm đánh giá năng lực, Điểm đánh giá thành tích chung, Điểm KPI tự đánh giá, Điểm năng lực tự đánh giá, Điểm thành tích chung tự đánh giá, Quản lý cấp N+1, Đánh giá KPI, Năng lực trọng yếu, Lộ trình, Vị trí công việc được đề xuất, Nội dung đề xuất, Ngày thay đổi công việc, Đề xuất của quản lý, Giải pháp của quản lý, Thời hạn QL N, Thời hạn QL N+1, Năng lực chuyên môn, Số năng lực tự đánh giá đạt, Số năng lực tự đánh giá cần cải thiện, Tổng điểm năng lực chuyên môn tự đánh giá, Số năng lực đạt, Số năng lượng cần cải thiện, Tổng điểm năng lực chuyên môn đều bị khóa khi ở trạng thái Khác Chờ xác nhận.
Xem mục Sửa và xóa theo trạng thái

#### Đánh giá nhân viên: Hệ thống tự động gửi thông báo gì khi xác nhận đánh giá?
Cách hỏi khác: Thông báo xác nhận đánh giá gửi đi đâu; Xác nhận đánh giá gửi gì?
Hệ thống gửi thông báo qua email với tiêu đề [Tên nhân viên]: Appraisal Confirmed và nội dung thông báo việc đánh giá được xác nhận.
Xem mục Tự động chạy và thông báo

#### Đánh giá nhân viên: Ai có quyền thực hiện các thao tác trên chứng từ?
Cách hỏi khác: Ai được làm các nút này; Quyền thực hiện các nút?
Nút Mark as Done, Cancel, Reopen, Ask Feedback và Survey Inputs chỉ hiển thị khi người dùng hiện tại không thuộc Người dùng cấp quản lý và không Là quản lý.
Xem mục Quy trình

#### Đánh giá nhân viên: Hệ thống có liên kết với phân hệ nào khác không?
Cách hỏi khác: Có liên kết với phân hệ nào không; Liên kết với hệ thống khác?
Hệ thống liên kết với Năng lực nhân viên, Yêu cầu phản hồi để đánh giá và Kết quả KPI. Hệ thống thực hiện sao chép dữ liệu khi xác nhận và lấy dữ liệu cho Kết quả KPI.
Xem mục Liên kết phân hệ khác

#### Đánh giá nhân viên: Có thể xóa chứng từ khi nào?
Cách hỏi khác: Khi nào được xóa chứng từ; Điều kiện xóa chứng từ?
Chứng từ chỉ có thể xóa khi ở trạng thái Chờ xác nhận.
Xem mục Sửa và xóa theo trạng thái

#### Đánh giá nhân viên: Các trường nào tự động tính toán khi gửi yêu cầu phản hồi?
Cách hỏi khác: Trường nào tự tính khi yêu cầu phản hồi; Tính toán gì khi gửi phản hồi?
Trường Hạn trả lời sẽ tự tính khi thực hiện hành động yêu cầu phản hồi để đánh giá.
Xem mục Wizard

#### Đánh giá nhân viên: Hệ thống có báo cáo gì liên quan không?
Cách hỏi khác: Có báo cáo nào không; Xem báo cáo ở đâu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Truy cập đường dẫn: Appraisals ‣ Appraisals.

Danh mục cần khai báo trước:
- Nhân viên
- Người dùng nhân viên
- Công ty
- Bộ phận
- Đánh giá cuối cùng
- Đánh giá tổng kết
- Xếp loại tự đánh giá
- Xếp loại đánh giá
- Quản lý cấp N+1

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Chờ xác nhận -> Chờ thực hiện -> Đã gửi đến N -> Chờ N+1 xác nhận -> Hoàn tất / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chờ xác nhận | Chờ thực hiện | Confirm | - | Theo điều kiện trên màn hình |
| Chờ thực hiện | Hoàn tất | Mark as Done | - | Trạng thái khác Chờ thực hiện hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý |
| Chờ thực hiện | Đã hủy | Cancel | - | Trạng thái khác Chờ thực hiện hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý |
| Chờ thực hiện | Chờ xác nhận | Reopen | - | Trạng thái khác Hoàn tất và Trạng thái khác Đã hủy hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý |
| Chờ xác nhận | - | Send by email | - | Trạng thái khác Chờ xác nhận |
| Chờ thực hiện | - | Ask Feedback | - | Trạng thái khác Chờ thực hiện |
| Chờ thực hiện | - | Start performance appraisal | - | Đang thực hiện là sai |
| Chờ xác nhận | - | Goals | - | Luôn |
| Chờ thực hiện | - | Employee Appraisals | hr user | Số đánh giá < 2 hoặc không Nhân viên |
| Chờ thực hiện | - | Calendar Event | - | Luôn |
| Chờ thực hiện | - | Survey Inputs | - | Không Đã yêu cầu phản hồi hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý |
| Chờ xác nhận | - | Return | - | Trạng thái không thuộc (Chờ N+1 xác nhận, Đã gửi đến N) hoặc (Trạng thái là Chờ N+1 xác nhận và không Là quản lý gián tiếp) hoặc (Trạng thái là Đã gửi đến N và không Là quản lý) |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Appraisals.
2. Chọn tạo mới chứng từ Đánh giá nhân viên.
3. Nhập các thông tin bắt buộc:
    - Nhân viên
    - Ngày đánh giá
    - Trạng thái
    - Thời hạn QL N
    - Thời hạn QL N+1
4. Nhấn Lưu.
Kết quả: Hệ thống tạo mới chứng từ đánh giá với các thông tin cơ bản.

### Xác nhận
1. Chọn chứng từ cần xử lý.
2. Nhấn Confirm.
Kết quả: Hệ thống cập nhật trường Trạng thái.

### Đánh dấu hoàn thành
1. Chọn chứng từ cần xử lý.
2. Nhấn Mark as Done.
Kết quả: Hệ thống cập nhật trường Trạng thái.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** khác **Chờ thực hiện** hoặc người dùng hiện tại không thuộc **Người dùng cấp quản lý** và không **Là quản lý**.

### Hủy
1. Chọn chứng từ cần xử lý.
2. Nhấn Cancel.
Kết quả: Hệ thống cập nhật trường Trạng thái.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** khác **Chờ thực hiện** hoặc người dùng hiện tại không thuộc **Người dùng cấp quản lý** và không **Là quản lý**.

### Mở lại
1. Chọn chứng từ cần xử lý.
2. Nhấn Reopen.
Kết quả: Hệ thống cập nhật trường Trạng thái.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** khác **Hoàn tất**, **Trạng thái** khác **Đã hủy** hoặc người dùng hiện tại không thuộc **Người dùng cấp quản lý** và không **Là quản lý**.

### Gửi phản hồi
1. Chọn chứng từ cần xử lý.
2. Nhấn Ask Feedback.
Kết quả: Hệ thống thực hiện yêu cầu phản hồi.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** khác **Chờ thực hiện**.

### Trả lại
1. Chọn chứng từ cần xử lý.
2. Nhấn Return.
Kết quả: Hệ thống trả chứng từ về bước trước đó.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** không thuộc (**Chờ N+1 xác nhận**, **Đã gửi đến N**) hoặc (**Trạng thái** là **Chờ N+1 xác nhận** và không **Là quản lý gián tiếp**) hoặc (**Trạng thái** là **Đã gửi đến N** và không **Là quản lý**).

### Xem mục tiêu
1. Nhấn Xem mục tiêu.
Kết quả: Hệ thống mở thông tin mục tiêu.

### Xem đánh giá nhân viên
1. Nhấn Xem đánh giá nhân viên.
Kết quả: Hệ thống mở thông tin đánh giá nhân viên.
> **Lưu ý:** Nút này chỉ hiển thị khi **Số đánh giá** < 2 hoặc không **Nhân viên**.

### Xem sự kiện lịch
1. Nhấn Xem sự kiện lịch.
Kết quả: Hệ thống mở sự kiện lịch.

### Xem đầu vào khảo sát
1. Nhấn Xem đầu vào khảo sát.
Kết quả: Hệ thống mở các đầu vào khảo sát.
> **Lưu ý:** Nút này chỉ hiển thị khi không **Đã yêu cầu phản hồi** hoặc người dùng hiện tại không thuộc **Người dùng cấp quản lý** và không **Là quản lý**.

### Bắt đầu đánh giá hiệu suất
1. Nhấn Start performance appraisal.
Kết quả: Hệ thống bắt đầu quy trình đánh giá hiệu suất.
> **Lưu ý:** Nút này chỉ hiển thị khi **Đang thực hiện** là sai.

### Gửi qua email
1. Chọn chứng từ cần xử lý.
2. Nhấn Send by email.
Kết quả: Hệ thống gửi thông tin qua email.
> **Lưu ý:** Nút này chỉ hiển thị khi **Trạng thái** khác **Chờ xác nhận**.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản minh họa đầu cuối

### Kịch bản hoàn tất đánh giá nhân viên
Kịch bản này mô tả quy trình từ khi bắt đầu đánh giá cho đến khi hoàn tất bởi người quản lý.

1. Người dùng tạo Đánh giá nhân viên với trạng thái Chờ xác nhận.
2. Người dùng nhấn nút Confirm. Hệ thống chuyển trạng thái sang Chờ thực hiện.
3. Người dùng thực hiện đánh giá và nhấn nút Mark as Done.
4. Hệ thống cập nhật trạng thái thành Hoàn tất.
5. Hệ thống ghi nhận phản hồi hoạt động.
6. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Trạng thái ban đầu: Chờ xác nhận
- Trạng thái sau khi nhấn Confirm: Chờ thực hiện
- Trạng thái sau khi nhấn Mark as Done: Hoàn tất

### Kịch bản hủy đánh giá nhân viên
Kịch bản này mô tả quy trình hủy bỏ một bản đánh giá đang trong quá trình thực hiện.

1. Người dùng tạo Đánh giá nhân viên với trạng thái Chờ xác nhận.
2. Người dùng nhấn nút Confirm. Hệ thống chuyển trạng thái sang Chờ thực hiện.
3. Người dùng nhấn nút Cancel.
4. Hệ thống chuyển trạng thái sang Đã hủy.
5. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Trạng thái ban đầu: Chờ xác nhận
- Trạng thái sau khi nhấn Confirm: Chờ thực hiện
- Trạng thái sau khi nhấn Cancel: Đã hủy

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (80 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Xác định trạng thái hoạt động của hồ sơ. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Liên kết với nhân viên cụ thể. | Tùy chỉnh Xboss |
| Người dùng nhân viên | Employee User | Liên kết với tài khoản người dùng của nhân viên. | Tùy chỉnh Xboss |
| Công ty | Company Id | Xác định công ty quản lý nhân viên. | Tùy chỉnh Xboss |
| Bộ phận | Department | Xác định bộ phận làm việc của nhân viên. | Tùy chỉnh Xboss |
| Hình ảnh 128 | Image 128 | - | Tùy chỉnh Xboss |
| Hình ảnh | Image 1920 | - | Tùy chỉnh Xboss |
| Hình đại diện 128 | Avatar 128 | - | Tùy chỉnh Xboss |
| Ảnh đại diện | Avatar 1920 | - | Tùy chỉnh Xboss |
| Đánh giá cuối cùng | Last Appraisal Id | Liên kết với kết quả đánh giá gần nhất. | Tùy chỉnh Xboss |
| Ngày đánh giá cuối cùng | Last Appraisal Date | Ghi lại ngày thực hiện đánh giá gần nhất. | Tùy chỉnh Xboss |
| Số đánh giá | Employee Appraisal Count | Số lượng các lần đánh giá đã thực hiện. | Tùy chỉnh Xboss |
| Số lượng mục tiêu chưa hoàn thành | Uncomplete Goals Count | Số lượng mục tiêu chưa hoàn thành. | Tùy chỉnh Xboss |
| Mẫu phản hồi nhân viên | Employee Feedback Template | Mẫu nội dung phản hồi của nhân viên. | Tùy chỉnh Xboss |
| Mẫu phản hồi của quản lý | Manager Feedback Template | Mẫu nội dung phản hồi của quản lý. | Tùy chỉnh Xboss |
| Ngày đánh giá | Appraisal Date | Ngày kết thúc quá trình đánh giá. | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái hiện tại của hồ sơ. | Tùy chỉnh Xboss |
| Quản lý | Manager Ids | Danh sách các quản lý trực tiếp. | Tùy chỉnh Xboss |
| Người dùng cấp quản lý | Manager Users | Danh sách tài khoản người dùng của quản lý. | Tùy chỉnh Xboss |
| Cuộc họp | Meetings | Danh sách các cuộc họp liên quan. | Tùy chỉnh Xboss |
| Meeting Count | Meeting Count | - | Tùy chỉnh Xboss |
| Phỏng vấn cuối cùng | Final Interview | Ngày thực hiện phỏng vấn cuối cùng. | Tùy chỉnh Xboss |
| Là quản lý | Is Manager | Xác định nhân viên có phải là quản lý không. | Tùy chỉnh Xboss |
| Tự động điền cho nhân viên | Employee Autocomplete Ids | - | Tùy chỉnh Xboss |
| Đang chờ phản hồi từ nhân viên/quản lý | Waiting Feedback from Employee/Managers | Trạng thái chờ phản hồi từ nhân viên hoặc quản lý. | Tùy chỉnh Xboss |
| Phản hồi của nhân viên | Employee Feedback | Nội dung phản hồi từ phía nhân viên. | Tùy chỉnh Xboss |
| Hiển thị đầy đủ phản hồi của nhân viên | Show Employee Feedback Full | Cài đặt hiển thị đầy đủ phản hồi nhân viên. | Tùy chỉnh Xboss |
| Phản hồi của quản lý | Manager Feedback | Nội dung phản hồi từ phía quản lý. | Tùy chỉnh Xboss |
| Hiển thị đầy đủ phản hồi của quản lý | Show Manager Feedback Full | Cài đặt hiển thị đầy đủ phản hồi quản lý. | Tùy chỉnh Xboss |
| Phản hồi của nhân viên đã đăng | Employee Feedback Published | Trạng thái phản hồi của nhân viên đã đăng. | Tùy chỉnh Xboss |
| Phản hồi của quản lý đã đăng | Manager Feedback Published | Trạng thái phản hồi của quản lý đã đăng. | Tùy chỉnh Xboss |
| Có thể thấy nhân viên đăng | Can See Employee Publish | Quyền xem phản hồi của nhân viên. | Tùy chỉnh Xboss |
| Có thể thấy quản lý đăng | Can See Manager Publish | Quyền xem phản hồi của quản lý. | Tùy chỉnh Xboss |
| Đánh giá tổng kết | Final Rating | Liên kết với ghi chú đánh giá tổng kết. | Tùy chỉnh Xboss |
| Ghi chú cá nhân | Private Note | Nội dung ghi chú cá nhân. | Tùy chỉnh Xboss |
| Kế hoạch đánh giá đã đăng | Appraisal Plan Posted | Trạng thái kế hoạch đánh giá đã đăng. | Tùy chỉnh Xboss |
| Thuộc tính | Properties | - | Tùy chỉnh Xboss |
| Năng lực | Skills | Danh sách các năng lực của nhân viên. | Tùy chỉnh Xboss |
| Đã yêu cầu phản hồi | Asked Feedback | Danh sách các yêu cầu phản hồi. | Tùy chỉnh Xboss |
| Khảo sát | Survey Ids | Danh sách các khảo sát đã gửi đi. | Tùy chỉnh Xboss |
| Số khảo sát đã hoàn thành | Completed Survey Count | Số lượng khảo sát đã hoàn thành. | Tùy chỉnh Xboss |
| Tổng số khảo sát | Total Survey Count | Tổng số lượng khảo sát. | Tùy chỉnh Xboss |
| Xếp loại tự đánh giá | Employee Assessment Note Id | Xếp loại cho phần tự đánh giá của nhân viên. | Tùy chỉnh Xboss |
| Xếp loại đánh giá | Assessment Note Id | Xếp loại cho phần đánh giá của quản lý. | Tùy chỉnh Xboss |
| Kỳ chỉ số từ | Indicator Period From | Ngày bắt đầu của kỳ chỉ số. | Tùy chỉnh Xboss |
| Kỳ chỉ số đến | Indicator Period To | Ngày kết thúc của kỳ chỉ số. | Tùy chỉnh Xboss |
| Điểm chỉ số | Indicator Score | Điểm số của chỉ số. | Tùy chỉnh Xboss |
| Điểm chỉ số tự đánh giá | Self Indicator Score | Điểm số của chỉ số trong phần tự đánh giá. | Tùy chỉnh Xboss |
| Có chỉ số | Has Indicator | Xác định xem có chỉ số hay không. | Tùy chỉnh Xboss |
| Điểm đánh giá KPI | Kpi Score | Điểm đánh giá cho KPI. | Tùy chỉnh Xboss |
| Điểm đánh giá năng lực | Capacity Score | Điểm đánh giá cho năng lực. | Tùy chỉnh Xboss |
| Điểm đánh giá thành tích chung | Pa Score | Điểm đánh giá thành tích chung. | Tùy chỉnh Xboss |
| Điểm KPI tự đánh giá | Employee Kpi Score | Điểm KPI trong phần tự đánh giá. | Tùy chỉnh Xboss |
| Điểm năng lực tự đánh giá | Employee Capacity Score | Điểm năng lực trong phần tự đánh giá. | Tùy chỉnh Xboss |
| Điểm thành tích chung tự đánh giá | Employee Pa Score | Điểm thành tích chung trong phần tự đánh giá. | Tùy chỉnh Xboss |
| Quản lý cấp N+1 | Indirect Manager | Thông tin quản lý cấp trên. | Tùy chỉnh Xboss |
| Là quản lý gián tiếp | Is Indirect Manager | Xác định xem có quản lý gián tiếp hay không. | Tùy chỉnh Xboss |
| Đánh giá KPI | Kpi Assessment Ids | Danh sách các đánh giá KPI. | Tùy chỉnh Xboss |
| Năng lực trọng yếu | Key Capacity Ids | Danh sách các năng lực trọng yếu. | Tùy chỉnh Xboss |
| Lộ trình | Roadmap | Lựa chọn lộ trình phát triển. | Tùy chỉnh Xboss |
| Vị trí công việc được đề xuất | Proposed Job Position | Vị trí công việc được đề xuất. | Tùy chỉnh Xboss |
| Nội dung đề xuất | Proposed Department | Nội dung đề xuất thay đổi. | Tùy chỉnh Xboss |
| Ngày thay đổi công việc | Proposed Job Change Date | Ngày dự kiến thay đổi công việc. | Tùy chỉnh Xboss |
| Nội dung đề xuất | Proposed Content | Nội dung chi tiết của đề xuất. | Tùy chỉnh Xboss |
| Đề xuất của quản lý | Proposed Manager Content | Nội dung đề xuất từ phía quản lý. | Tùy chỉnh Xboss |
| Giải pháp của quản lý | Solution Manager | Giải pháp đề xuất từ quản lý. | Tùy chỉnh Xboss |
| Thời hạn QL N | Deadline Direct Manager | Thời hạn cho quản lý trực tiếp. | Tùy chỉnh Xboss |
| Thời hạn QL N+1 | Deadline Indirect Manager | Thời hạn cho quản lý gián tiếp. | Tùy chỉnh Xboss |
| Đang thực hiện | Is Processing | Xác định trạng thái đang xử lý. | Tùy chỉnh Xboss |
| Năng lực chuyên môn | Technical Skills | Danh sách các năng lực chuyên môn. | Tùy chỉnh Xboss |
| Số năng lực tự đánh giá đạt | Self Technical Skill Pass Count | Số lượng năng lực đạt trong tự đánh giá. | Tùy chỉnh Xboss |
| Số năng lực tự đánh giá cần cải thiện | Self Technical Skill Need Improve Count | Số lượng năng lực cần cải thiện trong tự đánh giá. | Tùy chỉnh Xboss |
| Tổng điểm năng lực chuyên môn tự đánh giá | Self Technical Skill Score | Tổng điểm năng lực chuyên môn trong tự đánh giá. | Tùy chỉnh Xboss |
| Số năng lực đạt | Technical Skill Pass Count | Số lượng năng lực đạt. | Tùy chỉnh Xboss |
| Số năng lực cần cải thiện | Technical Skill Need Improve Count | Số lượng năng lực cần cải thiện. | Tùy chỉnh Xboss |
| Tổng điểm năng lực chuyên môn | Technical Skill Score | Tổng điểm năng lực chuyên môn. | Tùy chỉnh Xboss |
| Có đánh giá KPI | Has Kpi Assessment | Xác định xem có đánh giá KPI. | Tùy chỉnh Xboss |
| Có đánh giá năng lực | Has Capacity Assessment | Xác định xem có đánh giá năng lực. | Tùy chỉnh Xboss |
| Nhân viên tự nhận xét | Employee Feedback Text | Nhận xét của nhân viên về bản thân. | Tùy chỉnh Xboss |
| Nhận xét của quản lý(văn bản) | Manager Feedback Text | Nhận xét của quản lý về nhân viên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định _get_default_employee; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Trạng thái khác Chờ xác nhận hoặc luôn khóa trên một số màn hình |
| Người dùng nhân viên | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Nhân viên | Luôn bắt buộc trên màn hình | Khóa khi luôn khóa trên một số màn hình |
| Bộ phận | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Nhân viên; tự tính từ Nhân viên (có lưu) | - | Luôn sửa được |
| Hình ảnh 128 | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Hình ảnh | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Hình đại diện 128 | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Ảnh đại diện | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Đánh giá cuối cùng | Tự lấy | lấy từ Nhân viên; gán thêm khi lưu mới | - | Luôn sửa được |
| Ngày đánh giá cuối cùng | Tự lấy | lấy từ Nhân viên; gán thêm khi lưu mới | - | Luôn sửa được |
| Số đánh giá | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Số lượng mục tiêu chưa hoàn thành | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Mẫu phản hồi nhân viên | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Bộ phận, Công ty | - | Luôn sửa được |
| Mẫu phản hồi của quản lý | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Bộ phận, Công ty | - | Luôn sửa được |
| Ngày đánh giá | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Hoàn tất, Đã hủy] hoặc [(state, !=, new)] |
| Trạng thái | Người dùng nhập | mặc định Chờ xác nhận | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Quản lý | Người dùng nhập | điền khi đổi Nhân viên | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái là Hoàn tất hoặc (Trạng thái là Chờ thực hiện và uid không thuộc Người dùng cấp quản lý và không Là quản lý) hoặc [(state, !=, new)] |
| Người dùng cấp quản lý | Tự tính | tự tính từ Uid, Quản lý, Nhân viên | - | Luôn sửa được |
| Cuộc họp | Người dùng nhập | - | - | Luôn sửa được |
| Meeting Count | Tự tính | tự tính từ Lang, Cuộc họp | - | Luôn sửa được |
| Phỏng vấn cuối cùng | Tự tính | tự tính từ Uid | - | Khóa khi luôn khóa trên một số màn hình |
| Là quản lý | Tự tính | tự tính từ Uid, Quản lý, Nhân viên | - | Luôn sửa được |
| Tự động điền cho nhân viên | Tự tính | tự tính từ Uid, Quản lý, Nhân viên | - | Luôn sửa được |
| Đang chờ phản hồi từ nhân viên/quản lý | Tự tính | tự tính từ Phản hồi của nhân viên đã đăng, Phản hồi của quản lý đã đăng | - | Luôn sửa được |
| Phản hồi của nhân viên | Tự tính | tự tính từ Bộ phận (có lưu) | - | Khóa khi Trạng thái không thuộc [Chờ xác nhận, Chờ thực hiện] hoặc không Có thể thấy nhân viên đăng |
| Hiển thị đầy đủ phản hồi của nhân viên | Tự tính | tự tính từ Uid, Nhân viên, Phản hồi của nhân viên đã đăng | - | Luôn sửa được |
| Phản hồi của quản lý | Tự tính | tự tính từ Bộ phận (có lưu) | - | Khóa khi không Có thể thấy quản lý đăng hoặc Trạng thái không thuộc [Chờ xác nhận, Chờ thực hiện] |
| Hiển thị đầy đủ phản hồi của quản lý | Tự tính | tự tính từ Uid, Quản lý, Phản hồi của quản lý đã đăng | - | Luôn sửa được |
| Phản hồi của nhân viên đã đăng | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Phản hồi của quản lý đã đăng | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Có thể thấy nhân viên đăng | Tự tính | tự tính từ Uid, Nhân viên, Quản lý | - | Luôn sửa được |
| Có thể thấy quản lý đăng | Tự tính | tự tính từ Uid, Nhân viên, Quản lý | - | Luôn sửa được |
| Đánh giá tổng kết | Người dùng nhập | - | - | Khóa khi Trạng thái là Hoàn tất hoặc (Trạng thái là Chờ thực hiện và uid không thuộc Người dùng cấp quản lý và không Là quản lý) |
| Ghi chú cá nhân | Người dùng nhập | - | - | Khóa khi Trạng thái là Hoàn tất hoặc (uid không thuộc Người dùng cấp quản lý và không Là quản lý) |
| Kế hoạch đánh giá đã đăng | Người dùng nhập | - | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Năng lực | Người dùng nhập | - | - | Khóa khi Trạng thái khác Chờ thực hiện hoặc (uid không thuộc Người dùng cấp quản lý và không Là quản lý) hoặc luôn khóa trên một số màn hình |
| Đã yêu cầu phản hồi | Người dùng nhập | - | - | Luôn sửa được |
| Khảo sát | Người dùng nhập | - | - | Luôn sửa được |
| Số khảo sát đã hoàn thành | Tự tính | tự tính từ Khảo sát | - | Luôn sửa được |
| Tổng số khảo sát | Tự tính | tự tính từ Khảo sát | - | Luôn sửa được |
| Xếp loại tự đánh giá | Tự tính | tự tính từ Điểm thành tích chung tự đánh giá, Tổng điểm năng lực chuyên môn tự đánh giá (có lưu) | - | Luôn sửa được |
| Xếp loại đánh giá | Tự tính | tự tính từ Điểm đánh giá thành tích chung, Tổng điểm năng lực chuyên môn (có lưu) | - | Luôn sửa được |
| Kỳ chỉ số từ | Người dùng nhập | - | - | Luôn sửa được |
| Kỳ chỉ số đến | Người dùng nhập | - | - | Luôn sửa được |
| Điểm chỉ số | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm chỉ số tự đánh giá | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Có chỉ số | Hệ thống điền | - | - | Không sửa tay |
| Điểm đánh giá KPI | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm đánh giá năng lực | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm đánh giá thành tích chung | Tự tính | tự tính từ Điểm đánh giá KPI, Điểm đánh giá năng lực, Điểm KPI tự đánh giá, Điểm năng lực tự đánh giá (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm KPI tự đánh giá | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm năng lực tự đánh giá | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Điểm thành tích chung tự đánh giá | Tự tính | tự tính từ Điểm đánh giá KPI, Điểm đánh giá năng lực, Điểm KPI tự đánh giá, Điểm năng lực tự đánh giá (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Quản lý cấp N+1 | Tự tính | tự tính từ Quản lý (có lưu) | - | Khóa khi [(state, !=, new)] |
| Là quản lý gián tiếp | Tự tính | tự tính từ Quản lý | - | Luôn sửa được |
| Đánh giá KPI | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Năng lực trọng yếu | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Lộ trình | Người dùng nhập | mặc định Tiếp tục làm việc ở vị trí cũ | - | Khóa khi [(state, !=, new)] |
| Vị trí công việc được đề xuất | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Nội dung đề xuất | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Ngày thay đổi công việc | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Nội dung đề xuất | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Đề xuất của quản lý | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Giải pháp của quản lý | Người dùng nhập | - | - | Khóa khi [(state, !=, new)] |
| Thời hạn QL N | Người dùng nhập | - | Luôn bắt buộc | Khóa khi [(state, !=, new)] |
| Thời hạn QL N+1 | Người dùng nhập | - | Luôn bắt buộc | Khóa khi [(state, !=, new)] |
| Đang thực hiện | Tự tính | tự tính | - | Luôn sửa được |
| Năng lực chuyên môn | Người dùng nhập | - | - | Khóa khi Trạng thái khác Chờ thực hiện hoặc (uid không thuộc Người dùng cấp quản lý và không Là quản lý) |
| Số năng lực tự đánh giá đạt | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số năng lực tự đánh giá cần cải thiện | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng điểm năng lực chuyên môn tự đánh giá | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số năng lực đạt | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số năng lực cần cải thiện | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng điểm năng lực chuyên môn | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Có đánh giá KPI | Tự tính | tự tính từ Đánh giá KPI | - | Luôn sửa được |
| Có đánh giá năng lực | Tự tính | tự tính từ Năng lực | - | Luôn sửa được |
| Nhân viên tự nhận xét | Tự tính | tự tính từ Phản hồi của nhân viên | - | Luôn sửa được |
| Nhận xét của quản lý(văn bản) | Tự tính | tự tính từ Phản hồi của quản lý | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chờ xác nhận | Nhân viên đang chờ người quản lý xác nhận. |
| Chờ thực hiện | Nhân viên đang chờ thực hiện các bước tiếp theo. |
| Đã gửi đến N | Đã gửi đến cấp quản lý trực tiếp. |
| Chờ N+1 xác nhận | Nhân viên đang chờ cấp quản lý cấp trên của cấp quản lý trực tiếp. |
| Hoàn tất | Quá trình đánh giá kết thúc. |
| Đã hủy | - |

Giá trị của Lộ trình :

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tiếp tục làm việc ở vị trí cũ | - |
| Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban / Bộ phận khác | - |
| Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban / Bộ phận khác | - |
| Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban / Bộ phận khác | - |
| Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban / Bộ phận khác | - |
| Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban / Bộ phận khác | - |
| Chuyển đổi nghề nghiệp (Thay đổi ngành) | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Nhân viên: mặc định _get_default_employee; mặc định theo màn hình hoặc nút mở chứng từ
- Mẫu phản hồi nhân viên: mặc định tính lúc tạo mới [Code]; tự tính từ Bộ phận, Công ty
- Mẫu phản hồi của quản lý: mặc định tính lúc tạo mới [Code]; tự tính từ Bộ phận, Công ty
- Ngày đánh giá: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Chờ xác nhận
- Phản hồi của nhân viên đã đăng: mặc định True
- Phản hồi của quản lý đã đăng: mặc định True
- Lộ trình : mặc định Tiếp tục làm việc ở vị trí cũ
- Bộ phận: mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Nhân viên; tự tính từ Nhân viên (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhân viên: hệ thống điền Bộ phận, Quản lý

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đánh giá cuối cùng (gán thêm khi lưu mới), Ngày đánh giá cuối cùng (gán thêm khi lưu mới), Bộ phận, Phản hồi của nhân viên, Phản hồi của quản lý, Xếp loại tự đánh giá, Xếp loại đánh giá, Điểm chỉ số, Điểm chỉ số tự đánh giá, Điểm đánh giá KPI, Điểm đánh giá năng lực, Điểm đánh giá thành tích chung, Điểm KPI tự đánh giá, Điểm năng lực tự đánh giá, Điểm thành tích chung tự đánh giá, Quản lý cấp N+1, Số năng lực tự đánh giá đạt, Số năng lực tự đánh giá cần cải thiện, Tổng điểm năng lực chuyên môn tự đánh giá, Số năng lực đạt, Số năng lực cần cải thiện, Tổng điểm năng lực chuyên môn

Khi bấm nút:
- Confirm: ghi Trạng thái
- Mark as Done: ghi Trạng thái
- Cancel: ghi Trạng thái
- Reopen: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Mark as Done | ẩn khi Trạng thái khác Chờ thực hiện hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý | - | Tùy chỉnh Xboss | có |
| Send by email | ẩn khi Trạng thái khác Chờ xác nhận | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái khác Chờ thực hiện hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý | - | Tùy chỉnh Xboss | có |
| Reopen | ẩn khi Trạng thái khác Hoàn tất và Trạng thái khác Đã hủy hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý | - | Tùy chỉnh Xboss | có |
| action_open_goals | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_open_employee_appraisals | ẩn khi Số đánh giá < 2 hoặc không Nhân viên | hr user | Tùy chỉnh Xboss | chưa lập |
| action_calendar_event | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Ask Feedback | ẩn khi Trạng thái khác Chờ thực hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_open_survey_inputs | ẩn khi không Đã yêu cầu phản hồi hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý | - | Tùy chỉnh Xboss | có |
| Start performance appraisal | ẩn khi Đang thực hiện là sai | - | Tùy chỉnh Xboss | có |
| Return | ẩn khi Trạng thái không thuộc (Chờ N+1 xác nhận, Đã gửi đến N) hoặc (Trạng thái là Chờ N+1 xác nhận và không Là quản lý gián tiếp) hoặc (Trạng thái là Đã gửi đến N và không Là quản lý) | - | Tùy chỉnh Xboss | có |

#### Mark as Done
- Kích hoạt: nút Mark as Done trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Chờ thực hiện hoặc người dùng không thuộc nhóm Người dùng cấp quản lý và không Là quản lý
- Các bước xử lý:
  1. Cập nhật Trạng thái thành Hoàn tất
  2. Ghi nhận phản hồi hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống chuyển Trạng thái sang Chờ thực hiện
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành Chờ thực hiện; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Chờ thực hiện hoặc người dùng không thuộc nhóm Người dùng cấp quản lý và không Là quản lý.
- Các bước xử lý:
  1. Hệ thống chuyển Trạng thái sang Đã hủy
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reopen
- Kích hoạt: nút Reopen trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Hoàn tất và Trạng thái khác Đã hủy hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý
- Các bước xử lý:
  1. Hệ thống chuyển Trạng thái về Chờ xác nhận
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Chờ xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Start performance appraisal
- Kích hoạt: nút Start performance appraisal trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đang thực hiện là sai
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của khảo sát nhập liệu từ người dùng có cùng ID đánh giá, ID đối tác của người dùng hiện tại và trạng thái khác với Hoàn tất.
  2. Nếu khảo sát tồn tại, hệ thống mở khảo sát trong cửa sổ mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Send by email
- Kích hoạt: nút Send by email trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Chờ xác nhận.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới hiển thị mẫu yêu cầu đánh giá với thông tin từ Đánh giá nhân viên hiện tại.
- Dữ liệu tự lấy: ID đánh giá lấy từ Đánh giá nhân viên hiện tại.
- Kết quả: Hệ thống hiển thị cửa sổ mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Return
- Kích hoạt: nút Return trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Chờ N+1 xác nhận, Đã gửi đến N) hoặc (Trạng thái là Chờ N+1 xác nhận và không Là quản lý gián tiếp) hoặc (Trạng thái là Đã gửi đến N và không Là quản lý)
- Các bước xử lý:
  1. Nếu trạng thái là Chờ N+1 xác nhận, hệ thống chuyển về trạng thái Chờ thực hiện
  2. Nếu trạng thái là Đã gửi đến N, hệ thống chuyển về trạng thái Chờ thực hiện
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Nhập liệu khảo sát mở trên Đánh giá nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không phải Chờ xác nhận hoặc uid không thuộc Người dùng cấp quản lý và không Là quản lý.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách các phản hồi khảo sát liên quan đến Đánh giá nhân viên hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Ask Feedback, action_calendar_event, action_open_employee_appraisals, action_open_goals.

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code]

### Yêu cầu đánh giá
Mở từ nút Send by email.
Người dùng cần chọn bản ghi trước khi mở wizard.
Các trường nhập và mặc định:
*   Đánh giá: Luôn bắt buộc, tự điền lúc tạo mới.
*   Nội dung người dùng: Không bắt buộc.
*   Tác giả: Luôn bắt buộc, mặc định tính lúc tạo mới [Code].
*   Nhân viên đánh giá: Không bắt buộc, tự điền lúc tạo mới.
*   Người nhận: Luôn bắt buộc, tự điền lúc tạo mới.

Kết quả: Hệ thống gửi email liên quan đến bản ghi đánh giá với nội dung và tiêu đề được định dạng từ mẫu. Sau khi gửi, hệ thống mở lại giao diện bản ghi đánh giá.
Hủy: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

### Yêu cầu phản hồi để đánh giá
Mở từ nút Ask Feedback.
Người dùng cần chọn bản ghi trước khi mở wizard.
Các trường nhập và mặc định:
*   Đánh giá: Không bắt buộc, mặc định tính lúc tạo mới [Code].
*   Nhân viên đánh giá: Không bắt buộc, lấy từ Đánh giá.
*   Mẫu mail: Không bắt buộc, mặc định tính lúc tạo mới [Code].
*   Tệp đính kèm: Không bắt buộc, điền khi đổi Mẫu mail.
*   Tác giả: Luôn bắt buộc, mặc định tính lúc tạo mới [Code].
*   Mẫu khảo sát: Luôn bắt buộc, tự điền lúc tạo mới.
*   Người nhận: Luôn bắt buộc, điền khi đổi Đánh giá; điền khi đổi Người nhận.
*   Hạn trả lời: Luôn bắt buộc, tự tính (có lưu).

Kết quả:
*   Nút Send: Hệ thống gửi email yêu cầu phản hồi, thiết lập thời hạn và lập lịch hoạt động cho nhân viên có quyền truy cập. Hệ thống cập nhật danh sách phản hồi và mẫu khảo sát cho bản ghi đánh giá.
*   Nút Save as new template: Hệ thống tạo một mẫu email mới với tên "Appraisal: Ask Feedback new template" dựa trên nội dung hiện tại của wizard. Các tệp đính kèm hiện tại sẽ được gán vào mẫu mới này. Hệ thống cập nhật trường mẫu của bản ghi hiện tại và mở giao diện mẫu mới.

Hủy: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete appraisal which is not in draft or canceled state" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Nhân viên | Khác Chờ xác nhận | Khóa |
| Công ty | Luôn khóa trên một số màn hình | Khóa |
| Ngày đánh giá | Hoàn tất, Đã hủy | Khóa |
| Trạng thái | Luôn khóa trên một số màn hình | Khóa |
| Quản lý | Hoàn tất | Khóa |
| Quản lý | Chờ thực hiện (nếu không phải Người dùng cấp quản lý và không Là quản lý) | Khóa |
| Phản hồi của nhân viên | Không thuộc Chờ xác nhận, Chờ thực hiện | Khóa |
| Phản hồi của nhân viên | Không Có thể thấy nhân viên đăng | Khóa |
| Phản hồi của quản lý | Không Có thể thấy quản lý đăng | Khóa |
| Phản hồi của quản lý | Không thuộc Chờ xác nhận, Chờ thực hiện | Khóa |
| Đánh giá tổng kết | Hoàn tất | Khóa |
| Đánh giá tổng kết | Chờ thực hiện (nếu không phải Người dùng cấp quản lý và không Là quản lý) | Khóa |
| Ghi chú cá nhân | Hoàn tất | Khóa |
| Ghi chú cá nhân | Không phải Người dùng cấp quản lý và không Là quản lý | Khóa |
| Năng lực | Khác Chờ thực hiện | Khóa |
| Năng lực | Không phải Người dùng cấp quản lý và không Là quản lý | Khóa |
| Năng lực | Luôn khóa trên một số màn hình | Khóa |
| Điểm chỉ số | Luôn khóa trên một số màn hình | Khóa |
| Điểm chỉ số tự đánh giá | Luôn khóa trên một số màn hình | Khóa |
| Có chỉ số | Không sửa tay | Không sửa tay |
| Điểm đánh giá KPI | Luôn khóa trên một số màn hình | Khóa |
| Điểm đánh giá năng lực | Luôn khóa trên một số màn hình | Khóa |
| Điểm đánh giá thành tích chung | Luôn khóa trên một số màn hình | Khóa |
| Điểm KPI tự đánh giá | Luôn khóa trên một số màn hình | Khóa |
| Điểm năng lực tự đánh giá | Luôn khóa trên một số màn hình | Khóa |
| Điểm thành tích chung tự đánh giá | Luôn khóa trên một số màn hình | Khóa |
| Quản lý cấp N+1 | Khác Chờ xác nhận | Khóa |
| Đánh giá KPI | Luôn khóa trên một số màn hình | Khóa |
| Năng lực trọng yếu | Khác Chờ xác nhận | Khóa |
| Lộ trình | Khác Chờ xác nhận | Khóa |
| Vị trí công việc được đề xuất | Khác Chờ xác nhận | Khóa |
| Nội dung đề xuất | Khác Chờ xác nhận | Khóa |
| Ngày thay đổi công việc | Khác Chờ xác nhận | Khóa |
| Đề xuất của quản lý | Khác Chờ xác nhận | Khóa |
| Giải pháp của quản lý | Khác Chờ xác nhận | Khóa |
| Thời hạn QL N | Khác Chờ xác nhận | Khóa |
| Thời hạn QL N+1 | Khác Chờ xác nhận | Khóa |
| Năng lực chuyên môn | Khác Chờ thực hiện | Khóa |
| Năng lực chuyên môn | Không phải Người dùng cấp quản lý và không Là quản lý | Khóa |
| Số năng lực tự đánh giá đạt | Luôn khóa trên một số màn hình | Khóa |
| Số năng lực tự đánh giá cần cải thiện | Luôn khóa trên một số màn hình | Khóa |
| Tổng điểm năng lực chuyên môn tự đánh giá | Luôn khóa trên một số màn hình | Khóa |
| Số năng lực đạt | Luôn khóa trên một số màn hình | Khóa |
| Số năng lực cần cải thiện | Luôn khóa trên một số màn hình | Khóa |
| Tổng điểm năng lực chuyên môn | Luôn khóa trên một số màn hình | Khóa |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm mới chứng từ ở trạng thái Chờ xác nhận.
- Hệ thống cho phép xóa chứng từ ở trạng thái Chờ xác nhận.

Xóa chứng từ:
- Chứng từ chỉ có thể xóa khi ở trạng thái Chờ xác nhận.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động theo lịch trình (Cron).

Hệ thống thực hiện các hành động tự động và gửi thông báo qua email cho các loại chứng từ Đánh giá nhân viên sau:

Xác nhận đánh giá
*   Tiêu đề: [Tên nhân viên]: Appraisal Confirmed
*   Nội dung: Hệ thống gửi thông báo khi việc đánh giá được xác nhận.

Yêu cầu đánh giá từ quản lý
*   Tiêu đề: Appraisal Requested
*   Nội dung: Hệ thống gửi thông báo khi quản lý yêu cầu đánh giá.

Yêu cầu đánh giá từ nhân viên
*   Tiêu đề: [Tên chứng từ] requests an Appraisal
*   Nội dung: Hệ thống gửi thông báo khi nhân viên yêu cầu đánh giá.

Hệ thống ghi vết các thay đổi sau trên chứng từ:
*   Trạng thái
*   Phản hồi của nhân viên đã đăng
*   Phản hồi của quản lý đã đăng

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Đánh giá nhân viên, hệ thống thực hiện các hành động liên kết sau:

Năng lực nhân viên
Hệ thống thực hiện sao chép dữ liệu khi xác nhận.

Yêu cầu phản hồi để đánh giá
Hệ thống gửi yêu cầu phản hồi để đánh giá khi thực hiện hành động liên quan đến đánh giá.

Kết quả KPI
Hệ thống lấy dữ liệu cho Kết quả KPI.

Chứng từ khác
Hệ thống tạo hoặc ghi các chứng từ khác trong các trường hợp sau:
* Khi thực hiện gửi đánh giá.
* Khi cập nhật thông tin đánh giá.
* Khi thực hiện thiết lập lại phản hồi đánh giá.

Chứng từ khác
Hệ thống tạo hoặc ghi các chứng từ khác khi thực hiện hành động liên quan đến đánh giá.

> **Lưu ý:** Các hành động cụ thể và trạng thái chứng từ phát sinh chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

#### PA Progress Report
* Vị trí mở: chưa xác định [?]
* Người xem: chưa xác định [?]
* Tham số lọc: chưa xác định [?]
* Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
* Định dạng: chưa xác định [?]
* Khổ giấy: chưa xác định [?]
* In nhiều bản ghi: chưa xác định [?]
* Ngôn ngữ in: chưa xác định [?]
* Lưu bản in thành tệp đính kèm: chưa xác định [?]

#### PA Result Summary
* Vị trí mở: chưa xác định [?]
* Người xem: chưa xác định [?]
* Tham số lọc: chưa xác định [?]
* Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
* Định dạng: chưa xác định [?]
* Khổ giấy: chưa xác định [?]
* In nhiều bản ghi: chưa xác định [?]
* Ngôn ngữ in: chưa xác định [?]
* Lưu bản in thành tệp đính kèm: chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr appraisal user | có | có | có | có |
| user | có | có | có | - |

Hệ thống phân quyền dựa trên quyền truy cập của nhóm và quy tắc lọc bản ghi. Người dùng thuộc nhóm `base.group_user` có quyền đọc, ghi và tạo bản ghi nhưng không có quyền xóa. Người dùng thuộc nhóm quyền sử dụng đánh giá nhân sự có quyền đầy đủ bao gồm đọc, ghi, tạo và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người và nhóm:
- Quy tắc `Employee Appraisal` và `Employee Appraisal historically implicit` cho phép người dùng xem bản ghi nếu họ là chủ sở hữu hoặc là quản lý của nhân viên đó.
- Quy tắc `Employee Appraisal: read todo` cho phép xem bản ghi nếu người dùng là chủ sở hữu hoặc quản lý của nhân viên trong danh sách việc cần làm.
- Quy tắc `Employee Appraisal: Indirect_manager` cho phép xem và ghi bản ghi nếu người dùng là quản lý gián tiếp.
- Quy tắc `Appraisal multi-company` cho phép xem bản ghi không thuộc công ty nào hoặc thuộc công ty đang chọn.
- Quy tắc `All Appraisal` cho phép người dùng nhóm quyền sử dụng đánh giá nhân sự xem tất cả bản ghi.

Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo luồng nghiệp vụ.

Vai trò của người dùng trong các chức năng cụ thể chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Năng lực | Danh sách dòng con của chứng từ | Năng lực nhân viên |
| Đánh giá KPI | Danh sách dòng con của chứng từ | Kết quả KPI |
| Năng lực chuyên môn | Danh sách dòng con của chứng từ | Năng lực nhân viên |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_appraisal.md](../../_tech/nhan_su_luong/hr_appraisal.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
