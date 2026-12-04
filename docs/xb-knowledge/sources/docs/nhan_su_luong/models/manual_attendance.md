---
title: Yêu cầu bổ sung chấm công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.manual.attendance
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Yêu cầu bổ sung chấm công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Yêu cầu bổ sung chấm công là chứng từ dùng để yêu cầu bổ sung thông tin chấm công.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Để xác nhận chuyển sang Cần phê duyệt bằng nút Confirm, Cần phê duyệt chuyển sang Phê duyệt thứ hai bằng nút Approve, Phê duyệt thứ hai chuyển sang Đã phê duyệt bằng nút Validate, các trạng thái Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt chuyển sang Đã từ chối bằng nút Refuse, Đã hủy chuyển sang Đã hủy bằng nút Cancel, Cần phê duyệt và Đã từ chối chuyển sang Để xác nhận bằng nút Mark as Draft.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Validate, Refuse, Cancel, Mark as Draft
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu bổ sung chấm công: Tại sao không thể từ chối yêu cầu khi đang ở trạng thái Để xác nhận
Cách hỏi khác: Lỗi không thể từ chối khi trạng thái là Để xác nhận
Hệ thống yêu cầu trạng thái hiện tại phải thuộc các trạng thái Cần phê duyệt, Phê duyệt thứ hai hoặc Đã phê duyệt mới cho phép thực hiện từ chối. Nếu không thỏa mãn, hệ thống báo lỗi "Manual Attendance must be confirmed or validated in order to refuse it."
Xem mục Refuse.

#### Yêu cầu bổ sung chấm công: Nút Validate thực hiện những gì
Cách hỏi khác: Validate làm gì
Hệ thống cập nhật trạng thái của yêu cầu thành Đã phê duyệt. Hệ thống kiểm tra quy tắc xác nhận để gộp yêu cầu vào nhóm phê duyệt lần một hoặc lần hai và xác định danh sách nhân viên liên quan. Hệ thống kiểm tra sự trùng lặp về thời gian với các yêu cầu khác.
Xem mục Validate.

#### Cách hủy yêu cầu bổ sung chấm công
Cách hỏi khác: Hủy yêu cầu
Sử dụng nút Cancel hoặc Wizard để thực hiện. Khi sử dụng Wizard, chọn bản ghi Yêu cầu chấm công trước khi nhập Lý do và nhấn xác nhận để hệ thống thực hiện hủy yêu cầu chấm công thủ công.
Xem mục Hủy.

#### Yêu cầu bổ sung chấm công: Hệ thống xử lý thế nào khi nhấn nút Approve
Cách hỏi khác: Approve xử lý như thế nào
Hệ thống kiểm tra trạng thái của yêu cầu, nếu không phải là Cần phê duyệt sẽ báo lỗi. Nếu hợp lệ, hệ thống xác định loại phê duyệt của loại chấm công để cập nhật trạng thái thành Phê duyệt thứ hai (nếu là Cả hai) hoặc thực hiện quy trình phê duyệt thông thường và cập nhật hoạt động dựa trên trạng thái hiện tại.
Xem mục Approve.

#### Yêu cầu bổ sung chấm công: Tại sao không thể xóa chứng từ khi đã phê duyệt
Cách hỏi khác: Lỗi không xóa được khi Đã phê duyệt
Người dùng không thể xóa chứng từ nếu chứng từ đang ở trạng thái Đã hủy hoặc Đã phê duyệt.
Xem mục Sửa và xóa theo trạng thái.

#### Hệ thống kiểm tra gì khi xác nhận yêu cầu bổ sung chấm công?
Cách hỏi khác: Quy tắc xác nhận là gì?
Hệ thống kiểm tra nếu có yêu cầu nào chưa ở trạng thái xác nhận hoặc xác nhận 1 và loại xác nhận không phải là không xác nhận thì báo lỗi yêu cầu phải xác nhận trước khi phê duyệt. Sau khi kiểm tra thành công, hệ thống cập nhật trạng thái sang phê duyệt và phân loại yêu cầu dựa trên loại xác nhận.
Xem mục Liên kết phân hệ khác.

#### Yêu cầu bổ sung chấm công: Ai có quyền thực hiện nút Validate?
Cách hỏi khác: Ai được phép xác nhận?
Officer: Manage attendances.
Xem mục Nút bấm và chức năng.

#### Yêu cầu bổ sung chấm công: Hệ thống báo lỗi gì khi nhấn nút Refuse ở trạng thái không hợp lệ?
Cách hỏi khác: Điều kiện để từ chối là gì?
Hệ thống báo "Manual Attendance must be confirmed or validated in order to refuse it." nếu trạng thái không thuộc (Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt).
Xem mục Nút bấm và chức năng.

#### Yêu cầu bổ sung chấm công: Nút Mark as Draft có tác động gì đến các yêu cầu liên kết?
Cách hỏi khác: Đặt lại trạng thái nháp ảnh hưởng thế nào?
Hệ thống tìm các yêu cầu liên kết, thực hiện đặt lại trạng thái nháp cho các yêu cầu này và xóa bỏ chúng.
Xem mục Nút bấm và chức năng.

#### Yêu cầu bổ sung chấm công: Hệ thống xử lý thế nào nếu phát hiện trùng lặp thời gian khi Validate?
Cách hỏi khác: Quy tắc kiểm tra trùng lặp?
Nếu phát hiện trùng lặp và đơn vị yêu cầu không phải là Ngày hoặc có bất kỳ yêu cầu nào đơn vị là Giờ, hệ thống báo "You can not have 2 manual attendance that overlaps on the same day."
Xem mục Nút bấm và chức năng.

#### Yêu cầu bổ sung chấm công: Trạng thái nào được phép sử dụng nút Mark as Draft?
Cách hỏi khác: Khi nào có thể đưa về bản thảo?
Trạng thái của yêu cầu phải thuộc [Cần phê duyệt, Đã từ chối]. Nếu không thỏa mãn, hệ thống báo "Manual Attendance state must be \"Refused\" or \"To Approve\" in order to be reset to draft."
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Attendances ‣ Manual Attendance ‣ Attendance Request để thực hiện các thao tác liên quan đến yêu cầu bổ sung chấm công.

Các danh mục cần khai báo trước bao gồm:
- Người dùng
- Quản lý
- Loại yêu cầu bổ sung chấm công
- Nhân viên
- Công ty của nhân viên
- Công ty
- Phòng ban
- Lịch làm việc
- Yêu cầu cha
- Chế độ công ty
- Phê duyệt đầu tiên
- Phê duyệt thứ hai
- Mẫu ca làm việc
- Ca trực

Các tham số cần bật chưa xác định [?].

Cách cấp số chứng từ không có.

## Quy trình

Để xác nhận -> Cần phê duyệt -> Phê duyệt thứ hai -> Đã phê duyệt / Đã từ chối / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Để xác nhận | Cần phê duyệt | Confirm | - | Theo điều kiện trên màn hình |
| Cần phê duyệt | Phê duyệt thứ hai | Approve | - | Không Có thể phê duyệt hoặc Trạng thái khác Cần phê duyệt |
| Phê duyệt thứ hai | Đã phê duyệt | Validate | Officer: Manage attendances | Trạng thái khác Phê duyệt thứ hai |
| Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt | Đã từ chối | Refuse | - | Không Có thể phê duyệt hoặc Trạng thái không thuộc (Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt) |
| Đã hủy | Đã hủy | Cancel | - | Không Có thể hủy hoặc Trạng thái là Đã hủy |
| Cần phê duyệt, Đã từ chối | Để xác nhận | Mark as Draft | - | Không Có thể đặt lại hoặc Trạng thái không thuộc [Cần phê duyệt, Đã từ chối] |
| - | - | Phê duyệt | Manual Attendance Responsible | Luôn |
| - | - | Validate | Officer: Manage attendances | Luôn |
| - | - | Refuse | Officer: Manage attendances | Luôn |

> **Lưu ý:** Các nút Phê duyệt, Validate, Refuse chưa xác định [?] trạng thái đích và hành vi cụ thể.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Attendance Request, Manual Attendance, Attendance Request For Business Trip, Attendance Request For Planning hoặc Attendance Request For Business Trip (Planning).
2. Chọn tạo mới yêu cầu bổ sung chấm công.
3. Nhập các thông tin bắt buộc:
    - Mô tả
    - Loại yêu cầu bổ sung chấm công
    - Chế độ
4. Nhấn lưu để tạo chứng từ.
Kết quả: Hệ thống tạo mới yêu cầu bổ sung chấm công với các thông tin đã nhập.

### Phê duyệt
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Approve nếu trạng thái hiện tại không phải là Cần phê duyệt hoặc Phê duyệt thứ hai.
3. Nhấn nút Confirm theo điều kiện hiển thị trên màn hình.
4. Nhấn nút Phê duyệt (quyền Manual Attendance Responsible).
Kết quả: Hệ thống cập nhật trạng thái phê duyệt cho yêu cầu.

### Xác nhận
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Validate nếu trạng thái hiện tại khác Phê duyệt thứ hai.
3. Nhấn nút Xác nhận (quyền Officer: Manage attendances).
Kết quả: Hệ thống xác nhận yêu cầu.

### Từ chối
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Refuse nếu trạng thái hiện tại không phải là Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt.
3. Nhấn nút Từ chối (quyền Officer: Manage attendances).
Kết quả: Hệ thống chuyển trạng thái yêu cầu sang từ chối.

### Đặt lại
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Mark as Draft nếu trạng thái hiện tại không phải là Cần phê duyệt hoặc Đã từ chối.
Kết quả: Hệ thống đưa yêu cầu về trạng thái bản thảo.

### Hủy
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Cancel nếu trạng thái hiện tại không phải là Đã hủy.
Kết quả: Hệ thống hủy yêu cầu bổ sung chấm công.

## Kịch bản minh họa

Kịch bản này mô tả quy trình phê duyệt một yêu cầu bổ sung chấm công cho một nhân viên đơn lẻ khi yêu cầu đang ở trạng thái Cần phê duyệt.

1. Người dùng chọn yêu cầu bổ sung chấm công có trạng thái Cần phê duyệt và nhấn nút Validate.
2. Hệ thống kiểm tra trạng thái và loại xác nhận. Vì yêu cầu đang ở trạng thái Cần phê duyệt và loại xác nhận không phải là không cần xác nhận, hệ thống cho phép thực hiện.
3. Hệ thống cập nhật trạng thái yêu cầu thành Đã phê duyệt.
4. Hệ thống kiểm tra quy tắc xác nhận:
   - Nếu loại xác nhận là Cả hai, hệ thống gộp yêu cầu vào nhóm cần phê duyệt lần hai.
   - Nếu không, hệ thống gộp yêu cầu vào nhóm cần phê duyệt lần một.
5. Hệ thống xác định danh sách nhân viên liên quan dựa trên loại yêu cầu.
6. Hệ thống kiểm tra sự trùng lặp thời gian với các yêu cầu khác có trạng thái không phải Đã hủy hoặc Đã từ chối.
7. Hệ thống sinh chứng từ ở trạng thái Đã phê duyệt.
8. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 01/01/2024
- Loại yêu cầu: Nhân viên
- Loại xác nhận: Không phải Cả hai
- Trạng thái sau khi thực hiện: Đã phê duyệt

### Kịch bản từ chối yêu cầu bổ sung chấm công

Kịch bản này mô tả quy trình từ chối một yêu cầu bổ sung chấm công đang ở trạng thái Phê duyệt thứ hai.

1. Người dùng chọn yêu cầu bổ sung chấm công có trạng thái Phê duyệt thứ hai và nhấn nút Refuse.
2. Hệ thống kiểm tra trạng thái và cho phép thực hiện vì trạng thái thuộc danh sách cho phép từ chối.
3. Hệ thống gửi thông báo cho quản lý phụ trách vì yêu cầu đang ở trạng thái Phê duyệt thứ hai và loại phê duyệt là Cả hai.
4. Hệ thống cập nhật trạng thái cho yêu cầu:
   - Yêu cầu chuyển sang trạng thái Đã từ chối.
   - Hệ thống cập nhật người phê duyệt thứ nhất.
5. Hệ thống thực hiện từ chối các yêu cầu liên kết (nếu có).
6. Hệ thống gửi thông báo đến người dùng liên quan với nội dung "Your manual attendance on [ngày] has been refused".
7. Hệ thống cập nhật hoạt động (Activity) và ghi Chatter.

Số liệu minh họa:
- Ngày bắt đầu: 02/01/2024
- Ngày kết thúc: 02/01/2024
- Trạng thái trước khi thực hiện: Phê duyệt thứ hai
- Loại phê duyệt: Cả hai
- Trạng thái sau khi thực hiện: Đã từ chối

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (54 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô tả | Description | Nhập tên yêu cầu bổ sung chấm công. | Tùy chỉnh Xboss |
| Địa điểm | Location | Chọn địa điểm làm việc. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái phê duyệt của yêu cầu. | Tùy chỉnh Xboss |
| Người dùng | User | Xác định người gửi yêu cầu. | Tùy chỉnh Xboss |
| Quản lý | Manager Id | Chọn quản lý phê duyệt yêu cầu. | Tùy chỉnh Xboss |
| Loại yêu cầu bổ sung chấm công | Manual Type | Chọn loại yêu cầu bổ sung chấm công. | Tùy chỉnh Xboss |
| Màu sắc | Color | - | Tùy chỉnh Xboss |
| Loại xác nhận | Validation Type | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên thực hiện yêu cầu. | Tùy chỉnh Xboss |
| Công ty của nhân viên | Employee Company | Xác định công ty của nhân viên. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý yêu cầu. | Tùy chỉnh Xboss |
| Nhân viên hoạt động | Employee Active | - | Tùy chỉnh Xboss |
| Không khớp múi giờ | Tz Mismatch | - | Tùy chỉnh Xboss |
| Múi giờ | Tz | Chọn múi giờ làm việc. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban của nhân viên. | Tùy chỉnh Xboss |
| Lý do | Reasons | Nhập lý do yêu cầu bổ sung. | Tùy chỉnh Xboss |
| Lịch làm việc | Resource Calendar Id | Chọn lịch làm việc áp dụng. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Chọn ngày bắt đầu yêu cầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Chọn ngày kết thúc yêu cầu. | Tùy chỉnh Xboss |
| Thời lượng (ngày) | Duration (Days) | Tính toán số ngày yêu cầu. | Tùy chỉnh Xboss |
| Thời lượng (giờ) | Duration (Hours) | Tính toán số giờ yêu cầu. | Tùy chỉnh Xboss |
| Thời lượng theo ngày | Duration in days | Hiển thị số ngày theo lịch làm việc. | Tùy chỉnh Xboss |
| Thời lượng theo giờ | Duration in hours | Hiển thị số giờ theo lịch làm việc. | Tùy chỉnh Xboss |
| Số giờ | Number Of Hours Text | Hiển thị số giờ làm việc. | Tùy chỉnh Xboss |
| Yêu cầu (ngày/giờ) | Requested (Days/Hours) | Hiển thị thời lượng yêu cầu. | Tùy chỉnh Xboss |
| Yêu cầu cha | Parent | Liên kết với yêu cầu cha. | Tùy chỉnh Xboss |
| Các yêu cầu được liên kết | Linked Requests | Xem các yêu cầu liên kết. | Tùy chỉnh Xboss |
| Chế độ | Mode | Chọn chế độ yêu cầu. | Tùy chỉnh Xboss |
| Các nhân viên | Employees | Chọn danh sách nhân viên. | Tùy chỉnh Xboss |
| Nhiều nhân viên | Multi Employee | Xác định yêu cầu cho nhiều nhân viên. | Tùy chỉnh Xboss |
| Chế độ công ty | Company Mode | Chọn chế độ công ty. | Tùy chỉnh Xboss |
| Nhân viên loại trừ | Exclude Employees | Chọn nhân viên loại trừ. | Tùy chỉnh Xboss |
| Phê duyệt đầu tiên | First Approval | Lưu người phê duyệt đầu tiên. | Tùy chỉnh Xboss |
| Phê duyệt thứ hai | Second Approval | Lưu người phê duyệt thứ hai. | Tùy chỉnh Xboss |
| Có thể đặt lại | Can reset | - | Tùy chỉnh Xboss |
| Có thể phê duyệt | Can Approve | - | Tùy chỉnh Xboss |
| Có thể hủy | Can Cancel | - | Tùy chỉnh Xboss |
| Tất cả nhân viên | All Employee Ids | Chọn tất cả nhân viên. | Tùy chỉnh Xboss |
| Cho phép chấm công theo | Manual Type Request Unit | Chọn đơn vị chấm công. | Tùy chỉnh Xboss |
| Có địa điểm | Manual Type Has Location | Xác định yêu cầu có địa điểm. | Tùy chỉnh Xboss |
| Ngày bắt đầu yêu cầu | Request Start Date | Chọn ngày bắt đầu của yêu cầu. | Tùy chỉnh Xboss |
| Ngày kết thúc yêu cầu | Request End Date | Chọn ngày kết thúc của yêu cầu. | Tùy chỉnh Xboss |
| Giờ từ | Hour from | Chọn khung giờ bắt đầu. | Tùy chỉnh Xboss |
| Giờ đến | Hour to | Chọn khung giờ kết thúc. | Tùy chỉnh Xboss |
| Ngày bắt đầu khoảng thời gian | Date Period Start | Chọn khoảng thời gian bắt đầu. | Tùy chỉnh Xboss |
| Nửa ngày | Half Day | - | Tùy chỉnh Xboss |
| Giờ tùy chỉnh | Custom Hours | - | Tùy chỉnh Xboss |
| Tùy chỉnh | Custom | - | Tùy chỉnh Xboss |
| Nửa ca | Shift Half | - | Tùy chỉnh Xboss |
| Loại nửa ca | Shift Half Type | - | Tùy chỉnh Xboss |
| Mẫu ca làm việc | Planning Template | - | Tùy chỉnh Xboss |
| Vai trò | Employee Role Ids | - | Tùy chỉnh Xboss |
| Ca trực | Planning Slot | - | Tùy chỉnh Xboss |
| Thông báo lịch phân ca thiếu | Missing Slot Warning Msg | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô tả | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Để xác nhận |
| Địa điểm | Người dùng nhập | - | Khi Có địa điểm là required | Khóa khi Trạng thái khác Để xác nhận |
| Trạng thái | Người dùng nhập | mặc định Để xác nhận; gán thêm khi lưu mới | - | Luôn sửa được |
| Người dùng | Tự lấy | lấy từ Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quản lý | Tự tính | tự tính từ Nhân viên, Các nhân viên (có lưu) | - | Luôn sửa được |
| Loại yêu cầu bổ sung chấm công | Người dùng nhập | tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Cần phê duyệt, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] hoặc Trạng thái thuộc [Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] |
| Màu sắc | Tự lấy | lấy từ Loại yêu cầu bổ sung chấm công | - | Luôn sửa được |
| Loại xác nhận | Tự lấy | lấy từ Loại yêu cầu bổ sung chấm công | - | Luôn sửa được |
| Nhân viên | Tự tính | tự tính từ Các nhân viên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái thuộc [Đã hủy, Cần phê duyệt, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] |
| Công ty của nhân viên | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Công ty | Tự tính | tự tính từ Công ty của nhân viên, Chế độ công ty (có lưu) | - | Luôn sửa được |
| Nhân viên hoạt động | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Không khớp múi giờ | Tự tính | tự tính từ Múi giờ, Uid | - | Luôn sửa được |
| Múi giờ | Tự tính | tự tính | - | Luôn sửa được |
| Phòng ban | Tự tính | gán thêm khi lưu mới; tự tính từ Nhân viên, Chế độ (có lưu) | Khi Chế độ là Theo phòng ban | Khóa khi Trạng thái khác Để xác nhận hoặc Trạng thái thuộc [Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] |
| Lý do | Người dùng nhập | - | - | Luôn sửa được |
| Lịch làm việc | Tự tính | tự tính từ Chế độ, Nhân viên, Phòng ban, Chế độ công ty (có lưu) | - | Luôn sửa được |
| Ngày bắt đầu | Tự tính | tự tính từ Ngày bắt đầu khoảng thời gian, Giờ từ, Giờ đến, Ngày bắt đầu yêu cầu (có lưu) | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] hoặc Trạng thái thuộc [Cần phê duyệt, Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu khoảng thời gian, Giờ từ, Giờ đến, Ngày bắt đầu yêu cầu (có lưu) | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] hoặc Trạng thái thuộc [Cần phê duyệt, Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai] |
| Thời lượng (ngày) | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Lịch làm việc, Ca trực (có lưu) | - | Luôn sửa được |
| Thời lượng (giờ) | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Lịch làm việc, Ca trực (có lưu) | - | Luôn sửa được |
| Thời lượng theo ngày | Tự tính | tự tính từ Thời lượng (ngày) | - | Luôn sửa được |
| Thời lượng theo giờ | Tự tính | tự tính từ Thời lượng (giờ) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số giờ | Tự tính | tự tính từ Thời lượng theo giờ, Nửa ngày, Giờ tùy chỉnh | - | Luôn sửa được |
| Yêu cầu (ngày/giờ) | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Yêu cầu cha | Người dùng nhập | - | - | Luôn sửa được |
| Các yêu cầu được liên kết | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ | Người dùng nhập | mặc định Theo nhân viên | Luôn bắt buộc | Khóa khi Trạng thái khác Để xác nhận hoặc Trạng thái không thuộc [Cần phê duyệt, Để xác nhận] |
| Các nhân viên | Tự tính | tự tính từ Chế độ (có lưu) | Khi Chế độ là Theo nhân viên và Trạng thái thuộc (Để xác nhận, Đã hủy, Đã từ chối) | Không sửa tay (tự tính hoặc tự lấy) |
| Nhiều nhân viên | Tự tính | tự tính từ Các nhân viên (có lưu) | - | Luôn sửa được |
| Chế độ công ty | Tự tính | tự tính từ Chế độ (có lưu) | Khi Chế độ là Theo công ty | Khóa khi Trạng thái khác Để xác nhận |
| Nhân viên loại trừ | Tự tính | tự tính từ Chế độ, Phòng ban, Chế độ công ty (có lưu) | - | Khóa khi Trạng thái khác Để xác nhận |
| Phê duyệt đầu tiên | Hệ thống điền | - | - | Không sửa tay |
| Phê duyệt thứ hai | Hệ thống điền | - | - | Không sửa tay |
| Có thể đặt lại | Tự tính | tự tính từ Trạng thái, Nhân viên, Phòng ban | - | Luôn sửa được |
| Có thể phê duyệt | Tự tính | tự tính từ Trạng thái, Nhân viên, Phòng ban | - | Luôn sửa được |
| Có thể hủy | Tự tính | tự tính từ Uid, Trạng thái, Nhân viên | - | Luôn sửa được |
| Tất cả nhân viên | Tự tính | tự tính từ Nhân viên, Các nhân viên | - | Luôn sửa được |
| Cho phép chấm công theo | Tự lấy | lấy từ Loại yêu cầu bổ sung chấm công | - | Không sửa tay (tự tính hoặc tự lấy) |
| Có địa điểm | Tự lấy | lấy từ Loại yêu cầu bổ sung chấm công | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày bắt đầu yêu cầu | Người dùng nhập | tự điền lúc tạo mới | Khi không Ngày bắt đầu hoặc không Ngày kết thúc | Khóa khi Trạng thái khác Để xác nhận |
| Ngày kết thúc yêu cầu | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Giờ từ | Người dùng nhập | - | Khi Giờ tùy chỉnh hoặc Cho phép chấm công theo là overtime | Khóa khi Trạng thái là Đã phê duyệt hoặc Trạng thái khác Để xác nhận |
| Giờ đến | Người dùng nhập | - | Khi Giờ tùy chỉnh hoặc Cho phép chấm công theo là overtime | Khóa khi Trạng thái là Đã phê duyệt hoặc Trạng thái khác Để xác nhận |
| Ngày bắt đầu khoảng thời gian | Người dùng nhập | mặc định Buổi sáng | Khi Nửa ngày | Khóa khi Trạng thái khác Để xác nhận |
| Nửa ngày | Tự tính | tự tính từ Loại yêu cầu bổ sung chấm công, Giờ tùy chỉnh (có lưu) | - | Khóa khi Trạng thái khác Để xác nhận |
| Giờ tùy chỉnh | Tự tính | tự tính từ Loại yêu cầu bổ sung chấm công, Nửa ngày, Loại yêu cầu bổ sung chấm công, Nửa ngày (có lưu) | - | Khóa khi Trạng thái khác Để xác nhận |
| Tùy chỉnh | Tự tính | tự tính từ Loại yêu cầu bổ sung chấm công, Loại yêu cầu bổ sung chấm công, Loại yêu cầu bổ sung chấm công (có lưu) | - | Luôn sửa được |
| Nửa ca | Người dùng nhập | mặc định False | - | Khóa khi Trạng thái khác Để xác nhận |
| Loại nửa ca | Người dùng nhập | mặc định Đầu ca | Khi Nửa ca | Khóa khi Trạng thái khác Để xác nhận |
| Mẫu ca làm việc | Tự tính | tự tính từ Ngày bắt đầu yêu cầu, Nhân viên, Chế độ, Loại yêu cầu bổ sung chấm công (có lưu) | - | Khóa khi Trạng thái khác Để xác nhận |
| Vai trò | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Ca trực | Tự tính | tự tính từ Mẫu ca làm việc, Ngày bắt đầu yêu cầu, Nhân viên, Chế độ (có lưu) | Khi Cho phép chấm công theo là planning và Nhân viên | Khóa khi luôn khóa trên một số màn hình |
| Thông báo lịch phân ca thiếu | Tự tính | tự tính từ Ngày bắt đầu yêu cầu, Ngày kết thúc yêu cầu, Mẫu ca làm việc, Nhân viên | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Để xác nhận | Chưa được xác nhận |
| Cần phê duyệt | Đang chờ duyệt |
| Đã từ chối | Đã bị từ chối |
| Phê duyệt thứ hai | Đang chờ duyệt lần 2 |
| Đã phê duyệt | Đã được duyệt |
| Đã hủy | Đã bị hủy |

Giá trị của Chế độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo nhân viên | Tính theo cá nhân |
| Theo công ty | Tính theo tổ chức |
| Theo phòng ban | Tính theo đơn vị |

Giá trị của Giờ từ:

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

Giá trị của Giờ đến:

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

Giá trị của Ngày bắt đầu khoảng thời gian:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Buổi sáng | Bắt đầu vào buổi sáng |
| Chiều | Bắt đầu vào buổi chiều |

Giá trị của Loại nửa ca:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đầu ca | Bắt đầu vào đầu ca |
| Cuối ca | Bắt đầu vào cuối ca |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Để xác nhận; gán thêm khi lưu mới
- Chế độ: mặc định Theo nhân viên
- Ngày bắt đầu khoảng thời gian: mặc định Buổi sáng
- Nửa ca: mặc định False
- Loại nửa ca: mặc định Đầu ca
- Loại yêu cầu bổ sung chấm công: tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ
- Ngày bắt đầu yêu cầu: tự điền lúc tạo mới
- Ngày kết thúc yêu cầu: tự điền lúc tạo mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trạng thái (gán thêm khi lưu mới), Phòng ban (gán thêm khi lưu mới), Phòng ban, Quản lý, Nhân viên, Công ty của nhân viên, Công ty, Lịch làm việc, Ngày bắt đầu, Ngày kết thúc, Thời lượng (ngày), Thời lượng (giờ), Yêu cầu (ngày/giờ), Các nhân viên, Nhiều nhân viên, Chế độ công ty, Nhân viên loại trừ, Nửa ngày, Giờ tùy chỉnh, Tùy chỉnh, Mẫu ca làm việc, Ca trực

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi không Có thể phê duyệt hoặc Trạng thái khác Cần phê duyệt | - | Tùy chỉnh Xboss | có |
| Validate | ẩn khi Trạng thái khác Phê duyệt thứ hai | Officer: Manage attendances | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi không Có thể phê duyệt hoặc Trạng thái không thuộc (Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi không Có thể hủy hoặc Trạng thái là Đã hủy | - | Tùy chỉnh Xboss | có |
| Mark as Draft | ẩn khi không Có thể đặt lại hoặc Trạng thái không thuộc [Cần phê duyệt, Đã từ chối] | - | Tùy chỉnh Xboss | có |
| action_approve | luôn hiện | Manual Attendance Responsible | Tùy chỉnh Xboss | có |
| action_validate | luôn hiện | Officer: Manage attendances | Tùy chỉnh Xboss | có |
| action_refuse | luôn hiện | Officer: Manage attendances | Tùy chỉnh Xboss | có |

#### Validate
- Kích hoạt: nút Validate trên Yêu cầu bổ sung chấm công
- Ai được chạy: Officer: Manage attendances. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái phải khác Phê duyệt thứ hai. Nếu không thỏa mãn, hệ thống báo "Manual Attendance must be confirmed in order to approve it."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu bổ sung chấm công. Nếu trạng thái không nằm trong danh sách Cần phê duyệt hoặc Phê duyệt thứ hai và loại xác nhận không phải là không cần xác nhận, hệ thống báo "Manual Attendance must be confirmed in order to approve it."
  2. Hệ thống cập nhật trạng thái của yêu cầu bổ sung chấm công thành Đã phê duyệt.
  3. Hệ thống kiểm tra quy tắc xác nhận:
     - Nếu loại xác nhận là Cả hai, hệ thống gộp yêu cầu này vào nhóm cần phê duyệt lần hai.
     - Nếu không, hệ thống gộp yêu cầu này vào nhóm cần phê duyệt lần một.
  4. Hệ thống xác định danh sách nhân viên liên quan dựa trên loại yêu cầu.
  5. Hệ thống tìm kiếm các yêu cầu bổ sung chấm công khác có sự trùng lặp về thời gian (ngày bắt đầu trước ngày kết thúc của yêu cầu hiện tại và ngày kết thúc sau ngày bắt đầu của yêu cầu hiện tại) với trạng thái không phải Đã hủy hoặc Đã từ chối và thuộc loại yêu cầu nhân viên cho cùng các nhân viên trong danh sách.
  6. Nếu phát hiện trùng lặp và đơn vị yêu cầu không phải là Ngày hoặc có bất kỳ yêu cầu nào đơn vị là Giờ, hệ thống báo "You can not have 2 manual attendance that overlaps on the same day."
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Đã phê duyệt; sinh chứng từ ở trạng thái Đã phê duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Refuse
- Kích hoạt: nút Refuse trên Yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải thuộc (Cần phê duyệt, Phê duyệt thứ hai, Đã phê duyệt). Thiếu thì hệ thống báo "Manual Attendance must be confirmed or validated in order to refuse it."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu.
  2. Hệ thống gửi thông báo cho quản lý phụ trách dựa trên loại phê duyệt (nếu yêu cầu đang ở trạng thái Phê duyệt thứ hai và loại phê duyệt là Cả hai, hoặc đang ở trạng thái Đã phê duyệt và loại phê duyệt là Quản lý).
  3. Hệ thống cập nhật trạng thái cho các yêu cầu:
     - Các yêu cầu ở trạng thái Phê duyệt thứ hai được chuyển sang Đã từ chối và cập nhật người phê duyệt thứ nhất.
     - Các yêu cầu khác được chuyển sang Đã từ chối và cập nhật người phê duyệt thứ hai.
  4. Hệ thống thực hiện từ chối các yêu cầu liên kết (nếu có).
  5. Hệ thống gửi thông báo nội dung "Your manual attendance on [ngày] has been refused" đến người dùng liên quan.
  6. Hệ thống cập nhật hoạt động (Activity).
- Dữ liệu tự lấy: người phê duyệt hiện tại lấy từ người dùng đang thực hiện thao tác
- Kết quả: trạng thái chuyển thành Đã từ chối; sinh thông báo cho quản lý; cập nhật hoạt động
- Tác động phụ: gửi thông báo cho quản lý; ghi chatter; cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Mark as Draft
- Kích hoạt: nút Mark as Draft trên Yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái của yêu cầu phải thuộc [Cần phê duyệt, Đã từ chối]. Thiếu thì hệ thống báo "Manual Attendance state must be \"Refused\" or \"To Approve\" in order to be reset to draft."
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của yêu cầu thành Đợt xác nhận.
  2. Hệ thống xóa bỏ thông tin người phê duyệt thứ nhất và người phê duyệt thứ hai.
  3. Hệ thống tìm các yêu cầu liên kết, thực hiện đặt lại trạng thái nháp cho các yêu cầu này và xóa bỏ chúng.
  4. Hệ thống cập nhật hoạt động (activity) dựa trên trạng thái hiện tại của yêu cầu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đợt xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động (activity)
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Cần phê duyệt. Thiếu thì hệ thống báo "Manual Attendance must be confirmed ("To Approve") in order to approve it."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu. Nếu không phải là Cần phê duyệt thì báo lỗi.
  2. Hệ thống xác định loại phê duyệt của loại chấm công:
     - Nếu loại phê duyệt là Cả hai: Hệ thống cập nhật trạng thái thành Phê duyệt thứ hai và ghi nhận ID người phê duyệt đầu tiên.
     - Nếu loại phê duyệt khác: Hệ thống thực hiện quy trình phê duyệt thông thường.
  3. Hệ thống cập nhật hoạt động (Activity) dựa trên trạng thái hiện tại:
     - Nếu trạng thái là Cần phê duyệt: Hệ thống tạo hoạt động phê duyệt mới với nội dung thông báo về yêu cầu chấm công mới.
     - Nếu trạng thái là Phê duyệt thứ hai: Hệ thống tạo hoạt động phê duyệt thứ hai.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái thay đổi tùy theo loại phê duyệt; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Để xác nhận
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có trạng thái Để xác nhận.
  2. Hệ thống cập nhật trạng thái của các bản ghi này thành Cần phê duyệt.
  3. Hệ thống lọc các bản ghi có loại xác nhận là không cần xác nhận.
  4. Hệ thống thực hiện phê duyệt tự động cho các bản ghi này với quyền hệ thống.
  5. Hệ thống cập nhật hoạt động cho các bản ghi.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Cần phê duyệt; sinh chứng từ ở trạng thái Cần phê duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không phải là Có thể hủy hoặc Đã hủy.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới hiển thị danh sách các yêu cầu bổ sung chấm công liên quan đến yêu cầu hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: nhóm quyền quản trị nhân sự. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: 
  - Nhân viên không được có yêu cầu bổ sung chấm công trùng lặp về thời gian.
  - Ngày bắt đầu yêu cầu không được nằm trong tương lai.
- Các bước xử lý:
  1. Hệ thống tự động xác định bộ phận của nhân viên nếu trường Bộ phận trống.
  2. Hệ thống xác định trạng thái ban đầu dựa trên loại xác nhận của Loại yêu cầu bổ sung chấm công:
     - Nếu loại xác nhận là Không xác nhận, trạng thái được đặt là Cần phê duyệt.
  3. Hệ thống kiểm tra quy tắc xác nhận kép:
     - Nếu trạng thái là Phê duyệt thứ hai và người dùng không phải là quản lý chấm công của nhân viên, hệ thống sẽ chặn nếu người dùng không có quyền nhân viên chấm công.
     - Nếu trạng thái là Đã phê duyệt và người dùng không có quyền nhân viên chấm công, hệ thống sẽ chặn.
  4. Hệ thống tạo mới bản ghi và thực hiện kiểm tra nhật ký công việc đã xác thực.
  5. Hệ thống tự động thêm người theo dõi là nhân viên và gửi thông báo cho quản lý chấm công nếu loại xác nhận là Quản lý.
- Dữ liệu tự lấy: Bộ phận lấy từ Nhân viên
- Kết quả: sinh Yêu cầu bổ sung chấm công ở trạng thái Cần phê duyệt hoặc Để xác nhận (tùy loại xác nhận); bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; gửi thông báo cho quản lý chấm công
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: nhóm quyền quản trị nhân sự (hr_attendance.group_hr_attendance_officer) hoặc quản trị viên (hr_attendance.group_hr_attendance_manager). Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: 
    - Nếu người dùng không phải là quản trị viên và cố gắng chỉnh sửa một yêu cầu đã ở trạng thái Đã từ chối, hệ thống báo "Only a manager can modify a cancelled manual attendance request."
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Để xác nhận khi trạng thái hiện tại là Đã từ chối, hệ thống báo "Only an Attendance Manager can reset a refused request."
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Để xác nhận khi trạng thái hiện tại là của người khác, hệ thống báo "Only an Attendance Manager can reset other people requests."
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Để xác nhận khi trạng thái hiện tại là Phê duyệt thứ hai, hệ thống báo "You must be %s's Manager to approve this request" [?]
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Phê duyệt thứ hai hoặc Đã phê duyệt, hệ thống báo "You must either be a Attendance Officer or Attendance Manager to approve this request" [?]
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Phê duyệt thứ hai hoặc Đã phê duyệt khi trạng thái hiện tại là Phê duyệt thứ hai, hệ thống báo "You must be either %s's manager or Attendance Manager to approve this request" [?]
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Phê duyệt thứ hai cho một nhân viên mà người dùng không phải là quản trị viên của nhân viên đó, hệ thống báo "You cannot first approve a manual attendance request for %s, because you are not his attendance manager"
    - Nếu người dùng không phải là quản trị viên và cố gắng chuyển trạng thái về Đã phê duyệt, hệ thống báo "You don't have the rights to apply second approval on a manual attendance request"
- Các bước xử lý:
  1. Kiểm tra nhật ký công việc đã xác nhận (nếu không có trong ngữ cảnh bỏ qua kiểm tra).
  2. Kiểm tra quyền cập nhật trạng thái dựa trên vai trò và trạng thái hiện tại của yêu cầu.
  3. Nếu trạng thái thay đổi thành Đã phê duyệt, hệ thống thực hiện loại bỏ các bản ghi chấm công liên quan đến yêu cầu đã được phê duyệt trước đó.
  4. Kiểm tra quy tắc phê duyệt kép nếu yêu cầu có cấu hình loại phê duyệt là cả hai.
  5. Cập nhật các giá trị mới vào hệ thống.
  6. Kiểm tra tính hợp lệ của dữ liệu sau khi cập nhật.
  7. Nếu có thay đổi về nhân viên, hệ thống tự động thêm nhân viên đó vào danh sách người theo dõi.
- Dữ liệu tự lấy: 
    - Ngày bắt đầu yêu cầu lấy từ Ngày bắt đầu
    - Ngày kết thúc yêu cầu lấy từ Ngày kết thúc
- Kết quả: cập nhật các trường thay đổi; trạng thái thay đổi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Mở từ nút Cancel.

Cần chọn bản ghi Yêu cầu chấm công trước khi mở.

Các trường nhập và mặc định:
- Yêu cầu chấm công: Luôn bắt buộc, mặc định là -.
- Lý do: Luôn bắt buộc, mặc định là -.

Kết quả: Hệ thống thực hiện hủy yêu cầu chấm công thủ công và hiển thị thông báo thành công.

Nút Delete Attendance hiển thị luôn để thực hiện hành động.

Hủy được không: Chưa xác định [?].

Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "The request date should be in the past." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "The date range should not span across different months or years." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "An employee already requested manual attendance which overlaps with this period:%s" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "You've already requested manual attendance which overlaps with this period: %s " | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "This modification is not allowed in the current state." | [?] |
| Lưu | "You cannot delete a manual attendance assigned to several employees" | [?] |
| Bấm nút Approve | "Manual Attendance must be confirmed ("To Approve") in order to approve it." | [?] |
| Bấm nút Validate | "Manual Attendance must be confirmed in order to approve it." | [?] |
| Bấm nút Validate | "You can not have 2 manual attendance that overlaps on the same day." | [?] |
| Bấm nút Refuse | "Manual Attendance must be confirmed or validated in order to refuse it." | [?] |
| Bấm nút Mark as Draft | "Manual Attendance state must be "Refused" or "To Approve" in order to be reset to draft." | [?] |
| Bấm nút action_approve | "Manual Attendance must be confirmed ("To Approve") in order to approve it." | [?] |
| Bấm nút action_validate | "Manual Attendance must be confirmed in order to approve it." | [?] |
| Bấm nút action_validate | "You can not have 2 manual attendance that overlaps on the same day." | [?] |
| Bấm nút action_refuse | "Manual Attendance must be confirmed or validated in order to refuse it." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô tả | Khác Để xác nhận | Khóa |
| Địa điểm | Khác Để xác nhận | Khóa |
| Người dùng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Loại yêu cầu bổ sung chấm công | Đã hủy, Cần phê duyệt, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai | Khóa |
| Nhân viên | Luôn khóa trên một số màn hình hoặc Đã hủy, Cần phê duyệt, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai | Khóa |
| Phòng ban | Khác Để xác nhận hoặc Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai | Khóa |
| Ngày bắt đầu | Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai hoặc Cần phê duyệt, Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai | Khóa |
| Ngày kết thúc | Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai hoặc Cần phê duyệt, Đã hủy, Đã từ chối, Đã phê duyệt, Phê duyệt thứ hai | Khóa |
| Thời lượng theo giờ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chế độ | Khác Để xác nhận hoặc không thuộc Cần phê duyệt, Để xác nhận | Khóa |
| Các nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chế độ công ty | Khác Để xác nhận | Khóa |
| Nhân viên loại trừ | Khác Để xác nhận | Khóa |
| Phê duyệt đầu tiên | - | Không sửa tay |
| Phê duyệt thứ hai | - | Không sửa tay |
| Cho phép chấm công theo | - | Không sửa tay (tự tính hoặc tự lấy) |
| Có địa điểm | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày bắt đầu yêu cầu | Khác Để xác nhận | Khóa |
| Giờ từ | Đã phê duyệt hoặc Khác Để xác nhận | Khóa |
| Giờ đến | Đã phê duyệt hoặc Khác Để xác nhận | Khóa |
| Ngày bắt đầu khoảng thời gian | Khác Để xác nhận | Khóa |
| Nửa ngày | Khác Để xác nhận | Khóa |
| Giờ tùy chỉnh | Khác Để xác nhận | Khóa |
| Nửa ca | Khác Để xác nhận | Khóa |
| Loại nửa ca | Khác Để xác nhận | Khóa |
| Mẫu ca làm việc | Khác Để xác nhận | Khóa |
| Ca trực | Luôn khóa trên một số màn hình | Khóa |

Chi tiết thêm/xóa:
- Hệ thống kiểm tra ngày yêu cầu phải thuộc về quá khứ.
- Khoảng thời gian yêu cầu không được kéo dài qua các tháng hoặc các năm khác nhau.
- Hệ thống ngăn chặn việc yêu cầu chấm công thủ công trùng lặp với các khoảng thời gian đã có yêu cầu.
- Hệ thống kiểm tra trạng thái hiện tại để ngăn chặn các thay đổi không hợp lệ.

Xóa chứng từ:
- Người dùng không thể xóa chứng từ nếu chứng từ đang ở trạng thái Đã hủy hoặc Đã phê duyệt.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện xác nhận Yêu cầu bổ sung chấm công, hệ thống thực hiện các hành động sau:

Yêu cầu bổ sung chấm công
Khi nhấn nút xác nhận, hệ thống kiểm tra trạng thái của các yêu cầu. Nếu có yêu cầu nào chưa ở trạng thái xác nhận hoặc xác nhận 1 và loại xác nhận không phải là không xác nhận, hệ thống sẽ báo lỗi yêu cầu phải xác nhận trước khi phê duyệt.

Sau khi kiểm tra thành công, hệ thống cập nhật trạng thái của yêu cầu sang phê duyệt.

Hệ thống thực hiện phân loại yêu cầu dựa trên loại xác nhận:
* Nếu loại xác nhận là cả hai, hệ thống đưa yêu cầu vào nhóm phê duyệt thứ hai.
* Nếu loại xác nhận khác, hệ thống đưa yêu cầu vào nhóm phê duyệt thứ nhất.

Đối với các yêu cầu có loại yêu cầu không phải là nhân viên hoặc loại yêu cầu là nhân viên nhưng có nhiều hơn một nhân viên, hệ thống sẽ lấy danh sách nhân viên từ loại yêu cầu.

Việc cần làm
Hệ thống cập nhật việc cần làm khi có sự thay đổi hoạt động.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| Officer: Manage attendances | có | có | có | có |
| User: Read his own attendances | có | có | có | có |

Hệ thống phân quyền dựa trên các nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của nhóm và các quy tắc lọc. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Hệ thống có trường công ty và quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các nhóm người dùng khác nhau sẽ thấy các nút và menu khác nhau. Một số chức năng hệ thống có thể thực thi vượt phân quyền để đảm bảo tính toàn vẹn của dữ liệu.

Nhóm Quản trị viên được quyền xem toàn bộ bản ghi. Nhóm Nhân viên phê duyệt có quyền xem và chỉnh sửa bản ghi của nhân viên khi chưa ở trạng thái phê duyệt. Nhóm Quản lý trực tiếp có quyền xem và chỉnh sửa bản ghi của nhân viên thuộc quyền quản lý của mình. Người dùng thông thường có quyền xem bản ghi của chính mình, của cấp dưới trực tiếp hoặc các bản ghi mà họ được chỉ định là người theo dõi.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các yêu cầu được liên kết | Danh sách dòng con của chứng từ | Yêu cầu bổ sung chấm công |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_manual_attendance.md](../../_tech/HCM/hr_manual_attendance.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
