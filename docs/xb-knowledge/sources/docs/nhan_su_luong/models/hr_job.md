---
title: Chức vụ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.job
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chức vụ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức vụ là danh mục quản lý vị trí công việc và các thông tin liên quan đến tuyển dụng.
- [Ai thao tác](#phân-quyền): Nhóm quản trị nhân sự có quyền Đọc, Ghi, Tạo, Xóa. Nhóm quản lý tuyển dụng có quyền Đọc, Ghi, Tạo. Nhóm người dùng tuyển dụng và người phỏng vấn chỉ có quyền Đọc.
- [Quy trình](#quy-trình): Người dùng tạo mới chức vụ, xem nguồn tuyển dụng, xem đơn ứng tuyển, xem các chức năng liên quan, xem bài đăng, thực hiện khảo sát bổ sung, tương tác với bài đăng và áp dụng vào hợp đồng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Apply to contracts, Share on LinkedIn, Like/Comments, View Posts, Likes, Comments, Xem chức năng, Create
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Chức danh Tối thiểu, Bấm nút Share on LinkedIn, Lưu (ràng buộc cơ sở dữ liệu)
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống cập nhật phúc lợi nhân viên trên hợp đồng, lấy tương tác từ LinkedIn, tạo khảo sát và đánh giá, và quản lý nguồn ứng viên.

## Hỏi đáp nhanh

#### Chức vụ: Nút Apply to contracts có tác dụng gì?
Cách hỏi khác: Áp dụng vào hợp đồng làm gì; nút Apply to contracts
Hệ thống cập nhật phúc lợi hàng tháng của tất cả hợp đồng liên quan đến Chức vụ cho khớp với thiết lập trên Chức vụ. Hệ thống xóa các phúc lợi không thuộc danh mục của Chức vụ, cập nhật giá trị cho các phúc lợi hiện có và thêm mới các phúc lộc mới từ Chức vụ vào hợp đồng.
Ví dụ: Chức vụ thiết lập mẫu phúc lợi với số tiền 100.000 và 200.000; Hợp đồng hiện có phúc lộc 5.500. Sau khi bấm nút, phúc lợi hàng tháng của hợp đồng được cập nhật thành 100.000 và 200.000.
Xem mục Nút bấm và chức năng.

#### Chức vụ: Hệ thống báo lỗi gì khi lưu Chức danh Tối thiểu?
Cách hỏi khác: Lỗi chọn rank; You should select only one rank
Hệ thống báo lỗi: "You should select only one rank for the same role. A rank that requires less skills is preferred."
Xem mục Quy tắc chặn.

#### Chức vụ: Nút Like/Comments thực hiện những gì?
Cách hỏi khác: Bấm nút Like/Comments thì hệ thống làm gì; Like/Comments
Hệ thống gửi yêu cầu đến LinkedIn để lấy tổng số lượt thích và bình luận, sau đó cập nhật vào trường Likes Count và Comments Count. Hệ thống lấy danh sách các bình luận từ LinkedIn, kiểm tra các bình luận chưa tồn tại và tạo mới vào hệ thống.
Xem mục Nút bấm và chức năng.

#### Chức vụ: Làm thế nào để xem các đơn ứng tuyển?
Cách hỏi khác: Xem đơn ứng tuyển ở đâu; nút action_hr_job_applications
Nhấn nút action_hr_job_applications để xem các đơn ứng tuyển.
Xem mục Hướng dẫn thao tác.

#### Chức vụ: Tại sao hệ thống báo lỗi khi lưu tên vị trí công việc?
Cách hỏi khác: Lỗi trùng tên vị trí công việc; The name of the job position must be unique
Hệ thống báo lỗi vì tên của vị trí công việc phải là duy nhất trong cùng một bộ phận của công ty.
Xem mục Quy tắc chặn.

#### Chức vụ: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường nào tự động điền khi tạo mới?; Khi tạo mới chức vụ có trường nào mặc định không?
Hệ thống mặc định các giá trị sau: Đang hoạt động là True, Trình tự là 10, Mục tiêu là 1, Mô tả công việc và Công ty được tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Chức vụ: Ai có quyền thực hiện thao tác Apply to contracts?
Cách hỏi khác: Ai được phép bấm nút Apply to contracts?; Quyền thực hiện Apply to contracts là gì?
Nhóm quản trị nhân sự có quyền Đọc, Ghi, Tạo, Xóa. Nhóm quản lý tuyển dụng có quyền Đọc, Ghi, Tạo. Các nút Like/Comments, Share on LinkedIn, Apply to contracts bị ẩn với các nhóm không có quyền tương ứng. Xem mục Phân quyền.

#### Chức vụ: Hệ thống lấy dữ liệu từ đâu để cập nhật số lượng bình luận và lượt thích?
Cách hỏi khác: Dữ liệu tương tác lấy từ đâu?; Làm sao hệ thống cập nhật lượt thích và bình luận?
Hệ thống thực hiện lấy dữ liệu tương tác từ nền tảng LinkedIn. Hệ thống lấy tổng số lượt thích và bình luận từ bài đăng, sau đó cập nhật số lượng bình luận và lượt thích vào chức vụ. Xem mục Like/Comments.

#### Chức vụ: Khi nhấn nút Share on LinkedIn, hệ thống kiểm tra điều kiện gì?
Cách hỏi khác: Cần chuẩn bị gì trước khi chia sẻ lên LinkedIn?; Điều kiện để Share on LinkedIn là gì?
Hệ thống kiểm tra thông tin xác thực trên biểu mẫu Auth Provider. Nếu thông tin xác thực trống, hệ thống báo lỗi "LinkedIn Access Credentials are empty.! Please fill up in Auth Provider form.". Xem mục Share on LinkedIn.

#### Chức vụ: Hệ thống xử lý như thế nào khi áp dụng chức vụ vào hợp đồng?
Cách hỏi khác: Quy trình áp dụng vào hợp đồng diễn ra thế nào?; Các bước xử lý của nút Apply to contracts?
Hệ thống xác định danh sách mẫu phúc lợi hàng tháng được thiết lập trên Chức vụ và tìm tất cả các hợp đồng có liên kết với Chức vụ này. Với mỗi hợp đồng tìm thấy, hệ thống xác định các phúc lợi hiện có thuộc danh sách mẫu, xóa các phúc lợi không nằm trong danh sách mẫu, cập nhật giá trị và liên kết cho khớp với thiết lập trên Chức vụ, và thêm mới các phúc lợi mới từ Chức vụ vào hợp đồng nếu hợp đồng chưa có. Xem mục Apply to contracts.

#### Chức vụ: Khi thực hiện nút Apply to contracts, kết quả thay đổi như thế nào?
Cách hỏi khác: Kết quả của việc Apply to contracts là gì?; Áp dụng vào hợp đồng thay đổi cái gì?
Phúc lợi hàng tháng của tất cả hợp đồng liên quan đến Chức vụ được thay đổi giống với Chức vụ; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình. Ví dụ số liệu minh họa: Đầu vào: Chức vụ thiết lập mẫu phúc lộc với số tiền 100.000 và 200.000; Hợp đồng hiện có phúc lợi 5.500. Đầu ra: Phúc lợi hàng tháng của hợp đồng được cập nhật thành 100.000 và 200.000. Xem mục Apply to contracts.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Employees ‣ Configuration ‣ Recruitment ‣ Job Positions để thực hiện cấu hình.

Các danh mục cần khai báo trước khi sử dụng bao gồm:
- Bộ phận
- Công ty
- Loại việc làm
- Nơi Làm việc
- Trưởng phòng
- Recruiter
- Bí danh
- Mẫu phỏng vấn
- Hợp đồng mẫu
- Mẫu đánh giá ứng viên
- Tiền tệ

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Chức vụ không có trường trạng thái.

### Các bước chính của chức năng

1. Tạo mới chức vụ bằng nút Create.
2. Xem các nguồn tuyển dụng qua nút Job Sources.
3. Xem các đơn ứng tuyển qua nút Job Applications.
4. Xem các chức năng liên quan qua nút Functions.
5. Xem các bài đăng qua nút View Posts.
6. Thực hiện khảo sát bổ sung qua nút Test Extra Survey.
7. Tương tác với bài đăng:
    - Nhấn Like/Comments để thực hiện các thao tác tương tác.
    - Nhấn Likes hoặc Comments khi chưa có lượt thích hoặc bình luận nào.
    - Nhấn Share on LinkedIn khi có cập nhật khóa (Update Key).
8. Áp dụng vào hợp đồng qua nút Apply to contracts.

> **Lưu ý:** Khi nhấn **Apply to contracts**, hệ thống hiển thị cảnh báo: "All the advantages of the related contracts that are not specified in this job position will be lost. Are you sure to proceed?".

Các hành động khác như Open Attachments, Recruitment Approval từ Job và các nút khác chưa xác định [?].

## Hướng dẫn thao tác

1. Nhấn nút Create.
2. Nhập thông tin vào các trường bắt buộc: Vị trí công việc và Lương cơ bản.
3. Hệ thống lưu bản ghi mới.

### Xem và tương tác với bài đăng
1. Nhấn nút View Posts để xem danh sách bài đăng.
2. Nhấn nút Like/Comments để tương tác với nội dung.
3. Nhấn nút Likes để thể hiện sự yêu thích.
4. Nhấn nút Comments để để lại bình luận.
5. Nhấn nút Share on LinkedIn để chia sẻ thông tin.
6. Nhấn nút Test Extra Survey để thực hiện khảo sát bổ sung.
7. Nhấn nút Xem chức năng để xem các chức năng liên quan.
8. Nhấn nút action_view_recruitment_approval_from_job để xem phê duyệt tuyển dụng từ vị trí công việc.
9. Nhấn nút action_hr_job_applications để xem các đơn ứng tuyển.
10. Nhấn nút action_hr_job_sources để xem các nguồn tuyển dụng.
11. Nhấn nút Mở tệp đính kèm khi số lượng tài liệu là 0 để mở tệp đính kèm.

### Áp dụng vào hợp đồng
1. Nhấn nút Apply to contracts.
2. Hệ thống hiển thị thông báo xác nhận: "All the advantages of the related contracts that are not specified in this job position will be lost. Are you sure to proceed?".
3. Xác nhận để thực hiện áp dụng.

> **Lưu ý:** Việc áp dụng này sẽ làm mất các quyền lợi của hợp đồng liên quan nếu không được quy định trong vị trí công việc này.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Cập nhật phúc lợi hợp đồng từ Chức vụ

Kịch bản này mô tả việc đồng bộ hóa danh mục phúc lợi từ Chức vụ sang các Hợp đồng liên quan khi thực hiện hành động áp dụng.

1. Người dùng tạo mới Chức vụ và thiết lập mẫu phúc lợi hàng tháng (ví dụ: Phúc lợi A với số tiền 100.000 và Phúc lộc B với số tiền 200.000).
2. Người dùng nhấn nút Apply to contracts.
3. Hệ thống hiển thị cảnh báo: "All the advantages of the related contracts that are not specified in this job position will be lost. Are you sure to proceed?".
4. Người dùng xác nhận tiếp tục.
5. Hệ thống tìm tất cả các Hợp đồng có liên kết với Chức vụ này.
6. Hệ thống thực hiện cập nhật cho mỗi Hợp đồng tìm thấy:
    - Xóa các phúc lợi hiện có trên hợp đồng không nằm trong danh sách mẫu của Chức vụ.
    - Cập nhật giá trị và liên kết của các phúc lợi hiện có cho khớp với thiết lập trên Chức vụ.
    - Thêm mới các phúc lộc mới từ Chức vụ vào hợp đồng nếu hợp đồng chưa có.
7. Kết quả: Phúc lợi hàng tháng của tất cả hợp đồng liên quan được cập nhật thành 100.000 và 200.000 (số liệu minh họa).

> **Quan trọng:** Hệ thống không sinh chứng từ và không có bút toán Nợ/Có cho hành động này.

### Cập nhật tương tác từ LinkedIn

Kịch bản này mô tả việc cập nhật số lượng lượt thích và bình luận từ nền tảng LinkedIn vào Chức vụ.

1. Người dùng nhấn nút Like/Comments trên Chức vụ.
2. Hệ thống gửi yêu cầu đến LinkedIn để lấy tổng số lượt thích và bình luận.
3. Hệ thống cập nhật số lượng lượt thích vào trường Likes Count và tổng số bình luận vào trường Comments Count.
4. Hệ thống lấy danh sách các bình luận từ LinkedIn.
5. Hệ thống kiểm tra các bình luận chưa tồn tại trong hệ thống và tạo mới các bản ghi bình luận mới.
6. Kết quả: Trường Likes comment chuyển thành True. Hệ thống sinh chứng từ ở trạng thái chưa xác định [?]. Bút toán Nợ/Có được ghi theo trường cấu hình.

> **Lưu ý:** Hành động này có tác động phụ là gọi hệ thống ngoài.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (57 trường); 8 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Xác định trạng thái hoạt động của vị trí công việc. | Chuẩn Odoo |
| Vị trí công việc | Job Position | Đặt tên cho vị trí công việc. | Chuẩn Odoo |
| Trình tự | Sequence | Sắp xếp thứ tự hiển thị của vị trí công việc. | Chuẩn Odoo |
| Tổng số nhân viên dự kiến | Total Forecasted Employees | Số lượng nhân viên dự kiến cho vị trí này. | Chuẩn Odoo |
| Số nhân viên hiện tại | Current Number of Employees | Số lượng nhân viên đang đảm nhiệm vị trí này. | Chuẩn Odoo |
| Mục tiêu | Target | Số lượng nhân viên cần tuyển dụng mới. | Chuẩn Odoo |
| Nhân viên được tuyển | Hired Employees | Số lượng nhân viên đã được tuyển trúng. | Chuẩn Odoo |
| Mô tả công việc | Job Description | Mô tả chi tiết nội dung công việc. | Chuẩn Odoo |
| Yêu cầu | Requirements | Các yêu cầu cần thiết cho vị trí công việc. | Chuẩn Odoo |
| Bộ phận | Department | Chọn bộ phận quản lý vị trí công việc. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty quản lý vị trí công việc. | Chuẩn Odoo |
| Loại việc làm | Employment Type | Chọn loại hình hợp đồng cho vị trí này. | Chuẩn Odoo |
| Associated Tags | Associated Tags | Gắn thẻ nhóm nhân viên liên quan. | Tùy chỉnh Xboss |
| Nơi Làm việc | Job Location | Chọn địa điểm làm việc cho vị trí này. | Chuẩn Odoo |
| Số lượng đơn ứng tuyển | Application Count | Số lượng đơn ứng tuyển hiện có. | Chuẩn Odoo |
| Tổng số lượng ứng viên | All Application Count | Tổng số lượng ứng viên cho vị trí này. | Chuẩn Odoo |
| Hồ sơ ứng viên mới | New Application | Số lượng hồ sơ ứng viên mới. | Chuẩn Odoo |
| Trưởng phòng | Department Manager | Chọn người quản lý trực tiếp vị trí này. | Chuẩn Odoo |
| Recruiter | Recruiter | Chọn người phụ trách tuyển dụng. | Chuẩn Odoo |
| Allowed User Ids | Allowed User Ids | Danh sách người dùng được phép truy cập. | Chuẩn Odoo |
| Số lượng tài liệu | Document Count | Số lượng tài liệu đính kèm. | Chuẩn Odoo |
| Bí danh | Alias Id | Đặt bí danh cho vị trí công việc. | Chuẩn Odoo |
| Mã màu | Color Index | Mã màu sắc hiển thị cho vị trí công việc. | Chuẩn Odoo |
| Is Favorite | Is Favorite | Đánh dấu vị trí công việc yêu thích. | Chuẩn Odoo |
| Người phỏng vấn | Interviewers | Danh sách người tham gia phỏng vấn. | Chuẩn Odoo |
| Hoạt động quá hạn | Activities Overdue | Số lượng hoạt động quá hạn. | Chuẩn Odoo |
| Hoạt động hôm nay | Activities Today | Số lượng hoạt động trong ngày hôm nay. | Chuẩn Odoo |
| Chức danh bắt buộc | Required Ranks | Danh sách chức danh bắt buộc. | Tùy chỉnh Xboss |
| Chức danh Tối thiểu | Minimum Ranks | Danh sách chức danh tối thiểu. | Tùy chỉnh Xboss |
| Vai trò liên quan | Related Roles | Danh sách vai trò liên quan. | Tùy chỉnh Xboss |
| Cấp độ liên quan | Related Levels | Danh sách cấp bậc liên quan. | Tùy chỉnh Xboss |
| Chức năng | Functions | Danh sách chức năng của vị trí. | Tùy chỉnh Xboss |
| Số chức năng | Function Count | Số lượng chức năng của vị trí. | Tùy chỉnh Xboss |
| Số Nghiệp vụ | Responsibility Count | Số lượng nghiệp vụ của vị trí. | Tùy chỉnh Xboss |
| Số nhiệm vụ | Duty Count | Số lượng nhiệm vụ của vị trí. | Tùy chỉnh Xboss |
| Update Key | Update Key | - | Tùy chỉnh Xboss |
| Access Token | Access Token | Mã xác thực cho ứng dụng LinkedIn. | Tùy chỉnh Xboss |
| Likes Comments | Likes Comments | Xác định hiển thị nút lấy lượt thích. | Tùy chỉnh Xboss |
| Likes comment | Likes comment | Xác định hiển thị nút thích và bình luận. | Tùy chỉnh Xboss |
| Likes Count | Likes Count | Tổng số lượt thích của bài đăng. | Tùy chỉnh Xboss |
| Comments Count | Comments Count | Số lượng bình luận trong bài đăng chia sẻ. | Tùy chỉnh Xboss |
| Mẫu phỏng vấn | Interview Form | Chọn mẫu phỏng vấn cho vị trí công việc này. | Chuẩn Odoo |
| Hợp đồng mẫu | Contract Template | Hợp đồng mẫu dùng để tạo lời mời làm việc. | Tùy chỉnh Xboss |
| Yêu cầu tuyển dụng | Recruitment Requests | - | Tùy chỉnh Xboss |
| SL Đề nghị Tuyển dụng | Recruitment Requests Count | Số lượng đề nghị tuyển dụng. | Tùy chỉnh Xboss |
| Kỹ năng Bắt buộc | Required Skills | Các kỹ năng bắt buộc nhân viên phải có. | Tùy chỉnh Xboss |
| Kỹ năng có thì tốt hơn | Preferred Skills | Các kỹ năng ưu tiên cho nhân viên. | Tùy chỉnh Xboss |
| Mẫu đánh giá ứng viên | Assessment Form | Chọn mẫu đánh giá cho ứng viên. | Tùy chỉnh Xboss |
| Mẫu phỏng vấn khác | Extra Survey | Chọn các mẫu phỏng vấn bổ sung. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | - | Tùy chỉnh Xboss |
| Lương cơ bản | Basic Wage | Mức lương cơ bản mặc định cho vị trí công việc. | Tùy chỉnh Xboss |
| Phúc lợi hàng tháng | Monthly Advantages | - | Tùy chỉnh Xboss |
| Yêu cầu tuyển dụng | Recruitment Requests | - | Tùy chỉnh Xboss |
| Số lượng yêu cầu tuyển dụng | Recruitment Requests Count | Số lượng đề nghị phê duyệt tuyển dụng. | Tùy chỉnh Xboss |
| Phê duyệt Chấm công | Timesheet Approval | Yêu cầu phê duyệt cho các bản chấm công. | Tùy chỉnh Xboss |
| Kích hoạt Bảng chấm công tính lương | Payroll Timesheet Enabled | Kích hoạt bảng chấm công tính lương mặc định. | Tùy chỉnh Xboss |
| Project Task Templates | Project Task Templates | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Vị trí công việc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Tổng số nhân viên dự kiến | Tự tính | tự tính từ Mục tiêu (có lưu) | - | Luôn sửa được |
| Số nhân viên hiện tại | Tự tính | tự tính từ Mục tiêu (có lưu) | - | Luôn sửa được |
| Mục tiêu | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Nhân viên được tuyển | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả công việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Bộ phận | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Loại việc làm | Người dùng nhập | - | - | Luôn sửa được |
| Associated Tags | Người dùng nhập | - | - | Luôn sửa được |
| Nơi Làm việc | Người dùng nhập | mặc định _default_address_id | - | Luôn sửa được |
| Số lượng đơn ứng tuyển | Tự tính | tự tính | - | Luôn sửa được |
| Tổng số lượng ứng viên | Tự tính | tự tính | - | Luôn sửa được |
| Hồ sơ ứng viên mới | Tự tính | tự tính | - | Luôn sửa được |
| Trưởng phòng | Tự lấy | lấy từ Bộ phận | - | Không sửa tay (tự tính hoặc tự lấy) |
| Recruiter | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Allowed User Ids | Tự tính | tự tính từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng tài liệu | Tự tính | tự tính | - | Luôn sửa được |
| Bí danh | Người dùng nhập | - | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Is Favorite | Tự tính | tự tính | - | Luôn sửa được |
| Người phỏng vấn | Người dùng nhập | - | - | Luôn sửa được |
| Hoạt động quá hạn | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Hoạt động hôm nay | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Chức danh bắt buộc | Người dùng nhập | - | - | Luôn sửa được |
| Chức danh Tối thiểu | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Vai trò liên quan | Tự tính | tự tính | - | Luôn sửa được |
| Cấp độ liên quan | Tự tính | tự tính | - | Luôn sửa được |
| Chức năng | Người dùng nhập | - | - | Luôn sửa được |
| Số chức năng | Tự tính | tự tính từ Chức năng | - | Luôn sửa được |
| Số Nghiệp vụ | Tự tính | tự tính từ Chức năng | - | Luôn sửa được |
| Số nhiệm vụ | Tự tính | tự tính từ Chức năng | - | Luôn sửa được |
| Update Key | Hệ thống điền | - | - | Không sửa tay |
| Access Token | Người dùng nhập | - | - | Luôn sửa được |
| Likes Comments | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Likes comment | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Likes Count | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Comments Count | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Mẫu phỏng vấn | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu tuyển dụng | Hệ thống điền | - | - | Không sửa tay |
| SL Đề nghị Tuyển dụng | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Kỹ năng Bắt buộc | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Kỹ năng có thì tốt hơn | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Mẫu đánh giá ứng viên | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu phỏng vấn khác | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Lương cơ bản | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |
| Phúc lợi hàng tháng | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu tuyển dụng | Hệ thống điền | - | - | Không sửa tay |
| Số lượng yêu cầu tuyển dụng | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Phê duyệt Chấm công | Tự tính | tự tính từ Bộ phận (có lưu) | - | Luôn sửa được |
| Kích hoạt Bảng chấm công tính lương | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Project Task Templates | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Trình tự: mặc định 10
- Mục tiêu: mặc định 1
- Mô tả công việc: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]
- Nơi Làm việc: mặc định _default_address_id
- Người dùng yêu thích: mặc định _get_default_favorite_user_ids; gán thêm khi lưu mới
- Likes Comments: mặc định False
- Likes comment: mặc định False
- Lương cơ bản: mặc định 0.0
- Kích hoạt Bảng chấm công tính lương: mặc định False
- Recruiter: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Người dùng yêu thích (gán thêm khi lưu mới), Tổng số nhân viên dự kiến, Số nhân viên hiện tại, Người phỏng vấn mở rộng, Chức danh Tối thiểu, SL Đề nghị Tuyển dụng, Kỹ năng Bắt buộc, Kỹ năng có thì tốt hơn, Số lượng yêu cầu tuyển dụng, Phê duyệt Chấm công

Khi bấm nút:
- Like/Comments: ghi Likes comment, Comments Count, Likes Count
- Share on LinkedIn: ghi Likes Comments

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(action_hr_job_applications)d | luôn hiện | - | - | có |
| Create | luôn hiện | - | Chuẩn Odoo | có |
| action_open_attachments | ẩn khi Số lượng tài liệu là 0 | - | Chuẩn Odoo | chưa lập |
| %(action_hr_job_sources)d | luôn hiện | - | - | có |
| action_view_functions | luôn hiện | - | Tùy chỉnh Xboss | có |
| Like/Comments | ẩn khi không Likes Comments | user | Tùy chỉnh Xboss | có |
| Share on LinkedIn | ẩn khi Update Key | user | Tùy chỉnh Xboss | có |
| Likes | ẩn khi không Likes comment | - | Tùy chỉnh Xboss | có |
| Comments | ẩn khi không Likes comment | - | Tùy chỉnh Xboss | có |
| View Posts | ẩn khi không Likes comment | - | Tùy chỉnh Xboss | có |
| Test Extra Survey | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Apply to contracts | ẩn khi không Phúc lợi hàng tháng | hr payroll user | Tùy chỉnh Xboss | có |
| %(action_view_recruitment_approval_from_job)d | luôn hiện | - | - | có |

#### Apply to contracts
- Kích hoạt: nút Apply to contracts trên Chức vụ
- Ai được chạy: hr payroll user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không Phúc lợi hàng tháng.
- Các bước xử lý:
  1. Hệ thống xác định danh sách mẫu phúc lợi hàng tháng được thiết lập trên Chức vụ.
  2. Hệ thống tìm tất cả các hợp đồng có liên kết với Chức vụ này.
  3. Với mỗi hợp đồng tìm thấy:
     - Xác định các phúc lợi hiện có trên hợp đồng mà thuộc danh sách mẫu của Chức vụ.
     - Xóa các phúc lợi hiện có trên hợp đồng không nằm trong danh sách mẫu của Chức vụ.
     - Cập nhật giá trị và liên kết của các phúc lộc hiện có cho khớp với thiết lập trên Chức vụ.
     - Thêm mới các phúc lợi mới từ Chức vụ vào hợp đồng nếu hợp đồng chưa có.
- Dữ liệu tự lấy: không có
- Kết quả: Phúc lợi hàng tháng của tất cả hợp đồng liên quan đến Chức vụ được thay đổi giống với Chức vụ; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa):
  - Đầu vào: Chức vụ thiết lập mẫu phúc lợi với số tiền 100.000 và 200.000; Hợp đồng hiện có phúc lợi 5.500.
  - Đầu ra: Phúc lợi hàng tháng của hợp đồng được cập nhật thành 100.000 và 200.000.

> **Quan trọng:** Hệ thống sẽ hiển thị thông báo xác nhận: "All the advantages of the related contracts that are not specified in this job position will be lost. Are you sure to proceed?" trước khi thực hiện.

#### Share on LinkedIn
- Kích hoạt: nút Share on LinkedIn trên Chức vụ
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: LinkedIn Access Credentials are empty.!\nPlease fill up in Auth Provider form.
- Các bước xử lý:
  1. Hệ thống kiểm tra thông tin xác thực trên biểu mẫu Auth Provider.
  2. Nếu thông tin xác thực trống, hệ thống báo lỗi "LinkedIn Access Credentials are empty.!\nPlease fill up in Auth Provider form."
  3. Nếu thông tin xác thực đầy đủ, hệ thống thiết lập trường Bình luận thành True.
  4. Hệ thống lấy Client ID từ thông tin xác thực.
  5. Hệ thống tạo đường dẫn chuyển hướng từ URL cơ sở của hệ thống.
  6. Hệ thống tạo tham số xác thực bao gồm loại phản hồi, Client ID, đường dẫn chuyển hướng, trạng thái và phạm vi quyền truy cập.
  7. Hệ thống mở cửa sổ trình duyệt để thực hiện xác thực với LinkedIn.
- Dữ liệu tự lấy: Bình luận lấy từ hệ thống
- Kết quả: Likes Comments thay đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Like/Comments
- Kích hoạt: nút Like/Comments trên Like/Comments
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống gửi yêu cầu đến LinkedIn để lấy tổng số lượt thích và bình luận.
  2. Hệ thống cập nhật số lượng lượt thích vào trường Likes Count.
  3. Hệ thống cập nhật tổng số bình luận vào trường Comments Count.
  4. Hệ thống lấy danh sách các bình luận từ LinkedIn.
  5. Hệ thống kiểm tra các bình luận chưa tồn tại trong hệ thống.
  6. Hệ thống tạo mới các bình luận mới vào hệ thống.
- Dữ liệu tự lấy: Comments Count, Likes Count, Likes comment lấy từ phản hồi của LinkedIn
- Kết quả: Likes comment chuyển thành True; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gọi hệ thống ngoài
- Hoàn tác: không hoàn tác được

#### View Posts
- Kích hoạt: nút View Posts trên bài viết
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có Likes comment
- Các bước xử lý:
  1. Hệ thống gửi yêu cầu đến LinkedIn để lấy thông tin hoạt động gần nhất của người dùng.
  2. Hệ thống lấy tên định danh hoạt động từ kết quả phản hồi của LinkedIn.
  3. Hệ thống mở trang web LinkedIn tại đường dẫn hoạt động gần nhất của người dùng trong cửa sổ hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở trang web bên ngoài; không sinh chứng từ; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Likes
- Kích hoạt: nút Likes trên Chức vụ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện hành vi chưa xác định [?]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Comments
- Kích hoạt: nút Comments trên Chức vụ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách bình luận của bài đăng được chia sẻ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem chức năng trên Chức vụ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các chức năng thuộc công việc hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create
- Kích hoạt: nút Create trên Chức vụ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống đóng cửa sổ hiện tại [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Test Extra Survey, action_open_attachments.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Chức danh Tối thiểu | "You should select only one rank for the same role. A rank that requires less skills is preferred." | [?] |
| Bấm nút Share on LinkedIn | "LinkedIn Access Credentials are empty.! Please fill up in Auth Provider form." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The name of the job position must be unique per department in company!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The expected number of new employees must be positive." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Trưởng phòng | Không sửa tay (tự tính hoặc tự lấy) |
| Allowed User Ids | Không sửa tay (tự tính hoặc tự lấy) |
| Update Key | Không sửa tay |
| Likes Count | Khóa khi luôn khóa trên một số màn hình |
| Comments Count | Khóa khi luôn khóa trên một số màn hình |
| Yêu cầu tuyển dụng | Không sửa tay |

Chứng từ chỉ cho phép thêm mới khi chưa có dữ liệu hoặc chưa xác định [?].
Chứng từ chỉ cho phép xóa khi chưa xác định [?].
Chứng từ chỉ cho phép xóa ở trạng thái chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Chức vụ, hệ thống thực hiện các hành động liên kết sau:

#### Cập nhật Phúc lợi của nhân viên trên hợp đồng
Khi cập nhật thông tin chức vụ, hệ thống tự động cập nhật các phúc lợi liên quan đến hợp đồng lao động.
- Hệ thống xác định các mẫu phúc lợi hiện có của chức vụ.
- Hệ thống tìm kiếm các hợp đồng gắn với chức vụ này.
- Hệ thống so sánh và cập nhật danh sách phúc lợi trên hợp đồng:
  - Xóa các phúc lợi không còn thuộc danh mục của chức vụ.
  - Cập nhật số lượng cho các phúc lợi hiện có.
  - Thêm mới các phúc lợi mới từ danh mục chức vụ vào hợp đồng.

#### Lấy tương tác từ LinkedIn
Hệ thống thực hiện lấy dữ liệu tương tác từ nền tảng LinkedIn.
- Hệ thống lấy tổng số lượt thích và bình luận từ bài đăng.
- Hệ thống cập nhật số lượng bình luận và lượt thích vào chức vụ.
- Hệ thống kiểm tra và tạo mới các bản ghi bình luận nếu chưa tồn tại.

#### Tạo khảo sát và đánh giá
Hệ thống hỗ trợ tạo các loại khảo sát liên quan đến chức vụ:
- Hệ thống tạo khảo sát mới khi thực hiện hành động khảo sát.
- Hệ thống tạo khảo sát đánh giá mới khi thực hiện hành động đánh giá.

#### Nguồn của ứng viên
Hệ thống cho phép tạo hoặc ghi dữ liệu vào Nguồn của ứng viên khi thực hiện hành động tạo mới.

Lưu ý: Các hành động liên quan đến việc tạo khảo sát và nguồn ứng viên chưa xác định [?] các điều kiện kích hoạt cụ thể và trạng thái chứng từ đi kèm.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr user | có | có | có | có |
| user | có | - | - | - |
| hr recruitment interviewer | có | - | - | - |
| user | có | - | - | - |
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm. Quy tắc lọc bản ghi cho phép người dùng chỉ thấy dữ liệu của công ty đang chọn vì mẫu dữ liệu có trường công ty và quy tắc lọc theo công ty. Các nhóm người dùng khác nhau có quyền truy cập khác nhau:
- Nhóm quản trị nhân sự có quyền Đọc, Ghi, Tạo, Xóa.
- Nhóm quản lý tuyển dụng có quyền Đọc, Ghi, Tạo.
- Nhóm người dùng tuyển dụng và người phỏng vấn chỉ có quyền Đọc.
Các nút Like/Comments, Share on LinkedIn, Apply to contracts bị ẩn với các nhóm không có quyền tương ứng. Hệ thống hỗ trợ các chức năng vượt phân quyền cho các tác vụ Tạo, Ghi, và các chức năng liên quan đến địa chỉ và tuyển dụng. Các quyền cụ thể cho từng vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Nhân viên | Danh sách dòng con của chứng từ | Nhân viên |
| Đơn ứng tuyển | Danh sách dòng con của chứng từ | Ứng viên |
| Tài liệu | Danh sách dòng con của chứng từ | tệp đính kèm |
| Chức danh bắt buộc | Danh sách dòng con của chứng từ | Dòng xếp hạng công việc nhân sự |
| Chức năng | Danh sách dòng con của chứng từ | Chức năng theo chức vụ |
| Yêu cầu tuyển dụng | Danh sách dòng con của chứng từ | Yêu cầu tuyển dụng |
| Phúc lợi hàng tháng | Danh sách dòng con của chứng từ | Phúc lợi của nhân viên trên vị trí công việc |
| Yêu cầu tuyển dụng | Danh sách dòng con của chứng từ | Đề nghị Phê duyệt |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-011 | Hệ thống sử dụng tham chiếu cứng đến cấu hình nhà cung cấp LinkedIn để lấy mã định danh khách hàng và bí mật. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi thay đổi cấu hình hoặc nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình đặc thù cho tính năng chia sẻ lên LinkedIn. |
| HT-NS-012 | Hệ thống sử dụng quyền hệ thống để tìm kiếm yêu cầu tuyển dụng có trạng thái đã chấp nhận và liên quan đến vị trí công việc hiện tại nhằm kích hoạt quy trình làm việc. | Việc sử dụng quyền hệ thống đảm bảo hệ thống tìm thấy dữ liệu mà không bị hạn chế bởi quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-013 | Trường Vai trò liên quan không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và ràng buộc dữ liệu. |
| HT-NS-014 | Trường Related Levels không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được dùng để tính toán và kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và ràng buộc dữ liệu. |
| HT-NS-015 | Trường Yêu cầu tuyển dụng chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy danh sách yêu cầu tuyển dụng trực tiếp từ hồ sơ công việc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán số lượng tuyển dụng và xử lý logic nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_job.md](../../_tech/nhan_su_luong/hr_job.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
