---
title: Bảng lương
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: hr.payslip.run
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Bảng lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lô phiếu lương
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo -> Đã xác nhận -> Đóng / Đã huỷ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Generate Payslips, Compute Payslip Batch, Calculate Wages, Verify Payslips, Recompute Overtime Entries, Request Payments, Send by Email, Xem Nhân viên, Xem Hợp đồng, Xem Phiếu lương, Xem Dòng Phiếu lương, Xem Điểm danh, Xem Yêu cầu quy trình, Xem Bút toán, Close, Cancel, Set to Draft
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Payroll

## Hỏi đáp nhanh

#### Bảng lương: Làm thế nào để hủy một bản ghi?
Cách hỏi khác: Hủy bản ghi; Cách hủy phiếu lương
Hệ thống cho phép hủy bản ghi khi trạng thái hiện tại không thuộc [Đã xác nhận, Đóng]. Người dùng chọn nút Cancel và xác nhận thông báo hệ thống để chuyển trạng thái sang Đã huỷ.
Xem mục Hủy phiếu lương.

#### Bảng lương: Tại sao không thể hủy bản ghi khi nó đang ở trạng thái Đã xác nhận?
Cách hỏi khác: Lỗi không cho hủy; Tại sao không hủy được
Hệ thống ngăn chặn việc hủy khi bản ghi đang ở trạng thái Đã xác nhận hoặc Đóng. Nút Cancel chỉ hoạt động khi trạng thái không thuộc [Đã xác nhận, Đóng].
Xem mục Hủy phiếu lương.

#### Bảng lương: Nút Cancel có tác dụng gì đối với các bút toán kế toán?
Cách hỏi khác: Cancel bút toán; Hủy bút toán khi hủy bản ghi
Hệ thống kiểm tra các bút toán liên quan đến phiếu lương có đang được đối chiếu hay không. Nếu có bút toán đã đối chiếu và người dùng có quyền kế toán, hệ thống tự động gỡ bỏ đối chiếu trước khi thực hiện hủy và xóa bỏ các bút toán này khỏi hệ thống.
Xem mục Cancel.

#### Bảng lương: Làm thế nào để đóng một bản ghi?
Cách hỏi khác: Đóng bản ghi; Cách đóng phiếu lương
Hệ thống cho phép đóng bản ghi khi trạng thái hiện tại khác Đã xác nhận. Người dùng chọn nút Close để thực hiện.
Xem mục Xác nhận và đóng phiếu lương.

#### Bảng lương: Làm thế nào để tính toán và chuẩn bị dữ liệu cho phiếu lương?
Cách hỏi khác: Tính toán phiếu lương; Cách chuẩn bị dữ liệu
Người dùng chọn nút Generate Payslips khi phiếu lương ở trạng thái khác Dự thảo. Hệ thống thực hiện tính toán và chuẩn bị dữ liệu cho phiếu lương.
Xem mục Tạo mới và tính toán phiếu lương.

#### Bảng lương: Làm thế nào để xem thông tin hợp đồng của nhân viên?
Cách hỏi khác: Xem hợp đồng; Xem thông tin hợp đồng
Người dùng chọn nút Xem hợp đồng với quyền hr contract manager để xem thông tin hợp đồng. Hệ thống hiển thị thông tin chi tiết theo từng loại dữ liệu được chọn.
Xem mục Xem thông tin liên quan.

#### Bảng lương: Hệ thống có cho phép xóa chứng từ khi ở trạng thái Dự thảo không?
Cách hỏi khác: Xóa bản ghi khi đang ở bản thảo; Xóa chứng từ ở trạng thái Dự thảo
Có, chứng từ được phép xóa khi ở trạng thái Dự thảo.
Xem mục Sửa và xóa theo trạng thái.

#### Bảng lương: Ai có quyền xem thông tin hợp đồng và phiếu lương?
Cách hỏi khác: Quyền xem hợp đồng; Quyền xem phiếu lương
Người dùng có quyền hr contract manager được xem thông tin hợp đồng và người dùng có quyền Officer được xem danh sách phiếu lương, chi tiết các dòng trong phiếu lương.
Xem mục Xem thông tin liên quan.

#### Bảng lương: Hệ thống có tự động chạy định kỳ cho Bảng lương không?
Cách hỏi khác: Chạy tự động cho Bảng lương; Lập lịch chạy tự động
Hệ thống không có cấu hình chạy tự động định kỳ cho Bảng lương.
Xem mục Tự động chạy và thông báo.

#### Bảng lương: Khi bấm nút Cancel, hệ thống xử lý như thế nào với các bút toán đã đối chiếu?
Cách hỏi khác: Hủy bút toán đã đối chiếu; Xử lý bút toán khi hủy phiếu lương
Nếu có bút toán đã đối chiếu, hệ thống tự động gỡ bỏ đối chiếu nếu người dùng có quyền kế toán, nếu không có quyền kế toán hệ thống sẽ báo lỗi. Sau đó hệ thống xác định các bút toán đang ở trạng thái Đã đăng, thực hiện hủy và xóa bỏ chúng khỏi hệ thống.
Xem mục Nút bấm và chức năng.

#### Bảng lương: Bút toán được tạo ra khi phát sinh Bảng lương lấy tài khoản từ đâu?
Cách hỏi khác: Tài khoản Nợ/Có của bút toán; Nguồn tài khoản bút toán
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

#### Bảng lương: Báo cáo PaySlip Batch (PDF) lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo PaySlip Batch; Điều kiện chọn dòng báo cáo
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Truy cập vào menu Payroll ‣ Payslips ‣ Payslips Batches để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
* Công ty
* Chu kỳ lương
* Tiền tệ
* Sổ nhật ký Lương

Các trường bắt buộc phải nhập khi tạo mới bao gồm:
* Tên
* Từ ngày
* Đến ngày
* Công ty
* Chu kỳ lương
* Sổ nhật ký Lương

Không có quy định về cách cấp số chứng từ.

## Quy trình

Dự thảo -> Đã xác nhận -> Đóng / Đã huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Verify Payslips | - | Không có Phiếu lương hoặc Tình trạng khác Dự thảo |
| - | Đã huỷ | Cancel | - | Tình trạng không thuộc [Đã xác nhận, Đóng] |
| - | Dự thảo | Set to Draft | - | Tình trạng khác Đã huỷ |
| - | Đóng | Close | - | Tình trạng khác Đã xác nhận |
| - | - | Generate Payslips | - | Tình trạng khác Dự thảo |
| - | - | Check Payslip Duplication | - | Không có Phiếu lương hoặc Tình trạng khác Dự thảo |
| - | - | Compute Payslip Batch | - | Không có Phiếu lương hoặc Tình trạng khác Dự thảo |
| - | - | Calculate Wages | - | Không có Phiếu lương hoặc Tình trạng khác Dự thảo |
| - | - | Recompute Overtime Entries | - | Không có Phiếu lương hoặc Tình trạng khác Dự thảo |
| - | - | Request Payments | - | Tình trạng thuộc [Đã huỷ, Dự thảo] hoặc không có Các bút toán |
| - | - | Send by Email | - | Luôn |
| - | - | Xem Nhân viên | - | Luôn |
| - | - | Xem Hợp đồng | hr contract manager | Luôn |
| - | - | Xem Phiếu lương | Officer | Luôn |
| - | - | Xem Dòng Phiếu lương | Officer | Luôn |
| - | - | Xem Dòng kế hoạch tăng ca | - | Không có SL Bản ghi Tăng ca |
| - | - | Xem Bút toán | account user | Luôn |
| - | - | Xem Điểm danh | - | Không có Số lần có mặt |
| - | - | Xem Yêu cầu quy trình | - | SL đề nghị là 0 |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới và tính toán phiếu lương
1. Chọn nút Generate Payslips khi phiếu lương ở trạng thái khác Dự thảo.
2. Chọn nút Compute Payslip Batch khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
3. Chọn nút Calculate Wages khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
4. Chọn nút Verify Payslips khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
5. Chọn nút Recompute Overtime Entries khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
6. Chọn nút Request Payments khi trạng thái thuộc [Đã huỷ, Dự thảo] hoặc không có Các bút toán.
Kết quả: Hệ thống thực hiện tính toán và chuẩn bị dữ liệu cho phiếu lương.

### Xem thông tin liên quan
1. Chọn nút Xem nhân viên để xem thông tin nhân viên.
2. Chọn nút Xem hợp đồng (yêu cầu quyền hr contract manager) để xem thông tin hợp đồng.
3. Chọn nút Xem phiếu lương (yêu cầu quyền Officer) để xem danh sách phiếu lương.
4. Chọn nút Xem dòng phiếu lương (yêu cầu quyền Officer) để xem chi tiết các dòng trong phiếu lương.
5. Chọn nút Xem kế hoạch tăng ca khi không có SL Bản ghi Tăng ca.
6. Chọn nút Xem sự hiện diện khi không có Số lần có mặt.
7. Chọn nút Xem yêu cầu quy trình khi SL đề nghị là 0.
8. Chọn nút Xem bút toán kế toán (yêuúc quyền account user) để xem các bút toán liên quan.
Kết quả: Hệ thống hiển thị thông tin chi tiết theo từng loại dữ liệu được chọn.

### Xác nhận và đóng phiếu lương
1. Chọn nút Close khi trạng thái khác Đã xác nhận.
2. Chọn nút Send by Email để gửi phiếu lương qua email.
Kết quả: Phiếu lương được đóng hoặc gửi đi thành công.

### Hủy phiếu lương
1. Chọn nút Cancel khi trạng thái không thuộc [Đã xác nhận, Đóng].
2. Xác nhận thông báo hệ thống sẽ hủy tất cả phiếu lương của lô này.
Kết quả: Phiếu lương được chuyển sang trạng thái Đã huỷ.

### Đưa về bản thảo
1. Chọn nút Set to Draft khi trạng thái khác Đã huỷ.
Kết quả: Phiếu lương được đưa về trạng thái Dự thảo để chỉnh sửa.

> **Lưu ý:** Các thao tác tính toán và xác minh chỉ thực hiện được khi phiếu lương đang ở trạng thái phù hợp như quy định trong từng mục.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xác nhận và yêu cầu thanh toán

Kịch bản này mô tả quy trình từ khi lập Bảng lương ở trạng thái Dự thảo cho đến khi tạo yêu cầu thanh toán.

Các bước thực hiện:
1. Người dùng tạo Bảng lương với trạng thái Dự thảo.
2. Người dùng nhấn nút Verify Payslips.
3. Hệ thống thực hiện các bước sau:
   - Lọc các Phiếu lương đang ở trạng thái Dự thảo.
   - Xác nhận các Phiếu lương này.
   - Xác định các Bảng lương có cấu hình tạo bút toán theo công ty và thực hiện tạo bút toán.
   - Xác nhận các Phiếu lương thuộc nhóm có cấu hình tạo bút toán.
   - Xác định các Bảng lương có cấu hình quy tắc tạo bút toán theo công ty và thực hiện tạo bút toán.
   - Xác nhận các Phiếu lương thuộc nhóm có cấu hình quy tắc tạo bút toán.
   - Xác nhận các Phiếu lương còn lại.
4. Hệ thống cập nhật trạng thái Bảng lương thành Đã xác nhận.
5. Người dùng nhấn nút Request Payments.
6. Hệ thống xác định danh sách bút toán liên quan đến bản ghi được chọn.
7. Hệ thống xác định đối tác từ thông tin công ty của bút toán hoặc từ danh sách đối tác trong các dòng của bút toán.
8. Hệ thống mở cửa sổ yêu cầu thanh toán với các thông tin mặc định:
   - Tên: Request Payment - [Tên các bản ghi]
   - Đối tác: Đối tác đã xác định
   - Loại tiền tệ: Loại tiền tệ của bản ghi đầu tiên
   - Công ty: Công ty của bản ghi đầu tiên
   - Loại miền: payment_requisition

Kết quả:
- Trạng thái Bảng lương chuyển từ Dự thảo sang Đã xác nhận.
- Hệ thống sinh cửa sổ yêu cầu thanh toán.
- Bút toán được tạo với các tài khoản Nợ/Có lấy từ các trường cấu hình chưa xác định [?].

Số liệu minh họa:
- Giả sử Bảng lương có các bút toán liên quan với đối tác là "Công ty A".
- Hệ thống tự động lấy đối tác là "Công ty A" để điền vào cửa sổ yêu cầu thanh toán.

### Kịch bản hủy Bảng lương

Kịch bản này mô tả quy trình hủy một Bảng lương khi chưa thực hiện các bước đóng hoặc xác nhận.

Các bước thực hiện:
1. Người dùng chọn Bảng lương đang ở trạng thái Dự thảo hoặc Đã huỷ (không thuộc trạng thái Đã xác nhận hoặc Đóng).
2. Người dùng nhấn nút Cancel.
3. Hệ thống thực hiện các bước sau:
   - Kiểm tra các bút toán kế toán liên quan đến phiếu lương có đang được đối chiếu hay không.
   - Nếu có bút toán đã đối chiếu và người dùng có quyền kế toán, hệ thống tự động gỡ bỏ đối chiếu.
   - Hệ thống xác định các bút toán liên quan đang ở trạng thái Đã đăng.
   - Hệ thống hủy các bút toán này và xóa bỏ chúng khỏi hệ thống.
   - Hệ thống hủy các phiếu lương thuộc lô này.
   - Hệ thống cập nhật trạng thái Bảng lương thành Đã huỷ.

Kết quả:
- Trạng thái Bảng lương chuyển thành Đã huỷ.
- Các bút toán liên quan bị xóa khỏi hệ thống.
- Bút toán Nợ/Có được xử lý theo trường cấu hình chưa xác định [?].

Số liệu minh họa:
- Giả sử Bảng lương đang ở trạng thái Dự thảo.
- Sau khi nhấn Cancel, trạng thái hiển thị là Đã huỷ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (31 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Lương tháng 13 | 13th-Month Pay | Lương tháng 13 | Tùy chỉnh Xboss |
| Lương tháng 13 cho năm | 13th-Month Pay Year | Lương tháng 13 cho năm | Tùy chỉnh Xboss |
| Bao gồm thử việc khi tính lương tháng 13 | 13th-Month Pay Incl. Trial | Bao gồm thử việc khi tính lương tháng 13 | Tùy chỉnh Xboss |
| Phiếu lương | Payslips | Phiếu lương | Tùy chỉnh Xboss |
| Số lượng phiếu lương | Payslips Count | Số lượng phiếu lương | Tùy chỉnh Xboss |
| Tình trạng | Status | Tình trạng | Tùy chỉnh Xboss |
| Từ ngày | Date From | Từ ngày | Tùy chỉnh Xboss |
| Đến ngày | Date To | Đến ngày | Tùy chỉnh Xboss |
| Hoàn trả (Credit Note) | Credit Note | Hoàn trả (Credit Note) | Tùy chỉnh Xboss |
| Công ty | Company | Công ty | Tùy chỉnh Xboss |
| Chu kỳ lương | Salary Cycle | Chu kỳ lương | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Tiền tệ | Tùy chỉnh Xboss |
| Dòng Phiếu lương | Payslip Lines | Dòng Phiếu lương | Tùy chỉnh Xboss |
| SL Dòng phiếu lương | Payslip Lines Count | SL Dòng phiếu lương | Tùy chỉnh Xboss |
| Thực lĩnh của Nhân viên | Employees's Net Income | Thực lĩnh của Nhân viên | Tùy chỉnh Xboss |
| SL Hợp đồng | Contracts Count | SL Hợp đồng | Tùy chỉnh Xboss |
| SL Nhân viên | Employees Count | SL Nhân viên | Tùy chỉnh Xboss |
| Chi phí Công ty | Company Cost | Chi phí Công ty | Tùy chỉnh Xboss |
| Cảnh báo công xung đột | Warning We Conflict Text | Cảnh báo công xung đột | Tùy chỉnh Xboss |
| Cảnh báo công không xác thực | Warning We No Validate Text | Cảnh báo công không xác thực | Tùy chỉnh Xboss |
| Cảnh báo công không tồn tại | Warning We No Exists Text | Cảnh báo công không tồn tại | Tùy chỉnh Xboss |
| Dòng Kế hoạch Tăng ca | Overtime Plan Lines | Dòng Kế hoạch Tăng ca | Tùy chỉnh Xboss |
| SL Bản ghi Tăng ca | Overtime Entries Count | SL Bản ghi Tăng ca | Tùy chỉnh Xboss |
| Sổ nhật ký Lương | Salary Journal | Sổ nhật ký Lương | Tùy chỉnh Xboss |
| SL Bút toán Kế toán | Journal Entries Count | SL Bút toán Kế toán | Tùy chỉnh Xboss |
| Ngày kế toán | Accounting Date | Ngày kế toán | Tùy chỉnh Xboss |
| Có mặt | Attendances | Có mặt | Tùy chỉnh Xboss |
| Số lần có mặt | Attendance Entries Count | Số lần có mặt | Tùy chỉnh Xboss |
| Các bút toán | Account Moves | Các bút toán | Tùy chỉnh Xboss |
| SL đề nghị | Request Count | SL đề nghị | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | gán thêm khi lưu mới; tự tính từ Từ ngày, Lương tháng 13, Lương tháng 13 cho năm (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Lương tháng 13 | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Lương tháng 13 cho năm | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Lương tháng 13 | Khóa khi Tình trạng khác Dự thảo |
| Bao gồm thử việc khi tính lương tháng 13 | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Phiếu lương | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Số lượng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Tình trạng | Hệ thống điền | mặc định Dự thảo | - | Không sửa tay |
| Từ ngày | Tự tính | tự tính từ Công ty, Lương tháng 13, Lương tháng 13 cho năm, Chu kỳ lương (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Đến ngày | Tự tính | tự tính từ Từ ngày, Công ty, Lương tháng 13, Lương tháng 13 cho năm (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Hoàn trả (Credit Note) | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Chu kỳ lương | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Công ty (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Dòng Phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| SL Dòng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Thực lĩnh của Nhân viên | Tự tính | tự tính từ Phiếu lương (có lưu) | - | Luôn sửa được |
| SL Hợp đồng | Tự tính | tự tính | - | Luôn sửa được |
| SL Nhân viên | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí Công ty | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cảnh báo công xung đột | Tự tính | tự tính | - | Luôn sửa được |
| Cảnh báo công không xác thực | Tự tính | tự tính | - | Luôn sửa được |
| Cảnh báo công không tồn tại | Tự tính | tự tính | - | Luôn sửa được |
| Dòng Kế hoạch Tăng ca | Tự tính | tự tính | - | Luôn sửa được |
| SL Bản ghi Tăng ca | Tự tính | tự tính | - | Luôn sửa được |
| Sổ nhật ký Lương | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| SL Bút toán Kế toán | Tự tính | tự tính | - | Luôn sửa được |
| Ngày kế toán | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Có mặt | Tự tính | tự tính | - | Luôn sửa được |
| Số lần có mặt | Tự tính | tự tính | - | Luôn sửa được |
| Các bút toán | Người dùng nhập | - | - | Luôn sửa được |
| SL đề nghị | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo. |
| Đã xác nhận | Chứng từ đã được phê duyệt và xác nhận. |
| Ðóng | - |
| Đã huỷ | Chứng từ không còn giá trị sử dụng. |

## Giá trị tự động điền

Lúc tạo mới:
- Lương tháng 13 cho năm: mặc định tính lúc tạo mới [Code]
- Tình trạng: mặc định Dự thảo
- Công ty: mặc định tính lúc tạo mới [Code]
- Chu kỳ lương: mặc định tính lúc tạo mới [Code]; tự tính từ Công ty (có lưu)
- Sổ nhật ký Lương: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chu kỳ lương, Tên (gán thêm khi lưu mới), Tên, Từ ngày, Đến ngày, Thực lĩnh của Nhân viên, Chi phí Công ty

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Generate Payslips | ẩn khi Tình trạng khác Dự thảo | - | - | có |
| Set to Draft | ẩn khi Tình trạng khác Đã huỷ | - | Tùy chỉnh Xboss | có |
| Check Payslip Duplication | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Compute Payslip Batch | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Calculate Wages | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Verify Payslips | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Close | ẩn khi Tình trạng khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Send by Email | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Cancel | ẩn khi Tình trạng không thuộc [Đã xác nhận, Ðóng] | - | Tùy chỉnh Xboss | có |
| action_view_employees | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_contracts | luôn hiện | hr contract manager | Tùy chỉnh Xboss | chưa lập |
| action_view_payslips | luôn hiện | Officer | Tùy chỉnh Xboss | có |
| action_view_payslip_lines | luôn hiện | Officer | Tùy chỉnh Xboss | chưa lập |
| Recompute Overtime Entries | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| action_view_overtime_plan_lines | ẩn khi không SL Bản ghi Tăng ca | - | Tùy chỉnh Xboss | chưa lập |
| action_view_account_moves | luôn hiện | account user | Tùy chỉnh Xboss | có |
| action_view_attendance | ẩn khi không Số lần có mặt | - | Tùy chỉnh Xboss | chưa lập |
| action_view_workflow_request | ẩn khi SL đề nghị là 0 | - | Tùy chỉnh Xboss | có |
| Request Payments | ẩn khi Tình trạng thuộc [Đã huỷ, Dự thảo] hoặc không Các bút toán | - | Tùy chỉnh Xboss | có |

#### Cancel
- Kích hoạt: nút Cancel trên Bảng lương
- Ai được chạy: không xác định [?]
- Điều kiện trước: Tình trạng không thuộc [Đã xác nhận, Đóng]
- Các bước xử lý:
  1. Hệ thống kiểm tra các bút toán kế toán liên quan đến phiếu lương có đang được đối chiếu (reconciled) hay không.
  2. Nếu có bút toán đã đối chiếu:
     - Nếu người dùng có quyền kế toán, hệ thống tự động gỡ bỏ đối chiếu của các bút toán đó.
     - Nếu người dùng không có quyền kế toán, hệ thống báo lỗi: "You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following accounting entries first."
  3. Hệ thống xác định các bút toán liên quan đang ở trạng thái Đã đăng (posted).
  4. Hệ thống thực hiện hủy các bút toán này và xóa bỏ chúng khỏi hệ thống.
  5. Hệ thống thực hiện hủy các phiếu lương thuộc lô này.
  6. Hệ thống cập nhật trạng thái của Bảng lương thành Đã huỷ.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã huỷ; sinh không có; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Verify Payslips
- Kích hoạt: nút Verify Payslips trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Phiếu lương không phải là Dự thảo hoặc Tình trạng khác Dự thảo.
- Các bước xử lý:
  1. Lọc các Phiếu lương có trạng thái là Dự thảo.
  2. Thực hiện xác nhận Phiếu lương cho các Phiếu lương đã lọc với ngữ cảnh bỏ qua tính toán bảng lương.
  3. Xác định các Bảng lương có cấu hình tạo bút toán theo công ty.
  4. Thực hiện tạo bút toán cho các Bảng lương thuộc nhóm có cấu hình tạo bút toán.
  5. Thực hiện xác nhận Phiếu lương cho các Bảng lương thuộc nhóm có cấu hình tạo bút toán (bỏ qua việc tạo bút toán).
  6. Xác định các Bảng lương có cấu hình quy tắc tạo bút toán theo công ty.
  7. Thực hiện tạo bút toán cho các Bảng lương thuộc nhóm có cấu hình quy tắc tạo bút toán.
  8. Thực hiện xác nhận Phiếu lương cho các Bảng lương thuộc nhóm có cấu hình quy tắc tạo bút toán (bỏ qua việc tạo bút toán).
  9. Thực hiện xác nhận Phiếu lương cho các Bảng lương còn lại.
  10. Cập nhật trạng thái Bảng lương thành Đã xác nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái Bảng lương đổi thành Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Request Payments
- Kích hoạt: nút Request Payments trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Trạng thái phải là Dự thảo.
  - Phải có bút toán.
  - Nếu chọn nhiều bản ghi, các bản ghi phải cùng loại tiền tệ.
  - Nếu chọn nhiều bản ghi, các bản ghi phải cùng công ty.
  - Hệ thống báo "Payslips Batches was not in cancel state." nếu trạng thái là Đã huỷ.
  - Hệ thống báo "Payslips Batches has no Journal Entries. Please create Journal Entries first." nếu không có bút toán.
  - Hệ thống báo "You can only request payment for one currency at a time." nếu khác loại tiền tệ.
  - Hệ thống báo "You can only request payment for one company at a time." nếu khác công ty.
  - Hệ thống báo "Payslips Batches was not in draft state." nếu không phải trạng thái Dự thảo.
- Các bước xử lý:
  1. Hệ thống xác định danh sách bút toán liên quan đến các bản ghi được chọn.
  2. Hệ thống xác định đối tác từ thông tin công ty của bút toán hoặc từ danh sách đối tác trong các dòng của bút toán.
  3. Hệ thống mở cửa sổ yêu cầu thanh toán với các thông tin mặc định:
     - Tên: Request Payment - [Tên các bản ghi]
     - Đối tác: Đối tác đã xác định
     - Loại tiền tệ: Loại tiền tệ của bản ghi đầu tiên
     - Công ty: Công ty của bản ghi đầu tiên
     - Loại miền: payment_requisition
- Dữ liệu tự lấy: Đối tác lấy từ bút toán liên quan
- Kết quả: sinh cửa sổ yêu cầu thanh toán (Request Payments)
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách bút toán trên Bảng lương
- Ai được chạy: account user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách bút toán từ các phiếu liên quan
  2. Hệ thống lấy danh sách bút toán từ các bút toán hiện tại của bảng lương
  3. Hệ thống gộp danh sách bút toán từ cả hai nguồn và loại bỏ các bút toán trùng lặp
  4. Hệ thống mở giao diện danh sách bút toán với bộ lọc lọc theo danh sách ID đã gộp
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách bút toán; không sinh chứng từ mới; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Đã huỷ
- Các bước xử lý:
  1. Hệ thống gọi hàm xử lý để chuyển các phiếu lương liên quan sang trạng thái Dự thảo
  2. Hệ thống cập nhật trạng thái của Bảng lương thành Dự thảo
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Dự thảo; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Close
- Kích hoạt: nút Close trên Bảng lương / khi lưu
- Ai được chạy: không xác định [?]
- Điều kiện trước: Tình trạng khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của Bảng lương thành Đóng.
  2. Hệ thống lọc các phiếu lương có trạng thái khác Đã hoàn thành và cập nhật trạng thái của các phiếu lương này thành Đã hoàn thành.
  3. Hệ thống gửi thông báo kiểm tra phiếu lương.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đóng; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email thông báo kiểm tra phiếu lương
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Bảng lương ở trạng thái Dự thảo có các phiếu lương chưa hoàn thành -> Nhấn Close -> Trạng thái Bảng lương là Đóng và các phiếu lương được cập nhật thành Đã hoàn thành.

- Kích hoạt: nút Xem danh sách chứng từ chi phí trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL đề nghị là 0
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán kế toán liên quan đến Bảng lương.
  2. Hệ thống tìm kiếm các chứng từ chi phí có dòng kế toán thuộc danh sách bút toán vừa lấy.
  3. Hệ thống mở cửa sổ hiển thị danh sách các chứng từ chi phí dựa trên các dòng kế toán tìm được.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ hiển thị danh sách chứng từ chi phí; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách phiếu lương trên Bảng lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động mở cửa sổ danh sách hoặc biểu mẫu dựa trên số lượng bản lương hiện có.
  2. Nếu số lượng bản lương khác 1, hệ thống mở danh sách bản lương lọc theo ID của kỳ tính lương hiện tại.
  3. Nếu số lượng bản lương bằng 1, hệ thống mở biểu mẫu của bản lương duy nhất đó.
  4. Hệ thống thiết lập bộ lọc mặc định cho danh sách bao gồm: ID kỳ tính lương, ngày bắt đầu, ngày kết thúc, ghi chú giảm giá, lương tháng 13, năm lương tháng 13 và bao gồm lương tháng 13 trong kỳ thử việc.
- Dữ liệu tự lấy: không có
- Kết quả: mở cửa sổ hành động; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Calculate Wages, Check Payslip Duplication, Compute Payslip Batch, Recompute Overtime Entries, Send by Email, action_view_attendance, action_view_contracts, action_view_employees, action_view_overtime_plan_lines, action_view_payslip_lines.

## Công thức tính

không có

## Wizard

Mở từ nút Send by Email. Người dùng cần chọn bản ghi Bảng lương trước khi mở.

Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
- Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Thông báo chính: Không có giá trị mặc định.
- Sử dụng mẫu: Giá trị mặc định theo màn hình hoặc nút mở chứng từ.
- Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Bố cục email thông báo: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
- Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
- Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
- Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
- Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
- Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
- ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Miền hiệu lực: Không có giá trị mặc định.
- Người phụ trách: Không có giá trị mặc định.
- Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lưu).
- Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu).
- Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
- Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu).

Kết quả:
- Nút Save cập nhật trường Tệp đính kèm.
- Nút Cancel cập nhật trường Tiêu đề.
- Nút Save Template cập nhật trường Tiêu đề.
- Nút Send hiển thị khi bản ghi là một nhật ký.
- Nút Log hiển thị khi bản ghi không là một nhật ký.

Người dùng có thể hủy thao tác bằng nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Từ ngày, Đến ngày | "The 'Date Start' of the payslip batch '%s' must be earlier than its 'Date End'." | [?] |
| Lưu | "You may not be able to delete the Payslip Batch '%s' which contains payslip(s). Please delete the payslip(s) first." | [?] |
| Bấm nút Cancel | "You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following accounting entries first. %s" | [?] |
| Bấm nút Request Payments | "Payslips Batches was not in cancel state." | [?] |
| Bấm nút Request Payments | "Payslips Batches has no Journal Entries. Please create Journal Entries first." | [?] |
| Bấm nút Request Payments | "You can only request payment for one currency at a time." | [?] |
| Bấm nút Request Payments | "Payslips Batches was not in draft state." | [?] |
| Bấm nút Request Payments | "You can only request payment for one company at a time." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Dự thảo | Cho phép sửa |
| Lương tháng 13 | Dự thảo | Cho phép sửa |
| Lương tháng 13 cho năm | Dự thảo | Cho phép sửa |
| Bao gồm thử việc khi tính lương tháng 13 | Dự thảo | Cho phép sửa |
| Phiếu lương | Dự thảo | Cho phép sửa |
| Tình trạng | - | Không sửa tay |
| Từ ngày | Dự thảo | Cho phép sửa |
| Đến ngày | Dự thảo | Cho phép sửa |
| Hoàn trả (Credit Note) | Dự thảo | Cho phép sửa |
| Công ty | Dự thảo | Cho phép sửa |
| Chu kỳ lương | Dự thảo | Cho phép sửa |
| Sổ nhật ký Lương | Dự thảo | Cho phép sửa |
| Ngày kế toán | Dự thảo | Cho phép sửa |

Chi tiết thêm và xóa:
*   Thêm: Cho phép thêm mới khi trạng thái là Dự thảo.
*   Xóa: Cho phép xóa khi trạng thái là Dự thảo.

Xóa chứng từ:
Chứng từ được phép xóa khi ở trạng thái Dự thảo.

> **Lưu ý:** Hệ thống ngăn chặn thay đổi Chu kỳ lương khi dữ liệu đã có Phiếu lương liên quan để đảm bảo tính nhất quán của dữ liệu.

> **Quan trọng:** Hệ thống kiểm tra ngày bắt đầu phải trước ngày kết thúc.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ cho Bảng lương.

Hệ thống hỗ trợ các hành động sau trên Bảng lương:

In phiếu lương
Hệ thống thực hiện hành động in phiếu lương dựa trên dữ liệu của bản ghi.

Phiếu lương
Hệ thống lấy danh sách phiếu lương không phải thôi việc của bản ghi.
Nếu có phiếu lương, hệ thống thực hiện hành động in báo cáo phiếu lương.
Nếu không có phiếu lương, hệ thống hiển thị thông báo lỗi: Không có phiếu lương cho bảng lương này.

Quyết toán thôi việc
Hệ thống lấy danh sách phiếu lương thôi việc của bản ghi.
Nếu có phiếu lương, hệ thống thực hiện hành động in báo cáo quyết toán thôi việc.
Nếu không có phiếu lương, hệ thống hiển thị thông báo lỗi: Không có quyết toán thôi việc cho bảng lương này.

Gửi email bảng quyết toán thôi việc
Hệ thống kiểm tra trạng thái của bản ghi.
Nếu bản ghi ở trạng thái Đóng, hệ thống lấy danh sách phiếu lương thôi việc và gửi email theo mẫu quy định cho từng phiếu lương.
Nếu bản ghi không ở trạng thái Đóng, hệ thống hiển thị thông báo lỗi.

Thông báo qua Email
Hệ thống gửi thông báo với tiêu đề: (Ref [Tên bản ghi hoặc n/a]) // [Tên công ty].
Người nhận chưa xác định [?].

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
* Tình trạng
* Từ ngày
* Đến ngày
* Chu kỳ lương
* Thực lĩnh của Nhân viên
* Chi phí Công ty
* Sổ nhật ký Lương

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi phát sinh Bảng lương, hệ thống thực hiện tạo Bút toán thông qua hàm xử lý nghiệp vụ.

Trạng thái và điều kiện tạo bút toán chưa xác định [?].

Bút toán được ghi nhận với các tài khoản Nợ/Có lấy từ các trường cấu hình chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Báo cáo PaySlip Batch (PDF)

*   Đường dẫn truy cập: Truy cập từ danh sách Lượt chi trả lương.
*   Quyền xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Phân tích Payslips Batches

*   Đường dẫn truy cập: Chưa xác định [?].
*   Quyền xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: Xem được dưới các dạng Cây, Bảng, Biểu đồ, Bảng xoay và Biểu đồ.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi trong danh sách chạy lương. Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm này, chỉ cho phép thấy dữ liệu thuộc công ty đang chọn hoặc không có công ty. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, dữ liệu được tách biệt giữa các đơn vị.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm quyền của người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo quy trình nghiệp vụ diễn ra đúng quy định.

Vai trò Nhân viên lương có quyền thực hiện các tác vụ liên quan đến danh sách chạy lương [?]. Các chức năng hệ thống bao gồm hủy bỏ, lấy mã định danh sổ nhật ký mặc định, tạo bút toán kế toán, chuẩn bị dữ liệu dòng bút toán và lấy giá trị báo cáo tổng hợp chi phí lương được thực thi với quyền hệ thống.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phiếu lương | Danh sách dòng con của chứng từ | Phiếu lương |
| Dòng Phiếu lương | Danh sách dòng con của chứng từ | Dòng Phiếu lương |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_payslip_run.md](../../_tech/HCM/hr_payslip_run.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
