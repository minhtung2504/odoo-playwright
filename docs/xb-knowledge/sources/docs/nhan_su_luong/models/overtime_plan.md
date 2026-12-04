---
title: Lập kế hoạch tăng ca
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.overtime.plan
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Lập kế hoạch tăng ca

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lập kế hoạch tăng ca
- [Ai thao tác](#phân-quyền): Hệ thống cho phép lập kế hoạch tăng ca và quản lý quy trình phê duyệt.
- [Quy trình](#quy-trình): Cần trình, Cần duyệt, Đã duyệt, Đã từ chối, Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Validate, Refuse, Mark as Draft, View approval await entries, Reload, Match Timesheet, Cancel
- [Chặn chính](#quy-tắc-chặn): Trùng lịch tăng ca, trạng thái không hợp lệ khi bấm nút, thiếu thông tin nhân viên, thời gian bắt đầu sau thời gian kết thúc
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lập kế hoạch tăng ca: Đặt lại bản ghi đã từ chối:
Cách hỏi khác: -
Đưa bản ghi về trạng thái nháp.
Nhấn nút Mark as Draft khi bản ghi có trạng thái Cần duyệt hoặc Đã từ chối.
Hệ thống cập nhật trạng thái thành Cần trình và xóa bỏ người duyệt.
Xem mục Đặt lại.

#### Lập kế hoạch tăng ca: Hủy kế hoạch tăng ca:
Cách hỏi khác: -
Hệ thống chuyển trạng thái bản ghi thành Đã hủy.
Nhấn nút Cancel khi bản ghi không ở trạng thái Có thể hủy hoặc đang ở trạng thái Đã hủy.
Hệ thống mở cửa sổ mới hiển thị thông tin hủy kế hoạch tăng ca với ID của kế hoạch hiện tại.
Xem mục Hủy.

#### Lập kế hoạch tăng ca: Tại sao không thể phê duyệt kế hoạch:
Cách hỏi khác: -
Hệ thống báo lỗi vì bản ghi chưa được xác nhận.
Điều kiện để bấm nút Validate là bản ghi phải ở trạng thái Cần duyệt.
Nếu bản ghi chưa được xác nhận, hệ thống báo "Overtime Plan must be confirmed in order to approve it."
Xem mục Validate.

#### Lập kế hoạch tăng ca: Tại sao không thể từ chối kế hoạch:
Cách hỏi khác: -
Hệ thống báo lỗi vì bản ghi chưa được xác nhận hoặc phê duyệt.
Điều kiện để bấm nút Refuse là bản ghi phải ở trạng thái Cần trình, Cần duyệt hoặc Đã duyệt.
Nếu không thỏa mãn, hệ thống báo "Overtime Plan must be confirmed or validated in order to refuse it."
Xem mục Refuse.

#### Lập kế hoạch tăng ca: Tại sao không thể đặt lại bản ghi:
Cách hỏi khác: -
Hệ thống báo lỗi vì bản ghi không nằm trong trạng thái cho phép đặt lại.
Điều kiện để bấm nút Mark as Draft là bản ghi phải ở trạng thái Cần duyệt hoặc Đã từ chối.
Nếu không thỏa mãn, hệ thống báo "Overtime Plan state must be "Refused" or "To Approve" in order to be reset to draft."
Xem mục Mark as Draft.

#### Lập kế hoạch tăng ca: Xử lý khi trùng lịch tăng ca:
Cách hỏi khác: -
Hệ thống sẽ báo lỗi và không cho lưu thay đổi.
Hệ thống kiểm tra trùng lặp thời gian khi tạo kế hoạch tăng ca.
Nếu một nhân viên đã có kế hoạch tăng ca trùng với khoảng thời gian đang nhập, hệ thống sẽ báo lỗi.
Xem mục Sửa và xóa theo trạng thái.

#### Lập kế hoạch tăng ca: Xử lý khi nhập sai thời gian:
Cách hỏi khác: -
Hệ thống báo lỗi và không cho lưu thay đổi.
Hệ thống kiểm tra ràng buộc cơ sở dữ liệu cho các trường Ngày bắt đầu, Ngày Kết thúc, Giờ bắt đầu và Giờ Kết thúc.
Ví dụ: Hệ thống báo lỗi nếu "The Start Time must be anterior to the End Time."
Xem mục Quy tắc chặn.

#### Lập kế hoạch tăng ca: Xác nhận kế hoạch tăng ca: Làm thế nào để chuyển trạng thái từ Cần trình sang Cần duyệt?
Cách hỏi khác: Xác nhận kế hoạch; Chuyển sang Cần duyệt
Nhấn nút Confirm trên bản ghi có trạng thái Cần trình. Hệ thống sẽ lọc các bản ghi Cần trình, cập nhật trạng thái thành Cần duyệt và tạo hoạt động mới.
Xem mục Confirm.

#### Lập kế hoạch tăng ca: Từ chối kế hoạch tăng ca: Làm thế nào để từ chối một bản ghi?
Cách hỏi khác: Từ chối yêu cầu; Hủy bỏ kế hoạch
Nhấn nút Refuse trên bản ghi có trạng thái Cần trình, Cần duyệt hoặc Đã duyệt. Hệ thống cập nhật trạng thái thành Đã từ chối, gán người phê duyệt là nhân viên hiện tại và gửi thông báo đến người dùng liên quan.
Xem mục Refuse.

#### Lập kế hoạch tăng ca: Duyệt kế hoạch tăng ca: Làm thế nào để phê duyệt bản ghi?
Cách hỏi khác: Duyệt kế hoạch; Xác nhận phê duyệt
Nhấn nút Validate trên bản ghi có trạng thái Cần duyệt. Hệ thống cập nhật trạng thái thành Đã duyệt, cập nhật người duyệt là nhân viên hiện tại và kiểm tra giới hạn giờ tăng ca trong ngày.
Xem mục Validate.

#### Lập kế hoạch tăng ca: Khớp dữ liệu chấm công: Làm thế nào để khớp dữ liệu chấm công?
Cách hỏi khác: Match Timesheet; Khớp chấm công
Chọn bản ghi có trạng thái Khớp Chấm công và nhấn nút Match Timesheet. Hệ thống thực hiện khớp dữ liệu chấm công với thời gian đăng ký tăng ca.
Xem mục Match Timesheet.

#### Lập kế hoạch tăng ca: Tải lại kế hoạch: Làm thế nào để tính toán lại các dòng liên quan?
Cách hỏi khác: Reload kế hoạch; Làm mới dữ liệu
Chọn bản ghi ở trạng thái Cần trình và nhấn nút Reload. Hệ thống sẽ lọc các bản ghi Cần trình, tính toán lại ID hợp đồng và tính toán lại các dòng liên quan.
Xem mục Reload.

#### Lập kế hoạch tăng ca: Kiểm tra trùng lặp: Hệ thống có kiểm tra trùng lịch tăng ca không?
Cách hỏi khác: Báo lỗi khi trùng lịch; Kiểm tra trùng lặp
Có, hệ thống kiểm tra trùng lặp thời gian khi tạo kế hoạch tăng ca. Nếu một nhân viên đã có kế hoạch tăng ca trùng với khoảng thời gian đang nhập, hệ thống sẽ báo lỗi.
Xem mục Sửa và xóa theo trạng thái.

#### Lập kế hoạch tăng ca: Các trường tự động lấy dữ liệu: Trường Nhân viên lấy từ đâu?
Cách hỏi khác: Nhân viên tự lấy từ đâu; Sửa trường Nhân viên được không?
Trường Nhân viên được hệ thống tự lấy hoặc tự tính. Người dùng không thể sửa thủ công trường này.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Truy cập menu theo đường dẫn: Overtime ‣ Planning ‣ Planning.

Các danh mục cần khai báo trước bao gồm:
- Lịch làm việc
- Công ty
- Tiền tệ
- Phòng Ban
- Nhân viên
- Công ty của nhân viên
- Nhãn Nhân viên
- Chế độ công ty
- Người phê duyệt
- Người dùng
- Lý do
- Hợp đồng
- Dự án

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Cần trình -> Cần duyệt -> Đã duyệt / Đã từ chối / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Cần trình | Cần duyệt | Confirm | - | theo điều kiện trên màn hình |
| Cần duyệt | Đã duyệt | Validate | Officer | Trạng thái khác Cần duyệt |
| Cần duyệt | Đã từ chối | Refuse | - | không Có thể duyệt hoặc Trạng thái không thuộc (Cần duyệt, validate1, Đã duyệt) |
| Cần trình, Đã từ chối | Cần trình | Mark as Draft | - | không Có thể đặt lại hoặc Trạng thái không thuộc [Cần duyệt, Đã từ chối] |
| Cần trình, Cần duyệt, Đã duyệt, Đã từ chối, Đã hủy | Cần trình | Cancel | - | không Có thể hủy hoặc Trạng thái là Đã hủy |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Planning.
2. Chọn tạo mới kế hoạch tăng ca.
3. Nhập các thông tin bắt buộc:
    - Lý do
    - Ngày
    - Giờ bắt đầu
    - Giờ Kết thúc
    - Ngày bắt đầu
    - Ngày Kết thúc
4. Nhấn nút Confirm để lưu bản ghi.
Kết quả: Hệ thống tạo mới bản ghi kế hoạch tăng ca.

### Xác nhận
1. Chọn bản ghi cần xử lý.
2. Nhấn nút Validate.
Kết quả: Hệ thống chuyển trạng thái bản ghi.

### Hủy
1. Chọn bản ghi cần hủy.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái bản ghi thành Đã hủy.

### Đặt lại
1. Chọn bản ghi có trạng thái Cần duyệt hoặc Đã từ chối.
2. Nhấn nút Mark as Draft.
Kết quả: Hệ thống đưa bản ghi về trạng thái nháp.

### Khớp Chấm công
1. Chọn bản ghi có trạng thái Khớp Chấm công.
2. Nhấn nút Match Timesheet.
Kết quả: Hệ thống thực hiện khớp dữ liệu chấm công.

### Khớp lại Chấm công
1. Chọn bản ghi không ở trạng thái Khớp Chấm công.
2. Nhấn nút Rematch Timesheet.
Kết quả: Hệ thống thực hiện khớp lại dữ liệu chấm công.

### Tải lại
1. Chọn bản ghi ở trạng thái Chỉ đọc.
2. Nhấn nút Reload.
3. Xác nhận thông báo: This action will recompute related contracts and remove existing lines before generating new ones for the table below. Are you sure to proceed?
Kết quả: Hệ thống tính toán lại các hợp đồng liên quan và xóa các dòng hiện tại trước khi tạo dòng mới cho bảng bên dưới.

### Xem yêu cầu phê duyệt
1. Nhấn nút View approval await entries.
Kết quả: Hệ thống hiển thị các mục đang chờ phê duyệt.

## Kịch bản minh họa

Người dùng tạo kế hoạch tăng ca và gửi yêu cầu phê duyệt. Hệ thống ghi nhận trạng thái Cần trình. Người dùng nhấn nút Confirm để chuyển trạng thái sang Cần duyệt. Nhân viên có thẩm quyền kiểm tra và nhấn nút Validate. Hệ thống tự động cập nhật trạng thái thành Đã duyệt, tự động điền trường Người duyệt là nhân viên hiện tại và cập nhật hoạt động cho các yêu cầu thuộc chế độ nhân viên. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kế hoạch tăng ca bị từ chối
Người dùng tạo kế hoạch tăng ca ở trạng thái Cần trình hoặc Cần duyệt. Nhân viên có thẩm quyền nhấn nút Refuse. Hệ thống cập nhật trạng thái thành Đã từ chối, tự động gán người phê duyệt là nhân viên hiện tại và gửi thông báo đến người dùng liên quan với nội dung "Your overtime plan on [ngày] has been refused". Hệ thống ghi chatter và cập nhật hoạt động liên quan đến việc phê duyệt kế hoạch tăng ca. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Đặt lại kế hoạch tăng ca từ trạng thái Đã từ chối
Người dùng có kế hoạch tăng ca ở trạng thái Đã từ chối. Người dùng nhấn nút Mark as Draft. Hệ thống cập nhật trạng thái thành Cần trình, xóa bỏ người duyệt và ghi chatter về hoạt động liên quan đến phê duyệt. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (52 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Chế độ kế hoạch | Plan Mode | Chọn chế độ lập kế hoạch. | Tùy chỉnh Xboss |
| Tên | Name | Đặt tên cho kế hoạch. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái phê duyệt của kế hoạch. | Tùy chỉnh Xboss |
| Lịch làm việc | Resource Calendar Id | Chọn lịch làm việc áp dụng cho kế hoạch. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý kế hoạch. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn đơn vị tiền tệ. | Tùy chỉnh Xboss |
| Không khớp múi giờ | Tz Mismatch | - | Tùy chỉnh Xboss |
| Múi giờ | Tz | Chọn múi giờ làm việc. | Tùy chỉnh Xboss |
| Phòng Ban | Department | Chọn phòng ban quản lý kế hoạch. | Tùy chỉnh Xboss |
| Nhân viên | Employees | Chọn danh sách nhân viên công khai. | Tùy chỉnh Xboss |
| Nhân viên | Employees | Chọn danh sách nhân viên áp dụng. | Tùy chỉnh Xboss |
| Loại trừ nhân viên | Exclude Employees | Chọn danh sách nhân viên loại trừ. | Tùy chỉnh Xboss |
| Nhân viên | All Employee Ids | Chọn danh sách toàn bộ nhân viên. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên cụ thể. | Tùy chỉnh Xboss |
| Nhân viên đang hoạt động | Employee Active | Xác nhận nhân viên đang hoạt động. | Tùy chỉnh Xboss |
| Công ty của nhân viên | Employee Company | Chọn công ty của nhân viên. | Tùy chỉnh Xboss |
| Nhiều nhân viên | Multi Employee | Xác nhận kế hoạch cho nhiều nhân viên. | Tùy chỉnh Xboss |
| Nhãn Nhân viên | Employee Tag | Chọn loại nhân viên. | Tùy chỉnh Xboss |
| Chế độ công ty | Company Mode | Chọn chế độ công ty. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Lưu tên người phê duyệt. | Tùy chỉnh Xboss |
| Có thể đặt lại | Can reset | Xác nhận quyền đặt lại kế hoạch. | Tùy chỉnh Xboss |
| Có thể duyệt | Can Approve | Xác nhận quyền phê duyệt kế hoạch. | Tùy chỉnh Xboss |
| Có thể hủy | Can Cancel | Xác nhận quyền hủy kế hoạch. | Tùy chỉnh Xboss |
| Người dùng | User | Lưu thông tin người dùng. | Tùy chỉnh Xboss |
| Lý do | Reason | Chọn lý do tăng ca. | Tùy chỉnh Xboss |
| Ngày | Date | Chọn ngày làm việc tăng ca. | Tùy chỉnh Xboss |
| Giờ bắt đầu | Start Time | Chọn giờ bắt đầu làm việc. | Tùy chỉnh Xboss |
| Giờ Kết thúc | End Time | Chọn giờ kết thúc làm việc. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Chọn ngày giờ bắt đầu. | Tùy chỉnh Xboss |
| Ngày Kết thúc | End Date | Chọn ngày giờ kết thúc. | Tùy chỉnh Xboss |
| Cưỡng bức chế độ nhận diện | Force Recognition Mode | Chọn cách thức ghi nhận tăng ca. | Tùy chỉnh Xboss |
| Có thể Nhận diện | Can Recognize | - | Tùy chỉnh Xboss |
| Hợp đồng | Contract | Chọn hợp đồng lao động liên quan. | Tùy chỉnh Xboss |
| Chữ cảnh báo không có hợp đồng | No Contract Warning Text | - | Tùy chỉnh Xboss |
| Dòng Kế hoạch | Plan Lines | Xem chi tiết các dòng kế hoạch. | Tùy chỉnh Xboss |
| Số Giờ Kế hoạch | Planned Hours | Xem tổng số giờ kế hoạch. | Tùy chỉnh Xboss |
| Chi trả Tăng ca theo Kế hoạch | Planned Overtime Pay | Xem chi phí tăng ca dự kiến. | Tùy chỉnh Xboss |
| Số Giờ Tăng ca Thực tế | Actual Overtime Hours | Xem số giờ tăng ca thực tế. | Tùy chỉnh Xboss |
| Tiền Tăng ca Thực tế | Actual Overtime Pay | Xem số tiền tăng ca thực tế. | Tùy chỉnh Xboss |
| Đã tính trong phiếu lương không phải dự thảo | Included in Non-Draft Payslip | Xác nhận kế hoạch đã có trong phiếu lương. | Tùy chỉnh Xboss |
| Chỉ đọc | Readonly | - | Tùy chỉnh Xboss |
| Hợp đồng không khớp | Mismatched Contracts | This technical field stores employees that mismatch this plan with their contracts. | Tùy chỉnh Xboss |
| Tổng số giờ có mặt khớp | Matched Attendance Hours | - | Tùy chỉnh Xboss |
| Khớp Chấm công | Timesheet Match Ids | - | Tùy chỉnh Xboss |
| Bản ghi chấm công liên quan | Related Timesheet Entries | - | Tùy chỉnh Xboss |
| Số giờ chấm công khớp | Matched Timesheet Hours | - | Tùy chỉnh Xboss |
| Dự án | Project | The project for which this overtime plan is | Tùy chỉnh Xboss |
| Yêu cầu khai báo dự án | Project Required | - | Tùy chỉnh Xboss |
| Nhiệm vụ | Tasks | - | Tùy chỉnh Xboss |
| Dự án | Projects | - | Tùy chỉnh Xboss |
| Phát sinh chấm công chờ duyệt | Approval Await Timesheet Entries | - | Tùy chỉnh Xboss |
| Cần duyệt Chấm công | Need Timesheets Approval | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Chế độ kế hoạch | Người dùng nhập | mặc định Theo Nhân viên | - | Khóa khi Trạng thái khác Cần trình hoặc Trạng thái không thuộc [Cần trình] |
| Tên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Cần trình |
| Trạng thái | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Lịch làm việc | Tự tính | tự tính từ Chế độ kế hoạch, Nhân viên, Phòng Ban, Chế độ công ty (có lưu) | - | Luôn sửa được |
| Công ty | Tự tính | tự tính từ Công ty của nhân viên, Chế độ công ty (có lưu) | - | Khóa khi Chỉ đọc |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Không khớp múi giờ | Tự tính | tự tính từ Múi giờ, Uid | - | Luôn sửa được |
| Múi giờ | Tự tính | tự tính | - | Luôn sửa được |
| Phòng Ban | Tự tính | tự tính từ Nhân viên, Chế độ kế hoạch (có lưu) | Khi Chế độ kế hoạch là Theo Phòng ban | Khóa khi Chỉ đọc |
| Nhân viên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Cần trình |
| Nhân viên | Tự tính | tự tính từ Chế độ kế hoạch (có lưu) | Khi Chế độ kế hoạch là Theo Nhân viên và Trạng thái thuộc (Cần trình, Đã hủy, Đã từ chối) | Không sửa tay (tự tính hoặc tự lấy) |
| Loại trừ nhân viên | Tự tính | tự tính từ Chế độ kế hoạch, Nhãn Nhân viên, Phòng Ban, Chế độ công ty (có lưu) | - | Khóa khi Chỉ đọc |
| Nhân viên | Tự tính | tự tính từ Nhân viên, Nhân viên | - | Luôn sửa được |
| Nhân viên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Chỉ đọc |
| Nhân viên đang hoạt động | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Công ty của nhân viên | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhiều nhân viên | Tự tính | tự tính từ Nhân viên (có lưu) | - | Luôn sửa được |
| Nhãn Nhân viên | Tự tính | tự tính từ Chế độ kế hoạch (có lưu) | Khi Chế độ kế hoạch là Theo Nhãn Nhân viên | Khóa khi Chỉ đọc |
| Chế độ công ty | Tự tính | tự tính từ Chế độ kế hoạch (có lưu) | Khi Chế độ kế hoạch là Theo Công ty | Khóa khi Chỉ đọc |
| Người phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Có thể đặt lại | Tự tính | tự tính từ Trạng thái, Nhân viên, Phòng Ban | - | Luôn sửa được |
| Có thể duyệt | Tự tính | tự tính từ Trạng thái, Nhân viên, Phòng Ban | - | Luôn sửa được |
| Có thể hủy | Tự tính | tự tính từ Uid, Trạng thái, Nhân viên | - | Luôn sửa được |
| Người dùng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Lý do | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Chỉ đọc |
| Ngày | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Giờ bắt đầu | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Khóa khi Chỉ đọc |
| Giờ Kết thúc | Người dùng nhập | mặc định 0.01 | Luôn bắt buộc | Khóa khi Chỉ đọc |
| Ngày bắt đầu | Tự tính | tự tính từ Ngày, Giờ bắt đầu (có lưu) | Luôn bắt buộc | Khóa khi Chỉ đọc |
| Ngày Kết thúc | Tự tính | tự tính từ Ngày, Giờ Kết thúc (có lưu) | Luôn bắt buộc | Khóa khi Chỉ đọc |
| Cưỡng bức chế độ nhận diện | Người dùng nhập | - | - | Khóa khi Chỉ đọc |
| Có thể Nhận diện | Tự tính | tự tính | - | Luôn sửa được |
| Hợp đồng | Tự tính | tự tính từ Nhân viên, Ngày (có lưu) | - | Luôn sửa được |
| Chữ cảnh báo không có hợp đồng | Tự tính | tự tính từ Hợp đồng không khớp | - | Luôn sửa được |
| Dòng Kế hoạch | Tự tính | tự tính từ Ngày bắt đầu, Ngày Kết thúc, Cưỡng bức chế độ nhận diện, Nhân viên (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số Giờ Kế hoạch | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chi trả Tăng ca theo Kế hoạch | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số Giờ Tăng ca Thực tế | Tự tính | tự tính từ Cưỡng bức chế độ nhận diện (có lưu) | - | Luôn sửa được |
| Tiền Tăng ca Thực tế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Đã tính trong phiếu lương không phải dự thảo | Tự tính | tự tính | - | Luôn sửa được |
| Chỉ đọc | Tự tính | tự tính | - | Luôn sửa được |
| Hợp đồng không khớp | Tự tính | tự tính từ Ngày bắt đầu, Ngày Kết thúc, Cưỡng bức chế độ nhận diện, Nhân viên (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng số giờ có mặt khớp | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Khớp Chấm công | Hệ thống điền | - | - | Không sửa tay |
| Bản ghi chấm công liên quan | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số giờ chấm công khớp | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | Khi Yêu cầu khai báo dự án | Luôn sửa được |
| Yêu cầu khai báo dự án | Tự lấy | lấy từ Lý do | - | Luôn sửa được |
| Nhiệm vụ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Dự án | Tự tính | tự tính từ Cưỡng bức chế độ nhận diện, Dự án (có lưu) | - | Luôn sửa được |
| Phát sinh chấm công chờ duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Cần duyệt Chấm công | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Chế độ kế hoạch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo Nhân viên | Lập kế hoạch dựa trên danh sách nhân viên |
| Theo Công ty | Lập kế hoạch dựa trên cấu trúc công ty |
| Theo Phòng ban | Lập kế hoạch dựa trên cấu trúc phòng ban |
| Theo Nhãn Nhân viên | - |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cần trình | Chưa được phê duyệt |
| Cần duyệt | Đang chờ duyệt |
| Đã từ chối | Từ chối yêu cầu |
| Đã duyệt | Đọn hành động phê duyệt |
| Đã hủy | Chứng từ bị hủy bỏ |

Giá trị của Cưỡng bức chế độ nhận diện:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có mặt hoặc Có chấm công | Yêu cầu có mặt hoặc có chấm công |
| Có mặt và Có chấm công | - |

## Giá trị tự động điền

Lúc tạo mới:
- Chế độ kế hoạch: mặc định Theo Nhân viên
- Trạng thái: mặc định tính lúc tạo mới [Code]
- Người dùng: mặc định tính lúc tạo mới [Code]
- Ngày: mặc định fields.Date.context_today
- Giờ bắt đầu: mặc định 0.0
- Giờ Kết thúc: mặc định 0.01

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên, Lịch làm việc, Công ty, Phòng Ban, Nhân viên, Loại trừ nhân viên, Nhiều nhân viên, Nhãn Nhân viên, Chế độ công ty, Ngày bắt đầu, Ngày Kết thúc, Hợp đồng, Dòng Kế hoạch, Số Giờ Kế hoạch, Chi trả Tăng ca theo Kế hoạch, Số Giờ Tăng ca Thực tế, Tiền Tăng ca Thực tế, Hợp đồng không khớp, Tổng số giờ có mặt khớp, Bản ghi chấm công liên quan, Số giờ chấm công khớp, Nhiệm vụ, Dự án

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Validate | ẩn khi Trạng thái khác Cần duyệt | Officer | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi không Có thể duyệt hoặc Trạng thái không thuộc (Cần duyệt, validate1, Đã duyệt) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi không Có thể hủy hoặc Trạng thái là Đã hủy | - | Tùy chỉnh Xboss | có |
| Mark as Draft | ẩn khi không Có thể đặt lại hoặc Trạng thái không thuộc [Cần duyệt, Đã từ chối] | - | Tùy chỉnh Xboss | có |
| Reload | ẩn khi Chỉ đọc | - | Tùy chỉnh Xboss | có |
| Match Timesheet | ẩn khi Khớp Chấm công | no one | Tùy chỉnh Xboss | có |
| Rematch Timesheet | ẩn khi không Khớp Chấm công | no one | Tùy chỉnh Xboss | có |
| View approval await entries | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Validate
- Kích hoạt: nút Validate trên Lập kế hoạch tăng ca
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Cần duyệt. Thiếu thì hệ thống báo "Overtime Plan must be confirmed in order to approve it."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của kế hoạch tăng ca.
  2. Hệ thống cập nhật trạng thái thành Đã duyệt.
  3. Hệ thống cập nhật trường Người duyệt là nhân viên hiện tại.
  4. Hệ thống cập nhật hoạt động cho các yêu cầu thuộc chế độ nhân viên.
  5. Hệ thống kiểm tra giới hạn giờ tăng ca trong ngày.
- Dữ liệu tự lấy: Người duyệt lấy từ nhân viên hiện tại
- Kết quả: Trạng thái đổi thành Đã duyệt; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Kế hoạch tăng ca ở trạng thái Cần duyệt -> Nhấn Validate -> Trạng thái chuyển thành Đã duyệt.

#### Refuse
- Kích hoạt: nút Refuse trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Cần trình, Cần duyệt hoặc Đã duyệt. Thiếu thì hệ thống báo "Overtime Plan must be confirmed or validated in order to refuse it."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của kế hoạch tăng ca.
  2. Hệ thống cập nhật trạng thái thành Đã từ chối và gán người phê duyệt là nhân viên hiện tại.
  3. Hệ thống gửi thông báo đến người dùng liên quan với nội dung "Your overtime plan on [ngày] has been refused".
  4. Hệ thống cập nhật hoạt động (activity) liên quan đến việc phê duyệt kế hoạch tăng ca.
- Dữ liệu tự lấy: người phê duyệt lấy từ nhân viên hiện tại
- Kết quả: trạng thái đổi thành Đã từ chối; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Mark as Draft
- Kích hoạt: nút Mark as Draft trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải thuộc [Cần duyệt, Đã từ chối]. Thiếu thì hệ thống báo "Overtime Plan state must be \"Refused\" or \"To Approve\" in order to be reset to draft."
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Cần trình
  2. Hệ thống xóa bỏ người duyệt
  3. Hệ thống cập nhật hoạt động liên quan đến phê duyệt
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Cần trình; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### View approval await entries
- Kích hoạt: nút View approval await entries trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các bản ghi chấm công thuộc danh sách phê duyệt chờ chấm công của bản ghi hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reload
- Kích hoạt: nút Reload trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Cần trình.
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có trạng thái Cần trình.
  2. Hệ thống tính toán lại ID hợp đồng.
  3. Hệ thống tính toán lại các dòng liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Match Timesheet
- Kích hoạt: nút Match Timesheet trên Lập kế hoạch tăng ca
- Ai được chạy: no one. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện khớp dữ liệu chấm công với thời gian đăng ký tăng ca.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Cần trình
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có trạng thái Cần trình
  2. Hệ thống cập nhật trạng thái của các bản ghi này thành Cần duyệt
  3. Hệ thống tạo hoạt động mới cho các bản ghi này
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Cần duyệt; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Lập kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không phải Có thể hủy hoặc Trạng thái là Đã hủy.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới hiển thị thông tin hủy kế hoạch tăng ca với ID của kế hoạch hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code]

Trình hủy kế hoạch tăng ca mở từ nút Cancel. Người dùng cần chọn một bản ghi kế hoạch tăng ca trước khi mở.

Các trường nhập và mặc định:
- Kế hoạch Tăng ca: Luôn bắt buộc, mặc định là -.
- Lý do: Luôn bắt buộc, mặc định là -.

Kết quả: Hệ thống thực hiện hủy kế hoạch tăng ca dựa trên lý do được cung cấp. Thông báo thành công hiển thị sau khi hoàn tất.

Nút Delete Overtime Plan hiển thị luôn để thực hiện hành động xóa.

Hành động này không thể hủy sau khi đã xác nhận.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày Kết thúc, Nhân viên | "An employee already created overtime plan which overlaps with this period:%s" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày Kết thúc, Nhân viên | "You've already created overtime plan which overlaps with this period: %s " | [?] |
| Lưu thay đổi Dòng Kế hoạch | "This modification is not allowed in the current state." | [?] |
| Bấm nút Validate | "Overtime Plan must be confirmed in order to approve it." | [?] |
| Bấm nút Refuse | "Overtime Plan must be confirmed or validated in order to refuse it." | [?] |
| Bấm nút Mark as Draft | "Overtime Plan state must be "Refused" or "To Approve" in order to be reset to draft." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The employee, department, company or employee category of this plan is missing. Please make sure that your user login is linked to an employee." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Start Time must be anterior to the End Time." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Start Time must be greater than or equal to 0 and less than 24." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The End Time must be greater than 0 and less than or equal to 24." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Start Date must be anterior to the End Date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Chế độ kế hoạch | Cần trình | Cho phép sửa |
| Tên | Cần trình | Cho phép sửa |
| Nhân viên | Cần trình | Cho phép sửa |
| Công ty | Khác Cần trình | Khóa |
| Phòng Ban | Khác Cần trình | Khóa |
| Loại trừ nhân viên | Khác Cần trình | Khóa |
| Nhãn Nhân viên | Khác Cần trình | Khóa |
| Chế độ công ty | Khác Cần trình | Khóa |
| Lý do | Khác Cần trình | Khóa |
| Ngày | Khác Cần trình | Khóa |
| Giờ bắt đầu | Khác Cần trình | Khóa |
| Giờ Kết thúc | Khác Cần trình | Khóa |
| Ngày bắt đầu | Khác Cần trình | Khóa |
| Ngày Kết thúc | Khác Cần trình | Khóa |
| Cưỡng bức chế độ nhận diện | Khác Cần trình | Khóa |
| Người phê duyệt | Khác Cần trình | Khóa |
| Dòng Kế hoạch | Khác Cần trình | Khóa |
| Hợp đồng không khớp | Khác Cần trình | Khóa |
| Khớp Chấm công | Khác Cần trình | Khóa |

Lưu ý: Các trường sau đây không cho phép sửa thủ công:
* Nhân viên (tự tính hoặc tự lấy)
* Dòng Kế hoạch (tự tính hoặc tự lấy)
* Hợp đồng không khớp (tự tính hoặc tự lấy)

Quan trọng: Hệ thống kiểm tra trùng lặp thời gian khi tạo kế hoạch tăng ca. Nếu một nhân viên đã có kế hoạch tăng ca trùng với khoảng thời gian đang nhập, hệ thống sẽ báo lỗi.

Thông tin bổ sung:
* Việc thêm mới hoặc chỉnh sửa dòng kế hoạch không được phép thực hiện ở trạng thái hiện tại [?].
* Việc xóa chứng từ Lập kế hoạch tăng ca chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Lập kế hoạch tăng ca không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống hỗ trợ thực hiện hành động Giải quyết sự lệch khớp hợp đồng thông qua hành động máy chủ. Hành động này được gắn vào menu của bản ghi Lập kế hoạch tăng ca.

Hệ thống gửi thông báo qua email và cập nhật hoạt động cho các hành động sau:
*   Từ chối
*   Hủy cưỡng bức
*   Cập nhật hoạt động

Các trường sau đây được theo dõi thay đổi trên chứng từ:
*   Trạng thái
*   Nhân viên
*   Lý do
*   Ngày bắt đầu
*   Ngày Kết thúc
*   Cưỡng bức chế độ nhận diện

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Báo cáo Chi phí tăng ca
* Đường dẫn truy cập: Truy cập từ danh sách Lập kế hoạch tăng ca.
* Quyền xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Lập kế hoạch tăng ca.
* Định dạng: Chưa xác định [?].
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, hệ thống sẽ gộp quyền của tất cả các nhóm đó. Quy tắc lọc bản ghi áp dụng cho mọi người dùng, nhưng các quy tắc thuộc nhóm chỉ áp dụng cho thành viên trong nhóm đó. Đối với các quy tắc toàn cục, hệ thống yêu cầu tất cả các quy tắc phải thỏa mãn đồng thời.

Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu và quy tắc lọc theo công ty đang chọn. Các trường, nút và menu sẽ bị ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo tính toàn vẹn của dữ liệu.

Quy tắc lọc bản ghi:
- Người dùng chỉ thấy bản ghi thuộc về chính mình.
- Người dùng có thể xem bản ghi mà họ đang theo dõi.
- Quản lý nhóm có quyền xem bản ghi nếu họ là quản lý trực tiếp của nhân viên hoặc quản lý cấp trên của bộ phận nhân viên.
- Nhân viên trực tiếp làm thêm giờ có quyền xem và chỉnh sửa bản ghi.
- Quản lý phòng ban có quyền xem và chỉnh sửa bản ghi nếu họ là quản lý trực tiếp của nhân viên hoặc quản lý cấp trên của bộ phận nhân viên.
- Quy tắc đa công ty cho phép xem bản ghi thuộc công ty đang chọn hoặc không thuộc công ty nào.

Vai trò và quyền hạn:
- Người dùng cơ bản: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- Quản lý nhóm: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- Nhân viên trực tiếp làm thêm giờ: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- Quản lý phòng ban: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- [?] Vai trò cụ thể cho các chức năng khác chưa xác định.

> **Lưu ý:** Các quy tắc lọc bản ghi được thiết lập để đảm bảo tính bảo mật dữ liệu giữa các phòng ban và cá nhân.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng Kế hoạch | Danh sách dòng con của chứng từ | Chi tiết kế hoạch tăng ca |
| Khớp Chấm công | Danh sách dòng con của chứng từ | Khớp chấm công dòng kế hoạch tăng ca |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_overtime_plan.md](../../_tech/HCM/hr_overtime_plan.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
