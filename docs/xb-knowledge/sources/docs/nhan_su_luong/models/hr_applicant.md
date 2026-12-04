---
title: Ứng viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.applicant
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Ứng viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các hồ sơ ứng tuyển
- [Ai thao tác](#phân-quyền): Officer: Manage all applicants
- [Quy trình](#quy-trình): Trạng thái của Ứng viên được quản lý qua các trạng thái: Xám, Xanh lá, Đỏ.
- [Trường và công thức chính](#công-thức-tính): Kho trạng thái ứng dụng, ID phê duyệt, Thời gian khả dụng, Tiền tệ công ty, Loại HĐLĐ, Ngày nhận việc, Bộ phận, Số lượng tài liệu, Lương đề xuất đang vượt mức, Có đánh giá cần làm, Vị trí ứng tuyển, Giờ nhận việc
- [Nút chính](#nút-bấm-và-chức-năng): Create Employee, Refuse, Restore, Xem nhân viên, Gửi email đơn ứng tuyển, Tạo cuộc họp, Send Interview, In khảo sát, Xem hợp đồng đề xuất, Xem đề xuất lương, create_employee_from_applicant, Generate Offer, Digitize document, action_send_ai_extract, Send Assessment, In khảo sát đánh giá, Create Contract, Create Reclassify, Choose Employee Back To Work, Xem danh sách tài liệu ứng viên, Xem nhân viên thuyên chuyển, Mở trình duyệt kế hoạch nhân viên, Send email manually, Báo cáo thông tin ứng viên mã QR, Assess, Print, Send Applications Email, Send AI Extract, Open Employee Plan Wizard, Open Applicant Document List, View Employee Reclassify, Print Survey, Print Assessment Survey, Take Assessment Survey
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Recruitment

## Hỏi đáp nhanh

#### Ứng viên: Tại sao không thể nhấn nút Create Contract?
Cách hỏi khác: Lỗi không tạo được hợp đồng; Điều kiện tạo hợp đồng
Hệ thống yêu cầu hồ sơ chưa là Nhân viên, chưa là nội bộ và chưa có Ngày thuê để thực hiện hành động này. Xem mục Tạo hợp đồng.

#### Ứng viên: Làm thế nào để gửi thư mời phỏng vấn cho ứng viên?
Cách hỏi khác: Gửi thư mời phỏng vấn; Cách gửi thư mời
Nhấn nút Send Interview khi hồ sơ chưa ở trạng thái Đang hoạt động hoặc chưa có Khảo sát. Hệ thống cập nhật trường Liên hệ và gửi thư mời phỏng vấn cho ứng viên. Xem mục Gửi thư mời phỏng vấn.

#### Ứng viên: Làm thế nào để gửi mẫu đánh giá cho ứng viên?
Cách hỏi khác: Gửi đánh giá; Gửi mẫu đánh giá
Nhấn nút Send Assessment khi hồ sơ chưa ở trạng thái Đang hoạt động hoặc chưa có Mẫu đánh giá ứng viên. Xem mục Gửi đánh giá.

#### Ứng viên: Làm thế nào để gửi email cho ứng viên bằng tay?
Cách hỏi khác: Gửi email thủ công; Gửi mail thủ công
Nhấn nút Send email manually khi hệ thống đang ở chế độ Tự động gửi mail. Xem mục Gửi email thủ công.

#### Ứng viên: Làm thế nào để tạo lại phân loại cho ứng viên?
Cách hỏi khác: Tạo lại phân loại; Reclassify ứng viên
Nhấn nút Create Reclassify khi hồ sơ chưa là Nhân viên, chưa là nội bộ và chưa ở trạng thái Đang hoạt động. Xem mục Tạo lại phân loại.

#### Ứng viên: Làm thế nào để chọn nhân viên quay lại làm việc?
Cách hỏi khác: Chọn nhân viên quay lại làm việc; Cho nhân viên quay lại làm việc
Nhấn nút Choose Employee Back To Work khi hồ sơ là nội bộ hoặc là Nhân viên. Hệ thống cập nhật trạng thái quay lại làm việc. Xem mục Chọn nhân viên quay lại làm việc.

#### Ứng viên: Làm thế nào để tạo đề xuất lương cho ứng viên?
Cách hỏi khác: Tạo đề xuất lương; Generate Offer
Nhấn nút Generate Offer khi hồ sơ chưa ở trạng thái Đang hoạt động. Xem mục Tạo đề xuất lương.

#### Ứng viên: Làm thế nào để xem danh sách hợp đồng đề xuất?
Cách hỏi khác: Xem hợp đồng đề xuất; Xem danh sách hợp đồng
Nhấn nút Show Proposed Contracts khi Số hợp đồng đề xuất là 0. Hệ thống hiển thị danh sách hợp đồng đề xuất. Xem mục Xem hợp đồng đề xuất.

#### Ứng viên: Trường Tiền tệ công ty lấy dữ liệu từ đâu?
Cách hỏi khác: Tiền tệ công ty tự động lấy từ đâu?
Xem mục Công thức tính.
Hệ thống kiểm tra sự tồn tại của Công ty trước khi xác định.
Nếu không có Công ty, Tiền tệ công ty lấy từ Tiền tệ của công ty hiện tại của người dùng.
Nếu có Công ty, Tiền tệ công ty lấy từ Tiền tệ của Công ty đó.
Ví dụ: Ứng viên không chọn Công ty, người dùng đang đăng nhập thuộc công ty sử dụng VND, Tiền tệ công ty là VND.

#### Ứng viên: Làm thế nào để biết ứng viên có đánh giá nào cần làm không?
Cách hỏi khác: Có đánh giá cần làm tính như thế nào?
Xem mục Công thức tính.
Trường Có đánh giá cần làm là True nếu có bản ghi trong Kết quả đánh giá mà trạng thái khác 'done' và có thể thực hiện đánh giá.
Ví dụ: Ứng viên có 1 bản ghi đánh giá đang ở trạng thái 'đang thực hiện', Có đánh giá cần làm là True.

#### Ứng viên: Trường Lương đề xuất đang vượt mức được tính thế nào?
Cách hỏi khác: Làm sao biết lương đề xuất vượt mức?
Xem mục Công thức tính.
Trường này là True nếu Mức lương Đề xuất lớn hơn Mức lương tối đa của Yêu cầu tuyển dụng.
Chỉ tính toán khi có Mức lương Đề xuất và Mức lương tối đa của Yêu cầu tuyển dụng.
Ví dụ: Mức lương Đề xuất là 20 triệu, Mức lương tối đa của Yêu cầu tuyển dụng là 15 triệu, Lương đề xuất đang vượt mức là True.

#### Ứng viên: Số lượng tài liệu được lấy từ đâu?
Cách hỏi khác: Trường Số lượng tài liệu lấy từ đâu?
Xem mục Công thức tính.
Số lượng tài liệu bằng với Số lượng bản ghi trong danh sách Tài liệu.
Nếu không có tài liệu nào, giá trị là 0.
Ví dụ: Ứng viên có 3 bản ghi trong mục Tài liệu, Số lượng tài liệu là 3.

#### Ứng viên: Ai có quyền tạo nhân viên từ hồ sơ ứng tuyển?
Cách hỏi khác: Ai được phép nhấn nút Create Employee?
Xem mục Quy trình.
Người dùng có quyền Officer: Manage all applicants được phép thực hiện.
Điều kiện thực hiện là hồ sơ chưa có Nhân viên hoặc chưa có Đang hoạt động hoặc chưa có Ngày thuê.
Chưa đủ dữ liệu trong tài liệu.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Recruitment ‣ Applications ‣ All Applications để quản lý các hồ sơ ứng tuyển.

Hệ thống yêu cầu khai báo các trường sau trước khi sử dụng:
*   Tiêu đề / Hồ sơ ứng tuyển
*   Trạng thái kanban

Các danh mục cần chọn bao gồm:
*   Liên hệ
*   Giai đoạn
*   Giai đoạn gần nhất
*   Công ty
*   Recruiter
*   Vị trí ứng tuyển
*   Bằng Cấp
*   Bộ phận
*   Nhân viên
*   Lý do từ chối
*   Phương tiện
*   Nguồn
*   Khảo sát
*   Quốc tịch
*   Hợp đồng
*   Loại HĐTV
*   Quản lý
*   Thời gian làm việc
*   Địa điểm làm việc
*   Dân tộc
*   Tôn giáo
*   Yêu cầu tuyển dụng
*   Mẫu đánh giá ứng viên
*   Currency

Không có thông tin về tham số cần bật và cách cấp số chứng từ.

## Quy trình

Trạng thái của Ứng viên được quản lý qua các trạng thái: Xám, Xanh lá, Đỏ.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Create Employee | Officer: Manage all applicants | Không Nhân viên hoặc không Đang hoạt động hoặc không Ngày thuê |
| - | - | Refuse | - | Không Đang hoạt động |
| - | - | Restore | - | Đang hoạt động |
| - | - | Xem nhân viên | hr user | Không (Nhân viên hoặc Nhân viên hiện tại) |
| - | - | Gửi email đơn ứng tuyển | - | Số lượng đơn ứng tuyển là 0 |
| - | - | Tạo cuộc họp | - | Theo điều kiện trên màn hình |
| - | - | Send Interview | - | Không Đang hoạt động hoặc không Khảo sát |
| - | - | In khảo sát | - | Không Khảo sát hoặc không Phản hồi |
| - | - | Xem hợp đồng đề xuất | Officer: Manage all applicants | Số hợp đồng đề xuất là 0 |
| - | - | Xem đề xuất lương | Officer: Manage all applicants | Số đề xuất lương là 0 |
| - | - | create_employee_from_applicant | - | Luôn |
| - | - | Generate Offer | Officer: Manage all applicants | Không Đang hoạt động |
| - | - | Digitize document | - | Theo điều kiện trên màn hình |
| - | - | action_send_ai_extract | - | Luôn |
| - | - | Send Assessment | - | Không Đang hoạt động hoặc không Mẫu đánh giá ứng viên |
| - | - | In khảo sát đánh giá | - | Không Mẫu đánh giá ứng viên hoặc không Kết quả đánh giá |
| - | - | Create Contract | Officer: Manage all applicants | Không Nhân viên hoặc Là nội bộ hoặc không Đang hoạt động hoặc không Ngày thuê |
| - | - | Create Reclassify | - | Không Nhân viên hoặc không Là nội bộ hoặc không Đang hoạt động |
| - | - | Choose Employee Back To Work | - | Là nội bộ hoặc Nhân viên |
| - | - | Xem danh sách tài liệu ứng viên | - | Theo điều kiện trên màn hình |
| - | - | Xem nhân viên thuyên chuyển | - | Không Số lượng thuyên chuyển |
| - | - | Mở trình duyệt kế hoạch nhân viên | hr user | Không Nhân viên hoặc Là nội bộ |
| - | - | Send email manually | - | Tự động gửi mail |
| - | - | Báo cáo thông tin ứng viên mã QR | - | Luôn |
| - | - | Assess | - | Theo điều kiện trên màn hình |
| - | - | Print | - | Theo điều kiện trên màn hình |
| - | - | action_take_assessment_survey | - | Không Có đánh giá cần làm hoặc không Kết quả đánh giá |

> **Lưu ý:** Một số nút có điều kiện hiển thị là "theo điều kiện trên màn hình" nên trạng thái cụ thể chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới nhân viên từ ứng viên
1. Nhấn nút Create Employee khi hồ sơ ứng tuyển chưa có trạng thái Nhân viên hoặc chưa có Ngày thuê.
2. Hệ thống cập nhật trường Liên hệ.
Kết quả: Hồ sơ ứng tuyển được chuyển đổi thành nhân viên.

### Tạo hợp đồng
1. Nhấn nút Create Contract khi hồ sơ chưa là Nhân viên, chưa là nội bộ và chưa có Ngày thuê.
2. Hệ thống hiển thị cảnh báo: "This action will create a contract for this applicant and cannot be undone. Please consider carefully before proceeding."
Kết quả: Tạo hợp đồng cho ứng viên.

### Gửi thư mời phỏng vấn
1. Nhấn nút Send Interview khi hồ sơ chưa ở trạng thái Đang hoạt động hoặc chưa có Khảo sát.
2. Hệ thống cập nhật trường Liên hệ.
Kết quả: Gửi thư mời phỏng vấn cho ứng viên.

### Gửi đánh giá
1. Nhấn nút Send Assessment khi hồ sơ chưa ở trạng thái Đang hoạt động hoặc chưa có Mẫu đánh giá ứng viên.
Kết quả: Gửi mẫu đánh giá cho ứng viên.

### Thực hiện đánh giá
1. Nhấn nút Assess theo điều kiện trên màn hình.
Kết quả: Cập nhật kết quả đánh giá.

### Thực hiện khảo sát
1. Nhấn nút Take Assessment Survey khi chưa có đánh giá cần làm hoặc chưa có Kết quả đánh giá.
Kết quả: Thực hiện khảo sát ứng viên.

### Gửi email thủ công
1. Nhấn nút Send email manually khi hệ thống đang ở chế độ Tự động gửi mail.
Kết quả: Gửi email cho ứng viên.

### Tạo lại phân loại
1. Nhấn nút Create Reclassify khi hồ sơ chưa là Nhân viên, chưa là nội bộ và chưa ở trạng thái Đang hoạt động.
Kết quả: Tạo lại phân loại cho ứng viên.

### Chọn nhân viên quay lại làm việc
1. Nhấn nút Choose Employee Back To Work khi hồ sơ là nội bộ hoặc là Nhân viên.
Kết quả: Cập nhật trạng thái quay lại làm việc.

### Tạo đề xuất lương
1. Nhấn nút Generate Offer khi hồ sơ chưa ở trạng thái Đang hoạt động.
Kết quả: Tạo đề xuất lương cho ứng viên.

### Xem hợp đồng đề xuất
1. Nhấn nút Show Proposed Contracts khi Số hợp đồng đề xuất là 0.
Kết quả: Hiển thị danh sách hợp đồng đề xuất.

### Xem đề xuất lương
1. Nhấn nút Show Offers khi Số đề xuất lương là 0.
Kết quả: Hiển thị danh sách đề xuất lương.

### In ấn và số hóa
1. Nhấn nút Print Survey khi Số lượng đơn ứng tuyển là 0 để in khảo sát.
2. Nhấn nút Print Assessment Survey khi chưa có Mẫu đánh giá ứng viên hoặc chưa có Kết quả đánh giá để in khảo sát đánh giá.
3. Nhấn nút Print theo điều kiện trên màn hình để in chung.
4. Nhấn nút Digitize document theo điều kiện trên màn hình để số hóa tài liệu.

### Gửi email ứng tuyển
1. Nhấn nút Send Applications Email khi Số lượng đơn ứng tuyển là 0.
Kết quả: Gửi email liên quan đến đơn ứng tuyển.

### Gửi đánh giá bằng AI
1. Nhấn nút Send AI Extract để gửi yêu cầu trích xuất bằng AI.
Kết quả: Hệ thống thực hiện trích xuất dữ liệu bằng AI.

### Lập kế hoạch nhân sự
1. Nhấn nút Open Employee Plan Wizard khi hồ sơ chưa là Nhân viên hoặc là nội bộ.
Kết quả: Mở trình hướng dẫn lập kế hoạch nhân sự.

### Xem danh sách tài liệu ứng viên
1. Nhấn nút Open Applicant Document List theo điều kiện trên màn hình.
Kết quả: Hiển thị danh sách tài liệu của ứng viên.

### Xem danh sách thuyên chuyển
1. Nhấn nút View Employee Reclassify khi chưa có Số lượng thuyên chuyển.
Kết quả: Hiển thị danh sách thuyên chuyển.

### Đảo hoặc điều chỉnh trạng thái
1. Nhấn nút Refuse khi hồ sơ chưa ở trạng thái Đang hoạt động.
2. Nhấn nút Restore khi hồ sơ đang ở trạng thái Đang hoạt động.
Kết quả: Cập nhật trạng thái hồ sơ ứng tuyển.

> **Lưu ý:** Các nút **Open Employee**, **Make Meeting**, **Show Proposed Contracts**, **Show Offers**, **Open Applicant Document List**, **Open Employee Plan Wizard**, **View Employee Reclassify**, **Print Survey**, **Print Assessment Survey**, **Take Assessment Survey**, **Send AI Extract**, **Send Applications Email** và **Make Meeting** có điều kiện hiển thị hoặc kết quả chưa xác định [?].

## Kịch bản minh họa

Kịch bản này mô tả quá trình hệ thống tự động chuyển đổi một ứng viên đã trúng tuyển thành bản ghi Nhân viên và thiết lập các thông tin liên quan.

Các bước thực hiện:
1. Người dùng nhấn nút Create Employee trên bản ghi Ứng viên.
2. Hệ thống kiểm tra quyền của người thực hiện và điều kiện: Ứng viên chưa có thông tin Nhân viên, hoặc không Đang hoạt động, hoặc không có Ngày thuê. Nếu thiếu thông tin, hệ thống báo lỗi "Please provide an applicant name."
3. Hệ thống xác định người dùng cho ứng viên (nếu là ứng viên công trường thì lấy từ tài khoản ứng viên hiện có hoặc tạo mới từ số điện thoại).
4. Hệ thống nâng cấp quyền người dùng này thành nhân viên.
5. Hệ thống tạo bản ghi Nhân viên với các thông tin từ Ứng viên:
    - Các kỹ năng được cập nhật ngôn ngữ, trình độ, ghi chú.
    - Các dòng sơ yếu lý lịch được cập nhật thông tin đối tác.
    - Nếu ứng viên là nhân viên công trường, trường là công trường được đặt là đúng.
6. Hệ thống gán người dùng vừa xác định cho bản ghi Nhân viên mới.
7. Hệ thống cập nhật các bản ghi liên quan (người thân, tài liệu) sang Nhân viên mới.
8. Hệ thống tạo tài khoản ngân hàng cho ứng viên từ danh sách cấu hình.
9. Hệ thống gửi email thông báo cho ứng viên nếu có email.

Kết quả:
- Liên hệ được cập nhật.
- Sinh bản ghi Nhân viên ở trạng thái Xám.
- Hệ thống tạo các chứng từ ngân hàng dựa trên cấu hình từ các trường thông tin ngân hàng của Ứng viên [Code].
- Bút toán Nợ/Có được tạo theo trường cấu hình.
- Hệ thống gửi email cho ứng viên và ghi nhật ký hoạt động (chatter).

Số liệu minh họa:
- Ứng viên có thông tin ngân hàng được cấu hình là tài khoản lương.
- Hệ thống tự động tạo tài khoản ngân hàng dựa trên cấu hình này.

### Kịch bản lập lịch phỏng vấn

Kịch bản này mô tả cách hệ thống hỗ trợ tạo cuộc hẹn phỏng vấn và thiết lập các thông tin mặc định cho ứng viên.

Các bước thực hiện:
1. Người dùng nhấn nút Tạo cuộc hẹn trên bản ghi Ứng viên.
2. Hệ thống kiểm tra điều kiện: Tên liên hệ phải được định nghĩa. Nếu thiếu, hệ thống báo lỗi "You must define a Contact Name for this applicant."
3. Hệ thống kiểm tra nếu chưa có Liên hệ, hệ thống sẽ tạo mới Liên hệ với tên lấy từ Tên liên hệ và email lấy từ Email gửi đến.
4. Hệ thống xác định danh sách đối tác tham gia dựa trên quản lý bộ phận, người dùng hiện tại và các người phỏng vấn.
5. Hệ thống xác định thời gian bắt đầu cuộc hẹn:
    - Lấy từ Vòng phỏng vấn 2.
    - Nếu đã có cuộc hẹn trùng với thời gian Vòng phỏng vấn 2, hệ thống lấy từ Vòng phỏng vấn 3.
6. Hệ thống thiết lập các thông tin mặc định cho cuộc hẹn bao gồm:
    - Cho phép tạo mới.
    - Ứng viên mặc định.
    - Đối tác mặc định.
    - Người dùng mặc định.
    - Tên mặc định.
    - Danh mục mặc định.
    - Địa điểm cuộc hẹn trực tuyến mặc định (lấy từ Liên kết phỏng vấn trực tuyến 2 hoặc Liên kết phỏng vấn trực tuyến 1).
    - Đánh dấu khảo sát chuẩn bị ứng viên.
    - Thời gian bắt đầu.
    - Các tệp đính kèm.
7. Nếu có công việc và khảo sát đánh giá, hệ thống thiết lập:
    - Gửi khảo sát đánh giá sau sự kiện.
    - Xác định người chịu trách nhiệm đánh giá là các đối tác mặc định trừ đi đối tác của ứng viên.
8. Hệ thống mở giao diện lịch để tạo cuộc hẹn.

Kết quả:
- Mở giao diện lịch với các trường mặc định được thiết lập theo cấu hình.
- Bút toán Nợ/Có được tạo theo trường cấu hình.

Số liệu minh họa:
- Vòng phỏng vấn 2 có thời gian là 09:00.
- Liên kết phỏng vấn trực tuyến 1 là "Link A".
- Hệ thống tự động lấy thời gian 09:00 và địa điểm "Link A" để thiết lập cho cuộc hẹn.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (172 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề / Hồ sơ ứng tuyển | Subject / Application | Tiêu đề cho các ứng tuyển gửi qua email. | Chuẩn Odoo |
| Đang hoạt động | Active | Ẩn hoặc hiện hồ sơ ứng tuyển. | Chuẩn Odoo |
| Mô tả | Description | - | Chuẩn Odoo |
| Email | Email | Liên hệ qua email. | Chuẩn Odoo |
| Email chuẩn hóa | Email Normalized | - | Chuẩn Odoo |
| Liên hệ | Contact | Liên hệ của ứng viên. | Chuẩn Odoo |
| Giai đoạn | Stage | Giai đoạn hiện tại của ứng viên. | Chuẩn Odoo |
| Giai đoạn gần nhất | Last Stage | Giai đoạn trước khi chuyển sang giai đoạn hiện tại. | Chuẩn Odoo |
| Thẻ | Tags | - | Chuẩn Odoo |
| Công ty | Company | Công ty tuyển dụng. | Chuẩn Odoo |
| Recruiter | Recruiter | Người phụ trách tuyển dụng. | Chuẩn Odoo |
| Ngày thuê | Hire Date | Ngày hoàn tất tuyển dụng. | Chuẩn Odoo |
| Cập nhật giai đoạn lần cuối | Last Stage Update | Thời điểm cập nhật giai đoạn gần nhất. | Chuẩn Odoo |
| Đánh giá | Evaluation | - | Chuẩn bị ghi đè |
| Vị trí ứng tuyển | Applied Job | Vị trí ứng tuyển. | Chuẩn bị ghi đè |
| Mức lương Đề xuất Thêm | Proposed Salary Extra | Các quyền lợi bổ sung do công ty đề xuất. | Chuẩn Odoo |
| Mức lương Mong đợi Thêm | Expected Salary Extra | Salary Expected by Applicant, extra advantages | Chuẩn Odoo |
| Mức lương Đề xuất | Proposed Salary | Mức lương công ty đề xuất. | Chuẩn Odoo |
| Mức lương mong đợi | Expected Salary | Mức lương ứng viên mong đợi. | Chuẩn Odoo |
| Ngày hiệu lực | Availability | Ngày ứng viên có thể bắt đầu làm việc. | Chuẩn bị ghi đè |
| Tên Ứng viên | Applicant's Name | Tên của ứng viên. | Chuẩn Odoo |
| Điện thoại | Phone | Số điện thoại liên hệ. | Chuẩn Odoo |
| Số điện thoại đã xác nhận | Sanitized Phone Number | Số điện thoại đã được xác nhận. | Chuẩn Odoo |
| Di động | Mobile | Số di động liên hệ. | Chuẩn Odoo |
| Số di động đã xác nhận | Sanitized Mobile Number | Số di động đã được xác nhận. | Chuẩn Odoo |
| Bằng Cấp | Degree | Bằng cấp của ứng viên. | Chuẩn Odoo |
| Bộ phận | Department | Bộ phận tuyển dụng. | Chuẩn Odoo |
| Mã màu | Color Index | - | Chuẩn Odoo |
| Nhân viên | Employee | Nhân viên tương ứng với ứng viên. | Chuẩn bị ghi đè |
| Nhân viên hiện tại | Employee Active | Trạng thái hoạt động của nhân viên. | Chuẩn Odoo |
| Email người dùng | User Email | - | Chuẩn Odoo |
| Số lượng đính kèm | Number of Attachments | Số lượng tệp đính kèm. | Chuẩn Odoo |
| Tên nhân viên | Employee Name | Tên của nhân viên. | Chuẩn Odoo |
| Tệp đính kèm | Attachments | Danh sách các tệp đính kèm. | Chuẩn Odoo |
| Trạng thái kanban | Kanban State | - | Chuẩn Odoo |
| Kanban bị khóa | Kanban Blocked | - | Chuẩn Odoo |
| Kanban hợp lệ | Kanban Valid | - | Chuẩn Odoo |
| Kanban đang diễn ra | Kanban Ongoing | - | Chuẩn Odoo |
| Số lượng đơn ứng tuyển | Application Count | Số lượng đơn ứng tuyển trùng thông tin liên hệ. | Chuẩn Odoo |
| Lý do từ chối | Refuse Reason | Lý do từ chối ứng viên. | Chuẩn Odoo |
| Cuộc họp | Meetings | Lưu danh sách các cuộc họp. | Chuẩn Odoo |
| Chữ hiển thị cuộc gặp | Meeting Display Text | Hiển thị nội dung cuộc gặp. | Chuẩn Odoo |
| Ngày hiển thị cuộc gặp | Meeting Display Date | Hiển thị ngày diễn ra cuộc gặp. | Chuẩn Odoo |
| Phương tiện | Medium Id | Chọn phương tiện liên lạc. | Chuẩn Odoo |
| Nguồn | Source Id | Xác định nguồn ứng viên. | Chuẩn Odoo |
| Người phỏng vấn | Interviewers | Chọn danh sách người phỏng vấn. | Chuẩn Odoo |
| Hồ sơ LinkedIn | LinkedIn Profile | Lưu trữ đường dẫn hồ sơ LinkedIn. | Chuẩn Odoo |
| Trạng thái hồ sơ ứng viên | Application Status | Theo dõi trạng thái hồ sơ ứng viên. | Chuẩn Odoo |
| Thuộc tính | Properties | Lưu trữ các thuộc tính ứng viên. | Chuẩn bị ghi đè |
| Các kĩ năng | Skills | Ghi nhận danh sách kỹ năng ứng viên. | Chuẩn Odoo |
| Là người phỏng vấn | Is Interviewer | Xác định người dùng có phải người phỏng vấn. | Chuẩn Odoo |
| Khảo sát | Survey | Liên kết với khảo sát ứng viên. | Chuẩn Odoo |
| Phản hồi | Responses | Lưu danh sách các phản hồi. | Chuẩn Odoo |
| Đề xuất lương | Salary Offer Ids | Lưu danh sách các đề xuất lương. | Tùy chỉnh Xboss |
| Số đề xuất lương | Salary Offers Count | Hiển thị số lượng đề xuất lương. | Tùy chỉnh Xboss |
| Hợp đồng đề xuất | Proposed Contracts | Chọn danh sách hợp đồng đề xuất. | Tùy chỉnh Xboss |
| Số hợp đồng đề xuất | Proposed Contracts Count | Hiển thị số lượng hợp đồng đề xuất. | Tùy chỉnh Xboss |
| Kinh nghiệm | Experience | Ghi nhận số năm kinh nghiệm. | Tùy chỉnh Xboss |
| Quốc tịch | Nationality (Country) | Chọn quốc gia của ứng viên. | Tùy chỉnh Xboss |
| Giới tính | Gender | Chọn giới tính ứng viên. | Tùy chỉnh Xboss |
| Tình Trạng Hôn Nhân | Marital Status | Chọn tình trạng hôn nhân. | Tùy chỉnh Xboss |
| Ngày sinh | Birth Date | Ghi nhận ngày sinh ứng viên. | Tùy chỉnh Xboss |
| Hợp đồng | Contract | Liên kết với hợp đồng lao động. | Tùy chỉnh Xboss |
| Loại HĐTV | Probation contract type | Chọn loại hợp đồng thử việc. | Tùy chỉnh Xboss |
| Phần trăm Lương thử việc | Probation Rate | Ghi nhận phần trăm lương thử việc. | Tùy chỉnh Xboss |
| Quản lý | Manager | Xác định người quản lý trực tiếp. | Tùy chỉnh Xboss |
| Thời gian làm việc | Working Schedule | Chọn lịch làm việc của nhân viên. | Tùy chỉnh Xboss |
| Địa điểm làm việc | Work Location | Chọn địa điểm làm việc. | Tùy chỉnh Xboss |
| Dân tộc | Ethnic | Chọn dân tộc của ứng viên. | Tùy chỉnh Xboss |
| Tôn giáo | Religion | Chọn tôn giáo của ứng viên. | Tùy chỉnh Xboss |
| Nơi sinh | Place of Birth | Ghi nhận nơi sinh của ứng viên. | Tùy chỉnh Xboss |
| Số CCCD | Identification No. | Nhập số CCCD của ứng viên. | Tùy chỉnh Xboss |
| Ngày cấp (CCCD) | Identification Date | Nhập ngày cấp CCCD. | Tùy chỉnh Xboss |
| Ngày hết hạn (CCCD) | Identification Expiration Date | Nhập ngày hết hạn CCCD. | Tùy chỉnh Xboss |
| Nơi cấp (CCCD) | Identification Place | Nhập nơi cấp CCCD. | Tùy chỉnh Xboss |
| Số lượng con | Number of Children | Ghi nhận số lượng con. | Tùy chỉnh Xboss |
| Yêu cầu tuyển dụng | Recruitment Request | Liên kết với yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Kho trạng thái ứng dụng | Application Status Store | Lưu trữ kho trạng thái ứng dụng. | Tùy chỉnh Xboss |
| Address | Address | Ghi nhận địa chỉ của ứng viên. | Tùy chỉnh Xboss |
| Các mục sơ yếu lý lịch | Resumé lines | Lưu danh sách các mục sơ yếu lý lịch. | Tùy chỉnh Xboss |
| Mẫu đánh giá ứng viên | Assessment Template | Chọn mẫu đánh giá cho ứng viên. | Tùy chỉnh Xboss |
| Kết quả đánh giá | Assessment Responses | Lưu trữ kết quả đánh giá ứng viên. | Tùy chỉnh Xboss |
| Yêu cầu tuyển dụng | Recruitment Request | Liên kết với yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Phúc lợi hàng tháng | Monthly Advantages | Ghi nhận phúc lợi hàng tháng của ứng viên. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn đơn vị tiền tệ của công ty. | Tùy chỉnh Xboss |
| Tổng phúc lợi | Total Advantages | Tính tổng phúc lợi của ứng viên. | Tùy chỉnh Xboss |
| Tổng thu nhập | Total Income | Tính tổng thu nhập bao gồm lương và phúc lợi. | Tùy chỉnh Xboss |
| Là nội bộ | Is Internal | Xác định ứng viên là nhân viên nội bộ. | Tùy chỉnh Xboss |
| Là phê duyệt quản lý nôi bộ | Is Internal Manager Process | Xác định quy trình phê duyệt quản lý nội bộ. | Tùy chỉnh Xboss |
| Cấp bậc | Level | Chọn cấp bậc của ứng viên. | Tùy chỉnh Xboss |
| Tình Trạng Thay Đổi | Status for change | - | Tùy chỉnh Xboss |
| Ngành | Major | Chọn ngành học của ứng viên. | Tùy chỉnh Xboss |
| Phỏng vấn sơ loại | Interview Round 1 | Ghi nhận thời gian phỏng vấn sơ loại. | Tùy chỉnh Xboss |
| PV chuyên môn 1 | Interview Round 2 | Ghi nhận thời gian phỏng vấn chuyên môn 1. | Tùy chỉnh Xboss |
| PV chuyên môn 2 | Interview Round 3 | Ghi nhận thời gian phỏng vấn chuyên môn 2. | Tùy chỉnh Xboss |
| Phỏng vấn trực tuyến | Interview Online | Xác định hình thức phỏng vấn trực duyệt. | Tùy chỉnh Xboss |
| Link phỏng vấn online vòng 1 | Online interview link 1 | Lưu trữ đường dẫn phỏng vấn trực tuyến vòng 1. | Tùy chỉnh Xboss |
| Link phỏng vấn online vòng 2 | Online interview link 2 | Lưu trữ đường dẫn phỏng vấn trực tuyến vòng 2. | Tùy chỉnh Xboss |
| Ngày nhận việc | Date receive job | Ghi nhận ngày nhận việc. | Tùy chỉnh Xboss |
| Lý do đề xuất lại lương | Reason propose salary again | Lưu lý do đề xuất lại mức lương. | Tùy chỉnh Xboss |
| Người giới thiệu | Recommender | Ghi nhận người giới thiệu ứng viên. | Tùy chỉnh Xboss |
| Mã truy cập (token) | Access Token | Lưu mã truy cập hệ thống. | Tùy chỉnh Xboss |
| Link điền thông tin ứng viên | Link Form Applicant | - | Tùy chỉnh Xboss |
| Mức lương chấp nhận | Acceptable Expected Salary | Ghi nhận mức lương ứng viên mong muốn. | Tùy chỉnh Xboss |
| Loại HĐLĐ | Contract type | Chọn loại hợp đồng lao động. | Tùy chỉnh Xboss |
| Kỹ năng vi tính | Skills Computer | Lưu trữ kỹ năng vi tính của ứng viên. | Tùy chỉnh Xboss |
| Kỹ năng ngoại ngữ | Skills Language | Lưu trữ kỹ năng ngoại ngữ của ứng viên. | Tùy chỉnh Xboss |
| Lý lịch kinh nghiệm | Resume Experience lines | Lưu trữ kinh nghiệm làm việc của ứng viên. | Tùy chỉnh Xboss |
| Lý lịch các dự án | Resume Project lines | Lưu trữ các dự án ứng viên đã tham gia. | Tùy chỉnh Xboss |
| Lý lịch giáo dục | Resume Education lines | Lưu trữ quá trình học tập của ứng viên. | Tùy chỉnh Xboss |
| Lý lịch các chứng chỉ | Resume Certificate lines | Lưu trữ các chứng chỉ ứng viên đạt được. | Tùy chỉnh Xboss |
| Quốc gia (địa chỉ thường trú) | Permanent Country | Chọn quốc gia cư trú thường trú. | Tùy chỉnh Xboss |
| Tỉnh (địa chỉ thường trú) | Permanent State | Chọn tỉnh thành cư trú thường trú. | Tùy chỉnh Xboss |
| Quận/Huyện (địa chỉ thường trú) | Permanent District | Chọn quận huyện cư trú thường trú. | Tùy chỉnh Xboss |
| Phường/Xã (địa chỉ thường trú) | Permanent Ward | Chọn phường xã cư cư trú thường trú. | Tùy chỉnh Xboss |
| Số nhà, đường (địa chỉ thường trú) | Permanent Street | Ghi nhận địa chỉ đường phố cư trú thường trú. | Tùy chỉnh Xboss |
| Quốc gia (địa chỉ tạm trú) | Temporary Country | Chọn quốc gia cư trú tạm trú. | Tùy chỉnh Xboss |
| Tỉnh (địa chỉ tạm trú) | Temporary State | - | Tùy chỉnh Xboss |
| Quận/Huyện (địa chỉ tạm trú) | Temporary District | Chọn quận huyện cư trú tạm trú. | Tùy chỉnh Xboss |
| Phường/Xã (địa chỉ tạm trú) | Temporary Ward | Chọn phường xã cư trú tạm trú. | Tùy chỉnh Xboss |
| Số nhà, đường (địa chỉ tạm trú) | Temporary Street | Lưu địa chỉ tạm trú của nhân viên. | Tùy chỉnh Xboss |
| Cân nặng | Weight | Ghi lại cân nặng của nhân viên. | Tùy chỉnh Xboss |
| Chiều cao | Height | Ghi lại chiều cao của nhân viên. | Tùy chỉnh Xboss |
| Quan hệ | Related | Quản lý danh sách người thân của nhân viên. | Tùy chỉnh Xboss |
| Các quyết định - thuyên chuyển | Employee Applicant Reclassify | Quản lý danh sách các quyết định điều chuyển. | Tùy chỉnh Xboss |
| Số lượng thuyên chuyển | Number of reclassify | Hiển thị số lượng quyết định điều chuyển. | Tùy chỉnh Xboss |
| Số sổ BHXH | Social No. | Lưu số sổ bảo hiểm xã hội. | Tùy chỉnh Xboss |
| Nơi khám chữa bệnh | Hospital | Chọn nơi khám chữa bệnh cho nhân viên. | Tùy chỉnh Xboss |
| Mã số thuế | Personal Tax No. | Lưu mã số thuế cá nhân. | Tùy chỉnh Xboss |
| Số CMND | Identity card | Lưu số CMND/CCCD. | Tùy chỉnh Xboss |
| Ngày cấp (CMND) | Identity date | Ghi ngày cấp CMND/CCCD. | Tùy chỉnh Xboss |
| Ngày hết hạn (CMND) | Identity expire date | Ghi ngày hết hạn CMND/CCCD. | Tùy chỉnh Xboss |
| Nơi cấp (CMND) | Identity place | Lưu nơi cấp CMND/CCCD. | Tùy chỉnh Xboss |
| Tài khoản Vietcombank | Vietcombank Account | Lưu số tài khoản ngân hàng Vietcombank. | Tùy chỉnh Xboss |
| Tài khoản Viettinbank | Viettinbank Account | Lưu số tài khoản ngân hàng Viettinbank. | Tùy chỉnh Xboss |
| STK BIDV | BIDV Account | Lưu số tài khoản ngân hàng BIDV. | Tùy chỉnh Xboss |
| Tài khoản SHB | SHB Account | Lưu số tài khoản ngân hàng SHB. | Tùy chỉnh Xboss |
| Tự động gửi mail | Auto Send Mail | Bật tính năng tự động gửi email. | Tùy chỉnh Xboss |
| Nhật ký luồng công việc | Log Workflow Trans Ids | Lưu nhật ký luồng công việc. | Tùy chỉnh Xboss |
| Nguồn khác | Other source | Ghi nguồn tuyển dụng khác. | Tùy chỉnh Xboss |
| Khóa đào tạo bởi CC1 | Training Courses | Lưu thông tin khóa đào tạo bởi CC1. | Tùy chỉnh Xboss |
| Động lực làm việc | Driving Force | Ghi nhận định về động lực làm việc. | Tùy chỉnh Xboss |
| Có dị tật | Has Deformity | Đánh dấu nhân viên có dị tật. | Tùy chỉnh Xboss |
| Dị tật | Deformity | Mô tả chi tiết về dị tật. | Tùy chỉnh Xboss |
| Điểm mạnh | Strengths | Ghi nhận định về điểm mạnh. | Tùy chỉnh Xboss |
| Điểm yếu | Weakness | Ghi nhận định về điểm yếu. | Tùy chỉnh Xboss |
| Sở thích | Interest | Ghi sở thích cá nhân của nhân viên. | Tùy chỉnh Xboss |
| Chấp nhận làm theo ca | Accept Shift | Chọn hình thức chấp nhận làm việc theo ca. | Tùy chỉnh Xboss |
| Ghi chú theo ca | Shift Note | Ghi chú bổ sung về việc làm ca. | Tùy chỉnh Xboss |
| Chấp nhận công tác | Accept Business Trip | Chọn hình thức chấp nhận đi công tác. | Tùy chỉnh Xboss |
| Ghi chú công tác | Business Trip Note | Ghi chú bổ sung về việc đi công tác. | Tùy chỉnh Xboss |
| Có truy tố hình sự | Has Criminal Prosecution | Đánh dấu nhân viên có tiền án tiền sự. | Tùy chỉnh Xboss |
| Truy tố hình sự | Criminal Prosecution | Mô tả chi tiết về việc truy tố hình sự. | Tùy chỉnh Xboss |
| Lương đề xuất đang vượt mức | Exceed Proposed Salary Range | Cảnh báo khi lương đề xuất vượt mức quy định. | Tùy chỉnh Xboss |
| Ý kiến của các cấp quản lý | Manager's comments and approval | Lưu ý kiến của các cấp quản lý. | Tùy chỉnh Xboss |
| Ý kiến của phòng hành chính nhân sự | Comments from HR | Lưu ý kiến của phòng hành chính nhân sự. | Tùy chỉnh Xboss |
| Ý kiến và phê duyệt của ban lãnh đạo | Comments and approval from BOM | Lưu ý kiến và phê duyệt của ban lãnh đạo. | Tùy chỉnh Xboss |
| Ngày thông báo | Notification Date | Ghi ngày thông báo cho người xử lý. | Tùy chỉnh Xboss |
| Tài liệu | Documents | Quản lý danh sách tài liệu đính kèm. | Tùy chỉnh Xboss |
| Số lượng tài liệu | Documents Count | Hiển thị số lượng tài liệu đính kèm. | Tùy chỉnh Xboss |
| Date receive job | Date receive job | Lưu ngày nhận việc. | Tùy chỉnh Xboss |
| Giờ nhận việc | Hour receive job | Lưu giờ nhận việc. | Tùy chỉnh Xboss |
| Liên hệ khẩn cấp | Related Emergency | Lưu danh sách liên hệ khẩn cấp. | Tùy chỉnh Xboss |
| Thân nhân | Related Family | Lưu danh sách thân nhân. | Tùy chỉnh Xboss |
| Thân nhân | Related Family | Lưu danh sách thân nhân. | Tùy chỉnh Xboss |
| Nguồn liên kết | Applicant Reference | Lưu danh sách nguồn liên kết. | Tùy chỉnh Xboss |
| Có đánh giá cần làm | Has assessment todo | Xác định có đánh giá cần làm. | Tùy chỉnh Xboss |
| Đánh giá đã hoàn thành | Completed Assessment | - | Tùy chỉnh Xboss |
| Công trường | Construction Site | Xác định có phải công trường. | Tùy chỉnh Xboss |
| Nộp cùng hồ sơ | Sent with Application | Lưu thông tin nộp cùng hồ sơ. | Tùy chỉnh Xboss |
| Người nộp hộ | Sent by | Lưu tên người nộp hộ. | Tùy chỉnh Xboss |
| Hồ sơ ứng tuyển hộ | Applications Sent for Others | Lưu danh sách hồ sơ ứng tuyển hộ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề / Hồ sơ ứng tuyển | Người dùng nhập | điền khi đổi Vị trí ứng tuyển | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Email | Tự tính | gán thêm khi lưu mới; điền khi đổi Nhân viên; tự tính từ Liên hệ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Email chuẩn hóa | Người dùng nhập | - | - | Luôn sửa được |
| Liên hệ | Người dùng nhập | - | - | Luôn sửa được |
| Giai đoạn | Tự tính | tự tính từ Vị trí ứng tuyển (có lưu) | - | Luôn sửa được |
| Giai đoạn gần nhất | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự tính | tự tính từ Vị trí ứng tuyển, Bộ phận (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Recruiter | Tự tính | tự tính từ Vị trí ứng tuyển, Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Ngày thuê | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cập nhật giai đoạn lần cuối | Người dùng nhập | mặc định fields.Datetime.now | - | Luôn sửa được |
| Đánh giá | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Vị trí ứng tuyển | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Mức lương Đề xuất Thêm | Người dùng nhập | - | - | Luôn sửa được |
| Mức lương Mong đợi Thêm | Người dùng nhập | - | - | Luôn sửa được |
| Mức lương Đề xuất | Người dùng nhập | điền khi đổi Nhân viên | - | Luôn sửa được |
| Mức lương mong đợi | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực | Tự tính | tự tính từ Date receive job (có lưu) | - | Luôn sửa được |
| Tên Ứng viên | Người dùng nhập | điền khi đổi Nhân viên | - | Khóa khi luôn khóa trên một số màn hình |
| Điện thoại | Tự tính | tự tính từ Liên hệ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số điện thoại đã xác nhận | Tự tính | tự tính từ Điện thoại (có lưu) | - | Luôn sửa được |
| Di động | Tự tính | điền khi đổi Nhân viên; tự tính từ Liên hệ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số di động đã xác nhận | Tự tính | tự tính từ Di động (có lưu) | - | Luôn sửa được |
| Bằng Cấp | Người dùng nhập | - | - | Luôn sửa được |
| Bộ phận | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Vị trí ứng tuyển, Yêu cầu tuyển dụng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Mã màu | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhân viên hiện tại | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Email người dùng | Tự lấy | lấy từ Recruiter | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng đính kèm | Tự tính | tự tính | - | Luôn sửa được |
| Tên nhân viên | Tự lấy | lấy từ Nhân viên | - | Khóa khi luôn khóa trên một số màn hình |
| Tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái kanban | Người dùng nhập | mặc định Xám | Luôn bắt buộc | Luôn sửa được |
| Kanban bị khóa | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Kanban hợp lệ | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Kanban đang diễn ra | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Số lượng đơn ứng tuyển | Tự tính | tự tính từ Email, Số di động đã xác nhận, Số điện thoại đã xác nhận | - | Luôn sửa được |
| Lý do từ chối | Người dùng nhập | - | - | Luôn sửa được |
| Cuộc họp | Người dùng nhập | - | - | Luôn sửa được |
| Chữ hiển thị cuộc gặp | Tự tính | tự tính từ Lang, Cuộc họp | - | Luôn sửa được |
| Ngày hiển thị cuộc gặp | Tự tính | tự tính từ Lang, Cuộc họp | - | Khóa khi luôn khóa trên một số màn hình |
| Phương tiện | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Người phỏng vấn | Người dùng nhập | - | - | Luôn sửa được |
| Hồ sơ LinkedIn | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái hồ sơ ứng viên | Tự tính | tự tính từ Lý do từ chối, Ngày thuê | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Các kĩ năng | Người dùng nhập | - | - | Luôn sửa được |
| Là người phỏng vấn | Tự tính | tự tính từ Uid, Người phỏng vấn | - | Luôn sửa được |
| Khảo sát | Tự lấy | lấy từ Vị trí ứng tuyển | - | Không sửa tay (tự tính hoặc tự lấy) |
| Phản hồi | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đề xuất lương | Người dùng nhập | - | - | Luôn sửa được |
| Số đề xuất lương | Tự tính | tự tính | - | Luôn sửa được |
| Hợp đồng đề xuất | Người dùng nhập | - | - | Luôn sửa được |
| Số hợp đồng đề xuất | Tự tính | tự tính | - | Luôn sửa được |
| Kinh nghiệm | Người dùng nhập | - | - | Luôn sửa được |
| Quốc tịch | Người dùng nhập | - | - | Luôn sửa được |
| Giới tính | Người dùng nhập | - | - | Luôn sửa được |
| Tình Trạng Hôn Nhân | Người dùng nhập | - | - | Luôn sửa được |
| Ngày sinh | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Loại HĐTV | Người dùng nhập | - | - | Luôn sửa được |
| Phần trăm Lương thử việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Quản lý | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Thời gian làm việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Địa điểm làm việc | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Dân tộc | Người dùng nhập | - | - | Luôn sửa được |
| Tôn giáo | Người dùng nhập | - | - | Luôn sửa được |
| Nơi sinh | Người dùng nhập | - | - | Luôn sửa được |
| Số CCCD | Người dùng nhập | - | - | Luôn sửa được |
| Ngày cấp (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng con | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Kho trạng thái ứng dụng | Tự tính | tự tính từ Lý do từ chối, Ngày thuê (có lưu) | - | Luôn sửa được |
| Address | Người dùng nhập | - | - | Luôn sửa được |
| Các mục sơ yếu lý lịch | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu đánh giá ứng viên | Tự lấy | lấy từ Vị trí ứng tuyển | - | Luôn sửa được |
| Kết quả đánh giá | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Yêu cầu tuyển dụng | Tự tính | tự tính từ Vị trí ứng tuyển (có lưu) | - | Luôn sửa được |
| Phúc lợi hàng tháng | Người dùng nhập | điền khi đổi Nhân viên | - | Luôn sửa được |
| Currency | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Tổng phúc lợi | Tự tính | tự tính từ Phúc lợi hàng tháng, Loại HĐTV (có lưu) | - | Luôn sửa được |
| Tổng thu nhập | Tự tính | tự tính từ Mức lương Đề xuất, Tổng phúc lợi (có lưu) | - | Luôn sửa được |
| Là nội bộ | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Là phê duyệt quản lý nôi bộ | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Cấp bậc | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Tình Trạng Thay Đổi | Người dùng nhập | - | - | Luôn sửa được |
| Ngành | Người dùng nhập | - | - | Luôn sửa được |
| Phỏng vấn sơ loại | Người dùng nhập | - | - | Luôn sửa được |
| PV chuyên môn 1 | Người dùng nhập | - | - | Luôn sửa được |
| PV chuyên môn 2 | Người dùng nhập | - | - | Luôn sửa được |
| Phỏng vấn trực tuyến | Người dùng nhập | - | - | Luôn sửa được |
| Link phỏng vấn online vòng 1 | Người dùng nhập | - | - | Luôn sửa được |
| Link phỏng vấn online vòng 2 | Người dùng nhập | - | - | Luôn sửa được |
| Ngày nhận việc | Tự tính | tự tính từ Date receive job, Giờ nhận việc (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Lý do đề xuất lại lương | Người dùng nhập | - | - | Luôn sửa được |
| Người giới thiệu | Người dùng nhập | - | - | Luôn sửa được |
| Mã truy cập (token) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Link điền thông tin ứng viên | Tự tính | tự tính từ Mã truy cập (token) | - | Luôn sửa được |
| Mức lương chấp nhận | Người dùng nhập | - | - | Luôn sửa được |
| Loại HĐLĐ | Tự tính | tự tính từ Yêu cầu tuyển dụng (có lưu) | - | Luôn sửa được |
| Kỹ năng vi tính | Người dùng nhập | - | - | Luôn sửa được |
| Kỹ năng ngoại ngữ | Người dùng nhập | - | - | Luôn sửa được |
| Lý lịch kinh nghiệm | Người dùng nhập | - | - | Luôn sửa được |
| Lý lịch các dự án | Người dùng nhập | - | - | Luôn sửa được |
| Lý lịch giáo dục | Người dùng nhập | - | - | Luôn sửa được |
| Lý lịch các chứng chỉ | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia (địa chỉ thường trú) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tỉnh (địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Quận/Huyện (địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Phường/Xã (địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Số nhà, đường (địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia (địa chỉ tạm trú) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tỉnh (địa chỉ tạm trú) | Người dùng nhập | - | - | Luôn sửa được |
| Quận/Huyện (địa chỉ tạm trú) | Người dùng nhập | - | - | Luôn sửa được |
| Phường/Xã (địa chỉ tạm trú) | Người dùng nhập | - | - | Luôn sửa được |
| Số nhà, đường (địa chỉ tạm trú) | Người dùng nhập | - | - | Luôn sửa được |
| Cân nặng | Người dùng nhập | - | - | Luôn sửa được |
| Chiều cao | Người dùng nhập | - | - | Luôn sửa được |
| Quan hệ | Người dùng nhập | - | - | Luôn sửa được |
| Các quyết định - thuyên chuyển | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng thuyên chuyển | Tự tính | tự tính từ Các quyết định - thuyên chuyển (có lưu) | - | Luôn sửa được |
| Số sổ BHXH | Người dùng nhập | - | - | Luôn sửa được |
| Nơi khám chữa bệnh | Người dùng nhập | - | - | Luôn sửa được |
| Mã số thuế | Người dùng nhập | - | - | Luôn sửa được |
| Số CMND | Người dùng nhập | - | - | Luôn sửa được |
| Ngày cấp (CMND) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn (CMND) | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp (CMND) | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Vietcombank | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Viettinbank | Người dùng nhập | - | - | Luôn sửa được |
| STK BIDV | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản SHB | Người dùng nhập | - | - | Luôn sửa được |
| Tự động gửi mail | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Nhật ký luồng công việc | Tự tính | tự tính | - | Luôn sửa được |
| Nguồn khác | Người dùng nhập | - | - | Luôn sửa được |
| Khóa đào tạo bởi CC1 | Người dùng nhập | - | - | Luôn sửa được |
| Động lực làm việc | Người dùng nhập | - | - | Luôn sửa được |
| Có dị tật | Người dùng nhập | - | - | Luôn sửa được |
| Dị tật | Người dùng nhập | - | - | Luôn sửa được |
| Điểm mạnh | Người dùng nhập | - | - | Luôn sửa được |
| Điểm yếu | Người dùng nhập | - | - | Luôn sửa được |
| Sở thích | Người dùng nhập | - | - | Luôn sửa được |
| Chấp nhận làm theo ca | Người dùng nhập | mặc định Có | - | Luôn sửa được |
| Ghi chú theo ca | Người dùng nhập | - | - | Luôn sửa được |
| Chấp nhận công tác | Người dùng nhập | mặc định Có | - | Luôn sửa được |
| Ghi chú công tác | Người dùng nhập | - | - | Luôn sửa được |
| Có truy tố hình sự | Người dùng nhập | - | - | Luôn sửa được |
| Truy tố hình sự | Người dùng nhập | - | - | Luôn sửa được |
| Lương đề xuất đang vượt mức | Tự tính | tự tính từ Yêu cầu tuyển dụng, Mức lương Đề xuất (có lưu) | - | Luôn sửa được |
| Ý kiến của các cấp quản lý | Người dùng nhập | - | - | Luôn sửa được |
| Ý kiến của phòng hành chính nhân sự | Người dùng nhập | - | - | Luôn sửa được |
| Ý kiến và phê duyệt của ban lãnh đạo | Người dùng nhập | - | - | Luôn sửa được |
| Ngày thông báo | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng tài liệu | Tự tính | tự tính từ Tài liệu | - | Luôn sửa được |
| Date receive job | Người dùng nhập | - | - | Luôn sửa được |
| Giờ nhận việc | Tự tính | tự tính từ Date receive job (có lưu) | - | Luôn sửa được |
| Liên hệ khẩn cấp | Người dùng nhập | - | - | Luôn sửa được |
| Thân nhân | Người dùng nhập | - | - | Luôn sửa được |
| Thân nhân | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn liên kết | Người dùng nhập | - | - | Luôn sửa được |
| Có đánh giá cần làm | Tự tính | tự tính từ Kết quả đánh giá, Uid | - | Luôn sửa được |
| Đánh giá đã hoàn thành | Người dùng nhập | - | - | Luôn sửa được |
| Công trường | Tự lấy | lấy từ Yêu cầu tuyển dụng | - | Luôn sửa được |
| Nộp cùng hồ sơ | Hệ thống điền | - | - | Không sửa tay |
| Người nộp hộ | Tự lấy | lấy từ Nộp cùng hồ sơ | - | Luôn sửa được |
| Hồ sơ ứng tuyển hộ | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Trạng thái kanban:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Xám | Trạng thái chưa xác định |
| Xanh lá | Trạng thái chưa xác định |
| Đỏ | Trạng thái chưa xác định |

Giá trị của Trạng thái hồ sơ ứng viên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đang diễn ra | Trạng thái đang trong quá trình tuyển dụng |
| Đã tuyển | Trạng thái đã được tuyển dụng |
| Bị từ chối | Trạng thái bị từ chối |
| Đã lưu trữ | Trạng thái đã được lưu trữ |

Giá trị của Giới tính:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nam | Giới tính Nam |
| Nữ | Nữ |
| Khác | Giới tính khác |

Giá trị của Tình Trạng Hôn Nhân:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa kết hôn | Trạng thái chưa kết hôn |
| Đã kết hôn | Trạng thái đã kết hôn |
| Góa | Tần trạng thái Góa |
| Đã ly hôn | Trạng thái đã ly hôn |

Giá trị của Kho trạng thái ứng dụng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đang tiến hành | Trạng thái đang tiến hành |
| Đã tuyển | Trạng thái đã tuyển |
| Bị từ chối | Trạng thái bị từ chối |
| Lưu trữ | Trạng thái đã lưu trữ |

Giá trị của Chấp nhận làm theo ca:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có | Chấp nhận làm theo ca |
| Không | - |
| Khác | Khác |

Giá trị của Chấp nhận công tác:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có | Chấp nhận công tác |
| Không | Không chấp nhận công tác |
| Khác | Khác |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Cập nhật giai đoạn lần cuối: mặc định fields.Datetime.now
- Đánh giá: mặc định 0
- Mã màu: mặc định 0
- Nhân viên: mặc định tính lúc tạo mới [Code]
- Trạng thái kanban: mặc định Xám
- Phần trăm Lương thử việc: mặc định tính lúc tạo mới [Code]
- Thời gian làm việc: mặc định tính lúc tạo mới [Code]
- Mã truy cập (token): mặc định tính lúc tạo mới [Code]
- Quốc gia (địa chỉ thường trú): mặc định tính lúc tạo mới [Code]
- Quốc gia (địa chỉ tạm trú): mặc định tính lúc tạo mới [Code]
- Chấp nhận làm theo ca: mặc định Có
- Chấp nhận công tác: mặc định Có
- Vị trí ứng tuyển: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Yêu cầu tuyển dụng (có lưu)
- Bộ phận: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Vị trí ứng tuyển, Yêu cầu tuyển dụng (có lưu)
- Là nội bộ: mặc định theo màn hình hoặc nút mở chứng từ
- Là phê duyệt quản lý nôi bộ: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhân viên: hệ thống điền Email, Phúc lợi hàng tháng, Di động, Tên Ứng viên, Mức lương Đề xuất
- Khi đổi Vị trí ứng tuyển: hệ thống điền Tiêu đề / Hồ sơ ứng tuyển

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đã phân công (gán thêm khi lưu mới), Email (gán thêm khi lưu mới), Email, Vị trí ứng tuyển, Bộ phận, Di động, Giai đoạn, Công ty, Recruiter, Ngày thuê, Ngày hiệu lực, Điện thoại, Số điện thoại đã xác nhận, Số di động đã xác nhận, Độ trễ đến khi Đóng, Kỹ năng, Quản lý, Địa điểm làm việc, Kho trạng thái ứng dụng, Yêu cầu tuyển dụng, Tổng phúc lợi, Tổng thu nhập, Cấp bậc, Ngày nhận việc, Loại HĐLĐ, Số lượng thuyên chuyển, Lương đề xuất đang vượt mức, Giờ nhận việc

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Employee | ẩn khi Nhân viên hoặc không Đang hoạt động hoặc không Ngày thuê | Officer: Manage all applicants | Chuẩn bị ghi đè | có |
| Refuse | ẩn khi không Đang hoạt động | - | Chuẩn Odoo | chưa lập |
| Restore | ẩn khi Đang hoạt động | - | Chuẩn Odoo | chưa lập |
| action_open_employee | ẩn khi không (Nhân viên hoặc Nhân viên hiện tại) | hr user | Chuẩn Odoo | chưa lập |
| action_applications_email | ẩn khi Số lượng đơn ứng tuyển là 0 | - | Chuẩn Odoo | chưa lập |
| action_makeMeeting | ẩn khi theo điều kiện trên màn hình | - | Chuẩn bị ghi đè | có |
| Send Interview | ẩn khi không Đang hoạt động hoặc không Khảo sát | - | Chuẩn Odoo | chưa lập |
| action_print_survey | ẩn khi không Khảo sát hoặc không Phản hồi | - | Chuẩn bị ghi đè | có |
| action_show_proposed_contracts | ẩn khi Số hợp đồng đề xuất là 0 | Officer: Manage all applicants | Tùy chỉnh Xboss | chưa lập |
| action_show_offers | ẩn khi Số đề xuất lương là 0 | Officer: Manage all applicants | Tùy chỉnh Xboss | chưa lập |
| create_employee_from_applicant | luôn hiện | - | Chuẩn bị ghi đè | có |
| Generate Offer | ẩn khi không Đang hoạt động | Officer: Manage all applicants | - | có |
| Digitize document | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| action_send_ai_extract | luôn hiện | - | Tùy chỉnh Xboss | có |
| Send Assessment | ẩn khi không Đang hoạt động hoặc không Mẫu đánh giá ứng viên | - | Tùy chỉnh Xboss | chưa lập |
| action_print_assessment_survey | ẩn khi không Mẫu đánh giá ứng viên hoặc không Kết quả đánh giá | - | Tùy chỉnh Xboss | chưa lập |
| Create Contract | ẩn khi không Nhân viên hoặc Là nội bộ hoặc không Đang hoạt động hoặc không Ngày thuê | Officer: Manage all applicants | Tùy chỉnh Xboss | có |
| Create Reclassify | ẩn khi không Nhân viên hoặc không Là nội bộ hoặc không Đang hoạt động | - | Tùy chỉnh Xboss | có |
| Choose Employee Back To Work | ẩn khi Là nội bộ hoặc Nhân viên | - | Tùy chỉnh Xboss | chưa lập |
| action_open_applicant_document_list | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| action_view_employee_reclassify | ẩn khi không Số lượng thuyên chuyển | - | Tùy chỉnh Xboss | có |
| action_open_employee_plan_wizard | ẩn khi không Nhân viên hoặc Là nội bộ | hr user | Tùy chỉnh Xboss | chưa lập |
| Send email manually | ẩn khi Tự động gửi mail | - | Tùy chỉnh Xboss | có |
| %(cc1_hcm_recruitment.action_report_form_applicant_info_qr_code)d | luôn hiện | - | - | có |
| Assess | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Print | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_take_assessment_survey | ẩn khi không Có đánh giá cần làm hoặc không Kết quả đánh giá | - | Tùy chỉnh Xboss | chưa lập |

#### Create Employee
- Kích hoạt: nút Create Employee trên Ứng viên
- Ai được chạy: Officer: Manage all applicants. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Nhân viên hoặc không Đang hoạt động hoặc không Ngày thuê. Thiếu thì hệ thống báo "Please provide an applicant name."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người thực hiện hành động.
  2. Hệ thống xác định người dùng cho ứng viên (nếu là ứng viên công trường thì lấy từ tài khoản ứng viên hiện có hoặc tạo mới từ số điện thoại).
  3. Hệ thống nâng cấp quyền người dùng này thành nhân viên.
  4. Hệ thống kiểm tra và tạo thông tin liên hệ nếu chưa có.
  5. Hệ thống tạo bản ghi Nhân viên với các thông tin từ Ứng viên:
     - Các kỹ năng được cập nhật ngôn ngữ, trình độ, ghi chú.
     - Các dòng sơ yếu lý lịch được cập nhật thông tin đối tác.
     - Nếu ứng viên là nhân viên công trường, trường là công trường được đặt là đúng.
  6. Hệ thống gán người dùng vừa xác định cho bản ghi Nhân viên mới.
  7. Hệ thống cập nhật các bản ghi liên quan (người thân, tài liệu) sang Nhân viên mới.
  8. Hệ thống tạo tài khoản ngân hàng cho ứng viên từ danh sách cấu hình.
  9. Hệ thống gửi email thông báo cho ứng viên nếu có email.
- Dữ liệu tự lấy: Liên hệ lấy từ Ứng viên
- Kết quả: Liên hệ được cập nhật; sinh Nhân viên ở trạng thái Xám; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email cho ứng viên; ghi chatter
- Hoàn tác: không hoàn tác được

Mức tin cậy: [UI]

- Kích hoạt: nút Tạo cuộc hẹn trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tên liên hệ phải được định nghĩa. Thiếu thì hệ thống báo "You must define a Contact Name for this applicant."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu chưa có Liên hệ, hệ thống sẽ tạo mới Liên hệ với tên lấy từ Tên liên hệ và email lấy từ Email gửi đến.
  2. Hệ thống xác định danh sách đối tác tham gia dựa trên quản lý bộ phận, người dùng hiện tại và các người phỏng vấn.
  3. Hệ thống xác định thời gian bắt đầu cuộc hẹn:
     - Lấy từ Vòng phỏng vấn 2.
     - Nếu đã có cuộc hẹn trùng với thời gian Vòng phỏng vấn 2, hệ thống lấy từ Vòng phỏng vấn 3.
  4. Hệ thống thiết lập các thông tin mặc định cho cuộc hẹn bao gồm:
     - Cho phép tạo mới.
     - Ứng viên mặc định.
     - Đối tác mặc định.
     - Người dùng mặc định.
     - Tên mặc định.
     - Danh mục mặc định.
     - Địa điểm cuộc hẹn trực tuyến mặc định (lấy từ Liên kết phỏng vấn trực tuyến 2 hoặc Liên kết phỏng vấn trực tuyến 1).
     - Đánh dấu khảo sát chuẩn bị ứng viên.
     - Thời gian bắt đầu.
     - Các tệp đính kèm.
  5. Nếu có công việc và khảo sát đánh giá, hệ thống thiết lập:
     - Gửi khảo sát đánh giá sau sự kiện.
     - Xác định người chịu trách nhiệm đánh giá là các đối tác mặc định trừ đi đối tác của ứng viên.
  6. Hệ thống mở giao diện lịch để tạo cuộc hẹn.
- Dữ liệu tự lấy: Liên hệ lấy từ Tên liên hệ; Thời gian bắt đầu lấy từ Vòng phỏng vấn 2 hoặc Vòng phỏng vấn 3; Địa điểm cuộc hẹn trực tuyến mặc định lấy từ Liên kết phỏng vấn trực tuyến 2 hoặc Liên kết phỏng vấn trực tuyến 1.
- Kết quả: mở giao diện lịch; các trường mặc định được thiết lập theo cấu hình; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút In khảo sát trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Khảo sát hoặc không Phản hồi
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng phản hồi của ứng viên.
  2. Nếu số lượng phản hồi nhỏ hơn 2, hệ thống thực thi hành vi chuẩn của Odoo để in khảo sát.
  3. Nếu số lượng phản hồi từ 2 trở lên, hệ thống xác định danh sách khảo sát từ cấp độ tuyển dụng hoặc từ công việc hiện tại.
  4. Hệ thống lọc và hiển thị danh sách khảo sát dựa trên danh sách đã xác định và ứng viên hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ hành động in khảo sát; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Send email manually
- Kích hoạt: nút Send email manually trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Cấu hình mẫu email ở giai đoạn trước. Thiếu thì hệ thống báo "Configure the email template in the previous stage before proceeding."
- Các bước xử lý:
  1. Hệ thống kiểm tra mẫu email tại giai đoạn hiện tại của ứng viên.
  2. Hệ thống lấy thông tin người nhận bổ sung từ trường email_cc của mẫu email.
  3. Hệ thống chuẩn bị dữ liệu gửi thư bao gồm: mẫu email mặc định, ứng viên mặc định, email gửi từ, và người nhận bổ sung.
  4. Hệ thống mở cửa sổ soạn thảo thư mới với các thông tin đã chuẩn bị.
- Dữ liệu tự lấy: email_cc lấy từ mẫu email của giai đoạn
- Kết quả: mở cửa sổ soạn thảo thư mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Reclassify
- Kích hoạt: nút Create Reclassify trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Nhân viên, Là nội bộ và Đang hoạt động. Thiếu thì hệ thống báo "Can't find reclassify type" hoặc "Missing date receive job"
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của loại phân loại lại dựa trên cấu hình hoặc mặc định là loại Onboard.
  2. Hệ thống kiểm tra ngày nhận việc.
  3. Hệ thống mở giao diện phân loại lại với các thông tin mặc định từ Ứng viên như Nhân viên, Ngày nhận việc, Loại phân loại lại, Phòng ban mới, Công việc mới, Cấp bậc mới, Địa điểm làm việc và Lịch làm việc.
- Dữ liệu tự lấy: Nhân viên, Ngày nhận việc, Loại phân loại lại, Phòng ban mới, Công việc mới, Cấp bậc mới, Địa điểm làm việc và Lịch làm việc lấy từ các trường tương ứng trên Ứng viên
- Kết quả: sinh chứng từ ở trạng thái Xám; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Contract
- Kích hoạt: nút Create Contract trên Ứng viên
- Ai được chạy: Officer: Manage all applicants. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Nhân viên phải được chọn; Loại hợp đồng thử việc hoặc Loại hợp đồng phải được chọn; Ngày nhận việc phải được nhập. Thiếu thì hệ thống báo "Please create an Employee to continue!", "Unable to determine the type of contract for this applicant.", "Please add date receive job for the applicant."
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của Nhân viên, Loại hợp đồng và Ngày nhận việc.
  2. Hệ thống xác định mức lương:
     - Nếu có Loại hợp đồng thử việc, mức lương được tính bằng: Lương đề xuất * Tỷ lệ thử việc / 100.
     - Nếu không có Loại hợp đồng thử việc, mức lương lấy từ Lương đề xuất.
  3. Hệ thống xác định Loại hợp đồng: ưu tiên Loại hợp đồng thử việc, sau đó là Loại hợp đồng, cuối cùng là loại hợp đồng mặc định trong hệ thống.
  4. Hệ thống xác định Ngày kết thúc: nếu Loại hợp đồng có thời hạn lớn hơn 0, ngày kết thúc được tính từ Ngày nhận việc.
  5. Hệ thống tạo mới hợp đồng với các giá trị tương ứng.
  6. Hệ thống điều hướng người dùng đến giao diện biểu mẫu của hợp đồng vừa tạo.
- Dữ liệu tự lấy: Lương đề xuất, Tỷ lệ thử việc, Ngày nhận việc lấy từ Ứng viên
- Kết quả: sinh hợp đồng ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem dữ liệu phân loại trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: hệ thống kiểm tra quyền truy cập đọc dữ liệu phân loại. Nếu không có quyền, hệ thống báo "You are not allow to view the reclassify"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập của người dùng đối với dữ liệu phân loại
  2. Hệ thống xác định hành động mở cửa sổ xem dữ liệu
  3. Hệ thống thiết lập ngữ cảnh không cho phép tạo mới
  4. Hệ thống kiểm tra nếu có duy nhất một bản ghi phân loại liên quan
  5. Hệ thống xác định ID và hiển thị giao diện biểu mẫu nếu có duy nhất một bản ghi
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện xem dữ liệu phân loại; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Digitize document
- Kích hoạt: nút Digitize document trên Ứng viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái trích xuất thành chờ trích xuất và trạng thái trích xuất là False.
  2. Hệ thống trích xuất nội dung từ tệp đính kèm của Ứng viên.
  3. Nếu không thể đọc được văn bản từ CV, hệ thống báo "No text could be read from this CV. Please use a text PDF or DOCX file."
  4. Hệ thống gửi yêu cầu đến AI để phân tích CV và trả về thông tin bao gồm:
     - Thông tin cá nhân: họ tên, email, điện thoại, địa chỉ, ngày sinh, số năm kinh nghiệm, giới tính, tình trạng hôn nhân, liên kết LinkedIn, tên bằng cấp, số CCCD/CMND, ngày cấp, nơi cấp, ngày hết hạn.
     - Danh sách học vấn: tên trường, bằng cấp, ngành, xếp loại, thời gian học.
     - Danh sách kinh nghiệm làm việc: công ty, vị trí, mô tả công việc, thời gian làm việc.
     - Danh sách chứng chỉ: tên chứng chỉ, đơn vị cấp, thời gian cấp và hết hạn.
     - Tóm tắt: chuỗi tóm tắt tiếng Việt về học vấn, các công ty, vị trí, thời gian làm việc, kỹ năng và chứng chỉ.
     - Danh sách kỹ năng: chuyên môn nghiệp vụ, công cụ/phần mềm.
  5. Nếu AI không trả về thông tin CV, hệ thống báo "The AI did not return CV information. Please try again."
  6. Nếu không tìm thấy thông tin ứng viên khả dụng trong CV, hệ thống báo "No usable applicant information was found in this CV."
  7. Nếu AI không trả về định dạng JSON hợp lệ, hệ thống báo "The AI did not return valid JSON. Please try again."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái trích xuất đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Choose Employee Back To Work, Refuse, Restore, Send Assessment, Send Interview, action_applications_email, action_open_applicant_document_list, action_open_employee, action_open_employee_plan_wizard, action_print_assessment_survey, action_show_offers, action_show_proposed_contracts, action_take_assessment_survey.

## Công thức tính

Kho trạng thái ứng dụng
*   Công thức:
    *   Nếu có Lý do từ chối: Kho trạng thái ứng dụng = 'refused'
    *   Nếu không có Lý do từ chối và Trạng thái hoạt động là False: Kho trạng thái ứng dụng = 'archived'
    *   Nếu không có Lý do từ chối, Trạng thái hoạt động là True và có Ngày đóng: Kho trạng thái ứng dụng = 'hired'
    *   Các trường hợp còn lại: Kho trạng thái ứng dụng = 'ongoing'
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên:
    *   Nếu có Lý do từ chối, hệ thống ưu tiên trạng thái 'refused' bất kể các trường khác.
    *   Nếu Trạng thái hoạt động là False và không có Lý do từ chối, hệ thống ưu tiên trạng thái 'archived'.
*   Ví dụ minh họa:
    *   Ứng viên có Lý do từ chối là "Thiếu kỹ năng", hệ thống hiển thị 'refused'.
    *   Ứng viên không có Lý do từ chối, Trạng thái hoạt động là False, hệ thống hiển thị 'archived'.
    *   Ứng viên không có Lý do từ chối, Trạng thái hoạt động là True, có Ngày đóng là 01/01/2024, hệ thống hiển thị 'hired'.
    *   Ứng viên không có Lý do từ chối, Trạng thái hoạt động là True, không có Ngày đóng, hệ thống hiển thị 'ongoing'.

ID phê duyệt
*   Công thức: ID phê duyệt = Danh sách các yêu cầu phê duyệt có trạng thái là 'validate' hoặc 'done' thuộc về Công việc của ứng viên, lấy bản ghi đầu tiên.
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Nếu có nhiều yêu cầu phê duyệt thỏa mãn điều kiện, hệ thống chỉ lấy bản ghi đầu tiên.
*   Ví dụ minh họa:
    *   Ứng viên thuộc Công việc A, có 2 yêu cầu phê duyệt trạng thái 'done', hệ thống lấy bản ghi đầu tiên làm ID phê duyệt.

Thời gian khả dụng
*   Công thức: Thời gian khả dụng = Ngày nhận việc
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chỉ tính toán khi có dữ liệu tại trường Ngày nhận việc.
*   Ví dụ minh họa:
    *   Nếu Ngày nhận việc là 01/01/2024, Thời gian khả dụng sẽ là 01/01/2024.

Tiền tệ công ty
*   Công thức:
    *   Nếu không có Công ty: Tiền tệ công ty = Tiền tệ của công ty hiện tại của người dùng.
    *   Nếu có Công ty: Tiền tệ công ty = Tiền tệ của Công ty đó.
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Hệ thống kiểm tra sự tồn tại của Công ty trước khi xác định loại tiền tệ.
*   Ví dụ minh họa:
    *   Ứng viên không chọn Công ty, người dùng đang đăng nhập thuộc công ty sử dụng VND, Tiền tệ công ty là VND.
    *   Ứng viên chọn Công ty sử dụng USD, Tiền tệ công ty là USD.

Loại HĐLĐ
*   Công thức: Loại HĐLĐ = Loại HĐLĐ của Yêu cầu tuyển dụng
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có
*   Ví dụ minh họa:
    *   Yêu cầu tuyển dụng có loại hợp đồng là 'Thời vụ', Loại HĐLĐ của ứng viên sẽ là 'Thời vụ'.

Ngày nhận việc
*   Công thức: Ngày nhận việc = Kết hợp Ngày nhận việc và Giờ nhận việc theo múi giờ của người dùng, sau đó chuyển về múi giờ UTC.
*   Làm tròn: Không có
*   Ngày: Tính cả ngày đầu và ngày cuối.
*   Tỷ giá: Không có
*   Trường hợp biên: Nếu Giờ nhận việc trống, hệ thống mặc định là 0.0.
*   Ví dụ minh họa:
    *   Ngày nhận việc là 01/01/2024, Giờ nhận việc là 08:00, hệ thống tính toán thời điểm này dựa trên múi giờ người dùng và lưu trữ dưới dạng chuẩn UTC.

Bộ phận
*   Công thức: Bộ phận = Bộ phận của Yêu cầu tuyển dụng
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có
*   Ví dụ minh họa:
    *   Yêu cầu tuyển dụng thuộc bộ phận 'Kỹ thuật', Bộ phận của ứng viên là 'Kỹ thuật'.

Số lượng tài liệu
*   Công thức: Số lượng tài liệu = Số lượng bản ghi trong danh sách Tài liệu
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Nếu không có tài liệu nào, giá trị là 0.
*   Ví dụ minh họa:
    *   Ứng viên có 3 bản ghi trong mục Tài liệu, Số lượng tài liệu là 3.

Lương đề xuất đang vượt mức
*   Công thức: Lương đề xuất đang vượt mức = True nếu Mức lương Đề xuất > Mức lương tối đa của Yêu cầu tuyển dụng
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chỉ tính toán khi có Mức lương Đề xuất và Mức lương tối đa của Yêu cầu tuyển dụng.
*   Ví dụ minh họa:
    *   Mức lương Đề xuất là 20 triệu, Mức lương tối đa của Yêu cầu tuyển dụng là 15 triệu, Lương đề xuất đang vượt mức là True.

Có đánh giá cần làm
*   Công thức: Có đánh giá cần làm = True nếu có bản ghi trong Kết quả đánh giá mà trạng thái khác 'done' và có thể thực hiện đánh giá.
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có
*   Ví dụ minh họa:
    *   Ứng viên có 1 bản ghi đánh giá đang ở trạng thái 'đang thực hiện', Có đánh giá cần làm là True.

Vị trí ứng tuyển
*   Công thức: Vị trí ứng tuyển = Vị trí ứng tuyển của Yêu cầu tuyển dụng
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có
*   Ví dụ minh họa:
    *   Yêu cầu tuyển dụng cho vị trí 'Lập trình viên', Vị trí ứng tuyển là 'Lập trình viên'.

Giờ nhận việc
*   Công thức: Giờ nhận việc = Xác định thời điểm kết thúc của khoảng thời gian đầu tiên trong lịch làm việc của Lịch làm việc (lấy từ Lịch làm việc của ứng viên hoặc công ty) tại Ngày nhận việc, sau đó chuyển đổi sang giờ của người dùng.
*   Làm tròn: Làm tròn đến 2 chữ số thập phân.
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Nếu không tìm thấy khoảng thời gian nào trong lịch, hệ thống bỏ qua.
*   Ví dụ minh họa:
    *   Ngày nhận việc là 01/01/2024, lịch làm việc bắt đầu lúc 08:00:00, Giờ nhận việc được tính toán là 08.0.

## Wizard

Mời khảo sát
Mở từ nút Send.
Cần chọn bản ghi Ứng viên trước khi mở.

Các trường nhập và mặc định:
- Người nhận: Bắt buộc. Giá trị mặc định được điền khi đổi Nhập người nhận qua danh sách email hoặc khi đổi Loại người nhận.
- Loại người nhận: Bắt buộc. Giá trị mặc định là Gửi đến người nhận cụ thể.
- Danh sách Mail: Bắt buộc khi Loại người nhận là Gửi đến danh sách cụ thể. Giá trị mặc định được điền khi đổi Loại người nhận.
- Khảo sát: Bắt buộc.
- Handle existing: Bắt buộc. Giá trị mặc định là Resend invite.
- Tệp đính kèm: Giá trị mặc định tự tính từ Template id.
- Tác giả: Giá trị mặc định được xác định từ hệ thống [?].
- Existing Partner: Giá trị mặc định tự tính từ Người nhận, Khảo sát.
- Additional emails: Giá trị mặc định chưa xác định [?].
- Existing emails: Giá trị mặc định tự tính từ Additional emails, Khảo sát.
- Resend Comment: Giá trị mặc định tự tính từ Existing Partner, Existing emails.
- Survey URL: Giá trị mặc định tự tính.
- Access Mode: Giá trị mặc định lấy từ Khảo sát.
- Yêu cầu đăng nhập: Giá trị mặc định lấy từ Khảo sát.
- Users can signup: Giá trị mặc định lấy từ Khảo sát.
- Answer deadline: Giá trị mặc định chưa xác định [?].
- Gửi email: Giá trị mặc định tự tính từ Access Mode.
- Nhập người nhận qua danh sách email: Giá trị mặc định được điền khi đổi Nhập người nhận qua danh sách email.
- Đánh giá ứng viên: Giá trị mặc định chưa xác định [?].

Kết quả:
- Hệ thống gửi email mời khảo sát cho các đối tượng phù hợp.
- Hệ thống tạo phản hồi khảo sát cho ứng viên nếu chưa có phản hồi cho khảo sát đó.
- Hệ thống gửi thông báo nội dung khảo sát đã được gửi đến ứng viên trong phần tin nhắn của ứng viên.
- Hệ thống xử lý các khảo sát bổ sung nếu có trong công việc của ứng viên.
- Nút Send thực hiện cập nhật trường Additional emails.

Hành động hủy:
Có thể hủy.

Giới hạn số bản ghi khi xử lý hàng loạt:
Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bộ phận, Cấp bậc | "Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employee department or revise the grade's applicable department." | [?] |
| Bấm nút Create Employee | "Missing date receive job" | [?] |
| Bấm nút Create Employee | "Can't find reclassify type onboard" | [?] |
| Bấm nút Create Employee | "Unable to create an account for %s because the record for this bank could not be found!" | [?] |
| Bấm nút create_employee_from_applicant | "Missing date receive job" | [?] |
| Bấm nút create_employee_from_applicant | "Can't find reclassify type onboard" | [?] |
| Bấm nút create_employee_from_applicant | "Unable to create an account for %s because the record for this bank could not be found!" | [?] |
| Bấm nút Digitize document | "No text could be read from this CV. Please use a text PDF or DOCX file." | [?] |
| Bấm nút Digitize document | "The AI did not return CV information. Please try again." | [?] |
| Bấm nút Digitize document | "No usable applicant information was found in this CV." | [?] |
| Bấm nút Digitize document | "The AI did not return valid JSON. Please try again." | [?] |
| Bấm nút action_send_ai_extract | "No text could be read from this CV. Please use a text PDF or DOCX file." | [?] |
| Bấm nút action_send_ai_extract | "The AI did not return CV information. Please try again." | [?] |
| Bấm nút action_send_ai_extract | "No usable applicant information was found in this CV." | [?] |
| Bấm nút action_send_ai_extract | "The AI did not return valid JSON. Please try again." | [?] |
| Bấm nút Create Contract | "Please create an Employee to continue!" | [?] |
| Bấm nút Create Contract | "Unable to determine the type of contract for this applicant." | [?] |
| Bấm nút Create Contract | "Please add date receive job for the applicant." | [?] |
| Bấm nút Create Reclassify | "Can't find reclassify type" | [?] |
| Bấm nút Create Reclassify | "Missing date receive job" | [?] |
| Bấm nút action_view_employee_reclassify | "You are not allow to view the reclassify" | [?] |
| Bấm nút Send email manually | "Configure the email template in the previous stage before proceeding." | [?] |
| Bấm nút Create Employee | "Please provide an applicant name." | [?] |
| Bấm nút action_makeMeeting | "You must define a Contact Name for this applicant." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Xám | Trạng thái Xanh lá | Trạng thái Đỏ |
| :--- | :--- | :--- | :--- |
| Tiêu đề / Hồ sơ ứng tuyển | Sửa được | Sửa được | Khóa |
| Email | Sửa được | Sửa được | Khóa |
| Công ty | Sửa được | Sửa được | Khóa |
| Tên Ứng viên | Sửa được | Sửa được | Khóa |
| Điện thoại | Sửa được | Sửa được | Khóa |
| Di động | Sửa được | Sửa được | Khóa |
| Bộ phận | Sửa được | Sửa được | Khóa |
| Email người dùng | Không sửa tay | Không sửa tay | Không sửa tay |
| Tên nhân viên | Sửa được | Sửa được | Khóa |
| Ngày hiển thị cuộc gặp | Sửa được | Sửa được | Khóa |
| Nguồn | Sửa được | Sửa được | Khóa |
| Khảo sát | Không sửa tay | Không sửa tay | Không sửa tay |
| Phản hồi | Sửa được | Sửa được | Khóa |
| Kết quả đánh giá | Sửa được | Sửa được | Khóa |
| Ngày nhận việc | Sửa được | Sửa được | Khóa |
| Nộp cùng hồ sơ | Không sửa tay | Không sửa tay | Không sửa tay |
| Hồ sơ ứng tuyển hộ | Không sửa tay | Không sửa tay | Không sửa tay |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm mới ứng viên ở mọi trạng thái.
- Hệ thống cho phép xóa ứng viên ở mọi trạng thái.

Xóa chứng từ:
- Chứng từ có thể xóa ở trạng thái Xám, Xanh lá và Đỏ.

> **Lưu ý:** Các trường như Email người dùng, Khảo sát, Nộp cùng hồ sơ và Hồ sơ ứng tuyển hộ không cho phép sửa trực tiếp vì hệ thống tự tính toán hoặc tự lấy dữ liệu.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động sau:

Recruitment OCR: Validate CV
*   Tần suất: 1 ngày.
*   Trạng thái: Đang bật.
*   Hành động: Thực hiện xác thực CV qua OCR.
*   Cấu hình: Theo cấu hình khi cài [?].

HR Applicant: Send Reminder Email for Approval
*   Tần suất: 12 giờ.
*   Trạng thái: Đang bật.
*   Hành động: Gửi email nhắc nhở phê duyệt hồ sơ ứng viên.
*   Cấu hình: Theo cấu hình khi cài [?].

#### Hành động tự động
Hệ thống hỗ trợ các hành động tự động sau trên chứng từ Ứng viên:

Gửi Email
*   Hành động: Gửi email cho ứng viên.

Từ chối
*   Hành động: Lưu trữ hồ sơ ứng viên.

Số hóa tài liệu
*   Hành động: Thực hiện trích xuất dữ liệu từ tài liệu.

[TB] Ứng viên chấp nhận offer
*   Hành động: Gửi thông báo khi ứng viên chấp nhận lời mời làm việc.

Chia sẻ ứng viên
*   Hành động: Sao chép hồ sơ ứng viên.

Tạo khảo sát phỏng vấn
*   Hành động: Tạo các câu trả lời khảo sát dựa trên thông tin ứng viên.

#### Email tự động
Hệ thống gửi các loại email sau cho ứng viên hoặc người quản lý:

Gửi cho ứng viên:
*   Recruitment: Refuse: Thông báo từ chối ứng tuyển.
*   Recruitment: Interest: Thông báo quan tâm đến hồ sơ.
*   Recruitment: Application Acknowledgement: Xác nhận đã nhận hồ sơ ứng tuyển.
*   Recruitment: Not interested anymore: Thông báo không còn quan tâm.
*   Ứng viên: Thư phản hồi thông tin ứng viên ứng tuyển: Gửi lời cảm ơn khi ứng viên ứng tuyển.
*   Ứng viên: Thư mời phỏng vấn chuyên môn 1 (có bài test): Gửi lời mời phỏng vấn vòng 1.
*   Ứng viên: Thư mời phỏng vấn chuyên môn 1 - nội bộ: Gửi lời mời phỏng vấn nội bộ.
*   Ứng viên: Thư mời phỏng vấn chuyên môn 2, 3: Gửi lời mời phỏng vấn các vòng tiếp theo.
*   Ứng viên: Thư Mời Phỏng Vấn Chuyên Môn 2 - Nội Bộ: Gửi lời mời phỏng vấn nội bộ vòng 2.
*   Ứng viên: Thư cảm ơn (ứng viên không đạt): Gửi thư cảm ơn cho ứng viên không trúng tuyển.
*   Ứng viên: Thư cảm ơn (ứng viên sau khi offer không thành công): Gửi thư cảm ơn khi quá trình nhận việc không thành công.
*   Ứng viên: Thư mời nhận việc: Gửi thư mời làm việc chính thức.

Gửi cho người quản lý hoặc người phỏng vấn:
*   Ứng viên: Thư mời phòng ban phỏng vấn: Gửi thông báo cho người phỏng vấn và quản lý bộ phận.
*   Ứng viên: Email nhắc nhở phê duyệt: Gửi nhắc nhở cho người quản lý phê duyệt hồ sơ.
*   Ứng viên: Thông báo ứng viên chấp nhận offer: Gửi thông báo cho quản lý bộ phận nhân sự khi ứng viên chấp nhận offer.

#### Theo dõi thay đổi
Hệ thống ghi vết thay đổi cho các trường sau:
Giai đoạn, Công ty, Recruiter, Ngày thuê, Vị trí ứng tuyển, Mức lương Đề xuất Thêm, Mức lương Mong đợi Thêm, Mức lương Đề xuất, Mức lương mong đợi, Ngày hiệu lực, Bộ phận, Lý do từ chối, Người phỏng vấn, Cấp bậc, Ngày nhận việc.

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên chứng từ Ứng viên, hệ thống sẽ tự động tạo hoặc cập nhật các dữ liệu liên quan đến các phân hệ khác như sau:

### Tạo Nhân viên và các dữ liệu liên quan
Khi thực hiện hành động tạo Nhân viên từ Ứng viên, hệ thống sẽ thực hiện các bước sau:
*   Nhân viên: Tạo mới một bản ghi Nhân viên từ thông tin của Ứng viên.
*   Điều chuyển: Cập nhật dữ liệu liên quan đến việc điều chuyển nhân sự.
*   Liên hệ: Tạo mới hoặc cập nhật thông tin Liên hệ.
*   Chứng từ khác: Hệ thống thực hiện tạo các chứng từ ngân hàng dựa trên cấu hình từ các trường thông tin ngân hàng của Ứng viên.
*   Cấp độ kỹ năng cho một nhân viên: Cập nhật thông tin kỹ năng sau khi tạo Nhân viên.

> **Lưu ý:** Việc tạo chứng từ ngân hàng dựa trên cấu hình từ các trường thông tin ngân hàng của Ứng viên [Code].

### Tạo Hợp đồng
Khi thực hiện hành động tạo Hợp đồng từ Ứng viên, hệ thống sẽ kiểm tra và thực hiện:
*   Hợp đồng: Tạo mới bản ghi Hợp đồng nếu Ứng viên đã có thông tin Nhân viên, loại hợp đồng và ngày nhận việc.

> **Quan trọng:** Hệ thống yêu cầu phải có thông tin Nhân viên, loại hợp đồng và ngày nhận việc trước khi cho phép tạo Hợp đồng.

### Lập lịch phỏng vấn
Khi thực hiện hành động đặt lịch họp:
*   Sự kiện theo Lịch: Hệ thống mở giao diện lịch để lập lịch phỏng vấn.
*   Liên hệ: Hệ thống đảm bảo thông tin Liên hệ của Ứng viên được cập nhật để phục vụ việc đặt lịch.
*   Mời khảo sát: Nếu công việc có cấu hình khảo sát đánh giá, hệ thống sẽ tự động thiết lập người chịu trách nhiệm đánh giá dựa trên danh sách người phỏng vấn.

### Gửi khảo sát và thông tin khác
*   Liên hệ: Khi gửi khảo sát phỏng vấn, hệ thống đảm bảo thông tin Liên hệ của Ứng viên tồn tại trước khi gửi.
*   Trường Đại học/Tổ chức: Hệ thống tìm kiếm và liên kết thông tin Trường Đại học/Tổ chức liên quan đến Ứng viên.
*   Tệp đính kèm: Hệ thống gửi email cho Ứng viên và tạo các tệp đính kèm liên quan.
*   Mời khảo sát: Hệ thống tạo các bản ghi Mời khảo sát khi thực hiện gửi khảo sát đánh giá.

### Sao chép dữ liệu
*   Ứng viên: Hệ thống hỗ trợ hành động sao chép dữ liệu từ một bản ghi Ứng viên sang bản ghi mới.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Thông tin ứng viên
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### Phiếu ứng tuyển nội bộ
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### Phiếu duyệt lương
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### Phiếu thay đổi tình trạng nhân sự
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### Thư mời nhận việc
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### Danh mục hồ sơ nhận việc
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

#### QR Code Form for Applicant Information
- Nơi mở: Danh sách Ứng viên
- Người xem: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: Chưa xác định [?]
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr recruitment interviewer | có | có | - | - |
| hr recruitment user | có | có | có | có |
| user | có | có | có | có |
| Administrator | có | có | có | có |
| user | có | - | - | - |
| site candidate | có | - | - | - |

Hệ thống áp dụng cơ chế phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty để đảm bảo dữ liệu riêng biệt. Các trường, nút và menu sẽ bị ẩn hoặc hiện tùy thuộc vào nhóm người dùng đang nắm giữ. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền để thực hiện các tác vụ hệ thống.

Người dùng thuộc nhóm Người dùng yêu cầu tuyển dụng có quyền xem, tạo và chỉnh sửa bản ghi. Người dùng thuộc nhóm Quản lý tuyển dụng có quyền đầy đủ bao gồm cả xóa. Người dùng thuộc nhóm Người phỏng vấn chỉ có quyền xem và chỉnh sửa nhưng không được tạo mới hay xóa. Người dùng thuộc nhóm Ứng viên trang web chỉ có quyền xem các bản ghi thuộc sở hữu cá nhân hoặc liên quan đến ứng tuyển của chính họ.

> **Lưu ý:** Các chức năng hệ thống như tạo nhân viên từ ứng viên, gửi khảo sát hoặc cập nhật thông tin từ email tuyển dụng được thực hiện vượt phân quyền.

Các quyền hạn cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tệp đính kèm | Danh sách dòng con của chứng từ | Tệp đính kèm |
| Cuộc họp | Danh sách dòng con của chứng từ | Sự kiện theo Lịch |
| Các kĩ năng | Danh sách dòng con của chứng từ | Cấp độ kỹ năng cho ứng viên |
| Phản hồi | Danh sách dòng con của chứng từ | - |
| Đề xuất lương | Danh sách dòng con của chứng từ | Gói lương Đề xuất |
| Các mục sơ yếu lý lịch | Danh sách dòng con của chứng từ | Sơ yếu lý lịch của ứng viên |
| Kết quả đánh giá | Danh sách dòng con của chứng từ | - |
| Phúc lợi hàng tháng | Danh sách dòng con của chứng từ | Phúc lợi nhân viên trên ứng viên |
| Kỹ năng vi tính | Danh sách dòng con của chứng từ | Cấp độ kỹ năng cho ứng viên |
| Kỹ năng ngoại ngữ | Danh sách dòng con của chứng từ | Cấp độ kỹ năng cho ứng viên |
| Lý lịch kinh nghiệm | Danh sách dòng con của chứng từ | Sơ yếu lý lịch của ứng viên |
| Lý lịch các dự án | Danh sách dòng con của chứng từ | Sơ yếu lý lịch của ứng viên |
| Lý lịch giáo dục | Danh sách dòng con của chứng từ | Sơ yếu lý lịch của ứng viên |
| Lý lịch các chứng chỉ | Danh sách dòng con của chứng từ | Sơ yếu lý lịch của ứng viên |
| Quan hệ | Danh sách dòng con của chứng từ | Người thân Nhân viên |
| Các quyết định - thuyên chuyển | Danh sách dòng con của chứng từ | Điều chuyển |
| Tài liệu | Danh sách dòng con của chứng từ | Tài liệu nhân viên |
| Liên hệ khẩn cấp | Danh sách dòng con của chứng từ | Người thân Nhân viên |
| Thân nhân | Danh sách dòng con của chứng từ | Người thân Nhân viên |
| Thân nhân | Danh sách dòng con của chứng từ | Người thân Nhân viên |
| Nguồn liên kết | Danh sách dòng con của chứng từ | Nguồn liên kết |
| Đánh giá đã hoàn thành | Danh sách dòng con của chứng từ | - |
| Hồ sơ ứng tuyển hộ | Danh sách dòng con của chứng từ | Ứng viên |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_applicant.md](../../_tech/HCM/hr_applicant.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
