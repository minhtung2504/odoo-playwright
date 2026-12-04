# Đánh giá hiện trạng: nhan_su_luong

<!-- model:hr_department -->
### Bộ phận

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-001 | Hệ thống tự động gán quyền Quản lý phòng ban cho người quản lý mới khi cập nhật thông tin quản lý phòng ban. Hệ thống thực hiện việc làm sạch nhóm quyền quản lý cho các người quản lý cũ khi cập nhật. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để đảm bảo quy trình nghiệp vụ. |
| HT-NS-002 | Hệ thống tự động thêm người quản lý vào nhóm quản trị bộ phận khi tạo mới bộ phận. | Người quản lý được cấp quyền truy cập vào nhóm quản trị bộ phận ngay khi bộ phận được tạo mới. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-003 | Hệ thống tự động gán quyền quản lý phòng ban cho người dùng mới khi cập nhật thông tin quản lý phòng ban. Quy trình này đảm bảo người dùng được cấp quyền quản lý phòng ban đúng theo cấu hình của hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là nghiệp vụ cụ thể của hệ thống. |
| HT-NS-004 | Hệ thống tự động tạo hoặc gán tài khoản phân tích cho các phòng ban chưa có tài khoản phân tích. Quy trình này sử dụng quyền hệ thống để đảm bảo việc tìm kiếm và tạo mới tài khoản phân tích khi không có cấu hình sẵn cho các phòng ban cụ thể như hành chính, nghiên cứu, hoặc bán hàng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để vượt qua các ràng buộc phân quyền của mô hình tài khoản phân tích, tránh việc hệ thống không thể tạo mới hoặc tìm kiếm tài khoản phân tích cho phòng ban. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để đáp ứng yêu cầu nghiệp vụ cụ thể. |
<!-- /model:hr_department -->

<!-- model:hr_employee_public -->
### Nhân viên Công khai

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-005 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày đánh giá tiếp theo là một giá trị cụ thể dựa trên cấu trúc cây thư mục của tổ chức. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì chức năng này cần truy vấn dữ liệu theo cấu trúc cây thư mục của tổ chức. |
| HT-NS-006 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin nhân viên khi tính toán giá trị cho các trường Ngày sinh, Ngày đi làm, Ngày sinh nhật, và Năm sinh. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu nhân viên được truy cập đúng cách khi thực hiện các phép tính toán tự động. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để đảm bảo quyền truy cập dữ liệu nhân viên. |
| HT-NS-007 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày sinh nhật trong phạm vi điều kiện lọc của người dùng công cộng. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu nhân viên được truy vấn đúng với điều kiện lọc, nhưng có thể ảnh hưởng đến quyền riêng tư nếu không có điều ý kiện lọc bổ sung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì chức năng này phục vụ việc hiển thị thông tin công cộng và quyền hệ thống cần thiết để thực hiện truy vấn. |
| HT-NS-008 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày sinh nhật trong phạm vi điều kiện công khai. | Việc sử dụng quyền hệ thống đảm bảo truy vấn được dữ liệu nhân viên dù không có quyền truy cập trực thể tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-009 | Trường Đánh giá gần nhất chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích tìm kiếm và tính toán. |
| HT-NS-010 | Trường Mã nhân viên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#trường) | Giữ nguyên vì trường này phục vụ mục đích kỹ thuật hoặc hiển thị tên hiển thị. |
<!-- /model:hr_employee_public -->

<!-- model:hr_job -->
### Chức vụ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-011 | Hệ thống sử dụng tham chiếu cứng đến cấu hình nhà cung cấp LinkedIn để lấy mã định danh khách hàng và bí mật. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi thay đổi cấu hình hoặc nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình đặc thù cho tính năng chia sẻ lên LinkedIn. |
| HT-NS-012 | Hệ thống sử dụng quyền hệ thống để tìm kiếm yêu cầu tuyển dụng có trạng thái đã chấp nhận và liên quan đến vị trí công việc hiện tại nhằm kích hoạt quy trình làm việc. | Việc sử dụng quyền hệ thống đảm bảo hệ thống tìm thấy dữ liệu mà không bị hạn chế bởi quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-013 | Trường Vai trò liên quan không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và ràng buộc dữ liệu. |
| HT-NS-014 | Trường Related Levels không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được dùng để tính toán và kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và ràng buộc dữ liệu. |
| HT-NS-015 | Trường Yêu cầu tuyển dụng chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy danh sách yêu cầu tuyển dụng trực tiếp từ hồ sơ công việc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_job.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán số lượng tuyển dụng và xử lý logic nghiệp vụ. |
<!-- /model:hr_job -->

<!-- model:hr_recruitment_stage -->
### Các giai đoạn tuyển dụng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_recruitment_stage -->

<!-- model:hr_leave_mandatory_day -->
### Ngày bắt buộc

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_leave_mandatory_day -->

<!-- model:hr_resume_line -->
### Dòng CV của một nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-016 | Trường Công ty không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_resume_line.md#trường) | cần hỏi khách |
<!-- /model:hr_resume_line -->

<!-- model:hr_resume_line_type -->
### Loại của một dòng CV

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-017 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách các loại mẫu hồ sơ ứng viên và lấy danh sách các mô hình dữ liệu liên quan đến nhân viên. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập được dữ liệu cấu hình của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_resume_line_type.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống. |
<!-- /model:hr_resume_line_type -->

<!-- model:hr_skill -->
### Năng lực

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-018 | Trường Nhóm loại kỹ năng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:hr_skill -->

<!-- model:hr_work_entry_type -->
### Loại công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_work_entry_type -->

<!-- model:resource_resource -->
### Nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-019 | Hệ thống kiểm tra điều kiện từ ngữ cảnh từ kế hoạch để quyết định hiển thị giao diện mẫu tài nguyên có nhân viên. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hoặc thay đổi cấu hình khi các view khác bị thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích để thay đổi giao diện dựa trên ngữ cảnh từ kế hoạch. |
| HT-NS-020 | Hệ thống tự động tạo nhân viên khi tạo tài nguyên loại người dùng từ kế hoạch. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi tùy chỉnh có mục đích. |
| HT-NS-021 | Hệ thống sử dụng quyền hệ thống để tìm kiếm và quản lý các khung giờ làm việc của tài nguyên loại vật tư trong quá trình lưu trữ tài nguyên. | Việc sử dụng quyền hệ thống đảm bảo việc truy cập dữ liệu của các ứng viên hoặc ứng viên đã lưu trữ được thực hiện đầy đủ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý dữ liệu liên quan đến tài nguyên. |
<!-- /model:resource_resource -->

<!-- model:merge_hr_job_wizard -->
### merge.hr.job.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:merge_hr_job_wizard -->

<!-- model:hr_employee_skill -->
### Cấp độ kỹ năng cho một nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-022 | Trường Công ty không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_skill.md#trường) | Giữ nguyên vì trường này là trường liên quan và không cần hiển thị trên giao diện. |
<!-- /model:hr_employee_skill -->

<!-- model:hr_skill_level -->
### Cấp độ kỹ năng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_skill_level -->

<!-- model:hr_award -->
### Khen thưởng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-023 | Hệ thống sử dụng quyền hệ thống để thực hiện các hành vi cập nhật hoạt động khi trạng thái của bản ghi được thay đổi. Việc sử dụng quyền hệ thống được thực hiện tại các bước xác nhận, phê duyệt và hoàn tất. | Việc sử dụng quyền lặp lại quyền hệ thống có thể gây khó khăn cho việc nâng cấp hệ thống sau này. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_award.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cần thiết để đảm bảo quyền truy cập đến các hoạt động liên quan đến quy trình phê duyệt. |
| HT-NS-024 | Trường Code không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_award.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc ẩn trên giao diện. |
<!-- /model:hr_award -->

<!-- model:hr_appraisal -->
### Đánh giá nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_appraisal -->

<!-- model:employee_business_trip_request -->
### Đề nghị đi công tác của nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-025 | Hệ thống sử dụng quyền hệ thống để thực hiện hành động phê duyệt chi phí sau khi trạng thái đơn yêu cầu chuyến đi được cập nhật thành đã phê duyệt. | Việc sử dụng quyền hệ thống đảm bảo quy trình phê duyệt chi phí quy chuẩn cho toàn bộ đơn yêu cầu chuyến đi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_business_trip_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-026 | Trường Xác nhận bởi không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_business_trip_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các quy trình tự động hoặc báo cáo. |
<!-- /model:employee_business_trip_request -->

<!-- model:hr_employee_resignation -->
### Đơn xin thôi việc của nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_employee_resignation -->

<!-- model:hr_advantage_template -->
### Mẫu phúc lợi của nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_advantage_template -->

<!-- model:hr_contest -->
### Cuộc thi nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-027 | Hệ thống sử dụng quyền hệ thống để tạo số thứ tự cho các bản ghi mới trong quy trình thi đấu. | Việc sử dụng quyền hệ thống đảm bảo việc tạo số thứ tự không bị gián đoạn bởi các hạn chế về quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi xử lý số thứ tự. |
| HT-NS-028 | Hệ thống ngăn chặn việc thay đổi Loại bỏ phiếu khi đã có lượt bình chọn. Hệ thống tự động tạo và gán mã số thứ tự cho cuộc thi khi cập nhật mã số thứ tự, và sử dụng quyền hệ thống để cập nhật hoặc tạo mới mã số thứ tự. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-029 | Trường Cho phép nhân viên đánh giá đang không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ vì không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#trường) | Giữ nguyên vì đây có thể là trường dùng cho logic xử lý ngầm hoặc chưa được đưa vào giao diện. |
| HT-NS-030 | ... | ... | Thấp | ... | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#trường) | ... |
<!-- /model:hr_contest -->

<!-- model:hr_decision -->
### Quyết định

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-031 | Hệ thống sử dụng quyền hệ thống để thực hiện các hành động cập nhật hoạt động cho quyết định nhân sự, bao gồm việc lập lịch hoạt động, gửi phản hồi hoạt động và xóa bỏ các hoạt động cũ khi trạng thái thay đổi. | Việc sử dụng quyền hệ thống đảm bảo các hành động này diễn ra đúng quy trình nghiệp vụ cho các trạng thái cụ thay thể như chờ xác nhận, chờ phê duyệt và đã xác nhận. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_decision.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý cho phép quyền truy cập đến các hoạt động của người dùng khác khi thực hiện quy trình phê duyệt. |
<!-- /model:hr_decision -->

<!-- model:hr_discipline -->
### Kỷ luật

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-032 | Hệ thống sử dụng quyền hệ thống để lấy thông tin người duyệt và người phê duyệt từ các bản ghi kỷ luật, sau đó thực hiện việc lập lịch hoạt động cho người phụ trách. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập và thực hiện hành động trên bản ghi khi người dùng hiện tại không có quyền trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_discipline.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để xử lý quy trình phê duyệt và hoạt động. |
| HT-NS-033 | Trường Đã báo cáo trong phiếu lương gần nhất chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc cập nhật trạng thái này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_discipline.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ hoặc các quy trình tự động. |
<!-- /model:hr_discipline -->

<!-- model:hr_welfare_insurance -->
### Bảo hiểm phúc lợi

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-034 | Trường User không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập để lấy dữ liệu liên quan từ hồ sơ nhân viên. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_welfare_insurance.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và liên kết dữ liệu. |
| HT-NS-035 | Trường Nhân viên không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_welfare_insurance.md#trường) | Giữ nguyên vì trường này vẫn cần thiết cho việc tính toán và ràng buộc dữ liệu. |
<!-- /model:hr_welfare_insurance -->

<!-- model:kpi_result -->
### Kết quả KPI

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-036 | Trường Đánh giá không xuất hiện trên bất kỳ giao diện nào. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | cần hỏi khách |
| HT-NS-037 | Trường Tên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên. |
| HT-NS-038 | Trường Dòng kết quả KPI không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên. |
| HT-NS-039 | Trường Ngày bắt đầu không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Ngày bắt đầu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo. |
<!-- /model:kpi_result -->

<!-- model:staffing_plan_custom -->
### Kế hoạch nhân sự tùy chỉnh

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-040 | Hệ thống sử dụng quyền hệ thống để xóa các chi tiết kế hoạch nhân sự khi thực hiện thao tác xóa kế hoạch. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/staffing_plan_custom.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để xử lý dữ liệu liên quan. |
<!-- /model:staffing_plan_custom -->

<!-- model:employee_document -->
### Tài liệu nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-041 | Hệ thống sử dụng tham chiếu cứng đến mẫu email thông báo hết hạn tài liệu của nhân viên. Việc sử dụng tham chiếu cứng có thể gây khó khăn khi thay đổi hoặc xóa mẫu email này trong tương lai. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích cho chức năng thông báo hết hạn tài liệu. |
| HT-NS-042 | Trường Có tài liệu đã quét không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy trạng thái có tài liệu đã quét hay không. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_document.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |
<!-- /model:employee_document -->

<!-- model:hr_applicant_skill -->
### Cấp độ kỹ năng cho ứng viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_applicant_skill -->

<!-- model:hr_departure_wizard -->
### Departure Wizard

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-043 | Hệ thống có 4 lớp ghi đè chức năng đăng ký rời khỏi vị trí làm việc. Chỉ bản ghi đề cuối cùng và bản các tầng gọi hàm chuẩn từ bản ghi đề này mới có hiệu lực. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là yêu cầu nghiệp vụ cụ thể của Xboss. |
| HT-NS-044 | Hệ thống chạy quyền hệ thống để tìm kiếm và quản lý các khung giờ làm việc của nhân viên khi đăng ký ngày nghỉ. | Việc sử dụng quyền hệ thống đảm bảo việc truy cập dữ liệu của các khung giờ làm việc này không bị hạn chế bởi quyền hạn của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi hành vi chuẩn để xử lý nghiệp vụ cụ thể. |
| HT-NS-045 | Hệ thống sử dụng quyền hệ thống để truy cập danh sách người dùng nhận thông báo và kiểm tra trạng thái hoạt động của người dùng khi thực hiện quy trình nghỉ việc. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo người dùng thực hiện thao tác trên hồ sơ nhân viên có quyền truy cập dữ liệu của các công ty khác. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý dữ liệu liên quan đến đa công ty. |
| HT-NS-046 | Hệ thống sử dụng quyền hệ thống để tìm kiếm danh sách nhân viên có cùng quyền sử dụng hệ thống của nhân viên đang thực hiện thao tác. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:hr_departure_wizard -->

<!-- model:hr_hospital -->
### Nơi đăng ký khám chữa bệnh

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_hospital -->

<!-- model:hr_payslip_run -->
### Bảng lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payslip_run -->

<!-- model:jobtest_package -->
### Gói Jobtest

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-047 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình của gói JobTest. | Việc sử dụng quyền hệ thống là cần thiết để đọc các tham số cấu hình hệ thống chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-048 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình công ty. | Việc sử dụng quyền hệ thống ở đây là cần thiết để lấy thông tin cấu hình chung của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-049 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình URL cơ sở của gói Jobtest. | Việc sử dụng quyền hệ thống là cần thiết để truy cập dữ liệu cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-050 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình báo cáo của gói kiểm tra. | Việc sử dụng quyền hệ thống là cần thiết để đọc cấu hình chung của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:jobtest_package -->

<!-- model:resource_calendar -->
### Nguồn lực thời gian làm việc

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:resource_calendar -->

<!-- model:resource_calendar_leaves -->
### Chi tiết nguồn lực nghỉ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-051 | Hệ thống thực hiện chuyển đổi múi giờ cho các sự kiện lịch lịch sự, ngày lễ công cộng và sự kiện lịch trình trình bày riêng biệt để giữ nguyên thời gian hiển thị trên đồng hồ (wall time) khi di chuyển giữa các múi giờ khác nhau. | Việc bỏ qua logic chuẩn của Odoo là có chủ đích để đáp ứng yêu cầu nghiệp vụ đặc thù của lịch trình. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để đáp ứng yêu cầu nghiệp vụ. |
| HT-NS-052 | Hệ thống sử dụng quyền hệ thống để tính toán lại trạng thái kiểm tra vào/ra cho các bản ghi chấm công liên quan đến đơn xin nghỉ phép. | Việc sử dụng quyền hệ thống đảm bảo tính toán chính xác cho các chóng công bị hạn chế quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-053 | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu chấm công của nhân viên khi cập nhật thông tin đơn xin nghỉ phép. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể cập nhật trạng thái chấm công hợp lệ khi dữ liệu nghỉ phép thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để xử lý nghiệp vụ cụ thể. |
| HT-NS-054 | Hệ thống sử dụng quyền hệ thống để cập nhật lại các bản ghi công việc khi có sự thay đổi về thời gian nghỉ phép chung, vì việc cập nhật này là tác vụ chạy định kỳ và không phải hành động của người dùng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo dữ liệu công việc được đồng bộ hóa với lịch nghỉ phép chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-055 | Hệ thống tính toán lại giá trị kiểm tra giờ vào và giờ ra của bản ghi Attendance khi xóa bản ghi ResourceCalendarLeaves. Hệ thống sử dụng quyền hệ thống để cập nhật dữ liệu. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để tính toán lại toàn bộ dữ liệu liên quan. |
<!-- /model:resource_calendar_leaves -->

<!-- model:survey_category -->
### Danh mục khảo sát

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:survey_category -->

<!-- model:survey_question -->
### Câu hỏi khảo sát

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-056 | Trường Câu hỏi ma trận (Matrix Question Label) và các trường liên quan đến cấu trúc ma trận không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán nội bộ của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_question.md#trường) | Giữ nguyên vì trường này phục vụ việc tính toán và không cần hiển thị trực tiếp trên giao diện. |
<!-- /model:survey_question -->

<!-- model:survey_survey -->
### Khảo sát

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-057 | Hệ thống sử dụng tham chiếu cứng cho hành động báo cáo phản hồi khảo sát. Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình hành động. | Thay đổi hành vi chuẩn của Odoo nhưng không gây mất dữ liệu hoặc lỗi hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để tạo liên kết báo cáo. |
| HT-NS-058 | Hệ thống sử dụng tham chiếu cứng đến giao diện mẫu để hiển thị cửa sổ khảo sát. Việc truy cập quyền quản trị để lấy cấu hình công ty đảm bảo người dùng có quyền truy cập cấu hình hệ thống. | Thay đổi hành vi chuẩn của Odoo để phục vụ quy trình khảo sát riêng biệt. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giển nguyên vì logic xử lý tham chiếu cứng đến giao diện mẫu là cần thiết cho chức năng khảo sát. |
| HT-NS-059 | Hệ thống sử dụng quyền hệ thống để đọc cấu hình từ tham số cấu hình hệ thống nhằm xác định mẫu khảo sát SOP. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình, không gây rủi ro bảo mật. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-060 | Trường is_pa không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#trường) | Giúc nguyên vì trường này chỉ dùng để lưu trữ dữ liệu hoặc xử lý logic nội bộ. |
| HT-NS-061 | Trường Đánh giá không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_survey.md#trường) | Giữ nguyên. |
<!-- /model:survey_survey -->

<!-- model:hr_skill_type -->
### Nhóm năng lực

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-062 | Trường Mô tả chi tiết không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_type.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và xử lý logic nội bộ. |
<!-- /model:hr_skill_type -->

<!-- model:survey_user_input_line -->
### survey.user_input.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-063 | Trường Signature src không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_user_input_line.md#trường) | Giữ nguyên. |
| HT-NS-064 | Trường Địa chỉ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_user_input_line.md#trường) | Giữ nguyên. |
<!-- /model:survey_user_input_line -->

<!-- model:hr_employee_skill_report -->
### Báo cáo Kỹ năng Nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_employee_skill_report -->

<!-- model:hr_payroll_structure_type -->
### Kiểu cấu trúc lương

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-065 | Trường Lợi ích lương không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_structure_type.md#trường) | Giữ nguyên. |
<!-- /model:hr_payroll_structure_type -->

<!-- model:hr_payslip_contribution_line -->
### Dòng đóng góp phiếu lương

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-066 | Trường Payslip không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payslip_contribution_line.md#trường) | Giữ nguyên vì trường này là trường bắt buộc và có liên kết với các trường khác. |
<!-- /model:hr_payslip_contribution_line -->

<!-- model:hr_rank_skill_description -->
### Dòng mô tả năng lực của chức danh

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-067 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp vào trường Mô tả trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_rank_skill_description.md#trường) | Giữ nguyên vì trường này được thiết lập để hiển thị nội dung liên quan từ danh mục mô tả kỹ năng. |
<!-- /model:hr_rank_skill_description -->

<!-- model:hr_skill_description -->
### Hành vi

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-068 | Trường Required by Ranks không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-NS-069 | Trường Preferred by Ranks không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | cần hỏi khách |
| HT-NS-070 | Trường Mức độ kỹ năng không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | Giữ nguyên vì trường này chỉ phục vụ việc tính toán nội bộ. |
<!-- /model:hr_skill_description -->

<!-- model:timesheets_analysis_report -->
### Báo cáo phân tích bảng chấm công

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-071 | Trường Trạng thái phê duyệt không xuất hiện trên các giao diện hiển thị. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/timesheets_analysis_report.md#trường) | Giữ nguyên vì trường này được sử dụng để phục vụ báo cáo và truy vấn dữ liệu. |
| HT-NS-072 | Trường Is Approved không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/timesheets_analysis_report.md#trường) | Giữ nguyên. |
| HT-NS-073 | Trường Yêu cầu nghỉ phép không xuất hiện trên giao diện báo cáo. | Người dùng không thấy trường thông tin này trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/timesheets_analysis_report.md#trường) | cần hỏi khách |
| HT-NS-074 | Trường PoW for Time-off không xuất hiện trên giao diện báo cáo. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/timesheets_analysis_report.md#trường) | cần hỏi khách |
<!-- /model:timesheets_analysis_report -->

<!-- model:abstract_hr_payroll_contrib_act -->
### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:abstract_hr_payroll_contrib_act -->

<!-- model:abstract_hr_salary_rule -->
### Tóm tắt quy tắc lương nhân sự

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-075 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/abstract_hr_salary_rule.md#trường) | Giữ nguyên. |
| HT-NS-076 | Trường Cấu trúc lương chưa xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì đây là trường dữ liệu bổ sung không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/abstract_hr_salary_rule.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc các view chưa được quét. |
| HT-NS-077 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/abstract_hr_salary_rule.md#trường) | Giữ nguyên vì trường này được dùng làm điều kiện lọc cho trường Danh mục. |
| HT-NS-078 | Trường Mã quy tắc lương không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/abstract_hr_salary_rule.md#trường) | Giữ nguyên vì trường này có thể được sử dụng làm tham chiếu trong tính toán của các quy tắc lương khác. |
<!-- /model:abstract_hr_salary_rule -->

<!-- model:abstract_overtime_plan_line_match -->
### Khớp dòng kế hoạch làm thêm giờ

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:abstract_overtime_plan_line_match -->

<!-- model:adjustment_leave -->
### Điều chỉnh nghỉ

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:adjustment_leave -->

<!-- model:admin_region_payroll_contrib -->
### Đóng góp lương theo vùng hành chính

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-079 | Trường Quốc gia không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/admin_region_payroll_contrib.md#trường) | Giữ nguyên. |
<!-- /model:admin_region_payroll_contrib -->

<!-- model:advance_approval_request -->
### advance.approval.request

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-080 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các khoản vay hiện tại khi người dùng thực hiện yêu cầu phê duyệt. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được lấy đầy đủ từ các bản ghi hiện có. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/advance_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ để đảm bảo tính toàn vẹn của dữ liệu. |
| HT-NS-081 | Hệ thống thực hiện kiểm tra tính hợp lệ của yêu cầu tạm ứng của nhân viên trước khi gửi duyệt. Quy trình kiểm tra bao gồm việc đảm bảo tất cả yêu cầu tạm ứng thuộc về cùng một nhân viên, yêu cầu phải có ít nhất một dòng chi tiết và yêu cầu chưa được liên kết với yêu cầu phê duyệt nào khác. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/advance_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
<!-- /model:advance_approval_request -->

<!-- model:appraisal_ask_feedback -->
### Yêu cầu phản hồi để đánh giá

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-082 | Hệ thống sử dụng quyền hệ thống để lấy dữ liệu từ mẫu khảo sát và hiển thị nội dung trên phiếu phản hồi. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-083 | Hệ thống kiểm tra và loại bỏ các câu trả lời khảo sát đã tồn tại trước khi tạo mới cho nhân viên. | Đảm bảo không tạo trùng lặp câu trả lời khảo sát cho cùng một nhân viên. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic xử lý trùng lặp là cần thiết cho quy trình khảo sát. |
| HT-NS-084 | Hệ thống sử dụng quyền hệ thống để truy vấn nhật ký kiểm soát nhằm tính toán điểm số cho các câu hỏi khảo sát có loại hình chỉ số. | Việc sử dụng quyền hệ thống đảm bảo truy cập được dữ liệu nhật ký kiểm soát mà người dùng thông thường không có quyền xem. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là yêu cầu nghiệp vụ để lấy dữ liệu từ nhật ký kiểm soát. |
| HT-NS-085 | Hệ thống sử dụng quyền hệ thống để gửi thông báo phản hồi khảo sát đánh giá. | Việc sử dụng quyền hệ thống đảm bảo việc gửi email thông báo được thực hiện thành công ngay cả khi người dùng không có quyền truy cập trực tiếp vào các bản ghi liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:appraisal_ask_feedback -->

<!-- model:attendance_activity -->
### Hoạt động vào/ra

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:attendance_activity -->

<!-- model:attendance_device_qrcode_issue_log -->
### Bảng thông tin chấm công không thành công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:attendance_device_qrcode_issue_log -->

<!-- model:attendance_device_state_line -->
### Trạng thái vào/ra ở máy chấm công

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-086 | Trường Mã số không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc tồn tại trường dữ liệu không hiển thị trên giao diện có thể gây khó khăn cho việc quản lý dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_state_line.md#trường) | Giữ nguyên vì trường này được thiết lập để lưu trữ và liên kết với trạng thái điểm danh, phục vụ cho việc tính toán và ràng buộc dữ liệu. |
| HT-NS-087 | Trường Loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_state_line.md#trường) | Giữ nguyên. |
<!-- /model:attendance_device_state_line -->

<!-- model:attendance_device_trans_flag -->
### Để tính toán trường attendance.device.trans_flag.

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-088 | Trường Tên chức năng không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_trans_flag.md#trường) | Giữ nguyên. |
| HT-NS-089 | Trường Sequences không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_trans_flag.md#trường) | Giữ nguyên. |
<!-- /model:attendance_device_trans_flag -->

<!-- model:attendance_state -->
### Trạng thái vào/ra

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:attendance_state -->

<!-- model:device_confirm_wizard -->
### Đồ thuật xác nhận thao tác với máy chấm công

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-090 | Trường Thiết bị không xuất hiện trên giao diện nhưng vẫn được định nghĩa trong cửa sổ xác nhận thiết bị. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để xác định thiết bị cần thực hiện hành động. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/device_confirm_wizard.md#trường) | cần hỏi khách |
<!-- /model:device_confirm_wizard -->

<!-- model:employee_advance_reconcile_batch -->
### Đối soát hàng loạt

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:employee_advance_reconcile_batch -->

<!-- model:employee_advance_reconcile_line -->
### Chi tiết đối soát tạm ứng nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-091 | Trường Reconcile không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_advance_reconcile_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-NS-092 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_advance_reconcile_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được cấu hình hiển thị. |
| HT-NS-093 | Trường Journal Item không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_advance_reconcile_line.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-NS-094 | Trường Tài khoản không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_advance_reconcile_line.md#trường) | cần hỏi khách |
<!-- /model:employee_advance_reconcile_line -->

<!-- model:employee_document_type -->
### Kiểu tài liệu NV

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:employee_document_type -->

<!-- model:hr_appraisal_report_wizard -->
### Trình tạo báo cáo đánh giá nhân sự

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-095 | Trường Đánh giá không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_appraisal_report_wizard.md#trường) | Giữ nguyên vì trường này được tính toán tự động và chỉ dùng để phục vụ hành động in báo cáo. |
<!-- /model:hr_appraisal_report_wizard -->

<!-- model:hr_appraisal_goal_tag -->
### Thẻ mục tiêu đánh giá

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-096 | Trường Màu sắc không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_appraisal_goal_tag.md#trường) | Giữ nguyên. |
<!-- /model:hr_appraisal_goal_tag -->

<!-- model:employee_upload_line -->
### Chi tiết tải lên của nhân viên

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-097 | Trường Mã định danh wizard không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_upload_line.md#trường) | Giữ nguyên vì trường này là trường khóa của quan diện dữ liệu. |
| HT-NS-098 | Trường Thiết bị không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Thiết bị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_upload_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm. |
| HT-NS-099 | Trường Nhân viên để tải lên không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_upload_line.md#trường) | Giữ nguyên vì trường này không có trên view và không ảnh hưởng đến nghiệp vụ. |
<!-- /model:employee_upload_line -->

<!-- model:employee_upload_wizard -->
### Đồ thuật upload nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:employee_upload_wizard -->

<!-- model:hr_award_type -->
### Loại khen thưởng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_award_type -->

<!-- model:hr_corrective_action -->
### Hình thức kỷ luật

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_corrective_action -->

<!-- model:hr_honour_action -->
### Hình thức khen thưởng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_honour_action -->

<!-- model:hr_leave_detail -->
### Chi tiết nghỉ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-100 | Trường Chế độ không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_leave_detail.md#trường) | Giữ nguyên. |
<!-- /model:hr_leave_detail -->

<!-- model:hr_manual_attendance_cancel -->
### Hủy yêu cầu bổ sung chấm công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_manual_attendance_cancel -->

<!-- model:hr_overtime_plan_cancel -->
### Trình hủy kế hoạch tăng ca

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_overtime_plan_cancel -->

<!-- model:hr_overtime_rule_code -->
### Mã Quy tắc Tăng ca

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_overtime_rule_code -->

<!-- model:hr_payroll_analysis -->
### Phân tích Lương

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-101 | Trường Tên quy tắc lương không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này được sử dụng để lấy dữ liệu từ câu lệnh SQL trong hàm _select. |
| HT-NS-102 | Trường 13th-Month Pay không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này phục vụ cho việc truy vấn dữ liệu trong báo cáo. |
| HT-NS-103 | Trường Quy tắc xuất hiện trên phiếu lương chưa được hiển thị trên giao diện người dùng. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán và dữ liệu hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này được sử dụng trong truy vấn SQL để lấy dữ liệu cho báo cáo. |
<!-- /model:hr_payroll_analysis -->

<!-- model:hr_payroll_contrib_action_change_base -->
### Cơ sở thay đổi hành động đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_change_base -->

<!-- model:hr_payroll_contrib_action_change_rates -->
### Tỷ lệ Thay đổi Hành động Đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_change_rates -->

<!-- model:hr_payroll_contrib_action_done -->
### Hoàn thành hành động đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_done -->

<!-- model:hr_payroll_contrib_action_edit_date_end -->
### Sửa ngày kết thúc của Lịch sử đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_edit_date_end -->

<!-- model:hr_payroll_contrib_action_edit_date_start -->
### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_edit_date_start -->

<!-- model:hr_payroll_contrib_action_resume -->
### Tiếp tục hành động đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_resume -->

<!-- model:hr_payroll_contrib_action_suspend -->
### Tạm dừng hành động đóng góp từ lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contrib_action_suspend -->

<!-- model:hr_payroll_contribution_analysis -->
### Phân tích Đóng góp từ Lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payroll_contribution_analysis -->

<!-- model:hr_payroll_payslips_edit_inputs_salary_line -->
### Dòng chỉnh sửa lương nhập ngoài

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-104 | Trường Wizard không có trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng nội bộ cho logic xử lý. |
| HT-NS-105 | Trường Cấu trúc không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này được sử dụng làm điều kiện lọc cho trường Quy tắc lương. |
| HT-NS-106 | Trường Quy luật lương chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các xử lý logic ngầm hoặc trên các view khác chưa được quét. |
| HT-NS-107 | Trường Số tiền không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên. |
<!-- /model:hr_payroll_payslips_edit_inputs_salary_line -->

<!-- model:hr_reclassify_reason -->
### Lý do

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_reclassify_reason -->

<!-- model:hr_recruitment_tag -->
### Thẻ tuyển dụng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_recruitment_tag -->

<!-- model:hr_skill_description_abstract -->
### hr.skill.description.abstract

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_skill_description_abstract -->

<!-- model:hr_violation_type -->
### Loại vi phạm

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_violation_type -->

<!-- model:jsc_analytic_distribution_mixin -->
### jsc.analytic.distribution.mixin

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-108 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình công ty nhằm lấy các giá trị kế hoạch cho dự án, đơn vị kinh doanh, mặt hàng và phòng ban. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo người dùng có quyền truy cập cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jsc_analytic_distribution_mixin.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:jsc_analytic_distribution_mixin -->

<!-- model:payslip_lines_contribution_register -->
### Dòng chi tiết lương bằng các khoản đóng góp

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:payslip_lines_contribution_register -->

<!-- model:payslip_personal_income_tax -->
### Thuế thu nhập cá nhân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-109 | Trường Phiếu lương không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này được thiết lập để chỉ đọc và bắt buộc nhập, nhưng không có view nào sử dụng trường này. |
| HT-NS-110 | Trường Quy tắc thuế cá nhân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này cần thiết cho việc tính toán và lưu trữ giá trị thuế. |
| HT-NS-111 | Trường Chính sách thuế cá nhân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc các logic xử lý dữ liệu. |
| HT-NS-112 | Trường Thuế lũy kế chưa xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên. |
<!-- /model:payslip_personal_income_tax -->

<!-- model:payslip_personal_income_tax_analysis -->
### Phân tích Thuế thu nhập cá nhân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-113 | Trường Thu nhập chịu thuế không xuất hiện trên giao diện báo cáo. | Người dùng không thể xem dữ liệu Thu nhập chịu thuế trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax_analysis.md#trường) | Giữ nguyên vì trường này được định nghĩa trong truy vấn SQL để phục vụ việc tính toán hoặc xử lý dữ liệu nội bộ. |
<!-- /model:payslip_personal_income_tax_analysis -->

<!-- model:personal_tax_rule_escalation -->
### Quy tắc thuế TNCN lũy tiến

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:personal_tax_rule_escalation -->

<!-- model:planning_role -->
### Lập kế hoạch vai trò

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:planning_role -->

<!-- model:planning_send -->
### Gửi kế hoạch

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:planning_send -->

<!-- model:report_xb_hr_payroll_report_contributionregister -->
### report.xb_hr_payroll.report_contributionregister

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_xb_hr_payroll_report_contributionregister -->

<!-- model:report_xb_hr_payroll_report_payslipdetails -->
### report.xb_hr_payroll.report_payslipdetails

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-114 | Hệ thống sử dụng quyền hệ thống để lấy tên của loại đăng ký khi lập báo cáo chi tiết phiếu lương. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo dữ liệu báo cáo được trích xuất đầy đủ từ các loại đăng ký có thể bị hạn chế quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/report_xb_hr_payroll_report_payslipdetails.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là chức năng báo cáo và việc truy cập dữ liệu để lập báo trình bày đầy đủ. |
<!-- /model:report_xb_hr_payroll_report_payslipdetails -->

<!-- model:request_appraisal -->
### Yêu cầu đánh giá

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-115 | Hệ thống tự động gán mẫu thư gửi yêu cầu đánh giá dựa trên mối quan hệ giữa người quản lý và nhân viên. | Hệ thống sử dụng tham chiếu cứng để gán mẫu thư theo vai trò người gửi và người nhận trong quy trình đánh giá. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-116 | Hệ thống sử dụng quyền hệ thống để tìm hoặc tạo mới đối tác khi địa chỉ email công việc của nhân viên không có trong hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống cần thiết cho quy trình tạo đối tác tự động. |
| HT-NS-117 | Hệ thống sử dụng quyền hệ thống để lấy dữ liệu từ mẫu đánh giá và hiển thị nội dung cho người dùng. | Việc sử dụng quyền hệ thống đảm bảo người dùng có thể xem được nội dung mẫu đánh giá dù không có quyền truy cập trực tiếp vào các trường dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | giữ nguyên |
| HT-NS-118 | Hệ thống sử dụng quyền hệ thống để hiển thị nội dung mẫu của yêu cầu đánh giá. | Việc sử dụng quyền hệ thống là cần thiết để truy cập dữ liệu của người dùng khác khi gửi yêu cầu đánh giá. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để đảm bảo người gửi yêu cầu có thể truy cập dữ liệu cần thiết. |
| HT-NS-119 | Trường Đánh giá không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị này có thể do trường này chỉ dùng cho mục đích xử lý nội bộ hoặc chưa được đưa vào giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#trường) | cần hỏi khách |
<!-- /model:request_appraisal -->

<!-- model:update_contract_advantage -->
### Cập nhật Phụ cấp hợp đồng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:update_contract_advantage -->

<!-- model:finger_template -->
### Mẫu vân tay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-120 | Trường Template hiện không có trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | Giữ nguyên vì trường này được sử dụng trong hàm Tải lên thiết bị để gửi dữ liệu lên thiết bị. |
| HT-NS-121 | Trường Hoạt động không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để kiểm tra trạng thái hoạt động của mẫu vân tay. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | Giữ nguyên vì trường này được tính toán tự động dựa trên trạng thái của thiết bị và nhân viên. |
| HT-NS-122 | Trường Size Of Finger Template hiện diện trong mã nguồn nhưng không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính năng và dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | cần hỏi khách |
<!-- /model:finger_template -->
