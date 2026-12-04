---
title: Ngày nghỉ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.leave
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Ngày nghỉ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các ngày nghỉ của nhân viên
- [Ai thao tác](#phân-quyền): Người dùng
- [Quy trình](#quy-trình): Để Trình, Cần phê duyệt, Phê duyệt lần hai, Đã phê duyệt, Bị từ chối
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Approve, Confirm, Validate, Refuse, Cancel, Mark as Draft, Adjust Dates, PoW Timesheet Required, PoW Timesheet Not Required
- [Chặn chính](#quy-tắc-chặn): Hệ thống kiểm tra trùng lặp thời gian nghỉ, kiểm tra quyền thay đổi, kiểm tra quyền yêu cầu nghỉ vào ngày quy định, kiểm bị thời lượng nghỉ, kiểm tra việc yêu cầu nghỉ qua nhiều hợp đồng
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Time Off

## Hỏi đáp nhanh

#### Ngày nghỉ: Nút Confirm có tác dụng gì?
Cách hỏi khác: Nút xác nhận làm gì?; Xác nhận ngày nghỉ như thế nào?
Nút này thực hiện xác nhận dựa trên điều kiện hiển thị trên màn hình. Khi xác nhận, hệ thống chuyển trạng thái sang Đã xác nhận, kiểm tra các yêu cầu nghỉ chưa được xác nhận trước khi phê duyệt, kiểm tra nhân viên không được làm việc trong kỳ nghỉ lễ, tạo hoặc cập nhật Công để xử lý xung đột, tạo Phát sinh KT Quản trị và cập nhật việc cần làm. Xem mục Xác nhận ngày nghỉ và Liên kết phân hệ khác.

#### Ngày nghỉ: Tại sao không thể bấm nút Approve?
Cách hỏi khác: Tại sao nút phê duyệt bị mờ?; Điều kiện để phê duyệt là gì?
Hệ thống yêu cầu trạng thái của đơn xin nghỉ phải là Cần phê duyệt hoặc Phê duyệt lần hai. Nếu thiếu điều kiện này, hệ thống báo lỗi "Time off request must be confirmed in order to approve it." Xem mục Nút bấm và chức năng.

#### Ngày nghỉ: Làm thế nào để bỏ yêu cầu chấm công PoW?
Cách hỏi khác: Cách tắt yêu cầu chứng minh công việc; Hủy yêu cầu chấm công PoW
Nhấn nút PoW Timesheet Not Required để hệ thống thiết lập ngày nghỉ không yêu cầu chứng minh công việc và đặt lại tất cả chấm công liên quan thành không yêu cầu PoW. Xem mục Bỏ yêu cầu chấm công PoW.

#### Ngày nghỉ: Tại sao không thể thực hiện nút PoW Timesheet Not Required?
Cách hỏi khác: Lỗi khi tắt yêu cầu chấm công PoW; Tại sao không bấm được nút PoW Timesheet Not Required?
Hệ thống chặn nếu cả Loại ngày nghỉ và thiết lập của Nhân viên đều yêu cầu Bắt buộc chấm công PoW hoặc cả hai đều không yêu cầu. Hệ thống sẽ báo lỗi yêu cầu bạn thay đổi thiết lập trước khi thực hiện. Xem mục PoW Timesheet Not Required.

#### Làm thế nào để điều chỉnh ngày nghỉ?
Cách hỏi khác: Cách sửa ngày nghỉ; Thay đổi ngày nghỉ
Nhấn nút Adjust Dates để hệ thống cập nhật lại ngày nghỉ. Người dùng có quyền Administrator mới có thể thực hiện hành động này khi ngày nghỉ có khác ngày hoặc trạng thái khác Đã phê duyệt hoặc không thuộc Nhân viên. Xem mục Điều chỉnh ngày nghỉ.

#### Ngày nghỉ: Làm thế nào để từ chối yêu cầu nghỉ?
Cách hỏi khác: Cách từ chối phiếu nghỉ; Từ chối đơn xin nghỉ
Nhấn nút Refuse để hệ thống cập nhật trạng thái từ chối. Người dùng có quyền Time Off Responsible có thể thực hiện khi trạng thái đơn là Cần phê duyệt, Phê duyệt lần hai hoặc Đã phê duyệt. Xem mục Từ chối ngày nghỉ.

#### Xác nhận ngày nghỉ
Cách hỏi khác: Cách xác nhận đơn nghỉ; Xác nhận đơn nghỉ như thế nào
Hệ thống thực hiện xác nhận dựa trên điều kiện hiển thị trên màn hình khi nhấn nút Confirm. Xem mục Xác nhận ngày nghỉ.

#### Từ chối ngày nghỉ
Cách hỏi khác: Cách từ chối đơn nghỉ; Từ chối yêu cầu nghỉ
Hệ thống cập nhật trạng thái từ chối sau khi nhấn nút Refuse. Xem mục Từ chối ngày nghỉ.

#### Ngày nghỉ: Đặt lại làm bản thảo
Cách hỏi khác: Đưa đơn nghỉ về bản thảo; Cách đưa đơn nghỉ về trạng thái nháp
Hệ thống đưa chứng từ về trạng thái bản thảo khi nhấn nút Mark as Draft. Xem mục Đặt lại làm bản thảo.

#### Điều chỉnh ngày nghỉ
Cách hỏi khác: Sửa ngày nghỉ; Thay đổi ngày nghỉ
Hệ thống cập nhật lại ngày nghỉ sau khi nhấn nút Adjust Dates. Xem mục Điều chỉnh ngày nghỉ.

#### Ngày nghỉ: Thiết lập yêu cầu chấm công PoW
Cách hỏi khác: Cách yêu cầu chứng minh công việc; Thiết lập PoW
Hệ thống thiết lập ngày nghỉ yêu cầu chứng minh công việc và khớp các ứng viên chấm công PoW tương ứng khi nhấn nút PoW Timesheet Required. Xem mục Thiết lập yêu cầu chấm công PoW.

#### Ngày nghỉ: Bỏ yêu cầu chấm công PoW
Cách hỏi khác: Cách bỏ yêu cầu chấm công; Hủy yêu cầu PoW
Hệ thống thiết lập ngày nghỉ không yêu cầu chứng minh công việc và đặt lại tất cả chấm công liên quan thành không yêu cầu PoW khi nhấn nút PoW Timesheet Not Required. Xem mục Bỏ yêu cầu chấm công PoW.

#### Ngày nghỉ: Liên kết với các phân hệ khác
Cách hỏi khác: Xác nhận ngày nghỉ ảnh hưởng gì đến các phân hệ khác; Hệ thống tự động làm gì khi xác nhận ngày nghỉ
Hệ thống tạo hoặc cập nhật Công để xử lý xung đột giữa thời gian nghỉ và thời gian làm việc, tạo Phát sinh KT Quản trị và tạo Chi tiết nguồn lực nghỉ. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Time Off ‣ Management ‣ Time Off để quản lý các ngày nghỉ.

Các danh mục cần khai báo trước bao gồm:
* Người dùng
* Loại ngày nghỉ
* Nhân viên
* Nhân viên Công ty
* Bộ phận
* Từ khóa nhân sự
* Company Mode
* Dự án Liên quan
* Nhiệm vụ Liên quan

Cách cấp số chứng từ: không có.

## Quy trình

Để Trình -> Cần phê duyệt -> Phê duyệt lần hai -> Đã phê duyệt / Bị từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Để Trình | Cần phê duyệt | Confirm | - | Theo điều kiện trên màn hình |
| Cần phê duyệt | Phê duyệt lần hai | Approve | - | Trạng thái không Đang hoạt động hoặc không Có thể phê duyệt hoặc Trạng thái khác Cần phê duyệt |
| Cần phê duyệt | Đã phê duyệt | Phê duyệt | Time Off Responsible | - |
| Cần phê duyệt | Phê duyệt lần hai | Xác nhận | Time Off Responsible | - |
| Cần phê duyệt | Bị từ chối | Từ chối | Time Off Responsible | - |
| Phê duyệt lần hai | Đã phê duyệt | Validate | Officer: Manage, all requests | Trạng thái khác Phê duyệt |
| Cần phê duyệt, Phê duyệt lần hai, Đã phê duyệt | Bị từ chối | Refuse | - | Trạng thái không Đang hoạt động hoặc không Có thể phê duyệt hoặc Trạng thái không thuộc (Cần phê duyệt, Phê duyệt lần hai, Đã phê duyệt) |
| Cần phê duyệt, Bị từ chối | Để Trình | Mark as Draft | - | Trạng thái không Có thể đặt lại hoặc Trạng thái không thuộc [Cần phê duyệt, Bị từ chối] |
| - | - | Cancel | - | Trạng thái không Đang hoạt động hoặc không Có thể huỷ |
| - | - | Adjust Dates | Administrator | Ngày nghỉ theo khác day hoặc Trạng thái khác Đã phê duyệt hoặc không Nhân viên |
| - | - | PoW Timesheet Not Required | Officer: Manage all requests | Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW |
| - | - | PoW Timesheet Required | Officer: Manage all requests | Trạng thái khác Đã phê duyệt hoặc Bắt buộc chấm công PoW |

> **Lưu ý:** Các hành động liên quan đến PoW Timesheet sẽ thay đổi trạng thái yêu cầu và các bảng chấm công liên quan.
> **Quan trọng:** Nút Confirm có điều kiện hiển thị dựa trên các thiết lập trên màn hình.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Phê duyệt ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Approve.
3. Hệ thống cập nhật trạng thái cho ngày nghỉ.

### Xác nhận ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Confirm.
3. Hệ thống thực hiện xác nhận dựa trên điều kiện hiển thị trên màn hình.

### Xác thực ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Validate.
3. Hệ thống cập nhật trạng thái xác thực.

### Từ chối ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Refuse.
3. Hệ thống cập nhật trạng thái từ chối.

### Hủy ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Cancel.
3. Hệ thống cập nhật trạng thái hủy.

### Đặt lại làm bản thảo
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Mark as Draft.
3. Hệ thống đưa chứng từ về trạng thái bản thảo.

### Điều chỉnh ngày nghỉ
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Adjust Dates.
3. Hệ thống cập nhật lại ngày nghỉ.

### Thiết lập yêu cầu chấm công PoW
1. Chọn chứng từ cần xử lý.
2. Nhấn nút PoW Timesheet Required.
3. Hệ thống thiết lập ngày nghỉ yêu cầu chứng minh công việc và khớp các ứng viên chấm công PoW tương ứng.

### Bỏ yêu cầu chấm công PoW
1. Chọn chứng từ cần xử lý.
2. Nhấn nút PoW Timesheet Not Required.
3. Hệ thống thiết lập ngày nghỉ không yêu cầu chứng minh công việc và đặt lại tất cả chấm công liên quan thành không yêu cầu PoW.

> **Lưu ý:** Các nút **Approve**, **Validate**, **Refuse**, **Cancel**, **Mark as Draft**, **Adjust Dates**, **PoW Timesheet Required** và **PoW Timesheet Not Required** chỉ hiển thị khi thỏa mãn các điều kiện về trạng thái và quyền hạn cụ thể của người dùng.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản phê duyệt đơn xin nghỉ
Kịch bản này mô tả quy trình phê duyệt một đơn xin nghỉ từ trạng thái Cần phê duyệt đến Đã phê duyệt.

1. Khởi tạo: Nhân viên tạo đơn xin nghỉ và nhấn nút Confirm để chuyển trạng thái sang Cần phê duyệt.
2. Phê duyệt: Người quản lý phụ trách (Time Off Responsible) kiểm tra và nhấn nút Phê duyệt.
3. Xử lý hệ thống:
   - Hệ thống kiểm tra các bản ghi có số ngày nghỉ bằng 0 nhưng có nhân viên gắn kèm. Nếu có, hệ thống báo lỗi danh sách nhân viên không được làm việc.
   - Hệ thống cập nhật trạng thái đơn xin nghỉ thành Đã phê duyệt.
   - Hệ thống kiểm tra loại phê duyệt để thêm vào danh sách phê duyệt lần nhất hoặc lần hai.
   - Hệ thống kiểm tra loại nghỉ để lấy danh sách nhân viên liên quan.
   - Hệ thống kiểm tra các bản ghi nghỉ phép trùng lặp trong cùng một ngày. Nếu trùng lặp và đơn vị yêu cầu không phải là Ngày hoặc có đơn vị yêu cầu là Giờ, hệ thống báo lỗi.
   - Hệ thống thực hiện khớp bảng công cho phép làm thêm giờ (nếu không có cấu hình bỏ qua).
   - Hệ thống tạo Phát sinh KT Quản trị và cập nhật Công để xử lý xung đột giữa thời gian nghỉ và thời gian làm việc.
   - Hệ thống tạo Chi tiết nguồn lực nghỉ và cập nhật việc cần làm.
4. Kết quả: Trạng thái đơn xin nghỉ chuyển thành Đã phê duyệt. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản từ chối đơn xin nghỉ
Kịch bản này mô tả quy trình từ chối một đơn xin nghỉ đang ở trạng thái Cần phê duyệt hoặc Phê duyệt lần hai.

1. Khởi tạo: Đơn xin nghỉ đang ở trạng thái Cần phê duyệt hoặc Phê duyệt lần hai.
2. Từ chối: Người quản lý phụ trách (Time Off Responsible) nhấn nút Từ chối.
3. Xử lý hệ thống:
   - Hệ thống gửi thông báo cho quản lý phụ trách dựa trên loại phê duyệt của đơn xin nghỉ.
   - Hệ thống cập nhật trạng thái đơn xin nghỉ thành Bị từ chối và ghi nhận người phê duyệt (lấy từ nhân viên hiện tại đang thực hiện thao tác).
   - Hệ thống vô hiệu hóa các cuộc họp liên quan đến đơn xin nghỉ.
   - Hệ thống thực hiện từ chối các đơn xin nghỉ liên kết (nếu có).
   - Hệ thống gửi thông báo chi tiết cho nhân viên về việc đơn xin nghỉ bị từ chối.
   - Hệ thống cập nhật các hoạt động liên quan.
   - Hệ thống vô hiệu hóa các bản ghi nhật ký công việc liên quan đến đơn xin nghỉ bị từ chối.
   - Hệ thống tạo lại các bản ghi chấm công cho các bản ghi chấm công (Attendance) nằm trong khoảng thời gian của đơn xin nghỉ bị từ chối.
   - Hệ thống xóa các bản ghi chấm công (timesheets) liên kết với đơn xin nghỉ bị từ chối.
   - Hệ thống kiểm tra và tạo lại các bản ghi chấm công cho các ngày nghỉ chung (global leaves) nếu có sự thay đổi.
   - Hệ thống xóa bỏ liên kết các bản ghi chấm công của dự án POW với đơn xin nghỉ.
4. Kết quả: Trạng thái đơn xin nghỉ chuyển thành Bị từ chối. Hệ thống sinh hoạt động cập nhật, gửi thông báo cho quản lý và nhân viên, đồng thời cập nhật nhật ký công việc. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (53 trường); 17 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | - | Chuẩn Odoo |
| Mô tả | Description | - | Chuẩn Odoo |
| Trạng thái | Status | "The status is set to 'To Submit', when a time off request is created." + "\nThe status is 'To Approve', when time off request is confirmed by user." + "\nThe status is 'Refused', when time off request is refused by manager." + "\nThe status is 'Approved', when time off request is approved by manager." | Chuẩn Odoo |
| Người dùng | User | - | Chuẩn Odoo |
| Chỉ người dùng phụ trách | Is User Only Responsible | - | Chuẩn Odoo |
| Loại ngày nghỉ | Time Off Type | - | Chuẩn Odoo |
| Nhân viên | Employee | - | Chuẩn Odoo |
| Nhân viên Công ty | Employee Company | - | Chuẩn Odoo |
| Nhân viên Hiện tại | Employee Active | - | Chuẩn Odoo |
| Tz Mismatch | Tz Mismatch | - | Chuẩn Odoo |
| Tz | Tz | - | Chuẩn Odoo |
| Bộ phận | Department | - | Chuẩn Odoo |
| Ngày bắt đầu | Start Date | - | Chuẩn bị ghi đè |
| Ngày kết thúc | End Date | - | Chuẩn bị ghi đè |
| Khoảng thời gian (ngày) | Duration (Days) | Number of days of the time off request. Used in the calculation. | Chuẩn Odoo |
| Khoảng thời gian (Giờ) | Duration (Hours) | Number of hours of the time off request. Used in the calculation. | Chuẩn Odoo |
| Khoảng thời gian theo ngày | Duration in days | Number of days of the time off request according to your working schedule. Used for interface. | Chuẩn Odoo |
| Number Of Hours Text | Number Of Hours Text | - | Chuẩn Odoo |
| Đã đề nghị (ngày/giờ) | Requested (Days/Hours) | Field allowing to see the leave request duration in days or hours depending on the leave_type_request_unit | Chuẩn Odoo |
| Phương thức phân bổ | Allocation Mode | By Employee: Allocation/Request for individual Employee, By Employee Tag: Allocation/Request for group of employees in category | Chuẩn Odoo |
| Nhân viên | Employees | - | Chuẩn Odoo |
| Nhiều nhân viên | Multi Employee | Holds whether this allocation concerns more than 1 employee | Chuẩn Odoo |
| Từ khóa nhân sự | Employee Tag | Category of Employee | Chuẩn Odoo |
| Company Mode | Company Mode | - | Chuẩn Odoo |
| Có thể đặt lại | Can reset | - | Chuẩn Odoo |
| Có thể phê duyệt | Can Approve | - | Chuẩn Odoo |
| Có thể huỷ | Can Cancel | - | Chuẩn Odoo |
| Đính kèm tệp | Attach File | - | Chuẩn Odoo |
| Số ID tệp đính kèm liên quan | Supported Attachment Ids Count | - | Chuẩn Odoo |
| Tất cả nhân viên | All Employee Ids | - | Chuẩn Odoo |
| Ngày nghỉ theo | Leave Type Request Unit | - | Chuẩn Odoo |
| Tài liệu liên quan | Leave Type Support Document | - | Chuẩn Odoo |
| Ngày bắt đầu | Request Start Date | - | Chuẩn Odoo |
| Ngày kết thúc | Request End Date | - | Chuẩn Odoo |
| Từ giờ | Hour from | - | Chuẩn Odoo |
| Đến giờ | Hour to | - | Chuẩn Odoo |
| Ngày bắt đầu | Date Period Start | - | Chuẩn Odoo |
| Nửa ngày | Half Day | - | Chuẩn Odoo |
| Giờ tùy chỉnh | Custom Hours | - | Chuẩn Odoo |
| Hatched | Hatched | - | Chuẩn Odoo |
| Striked | Striked | - | Chuẩn Odoo |
| Có ngày bắt buộc | Has Mandatory Day | - | Chuẩn Odoo |
| Leave Type Increases Duration | Leave Type Increases Duration | - | Chuẩn Odoo |
| Loại trừ nhân viên | Exclude Employees | Exclude these employees when creating mass leave for employees by department/company. | Tùy chỉnh Xboss |
| Được báo cáo ở các phiếu lương trước | Reported in last payslips | Green this button when the time off has been taken into account in the payslip. | Tùy chỉnh Xboss |
| Đưa vào thời gian biểu | Timesheet Generate | Technical field to improve UI that should show/hide the fields of project and task. | Tùy chỉnh Xboss |
| Bắt buộc điền dự án | Project Required | If checked, this time-off requires a project specified. | Tùy chỉnh Xboss |
| Dự án Liên quan | Related Project | The project will contain the timesheet generated when this time off is validated. Leave empty to use the project specified by the corresponding time-off type. | Tùy chỉnh Xboss |
| Nhiệm vụ Liên quan | Related Task | If this time-off is a project task related one, please specify the task so that we will have Leave time-off registered for the task. Otherwise, leave this empty to use the project specified by the corresponding time-off type. | Tùy chỉnh Xboss |
| Bắt buộc chấm công PoW | PoW Timesheet Required | - | Tùy chỉnh Xboss |
| Chấm công PoW | PoW Timesheet Entries | The related timesheet entries for PoW (proof of work). | Tùy chỉnh Xboss |
| Số giờ chấm công PoW | PoW Timesheet Hours | The total valid hours by timesheet recorded as proof of work for the time-off. | Tùy chỉnh Xboss |
| Tên Kiểu nghỉ | Time Off Type Title | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Hệ thống điền | mặc định True | - | Không sửa tay |
| Mô tả | Tự tính | tự tính từ Uid, Uid | - | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) |
| Trạng thái | Tự tính | tự điền lúc tạo mới; gán thêm khi lưu mới; tự tính từ Loại ngày nghỉ, Loại ngày nghỉ (có lưu) | - | Luôn sửa được |
| Người dùng | Tự lấy | lấy từ Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chỉ người dùng phụ trách | Tự tính | tự tính từ Uid, Nhân viên | - | Luôn sửa được |
| Loại ngày nghỉ | Tự tính | tự điền lúc tạo mới; tự tính từ Nhân viên, Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái thuộc [cancel, Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] |
| Nhân viên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái thuộc [cancel, Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] |
| Nhân viên Công ty | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhân viên Hiện tại | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Tz Mismatch | Tự tính | tự tính từ Tz, Uid | - | Luôn sửa được |
| Tz | Tự tính | tự tính | - | Luôn sửa được |
| Bộ phận | Tự tính | gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên, Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Theo Phòng/Ban | Khóa khi Trạng thái thuộc [cancel, Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] |
| Ngày bắt đầu | Tự tính | tự tính từ Ngày bắt đầu, Từ giờ, Đến giờ, Ngày bắt đầu (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu, Từ giờ, Đến giờ, Ngày bắt đầu (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] |
| Khoảng thời gian (ngày) | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Lịch Tài nguyên (có lưu) | - | Luôn sửa được |
| Khoảng thời gian (Giờ) | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Lịch Tài nguyên (có lưu) | - | Luôn sửa được |
| Khoảng thời gian theo ngày | Tự tính | tự tính từ Khoảng thời gian (ngày) | - | Luôn sửa được |
| Number Of Hours Text | Tự tính | tự tính từ Khoảng thời gian theo giờ | - | Luôn sửa được |
| Đã đề nghị (ngày/giờ) | Tự tính | tự tính từ Khoảng thời gian theo giờ, Khoảng thời gian theo ngày (có lưu) | - | Luôn sửa được |
| Phương thức phân bổ | Người dùng nhập | mặc định Theo nhân viên | Luôn bắt buộc | Khóa khi Trạng thái không thuộc [Cần phê duyệt, Để Trình] |
| Nhân viên | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Theo nhân viên và Trạng thái thuộc (Để Trình, cancel, Bị từ chối) | Không sửa tay (tự tính hoặc tự lấy) |
| Nhiều nhân viên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Luôn sửa được |
| Từ khóa nhân sự | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Theo Tag Nhân viên | Khóa khi Trạng thái không thuộc [Cần phê duyệt, Để Trình] |
| Company Mode | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Bởi công ty | Khóa khi Trạng thái không thuộc [Cần phê duyệt, Để Trình] |
| Có thể đặt lại | Tự tính | tự tính từ Trạng thái, Nhân viên, Bộ phận | - | Luôn sửa được |
| Có thể phê duyệt | Tự tính | tự tính từ Trạng thái, Nhân viên, Bộ phận | - | Luôn sửa được |
| Có thể huỷ | Tự tính | tự tính từ Uid, Trạng thái, Nhân viên | - | Luôn sửa được |
| Đính kèm tệp | Tự tính | tự tính từ Tài liệu liên quan, Tệp đính kèm | - | Luôn sửa được |
| Số ID tệp đính kèm liên quan | Tự tính | tự tính từ Tài liệu liên quan, Tệp đính kèm | - | Luôn sửa được |
| Tất cả nhân viên | Tự tính | tự tính từ Nhân viên, Nhân viên | - | Luôn sửa được |
| Ngày nghỉ theo | Tự lấy | lấy từ Loại ngày nghỉ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tài liệu liên quan | Tự lấy | lấy từ Loại ngày nghỉ | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | tự điền lúc tạo mới; gán thêm khi lưu mới | Khi không Ngày bắt đầu hoặc không Ngày kết thúc | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) |
| Ngày kết thúc | Người dùng nhập | tự điền lúc tạo mới; gán thêm khi lưu mới | - | Luôn sửa được |
| Từ giờ | Người dùng nhập | - | Khi Giờ tùy chỉnh | Khóa khi Trạng thái là Đã phê duyệt |
| Đến giờ | Người dùng nhập | - | Khi Giờ tùy chỉnh | Khóa khi Trạng thái là Đã phê duyệt |
| Ngày bắt đầu | Người dùng nhập | mặc định Buổi sáng | Khi Nửa ngày | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) |
| Nửa ngày | Tự tính | tự tính từ Loại ngày nghỉ, Giờ tùy chỉnh (có lưu) | - | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) hoặc Trạng thái khác Để Trình |
| Giờ tùy chỉnh | Tự tính | tự tính từ Loại ngày nghỉ, Nửa ngày (có lưu) | - | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) hoặc Trạng thái khác Để Trình |
| Hatched | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Striked | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Có ngày bắt buộc | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Loại ngày nghỉ, Ngày bắt đầu | - | Luôn sửa được |
| Leave Type Increases Duration | Tự tính | tự tính từ Ngày nghỉ theo, Khoảng thời gian (ngày) | - | Luôn sửa được |
| Loại trừ nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Được báo cáo ở các phiếu lương trước | Người dùng nhập | - | - | Luôn sửa được |
| Đưa vào thời gian biểu | Tự lấy | lấy từ Loại ngày nghỉ | - | Luôn sửa được |
| Bắt buộc điền dự án | Tự lấy | lấy từ Loại ngày nghỉ | - | Luôn sửa được |
| Dự án Liên quan | Người dùng nhập | - | Khi Bắt buộc điền dự án | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) |
| Nhiệm vụ Liên quan | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (Để Trình, Cần phê duyệt) |
| Bắt buộc chấm công PoW | Tự tính | tự tính từ Trạng thái, Loại ngày nghỉ, Nhân viên (có lưu) | - | Luôn sửa được |
| Chấm công PoW | Người dùng nhập | - | - | Luôn sửa được |
| Số giờ chấm công PoW | Tự tính | tự tính | - | Luôn sửa được |
| Tên Kiểu nghỉ | Tự tính | tự tính từ Loại ngày nghỉ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Để Trình | Chưa được phê duyệt |
| Cần phê duyệt | Đang chờ duyệt |
| Bị từ chối | Đã bị từ chối |
| Phê duyệt lần hai | Đang chờ duyệt lần hai |
| Đã phê duyệt | Đã được phê duyệt |

Giá trị của Phương thức phân bổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo nhân viên | Phân bổ theo cá nhân |
| Bởi công ty | Phân bổ theo tổ chức |
| Theo Phòng/Ban | Phân bổ theo đơn vị quản lý |
| Theo Tag Nhân viên | Phân bổ theo thẻ định danh |

Giá trị của Từ giờ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 12:00 AM | - |
| 12:30 AM | - |
| 1:00 AM | - |
| 1:30 AM | - |
| 2:00 AM | - |
| 2:30 AM | - |
| 3:00 AM | - |
| 3:30 AM | - |
| 4:00 AM | - |
| 4:30 AM | - |
| 5:00 AM | - |
| 5:30 AM | - |
| 6:00 AM | - |
| 6:30 AM | - |
| 7:00 AM | - |
| 7:30 AM | - |
| 8:00 AM | - |
| 8:30 AM | - |
| 9:00 AM | - |
| 9:30 AM | - |
| 10:00 AM | - |
| 10:30 AM | - |
| 11:00 AM | - |
| 11:30 AM | - |
| 12:00 PM | - |
| 12:30 PM | - |
| 1:00 PM | - |
| 1:30 PM | - |
| 2:00 PM | - |
| 2:30 PM | - |
| 3:00 PM | - |
| 3:30 PM | - |
| 4:00 PM | - |
| 4:30 PM | - |
| 5:00 PM | - |
| 5:30 PM | - |
| 6:00 PM | - |
| 6:30 PM | - |
| 7:00 PM | - |
| 7:30 PM | - |
| 8:00 PM | - |
| 8:30 PM | - |
| 9:00 PM | - |
| 9:30 PM | - |
| 10:00 PM | - |
| 10:30 PM | - |
| 11:00 PM | - |
| 11:30 PM | - |

Giá trị của Đến giờ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 12:00 AM | - |
| 12:30 AM | - |
| 1:00 AM | - |
| 1:30 AM | - |
| 2:00 AM | - |
| 2:30 AM | - |
| 3:00 AM | - |
| 3:30 AM | - |
| 4:00 AM | - |
| 4:30 AM | - |
| 5:00 AM | - |
| 5:30 AM | - |
| 6:00 AM | - |
| 6:30 AM | - |
| 7:00 AM | - |
| 7:30 AM | - |
| 8:00 AM | - |
| 8:30 AM | - |
| 9:00 AM | - |
| 9:30 AM | - |
| 10:00 AM | - |
| 10:30 AM | - |
| 11:00 AM | - |
| 11:30 AM | - |
| 12:00 PM | - |
| 12:30 PM | - |
| 1:00 PM | - |
| 1:30 PM | - |
| 2:00 PM | - |
| 2:30 PM | - |
| 3:00 PM | - |
| 3:30 PM | - |
| 4:00 PM | - |
| 4:30 PM | - |
| 5:00 PM | - |
| 5:30 PM | - |
| 6:00 PM | - |
| 6:30 PM | - |
| 7:00 PM | - |
| 7:30 PM | - |
| 8:00 PM | - |
| 8:30 PM | - |
| 9:00 PM | - |
| 9:30 PM | - |
| 10:00 PM | - |
| 10:30 PM | - |
| 11:00 PM | - |
| 11:30 PM | - |

Giá trị của Ngày bắt đầu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Buổi sáng | - |
| Buổi chiều | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Phương thức phân bổ: mặc định Theo nhân viên
- Ngày bắt đầu: mặc định Buổi sáng
- Loại ngày nghỉ: tự điền lúc tạo mới; tự tính từ Nhân viên, Nhân viên (có lưu)
- Ngày bắt đầu: tự điền lúc tạo mới; gán thêm khi lưu mới
- Ngày kết thúc: tự điền lúc tạo mới; gán thêm khi lưu mới
- Trạng thái: tự điền lúc tạo mới; gán thêm khi lưu mới; tự tính từ Loại ngày nghỉ, Loại ngày nghỉ (có lưu)
- Bộ phận: gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên, Phương thức phân bổ (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Loại ngày nghỉ, Ngày bắt đầu (gán thêm khi lưu mới), Ngày kết thúc (gán thêm khi lưu mới), Trạng thái (gán thêm khi lưu mới), Trạng thái, Bộ phận (gán thêm khi lưu mới), Bộ phận, Quản lý, Nhân viên, Công ty, Lịch Tài nguyên, Ngày bắt đầu, Ngày kết thúc, Khoảng thời gian (ngày), Khoảng thời gian (Giờ), Đã đề nghị (ngày/giờ), Nhiều nhân viên, Từ khóa nhân sự, Company Mode, Nửa ngày, Giờ tùy chỉnh, Bắt buộc chấm công PoW

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_approve | luôn hiện | Time Off Responsible | Chuẩn Odoo | chưa lập |
| action_validate | luôn hiện | Time Off Responsible | Chuẩn bị ghi đè | có |
| action_refuse | luôn hiện | Time Off Responsible | Chuẩn bị ghi đè | có |
| action_documents | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Confirm | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| Approve | ẩn khi không Đang hoạt động hoặc không Có thể phê duyệt hoặc Trạng thái khác Cần phê duyệt | - | Chuẩn Odoo | chưa lập |
| Validate | ẩn khi Trạng thái khác Phê duyệt lần hai | Officer: Manage all requests | Chuẩn bị ghi đè | có |
| Refuse | ẩn khi không Đang hoạt động hoặc không Có thể phê duyệt hoặc Trạng thái không thuộc (Cần phê duyệt, Phê duyệt lần hai, Đã phê duyệt) | - | Chuẩn bị ghi đè | có |
| Cancel | ẩn khi không Đang hoạt động hoặc không Có thể huỷ | - | Chuẩn Odoo | chưa lập |
| Mark as Draft | ẩn khi không Có thể đặt lại hoặc Trạng thái không thuộc [Cần phê duyệt, Bị từ chối] | - | Chuẩn Odoo | có |
| Adjust Dates | ẩn khi Ngày nghỉ theo khác day hoặc Trạng thái khác Đã phê duyệt hoặc không Nhân viên | Administrator | Tùy chỉnh Xboss | có |
| View PoW Timesheet | ẩn khi Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW | - | Tùy chỉnh Xboss | có |
| View PoW Timesheet Candidates | ẩn khi Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW | - | Tùy chỉnh Xboss | có |
| PoW Timesheet Not Required | ẩn khi Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW | Officer: Manage all requests | Tùy chỉnh Xboss | có |
| PoW Timesheet Required | ẩn khi Trạng thái khác Đã phê duyệt hoặc Bắt buộc chấm công PoW | Officer: Manage all requests | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Phê duyệt trên Ngày nghỉ
- Ai được chạy: Time Off Responsible. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Cần phê duyệt hoặc Phê duyệt lần hai. Thiếu thì hệ thống báo "Time off request must be confirmed in order to approve it."
- Các bước xử lý:
  1. Hệ thống kiểm tra các bản ghi có số ngày nghỉ bằng 0 và có nhân viên gắn kèm. Nếu có, hệ thống báo "The following employees are not supposed to work during that period: [danh sách nhân viên]"
  2. Hệ thống cập nhật trạng thái thành Đã phê duyệt
  3. Hệ thống kiểm tra nếu loại phê duyệt là Cả hai thì thêm vào danh sách phê duyệt lần hai, nếu không thì thêm vào danh sách phê duyệt lần nhất
  4. Hệ thống kiểm tra nếu loại nghỉ không phải là Nhân viên hoặc là Nhân viên nhưng có nhiều hơn 1 nhân viên gắn kèm, hệ thống sẽ lấy danh sách nhân viên từ loại nghỉ đó
  5. Hệ thống tìm kiếm các bản ghi nghỉ phép trùng lặp trong cùng một ngày với các nhân viên trong danh sách trên
  6. Nếu có bản ghi trùng lặp và đơn vị yêu cầu nghỉ không phải là Ngày hoặc có bất kỳ bản ghi nào có đơn vị yêu cầu là Giờ, hệ thống báo "You can not have 2 time off that overlaps on the same day."
  7. Hệ thống thực hiện khớp bảng công cho phép làm thêm giờ (nếu không có cấu hình bỏ qua)
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Đã phê duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### PoW Timesheet Not Required
Mức tin cậy: [UI]

#### PoW Timesheet Not Required
- Kích hoạt: nút PoW Timesheet Not Required trên Ngày nghỉ
- Ai được chạy: Officer: Manage all requests. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu Ngày nghỉ đang ở trạng thái Bắt buộc chấm công PoW:
     - Nếu cả Loại ngày nghỉ và thiết lập của Nhân viên đều yêu cầu Bắt buộc chấm công PoW, hệ thống báo lỗi: "The time off '[Tên ngày nghỉ]' requires proof of work timesheet as both its type and the employee setting require that. Please disable PoW Timesheet Required option for either of them first."
     - Nếu cả Loại ngày nghỉ và thiết lập của Nhân viên đều không yêu cầu Bắt buộc chấm công PoW, hệ thống báo lỗi: "The time off '[Tên ngày nghỉ]' does not require proof of work timesheet as either its type or the employee setting does not require that. Please enable PoW Timesheet Required option for both of them first."
  2. Hệ thống đảo ngược giá trị của trường Bắt buộc chấm công PoW.
  3. Nếu có Ngày nghỉ không yêu cầu Bắt buộc chấm công PoW, hệ thống thực hiện giải phóng các bản ghi chấm công PoW liên quan.
  4. Nếu có Ngày nghỉ đã phê duyệt nhưng vẫn yêu cầu Bắt buộc chấm công PoW, hệ thống thực hiện khớp nối lại các bản ghi chấm công PoW.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Bắt buộc chấm công PoW đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Từ chối trên Ngày nghỉ
- Ai được chạy: Time Off Responsible. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái của đơn xin nghỉ phải là Cần phê duyệt, Phê duyệt lần hai hoặc Đã phê duyệt. Thiếu thì hệ thống báo "Time off request must be confirmed or validated in order to refuse it."
- Các bước xử lý:
  1. Hệ thống gửi thông báo cho quản lý phụ trách dựa trên loại phê duyệt của đơn xin nghỉ.
  2. Hệ thống cập nhật trạng thái đơn xin nghỉ thành Bị từ chối và ghi nhận người phê duyệt.
  3. Hệ thống vô hiệu hóa các cuộc họp liên quan đến đơn xin nghỉ.
  4. Hệ thống thực hiện từ chối các đơn xin nghỉ liên kết (nếu có).
  5. Hệ thống gửi thông báo chi tiết cho nhân viên về việc đơn xin nghỉ bị từ chối.
  6. Hệ thống cập nhật các hoạt động (activities) liên quan.
  7. Hệ thống vô hiệu hóa các bản ghi nhật ký công việc liên quan đến đơn xin nghỉ bị từ chối.
  8. Hệ thống tạo lại các bản ghi nhật ký công việc cho các bản ghi chấm công (Attendance) nằm trong khoảng thời gian của đơn xin nghỉ bị từ chối.
  9. Hệ thống xóa các bản ghi chấm công (timesheets) liên kết với đơn xin nghỉ bị từ chối.
  10. Hệ thống kiểm tra và tạo lại các bản ghi chấm công cho các ngày nghỉ chung (global leaves) nếu có sự thay đổi.
  11. Hệ thống xóa bỏ liên kết các bản ghi chấm công của dự án POW với đơn xin nghỉ.
- Dữ liệu tự lấy: Người phê duyệt lấy từ nhân viên hiện tại đang thực hiện thao tác
- Kết quả: Trạng thái đơn xin nghỉ đổi thành Bị từ chối; sinh hoạt động cập nhật; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo cho quản lý; gửi thông báo cho nhân viên; cập nhật hoạt động; cập nhật nhật ký công việc
- Hoàn tác: không hoàn tác được

#### Adjust Dates
- Kích hoạt: nút Adjust Dates trên Ngày nghỉ
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Ngày nghỉ theo khác ngày hoặc Trạng thái khác Đã phê duyệt hoặc không Nhân viên. Thiếu thì hệ thống báo "Only Holiday Administrator can adjust approved leaves. Please contact them"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng thuộc nhóm quản trị ngày nghỉ.
  2. Hệ thống mở giao diện điều chỉnh với dữ liệu mặc định là ID ngày nghỉ hiện tại, ngày bắt đầu và ngày kết thúc từ ngày nghỉ hiện tại.
- Dữ liệu tự lấy: ngày bắt đầu và ngày kết thúc lấy từ Ngày nghỉ
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View PoW Timesheet Candidates
- Kích hoạt: nút View PoW Timesheet Candidates trên Ngày nghỉ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW
- Các bước xử lý:
  1. Hệ thống xác định thời gian bắt đầu từ trường Ngày bắt đầu và thời gian kết thúc từ trường Ngày kết thúc của Ngày nghỉ
  2. Hệ thống lọc danh sách các bản ghi chấm công thỏa mãn các điều kiện:
     - Có dự án
     - Thuộc về nhân viên đang đăng nhập
     - Nằm trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc
     - Không thuộc loại Ngày nghỉ
  3. Hệ thống mở cửa sổ hiển thị danh sách các bản ghi chấm công thỏa mãn điều kiện trên
- Dữ liệu tự lấy: Ngày bắt đầu và Ngày kết thúc lấy từ Ngày nghỉ
- Kết quả: hiển thị danh sách ứng viên chấm công PoW
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View PoW Timesheet
- Kích hoạt: nút View PoW Timesheet trên Ngày nghỉ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã phê duyệt hoặc không Bắt buộc chấm công PoW.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách bảng chấm công có liên quan đến Ngày nghỉ này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: nhóm quyền người dùng nghỉ phép. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Loại nghỉ phép phải có nhân viên và phải có thông tin nhân viên. Thiếu thì hệ thống báo "There is no employee set on the time off. Please make sure you're logged in the correct company."
- Các bước xử lý:
  1. Hệ thống thiết lập trạng thái ban đầu là Để Trình.
  2. Hệ thống kiểm tra quy tắc phê duyệt kép dựa trên loại nghỉ phép và quyền của người dùng.
  3. Hệ thống kiểm tra sự trùng lặp với các bản ghi công việc trong khoảng thời gian yêu cầu.
  4. Hệ thống tạo bản ghi Ngày nghỉ mới.
  5. Hệ thống cập nhật các trường ngày bắt đầu và ngày kết thúc yêu cầu dựa trên trường Ngày bắt đầu và Ngày kết thúc nếu đơn vị yêu cầu là giờ.
  6. Hệ thống kiểm tra tính hợp lệ của nhật ký công việc đã xác thực.
- Dữ liệu tự lấy: Bộ phận lấy từ Nhân viên
- Kết quả: trạng thái chuyển sang Cần phê duyệt (nếu loại nghỉ phép yêu cầu phê duyệt); sinh chứng từ Ngày nghỉ ở trạng thái Cần phê duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Mark as Draft
- Kích hoạt: nút Mark as Draft trên Ngày nghỉ
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Cần phê duyệt hoặc Bị từ chối. Thiếu thì hệ thống báo "Time off request state must be "Refused" or "To Approve" in order to be reset to draft."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Ngày nghỉ.
  2. Hệ thống cập nhật trạng thái về Dự thảo.
  3. Hệ thống xóa bỏ người phê duyệt lần một và người phê duyệt lần hai.
  4. Hệ thống cập nhật hoạt động (activity).
  5. Hệ thống kiểm tra và loại bỏ các bản ghi chấm công (timesheets) nếu số ngày nghỉ bằng 0.
  6. Hệ thống kiểm tra nhật ký công việc đã xác nhận đối với các Ngày nghỉ không thuộc trạng thái Dự thảo.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Dự thảo; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động (activity)
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Approve, Cancel, Confirm, action_approve, action_documents.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "You are not allowed to request a time off on day '%s'." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Loại ngày nghỉ | "Time off duration must be greater than or equal to %s hours!" | [?] |
| Bấm nút Adjust Dates | "Only Holiday Administrator can adjust approved leaves. Please contact them" | [?] |
| Bấm nút PoW Timesheet Not Required | "Only users that are granted with the access group '%s' will be able to execute this action." | [?] |
| Bấm nút PoW Timesheet Required | "Only users that are granted with the access group '%s' will be able to execute this action." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "An employee already booked time off which overlaps with this period:%s" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "You've already booked time off which overlaps with this period: %s Attempting to double-book your time off won't magically make your vacation 2x better! " | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "This modification is not allowed in the current state." | [?] |
| Lưu | "You cannot delete a time off which is in the past" | [?] |
| Lưu | "You cannot delete a time off assigned to several employees" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "A leave cannot be set across multiple contracts with different working schedules.  Please create one time off for each contract.  Time off: %s  Contracts: %s" | [?] |
| Bấm nút action_approve | "Time off request must be confirmed ("To Approve") in order to approve it." | [?] |
| Bấm nút action_validate | "The following employees are not supposed to work during that period:  %s" | [?] |
| Bấm nút action_validate | "Time off request must be confirmed in order to approve it." | [?] |
| Bấm nút action_validate | "You can not have 2 time off that overlaps on the same day." | [?] |
| Bấm nút action_refuse | "Time off request must be confirmed or validated in order to refuse it." | [?] |
| Bấm nút Confirm | "Time off request must be in Draft state ("To Submit") in order to confirm it." | [?] |
| Bấm nút Approve | "Time off request must be confirmed ("To Approve") in order to approve it." | [?] |
| Bấm nút Validate | "The following employees are not supposed to work during that period:  %s" | [?] |
| Bấm nút Validate | "Time off request must be confirmed in order to approve it." | [?] |
| Bấm nút Validate | "You can not have 2 time off that overlaps on the same day." | [?] |
| Bấm nút Refuse | "Time off request must be confirmed or validated in order to refuse it." | [?] |
| Bấm nút Mark as Draft | "Time off request state must be "Refused" or "To Approve" in order to be reset to draft." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The employee, department, company or employee category of this request is missing. Please make sure that your user login is linked to an employee." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Đang hoạt động | Tất cả | Không sửa tay |
| Mô tả | Không thuộc (Để Trình, Cần phê duyệt) | Khóa |
| Người dùng | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Loại ngày nghỉ | Thuộc [Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] | Khóa |
| Nhân viên | Luôn khóa trên một số màn hình hoặc thuộc [Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] | Khóa |
| Bộ phận | Thuộc [Bị từ chối, Đã phê duyệt, Phê duyệt lần hai] | Khóa |
| Ngày bắt đầu | Không thuộc (Để Trình, Cần phê duyệt) | Khóa |
| Ngày kết thúc | Không thuộc (Để Trình, Cần phê duyệt) | Khóa |
| Phương thức phân bổ | Không thuộc (Cần phê duyệt, Để Trình) | Khóa |
| Từ khóa nhân sự | Không thuộc (Cần phê duyệt, Để Trình) | Khóa |
| Company Mode | Không thuộc (Cần phê duyệt, Để Trình) | Khóa |
| Ngày nghỉ theo | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Từ giờ | Là Đã phê duyệt | Khóa |
| Đến giờ | Là Đã phê duyệt | Khóa |
| Nửa ngày | Không thuộc (Để Trình, Cần phê duyệt) hoặc khác Để Trình | Khóa |
| Giờ tùy chỉnh | Không thuộc (Để Trình, Cần phê duyệt) hoặc khác Để Trình | Khóa |
| Dự án Liên quan | Không thuộc (Để Trình, Cần phê duyệt) | Khóa |
| Nhiệm vụ Liên quan | Không thuộc (Để Trình, Cần phê duyệt) | Khóa |

Chi tiết thêm/xóa:
- Hệ thống kiểm tra trùng lặp thời gian nghỉ của nhân viên [Code].
- Hệ thống kiểm tra quyền thay đổi dựa trên trạng thái hiện tại [Code].
- Hệ thống kiểm tra quyền yêu cầu nghỉ vào ngày quy định [Code].
- Hệ thống kiểm tra thời lượng nghỉ phải lớn hơn hoặc bằng số giờ quy định [Code].
- Hệ thống kiểm tra việc yêu cầu nghỉ không được kéo dài qua nhiều hợp đồng có lịch làm việc khác nhau [Code].

Xóa chứng từ:
- Chứng từ được xóa tại trạng thái [?] chưa xác định.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động và gửi thông báo cho các loại phiếu Ngày nghỉ như sau:

#### Lập lịch tự động
Hệ thống có thiết lập lịch chạy tự động cho nghiệp vụ Time Off: Cancel invalid leaves.
- Tần suất: 1 ngày.
- Trạng thái hoạt động: theo cấu hình khi cài [?].
- Hành động: Hệ thống thực hiện hủy các phiếu nghỉ không hợp lệ.
- Xử lý lỗi: chưa xác định [?].

#### Hành động tự động
Người dùng có thể thực hiện các hành động sau trực tiếp trên phiếu Ngày nghỉ:
- Manager Approval: Thực hiện phê duyệt của quản lý.
- HR Approval: Thực hiện phê duyệt của nhân sự.
- Toggle PoW Timesheet Requirement: Bật hoặc tắt yêu cầu chấm công PoW.

#### Thông báo và theo dõi
Hệ thống tự động gửi thông báo và cập nhật lịch sử thay đổi cho các trường sau:
- Trạng thái
- Loại ngày nghỉ
- Nhân viên
- Ngày bắt đầu
- Ngày kết thúc
- Khoảng thời gian (ngày)
- Khoảng thời gian (Giờ)
- Được báo cáo ở các phiếu lương trước
- Bắt buộc chấm công PoW

Hệ thống gửi thông báo qua các hành động:
- Thông báo cho quản lý: Hệ thống gửi thông báo khi có yêu cầu nghỉ.
- Thông báo thay đổi: Hệ thống gửi thông báo khi có sự thay đổi dữ liệu.
- Thông báo hủy: Hệ thống gửi thông báo và đăng tin nhắn khi thực hiện hủy phiếu.
- Phản hồi hoạt động: Hệ thống cập nhật phản hồi và xóa hoạt động trong lịch sử.
- Đăng tin nhắn: Hệ thống đăng tin nhắn khi tạo mới, xác thực yêu cầu nghỉ, hoặc từ chối yêu cầu.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi xác nhận Ngày nghỉ, hệ thống thực hiện các hành động sau:

Cập nhật trạng thái và kiểm tra
Hệ thống chuyển trạng thái Ngày nghỉ sang đã xác nhận.
Hệ thống kiểm tra các yêu cầu nghỉ chưa được xác nhận trước khi phê duyệt.
Hệ thống kiểm tra các nhân viên không được làm việc trong kỳ nghỉ lễ.

Đồng bộ dữ liệu công và lịch làm việc
Hệ thống tạo hoặc cập nhật Công để xử lý xung đột giữa thời gian nghỉ và thời gian làm việc.
Hệ thống tạo lại các bản ghi Công liên quan.
Hệ thống xử lý xung đột giữa thời gian nghỉ và thời gian làm việc.

Ghi nhận dữ liệu quản trị
Hệ thống tạo Phát sinh KT Quản trị khi xác nhận Ngày nghỉ.

Cập nhật hoạt động
Hệ thống cập nhật việc cần làm liên quan đến Ngày nghỉ.

Liên kết nguồn lực
Hệ thống tạo Chi tiết nguồn lực nghỉ khi có dữ liệu liên quan.
Hệ thống chia tách Ngày nghỉ khi cần thiết.

> **Lưu ý:** Các hành động tạo **Phát sinh KT Quản trị** và **Công** diễn ra trong quá trình xác nhận **Ngày nghỉ**.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

#### Phân tích Ngày nghỉ
*   Đường dẫn truy cập: chưa xác định [?]
*   Quyền xem: chưa xác định [?]
*   Tham số lọc: chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: chưa xác định [?]
*   Định dạng: chưa xác định [?]
*   Khổ giấy: chưa xác định [?]
*   In nhiều bản ghi: chưa xác định [?]
*   Ngôn ngữ in: chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: chưa xác định [?]

Hệ thống hỗ trợ xem báo cáo Phân tích Ngày nghỉ dưới các dạng: cây, biểu đồ, bảng xoay, lịch và biểu mẫu.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| Officer: Manage all requests | có | có | có | có |
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập của nhóm và quy tắc lọc bản ghi. Quyền truy cập của nhóm được gộp lại, trong khi các quy tắc lọc toàn cục phải thỏa mãn đồng thời, và các quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty để dữ liệu chỉ hiển thị trong phạm vi công ty đang chọn. Các trường, nút và menu hiển thị hoặc ẩn tùy thuộc vào nhóm quyền của người dùng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền như xác nhận, từ chối hoặc hủy đơn.

Các vai trò cụ thể như sau:
- Người dùng cơ bản: Có quyền xem và thực hiện các thao tác với bản ghi thuộc quyền quản lý của mình hoặc các bản ghi mà họ là người theo dõi [?].
- Người quản lý phụ trách: Có quyền xem và chỉnh sửa bản ghi khi loại nghỉ phép là cho nhân viên và trạng thái không phải là đã xác nhận.
- Người dùng hệ thống: Có quyền xem, tạo và xóa bản ghi cho mọi loại nghỉ phép.
- Quản trị viên nghỉ phép: Có quyền quản trị trên các bản ghi nghỉ phép.

> **Lưu ý:** Các quy tắc lọc bản ghi như quyền xem của nhân viên, quyền quản lý và quyền theo dõi được áp dụng cho nhóm người dùng cơ bản.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Đơn liên kết | Danh sách dòng con của chứng từ | Ngày nghỉ |
| Tệp đính kèm | Danh sách dòng con của chứng từ | tệp đính kèm |
| Chi tiết phân tích | Danh sách dòng con của chứng từ | Phát sinh KT Quản trị |
| Chấm công PoW | Danh sách dòng con của chứng từ | Phát sinh KT Quản trị |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-007 | Hệ thống gán giá trị cho trường Tên hiển thị dựa trên trường Tên riêng dựa trên quyền hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-H-008 | Họp tác vụ vô hiệu hóa các bản ghi công việc liên quan đến kỳ nghỉ khi người dùng điều chỉnh ngày tháng. | Hất bỏ trạng thái cũ của bản ghi công việc để khớp với trạng thái kỳ nghỉ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_leave.md](../../_tech/HCM/hr_leave.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
