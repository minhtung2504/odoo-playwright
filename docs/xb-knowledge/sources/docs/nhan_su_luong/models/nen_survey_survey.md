---
title: Khảo sát
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: survey.survey
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Khảo sát

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống cho phép tạo và thiết lập khảo sát, khởi tạo phiên làm việc, thực hiện khảo sát và thu thập phản hồi.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo và thiết lập khảo sát, khởi tạo phiên làm việc, thực hiện khảo sát và thu thập phản hồi, xem kết quả và in báo cáo.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Share, nút Hoàn tất nhập liệu khảo sát, nút Khảo sát người dùng, nút Print Feedback, nút Create Live Session.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Khảo sát

## Hỏi đáp nhanh

#### Khảo sát: Tại sao không thể nhấn nút Nhập liệu khảo sát?
Cách hỏi khác: Lỗi không bấm được nút nhập liệu; Điều kiện nhập liệu
Hệ thống chỉ cho phép nhấn nút khi **Access Mode** là **Bất kỳ ai có liên kết**. Nếu không thỏa mãn điều kiện này, nút sẽ không hoạt động.
Xem mục Thực hiện khảo sát.

#### Khảo sát: Làm thế nào để xem kết quả khảo sát?
Cách hỏi khác: Xem kết quả ở đâu; Cách xem kết quả
Nhấn nút **See results** khi **Số lần thực hiện** ≤ 0. Ví dụ: nếu số lần thực hiện là 0, hệ thống sẽ cho phép xem kết quả.
Xem mục Xem và in kết quả.

#### Khảo sát: Làm thế nào để đóng phiên làm việc?
Cách hỏi khác: Cách đóng Live Session; Nút đóng phiên
Nhấn nút **Close Live Session** khi **Trạng thái phiên** không thuộc [Sẵn sàng, Đang thực hiện]. Ngoài ra, có thể dùng nút **End Live Session** khi **Trạng thái phiên** không thuộc [Sẵn sàng, Đang thực hiện] hoặc không **Đang hoạt động**.
Xem mục Quản lý phiên làm việc.

#### Khảo sát: Làm thế nào để in phản hồi khảo sát?
Cách hỏi khác: Cách in Feedback; In báo cáo phản hồi
Nhấn nút **Print Feedback** khi trạng thái **Phản hồi khảo sát** không phải là **Phản hồi khảo sát** (không Phản hồi khảo sát). Hệ thống sẽ mở báo cáo Phản hồi khảo sát.
Xem mục Print Feedback.

#### Khảo sát: Tại sao không thể thêm câu hỏi vào khảo sát Jobtest?
Cách hỏi khác: Lỗi thêm câu hỏi Jobtest; Quy định khảo sát Jobtest
Khảo sát Jobtest chỉ có thể có một trang và không cho phép thêm câu hỏi vào khảo sát Jobtest.
Xem mục Thêm và xóa dữ liệu.

#### Khảo sát: Làm thế nào để chia sẻ khảo sát?
Cách hỏi khác: Cách Share khảo sát; Chia sẻ khảo sát
Nhấn nút **Share** khi trạng thái không **Đang hoạt động**.
Xem mục Các thao tác khác.

#### Khảo sát: Làm thế nào để bắt đầu một phiên làm việc?
Cách hỏi khác: Cách khởi tạo phiên làm việc; Bắt đầu phiên khảo sát
Xem mục Khởi tạo phiên làm việc.
Bạn chọn khảo sát cần thực hiện và nhấn nút Create Live Session khi thỏa mãn điều kiện về Trạng thái phiên hoặc trạng thái Đang hoạt động hoặc là Chứng chỉ hoặc Loại khảo sát thuộc (Khảo sát, Kiểm tra). Sau đó nhấn nút Start Live Session khi thỏa mãn điều đề kiện về Trạng thái phiên hoặc là Chứng chỉ hoặc không Đang hoạt động. Cuối cùng nhấn nút Bắt đầu phiên để bắt đầu.

#### Khảo sát: Làm thế nào để nhập dữ liệu khảo sát?
Cách hỏi khác: Cách nhập liệu khảo sát; Gửi phản hồi khảo sát
Xem mục Thực hiện khảo sát.
Nhấn nút Nhập liệu khảo sát khi Access Mode là Bất kỳ ai có liên kết. Nhấn nút Nhập liệu khảo sát (Chứng chỉ) khi không phải là Chứng chỉ. Nhấn nút Hoàn tất nhập liệu để hoàn tất và nhấn nút Gửi khảo sát để gửi dữ liệu đi.

#### Khảo sát: Làm thế nào để quản lý trạng thái phiên?
Cách hỏi khác: Đóng hoặc mở phiên làm việc; Quản lý Session
Xem mục Quản lý phiên làm việc.
Nhấn nút Open Session Manager khi không có Trạng thái phiên. Nhấn nút Close Live Session khi Trạng thái phiên không thuộc [Sẵn sàng, Đang thực hiện]. Nhấn nút End Live Session khi Trạng thái phiên không thuộc [Sẵn sàng, Đang thực hiện] hoặc không Đang hoạt động. Nhấn nút Reopen khi trạng thái Đang hoạt động.

#### Khảo sát: Làm thế nào để xem và in kết quả khảo sát?
Cách hỏi khác: Xem kết quả khảo sát; In báo cáo khảo sát
Xem mục Xem và in kết quả.
Nhấn nút See results khi số lần thực hiện ≤ 0. Nhấn nút Preview để xem trước nội dung. Nhấn nút Print khi không Đang hoạt động. Nhấn nút Print Feedback khi chưa có Phản hồi khảo sát. Nhấn nút Print theo điều kiện hiển thị trên màn hình.

#### Khảo sát: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Phân quyền khảo sát; Ai được phép làm?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Khảo sát: Các trường nào tự động lấy dữ liệu và có thể sửa được không?
Cách hỏi khác: Trường tự điền; Dữ liệu mặc định
Xem mục Wizard.
Trường Tệp đính kèm mặc định tự tính từ Template id (có lưu). Tác giả mặc định lấy từ _get_default_author [Code]. Người nhận bắt buộc trên màn hình, mặc định điền khi đổi Nhập người nhận qua danh sách email hoặc điền khi đổi Loại người nhận. Existing Partner mặc định tự tính từ Người nhận, Khảo sát. Existing emails mặc định tự tính từ Additional emails, Khảo sát. Handle existing bắt buộc, mặc định mặc định Resend invite. Resend Comment mặc định tự tính từ Existing Partner, Existing emails. Survey URL mặc định tự tính. Access Mode, Yêu cầu đăng nhập, Users can signup mặc định lấy từ Khảo sát. Gửi email mặc định tự tính từ Access Mode. Loại người nhận bắt buộc, mặc định mặc định Gửi đến người nhận cụ thể. Danh sách Mail bắt buộc khi Loại người nhận là Gửi đến danh sách cụ thể, mặc định điền khi đổi Loại người nhận. Đánh giá ứng viên mặc định không có.

## Cấu hình trước khi dùng

Mở menu tại đường dẫn Surveys ‣ Surveys.

Các danh mục cần khai báo trước:
- Loại khảo sát
- Tiêu đề Khảo sát
- Phân trang
- Lựa chọn câu hỏi
- Access Mode
- Tính điểm

Các trường chọn danh mục:
- Người phụ trách
- Mẫu email chứng nhận
- Certification Badge
- Certification Badge 
- Danh mục
- Gói Jobtest
- Giao diện
- Request for Information
- Kết luận không đạt
- Kết luận đạt

Cách cấp số chứng từ: không có.

## Quy trình

Sẵn sàng / Đang thực hiện

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Create Live Session | - | Session State hoặc không Đang hoạt động hoặc Is a Certification hoặc Loại khảo sát thuộc (Khảo sát, Kiểm tra) |
| - | - | Open Session Manager | - | không Session State |
| - | - | Close Live Session | - | Session State không thuộc [Sẵn sàng, Đang thực hiện] |
| - | - | Test | - | không Đang hoạt động hoặc không Câu hỏi |
| - | - | Reopen | - | Đang hoạt động |
| - | - | Print | - | không Đang hoạt động |
| - | - | Close | - | không Đang hoạt động |
| - | - | Nhập dữ liệu khảo sát | - | Access Mode là Bất kỳ ai có liên kết |
| - | - | Nhập dữ liệu khảo sát chứng chỉ | - | không Is a Certification |
| - | - | Hoàn tất nhập dữ liệu khảo sát | - | luôn |
| - | - | sao chép | - | luôn |
| - | - | Preview | - | luôn |
| - | - | chứng chỉ | - | không Is a Certification |
| - | - | Start Live Session | - | Session State hoặc Is a Certification hoặc không Đang hoạt động |
| - | - | End Live Session | - | Session State không thuộc [Sẵn sàng, Đang thực hiện] hoặc không Đang hoạt động |
| - | - | Gửi khảo sát | - | luôn |
| - | - | Bắt đầu phiên | - | luôn |
| - | - | Lưu trữ | - | luôn |
| - | - | Print Feedback | - | không Phản hồi khảo sát |
| - | - | Print | - | theo điều kiện trên màn hình |
| - | - | Share | - | không Đang hoạt động |
| - | - | See results | - | Attempts ≤ 0 |

Các bước chính của chức năng:
1. Tạo và thiết lập khảo sát.
2. Khởi tạo phiên làm việc (Live Session).
3. Thực hiện khảo sát và thu thập phản hồi.
4. Xem kết quả và in báo cáo.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Surveys > 360 Feedback > Surveys.
2. Chọn nút tạo mới để khởi tạo khảo sát.
3. Nhập các thông tin bắt buộc:
   - Loại khảo sát
   - Tiêu đề Khảo sát
   - Phân trang
   - Lựa chọn câu hỏi
   - Access Mode
   - Tính điểm
4. Nhấn lưu để hoàn tất.
Kết quả: Hệ thống tạo mới bản ghi khảo sát với các thông tin cơ bản.

### Khởi tạo phiên làm việc
1. Chọn khảo sát cần thực hiện.
2. Nhấn nút Create Live Session khi thỏa mãn điều kiện về Trạng thái phiên hoặc trạng thái Đang hoạt động hoặc là Chứng chỉ hoặc Loại khảo sát thuộc (Khảo sát, Kiểm tra).
3. Nhấn nút Start Live Session khi thỏa mãn điều kiện về Trạng thái phiên hoặc là Chứng chỉ hoặc không Đang hoạt động.
4. Nhấn nút Bắt đầu phiên để bắt đầu phiên.
Kết quả: Hệ thống thiết lập phiên làm việc cho khảo sát.

### Thực hiện khảo sát
1. Nhấn nút Nhập liệu khảo sát khi Access Mode là Bất kỳ ai có liên kết.
2. Nhấn nút Nhập liệu khảo sát (Chứng chỉ) khi không phải là Chứng chỉ.
3. Nhấn nút Hoàn tất nhập liệu để hoàn tất nhập liệu.
4. Nhấn nút Gửi khảo sát để gửi khảo sát.
Kết quả: Dữ liệu khảo sát được gửi đi và ghi nhận vào hệ thống.

### Quản lý phiên làm việc
1. Nhấn nút Open Session Manager khi không có Trạng thái phiên.
2. Nhấn nút Close Live Session khi Trạng thái phiên không thuộc [Sẵn sàng, Đang thực hiện].
3. Nhấn nút End Live Session khi Trạng thái phiên không thuộc [Sẵn sàng, Đang thực hiện] hoặc không Đang hoạt động.
4. Nhấn nút Reopen khi trạng thái Đang hoạt động.
Kết quả: Hệ thống cập nhật trạng thái và đóng/mở phiên làm việc theo yêu cầu.

### Xem và in kết quả
1. Nhấn nút See results khi số lần thực hiện ≤ 0.
2. Nhấn nút Preview để xem trước nội dung.
3. Nhấn nút Print khi không Đang hoạt động.
4. Nhấn nút Print Feedback khi chưa có Phản hồi khảo sát.
5. Nhấn nút Print theo điều kiện hiển thị trên màn hình.
Kết quả: Hệ thống hiển thị hoặc xuất bản in nội dung khảo sát.

### Các thao tác khác
1. Nhấn nút Share khi không Đang hoạt động.
2. Nhấn nút Test khi không Đang hoạt động hoặc không có Câu hỏi.
3. Nhấn nút Close khi không Đang hoạt động.
4. Nhấn nút copy để sao chép dữ liệu.
5. Nhấn nút Lưu trữ để lưu trữ.
6. Nhấn nút certification khi không phải là Chứng chỉ.
Kết quả: Thực hiện các tác vụ bổ trợ cho khảo sát.

> **Lưu ý:** Các nút có nhãn Nhập liệu khảo sát, Nhập liệu khảo sát (Chứng chỉ), Hoàn tất nhập liệu, Gửi khảo sát, Bắt đầu phiên, Lưu trữ chưa xác định [?].

## Kịch bản minh họa

Kịch bản này mô tả quy trình tạo và gửi một khảo sát cơ bản để thu thập ý kiến người dùng.

1. Tạo và thiết lập khảo sát: Người dùng tạo mới một bản ghi Khảo sát, thiết lập các câu hỏi và nội dung cần khảo sát.
2. Khởi tạo phiên làm việc: Người dùng nhấn nút Create Live Session để chuẩn bị cho việc khảo sát trực tiếp. Hệ thống chuyển trạng thái sang Đang hoạt động.
3. Gửi khảo sát: Người dùng nhấn nút Share để gửi lời mời tham gia.
   - Hệ thống kiểm tra tính hợp lệ của khảo sát (phải có ít nhất một câu hỏi, đang hoạt động, và đáp ứng các điều kiện về điểm số hoặc bố cục nếu có).
   - Hệ thống tự động lấy ID khảo sát, ID mẫu, Ngày hết hạn và Danh sách phòng ban từ bản ghi hiện tại để chuẩn bị gửi email.
   - Hệ thống mở cửa sổ soạn thảo email với nội dung mẫu.
   - Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.
4. Kết thúc: Sau khi người dùng hoàn tất, hệ thống cập nhật trạng thái đã hoàn thành.

Số liệu minh họa:
- ID khảo sát: KH001
- Ngày hết hạn: 31/12/2024
- Trạng thái: Đang hoạt động

### Khảo sát kiểm tra công việc (jobtest)

Kịch bản này mô tả quy trình khảo sát dành cho loại kiểm tra công việc với danh sách đối tác tự động.

1. Tạo và thiết lập khảo sát: Người dùng tạo khảo sát với loại là kiểm tra công việc (jobtest).
2. Khởi tạo phiên làm việc: Người dùng nhấn nút Create Live Session để kích hoạt trạng thái Đang hoạt động.
3. Gửi khảo sát: Người dùng nhấn nút Share.
   - Vì là loại khảo sát kiểm tra công việc và chưa có danh sách đối tác mặc định, hệ thống tự động kiểm tra danh sách phòng ban.
   - Hệ thống lấy danh sách liên hệ công việc của quản lý phòng ban để làm danh sách đối tác mặc định.
   - Hệ thống kiểm tra tính hợp lệ (phải có ít nhất một câu hỏi và đang hoạt động).
   - Hệ thống mở cửa sổ soạn thảo email với nội dung mẫu và cập nhật các thông tin mặc định như ID khảo sát, ID mẫu, Ngày hết hạn.
   - Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.
4. Xem kết quả: Người dùng có thể xem kết quả khi số lần thực hiện (Attempts) bằng 0.

Số liệu minh họa:
- Loại khảo sát: Kiểm tra công việc
- Trạng thái: Đang hoạt động
- Danh sách đối tác: Lấy từ danh sách liên hệ công việc của quản lý phòng ban.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (61 trường); 11 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Loại khảo sát | Survey Type | Chọn loại hình khảo sát. | Chuẩn bị ghi đè |
| Tiêu đề Khảo sát | Survey Title | Đặt tiêu đề cho khảo sát. | Chuẩn bị ghi đè |
| Mã màu | Color Index | Chọn mã màu cho khảo sát. | Chuẩn Odoo |
| Mô tả | Description | Hiển thị hướng dẫn và mục đích khảo sát cho người tham gia. | Chuẩn Odoo |
| Thông điệp kết thúc | End Message | Hiển thị thông điệp khi hoàn thành khảo sát. | Chuẩn Odoo |
| Hình nền | Background Image | Thiết lập hình nền cho khảo sát. | Chuẩn Odoo |
| Đang hoạt động | Active | Kích hoạt hoặc vô hiệu hóa khảo sát. | Chuẩn Odoo |
| Người phụ trách | Responsible | Chỉ định người phụ trách khảo sát. | Chuẩn Odoo |
| Sections and Questions | Sections and Questions | Quản lý các phần và câu hỏi trong khảo sát. | Chuẩn Odoo |
| Câu hỏi | Questions | Danh sách các câu hỏi thuộc khảo sát. | Chuẩn Odoo |
| # Câu hỏi | # Questions | Số lượng câu hỏi trong khảo sát. | Chuẩn Odoo |
| Phân trang | Pagination | Cấu hình cách phân trang câu hỏi. | Chuẩn Odoo |
| Lựa chọn câu hỏi | Question Selection | Cấu hình lựa chọn câu hỏi. | Chuẩn Odoo |
| Hiển thị tiến độ dưới dạng | Display Progress as | Chọn cách hiển thị tiến độ làm bài. | Chuẩn Odoo |
| Phản hồi của người dùng | User responses | Lưu trữ phản hồi của người dùng. | Chuẩn bị ghi đè |
| Access Mode | Access Mode | Thiết lập chế độ truy cập khảo sát. | Chuẩn Odoo |
| Yêu cầu đăng nhập | Require Login | Yêu cầu đăng nhập để tham gia khảo sát. | Chuẩn Odoo |
| Người dùng có thể quay lại | Users can go back | Cho phép người dùng quay lại trang trước. | Chuẩn Odoo |
| Đã đăng ký | Registered | Số lượng người đã đăng ký làm bài. | Chuẩn Odoo |
| Attempts | Attempts | Tổng số lượt làm bài. | Chuẩn Odoo |
| Điểm trung bình (%) | Avg Score (%) | Điểm trung bình của người tham gia. | Chuẩn Odoo |
| Thời lượng trung bình | Average Duration | Thời lượng làm bài trung bình. | Chuẩn Odoo |
| Thành công | Success | Số lượt làm bài thành công. | Chuẩn Odoo |
| Tỷ lệ đạt (%) | Success Ratio (%) | Tỷ lệ đạt yêu cầu. | Chuẩn Odoo |
| Tính điểm | Scoring | Chọn phương thức tính điểm. | Chuẩn Odoo |
| Điểm yêu cầu (%) | Required Score (%) | Thiết lập điểm đạt yêu cầu. | Chuẩn Odoo |
| Limited number of attempts | Limited number of attempts | Giới hạn số lần làm bài của người dùng. | Chuẩn Odoo |
| Number of attempts | Number of attempts | Số lần làm bài tối đa cho phép. | Chuẩn Odoo |
| The survey is limited in time | The survey is limited in time | Giới hạn thời gian làm bài. | Chuẩn Odoo |
| Time limit (minutes) | Time limit (minutes) | Thời gian làm bài tối đa (phút). | Chuẩn Odoo |
| Is a Certification | Is a Certification | Thiết lập khảo sát dưới dạng chứng chỉ. | Chuẩn Odoo |
| Mẫu email chứng nhận | Certified Email Template | Chọn mẫu email gửi chứng chỉ. | Chuẩn Odoo |
| Certification template | Certification template | Chọn mẫu báo cáo chứng chỉ. | Chuẩn Odoo |
| Give Badge | Give Badge | Tự động trao huy hiệu khi đạt chứng chỉ. | Chuẩn Odoo |
| Certification Badge | Certification Badge | Chọn huy hiệu cho chứng chỉ. | Chuẩn Odoo |
| Certification Badge | Certification Badge | - | Chuẩn Odoo |
| Session State | Session State | Quản lý trạng thái phiên làm bài. | Chuẩn Odoo |
| Session Code | Session Code | Mã truy cập phiên làm bài. | Chuẩn Odoo |
| Session Link | Session Link | Liên kết truy cập phiên làm bài. | Chuẩn Odoo |
| Reward quick answers | Reward quick answers | Cộng điểm cho người trả lời nhanh. | Chuẩn Odoo |
| Contains conditional questions | Contains conditional questions | - | Chuẩn Odoo |
| Danh mục | Category | Chọn danh mục cho khảo sát. | Tùy chỉnh Xboss |
| Phương pháp chấm điểm | Scoring Method | Chọn phương pháp tính điểm cho khảo sát. | Tùy chỉnh Xboss |
| Gói Jobtest | Jobtest Package | - | Tùy chỉnh Xboss |
| Is Pa | Is Pa | - | Tùy chỉnh Xboss |
| Evaluations | Evaluations | Chọn các tiêu chí đánh giá. | Tùy chỉnh Xboss |
| Phản hồi khảo sát | Is Survey Feedback | - | Tùy chỉnh Xboss |
| Mã phản hồi | Feedback Code | Nhập mã phản hồi. | Tùy chỉnh Xboss |
| Hạn chót | Deadline | Chọn thời hạn hoàn thành. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date Start | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date End | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Báo cáo giá trị QR Code | QR Code Value Report | - | Tùy chỉnh Xboss |
| Giao diện | Survmate Theme | Chọn giao diện hiển thị. | Tùy chỉnh Xboss |
| Cố định vị trí của bộ đếm thời gian? | Is Fixed Timer Position? | - | Tùy chỉnh Xboss |
| Kích thước bảng khảo sát | Survey Size | Chọn kích thước bảng khảo sát. | Tùy chỉnh Xboss |
| Khảo sát SOP | Is Survey Sop | - | Tùy chỉnh Xboss |
| Phòng ban | Department Ids | Chọn các phòng ban liên quan. | Tùy chỉnh Xboss |
| Request for Information | Request for Information | - | Tùy chỉnh Xboss |
| Là đánh giá tuyển dụng | Is Recruit Assessment | - | Tùy chỉnh Xboss |
| Kết luận không đạt | Assessment Fail Answer | Chọn kết luận không đạt. | Tùy chỉnh Xboss |
| Kết luận đạt | Assessment Pass Answer | Chọn kết luận đạt. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Loại khảo sát | Người dùng nhập | mặc định Tùy chỉnh; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Tiêu đề Khảo sát | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Mã màu | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Thông điệp kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Hình nền | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Sections and Questions | Người dùng nhập | điền khi đổi Loại khảo sát | - | Khóa khi luôn khóa trên một số màn hình |
| Câu hỏi | Tự tính | tự tính từ Sections and Questions | - | Luôn sửa được |
| # Câu hỏi | Tự tính | tự tính từ Sections and Questions | - | Luôn sửa được |
| Phân trang | Người dùng nhập | mặc định One page per question; điền khi đổi Loại khảo sát | Luôn bắt buộc | Khóa khi Session State thuộc [Sẵn sàng, Đang thực hiện] hoặc Loại khảo sát là Phiên trực tiếp |
| Lựa chọn câu hỏi | Người dùng nhập | mặc định All questions | Luôn bắt buộc | Luôn sửa được |
| Hiển thị tiến độ dưới dạng | Người dùng nhập | mặc định Phần trăm còn lại | - | Luôn sửa được |
| Phản hồi của người dùng | Hệ thống điền | - | - | Không sửa tay |
| Access Mode | Người dùng nhập | mặc định Bất kỳ ai có liên kết | Luôn bắt buộc | Khóa khi Loại khảo sát là Phiên trực tiếp |
| Yêu cầu đăng nhập | Người dùng nhập | - | - | Luôn sửa được |
| Người dùng có thể quay lại | Người dùng nhập | - | - | Luôn sửa được |
| Đã đăng ký | Tự tính | tự tính | - | Luôn sửa được |
| Attempts | Tự tính | tự tính | - | Luôn sửa được |
| Điểm trung bình (%) | Tự tính | tự tính | - | Luôn sửa được |
| Thời lượng trung bình | Tự tính | tự tính | - | Luôn sửa được |
| Thành công | Tự tính | tự tính | - | Luôn sửa được |
| Tỷ lệ đạt (%) | Tự tính | tự tính | - | Luôn sửa được |
| Tính điểm | Tự tính | điền khi đổi Loại khảo sát; tự tính từ Is a Certification (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Điểm yêu cầu (%) | Người dùng nhập | mặc định 80.0 | - | Luôn sửa được |
| Limited number of attempts | Tự tính | tự tính từ Yêu cầu đăng nhập, Access Mode (có lưu) | - | Luôn sửa được |
| Number of attempts | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| The survey is limited in time | Người dùng nhập | - | - | Luôn sửa được |
| Time limit (minutes) | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Is a Certification | Tự tính | tự tính từ Tính điểm (có lưu) | - | Luôn sửa được |
| Mẫu email chứng nhận | Người dùng nhập | - | - | Luôn sửa được |
| Certification template | Người dùng nhập | mặc định Modern Purple | - | Luôn sửa được |
| Give Badge | Tự tính | tự tính từ Yêu cầu đăng nhập, Is a Certification (có lưu) | - | Luôn sửa được |
| Certification Badge | Người dùng nhập | - | Khi Give Badge | Luôn sửa được |
| Certification Badge | Tự lấy | lấy từ Certification Badge | - | Luôn sửa được |
| Session State | Người dùng nhập | - | - | Luôn sửa được |
| Session Code | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Session Link | Tự tính | tự tính từ Session Code | - | Luôn sửa được |
| Reward quick answers | Người dùng nhập | - | - | Luôn sửa được |
| Contains conditional questions | Tự tính | tự tính | - | Luôn sửa được |
| Danh mục | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Phương pháp chấm điểm | Người dùng nhập | mặc định Tính tổng | - | Luôn sửa được |
| Gói Jobtest | Người dùng nhập | - | Khi Loại khảo sát là Tích hợp Jobtest | Luôn sửa được |
| Is Pa | Tự lấy | lấy từ Danh mục | - | Luôn sửa được |
| Evaluations | Người dùng nhập | - | - | Luôn sửa được |
| Phản hồi khảo sát | Tự lấy | lấy từ Danh mục | - | Luôn sửa được |
| Mã phản hồi | Người dùng nhập | - | - | Luôn sửa được |
| Hạn chót | Người dùng nhập | - | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Báo cáo giá trị QR Code | Tự tính | tự tính | - | Luôn sửa được |
| Giao diện | Người dùng nhập | - | - | Luôn sửa được |
| Cố định vị trí của bộ đếm thời gian? | Người dùng nhập | - | - | Luôn sửa được |
| Kích thước bảng khảo sát | Người dùng nhập | mặc định Nhỏ | - | Luôn sửa được |
| Khảo sát SOP | Tự lấy | lấy từ Danh mục | - | Luôn sửa được |
| Phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Request for Information | Người dùng nhập | - | - | Luôn sửa được |
| Là đánh giá tuyển dụng | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Kết luận không đạt | Người dùng nhập | - | - | Luôn sửa được |
| Kết luận đạt | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại khảo sát:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khảo sát | Khảo sát thông thường |
| Phiên trực tiếp | Phiên trực tiếp |
| Kiểm tra | Kiểm tra |
| Tùy chỉnh | Tùy chỉnh |
| Tích hợp Jobtest | Tích hợp Jobtest |

Giá trị của Phân trang:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| One page per question | Mỗi câu hỏi một trang |
| Mỗi phần một trang | Mỗi phần một trang |
| One page with all the questions | Tất cả câu hỏi trên một trang |

Giá trị của Lựa chọn câu hỏi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| All questions | Tất cả câu hỏi |
| Chọn ngẫu nhiên từ mỗi phần | Chọn ngẫu nhiên từ mỗi phần |

Giá trị của Hiển thị tiến độ dưới dạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phần trăm còn lại | - |
| Số | - |

Giá trị của Access Mode:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bất kỳ ai có liên kết | Bất kỳ ai có liên kết |
| Chỉ người được mời | Chỉ người được mời |

Giá trị của Tính điểm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không tính điểm | Không tính điểm |
| Tính điểm kèm đáp án sau mỗi trang | Tính điểm kèm đáp án sau mỗi trang |
| Tính điểm kèm đáp án khi hoàn thành | - |
| Tính điểm không hiện đáp án | Tính điểm không hiện đáp án |

Giá trị của Certification template:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Modern Purple | Modern Purple |
| Modern Blue | Modern Blue |
| Modern Gold | Modern Gold |
| Classic Purple | Classic Purple |
| Classic Blue | Classic Blue |
| Classic Gold | Classic Gold |

Giá trị của Session State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sẵn sàng | Sận sàng |
| Đang thực hiện | Đang thực hiện |

Giá trị của Phương pháp chấm điểm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tính tổng | Tính tổng |
| Tính trung bình | Mập trung bình |

Giá trị của Kích thước bảng khảo sát:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhỏ | Nhỏ |
| Trung bình | Trung bình |
| Lớn | Lớn |

## Giá trị tự động điền

Lúc tạo mới:
- Loại khảo sát: mặc định Tùy chỉnh; mặc định theo màn hình hoặc nút mở chứng từ
- Mã màu: mặc định 0
- Đang hoạt động: mặc định True
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Phân trang: mặc định One page per question; điền khi đổi Loại khảo sát
- Lựa chọn câu hỏi: mặc định All questions
- Hiển thị tiến độ dưới dạng: mặc định Phần trăm còn lại
- Access Mode: mặc định Bất kỳ ai có liên kết
- Token truy cập: mặc định tính lúc tạo mới [Code]
- Điểm yêu cầu (%): mặc định 80.0
- Number of attempts: mặc định 1
- Time limit (minutes): mặc định 10
- Certification template: mặc định Modern Purple
- Session Code: mặc định tính lúc tạo mới [Code]
- Phương pháp chấm điểm: mặc định Tính tổng
- Ngày bắt đầu: mặc định tính lúc tạo mới [Code]
- Kích thước bảng khảo sát: mặc định Nhỏ
- Là đánh giá tuyển dụng: mặc định False
- Tiêu đề Khảo sát: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại khảo sát: hệ thống điền Phân trang, Sections and Questions, Tính điểm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tính điểm, Limited number of attempts, Is a Certification, Give Badge

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Share | ẩn khi không Đang hoạt động | - | Chuẩn bị ghi đè | có |
| See results | ẩn khi Attempts ≤ 0 | - | Chuẩn Odoo | chưa lập |
| Create Live Session | ẩn khi Session State hoặc không Đang hoạt động hoặc Is a Certification hoặc Loại khảo sát thuộc (Khảo sát, Kiểm tra) | - | Chuẩn Odoo | có |
| Open Session Manager | ẩn khi không Session State | - | Chuẩn Odoo | chưa lập |
| Close Live Session | ẩn khi Session State không thuộc [Sẵn sàng, Đang thực hiện] | - | Chuẩn Odoo | có |
| Test | ẩn khi không Đang hoạt động hoặc không Câu hỏi | - | Chuẩn Odoo | có |
| Reopen | ẩn khi Đang hoạt động | - | - | có |
| Print | ẩn khi không Đang hoạt động | - | Chuẩn Odoo | chưa lập |
| Close | ẩn khi không Đang hoạt động | - | - | có |
| action_survey_user_input | ẩn khi Access Mode là Bất kỳ ai có liên kết | - | Chuẩn bị ghi đè | có |
| action_survey_user_input_certified | ẩn khi không Is a Certification | - | Chuẩn Odoo | chưa lập |
| action_survey_user_input_completed | luôn hiện | - | Chuẩn bị ghi đè | có |
| copy | luôn hiện | - | Chuẩn Odoo | có |
| Preview | luôn hiện | - | Chuẩn Odoo | chưa lập |
| certification | ẩn khi không Is a Certification | - | - | có |
| Start Live Session | ẩn khi Session State hoặc Is a Certification hoặc không Đang hoạt động | - | Chuẩn Odoo | có |
| End Live Session | ẩn khi Session State không thuộc [Sẵn sàng, Đang thực hiện] hoặc không Đang hoạt động | - | Chuẩn Odoo | có |
| action_send_survey | luôn hiện | - | Chuẩn bị ghi đè | có |
| action_start_session | luôn hiện | - | Chuẩn Odoo | có |
| action_archive | luôn hiện | - | - | có |
| Print Feedback | ẩn khi không Phản hồi khảo sát | - | Tùy chỉnh Xboss | có |
| Print | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Share trên Khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Khảo sát phải có ít nhất một câu hỏi; nếu là khảo sát có tính điểm thì phải có ít nhất một câu hỏi có điểm; nếu bố cục câu hỏi là "Một trang cho mỗi phần" thì phải có ít nhất một phần và các phần đó không được trống; khảo sát phải đang hoạt động. Nếu là loại khảo sát kiểm tra công việc (jobtest) thì bắt buộc phải đang hoạt động. Thiếu thì hệ thống báo "You cannot send an invitation for a survey that has no questions.", "A scored survey needs at least one question that gives points.", "You cannot send invitations for closed surveys.", "You cannot send an invitation for a "One page per section" survey if the survey has no sections.", "You cannot send an invitation for a "One page per section" survey if the survey only contains empty sections."
- Các bước xử lý:
  1. Kiểm tra tính hợp lệ của khảo sát
  2. Mở cửa sổ soạn thảo email với nội dung mẫu từ mẫu email mời người dùng nhập thông tin
  3. Cập nhật thông tin mặc định cho email:
     - ID khảo sát mặc định là ID của khảo sát hiện tại
     - ID mẫu mặc định là ID của mẫu email mời
     - Bố cục email mặc định là mail.mail_notification_light
     - Gửi email mặc định là True nếu khảo sát không ở chế độ công khai
  4. Cập nhật thông tin mặc định cho thời hạn là ngày hết hạn của khảo sát
  5. Nếu là khảo sát kiểm tra công việc (jobtest) và không có danh sách đối tác mặc định, hệ thống kiểm tra danh sách phòng ban, lấy danh sách liên hệ công việc của quản lý phòng ban để làm danh sách đối tác mặc định
- Dữ liệu tự lấy: ID khảo sát lấy từ Khảo sát; ID mẫu lấy từ mẫu email mời; ngày hết hạn lấy từ ngày hết hạn của khảo sát; danh sách phòng ban lấy từ danh sách phòng ban của khảo sát
- Kết quả: mở cửa sổ soạn thảo email ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hoàn tất nhập liệu khảo sát trên Khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy hành động từ định nghĩa khảo sát
  2. Hệ thống cập nhật ngữ cảnh tìm kiếm mặc định cho khảo sát hiện tại và trạng thái đã hoàn thành
  3. Nếu loại khảo sát là Đánh giá, hệ thống cập nhật miền lọc để chỉ hiển thị các khảo sát thuộc loại Đánh giá
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Khảo sát người dùng trên Khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ khảo sát với bộ lọc mặc định là ID của bản ghi hiện tại.
  2. Nếu loại khảo sát là Đánh giá, hệ thống cập nhật bộ lọc để chỉ hiển thị các bản ghi có loại khảo sát là Đánh giá.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Print Feedback
- Kích hoạt: nút Print Feedback trên Khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Phản hồi khảo sát không phải là Phản hồi khảo sát (không Phản hồi khảo sát).
- Các bước xử lý:
  1. Hệ thống mở báo cáo Phản hồi khảo sát.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Live Session trên Khảo sát
- Ai được chạy: nhóm quyền chưa xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái là Sẵn sàng hoặc Đang thực hiện; Loại khảo sát thuộc (Khảo sát, Kiểm tra); hoặc Is a Certification. Thiếu thì hệ thống báo "Only survey users can manage sessions."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền người dùng thuộc nhóm survey.group_survey_user
  2. Hệ thống cập nhật các trường sau:
     - Bố cục câu hỏi: page_per_question
     - Thời gian bắt đầu phiên: thời điểm hiện tại
     - ID câu hỏi phiên: trống
     - Trạng thái phiên: Sẵn sàng
  3. Hệ thống mở trình quản lý phiên trong cửa sổ mới
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái phiên đổi thành Sẵn sàng; sinh hành động mở trình quản lý phiên; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Close Live Session trên Khảo sát
- Ai được chạy: nhóm quyền survey.group_survey_user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phiên không thuộc [Sẵn sàng, Đang thực hiện].
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền người dùng thuộc nhóm survey.group_survey_user.
  2. Hệ thống cập nhật trạng thái phiên thành trạng thái kết thúc [?].
  3. Hệ thống cập nhật trạng thái các phản hồi của người dùng thành Đã hoàn thành.
  4. Hệ thống gửi thông báo kết thúc phiên qua hệ thống bus.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái phiên thay đổi; trạng thái phản hồi của người dùng chuyển thành Đã hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo qua hệ thống bus
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút copy trên khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện sao chép bản ghi khảo sát gốc để tạo bản sao.
  2. Hệ thống kiểm tra nếu danh sách câu hỏi được cung cấp trong giá trị mặc định, hệ thống sẽ trả về bản sao theo chuẩn Odoo và không duy trì logic kích hoạt.
  3. Hệ thống lấy danh sách các câu hỏi từ bản gốc và sắp xếp để so khớp với danh sách câu hỏi của bản sao.
  4. Hệ thống lập bản đồ ánh xạ giữa các câu trả lời của bản gốc và bản sao dựa trên sự tương ứng giữa các câu hỏi.
  5. Hệ thống cập nhật các câu trả lời kích hoạt cho các câu hỏi trên bản sao dựa trên bản đồ ánh xạ đã lập.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh khảo sát mới ở trạng thái Sẵn sàng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Test
- Kích hoạt: nút Test trên Khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở trang web với biểu mẫu khảo sát ở chế độ kiểm tra [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Open Session Manager, Preview, Print, See results, action_survey_user_input_certified.

## Công thức tính

không có

## Wizard

Mời khảo sát được mở từ nút Share trên chứng từ Khảo sát.

Người dùng cần chọn bản ghi Khảo sát trước khi mở wizard này.

Các trường nhập và mặc định:
*   Tệp đính kèm: mặc định tự tính từ Template id (có lưu).
*   Tác giả: mặc định mặc định _get_default_author [Code].
*   Người nhận: bắt buộc trên màn hình, mặc định điền khi đổi Nhập người nhận qua danh sách email hoặc điền khi đổi Loại người nhận.
*   Existing Partner: mặc định tự tính từ Người nhận, Khảo sát.
*   Additional emails: mặc định không có.
*   Existing emails: mặc định tự tính từ Additional emails, Khảo sát.
*   Handle existing: bắt buộc, mặc định mặc định Resend invite.
*   Resend Comment: mặc định tự tính từ Existing Partner, Existing emails.
*   Khảo sát: bắt buộc, mặc định không có.
*   Survey URL: mặc định tự tính.
*   Access Mode: mặc định lấy từ Khảo sát.
*   Yêu cầu đăng nhập: mặc định lấy từ Khảo sát.
*   Users can signup: mặc định lấy từ Khảo sát.
*   Answer deadline: mặc định không có.
*   Gửi email: mặc định tự tính từ Access Mode.
*   Loại người nhận: bắt buộc, mặc định mặc định Gửi đến người nhận cụ thể.
*   Danh sách Mail: bắt buộc khi Loại người nhận là Gửi đến danh sách cụ thể, mặc định điền khi đổi Loại người nhận.
*   Nhập người nhận qua danh sách email: mặc định điền khi đổi Nhập người nhận qua danh sách email.
*   Đánh giá ứng viên: mặc định không có.

Kết quả:
*   Hệ thống xử lý nội dung wizard và tiến hành gửi email liên quan, hiển thị các mẫu mẫu nếu cần.
*   Nếu có danh sách liên hệ, hệ thống lấy email từ danh sách liên hệ và bổ sung vào email hiện có.
*   Nếu có ứng viên, hệ thống kiểm tra và tạo câu trả lời cho khảo sát nếu chưa tồn tại.
*   Hệ thống gửi thông báo cho ứng viên về việc khảo sát đã được gửi.
*   Nếu có khảo sát bổ sung cho vị trí tuyển dụng, hệ thống kiểm tra và tạo câu trả lời cho khảo sát bổ sung, sau đó gửi thông báo cho ứng viên.
*   Nút Send chỉ hiển thị khi trường Gửi email không được chọn. Khi nhấn nút này, hệ thống cập nhật trường Additional emails.

Wizard này không cho phép hủy sau khi đã thực hiện.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Phương pháp chấm điểm, Reward quick answers | "Average scoring method is not compatible with the session speed rating feature." | [?] |
| Lưu thay đổi Loại khảo sát, Tính điểm | "Jobtest surveys can only have scoring with answers or without answers." | [?] |
| Lưu thay đổi Loại khảo sát, Phân trang | "Jobtest surveys can only have one page." | [?] |
| Lưu thay đổi Loại khảo sát, Sections and Questions | "You cannot add questions to a Jobtest survey." | [?] |
| Lưu thay đổi Tính điểm, Người dùng có thể quay lại | "Combining roaming and "Scoring with answers after each page" is not possible; please update the following surveys: - %(survey_names)s" | [?] |
| Bấm nút Create Live Session | "Only survey users can manage sessions." | [?] |
| Bấm nút Close Live Session | "Only survey users can manage sessions." | [?] |
| Bấm nút Start Live Session | "Only survey users can manage sessions." | [?] |
| Bấm nút End Live Session | "Only survey users can manage sessions." | [?] |
| Bấm nút action_start_session | "Only survey users can manage sessions." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Access token should be unique" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Session code should be unique" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "You can only create certifications for surveys that have a scoring mechanism." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The percentage of success has to be defined between 0 and 100." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The time limit needs to be a positive number if the survey is time limited." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The attempts limit needs to be a positive number if the survey has a limited number of attempts." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The badge for each survey should be unique!" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Sections and Questions | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Phân trang | Sẵn sàng, Đang thực hiện | Khóa khi Session State thuộc [Sẵn sàng, Đang thực hiện] hoặc Loại khảo sát là Phiên trực tiếp |
| Access Mode | Phiên trực tiếp | Khóa khi Loại khảo sát là Phiên trực tiếp |
| Phản hồi của người dùng | - | Không sửa tay |

### Thêm và xóa dữ liệu
Hệ thống kiểm tra các điều kiện sau khi thực hiện thay đổi:
- Không thể kết hợp tính năng Roaming và "Scoring with answers after each page".
- Phương pháp tính điểm trung bình không tương thích với tính năng đánh giá tốc độ phiên.
- Khảo sát Jobtest chỉ có thể có tính năng tính điểm với câu trả lời hoặc không có câu trả lời.
- Khảo sát Jobtest chỉ có thể có một trang.
- Không thể thêm câu hỏi vào khảo sát Jobtest.

### Xóa chứng từ
Hệ thống cho phép thực hiện lệnh xóa dựa trên các quy tắc mặc định của Odoo.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Khảo sát

Hệ thống thực hiện tạo hoặc ghi dữ liệu vào chứng từ Khảo sát khi thực hiện các hành động liên quan đến việc tải mẫu khảo sát, đánh giá, phiên trực tiếp hoặc tùy chỉnh.

Các hành động cụ thể bao gồm:
- Tải mẫu khảo sát
- Tải mẫu đánh giá
- Tải mẫu phiên trực tiếp
- Tải mẫu tùy chỉnh

Các hành động này tác động trực tiếp đến chứng từ Khảo sát.

Các liên kết khác đến các phân hệ kế toán, kho, dự án, lương chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Báo cáo xác nhận phản hồi đóng góp
*   Đường dẫn truy cập: Không có.
*   Quyền xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có.
*   Định dạng: HTML.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| - | - | - | - | - |
| user | - | - | - | - |
| survey user | có | có | có | có |
| survey manager | có | có | có | có |
| user | có | - | - | - |
| hr appraisal manager | có | có | có | có |
| survey sop manager | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; người dùng thuộc nhiều nhóm sẽ có quyền tổng hợp từ tất cả các nhóm đó. Quy tắc lọc bản ghi áp dụng cho mọi người nếu là quy tắc toàn cục, hoặc chỉ áp dụng cho các nhóm cụ thể. Hệ thống kiểm tra đồng thời các quy tắc toàn cục và quy tắc nhóm, nhưng chỉ cần một trong các quy tắc nhóm thỏa mãn là được chấp nhận.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm người dùng được gán. Một số chức năng hệ thống có khả năng vượt phân quyền như Bắt đầu phiên và Kết thúc phiên.

Vai trò Quản lý khảo sát (group_survey_manager) có quyền xem, tạo, chỉnh sửa và xóa tất cả bản ghi khảo sát. Vai trò Nhân viên khảo sát (group_survey_user) chỉ có quyền xem tất cả bản ghi nhưng chỉ được tạo, chỉnh sửa và xóa các bản ghi do chính họ tạo ra. Vai trò Quản lý đánh giá (group_hr_appraisal_manager) có quyền trên các bản ghi có loại khảo sát là đánh giá. Vai trò Quản lý khảo sát SOP (group_survey_sop_manager) có quyền xem tất cả bản ghi khảo sát SOP và quyền tạo, chỉnh sửa, xóa các bản ghi do chính họ tạo ra. Vai trò Quản lý tuyển dụng (group_hr_recruitment_manager) có quyền trên tất cả bản ghi khảo sát [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Sections and Questions | Danh sách dòng con của chứng từ | Câu hỏi khảo sát |
| Trang | Danh sách dòng con của chứng từ | Câu hỏi khảo sát |
| Câu hỏi | Danh sách dòng con của chứng từ | Câu hỏi khảo sát |
| Phản hồi của người dùng | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-057 | Hệ thống sử dụng tham chiếu cứng cho hành động báo cáo phản hồi khảo sát. Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình hành động. | Thay đổi hành vi chuẩn của Odoo nhưng không gây mất dữ liệu hoặc lỗi hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để tạo liên kết báo cáo. |
| HT-NS-058 | Hệ thống sử dụng tham chiếu cứng đến giao diện mẫu để hiển thị cửa sổ khảo sát. Việc truy cập quyền quản trị để lấy cấu hình công ty đảm bảo người dùng có quyền truy cập cấu hình hệ thống. | Thay đổi hành vi chuẩn của Odoo để phục vụ quy trình khảo sát riêng biệt. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giển nguyên vì logic xử lý tham chiếu cứng đến giao diện mẫu là cần thiết cho chức năng khảo sát. |
| HT-NS-059 | Hệ thống sử dụng quyền hệ thống để đọc cấu hình từ tham số cấu hình hệ thống nhằm xác định mẫu khảo sát SOP. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình, không gây rủi ro bảo mật. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-060 | Trường is_pa không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#trường) | Giúc nguyên vì trường này chỉ dùng để lưu trữ dữ liệu hoặc xử lý logic nội bộ. |
| HT-NS-061 | Trường Đánh giá không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/survey_survey.md](../../_tech/nhan_su_luong/survey_survey.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
