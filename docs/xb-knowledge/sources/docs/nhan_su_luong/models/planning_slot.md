---
title: Ca trực
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: planning.slot
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Ca trực

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý ca trực
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp đến Đã công bố
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Publish & Send, Send, Reset to Draft, Ask To Switch, Cancel Switch, I Take It, I Am Unavailable, Auto Plan, Xem vị trí trùng lặp, Xóa
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Lịch trình, Công, Lập kế hoạch tái phát, Gửi ca trực

## Hỏi đáp nhanh

#### Ca trực: Nút Ask To Switch có tác dụng gì?
Cách hỏi khác: -
Hệ thống cập nhật trường **yêu cầu đổi ca** thành **đúng**. Hệ thống kiểm tra quyền đọc **Ca trực**, kiểm tra **Ca trực** có thuộc về nhân viên của người dùng hiện tại không và kiểm tra **Ca trực** có thuộc quá khứ không trước khi xử lý. Xem mục Ask To Switch.

#### Ca trực: Tại sao không thể yêu cầu đổi ca cho một Ca trực đã trôi qua?
Cách hỏi khác: -
Hệ thống không cho phép vì **Ca trực** phải thuộc quyền sở hữu của người dùng hiện tại và không thuộc quá khứ. Nếu không thỏa mãn, hệ thống báo "You cannot switch a shift that is in the past." Xem mục Ask To Switch.

#### Ca trực: Nút Publish & Send thực hiện những gì?
Cách hỏi khác: -
Hệ thống cập nhật **Trạng thái** thành **Đã công bố**, xác định danh sách nhân viên cần gửi thông báo, gửi thông báo cho các nhân viên không có lịch làm việc và gửi email thông báo. Nếu nhân viên không có email công việc, hệ thống tìm kiếm nhân viên trong cùng công ty có email công việc và lọc theo vai trò nếu có cấu hình. Xem mục Publish & Send.

#### Ca trực: Cách xóa một Ca trực khỏi hệ thống?
Cách hỏi khác: -
Nhấn nút **Xóa** để xóa **Ca trực** khỏi hệ thống. Khi thực hiện, hệ thống tìm các bản ghi trong mục **Công việc** có liên kết với **Ca trực** đang xóa để cập nhật **trạng thái không hoạt động**, lấy danh sách các bản ghi **Điểm danh** liên kết với các bản ghi **Công việc** đó và cập nhật các bản ghi **Công việc** dựa trên dữ liệu từ các bản ghi **Điểm lính** tương ứng. Xem mục unlink.

#### Ca trực: Tại sao không thể thêm mới hoặc xóa Ca trực khi nó đang ở trạng thái Đã công bố?
Cách hỏi khác: -
Hệ thống không cho phép thêm mới và không cho phép xóa khi **Trạng thái** là **Đã công bố**. Xem mục Sửa và xóa theo trạng thái.

#### Ca trực: Nhấn nút Reset to Draft khi trạng thái là Nháp thì hệ thống báo gì?
Cách hỏi khác: -
Hệ thống hiển thị thông báo cảnh báo "There are no shifts to reset to draft." vì hệ thống chỉ lọc các **Ca trực** có **Trạng thái** là **Đã công bố** và **Loại** không phải là **material** để xử lý. Xem mục Reset to Draft.

#### Ca trực: Hệ thống tự động gửi thông báo qua Email khi nào?
Cách hỏi khác: Thông báo Ca trực mới gửi cho ai?; Nội dung thông báo đổi ca là gì?
Hệ thống gửi thông báo qua Email khi có sự thay đổi liên quan đến Ca trực. Thông báo Ca trực mới gửi đến Email công việc với nội dung hệ thống gửi thông báo về Ca trực mới. Thông báo Đổi ca trực có tiêu đề "Ca trực của bạn vào [Thời gian bắt đầu] đã được đổi cho [Tên người nhận mới]".
Xem mục Tự động chạy và thông báo.

#### Ca trực: Khi xóa một ca trực, dữ liệu liên quan sẽ bị xử lý thế nào?
Cách hỏi khác: Xóa ca trực có ảnh hưởng đến chấm công không?; Hệ thống làm gì khi xóa ca trực?
Hệ thống chuyển các bản ghi Công liên kết với ca trực đó sang trạng thái không hoạt động và cập nhật các bản ghi Công liên quan đến dữ liệu chấm công của các bản ghi Công bị xóa.
Xem mục Liên kết phân hệ khác.

#### Ca trực: Ai có quyền thực hiện các thao tác trên Ca trực?
Cách hỏi khác: Ai được phép bấm nút Publish & Send?; Quyền quản lý ca trực thuộc về ai?
Nút Publish & Send, Send, I Take It, Ask To Switch, Cancel Switch, Auto Plan và Xóa yêu cầu quyền của Administrator hoặc planning manager tùy theo quy định của hệ thống.
Xem mục Hướng dẫn thao tác.

#### Ca trực: Làm thế nào để đưa một ca trực đã công bố trở lại trạng thái nháp?
Cách hỏi khác: Cách Reset to Draft là gì?; Làm sao để đưa ca trực về bản thảo?
Nhấn nút Reset to Draft khi Trạng thái là Nháp hoặc Loại là material. Hệ thống sẽ lọc các Ca trực có Trạng thái là Đã công bố và Loại không phải là material để đổi Trạng thái thành Nháp và đặt trường Cảnh báo công bố thành False.
Xem mục Hướng dẫn thao tác.

#### Ca trực: Hệ thống tự động tạo dữ liệu cho phân hệ nào khi công bố ca trực?
Cách hỏi khác: Công bố ca trực có liên kết với Lịch trình không?; Khi gửi ca trực hệ thống cập nhật gì?
Khi thực hiện hành động Công bố và gửi, nếu các ca trực chưa được công bố, hệ thống sẽ tạo mới một bản ghi trong Lịch trình với thời gian bắt đầu và kết thúc tương ứng với khoảng thời gian nhỏ nhất và lớn nhất của các ca trực hiện có.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Planning ‣ My Planning, Planning ‣ Schedule ‣ By Resource, Planning ‣ Schedule ‣ By Role hoặc Planning ‣ Schedule ‣ By Sheet để quản lý ca trực.

Các danh mục cần khai báo trước bao gồm:
- Nhân viên
- Địa chỉ làm việc
- Địa điểm làm việc
- Bộ phận
- Người dùng
- Quản lý
- Công ty
- Vai trò
- Mẫu Ca làm việc
- Mẫu trước đó
- Định kì
- Loại công
- Bảng

Hệ thống không có cấu hình tham số cần bật trước khi sử dụng.
Hệ thống không có quy tắc cấp số chứng từ tự động.

## Quy trình

Nháp -> Đã công bố

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã công bố | Publish & Send | Administrator | Theo điều kiện trên màn hình |
| Nháp | Đã công bố | Send | Administrator | Theo điều kiện trên màn hình |
| Nháp | Đã công bố | Send | Administrator | Nếu không có nhân viên hoặc nhân viên không có email công việc [Code] |
| Nháp | Nháp | Reset to Draft | Administrator | Trạng thái là Nháp hoặc Loại là material |
| - | - | I Take It | planning manager | Theo điều kiện trên màn hình |
| - | - | Ask To Switch | planning manager | Không Có phải ca này được giao cho người dùng hiện tại hoặc Có phải ca này ở quá khứ không? hoặc Đã có yêu cầu đổi sang ca làm việc này chưa? hoặc Cho phép nhân viên tự bỏ phân ca |
| - | - | Cancel Switch | planning manager | Theo điều kiện trên màn hình |
| - | - | I Am Unavailable | - | Theo điều kiện trên màn hình |
| - | - | Auto Plan | Administrator | Theo điều kiện trên màn hình |
| - | - | Xem các chỗ bị trùng | - | Các chỗ bị trùng là 0 |
| - | - | Xóa | Administrator | Theo điều kiện trên màn hình |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu My Planning, By Resource, By Role hoặc By Sheet để tạo mới Ca trực.
2. Nhập các thông tin bắt buộc: Công ty, Ngày bắt đầu, Ngày kết thúc và Đơn vị tính lặp lại.
3. Nhấn nút Auto Plan để hệ thống tự động lập kế hoạch.
4. Nhấn nút Xem vị trí trùng lặp để kiểm tra các vị trí trùng lặp khi số lượng chỗ bị trùng bằng 0.
5. Hệ thống lưu bản ghi với trạng thái ban đầu.

### Xác nhận và gửi
1. Nhấn nút Publish & Send để cập nhật Trạng thái và gửi thông báo.
2. Nhấn nút Send để cập nhật Trạng thái và gửi thông báo.
3. Hệ thống cập nhật trạng thái của Ca trực sau khi nhấn nút.

### Đảo và điều chỉnh ca
1. Nhấn nút Ask To Switch để yêu cầu đổi ca. Nút này hiển thị khi thỏa mãn một trong các điều kiện: Không Có phải ca này được giao cho người dùng hiện tại hoặc Có phải ca này ở quá khứ không? hoặc Đã có yêu cầu đổi sang ca làm việc này chưa? hoặc Cho phép nhân viên tự bỏ phân ca.
2. Nhấn nút Cancel Switch để hủy yêu cầu đổi ca.
3. Nhấn nút I Take It để xác nhận nhận ca.
4. Nhấn nút I Am Unavailable để thông báo không thể tham gia ca.

### Hủy và xóa
1. Nhấn nút Reset to Draft khi Trạng thái là Nháp hoặc Loại là material để đưa về bản thảo.
2. Nhấn nút Xóa để xóa Ca trực khỏi hệ thống.

> **Lưu ý:** Các nút **Publish & Send**, **Send**, **I Take It**, **Ask To Switch**, **Cancel Switch**, **Auto Plan** và **Xóa** yêu cầu quyền của Administrator hoặc planning manager tùy theo quy định của hệ thống.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản công bố ca trực

Người dùng thực hiện các bước sau để công bố ca trực:

1. Tạo mới Ca trực với trạng thái Nháp.
2. Nhập các thông tin cần thiết và nhấn nút Publish & Send hoặc Send.
3. Hệ thống kiểm tra điều kiện trên màn hình và chuyển trạng thái sang Đã công bố.
4. Hệ thống tự động tạo bản ghi mới trong Lịch trình với thời gian bắt đầu và kết thúc tương ứng với khoảng thời gian nhỏ nhất và lớn nhất của các ca trực hiện có.

Kết quả:
- Trạng thái Ca trực chuyển thành Đã công bố.
- Bản ghi Lịch trình được tạo mới.
- Không có bút toán Nợ/Có nào được sinh ra trong kịch bản này.

### Kịch bản yêu cầu đổi ca

Người dùng thực hiện các bước sau để yêu cầu đổi ca:

1. Chọn Ca trực thuộc quyền sở hữu của người dùng hiện tại và không thuộc quá khứ.
2. Nhấn nút Ask To Switch.
3. Hệ thống kiểm tra quyền và điều kiện của Ca trực.
4. Hệ thống cập nhật trường Yêu cầu đổi ca thành Đúng.

Kết quả:
- Trường Yêu cầu đổi ca thay đổi giá trị.
- Không có chứng từ mới được sinh ra.
- Bút toán Nợ/Có được thực hiện theo trường cấu hình.

### Kịch bản đưa về bản nháp

Người dùng thực hiện các bước sau để đưa Ca trực về trạng thái nháp:

1. Chọn Ca trực có trạng thái Đã công bố và loại không phải là material.
2. Nhấn nút Reset to Draft.
3. Hệ thống kiểm tra quyền của người dùng thuộc nhóm quản lý lập kế hoạch.
4. Hệ thống chuyển trạng thái Ca trực về Nháp và đặt trường Cảnh báo công bố thành False.

Kết quả:
- Trạng thái Ca trực chuyển thành Nháp.
- Không có chứng từ mới được sinh ra.
- Bút toán Nợ/Có được thực hiện theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (61 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ghi chú | Note | - | Tùy chỉnh Xboss |
| Nhân viên | Resource | - | Tùy chỉnh Xboss |
| Loại | Resource Type | - | Tùy chỉnh Xboss |
| Màu sắc nhân viên | Resource color | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | - | Tùy chỉnh Xboss |
| Email công việc | Work Email | - | Tùy chỉnh Xboss |
| Địa chỉ làm việc | Work Address Id | - | Tùy chỉnh Xboss |
| Địa điểm làm việc | Work Location Id | - | Tùy chỉnh Xboss |
| Bộ phận | Department Id | - | Tùy chỉnh Xboss |
| Người dùng | User | - | Tùy chỉnh Xboss |
| Quản lý | Manager Id | - | Tùy chỉnh Xboss |
| Chức danh công việc | Job Title | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Vai trò | Role | Define the roles your resources perform (e.g. Chef, Bartender, Waiter...). Create open shifts for the roles you need to complete a mission. Then, assign those open shifts to the resources that are available. | Tùy chỉnh Xboss |
| Màu sắc | Color | - | Tùy chỉnh Xboss |
| Ca này đã được sao chép từ tuần trước | This Shift Was Copied From Previous Week | - | Tùy chỉnh Xboss |
| Token bảo mật | Security Token | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | - | Tùy chỉnh Xboss |
| Cho phép nhân viên tự bỏ phân ca | Let Employee Unassign Themselves | - | Tùy chỉnh Xboss |
| Số ngày trước ca làm có thể bỏ phân ca | Days before shift for unassignment | - | Tùy chỉnh Xboss |
| Hạn chót bỏ phân ca | Deadline for unassignment | - | Tùy chỉnh Xboss |
| Là hạn chót bỏ phân ca chưa trôi qua | Is unassignement deadline not past | - | Tùy chỉnh Xboss |
| Có phải ca này được giao cho người dùng hiện tại | Is This Shift Assigned To The Current User | - | Tùy chỉnh Xboss |
| Khung giờ xung đột | Conflicting Slot Ids | - | Tùy chỉnh Xboss |
| Các chỗ bị trùng | Overlapping Slots | - | Tùy chỉnh Xboss |
| Có phải ca này ở quá khứ không? | Is This Shift In The Past? | - | Tùy chỉnh Xboss |
| Vai trò trong ca làm có phải là một trong những vai trò hiện tại của người dùng không | Is the shifts role one of the current user roles | - | Tùy chỉnh Xboss |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Has there been a request to switch on this shift slot? | - | Tùy chỉnh Xboss |
| Loại phân bổ | Allocation Type | - | Tùy chỉnh Xboss |
| Thời gian được phân bổ | Allocated Time | - | Tùy chỉnh Xboss |
| Thời gian được phân bổ % | Allocated Time % | - | Tùy chỉnh Xboss |
| Ngày làm việc | Working Days | - | Tùy chỉnh Xboss |
| Thời hạn | Duration | - | Tùy chỉnh Xboss |
| Được sửa đổi kể từ lần công bố cuối cùng | Modified Since Last Publication | If checked, it means that the shift contains has changed since its last publish. | Tùy chỉnh Xboss |
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Lưu dưới dạng Mẫu | Save as Template | - | Tùy chỉnh Xboss |
| Tự động điền mẫu | Template Autocomplete Ids | - | Tùy chỉnh Xboss |
| Mẫu Ca làm việc | Shift Templates | - | Tùy chỉnh Xboss |
| Cài lại mẫu | Template Reset | - | Tùy chỉnh Xboss |
| Mẫu trước đó | Previous Template Id | Chọn mẫu ca làm việc trước đó để tham chiếu. | Tùy chỉnh Xboss |
| Cho phép tạo mẫu | Allow Template Creation | Cho phép tạo mẫu ca làm việc mới. | Tùy chỉnh Xboss |
| Định kì | Recurrency Id | Chọn lịch trình lặp lại cho ca làm việc. | Tùy chỉnh Xboss |
| Lặp | Repeat | Kích hoạt tính năng tự động lặp lại ca làm việc. | Tùy chỉnh Xboss |
| Lặp lại mỗi | Repeat every | Số đơn vị thời gian giữa mỗi lần lặp. | Tùy chỉnh Xboss |
| Đơn vị tính lặp lại | Repeat Unit | Đơn vị thời gian cho chu kỳ lặp lại. | Tùy chỉnh Xboss |
| Loại lặp lại | Repeat Type | Chọn loại hình lặp lại của ca làm việc. | Tùy chỉnh Xboss |
| Lặp lại cho đến | Repeat Until | Ngày kết thúc cho chu kỳ lặp lại. | Tùy chỉnh Xboss |
| Số lần lặp lại | Repetitions | Số lần lặp lại của ca làm việc. | Tùy chỉnh Xboss |
| Cập nhật lịch lặp lại | Recurrence Update | Chọn phương thức cập nhật lịch lặp lại. | Tùy chỉnh Xboss |
| Xác nhận Xóa chỗ | Confirm Slots Deletion | Xác nhận hành động xóa vị trí. | Tùy chỉnh Xboss |
| Là có kế hoạch | Is Hatched | Xác định xem có kế hoạch làm việc. | Tùy chỉnh Xboss |
| Thuộc tính | Properties | - | Tùy chỉnh Xboss |
| Cảnh báo nghỉ phép | Leave Warning | Nội dung cảnh báo khi nhân viên nghỉ phép. | Tùy chỉnh Xboss |
| Nhân viên trong nghỉ phép | Employees on Time Off | Đánh dấu nhân viên đang trong kỳ nghỉ phép. | Tùy chỉnh Xboss |
| Các kĩ năng | Skills | - | Tùy chỉnh Xboss |
| Loại công | Work Entry Type | Chọn loại công cho ca làm việc. | Tùy chỉnh Xboss |
| Bảng | Sheet | Liên kết với bảng ca trực. | Tùy chỉnh Xboss |
| Sử dụng nhãn mẫu | Template Use Label | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End Datetime Gantt | Thời điểm kết thúc trên biểu đồ Gantt. | Tùy chỉnh Xboss |
| Ngày ca trực | Slot Date | Ngày thực hiện ca trực. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ghi chú | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nhân viên | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi không Ngày bắt đầu hoặc không Ngày kết thúc hoặc luôn khóa trên một số màn hình |
| Loại | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Màu sắc nhân viên | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhân viên | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Email công việc | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Địa chỉ làm việc | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Địa điểm làm việc | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Bộ phận | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Người dùng | Tự lấy | lấy từ Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quản lý | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Chức danh công việc | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Công ty | Tự tính | gán thêm khi lưu mới; tự tính (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Vai trò | Tự tính | tự tính từ Nhân viên, Mẫu Ca làm việc (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Màu sắc | Tự tính | tự tính | - | Luôn sửa được |
| Ca này đã được sao chép từ tuần trước | Hệ thống điền | mặc định False | - | Không sửa tay |
| Token bảo mật | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Ngày bắt đầu | Tự tính | tự điền lúc tạo mới; tự tính từ Mẫu Ca làm việc (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Ngày kết thúc | Tự tính | tự điền lúc tạo mới; tự tính từ Mẫu Ca làm việc (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Cho phép nhân viên tự bỏ phân ca | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Số ngày trước ca làm có thể bỏ phân ca | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Hạn chót bỏ phân ca | Tự tính | tự tính từ Số ngày trước ca làm có thể bỏ phân ca, Ngày bắt đầu | - | Luôn sửa được |
| Là hạn chót bỏ phân ca chưa trôi qua | Tự tính | tự tính từ Hạn chót bỏ phân ca | - | Luôn sửa được |
| Có phải ca này được giao cho người dùng hiện tại | Tự tính | tự tính từ Người dùng | - | Luôn sửa được |
| Khung giờ xung đột | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Nhân viên | - | Luôn sửa được |
| Các chỗ bị trùng | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Nhân viên | - | Luôn sửa được |
| Có phải ca này ở quá khứ không? | Tự tính | tự tính từ Ngày bắt đầu | - | Luôn sửa được |
| Vai trò trong ca làm có phải là một trong những vai trò hiện tại của người dùng không | Tự tính | tự tính từ Vai trò | - | Luôn sửa được |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Hệ thống điền | mặc định False | - | Không sửa tay |
| Loại phân bổ | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Thời gian được phân bổ | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Thời gian được phân bổ % (có lưu) | Khi Loại là material | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thời gian được phân bổ % | Tự tính | mặc định 100; tự tính từ Ngày bắt đầu, Ngày kết thúc, Thời gian được phân bổ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Ngày làm việc | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Nhân viên (có lưu) | - | Luôn sửa được |
| Thời hạn | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Được sửa đổi kể từ lần công bố cuối cùng | Tự tính | mặc định False; tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái | Người dùng nhập | mặc định Nháp; gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình |
| Lưu dưới dạng Mẫu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tự động điền mẫu | Tự tính | tự tính từ Vai trò, Nhân viên | - | Luôn sửa được |
| Mẫu Ca làm việc | Tự tính | tự tính từ Nhân viên, Vai trò, Ngày bắt đầu, Ngày kết thúc (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Cài lại mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu trước đó | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép tạo mẫu | Tự tính | tự tính từ Mẫu Ca làm việc, Vai trò, Thời gian được phân bổ, Ngày bắt đầu | - | Luôn sửa được |
| Định kì | Hệ thống điền | - | - | Không sửa tay |
| Lặp | Tự tính | tự tính từ Định kì | - | Khóa khi luôn khóa trên một số màn hình |
| Lặp lại mỗi | Tự tính | mặc định 1; tự tính | - | Luôn sửa được |
| Đơn vị tính lặp lại | Tự tính | mặc định Tuần; tự tính | Luôn bắt buộc | Luôn sửa được |
| Loại lặp lại | Tự tính | mặc định Mãi mãi; tự tính | Khi Lặp | Luôn sửa được |
| Lặp lại cho đến | Tự tính | tự tính từ Lặp, Loại lặp lại | Khi Loại lặp lại là Cho đến và Lặp | Luôn sửa được |
| Số lần lặp lại | Tự tính | mặc định 1; tự tính từ Loại lặp lại | Khi Loại lặp lại là Số lần xuất hiện và Lặp | Luôn sửa được |
| Cập nhật lịch lặp lại | Người dùng nhập | mặc định Ca làm này | - | Luôn sửa được |
| Xác nhận Xóa chỗ | Tự tính | tự tính từ Lặp lại cho đến, Số lần lặp lại | - | Luôn sửa được |
| Là có kế hoạch | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Cảnh báo nghỉ phép | Tự tính | tự tính từ Lang, Ngày bắt đầu, Ngày kết thúc, Nhân viên | - | Luôn sửa được |
| Nhân viên trong nghỉ phép | Tự tính | tự tính từ Lang, Ngày bắt đầu, Ngày kết thúc, Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Các kĩ năng | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Loại công | Tự tính | tự tính từ Mẫu Ca làm việc (có lưu) | - | Luôn sửa được |
| Bảng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sử dụng nhãn mẫu | Tự lấy | lấy từ Mẫu Ca làm việc | - | Luôn sửa được |
| Ngày kết thúc | Tự tính | tự tính từ Ngày kết thúc, Loại công (có lưu) | - | Luôn sửa được |
| Ngày ca trực | Tự tính | tự tính từ Nhân viên, Ngày bắt đầu (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại phân bổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lập kế hoạch | Lập kế hoạch cho các ca làm việc |
| Dự báo | Dự báo cho các ca làm việc |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Bản thảo chưa công bố |
| Đã công bố | - |

Giá trị của Đơn vị tính lặp lại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | Lặp lại theo ngày |
| Tuần | Tuần |
| Tháng | - |
| Năm | - |

Giá trị của Loại lặp lại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mãi mãi | Lặp lại mãi mãi |
| Cho đến | Lập lặp lại cho đến khi |
| Số lần xuất hiện | Lập lặp lại theo số lần xuất hiện |

Giá trị của Cập nhật lịch lặp lại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ca làm này | Cập nhật cho ca làm việc này |
| Ca làm này và các ca làm tiếp theo | Cập nhật cho ca làm việc này và các ca làm tiếp theo |
| Tất cả ca làm | Cập nhật cho tất cả các ca làm việc |

## Giá trị tự động điền

Lúc tạo mới:
- Ca này đã được sao chép từ tuần trước: mặc định False
- Token bảo mật: mặc định tính lúc tạo mới [Code]
- Đã có yêu cầu đổi sang ca làm việc này chưa?: mặc định False
- Thời gian được phân bổ %: mặc định 100; tự tính từ Ngày bắt đầu, Ngày kết thúc, Thời gian được phân bổ (có lưu)
- Được sửa đổi kể từ lần công bố cuối cùng: mặc định False; tự tính (có lưu)
- Trạng thái: mặc định Nháp; gán thêm khi lưu mới
- Lặp lại mỗi: mặc định 1; tự tính
- Đơn vị tính lặp lại: mặc định Tuần; tự tính
- Loại lặp lại: mặc định Mãi mãi; tự tính
- Số lần lặp lại: mặc định 1; tự tính từ Loại lặp lại
- Cập nhật lịch lặp lại: mặc định Ca làm này
- Ngày kết thúc: tự điền lúc tạo mới; tự tính từ Mẫu Ca làm việc (có lưu)
- Ngày bắt đầu: tự điền lúc tạo mới; tự tính từ Mẫu Ca làm việc (có lưu)
- Nhân viên: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thời gian được phân bổ %, Được sửa đổi kể từ lần công bố cuối cùng, Trạng thái (gán thêm khi lưu mới), Ngày kết thúc, Ngày bắt đầu, Công ty (gán thêm khi lưu mới), Công ty, Nhân viên, Vai trò, Thời gian được phân bổ, Ngày làm việc, Mẫu Ca làm việc, Loại công, Ngày ca trực

Khi bấm nút:
- Publish & Send: ghi Trạng thái
- Send: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Publish & Send | ẩn khi theo điều kiện trên màn hình | Administrator | Tùy chỉnh Xboss | có |
| Publish & Send | ẩn khi theo điều kiện trên màn hình | Administrator | Tùy chỉnh Xboss | có |
| I Take It | ẩn khi theo điều kiện trên màn hình | planning manager | Tùy chỉnh Xboss | có |
| Ask To Switch | ẩn khi không Có phải ca này được giao cho người dùng hiện tại hoặc Có phải ca này ở quá khứ không? hoặc Đã có yêu cầu đổi sang ca làm việc này chưa? hoặc Cho phép nhân viên tự bỏ phân ca | planning manager | Tùy chỉnh Xboss | có |
| Cancel Switch | ẩn khi theo điều kiện trên màn hình | planning manager | Tùy chỉnh Xboss | có |
| I Am Unavailable | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Send | ẩn khi theo điều kiện trên màn hình | Administrator | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái là Nháp hoặc Loại là material | Administrator | Tùy chỉnh Xboss | có |
| Auto Plan | ẩn khi theo điều kiện trên màn hình | Administrator | Tùy chỉnh Xboss | chưa lập |
| action_see_overlaping_slots | ẩn khi Các chỗ bị trùng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| unlink | ẩn khi theo điều kiện trên màn hình | Administrator | Tùy chỉnh Xboss | chưa lập |

#### unlink
- Kích hoạt: nút xóa trên Ca trực
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm các bản ghi trong mục Công việc có liên kết với Ca trực đang xóa và cập nhật trạng thái không hoạt động cho các bản ghi này.
  2. Hệ thống lấy danh sách các bản ghi Điểm danh liên kết với các bản ghi Công việc đó.
  3. Hệ thống thực hiện xóa Ca trực.
  4. Hệ thống thực hiện cập nhật các bản ghi Công việc dựa trên dữ liệu từ các bản ghi Điểm lính tương ứng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Ca trực bị xóa; các bản ghi Công việc liên kết bị chuyển sang trạng thái không hoạt động; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Ca trực
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái là Nháp hoặc Loại là material.
- Các bước xử lý:
  1. Kiểm tra quyền của người dùng thuộc nhóm quản lý lập kế hoạch. Nếu không có quyền, hệ thống báo "You are not allowed to reset to draft shifts."
  2. Lọc các Ca trực có Trạng thái là Đã công bố và Loại không phải là material.
  3. Nếu có Ca trực thỏa mãn điều kiện:
     - Đổi Trạng thái thành Nháp.
     - Đặt trường Cảnh báo công bố thành False.
     - Hiển thị thông báo thành công "The shifts have been successfully reset to draft."
  4. Nếu không có Ca trực nào thỏa mãn điều kiện:
     - Hiển thị thông báo cảnh báo "There are no shifts to reset to draft."
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Ask To Switch
- Kích hoạt: nút Ask To Switch trên Ca trực
- Ai được chạy: planning manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Ca trực phải thuộc quyền sở hữu của người dùng hiện tại và không thuộc quá khứ. Thiếu thì hệ thống báo "You can not request to switch a shift that is assigned to another user." hoặc "You cannot switch a shift that is in the past."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền đọc Ca trực. Nếu không có quyền, hệ thống báo "You don't have the right to switch shifts."
  2. Hệ thống kiểm tra Ca trực có thuộc về nhân viên của người dùng hiện tại không.
  3. Hệ thống kiểm tra Ca trực có thuộc quá khứ không.
  4. Hệ thống cập nhật trường yêu cầu đổi ca thành đúng.
- Dữ liệu tự lấy: -
- Kết quả: trường yêu cầu đổi ca đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Publish & Send
- Kích hoạt: nút Publish & Send trên Ca trực
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra nếu không có nhân viên hoặc nhân viên không có email công việc, hệ thống cập nhật Trạng thái thành Đã công bố.
  2. Xác định danh sách nhân viên cần gửi thông báo:
     - Nếu nhân viên có email công việc: lấy nhân viên đó.
     - Nếu nhân viên không có email công việc: tìm kiếm nhân viên trong cùng công ty có email công việc, đồng thời lọc theo vai trò nếu có cấu hình.
  3. Gửi thông báo cho các nhân viên không có lịch làm việc (nếu có):
     - Tạo mới bản ghi trong hệ thống kế hoạch với thời gian bắt đầu và kết thúc trùng với Ca trực.
  4. Gửi email thông báo:
     - Sử dụng mẫu email quy định để gửi cho các nhân viên có quyền xem lịch làm việc.
     - Nội dung email bao gồm thông tin về Ca trực mới.
  5. Hiển thị thông báo thành công trên giao diện.
- Dữ liệu tự lấy: Trạng thái lấy từ trạng thái hiện tại của Ca trực
- Kết quả: Trạng thái đổi thành Đã công bố; sinh bản ghi kế hoạch mới ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email; hiển thị thông báo thành công trên giao diện
- Hoàn tác: không hoàn tác được

#### I Am Unavailable
- Kích hoạt: nút I Am Unavailable trên Ca trực
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Nháp.
- Các bước xử lý:
  1. Kiểm tra quyền cho phép tự hủy ca trực của công ty. Nếu không cho phép, hệ thống báo "The company does not allow you to self unassign."
  2. Kiểm tra thời hạn hủy ca trực. Nếu đã quá hạn, hệ thống báo "The deadline for unassignment has passed."
  3. Kiểm tra nhân viên thuộc ca trực. Nếu không phải là chính người dùng đang đăng nhập, hệ thống báo "You can not unassign another employee than yourself."
  4. Hệ thống xóa thông tin tài nguyên của ca trực.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường tài nguyên đổi giá trị thành trống; Ca trực ở trạng thái Đã công bố; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút I Take It trên Ca trực
- Ai được chạy: planning manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: trạng thái Đã công bố.
- Các bước xử lý:
  1. Kiểm tra quyền truy cập đọc của người dùng.
  2. Kiểm tra nếu Ca trực đã có người đảm nhiệm và không có yêu cầu chuyển đổi thì hệ thống báo "You can not assign yourself to an already assigned shift."
  3. Cập nhật trường người đảm nhiệm cho Ca trực bằng người dùng hiện tại.
- Dữ liệu tự lấy: người đảm nhiệm lấy từ nhân viên của người dùng hiện tại
- Kết quả: trường người đảm nhiệm đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Publish & Send
- Kích hoạt: nút Publish & Send trên Ca trực
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Nháp.
- Các bước xử lý:
  1. Hệ thống xác định thời gian bắt đầu và kết thúc nhỏ nhất/lớn nhất từ danh sách các ca trực.
  2. Kiểm tra nếu tất cả các ca trực đều có trạng thái Đã công bố hoặc nếu không có thời gian bắt đầu/kết thúc:
     - Hệ thống hiển thị thông báo cảnh báo: "There are no shifts to publish and send."
  3. Nếu các ca trực chưa được công bố và có thời gian hợp lệ:
     - Hệ thống tạo mới một bản ghi trong danh mục Lập kế hoạch với thời gian bắt đầu và kết thúc tương ứng.
     - Hệ thống gọi quy trình gửi kế hoạch cho các nhân viên liên quan.
     - Hệ thống hiển thị thông báo thành công: "The shifts have successfully been published and sent."
- Dữ liệu tự lấy: thời gian bắt đầu và kết thúc lấy từ các ca trực được chọn
- Kết quả: sinh bản ghi Lập kế hoạch; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: hiển thị thông báo trên giao diện
- Hoàn tác: không hoàn tác được

#### Cancel Switch
- Kích hoạt: nút Cancel Switch trên Ca trực
- Ai được chạy: planning manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Ca trực phải ở trạng thái Nháp. Hệ thống báo "You don't have the right to cancel a request to switch." nếu không có quyền. Hệ thống báo "You can not cancel a request to switch made by another user." nếu yêu cầu đổi ca do người dùng khác thực hiện. Hệ thống báo "You cannot cancel a request to switch that is in the past." nếu yêu cầu đổi ca đã trôi qua.
- Các bước xử lý:
  1. Kiểm tra quyền đọc của người dùng [Code]
  2. Kiểm tra yêu cầu đổi ca có phải do người dùng hiện tại thực hiện hay không [Code]
  3. Kiểm tra yêu cầu đổi ca có phải là trong quá khứ hay không [Code]
  4. Cập nhật trạng thái yêu cầu đổi ca thành không thực hiện
- Dữ liệu tự lấy: không có
- Kết quả: trường yêu cầu đổi ca đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Auto Plan, action_see_overlaping_slots, unlink.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Lặp lại cho đến | "The recurrence's end date should fall after the shift's start date." | [?] |
| Lưu | "This shift record is linked to a validated working entry. You can't delete it." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên, Mẫu Ca làm việc | "You already have slots for the following template(s): %s, which are conflicting with the template: %s" | [?] |
| Bấm nút I Take It | "You don't have the right to self assign." | [?] |
| Bấm nút I Take It | "You can not assign yourself to an already assigned shift." | [?] |
| Bấm nút Ask To Switch | "You don't have the right to switch shifts." | [?] |
| Bấm nút Ask To Switch | "You can not request to switch a shift that is assigned to another user." | [?] |
| Bấm nút Ask To Switch | "You cannot switch a shift that is in the past." | [?] |
| Bấm nút Cancel Switch | "You don't have the right to cancel a request to switch." | [?] |
| Bấm nút Cancel Switch | "You can not cancel a request to switch made by another user." | [?] |
| Bấm nút Cancel Switch | "You cannot cancel a request to switch that is in the past." | [?] |
| Bấm nút I Am Unavailable | "The company does not allow you to self unassign." | [?] |
| Bấm nút I Am Unavailable | "The deadline for unassignment has passed." | [?] |
| Bấm nút I Am Unavailable | "You can not unassign another employee than yourself." | [?] |
| Bấm nút Reset to Draft | "You are not allowed to reset to draft shifts." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The end date of a shift should be after its start date." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Allocated hours and allocated time percentage cannot be negative." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Nháp | Trạng thái Đã công bố |
| :--- | :--- | :--- |
| Ghi chú | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Nhân viên | Khóa khi không Ngày bắt đầu hoặc không Ngày kết thúc hoặc luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Người dùng | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Công ty | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Vai trò | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Ca này đã được sao chép từ tuần trước | Không sửa tay | Không sửa tay |
| Token bảo mật | Không sửa tay | Không sửa tay |
| Ngày bắt đầu | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Không sửa tay | Không sửa tay |
| Thời gian được phân bổ | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Thời gian được phân bổ % | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Được sửa đổi kể từ lần công bố cuối cùng | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Lưu dưới dạng Mẫu | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Mẫu Ca làm việc | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Định kì | Không sửa tay | Không sửa tay |
| Lặp | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Nhân viên trong nghỉ phép | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Bảng | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |

Thêm mới:
*   Hệ thống cho phép thêm mới khi trạng thái là Nháp.
*   Hệ thống không cho phép thêm mới khi trạng thái là Đã công bố.

Xóa:
*   Hệ thống cho phép xóa khi trạng thái là Nháp.
*   Hệ thống không cho phép xóa khi trạng thái là Đã công bố.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống thực hiện các hành động sau khi người dùng thực hiện thao tác trên Ca trực:

Công bố và Gửi
Hệ thống thực hiện hành động Công bố và Gửi khi người dùng chọn thực hiện từ danh sách hành động trên bản ghi Ca trực.

Đặt lại về bản thảo
Hệ thống thực hiện hành động Đặt lại về bản thảo khi người dùng chọn thực hiện từ danh sách hành động trên bản ghi Ca trực.

Gửi thông báo qua Email
Hệ thống gửi thông báo qua Email khi có sự thay đổi liên quan đến Ca trực:

*   Thông báo Ca trực mới:
    *   Tiêu đề: [Tiêu đề lấy từ cấu hình] [Thời gian bắt đầu]
    *   Người nhận: [Email công việc]
    *   Nội dung: Hệ thống gửi thông báo về Ca trực mới.

*   Thông báo Đổi ca trực:
    *   Tiêu đề: Ca trực của bạn vào [Thời gian bắt đầu] đã được đổi cho [Tên người nhận mới]
    *   Người nhận: Hệ thống chưa xác định [?]

Hành động phụ
Hệ thống thực hiện gửi Email khi các hàm xử lý liên quan đến việc gửi Ca trực hoặc gửi thông báo phân công Ca trực được kích hoạt.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Ca trực, hệ thống tự động tạo hoặc cập nhật dữ liệu cho các phân hệ liên quan như sau:

#### Lịch trình
Khi thực hiện hành động Công bố và gửi, hệ thống kiểm tra trạng thái của các ca trực. Nếu tất cả các ca trực đều có trạng thái là Đã công bố hoặc không có thời gian bắt đầu và kết thúc, hệ thống hiển thị thông báo cảnh báo rằng không có ca trực nào để công bố và gửi. Nếu các ca trực chưa được công bố, hệ thống sẽ tạo mới một bản ghi trong Lịch trình với thời gian bắt đầu và kết thúc tương ứng với khoảng thời gian nhỏ nhất và lớn nhất của các ca trực hiện có.

#### Công
Khi xóa một ca trực, hệ thống thực hiện các hành động sau:
*   Chuyển các bản ghi Công liên kết với ca trực đó sang trạng thái không hoạt động.
*   Cập nhật các bản ghi Công liên quan đến dữ liệu chấm công của các bản ghi Công bị xóa.

#### Lập kế hoạch tái phát
Hệ thống hỗ trợ tạo hoặc ghi dữ liệu cho Lập kế hoạch tái phát thông qua hàm logic liên quan.

#### Gửi ca trực
Hệ thống thực hiện gửi dữ liệu ca trực thông qua hàm logic liên quan.

> **Lưu ý:** Các hành động tạo hoặc cập nhật dữ liệu cho **Lịch trình**, **Công**, **Lập kế hoạch tái phát** và **Gửi ca trực** được thực hiện tự động dựa trên các hành động của người dùng trên chứng từ **Ca trực**.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Planning
*   Vị trí mở: Danh sách Ca trực.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| User | có | - | - | - |
| Administrator | có | có | có | có |
| Supervisor | có | có | có | có |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên quyền hạn của người dùng và nhóm chức năng. Quy tắc lọc cho phép người dùng chỉ thấy các bản ghi thuộc quyền sở hữu cá nhân hoặc các bản ghi ở trạng thái Đã công bố. Đối với quản lý, hệ thống cho phép xem và thao tác trên toàn bộ bản ghi. Quy tắc lọc đa công ty đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Quyền truy cập được gộp từ quyền của model và quyền của nhóm. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm chức năng mà người dùng thuộc về.

Hệ thống có các chức năng chạy vượt phân quyền để thực hiện các tác vụ hệ thống như tự gán ca, hủy gán ca và chuyển ca.

Vai trò và quyền hạn:
- Người dùng thông thường: Xem bản ghi cá nhân và bản ghi Đã công bố [Code].
- Quản lý: Có quyền tạo, sửa, xóa và xem toàn bộ bản ghi [Code].
- Giám sát viên: Có quyền xem toàn bộ bản ghi và thực hiện thao tác trên các bản ghi thuộc bản thảo của chính họ [Code].
- Các quyền khác: Chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các kĩ năng | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/planning_slot.md](../../_tech/HCM/planning_slot.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
