# Đánh giá hiện trạng: HCM

<!-- model:hr_recruitment_request -->
### Yêu cầu tuyển dụng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-001 | Hệ thống kiểm tra quyền quản lý bộ phận khi gán mặc định bộ phận cho yêu cầu tuyển dụng. Nếu người dùng không phải quản lý viên của bộ lậu phận đó, hệ thống trả về giá trị trống. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu bộ phận nhằm mục đích kiểm tra quyền quản lý. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_recruitment_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cụ thể để đảm bảo tính bảo mật của dữ liệu. |
| HT-H-002 | Hệ thống kiểm tra sự tồn tại của yêu cầu tuyển dụng cho một vị trí công việc khi người dùng thực hiện thao tác. Hệ thống sử dụng quyền hệ thống để thực hiện việc tìm kiếm và đếm số lượng yêu cầu tuyển dụng hiện có. | Việc sử dụng quyền hệ thống cho phép truy cập dữ liệu mà người dùng hiện tại không có quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_recruitment_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:hr_recruitment_request -->

<!-- model:hr_applicant -->
### Ứng viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_applicant -->

<!-- model:hr_employee -->
### Nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_employee -->

<!-- model:hr_contract -->
### Hợp đồng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_contract -->

<!-- model:hr_reclassify_employee -->
### Điều chuyển

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-003 | Hệ thống sử dụng quyền hệ thống để truy cập mẫu báo cáo khi thực hiện hành động in báo cáo tổng hợp. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_reclassify_employee.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hệ thống cần truy cập dữ liệu cấu hình mẫu báo cáo trước khi thực hiện kiểm tra quyền sở hữu. |
| HT-H-004 | Hệ thống sử dụng quyền hệ thống để lấy hợp đồng gần nhất của nhân viên nhằm đảm bảo việc lấy dữ liệu hợp đồng cũ không bị chặn bởi quyền truy cập của người dùng. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu hợp đồng, tránh việc hệ thống báo lỗi khi người dùng không có quyền xem hợp tiếp hợp đồng cũ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_reclassify_employee.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý nghiệp vụ. |
<!-- /model:hr_reclassify_employee -->

<!-- model:planning_slot -->
### Ca trực

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:planning_slot -->

<!-- model:planning_sheet -->
### Ca trực

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-005 | Hệ thống thực hiện xóa và cập nhật lại dữ liệu chấm công của nhân viên trong khoảng thời gian quy định khi thực hiện hành động công bố và gửi thông báo. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/planning_sheet.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic nghiệp vụ của Xboss. |
| HT-H-006 | Hệ thống tính toán lại và gửi thông báo cho các yêu cầu điểm danh thủ công khi thực hiện hành động Phát hành và gửi. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/planning_sheet.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:planning_sheet -->

<!-- model:hr_overtime_plan -->
### Lập kế hoạch tăng ca

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_overtime_plan -->

<!-- model:hr_leave -->
### Ngày nghỉ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-007 | Hệ thống gán giá trị cho trường Tên hiển thị dựa trên trường Tên riêng dựa trên quyền hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-H-008 | Họp tác vụ vô hiệu hóa các bản ghi công việc liên quan đến kỳ nghỉ khi người dùng điều chỉnh ngày tháng. | Hất bỏ trạng thái cũ của bản ghi công việc để khớp với trạng thái kỳ nghỉ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:hr_leave -->

<!-- model:hr_leave_allocation -->
### Phân bổ thời gian nghỉ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-009 | Trường Mã phân bổ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave_allocation.md#trường) | Giữ nguyên. |
| HT-H-010 | Hệ thống có chứa các dòng chú thích TODO hoặc FIXME và lệnh in dữ liệu trong mã nguồn. | Việc tồn tại các dòng chú thích này không ảnh hưởng đến nghiệp vụ và tính năng của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave_allocation.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là các ghi chú của lập trình viên. |
<!-- /model:hr_leave_allocation -->

<!-- model:hr_attendance -->
### Chấm công

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-011 | Hệ thống sử dụng quyền hệ thống để truy cập danh sách hợp đồng của nhân viên nhằm đảm bảo lấy được đầy đủ dữ liệu hợp đồng hiện tại. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu hợp chưa xác định [?]. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để truy cập dữ liệu nhân sự. |
| HT-H-012 | Hệ thống kiểm tra và ngăn chặn việc xóa bản ghi chấm công nếu bản ghi đó đã được liên kết với một bản ghi công việc đã được xác nhận. | Đảm bảo tính toàn vẹn của dữ liệu chấm công và công việc. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:hr_attendance -->

<!-- model:hr_work_entry_log_batch -->
### Bảng công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_work_entry_log_batch -->

<!-- model:hr_manual_attendance -->
### Yêu cầu bổ sung chấm công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_manual_attendance -->

<!-- model:user_attendance -->
### Dữ liệu vào/ra

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-013 | Hệ thống thực hiện đồng bộ hóa dữ liệu chấm công của người dùng khi đạt đến giới hạn số lượng bản ghi được cấu hình. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế đồng bộ hóa dữ liệu lớn. |
| HT-H-014 | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu nhân viên và thiết bị chấm công QR, đảm bảo việc ghi nhận dữ liệu từ máy chấm công đến hệ thống được thực hiện thành công. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo tính toàn vẹn của dữ liệu chấm công từ thiết bị ngoại vi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-015 | Hệ thống ghi lại nhật ký lỗi khi quá trình chấm công bằng mã QR gặp lỗi. Việc sử dụng quyền hệ thống tại đây là cần thiết để đảm nhận việc ghi nhật ký lỗi cho thiết bị. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-016 | Hệ thống sử dụng quyền hệ thống để tìm kiếm và tạo mới liên kết giữa người dùng và thiết bị chấm công, đảm bảo việc truy cập dữ liệu liên kết với thiết bị. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-017 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình công ty tại trường Cấu hình bộ sưu tập khuôn mặt. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi truy cập cấu hình hệ thống. |
<!-- /model:user_attendance -->

<!-- model:hr_work_entry_log -->
### Phiếu công

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-018 | Trường Ngày tính toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_work_entry_log.md#trường) | Giữ nguyên vì đây là trường tính toán nội bộ. |
| HT-H-019 | Trường Giờ làm việc trực nhật không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_work_entry_log.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc báo cáo. |
<!-- /model:hr_work_entry_log -->

<!-- model:hr_work_entry -->
### Loại công

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_work_entry -->

<!-- model:hr_payslip -->
### Phiếu lương

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-020 | Hệ thống lấy giá trị mặc định cho Chu kỳ lương từ cấu hình Công ty nếu có, nếu không có sẽ lấy từ tham chiếu mặc định của module. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_payslip.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế bảo vệ dữ liệu. |
<!-- /model:hr_payslip -->

<!-- model:hr_payroll_contribution_register -->
### Đăng ký Đóng góp từ Lương

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-021 | Hệ thống sử dụng tham chiếu cứng đến giao diện phiếu lương để hiển thị thông tin khi người dùng thực hiện hành động xem phiếu lương. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hệ thống trong tương lai nếu cấu hình giao diện thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_payroll_contribution_register.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để đảm bảo hiển thị đúng giao diện mẫu cho phiếu lương. |
| HT-H-022 | Hệ thống sử dụng quyền hệ thống để hiển thị danh sách kết quả tìm kiếm trong chức năng tìm kiếm theo tên. | Hệ thống hiển thị đầy đủ kết quả tìm kiếm cho người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_payroll_contribution_register.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo. |
<!-- /model:hr_payroll_contribution_register -->

<!-- model:hr_payslip_run -->
### Bảng lương

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_payslip_run -->

<!-- model:hr_input_salary_period -->
### Kỳ lương nhập ngoài

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_input_salary_period -->
