---
title: Nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.employee
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý danh sách nhân viên và các thông tin liên quan
- [Ai thao tác](#phân-quyền): Người dùng
- [Quy trình](#quy-trình): Quản lý thông tin, hợp đồng, chấm công, lương và báo cáo kỹ năng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Launch Plan, Generate, Print Badge, Signature Request, Request Appraisal
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Quản lý nhân viên

## Hỏi đáp nhanh

#### Nhân viên: Làm thế nào để xem báo cáo tăng ca?
Cách hỏi khác: Xem báo cáo tăng ca; Xem báo cáo tăng ca ở đâu?
Hệ thống hiển thị báo cáo tăng ca khi nhấn nút Báo cáo tăng ca. Xem mục Xem báo cáo tăng ca.

#### Nhân viên: Làm thế nào để xem danh sách tài liệu của nhân viên?
Cách hỏi khác: Xem tài liệu nhân viên; Xem danh sách tài liệu
Hệ thống hiển thị danh sách tài liệu liên quan đến nhân viên khi nhấn nút Danh sách tài liệu nhân viên. Xem mục Xem danh sách tài liệu nhân viên.

#### Nhân viên: Làm thế nào để xem sơ đồ tổ chức?
Cách hỏi khác: Xem sơ đồ tổ chức; Xem sơ đồ tổ chức nhân viên
Hệ thống hiển thị sơ đồ tổ chức nhân viên dựa trên điều kiện hiển thị trên màn hình khi nhấn nút Sơ đồ tổ chức nhân viên. Xem mục Xem sơ đồ tổ chức.

#### Nhân viên: Làm thế nào để xem báo cáo kỹ năng đạt yêu cầu?
Cách hỏi khác: Xem báo cáo kỹ năng đạt yêu cầu; Xem báo cáo kỹ năng đạt
Hệ thống hiển thị báo cáo kỹ năng đạt yêu cầu khi nhấn nút Báo cáo kỹ năng đạt yêu cầu. Xem mục Xem báo cáo kỹ năng đạt yêu cầu.

#### Nhân viên: Tại sao tôi không thể xem danh sách ứng viên?
Cách hỏi khác: Tại sao không xem được ứng viên?; Không xem được ứng viên
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### Nhân viên: Làm thế nào để xem báo cáo kỹ năng?
Cách hỏi khác: Xem báo cáo kỹ năng; Xem báo cáo kỹ năng ở đâu?
Hệ thống hiển thị báo cáo kỹ năng khi nhấn nút Báo cáo kỹ năng. Xem mục Xem báo cáo kỹ năng.

#### Nhân viên: Làm thế nào để xem báo cáo kỹ năng chưa đạt?
Cách hỏi khác: Xem báo cáo kỹ năng chưa đạt; Xem báo cáo kỹ năng chưa đạt yêu cầu
Truy cập menu Employees, nhấn nút Báo cáo kỹ năng chưa đạt.
Hệ thống sẽ hiển thị danh sách các báo cáo kỹ năng chưa đạt.
Xem mục Xem báo cáo kỹ năng chưa đạt.

#### Nhân viên: Làm thế nào để xem danh sách ứng viên?
Cách hỏi khác: Xem danh sách ứng viên; Xem ứng viên
Truy cập menu Employees, nhấn nút Danh sách ứng viên khi số lượng ứng viên bằng 0.
Hệ thống sẽ hiển thị danh sách ứng viên.
Xem mục Xem danh sách ứng viên.

#### Nhân viên: Làm thế nào để xem báo cáo tăng ca?
Cách hỏi khác: Xem báo cáo tăng ca; Xem báo cáo làm thêm giờ
Truy cập menu Employees, nhấn nút Báo cáo tăng ca.
Hệ thống sẽ hiển thị báo cáo tăng ca.
Xem mục Xem báo cáo tăng ca.

#### Nhân viên: Làm thế nào để xem danh sách tài liệu của nhân viên?
Cách hỏi khác: Xem tài liệu nhân viên; Xem danh sách tài liệu
Truy cập menu Employees, nhấn nút Danh sách tài liệu nhân viên.
Hệ thống sẽ hiển thị danh sách tài liệu liên quan đến nhân viên.
Xem mục Xem danh sách tài liệu nhân viên.

#### Nhân viên: Làm thế nào để xem báo cáo kỹ năng đạt yêu cầu?
Cách hỏi khác: Xem báo cáo kỹ năng đạt; Xem báo cáo kỹ năng đạt yêu cầu
Truy cập menu Employees, nhấn nút Báo cáo kỹ năng đạt yêu cầu.
Hệ thống sẽ hiển thị báo cáo kỹ năng đạt yêu cầu.
Xem mục Xem báo cáo kỹ năng đạt yêu cầu.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Planning ‣ Configuration ‣ Employees để quản lý danh sách nhân viên.

Các danh mục cần khai báo trước khi sử dụng:
- Người dùng
- Đối tác người dùng
- Giờ làm việc
- Bộ phận
- Công ty
- Quốc gia công ty
- Tỉnh cá nhân
- Quốc gia cá nhân
- Quốc tịch
- Nơi sinh (quốc gia)
- Tài khoản ngân hàng
- Vị trí công việc
- Lý do nghỉ việc
- Tiền tệ
- Quản lý chấm công
- Loại ngày nghỉ hiện tại
- Đối tác liên quan
- Cấp bậc
- Tôn giáo
- Dân tộc
- Quốc gia (Địa chỉ thường trú)
- Tỉnh (Địa chỉ thường trú)
- Quận/Huyện (Địa chỉ thường trú)
- Phường/Xã (Địa chỉ thường trú)
- Quốc gia (Địa chỉ liên lạc)

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ Nhân viên không có trạng thái, các bước chính của chức năng bao gồm:

### Quản lý thông tin và kế hoạch
Người dùng có thể thực hiện các thao tác sau trên hồ sơ Nhân viên:
*   Launch Plan: Thực hiện khi trạng thái không phải là Đang hoạt động.
*   Generate: Tạo mã số thẻ khi trường Mã số Thẻ chưa có giá trị.
*   Print Badge: In thẻ khi trường Mã số Thẻ chưa có giá trị.
*   Xem danh sách tài liệu: Xem danh sách tài liệu của nhân viên.
*   Xem các mục công việc: Xem các mục công việc khi chưa có mục công việc nào.
*   Xem kế hoạch: Xem kế hoạch theo điều kiện trên màn hình.

### Quản lý hợp đồng và đánh giá
*   Xem hợp đồng: Xem hợp đồng khi Kiểu nhân viên không thuộc nhóm Nhân viên, Học sinh, Thực tập sinh.
*   Signature Request: Gửi yêu cầu ký.
*   open_employee_sign_requests: Xem các yêu cầu ký khi Số yêu cầu ký là 0.
*   Request Appraisal: Yêu cầu đánh giá theo điều kiện trên màn hình.
*   Xem đánh giá gần nhất: Xem đánh giá gần nhất theo điều kiện trên màn hình.

### Quản lý chấm công và sự hiện diện
*   Xem chấm công tháng gần nhất: Xem chấm công tháng gần nhất khi Tổng tăng ca là 0.0.
*   Xem tăng ca tháng gần nhất: Xem tăng ca tháng gần nhất khi Tổng tăng ca là 0.0.
*   action_timesheet_from_employee: Xem bảng chấm công khi chưa có bảng chấm công.
*   action_view_finger_template: Xem mẫu vân tay.
*   Reset Attendance Face: Thiết lập lại nhận diện khuôn mặt khi chưa có Attendance Face.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.

### Quản lý lương và phúc lợi
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.

### Báo cáo và kỹ năng
*   View Seniority: Xem thâm niên khi chưa có Ngày HĐ chính thức đầu tiên.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.

### Các chức năng khác
*   action_time_off_dashboard: Xem bảng điều khiển nghỉ phép theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*   action_view_finger_template: Xem mẫu vân tay.
*   action_view_planning: Xem kế hoạch theo điều kiện trên màn hình.
*   action_view_skill_reports: Xem báo cáo kỹ năng.
*   action_view_unmet_skill_report: Xem báo cáo kỹ năng chưa đạt.
*   action_view_qualified_skill_report: Xem báo cáo kỹ năng đạt yêu cầu.
*   action_view_overtime_report: Xem báo cáo tăng ca.
*   action_view_payslips: Xem phiếu lương.
*   action_view_payroll_contribution_registers: Xem đăng ký đóng góp từ lương khi chưa có Đăng ký Đóng góp từ Lương.
*   action_update_employee_hourly_cost: Cập nhật chi phí giờ làm của nhân viên. Hệ thống sẽ tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
*   action_view_resignations: Xem đơn xin thôi việc khi Số lượng Đơn xin thôi việc ≥ 0.
*   action_view_applicants: Xem ứng viên khi Số lượng Ứng viên là 0.
*

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xem sơ đồ tổ chức
1. Truy cập menu Org Chart.
2. Nhấn nút Sơ đồ tổ chức nhân viên.
3. Hệ thống hiển thị sơ đồ tổ chức nhân viên dựa trên điều kiện hiển thị trên màn hình.

### Xem danh sách tài liệu nhân viên
1. Truy cập menu Employees.
2. Nhấn nút Danh sách tài liệu nhân viên.
3. Hệ thống hiển thị danh sách tài liệu liên quan đến nhân viên.

### Xem danh sách ứng viên
1. Truy cập menu Employees.
2. Nhấn nút Danh sách ứng viên khi số lượng ứng viên bằng 0.
3. Hệ thống hiển thị danh sách ứng viên.

### Xem báo cáo kỹ năng
1. Truy cập menu Employees.
2. Nhấn nút Báo cáo kỹ năng.
3. Hệ thống hiển thị báo cáo kỹ năng.

### Xem báo cáo kỹ năng chưa đạt
1. Truy cập menu Employees.
2. Nhấn nút Báo cáo kỹ năng chưa đạt.
3. Hệ thống hiển thị báo cáo kỹ năng chưa đạt.

### Xem báo cáo kỹ năng đạt yêu cầu
1. Truy cập menu Employees.
2. Nhấn nút Báo cáo kỹ năng đạt yêu cầu.
3. Hệ thống hiển thị báo cáo kỹ năng đạt yêu cầu.

### Xem báo cáo tăng ca
1. Truy cập menu Employees.
2. Nhấn nút Báo cáo tăng ca.
3. Hệ thống hiển thị báo cáo tăng ca.

### Xem phiếu lương
1. Truy cập menu Employees.
2. Nhấn nút Phiếu lương.
3. Hệ thống hiển thị danh sách phiếu lương.

### Xem đăng ký đóng góp từ lương
1. Truy cập menu Employees.
2. Nhấn nút Đăng ký Đóng góp từ Lương khi chưa có dữ liệu đăng ký.
3. Hệ thống hiển thị danh sách đăng ký đóng góp từ lương.

### Xem bảng chấm công của nhân viên
1. Truy cập menu Employees.
2. Nhấn nút Bảng chấm công của nhân viên khi chưa có bảng chấm công.
3. Hệ thống hiển thị bảng chấm công của nhân viên.

### Xem mẫu vân tay
1. Truy cập menu Employees.
2. Nhấn nút Xem mẫu vân tay.
3. Hệ thống hiển thị danh sách mẫu vân tay.

### Xem lịch trình làm việc
1. Truy cập menu Employees.
2. Nhấn nút Xem lịch trình làm việc dựa trên điều kiện hiển thị trên màn hình.
3. Hệ thống hiển thị lịch trình làm việc.

### Xem báo cáo tăng ca
1. Truy cập menu Employees.
2. Nhấn nút Báo cáo tăng ca.
3. Hệ thống hiển thị báo cáo tăng ca.

### Xem dữ liệu làm việc
1. Truy cập menu Employees.
2. Nhấn nút Mục công việc khi chưa có mục công việc.
3. Hệ thống hiển thị danh sách mục công việc.

### Xem yêu cầu ký
1. Truy cập menu Employees.
2. Nhấn nút Yêu cầu ký khi số lượng yêu cầu ký bằng 0.
3. Hệ thống hiển thị danh sách yêu cầu ký.

### Xem đơn xin thôi việc
1. Truy cập menu Employees.
2. Nhấn nút Đơn xin thôi việc khi số lượng đơn xin thôi việc lớn hơn hoặc bằng 0.
3. Hệ thống hiển thị danh sách đơn xin thôi việc.

### Xem dữ liệu chấm công tháng gần nhất
1. Truy cập menu Employees.
2. Nhấn nút Giờ làm tháng gần nhất khi tổng giờ làm tháng gần nhất bằng 0.
3. Hệ thống hiển thị dữ liệu giờ làm tháng gần nhất.

### Xem tổng tăng ca
1. Truy cập menu Employees.
2. Nhấn nút Tổng tăng ca khi tổng tăng ca bằng 0.0.
3. Hệ thống hiển thị dữ liệu tổng tăng ca.

### Xem hợp đồng
1. Truy cập menu Employees.
2. Nhấn nút Hợp đồng khi kiểu nhân viên không thuộc nhóm Nhân viên, Học sinh, Thực tập sinh.
3. Hệ thống hiển thị thông tin hợp đồng.

### Xem bảng điều khiển nghỉ phép
1. Truy cập menu Employees.
2. Nhấn nút Bảng điều khiển nghỉ phép dựa trên điều kiện hiển thị trên màn hình.
3. Hệ thống hiển thị bảng điều khiển nghỉ phép.

### Xem thâm niên
1. Truy cập menu Employees.
2. Nhấn nút Xem thâm niên khi chưa có ngày hợp đồng chính thức đầu tiên.
3. Hệ thống hiển thị thông tin thâm niên.

### Cập nhật chi phí giờ làm của nhân viên
1. Truy cập menu Employees.
2. Nhấn nút Cập nhật chi phí giờ làm của nhân viên.
3. Hệ thống tính toán chi phí giờ làm dựa trên dữ liệu phiếu lương và cập nhật vào trường tương ứng.
4. Hệ thống yêu cầu xác nhận trước khi thực hiện.

### Thiết lập kế hoạch
1. Truy cập menu Employees.
2. Nhấn nút Launch Plan khi trạng thái không phải là Đang hoạt động.
3. Hệ thống thực hiện thiết lập kế hoạch.

### In thẻ nhân viên
1. Truy cập menu Employees.
2. Nhấn nút Print Badge khi chưa có Mã số Thẻ.
3. Hệ thống thực hiện lệnh in thẻ.

### Đặt lại nhận diện khuôn mặt
1. Truy cập menu Employees.
2. Nhấn nút Reset Attendance Face khi chưa có dữ liệu Attendance Face.
3. Hệ thống yêu cầu xác nhận trước khi thực hiện.
4. Sau khi xác nhận, nhân viên sẽ phải đăng ký lại khuôn mặt từ ứng dụng di động.

### Yêu cầu đánh giá
1. Truy cập menu Employees.
2. Nhấn nút Request Appraisal dựa trên điều kiện hiển thị trên màn hình.
3. Hệ thống thực hiện yêu cầu đánh giá.

### Xem đánh giá gần nhất
1. Truy cập menu Employees.
2. Nhấn nút Xem đánh giá gần nhất dựa trên điều kiện hiển thị trên màn hình.
3. Hệ thống hiển thị đánh giá gần nhất.

### Yêu cầu ký
1. Truy cập menu Employees.
2. Nhấn nút Signature Request.
3. Hệ thống thực hiện yêu cầu ký.

### Đặt hàng suất ăn
1. Truy cập menu Employees.
2. Nhấn nút Đặt hàng suất ăn.
3. Hệ thống thực hiện đặt hàng suất ăn.

## Kịch bản minh họa

Nhân viên mới được tạo từ hồ sơ tuyển dụng sẽ trải qua quy trình tự động hóa sau:

1. Hệ thống đồng bộ hóa thông tin từ người dùng vào hồ sơ nhân viên gồm: liên kết đối tác làm việc, ID người dùng, hình ảnh và múi giờ.
2. Hệ thống gán tên nhân viên từ tên người dùng nếu trường Tên chưa được cung cấp.
3. Hệ thống loại bỏ liên kết đối tác làm việc của nhân viên cũ nếu người dùng hiện tại được gán cho một nhân viên mới trong cùng công ty.
4. Hệ thống tạo mới bản ghi nhân viên ở trạng thái mới.
5. Hệ thống xóa bộ nhớ đệm quy tắc truy cập để cập nhật cấu trúc phân cấp nhân viên mới.
6. Hệ thống gửi thông báo cho ứng viên nếu nhân viên được tạo từ hồ sơ tuyển dụng.
7. Hệ thống cập nhật thiết bị chấm công chưa được ánh xạ cho công ty của nhân viên.
8. Hệ thống tạo các bản ghi chấm công cho các ngày nghỉ lễ toàn cầu sau ngày tạo nhân viên.
9. Hệ thống áp dụng quy định tài khoản phải trả cho nhân viên Việt Nam.
10. Hệ thống tạo mới các dòng sơ yếu lý lịch dựa trên thông tin công ty và chức danh của nhân viên.
1. Hệ thống cập nhật loại đối tác làm việc và loại công ty dựa trên cấu hình loại đối tác nhân viên.
2. Hệ thống tự động đăng ký người dùng vào các kênh thảo luận của phòng ban nhân viên.
3. Hệ thống tạo ảnh đại diện mặc định nếu nhân viên chưa có ảnh.
4. Hệ thống tạo các liên kết đối tác làm việc cho nhân viên không có liên kết này.
5. Hệ thống cập nhật nhóm quản lý chấm công nếu có thiết lập.

Kết quả:
- Tạo mới nhân viên ở trạng thái mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Tác động phụ:
- Gửi thông báo cho ứng viên.
- Đăng ký kênh thảo luận.
- Tạo ảnh đại diện.
- Tạo bản ghi sơ yếu lý lịch.
- Cập nhật thiết bị chấm công.
- Cập nhật nhóm quản lý chấm công.
- Tạo bản ghi chấm công nghỉ lễ.

### Xem đơn xin thôi việc của nhân viên

Khi nhân viên có đơn xin thôi việc, quản lý có thể xem danh sách đơn theo các bước sau:

1. Hệ thống xác định danh sách đơn xin thôi việc của nhân viên.
2. Hệ thống thiết lập bộ lọc hiển thị đơn xin thôi việc dựa trên danh sách đã xác định.
3. Hệ thống mở cửa sổ hiển thị đơn xin thôi việc.
4. Nếu danh sách đơn xin thôi việc có nhiều hơn 1 bản ghi, hệ thống hiển thị danh sách các đơn này.
5. Nếu danh sách đơn xin thôi việc chỉ có 1 bản ghi, hệ thống mở trực tiếp biểu mẫu của đơn xin thôi việc đó.

Kết quả:
- Mở cửa sổ hiển thị đơn xin thôi việc.
- Trạng thái và bút toán: chưa xác định [?].

> **Lưu ý:** Hệ thống chỉ thực hiện các bước này khi Số lượng Đơn xin thôi việc ≥ 0.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (194 trường); 19 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên nhân viên | Employee Name | Hiển thị tên của nhân viên. | Chuẩn Odoo |
| Người dùng | User | Xác định người dùng quản lý hồ sơ. | Chuẩn Odoo |
| Đối tác người dùng | User's partner | Liên kết với đối tác người dùng. | Chuẩn Odoo |
| Đang hoạt động | Active | Xác định trạng thái hoạt động của nhân viên. | Chuẩn Odoo |
| Giờ làm việc | Resource Calendar Id | Thiết lập lịch làm việc của nhân viên. | Chuẩn Odoo |
| Bộ phận | Department Id | Xác định bộ phận làm việc của nhân viên. | Chuẩn Odoo |
| Công ty | Company Id | Xác định công ty chủ quản. | Chuẩn Odoo |
| Quốc gia công ty | Company Country | Xác định quốc gia của công ty. | Chuẩn Odoo |
| Mã Quốc gia | Company Country Code | Hiển thị mã quốc gia của công ty. | Chuẩn Odoo |
| Số nhà, đường cá nhân | Private Street | Lưu trữ địa chỉ thường trú của nhân viên. | Chuẩn bị ghi đè |
| Số nhà, đường cá nhân 2 | Private Street2 | Lưu trữ địa chỉ liên lạc của nhân viên. | Chuẩn bị ghi đè |
| Thành phố cá nhân | Private City | Lưu trữ thành phố của nhân viên. | Chuẩn Odoo |
| Tỉnh cá nhân | Private State | Lưu trữ tỉnh của nhân viên. | Chuẩn bị ghi đè |
| Zip cá nhân | Private Zip | Lưu trữ mã bưu chính cá nhân. | Chuẩn Odoo |
| Quốc gia cá nhân | Private Country | Lưu trữ quốc gia của nhân viên. | Chuẩn bị ghi đè |
| Điện thoại cá nhân | Private Phone | Lưu trữ số điện thoại cá nhân. | Chuẩn Odoo |
| Email cá nhân | Private Email | Lưu trữ email cá nhân. | Chuẩn Odoo |
| Ngôn ngữ | Lang | Xác định ngôn ngữ sử dụng. | Chuẩn Odoo |
| Quốc tịch | Nationality (Country) | Xác định quốc tịch của nhân viên. | Chuẩn bị ghi đè |
| Giới tính | Gender | Xác định giới tính của nhân viên. | Chuẩn Odoo |
| Tình trạng hôn nhân | Marital Status | Xác định tình trạng hôn nhân. | Chuẩn bị ghi đè |
| Tên đầy đủ vợ/chồng | Spouse Complete Name | Lưu trữ tên đầy đủ của vợ hoặc chồng. | Chuẩn bị ghi đè |
| Ngày sinh vợ/ chồng | Spouse Birthdate | Lưu trữ ngày sinh của vợ hoặc chồng. | Chuẩn bị ghi đè |
| Số trẻ em phụ thuộc | Number of Dependent Children | Số lượng trẻ em phụ thuộc. | Chuẩn bị ghi đè |
| Nơi sinh | Place of Birth | Lưu trữ nơi sinh của nhân viên. | Chuẩn Odoo |
| Nơi sinh (quốc gia) | Country of Birth | Xác định quốc gia nơi sinh. | Chuẩn bị ghi đè |
| Ngày sinh | Date of Birth | Lưu trữ ngày sinh của nhân viên. | Chuẩn Odoo |
| Số an sinh xã hội | SSN No | Lưu trữ số an sinh xã hội. | Chuẩn Odoo |
| Số bảo hiểm xã hội | SIN No | Lưu trữ số bảo hiểm xã hội. | Chuẩn Odoo |
| Số CMND | Identification No | Lưu trữ số CMND. | Chuẩn Odoo |
| Số hộ chiếu | Passport No | Lưu trữ số hộ chiếu. | Chuẩn Odoo |
| Tài khoản ngân hàng | Bank Account Number | Lúc chọn tài khoản ngân hàng để nhận lương. | Chuẩn bị ghi đè |
| Số giấy phép LĐ | Work Permit No | Lưu trữ số giấy phép lao động. | Chuẩn Odoo |
| Số Visa | Visa No | Lưu trữ số Visa. | Chuẩn Odoo |
| Ngày hết hạn visa | Visa Expiration Date | Lưu trữ ngày hết hạn Visa. | Chuẩn Odoo |
| Ngày hết hạn giấy phép lao động | Work Permit Expiration Date | Lưu trữ ngày hết hạn giấy phép lao động. | Chuẩn Odoo |
| Giấy phép LĐ | Work Permit | Lưu trữ tệp tin giấy phép lao động. | Chuẩn Odoo |
| work_permit_name | work_permit_name | Lưu trữ tên giấy phép lao động. | Chuẩn Odoo |
| Cấp chứng chỉ | Certificate Level | Xác định loại chứng chỉ. | Chuẩn Odoo |
| Lĩnh vực nghiên cứu | Field of Study | Lưu trữ lĩnh vực nghiên cứu. | Chuẩn Odoo |
| Trường học | School | Lưu trữ thông tin trường học. | Chuẩn Odoo |
| Tên liên hệ | Contact Name | Lưu thông tin người liên hệ khẩn cấp. | Chuẩn Odoo |
| Số điện thoại | Contact Phone | Lưu số điện thoại liên hệ khẩn cấp. | Chuẩn Odoo |
| Khoảng cách Nhà-Nơi làm | Home-Work Distance | Lưu khoảng cách từ nhà đến nơi làm việc. | Chuẩn Odoo |
| Kiểu nhân viên | Employee Type | Phân loại kiểu nhân viên và ảnh hưởng đến lịch sử hợp đồng. | Chuẩn Odoo |
| Vị trí công việc | Job Id | Chọn vị trí công việc của nhân viên. | Chuẩn Odoo |
| Cấp dưới trực tiếp | Direct subordinates | Quản lý danh sách cấp dưới trực tiếp. | Chuẩn Odoo |
| Thẻ | Tags | Gán các thẻ phân loại cho nhân viên. | Chuẩn Odoo |
| Mã số Thẻ | Badge ID | Mã định danh nhân viên dùng để nhận diện. | Chuẩn Odoo |
| MÃ SỐ | PIN | Mã số dùng để điểm danh hoặc đổi ca. | Chuẩn Odoo |
| Lý do nghỉ việc | Departure Reason | Chọn lý do nhân viên nghỉ việc. | Chuẩn Odoo |
| Thông tin bổ sung | Additional Information | Ghi chú thông tin bổ sung khi nghỉ việc. | Chuẩn Odoo |
| Ngày khỏi hành | Departure Date | Ngày nhân viên chính thức nghỉ việc. | Chuẩn Odoo |
| Biển số xe riêng | Private Car Plate | Lưu biển số xe riêng của nhân viên. | Chuẩn Odoo |
| Tiền tệ | Currency Id | Chọn loại tiền tệ sử dụng. | Chuẩn Odoo |
| Thuộc tính | Properties | Lưu các thuộc tính bổ sung của nhân viên. | Chuẩn Odoo |
| Complaint | Complaint | Quản lý danh sách khiếu nại. | Tùy chỉnh Xboss |
| Quản lý chấm công | Attendance Manager Id | Chỉ định người quản lý chấm công. | Chuẩn Odoo |
| Trạng thái Chấm công | Attendance Status | Hiển thị trạng thái chấm công gần nhất. | Chuẩn Odoo |
| Giờ làm tháng gần nhất | Hours Last Month | Lưu số giờ làm việc của tháng trước. | Chuẩn Odoo |
| Giờ làm hôm nay | Hours Today | Lưu số giờ làm việc trong ngày hôm nay. | Chuẩn Odoo |
| Hiển thị giờ làm tháng gần nhất | Hours Last Month Display | Hiển thị số giờ làm việc tháng trước. | Chuẩn Odoo |
| Tổng tăng ca | Total Overtime | Tính tổng số giờ tăng ca. | Chuẩn Odoo |
| Hợp đồng Lao động | Employee Contracts | Quản lý danh sách hợp đồng lao động. | Chuẩn Odoo |
| Lịch không khớp | Calendar Mismatch | Cảnh báo lịch làm việc không khớp. | Chuẩn Odoo |
| Số lượng hợp đồng | Contract Count | Số lượng hợp đồng hiện có. | Chuẩn Odoo |
| Lịch không khớp | Contract Warning | Cảnh báo về hợp đồng hiện hành. | Chuẩn Odoo |
| Ngày HĐ chính thức đầu tiên | First Contract Date | Ngày bắt đầu hợp đồng chính thức đầu tiên. | Chuẩn bị ghi đè |
| Loại ngày nghỉ hiện tại | Current Time Off Type | Loại ngày nghỉ hiện tại của nhân viên. | Chuẩn Odoo |
| Chi phí theo giờ | Hourly Cost | Tính toán chi phí theo giờ làm việc. | Chuẩn bị ghi đè |
| Dòng CV | Resume lines | Quản lý các dòng trong hồ sơ năng lực. | Chuẩn Odoo |
| Kỹ năng | Skills | Quản lý các kỹ năng của nhân viên. | Chuẩn Odoo |
| Có mục công việc | Has Work Entries | Xác nhận có mục công việc hay không. | Chuẩn Odoo |
| Tài liệu NS | HR Documents | Quản lý danh sách tài liệu nhân sự. | Tùy chỉnh Xboss |
| SL tài liệu NV | Employee Document Count | Số lượng tài liệu nhân sự hiện có. | Tùy chỉnh Xboss |
| Ngày đánh giá kế tiếp | Next Appraisal Date | Ngày đánh giá nhân sự kế tiếp. | Tùy chỉnh Xboss |
| Ngày đánh giá cuối cùng | Last Appraisal Date | The date of the last appraisal | Tùy chỉnh Xboss |
| Đối tác liên quan | Related Partner Id | Liên kết với đối tác liên quan. | Tùy chỉnh Xboss |
| Số đánh giá đang diễn ra | Ongoing Appraisal Count | Số lượng đánh giá đang diễn ra. | Tùy chỉnh Xboss |
| Số đánh giá | Appraisal Count | Tổng số lần đánh giá nhân sự. | Tùy chỉnh Xboss |
| Số lượng mục tiêu chưa hoàn thành | Uncomplete Goals Count | Số lượng mục tiêu chưa hoàn thành. | Tùy chỉnh Xboss |
| Đánh giá | Appraisal Ids | Danh sách các đánh giá của nhân viên. | Tùy chỉnh Xboss |
| Code | Code | Mã định danh của nhân viên. | Tùy chỉnh Xboss |
| Mã số thuế cá nhân | Personal Tax Code | Mã số thuế cá nhân của nhân viên. | Tùy chỉnh Xboss |
| Cấp trên | Superiors | Danh sách quản lý trực tiếp và gián tiếp. | Tùy chỉnh Xboss |
| Những người Huấn luyện | Coaches | Danh sách những người huấn luyện. | Tùy chỉnh Xboss |
| Quê quán | Place of Origin | Quê quán của nhân viên. | Tùy chỉnh Xboss |
| Chế độ ngày phép năm | Annual Leave Days | Số ngày phép năm được hưởng. | Tùy chỉnh Xboss |
| Cấp bậc | Grade Id | Cấp bậc của nhân viên. | Tùy chỉnh Xboss |
| Người thân | Related | Danh sách người thân của nhân viên. | Tùy chỉnh Xboss |
| Số người phụ thuộc khác | Other Dependant | Số lượng người phụ thuộc khác. | Tùy chỉnh Xboss |
| Tổng số người phụ thuộc | Total Dependant | Tổng số người phụ thuộc. | Tùy chỉnh Xboss |
| Kiểu quan hệ | Relation Type | Kiểu quan hệ trong trường hợp khẩn cấp. | Tùy chỉnh Xboss |
| Tôn giáo | Religion | Tôn giáo của nhân viên. | Tùy chỉnh Xboss |
| Dân tộc | Ethnic | Dân tộc của nhân viên. | Tùy chỉnh Xboss |
| Quốc gia (Địa chỉ thường trú) | Permanent Country | Quốc gia của địa chỉ thường trú. | Tùy chỉnh Xboss |
| Tỉnh (Địa chỉ thường trú) | Permanent State | Tỉnh của địa chỉ thường trú. | Tùy chỉnh Xboss |
| Quận/Huyện (Địa chỉ thường trú) | Permanent District | Quận/Huyện của địa chỉ thường trú. | Tùy chỉnh Xboss |
| Phường/Xã (Địa chỉ thường trú) | Permanent Ward | Phường/Xã của địa chỉ thường trú. | Tùy chỉnh Xboss |
| Số nhà, đường (Địa chỉ thường trú) | Permanent Street | Số nhà và đường của địa chỉ thường trú. | Tùy chỉnh Xboss |
| Quốc gia (Địa chỉ liên lạc) | Temporary Country | Quốc gia của địa chỉ liên lạc. | Tùy chỉnh Xboss |
| Tỉnh (Địa chỉ liên lạc) | Temporary State | Tỉnh của địa chỉ liên lạc. | Tùy chỉnh Xboss |
| Quận/Huyện (Địa chỉ liên lạc) | Temporary District | Quận/Huyện của địa chỉ liên lạc. | Tùy chỉnh Xboss |
| Phường/Xã (Địa chỉ liên lạc) | Temporary Ward | Phường/Xã của địa chỉ liên lạc. | Tùy chỉnh Xboss |
| Số nhà, đường (Địa chỉ liên lạc) | Temporary Street | Số nhà và đường của địa chỉ liên lạc. | Tùy chỉnh Xboss |
| Ngày hiệu lực(BHXH) | Effective Date of Social Insurance | Ngày bắt đầu hiệu lực bảo hiểm xã hội. | Tùy chỉnh Xboss |
| Số BHYT | Health No. | Số thẻ bảo hiểm y tế. | Tùy chỉnh Xboss |
| Ngày hiệu lực(BHYT) | Effective Date of Health Insurance | Ngày bắt đầu hiệu lực bảo hiểm y tế. | Tùy chỉnh Xboss |
| Ngày hiệu lực(CĐ) | Effective Date of Join Union | Ngày bắt đầu hiệu lực công đoàn. | Tùy chỉnh Xboss |
| Ngày hiệu lực(GT) | Effective Date of Deduction Itself | Ngày bắt đầu hiệu lực giảm trừ. | Tùy chỉnh Xboss |
| Nghỉ thai sản | Maternity Leave | Trạng thái đang nghỉ thai sản. | Tùy chỉnh Xboss |
| Ngày bắt đầu (thai sản) | Maternity Leave Start Date | Ngày bắt đầu nghỉ thai sản. | Tùy chỉnh Xboss |
| Ngày kết thúc (thai sản) | Maternity Leave End Date | Ngày kết thúc nghỉ thai sản. | Tùy chỉnh Xboss |
| Ngày hiệu lực (CCCD) | Identification Date | Ngày cấp thẻ căn cước công dân. | Tùy chỉnh Xboss |
| Ngày hết hạn (CCCD) | Identification Expire Date | Ngày hết hạn thẻ căn cước công dân. | Tùy chỉnh Xboss |
| Nơi cấp (CCCD) | Identification Place | - | Tùy chỉnh Xboss |
| Ngày cấp (Passport) | Passport Date | Ngày cấp hộ chiếu. | Tùy chỉnh Xboss |
| Ngày hết hạn (Passport) | Passport Expire Date | Ngày hết hạn hộ chiếu. | Tùy chỉnh Xboss |
| Nơi cấp (Passport) | Passport Place | Nơi cấp hộ chiếu. | Tùy chỉnh Xboss |
| Vai trò | Role Id | Vai trò của nhân viên. | Tùy chỉnh Xboss |
| Department Sequence | Department Sequence | Số thứ tự của phòng ban. | Tùy chỉnh Xboss |
| Job Title Sequence | Job Title Sequence | Số thứ tự của chức danh. | Tùy chỉnh Xboss |
| Khen thưởng | Awards | Danh sách các khen thưởng. | Tùy chỉnh Xboss |
| Hiển thị khen thưởng | Show Award | Hiển thị thông tin khen thưởng. | Tùy chỉnh Xboss |
| Chữ ký được yêu cầu | Requested Signatures | Danh sách các yêu cầu ký. | Tùy chỉnh Xboss |
| Số yêu cầu ký | Sign Request Count | Số lượng yêu cầu ký. | Tùy chỉnh Xboss |
| Kỷ luật | Disciplines | Danh sách các hình thức kỷ luật. | Tùy chỉnh Xboss |
| Hiển thị kỷ luật | Show Discipline | Hiển thị thông tin kỷ luật. | Tùy chỉnh Xboss |
| Ngày sinh (Ngày trong tháng) | Day of Birth | Ngày sinh trong tháng. | Tùy chỉnh Xboss |
| Tháng sinh | Month of Birth | Tháng sinh. | Tùy chỉnh Xboss |
| Năm sinh | Year of Birth | Năm sinh. | Tùy chỉnh Xboss |
| Sinh Nhật Theo Tuần | Birthday By Week | - | Tùy chỉnh Xboss |
| Đơn xin thôi việc | Resignations | Danh sách đơn xin thôi việc. | Tùy chỉnh Xboss |
| SL Đơn xin thôi việc | Resignations Count | Số lượng đơn xin thôi việc. | Tùy chỉnh Xboss |
| Đã thôi việc | Resigned | Trạng thái đã thôi việc. | Tùy chỉnh Xboss |
| Suất ăn | Meals | Danh sách các suất ăn. | Tùy chỉnh Xboss |
| Số suất ăn | Meals Count | Số lượng suất ăn. | Tùy chỉnh Xboss |
| Chức danh Hiện hành | Rank Id | Chức danh hiện tại. | Tùy chỉnh Xboss |
| Chức danh mục tiêu kế tiếp | Next Rank Id | Chức danh mục tiêu kế tiếp. | Tùy chỉnh Xboss |
| Shift Schedule | Shift Schedule | Danh sách lịch trình ca làm việc. | Tùy chỉnh Xboss |
| Bảo hiểm phúc lợi | Welfare insurances | Danh sách bảo hiểm phúc lợi. | Tùy chỉnh Xboss |
| Vai trò mặc định | Default Planning Role Id | Vai trò mặc định khi lập lịch. | Tùy chỉnh Xboss |
| Qui tắc | Planning Role Ids | Danh sách các quy tắc vai trò. | Tùy chỉnh Xboss |
| Token bảo mật | Security Token | Mã bảo mật của nhân viên. | Tùy chỉnh Xboss |
| Chi phí | Expense | Người quản lý chi phí. | Chuẩn Odoo |
| Có bảng chấm công | Has Timesheet | Trạng thái có bảng chấm công. | Chuẩn Odoo |
| Máy chấm công chưa khớp | Unmapped Machines | Danh sách máy chấm công chưa khớp. | Tùy chỉnh Xboss |
| Được tạo từ máy chấm công | Created from Device | Trạng thái tạo từ máy chấm công. | Tùy chỉnh Xboss |
| Mẫu vân tay | Finger Template | Danh sách mẫu vân tay. | Tùy chỉnh Xboss |
| Mẫu vân tay | Finger Templates | Số lượng mẫu vân tay. | Tùy chỉnh Xboss |
| Người dùng thiết bị được khớp | Mapped Device Users | Danh sách người dùng thiết bị. | Tùy chỉnh Xboss |
| Quá trình công tác | Reclassifies | Danh sách quá trình công tác. | Tùy chỉnh Xboss |
| SL Ứng viên | Applicants Count | Số lượng ứng viên. | Tùy chỉnh Xboss |
| Yêu cầu tuyển dụng | Recruitment Request | Yêu cầu tuyển dụng liên quan. | Tùy chỉnh Xboss |
| Ngày hợp đồng chính thức đầu tiên | First Non-Trial Contract Date | Ngày bắt đầu hợp đồng chính thức đầu tiên. | Tùy chỉnh Xboss |
| Ngày hết hạn HĐ | Termination Date | Ngày chấm dứt làm việc. | Tùy chỉnh Xboss |
| Thâm niên công tác | Seniority | Danh sách thâm niên công tác. | Tùy chỉnh Xboss |
| Thâm niên theo năm | Seniority in years | Số năm thâm niên công tác. | Tùy chỉnh Xboss |
| Thâm niên theo tháng | Seniority in months | Số tháng thâm niên công tác. | Tùy chỉnh Xboss |
| Thâm niên chính thức theo năm | Non-Trial Seniority in years | Số năm thâm niên chính thức. | Tùy chỉnh Xboss |
| Thâm niên chính thức theo tháng | Non-Trial Seniority in months | Tính thời gian làm việc chính thức theo tháng. | Tùy chỉnh Xboss |
| Thông điệp Thâm niên | Seniority Message | - | Tùy chỉnh Xboss |
| Kỹ năng Bắt buộc theo Chức vụ | Job Position Skills Required | Xác định yêu cầu kỹ năng bắt buộc cho chức vụ. | Tùy chỉnh Xboss |
| Destination Location | Destination Location | - | Tùy chỉnh Xboss |
| Tài khoản Tạm ứng | Advance Account | Chọn tài khoản dùng cho các nghiệp vụ tạm ứng. | Tùy chỉnh Xboss |
| Attendance Face | Attendance Face | - | Tùy chỉnh Xboss |
| Phiếu lương | Payslips | Danh sách các phiếu lương của nhân viên. | Tùy chỉnh Xboss |
| Số lượng phiếu lương | Payslips Count | Số lượng phiếu lương đã phát hành. | Tùy chỉnh Xboss |
| Đóng góp từ Lương cho bên thứ 3 | Payroll Contribution to 3rd-Party | Danh sách đăng ký đóng góp từ lương. | Tùy chỉnh Xboss |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | Số lượng đăng ký đóng góp từ lương. | Tùy chỉnh Xboss |
| Dòng phân tích thuế thu nhập cá nhân | Personal Income Tax Analysis Lines | Danh sách các dòng phân tích thuế thu nhập cá nhân. | Tùy chỉnh Xboss |
| Tiền tệ Hợp đồng Hiện hành | Current Contract Currency | Chọn loại tiền tệ cho hợp đồng. | Tùy chỉnh Xboss |
| Lương Tổng hiện hành | Current Gross Salary | Số tiền lương tổng hiện hành của nhân viên. | Tùy chỉnh Xboss |
| Vùng hành chính | Administrative Region | - | Tùy chỉnh Xboss |
| Nhận lương chuyển khoản | Salary Transfer Via Bank | - | Tùy chỉnh Xboss |
| Bắt buộc chấm công PoW | PoW Timesheet Required | Yêu cầu chấm công PoW khi nghỉ phép. | Tùy chỉnh Xboss |
| Quê quán | Home Town | Địa chỉ quê quán của nhân viên. | Tùy chỉnh Xboss |
| SĐT vợ/chồng | Spouse Mobile | Số điện thoại liên lạc của vợ hoặc chồng. | Tùy chỉnh Xboss |
| Tham gia BHTNLĐ | Accident Insruance | - | Tùy chỉnh Xboss |
| CCCD/Số định danh | Identity Card No. | Số định danh cá nhân hoặc căn cước công dân. | Tùy chỉnh Xboss |
| Ngày cấp (CCCD) | Identity date | Ngày cấp của thẻ căn cước công dân. | Tùy chỉnh Xboss |
| Ngày hết hạn (CCCD) | Identity expire date | Ngày hết hạn của thẻ căn cước công dân. | Tùy chỉnh Xboss |
| Nơi cấp (CCCD) | Identity place | Nơi cấp thẻ căn cước công dân. | Tùy chỉnh Xboss |
| Loại hồ sơ | Employee Option | - | Tùy chỉnh Xboss |
| Phân loại | Department Type | - | Tùy chỉnh Xboss |
| Nhập thủ công ngày HĐ đầu tiên | Is Manual Input First Contract Date | - | Tùy chỉnh Xboss |
| Người giới thiệu | Recommender | Tên người giới thiệu nhân viên. | Tùy chỉnh Xboss |
| Cân nặng | Weight | Số cân nặng của nhân viên. | Tùy chỉnh Xboss |
| Chiều cao | Height | Số chiều cao của nhân viên. | Tùy chỉnh Xboss |
| Nơi khám chữa bệnh | Hospital | - | Tùy chỉnh Xboss |
| Có dị tật | Has Deformity | - | Tùy chỉnh Xboss |
| Dị tật | Deformity | - | Tùy chỉnh Xboss |
| Công trường | Construction Site | - | Tùy chỉnh Xboss |
| Gói thầu phụ trách | Responsible Packages | Danh sách các gói thầu nhân viên phụ trách. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên nhân viên | Tự lấy | lấy từ chứng từ liên quan; gán thêm khi lưu mới; điền khi đổi Người dùng | Luôn bắt buộc trên màn hình | Khóa khi luôn khóa trên một số màn hình |
| Người dùng | Tự lấy | lấy từ chứng từ liên quan | - | Khóa khi luôn khóa trên một số màn hình |
| Đối tác người dùng | Tự lấy | lấy từ Người dùng | - | Luôn sửa được |
| Đang hoạt động | Tự lấy | mặc định True; lấy từ chứng từ liên quan | - | Luôn sửa được |
| Giờ làm việc | Người dùng nhập | - | - | Luôn sửa được |
| Bộ phận | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Công ty | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Quốc gia công ty | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Mã Quốc gia | Tự lấy | lấy từ Quốc gia công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số nhà, đường cá nhân | Tự tính | tự tính từ Số nhà, đường (Địa chỉ thường trú), Phường/Xã (Địa chỉ thường trú), Quận/Huyện (Địa chỉ thường trú), Tỉnh (Địa chỉ thường trú) (có lưu) | - | Luôn sửa được |
| Số nhà, đường cá nhân 2 | Tự tính | tự tính từ Số nhà, đường (Địa chỉ liên lạc), Phường/Xã (Địa chỉ liên lạc), Quận/Huyện (Địa chỉ liên lạc), Tỉnh (Địa chỉ liên lạc) (có lưu) | - | Luôn sửa được |
| Thành phố cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Tỉnh cá nhân | Tự tính | tự tính từ Tỉnh (Địa chỉ thường trú) (có lưu) | - | Luôn sửa được |
| Zip cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia cá nhân | Tự tính | tự tính từ Quốc gia (Địa chỉ thường trú) (có lưu) | - | Luôn sửa được |
| Điện thoại cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Email cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Ngôn ngữ | Người dùng nhập | - | - | Luôn sửa được |
| Quốc tịch | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Giới tính | Người dùng nhập | - | - | Luôn sửa được |
| Tình trạng hôn nhân | Tự tính | mặc định Chưa kết hôn; tự tính từ Người thân (có lưu) | - | Luôn sửa được |
| Tên đầy đủ vợ/chồng | Tự tính | tự tính từ Người thân, Tình trạng hôn nhân (có lưu) | - | Luôn sửa được |
| Ngày sinh vợ/ chồng | Tự tính | tự tính từ Người thân, Tình trạng hôn nhân (có lưu) | - | Luôn sửa được |
| Số trẻ em phụ thuộc | Tự tính | tự tính từ Người thân (có lưu) | - | Luôn sửa được |
| Nơi sinh | Người dùng nhập | - | - | Luôn sửa được |
| Nơi sinh (quốc gia) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Ngày sinh | Người dùng nhập | - | - | Luôn sửa được |
| Số an sinh xã hội | Người dùng nhập | - | - | Luôn sửa được |
| Số bảo hiểm xã hội | Người dùng nhập | - | - | Luôn sửa được |
| Số CMND | Người dùng nhập | - | - | Luôn sửa được |
| Số hộ chiếu | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản ngân hàng | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Số giấy phép LĐ | Người dùng nhập | - | - | Luôn sửa được |
| Số Visa | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn visa | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn giấy phép lao động | Người dùng nhập | - | - | Luôn sửa được |
| Giấy phép LĐ | Người dùng nhập | - | - | Luôn sửa được |
| work_permit_name | Tự tính | tự tính từ Tên nhân viên, Số giấy phép LĐ | - | Luôn sửa được |
| Cấp chứng chỉ | Người dùng nhập | mặc định Khác | - | Luôn sửa được |
| Lĩnh vực nghiên cứu | Người dùng nhập | - | - | Luôn sửa được |
| Trường học | Người dùng nhập | - | - | Luôn sửa được |
| Tên liên hệ | Người dùng nhập | - | - | Luôn sửa được |
| Số điện thoại | Người dùng nhập | - | - | Luôn sửa được |
| Khoảng cách Nhà-Nơi làm | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu nhân viên | Người dùng nhập | mặc định Nhân viên | Luôn bắt buộc | Luôn sửa được |
| Vị trí công việc | Người dùng nhập | - | - | Luôn sửa được |
| Cấp dưới trực tiếp | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Mã số Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| MÃ SỐ | Người dùng nhập | - | - | Luôn sửa được |
| Lý do nghỉ việc | Người dùng nhập | - | - | Luôn sửa được |
| Thông tin bổ sung | Người dùng nhập | - | - | Luôn sửa được |
| Ngày khỏi hành | Người dùng nhập | - | - | Luôn sửa được |
| Biển số xe riêng | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Complaint | Người dùng nhập | - | - | Luôn sửa được |
| Quản lý chấm công | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái Chấm công | Tự tính | tự tính từ Có mặt lần cuối | - | Luôn sửa được |
| Giờ làm tháng gần nhất | Tự tính | tự tính | - | Luôn sửa được |
| Giờ làm hôm nay | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị giờ làm tháng gần nhất | Tự tính | tự tính | - | Luôn sửa được |
| Tổng tăng ca | Tự tính | tự tính từ Chấm công | - | Luôn sửa được |
| Hợp đồng Lao động | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Lịch không khớp | Tự lấy | lấy từ Hợp đồng Hiện hành | - | Luôn sửa được |
| Số lượng hợp đồng | Tự tính | tự tính | - | Luôn sửa được |
| Lịch không khớp | Tự tính | tự tính từ Hợp đồng Hiện hành (có lưu) | - | Luôn sửa được |
| Ngày HĐ chính thức đầu tiên | Tự tính | tự tính từ Nhập thủ công ngày HĐ đầu tiên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Loại ngày nghỉ hiện tại | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí theo giờ | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Dòng CV | Người dùng nhập | - | - | Luôn sửa được |
| Kỹ năng | Người dùng nhập | - | - | Luôn sửa được |
| Có mục công việc | Tự tính | tự tính | - | Luôn sửa được |
| Tài liệu NS | Người dùng nhập | - | - | Luôn sửa được |
| SL tài liệu NV | Tự tính | tự tính | - | Luôn sửa được |
| Ngày đánh giá kế tiếp | Tự tính | tự tính từ Số đánh giá đang diễn ra (có lưu) | - | Luôn sửa được |
| Ngày đánh giá cuối cùng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đối tác liên quan | Tự tính | tự tính | - | Luôn sửa được |
| Số đánh giá đang diễn ra | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số đánh giá | Tự tính | tự tính từ Đánh giá (có lưu) | - | Luôn sửa được |
| Số lượng mục tiêu chưa hoàn thành | Tự tính | tự tính | - | Luôn sửa được |
| Đánh giá | Người dùng nhập | - | - | Luôn sửa được |
| Code | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Mã số thuế cá nhân | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cấp trên | Tự tính | - | - | Luôn sửa được |
| Những người Huấn luyện | Tự tính | - | - | Luôn sửa được |
| Quê quán | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ ngày phép năm | Người dùng nhập | - | - | Luôn sửa được |
| Cấp bậc | Người dùng nhập | - | - | Luôn sửa được |
| Người thân | Người dùng nhập | - | - | Luôn sửa được |
| Số người phụ thuộc khác | Tự tính | tự tính từ Người thân (có lưu) | - | Luôn sửa được |
| Tổng số người phụ thuộc | Tự tính | tự tính từ Người thân (có lưu) | - | Luôn sửa được |
| Kiểu quan hệ | Người dùng nhập | - | - | Luôn sửa được |
| Tôn giáo | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Dân tộc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Quốc gia (Địa chỉ thường trú) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tỉnh (Địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Quận/Huyện (Địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Phường/Xã (Địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Số nhà, đường (Địa chỉ thường trú) | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia (Địa chỉ liên lạc) | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tỉnh (Địa chỉ liên lạc) | Người dùng nhập | - | - | Luôn sửa được |
| Quận/Huyện (Địa chỉ liên lạc) | Người dùng nhập | - | - | Luôn sửa được |
| Phường/Xã (Địa chỉ liên lạc) | Người dùng nhập | - | - | Luôn sửa được |
| Số nhà, đường (Địa chỉ liên lạc) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực(BHXH) | Người dùng nhập | - | - | Luôn sửa được |
| Số BHYT | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực(BHYT) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực(CĐ) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực(GT) | Người dùng nhập | - | - | Luôn sửa được |
| Nghỉ thai sản | Người dùng nhập | - | - | Luôn sửa được |
| Ngày bắt đầu (thai sản) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc (thai sản) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày cấp (Passport) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn (Passport) | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp (Passport) | Người dùng nhập | - | - | Luôn sửa được |
| Vai trò | Người dùng nhập | - | - | Luôn sửa được |
| Department Sequence | Tự lấy | lấy từ Bộ phận | - | Luôn sửa được |
| Job Title Sequence | Tự lấy | lấy từ Vị trí công việc | - | Luôn sửa được |
| Khen thưởng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Hiển thị khen thưởng | Tự tính | tự tính từ Người dùng | - | Luôn sửa được |
| Chữ ký được yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Số yêu cầu ký | Tự tính | tự tính | - | Luôn sửa được |
| Kỷ luật | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Hiển thị kỷ luật | Tự tính | tự tính từ Người dùng | - | Luôn sửa được |
| Ngày sinh (Ngày trong tháng) | Tự tính | tự tính từ Ngày sinh (có lưu) | - | Luôn sửa được |
| Tháng sinh | Tự tính | tự tính từ Ngày sinh (có lưu) | - | Luôn sửa được |
| Năm sinh | Tự tính | tự tính từ Ngày sinh (có lưu) | - | Luôn sửa được |
| Sinh Nhật Theo Tuần | Người dùng nhập | - | - | Luôn sửa được |
| Đơn xin thôi việc | Người dùng nhập | - | - | Luôn sửa được |
| SL Đơn xin thôi việc | Tự tính | tự tính từ Đơn xin thôi việc (có lưu) | - | Luôn sửa được |
| Đã thôi việc | Tự tính | tự tính từ Đơn xin thôi việc, Hợp đồng Lao động (có lưu) | - | Luôn sửa được |
| Suất ăn | Người dùng nhập | - | - | Luôn sửa được |
| Số suất ăn | Tự tính | tự tính từ Suất ăn | - | Luôn sửa được |
| Chức danh Hiện hành | Người dùng nhập | - | - | Luôn sửa được |
| Chức danh mục tiêu kế tiếp | Người dùng nhập | - | - | Luôn sửa được |
| Shift Schedule | Người dùng nhập | - | - | Luôn sửa được |
| Bảo hiểm phúc lợi | Người dùng nhập | - | - | Luôn sửa được |
| Vai trò mặc định | Tự lấy | lấy từ chứng từ liên quan; điền khi đổi Qui tắc | - | Luôn sửa được |
| Qui tắc | Tự lấy | lấy từ chứng từ liên quan; điền khi đổi Vai trò mặc định | - | Luôn sửa được |
| Token bảo mật | Hệ thống điền | mặc định _default_employee_token | - | Không sửa tay |
| Chi phí | Tự tính | tự tính từ Parent id (có lưu) | - | Luôn sửa được |
| Có bảng chấm công | Tự tính | tự tính | - | Luôn sửa được |
| Máy chấm công chưa khớp | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Được tạo từ máy chấm công | Hệ thống điền | - | - | Không sửa tay |
| Mẫu vân tay | Hệ thống điền | - | - | Không sửa tay |
| Mẫu vân tay | Tự tính | tự tính | - | Luôn sửa được |
| Người dùng thiết bị được khớp | Người dùng nhập | - | - | Luôn sửa được |
| Quá trình công tác | Người dùng nhập | - | - | Luôn sửa được |
| SL Ứng viên | Tự tính | tự tính | - | Luôn sửa được |
| Yêu cầu tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hợp đồng chính thức đầu tiên | Tự tính | tự tính từ Hợp đồng Lao động, Hợp đồng Lao động (có lưu) | - | Luôn sửa được |
| Ngày hết hạn HĐ | Tự tính | tự tính từ Hợp đồng Lao động (có lưu) | - | Luôn sửa được |
| Thâm niên công tác | Hệ thống điền | - | - | Không sửa tay |
| Thâm niên theo năm | Tự tính | tự tính | - | Luôn sửa được |
| Thâm niên theo tháng | Tự tính | tự tính | - | Luôn sửa được |
| Thâm niên chính thức theo năm | Tự tính | tự tính | - | Luôn sửa được |
| Thâm niên chính thức theo tháng | Tự tính | tự tính | - | Luôn sửa được |
| Thông điệp Thâm niên | Tự tính | tự tính | - | Luôn sửa được |
| Kỹ năng Bắt buộc theo Chức vụ | Người dùng nhập | - | - | Luôn sửa được |
| Destination Location | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Tạm ứng | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Attendance Face | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Phiếu lương | Hệ thống điền | - | - | Không sửa tay |
| Số lượng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Đóng góp từ Lương cho bên thứ 3 | Hệ thống điền | - | - | Không sửa tay |
| Đăng ký Đóng góp từ Lương | Tự tính | tự tính | - | Luôn sửa được |
| Dòng phân tích thuế thu nhập cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ Hợp đồng Hiện hành | Tự lấy | lấy từ Hợp đồng Hiện hành | - | Luôn sửa được |
| Lương Tổng hiện hành | Tự lấy | lấy từ Hợp đồng Hiện hành | - | Luôn sửa được |
| Vùng hành chính | Người dùng nhập | - | - | Luôn sửa được |
| Nhận lương chuyển khoản | Người dùng nhập | - | - | Luôn sửa được |
| Bắt buộc chấm công PoW | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Quê quán | Người dùng nhập | - | - | Luôn sửa được |
| SĐT vợ/chồng | Người dùng nhập | - | - | Luôn sửa được |
| Tham gia BHTNLĐ | Người dùng nhập | - | - | Luôn sửa được |
| CCCD/Số định danh | Người dùng nhập | - | - | Luôn sửa được |
| Ngày cấp (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp (CCCD) | Người dùng nhập | - | - | Luôn sửa được |
| Loại hồ sơ | Người dùng nhập | - | - | Luôn sửa được |
| Phân loại | Tự lấy | lấy từ Bộ phận | - | Luôn sửa được |
| Nhập thủ công ngày HĐ đầu tiên | Người dùng nhập | - | - | Luôn sửa được |
| Người giới thiệu | Người dùng nhập | - | - | Luôn sửa được |
| Cân nặng | Người dùng nhập | - | - | Luôn sửa được |
| Chiều cao | Người dùng nhập | - | - | Luôn sửa được |
| Nơi khám chữa bệnh | Người dùng nhập | - | - | Luôn sửa được |
| Có dị tật | Người dùng nhập | - | - | Luôn sửa được |
| Dị tật | Người dùng nhập | - | - | Luôn sửa được |
| Công trường | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Gói thầu phụ trách | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Giới tính:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nam | Giới tính nam |
| Nữ | Giới tính nữ |
| Khác | - |

Giá trị của Tình trạng hôn nhân:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa kết hôn | Chưa kết hôn |
| Đã kết hôn | Đã kết hôn |
| Đồng giới | - |
| Goá | - |
| Ly hôn | - |

Giá trị của Cấp chứng chỉ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tốt nghiệp | Cấp chứng chỉ tốt nghiệp |
| Cử nhân | Cấp chứng chỉ cử nhân |
| Thạc sĩ | Cấp chứng chỉ thạc sĩ |
| Tiến sĩ | Cấp chứng chỉ tiến sĩ |
| Khác | - |

Giá trị của Kiểu nhân viên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | Kiểu nhân viên chính thức |
| Học sinh | Kiểu nhân viên học viên |
| Thực tập sinh | Kiểu nhân viên thực tập |
| Người mua | - |
| Tự do | - |

Giá trị của Trạng thái Chấm công:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đăng xuất | Trạng thái đăng xuất |
| Đăng nhập | Trạng thái đăng nhập |

Giá trị của Sinh Nhật Theo Tuần:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tuần này | Sinh nhật trong tuần này |
| Tuần trước | Sinh nhật tuần trước |
| Tuần tới | Sinh nhật tuần tới |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True; lấy từ chứng từ liên quan
- Quốc tịch: mặc định tính lúc tạo mới [Code]
- Tình trạng hôn nhân: mặc định Chưa kết hôn; tự tính từ Người thân (có lưu)
- Nơi sinh (quốc gia): mặc định tính lúc tạo mới [Code]
- Hoạt động có kế hoạch về GP lao động: mặc định False
- Cấp chứng chỉ: mặc định Khác
- Kiểu nhân viên: mặc định Nhân viên
- Mã màu: mặc định 0
- Chi phí theo giờ: mặc định 0.0
- Tôn giáo: mặc định tính lúc tạo mới [Code]
- Dân tộc: mặc định tính lúc tạo mới [Code]
- Quốc gia (Địa chỉ thường trú): mặc định tính lúc tạo mới [Code]
- Quốc gia (Địa chỉ liên lạc): mặc định tính lúc tạo mới [Code]
- Token bảo mật: mặc định _default_employee_token
- Bắt buộc chấm công PoW: mặc định True
- Công ty: tự điền lúc tạo mới
- Bộ phận: mặc định theo màn hình hoặc nút mở chứng từ
- Công trường: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Người dùng: hệ thống điền Tên nhân viên
- Khi đổi Qui tắc: hệ thống điền Vai trò mặc định
- Khi đổi Vai trò mặc định: hệ thống điền Qui tắc

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên nhân viên (gán thêm khi lưu mới), Tình trạng hôn nhân, Máy chấm công chưa khớp (gán thêm khi lưu mới), Số nhà, đường cá nhân, Số nhà, đường cá nhân 2, Tỉnh cá nhân, Quốc gia cá nhân, Tên đầy đủ vợ/chồng, Ngày sinh vợ/ chồng, Số trẻ em phụ thuộc, Có mặt lần cuối, Lịch không khớp, Ngày HĐ chính thức đầu tiên, Kỹ năng, Ngày đánh giá kế tiếp, Số đánh giá đang diễn ra, Số đánh giá, Mã số thuế cá nhân, Số người phụ thuộc khác, Tổng số người phụ thuộc, Ngày sinh (Ngày trong tháng), Tháng sinh, Năm sinh, SL Đơn xin thôi việc, Đã thôi việc, Chi phí, Ngày hợp đồng chính thức đầu tiên, Ngày hết hạn HĐ, Tài khoản Tạm ứng

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Launch Plan | ẩn khi không Đang hoạt động | Officer: Manage all employees | - | có |
| Generate | ẩn khi Mã số Thẻ | - | Chuẩn Odoo | chưa lập |
| Print Badge | ẩn khi không Mã số Thẻ | - | - | có |
| action_open_last_month_attendances | ẩn khi Giờ làm tháng gần nhất là 0 | hr attendance officer | Chuẩn Odoo | chưa lập |
| action_open_last_month_overtime | ẩn khi Tổng tăng ca là 0.0 | hr attendance officer | Chuẩn Odoo | chưa lập |
| action_open_contract | ẩn khi Kiểu nhân viên không thuộc [Nhân viên, Học sinh, Thực tập sinh] | hr contract manager | Chuẩn Odoo | chưa lập |
| action_time_off_dashboard | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| %(hr_org_chart.action_hr_employee_org_chart)d | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_open_work_entries | ẩn khi không Có mục công việc | - | Chuẩn Odoo | chưa lập |
| %(action_employee_document_context)d | luôn hiện | - | - | có |
| Request Appraisal | ẩn khi theo điều kiện trên màn hình | hr appraisal user | - | có |
| action_open_last_appraisal | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Signature Request | luôn hiện | hr contract manager | - | có |
| open_employee_sign_requests | ẩn khi Số yêu cầu ký là 0 | hr contract manager | Tùy chỉnh Xboss | có |
| action_view_resignations | ẩn khi SL Đơn xin thôi việc ≥ 0 | - | Tùy chỉnh Xboss | có |
| %(hr_employee_action_meal_order_line)d | luôn hiện | hr meal user | - | có |
| action_view_planning | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_timesheet_from_employee | ẩn khi không Có bảng chấm công | hr timesheet user | Chuẩn Odoo | chưa lập |
| action_view_finger_template | luôn hiện | attendance devices manager | Tùy chỉnh Xboss | có |
| action_view_applicants | ẩn khi SL Ứng viên là 0 | hr recruitment user | Tùy chỉnh Xboss | có |
| View Seniority | ẩn khi không Ngày HĐ chính thức đầu tiên | - | Tùy chỉnh Xboss | có |
| action_view_skill_reports | luôn hiện | - | - | có |
| action_view_unmet_skill_report | luôn hiện | - | - | có |
| action_view_qualified_skill_report | luôn hiện | - | - | có |
| action_view_overtime_report | luôn hiện | - | - | có |
| Reset Attendance Face | ẩn khi không Attendance Face | hr manager | Tùy chỉnh Xboss | chưa lập |
| action_view_payslips | luôn hiện | hr payroll user | Tùy chỉnh Xboss | có |
| action_view_payroll_contribution_registers | ẩn khi không Đăng ký Đóng góp từ Lương | hr payroll user | Tùy chỉnh Xboss | có |
| action_update_employee_hourly_cost | luôn hiện | timesheet manager | Tùy chỉnh Xboss | chưa lập |
| hr_org_chart.action_hr_employee_org_chart | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Launch Plan | ẩn khi không Đang hoạt động | Officer: Manage all employees | - | có |
| Print Badge | ẩn khi không Mã số Thẻ | - | - | có |
| action_open_employee_document_list | luôn hiện | Officer: Manage all employees | Tùy chỉnh Xboss | chưa lập |

#### Tạo mới
- Kích hoạt: ghi đè thao tác Tạo mới (tự động khi tạo mới)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống đồng bộ hóa thông tin người dùng (User) vào hồ sơ nhân viên bao gồm: liên kết đối tác làm việc, ID người dùng, hình ảnh và múi giờ.
  2. Hệ thống gán tên nhân viên lấy từ tên người dùng nếu trường Tên không được cung cấp.
  3. Hệ thống loại bỏ liên kết đối tác làm việc của nhân viên cũ nếu người dùng hiện tại được gán cho một nhân viên mới trong cùng công ty.
  4. Hệ thống tạo mới bản ghi nhân viên.
  5. Hệ thống xóa bộ nhớ đệm quy tắc truy cập để cập nhật cấu trúc phân cấp nhân viên mới.
  6. Hệ thống gửi thông báo cho ứng viên nếu nhân viên được tạo từ hồ sơ tuyển dụng.
  7. Hệ thống cập nhật thiết bị chấm công chưa được ánh xạ cho công ty của nhân viên.
  8. Hệ thống tạo các bản ghi chấm công cho các ngày nghỉ lễ toàn cầu sau ngày tạo nhân viên.
  9. Hệ thống áp dụng quy định tài khoản phải trả cho nhân viên Việt Nam.
  10. Hệ thống tạo mới các dòng sơ yếu lý lịch dựa trên thông tin công ty và chức danh của nhân viên.
  11. Hệ thống cập nhật loại đối tác làm việc và loại công ty dựa trên cấu hình loại đối tác nhân viên.
  12. Hệ thống tự động đăng ký người dùng vào các kênh thảo luận của phòng ban nhân viên.
  13. Hệ thống tạo ảnh đại diện mặc định nếu nhân viên chưa có ảnh.
  14. Hệ thống tạo các liên kết đối tác làm việc cho nhân viên không có liên kết này.
  15. Hệ thống cập nhật nhóm quản lý chấm công nếu có thiết lập.
- Dữ liệu tự lấy: Tên lấy từ tên người dùng; Múi giờ lấy từ người dùng; Hình ảnh lấy từ người dùng
- Kết quả: tạo mới Nhân viên ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo cho ứng viên; đăng ký kênh thảo luận; tạo ảnh đại diện; tạo bản ghi sơ yếu lý lịch; cập nhật thiết bị chấm công; cập nhật nhóm quản lý chấm công; tạo bản ghi chấm công nghỉ lễ.
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở yêu cầu ký của nhân viên trên Nhân viên
- Ai được chạy: Quản lý hợp đồng nhân sự. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Số yêu cầu ký là 0
- Các bước xử lý:
  1. Hệ thống tìm kiếm các yêu cầu ký từ hợp đồng của nhân viên
  2. Hệ thống tìm kiếm các yêu cầu ký từ vai trò của nhân viên dựa trên thông tin liên hệ công việc hoặc đối tác liên kết
  3. Hệ thống gộp các yêu cầu ký từ hợp đồng, từ vai trò và các yêu cầu ký trực tiếp của nhân viên
  4. Nếu chỉ có duy nhất một yêu cầu ký, hệ thống chuyển đến tài liệu yêu cầu ký đó
  5. Nếu có nhiều yêu cầu ký, hệ thống hiển thị danh sách yêu cầu ký dưới dạng thẻ (kanban) hoặc dạng bảng (tree) tùy theo quyền hạn của người dùng
- Dữ liệu tự lấy: -
- Kết quả: -; sinh - ở trạng thái -; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem đơn xin thôi việc trên Nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Đơn xin thôi việc ≥ 0
- Các bước xử lý:
  1. Hệ thống xác định danh sách đơn xin thôi việc của nhân viên.
  2. Hệ thống thiết lập bộ lọc hiển thị đơn xin thôi việc dựa trên danh sách đã xác định.
  3. Hệ thống mở cửa sổ hiển thị đơn xin thôi việc.
  4. Nếu danh sách đơn xin thôi việc có nhiều hơn 1 bản ghi, hệ thống hiển thị danh sách các đơn này.
  5. Nếu danh sách đơn xin thôi việc chỉ có 1 bản ghi, hệ thống mở trực tiếp biểu mẫu của đơn xin thôi việc đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ hiển thị đơn xin thôi việc; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phiếu lương trên Nhân viên
- Ai được chạy: hr payroll user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách phiếu lương của nhân viên dựa trên ID nhân viên hiện tại.
  2. Nếu nhân viên có nhiều hơn 1 phiếu lương, hệ thống hiển thị danh sách phiếu lương của nhân viên đó.
  3. Nếu nhân viên chỉ có duy nhất 1 phiếu lương, hệ thống hiển thị trực tiếp phiếu lương đó ở chế độ biểu mẫu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hệ thống mở cửa sổ hiển thị danh sách hoặc biểu mẫu phiếu lương; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem đăng ký đóng góp từ lương trên Nhân viên
- Ai được chạy: hr payroll user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không Đăng ký Đóng góp từ Lương. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem danh sách Đăng ký đóng góp từ Lương của nhân viên hiện tại
- Dữ liệu tự lấy: nhân viên lấy từ bản ghi hiện tại
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem mẫu vân tay trên Nhân viên
- Ai được chạy: attendance devices manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định tổng số bản ghi mẫu vân tay của nhân viên.
  2. Nếu tổng số bản ghi mẫu vân tay khác 1, hệ thống mở cửa sổ hiển thị danh sách các bản ghi mẫu vân tay thuộc về nhân viên này.
  3. Nếu tổng số bản ghi mẫu vân tay bằng 1, hệ thống mở cửa sổ hiển thị biểu mẫu của bản ghi mẫu vân tay duy nhất.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View Seniority
- Kích hoạt: nút View Seniority trên Nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở báo cáo cấp bậc nhân viên với bộ lọc theo danh sách nhân viên đang chọn
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem ứng viên trên Nhân viên
- Ai được chạy: hr recruitment user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: SL Ứng viên là 0. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng ứng viên.
  2. Nếu số lượng ứng viên khác 1, hệ thống thiết lập bộ lọc theo ID nhân viên.
  3. Nếu số lượng ứng viên bằng 1, hệ thống thiết lập chế độ xem dạng biểu mẫu cho ứng viên cụ thể.
  4. Hệ thống thiết lập thông tin mặc định cho đối tác và nhân viên trong ngữ cảnh hiển thị.
- Dữ liệu tự lấy: không có
- Kết quả: không có; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Generate, Reset Attendance Face, action_open_contract, action_open_employee_document_list, action_open_last_month_attendances, action_open_last_month_overtime, action_open_work_entries, action_time_off_dashboard, action_timesheet_from_employee, action_update_employee_hourly_cost.

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code]

Người dùng mở Departure Wizard từ nút Kích hoạt.

Trước khi mở wizard, người dùng cần chọn bản ghi Nhân viên.

Các trường nhập và mặc định trong wizard:
* Lý do nghỉ việc: Luôn bắt buộc, mặc định tính lúc tạo mới [Code].
* Thông tin bổ sung: Không bắt buộc.
* Ngày khỏi hành: Luôn bắt buộc, mặc định tính lúc tạo mới [Code].
* Nhân viên: Luôn bắt buộc, mặc định tính lúc tạo mới [Code].
* Set Contract End Date: Không bắt buộc, mặc định tính lúc tạo mới [Code].
* Hủy đơn nghỉ phép trong tương lai: Không bắt buộc, mặc định True.
* Lưu trữ phân bổ của nhân viên: Không bắt buộc, mặc định True.
* Hủy đánh giá trong tương lai: Không bắt buộc, mặc định True.
* Mẫu mail hủy kế hoạch nhận việc: Không bắt buộc.
* Các nhân viên: Không bắt buộc, mặc định tính lúc tạo mới [Code].
* Lưu trữ người dùng: Không bắt buộc, mặc định True.

Kết quả xử lý của wizard:
* Hệ thống cập nhật Lý do nghỉ việc, Ngày khỏi hành và Thông tin bổ sung dựa trên dữ liệu nhập từ nút Apply.
* Nếu Set Contract End Date được chọn, hệ thống thiết lập ngày nghỉ việc làm ngày kết thúc cho hợp đồng hiện tại và hủy các hợp đồng đang ở trạng thái dự thảo.
* Nếu Hủy đơn nghỉ phép trong tương lai được chọn, hệ thống từ chối các đơn nghỉ phép của nhân viên có ngày đến sau ngày nghỉ việc.
* Nếu Lưu trữ phân bổ của nhân viên được chọn, hệ thống lưu trữ các bản ghi phân bổ của nhân viên.
* Nếu Hủy đánh giá trong tương lai được chọn, hệ thống hủy các đánh giá của nhân viên đang ở trạng thái mới hoặc chờ xử lý.
* Nếu Lưu trữ người dùng được chọn, hệ thống thực hiện đóng kích hoạt tài khoản người dùng của nhân viên.
* Nếu Hủy đơn nghỉ phép trong tương lai được chọn và có các người dùng được thông báo, hệ thống gửi thông báo đẩy về việc nhân viên không đến làm việc và không cần thực hiện kế hoạch nhận việc.
* Hệ thống thực hiện quản lý các tài nguyên lịch trình dựa trên ngày nghỉ việc.
* Nếu không tìm thấy nhân viên khác sử dụng cùng tài khoản người dùng, hệ thống xóa chữ ký của liên hệ công việc.

> **Lưu ý:** Hệ thống không cho phép ngày nghỉ việc trước ngày bắt đầu của hợp đồng hiện tại.

Wizard này không hỗ trợ xử lý hàng loạt. Người dùng có thể hủy thao tác bằng cách không nhấn nút Apply.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày đánh giá kế tiếp | "You cannot set 'Next Appraisal Date' in the past." | [?] |
| Lưu thay đổi Bộ phận, Cấp bậc | "Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employee department or revise the grade's applicable department." | [?] |
| Lưu thay đổi Người thân | "The employee %(name)s can not have both husband and wife at the same time." | [?] |
| Lưu thay đổi Bộ phận, Vai trò | "Department Inconsistency! The role '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the role or the employee department or revise the role's applicable department." | [?] |
| Lưu thay đổi Ngày HĐ chính thức đầu tiên, Ngày hợp đồng chính thức đầu tiên | "The first contract date cannot be later than the actual first contract date in the first non trial contract. Please check and correct the date." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Error: each employee token must be unique" | [?] |
| Lưu thay đổi MÃ SỐ | "The PIN must be a sequence of digits." | [?] |
| Lưu | "You cannot delete an employee with a running contract." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Badge ID must be unique, this one is already assigned to another employee." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A user cannot be linked to multiple employees in the same company." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Tên nhân viên | Khóa khi luôn khóa trên một số màn hình |
| Người dùng | Khóa khi luôn khóa trên một số màn hình |
| Công ty | Khóa khi luôn khóa trên một số màn hình |
| Quốc gia công ty | Không sửa tay (tự tính hoặc tự lấy) |
| Mã Quốc gia | Không sửa tay (tự tính hoặc tự lấy) |
| Tài khoản ngân hàng | Khóa khi theo điều kiện trên màn hình |
| Cấp dưới trực tiếp | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tiền tệ | Không sửa tay (tự tính hoặc tự lấy) |
| Hợp đồng Lao động | Khóa khi luôn khóa trên một số màn hình |
| Ngày HĐ chính thức đầu tiên | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Ngày đánh giá cuối cùng | Khóa khi luôn khóa trên một số màn hình |
| Code | Khóa khi luôn khóa trên một số màn hình |
| Khen thưởng | Khóa khi luôn khóa trên một số màn hình |
| Kỷ luật | Khóa khi luôn khóa trên một số màn hình |
| Token bảo mật | Không sửa tay |
| Được tạo từ máy chấm công | Không sửa tay |
| Mẫu vân tay | Không sửa tay |
| Thâm niên công tác | Không sửa tay |
| Attendance Face | Khóa khi luôn khóa trên một số màn hình |
| Phiếu lương | Không sửa tay |
| Đóng góp từ Lương cho bên thứ 3 | Không sửa tay |

Hệ thống cho phép thêm mới và chỉnh sửa dữ liệu khi các điều kiện kiểm tra sau được thỏa mãn:
*   Ngày đánh giá tiếp theo không được nằm trong quá khứ.
*   Cấp bậc và Vai trò phải nhất quán với phòng ban của nhân viên.
*   Nhân viên không được có cả chồng và vợ cùng lúc.
*   Ngày hợp đồng đầu tiên không được muộn hơn ngày hợp đồng thực tế đầu tiên trong hợp đồng không thử việc đầu tiên.

Hệ thống cho phép xóa chứng từ khi không vi phạm các quy tắc kiểm tra nêu trên.

> **Lưu ý:** Một số trường như Quốc gia công ty, Mã Quốc gia, Tiền tệ, Token bảo mật, Được tạo từ máy chấm công, Mẫu vân tay, Thâm niên công tác, Phiếu lương và Đóng góp từ Lương cho bên thứ 3 không cho phép chỉnh sửa thủ công.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động định kỳ sau:

Kiểm tra hiệu lực giấy phép lao động
- Tần suất: 1 ngày.
- Trạng thái: Theo cấu hình khi cài [?].
- Hành động: Kiểm tra hiệu lực giấy phép lao động của nhân viên.

Thông báo sinh nhật cho quản lý
- Tần suất: 1 ngày.
- Trạng thái: Không hoạt động.
- Hành động: Thông báo cho quản lý về sinh nhật của nhân viên.

Cấp phép nghỉ phép cho hợp đồng
- Tần suất: 1 ngày.
- Trạng thái: Không hoạt động.
- Hành động: Tạo phép nghỉ cho hợp đồng.
- Điều kiện: Thực hiện vào ngày 16 hàng tháng cho các nhân viên không thuộc danh sách mã nhân viên loại trừ.

Nhắc nhở sinh nhật tuần tới
- Tần suất: 1 ngày.
- Trạng thái: Hoạt động.
- Hành động: Gửi nhắc nhở về các nhân viên có sinh nhật vào tuần tới.

#### Hành động tự động
Các hành động sau có thể thực hiện trực tiếp từ giao diện Nhân viên:

- Tạo người dùng: Tạo tài khoản người dùng cho nhân viên.
- In sơ yếu lý lịch: Mở cửa sổ hành động để in sơ yếu lý lịch của nhân viên.
- Yêu cầu đánh giá: Tạo nhiều yêu cầu đánh giá cho nhân viên.
- Xem kế hoạch: Xem kế hoạch làm việc của nhân viên.
- Xóa: Thực hiện hành động xóa nhân viên thông qua cửa sổ xác nhận.
- Đẩy lên máy chấm công bằng TCP/UDP: Thực hiện đẩy dữ liệu nhân viên lên máy chấm công qua giao thức TCP/UDP.

#### Thông báo qua Email
Hệ thống gửi các thông báo sau:

Thông báo sinh nhật nhân viên
- Tiêu đề: [REMINDER] Thông báo danh sách nhân viên có sinh nhật trong tháng [?]/[?]
- Người nhận: Email công việc của nhân viên (nếu không có sẽ gửi đến hr@xboss.com).

Nhân viên: Thông báo nhân viên không đến nhận việc
- Tiêu đề: [TB] Nhân viên [?] sẽ không đến nhận việc.
- Người nhận: Địa chỉ email được chỉ định trong cấu hình.

#### Theo dõi thay đổi
Hệ thống tự động ghi lại lịch sử thay đổi cho các trường sau trên chứng từ Nhân viên:
- Tên nhân viên
- Giờ làm việc
- Bộ phận
- Số nhà, đường cá nhân
- Số nhà, đường cá nhân 2
- Quốc tịch
- Giới tính
- Tình trạng hôn nhân
- Tên đầy đủ vợ/chồng
- Ngày sinh vợ/ chồng
- Số trẻ em phụ thuộc
- Nơi sinh
- Nơi sinh (quốc gia)
- Ngày sinh
- Số an sinh xã hội
- Số bảo hiểm xã hội
- Số CMND
- Số hộ chiếu
- Tài khoản ngân hàng
- Số giấy phép LĐ
- Số Visa
- Ngày hết hạn visa
- Ngày hết hạn giấy phép lao động
- Ghi chú bổ sung
- Cấp chứng chỉ

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi tạo mới Nhân viên, hệ thống tạo Dòng CV của một nhân viên [Code].

Khi thực hiện hành động Lưu trữ, hệ thống tạo Chuyên cần [Code].

Khi thực hiện hành động Thay đổi Chuyên cần, hệ thống tạo Chuyên cần [Code].

Khi thực hiện hành động Xóa nhân viên, hệ thống tạo Tính năng xóa nhân viên [Code].

Khi thực hiện hành động Tạo người dùng trên máy chấm công nếu chưa tồn tại, hệ thống tạo Người dùng trên máy chấm công [Code].

Khi thực hiện hành động Tạo dòng phân tích cho ngày lễ công cộng trong tương lai, hệ thống tạo Dòng phân tích [Code].

Khi thực hiện hành động Phân bổ thời gian nghỉ cho hợp đồng, hệ thống tạo Phân bổ thời gian nghỉ [Code].

Khi thực hiện hành động Gửi thông báo sinh nhật tuần tới, hệ thống tạo chứng từ khác [Code].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Print Badge
* Đường dẫn: Nhân viên > [?]
* Quyền xem: [?]
* Tham số lọc: [?]
* Nguồn dữ liệu: Nhân viên
* Điều kiện chọn dòng: [?]
* Định dạng: PDF
* Khổ giấy: Không có
* In nhiều bản ghi: [?]
* Ngôn ngữ in: [?]
* Lưu bản in thành tệp đính kèm: [?]

### Employee Resume
* Đường dẫn: Nhân viên > [?]
* Quyền xem: [?]
* Tham số lọc: [?]
* Nguồn dữ liệu: Nhân viên
* Điều kiện chọn dòng: [?]
* Định dạng: PDF
* Khổ giấy: [?]
* In nhiều bản ghi: [?]
* Ngôn ngữ in: [?]
* Lưu bản in thành tệp đính kèm: [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr user | có | có | có | có |
| Settings | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự có quyền Đọc, Ghi, Tạo và Xóa đối với Nhân viên. Người dùng thuộc nhóm Hệ thống có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền dựa trên sự kết hợp của quyền mẫu dữ liệu và các nhóm quyền. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.

Mẫu dữ liệu Nhân viên có trường Công ty và áp dụng quy tắc lọc theo công ty. Các nút như Lập kế hoạch, Yêu cầu đánh giá, Yêu cầu ký duyệt và Thiết lập lại nhận diện khuôn mặt được ẩn hoặc hiện dựa trên nhóm quyền. Một số chức năng chạy vượt phân quyền như tính toán ảnh đại diện, tên hiển thị và các hành động liên quan đến chấm công.

Vai trò cụ thể của từng nhóm quyền chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Cấp dưới trực tiếp | Danh sách dòng con của chứng từ | Nhân viên |
| Complaint | Danh sách dòng con của chứng từ | - |
| Chấm công | Danh sách dòng con của chứng từ | Chuyên cần |
| Overtime | Danh sách dòng con của chứng từ | Có mặt quá giờ |
| Hợp đồng Lao động | Danh sách dòng con của chứng từ | Hợp đồng |
| Nhân viên cấp dưới | Danh sách dòng con của chứng từ | Nhân viên |
| Dòng CV | Danh sách dòng con của chứng từ | Dòng CV của một nhân viên |
| Kỹ năng | Danh sách dòng con của chứng từ | Cấp độ kỹ năng cho một nhân viên |
| Tài liệu NS | Danh sách dòng con của chứng từ | Tài liệu nhân viên |
| Đánh giá | Danh sách dòng con của chứng từ | Đánh giá nhân viên |
| Người thân | Danh sách dòng con của chứng từ | Người thân Nhân viên |
| Ứng viên | Danh sách dòng con của chứng từ | Ứng viên |
| Khen thưởng | Danh sách dòng con của chứng từ | Khen thưởng |
| Kỷ luật | Danh sách dòng con của chứng từ | Kỷ luật |
| Đơn xin thôi việc | Danh sách dòng con của chứng từ | Đơn xin thôi việc của nhân viên |
| Suất ăn | Danh sách dòng con của chứng từ | Dòng đặt suất ăn |
| Shift Schedule | Danh sách dòng con của chứng từ | Luân chuyển ca |
| Bảo hiểm phúc lợi | Danh sách dòng con của chứng từ | Bảo hiểm phúc lợi |
| Mẫu vân tay | Danh sách dòng con của chứng từ | Mẫu vân tay |
| Người dùng thiết bị được khớp | Danh sách dòng con của chứng từ | Người dùng trên máy chấm công |
| Quá trình công tác | Danh sách dòng con của chứng từ | Điều chuyển |
| Thâm niên công tác | Danh sách dòng con của chứng từ | Thâm niên nhân viên |
| Phiếu lương | Danh sách dòng con của chứng từ | Phiếu lương |
| Đóng góp từ Lương cho bên thứ 3 | Danh sách dòng con của chứng từ | Đăng ký Đóng góp từ Lương |
| Dòng phân tích thuế thu nhập cá nhân | Danh sách dòng con của chứng từ | Phân tích Thuế thu nhập cá nhân |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_employee.md](../../_tech/HCM/hr_employee.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
