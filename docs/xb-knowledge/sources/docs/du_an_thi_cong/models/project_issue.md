---
title: Vấn đề dự án
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.issue
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Vấn đề dự án

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các vấn đề dự án
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Bình thường đến Đã bị chặn đến Sẵn sàng cho giai đoạn kế tiếp
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Next Stage, Approve, Refuse, Transfer to task, Xem tác vụ giải quyết vấn đề, Xem tác vụ, Confirm
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Vấn đề dự án: Tại sao không thấy nút Phê duyệt hoặc Từ chối?
Cách hỏi khác: Tại sao không hiện nút Approve; Tại sao không hiện nút Refuse?
Hệ thống chỉ hiển thị các nút này khi điều kiện **Chỉ chuyển giai đoạn bởi người phê duyệt** là sai hoặc **Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo** là sai được thỏa mãn.
Xem mục Phê duyệt và Từ chối.

#### Vấn đề dự án: Làm thế nào để chuyển vấn đề sang tác vụ khác?
Cách hỏi khác: Cách dùng nút Transfer to task; Chuyển sang tác vụ như thế nào?
Vấn đề dự án được chuyển sang tác vụ khác khi nhấn nút **Transfer to task**. Hệ thống hiển thị nút này khi điều kiện **Nhiệm vụ ban đầu khác** sai hoặc **Vấn đề có thể chuyển sang tác vụ** là sai được thỏa mãn.
Xem mục Chuyển sang tác vụ.

#### Vấn đề dự án: Hệ thống tự động cấp số chứng từ như thế nào?
Cách hỏi khác: Quy tắc cấp số ISSUE; Số hiệu tự động của vấn đề dự án?
Hệ thống tự động cấp số chứng từ với **Tiền tố** là ISSUE/ năm và **Độ dài** là 4 ký tự. Phạm vi cấp số được tính theo khoảng ngày.
Xem mục Cấu hình trước khi dùng.

#### Vấn đề dự án: Tại sao không thể xóa bản ghi vấn đề dự án?
Cách hỏi khác: Tại sao không xóa được; Lỗi không xóa được bản ghi?
Không thể xóa các bản ghi có nhiệm vụ giải quyết vấn đề. Người dùng phải xóa hoặc lưu trữ các nhiệm vụ này trước khi thực hiện xóa bản ghi.
Xem mục Sửa và xóa theo trạng thái.

#### Vấn đề dự án: Làm thế nào để xem các tác vụ giải quyết vấn đề?
Cách hỏi khác: Xem tác vụ giải quyết vấn đề bằng cách nào?
Nhấn nút **Xem tác vụ giải quyết vấn đề** để xem các tác vụ giải quyết vấn đề.
Xem mục Tạo mới.

#### Vấn đề dự án: Hệ thống xử lý thế nào khi nhập Bình luận hoặc Tập tin trong Wizard?
Cách hỏi khác: Bình luận và Tập tin trong Wizard hoạt động thế nào?
Nếu có **Bình luận**, hệ thống tạo tin nhắn mới cho Vấn đề dự án. Nếu có **Tập tin**, hệ thống cập nhật liên kết tập tin với Vấn đề dự án.
Xem mục Wizard.

#### Vấn đề dự án: Tại sao một số trường không cho phép sửa khi ở trạng thái Đã bị chặn?
Cách hỏi khác: Tại sao không sửa được trường Email người dùng khi bị chặn?
Các trường như **Email người dùng**, **Hành động cuối cùng**, và các trường khác như **Dự án**, **Người Phụ Trách**, **Người phê duyệt**... bị khóa khi **Là Hoàn thành** là đúng.
Xem mục Sửa và xóa theo trạng thái.

#### Vấn đề dự án: Trường Tác vụ lấy dữ liệu từ đâu và có sửa được không?
Cách hỏi khác: Tác vụ lấy từ đâu?; Có sửa được tác vụ không?
Trường Tác vụ mặc định lấy từ Vấn đề. Trường này không bắt buộc nhập.
Xem mục Wizard.

#### Vấn đề dự án: Làm thế nào để chuyển giai đoạn cho vấn đề dự án?
Cách hỏi khác: Cách chuyển giai đoạn?; Nút Next Stage hoạt động thế nào?
Nhấn nút Next Stage khi điều kiện Là Hoàn thành là đúng hoặc Chỉ chuyển giai đoạn bởi người phê duyệt là đúng hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai được thỏa mãn.
Xem mục Chuyển giai đoạn.

#### Vấn đề dự án: Làm thế nào để phê duyệt hoặc từ chối vấn đề?
Cách hỏi khác: Cách phê duyệt?; Làm sao để từ chối?
Nhấn nút Approve hoặc Refuse khi điều kiện Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai được thỏa mãn.
Xem mục Phê duyệt và Từ chối.

#### Vấn đề dự án: Làm thế nào để chuyển vấn đề sang tác vụ khác?
Cách hỏi khác: Cách chuyển sang tác vụ?; Nút Transfer to task dùng khi nào?
Nhấn nút Transfer to task khi điều kiện Nhiệm vụ ban đầu khác sai hoặc Vấn đề có thể chuyển sang tác vụ là sai được thỏa mãn.
Xem mục Chuyển sang tác vụ.

#### Vấn đề dự án: Những trường nào không được phép sửa khi trạng thái là Đã bị chặn?
Cách hỏi khác: Trường nào bị khóa khi Đã bị chặn?; Có thể sửa gì khi Đã bị chặn?
Các trường không cho phép sửa bao gồm: Ngày đóng, Giai đoạn, Email người dùng, Hành động cuối cùng, Dự án, Nhiệm vụ ban đầu, Người Phụ Trách, Người phê duyệt, Người Chỉ Đạo, Loại Vấn Đề, Báo cáo cho, Ngày hoàn tất và Team.
Xem mục Sửa và xóa theo trạng thái.

#### Vấn đề dự án: Làm thế nào để xóa một bản ghi vấn đề dự án?
Cách hỏi khác: Cách xóa vấn đề?; Có xóa được bản ghi không?
Không thể xóa các bản ghi có nhiệm vụ giải quyết vấn đề. Người dùng phải xóa hoặc lưu trữ các nhiệm vụ này trước khi thực hiện xóa bản ghi.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Project ‣ All Issues để quản lý các vấn đề dự án.

Người dùng cần khai báo các danh mục sau trước khi sử dụng:
* Liên hệ
* Công ty
* Giai đoạn
* Dự án
* Nhiệm vụ ban đầu
* Người Phụ Trách
* Được nêu bởi
* Người phê duyệt
* Người Chỉ Đạo
* Loại Vấn Đề
* Vấn đề cha
* Đã chuyển sang tác vụ
* Team

Hệ thống tự động cấp số chứng từ theo quy tắc:
* Tiền tố: ISSUE/ năm.
* Độ dài: 4 ký tự.
* Phạm vi: Theo khoảng ngày.

Các trường bắt buộc phải nhập khi tạo mới:
* Phát sinh
* Trạng thái kanban

## Quy trình

Bình thường -> Đã bị chặn -> Sẵn sàng cho giai đoạn kế tiếp

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Bình thường | - | Hiển thị tác vụ giải quyết vấn đề | - | - |
| Bình thường | - | Giai đoạn kế tiếp | - | - |
| Bình thường | - | Chuyển sang tác vụ | - | Nhiệm vụ ban đầu khác sai hoặc Vấn đề có thể chuyển sang tác vụ là sai |
| Bình thường | - | Giai đoạn kế tiếp | - | Là Hoàn thành là đúng hoặc Chỉ chuyển giai đoạn bởi người phê duyệt là đúng hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai |
| Bình thường | - | Phê duyệt | - | Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai |
| Bình thường | - | Từ chối | - | Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai |
| Bình thường | - | Mở tác vụ | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu All Issues.
2. Chọn tạo mới vấn đề dự án.
3. Nhập thông tin vào các trường Phát sinh và Trạng thái kanban.
4. Nhấn nút Xem tác vụ giải quyết vấn đề để xem các tác vụ giải quyết vấn đề.
5. Nhấn nút Xem tác vụ để xem danh sách tác vụ.
Kết quả: Hệ thống tạo mới vấn đề dự án với số hiệu tự động theo định dạng ISSUE/YYYY.

### Chuyển giai đoạn
1. Nhấn nút Next Stage.
2. Hệ thống hiển thị nút này khi điều kiện Là Hoàn thành là đúng hoặc Chỉ chuyển giai đoạn bởi người phê duyệt là đúng hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai được thỏa mãn.
Kết quả: Vấn đề dự án chuyển sang giai đoạn tiếp theo.

### Phê duyệt và Từ chối
1. Nhấn nút Approve hoặc Refuse.
2. Hệ thống hiển thị các nút này khi điều kiện Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai được thỏa mãn.
Kết quả: Hệ thống ghi nhận kết quả phê duyệt hoặc từ chối của người quản lý.

### Chuyển sang tác vụ
1. Nhấn nút Transfer to task.
2. Hệ thống hiển thị nút này khi điều kiện Nhiệm vụ ban đầu khác sai hoặc Vấn đề có thể chuyển sang tác vụ là sai được thỏa mãn.
Kết quả: Vấn đề dự án được chuyển sang tác vụ khác.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản chuyển đổi vấn đề sang tác vụ
Kịch bản này mô tả việc chuyển đổi một Vấn đề dự án sang các tác vụ mới dựa trên cấu hình tại Giai đoạn.

1. Người dùng mở Vấn đề dự án đang ở trạng thái Bình thường với các thông tin như sau (số liệu minh họa):
   - Người thực hiện: Nguyễn Văn A
   - Tên: Lỗi kết nối máy chủ
   - Hạn định: 20/12/2023
   - Tài khoản phân tích: Tài khoản phân tích của vấn đề
   - Liên kết vấn đề dự án: ID_001
2. Người dùng nhấn nút Transfer to task.
3. Hệ thống kiểm tra quyền của người thực hiện và xác định danh sách người nhận dựa trên cấp bậc quản lý và giới hạn cấp độ từ Tài khoản phân tích.
4. Hệ thống xác định dự án đích dựa trên cấu hình tại Giai đoạn.
5. Hệ thống tạo các tác vụ mới cho từng người nhận trong danh sách.
6. Hệ thống thiết lập quan hệ cha con giữa các tác vụ mới nếu có.
7. Hệ thống cập nhật ID tác vụ cuối cùng vào trường ID tác vụ chuyển đổi trên Vấn đề dự án.
8. Hệ thống cập nhật trạng thái và các trường dữ liệu cho tác vụ mới:
   - Người thực hiện: Nguyễn Văn A
   - Người tạo: Đối tác của Người phê duyệt
   - Tên: Lỗi kết nối máy chủ
   - Ngày mở: Ngày hiện tại
   - Hạn định: 20/12/2023
   - Tài khoản phân tích: Tài khoản phân tích của vấn đề
   - Loại dự án: Loại dự án của vấn đề
   - Nhóm: Nhóm của vấn đề
   - Người hỗ trợ: Người hỗ trợ của vấn đề
   - Người báo cáo: Người báo cáo của vấn đề
   - Liên kết vấn đề dự án: ID_001
9. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

### Kịch bản phê duyệt giai đoạn kế tiếp
Kịch bản này mô tả việc chuyển đổi giai đoạn của Vấn đề dự án khi có nhiều lựa chọn hoặc chỉ có một lựa chọn duy nhất.

1. Người dùng mở Vấn đề dự án ở trạng thái Bình thường hoặc Đã bị chặn.
2. Người dùng nhấn nút Approve.
3. Hệ thống kiểm tra người dùng hiện tại có trong danh sách người được phép phê duyệt hay không.
4. Hệ thống kiểm tra số lượng giai đoạn kế tiếp của giai đoạn hiện tại.
5. Trường hợp có nhiều hơn 1 giai đoạn kế tiếp:
   - Hệ thống mở cửa sổ chọn giai đoạn kế tiếp.
   - Người dùng chọn giai đoạn mong muốn.
6. Trường hợp chỉ có 1 giai đoạn kế tiếp:
   - Hệ thống xác định giai đoạn kế tiếp.
7. Hệ thống kiểm tra sự tồn tại và trạng thái của giai đoạn kế tiếp:
   - Nếu giai đoạn kế tiếp tồn tại và có trạng thái là Sẵn sàng cho giai đoạn kế tiếp, hệ thống mở cửa sổ chọn giai đoạn kế tiếp.
   - Nếu giai đoạn kế tiếp tồn tại và có trạng thái khác Sẵn sàng cho giai đoạn kế tiếp, hệ thống cập nhật giai đoạn kế tiếp cho Vấn đề dự án.
8. Hệ thống cập nhật trường Giai đoạn.
9. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (79 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Phát sinh | Issue | - | Tùy chỉnh Xboss |
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Số ngày kể từ ngày tạo | Days since creation date | Difference in days between creation date and current date | Tùy chỉnh Xboss |
| Hạn chót | Deadline | - | Tùy chỉnh Xboss |
| Liên hệ | Contact | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Ghi chú riêng | Private Note | - | Tùy chỉnh Xboss |
| Trạng thái kanban | Kanban State | An Issue's kanban state indicates special situations affecting it:                                             * Normal is the default situation                                             * Blocked indicates something is preventing the progress of this issue                                             * Ready for next stage indicates the issue is ready to be pulled to the next stage | Tùy chỉnh Xboss |
| Email | Email | These people will receive email. | Tùy chỉnh Xboss |
| Email của người theo dõi | Watchers Emails | These email addresses will be added to the CC field of all inbound         and outbound emails for this record before being sent. Separate multiple email addresses with a comma | Tùy chỉnh Xboss |
| Ngày giao | Assigned Date | - | Tùy chỉnh Xboss |
| Ngày đóng | Closed Date | - | Tùy chỉnh Xboss |
| Ngày | Date | - | Tùy chỉnh Xboss |
| Cập nhật giai đoạn lần cuối | Last Stage Update | - | Tùy chỉnh Xboss |
| Kênh | Channel | Communication channel. | Tùy chỉnh Xboss |
| Thẻ | Tags | - | Tùy chỉnh Xboss |
| Mức độ ưu tiên | Priority | - | Tùy chỉnh Xboss |
| Giai đoạn | Stage | - | Tùy chỉnh Xboss |
| Dự án | Project | - | Tùy chỉnh Xboss |
| Thời hạn | Duration | - | Tùy chỉnh Xboss |
| Nhiệm vụ ban đầu | Original Task | You can link this issue to an existing task or directly create a new one from here | Tùy chỉnh Xboss |
| Đếm số nhiệm vụ giải quyết vấn đề | Count Issue Solving Tasks | - | Tùy chỉnh Xboss |
| Vấn đề đang giải quyết | Issue Solving Tasks | Tasks for fixing issue of project tasks | Tùy chỉnh Xboss |
| Ngày giao | Assign Date | - | Tùy chỉnh Xboss |
| Ngày đóng | Close Date | - | Tùy chỉnh Xboss |
| Người Phụ Trách | Receiver | - | Tùy chỉnh Xboss |
| Số giờ làm việc để phân công vấn đề | Working Hours to assign the Issue | - | Tùy chỉnh Xboss |
| Số giờ làm việc để kết thúc vấn đề | Working Hours to close the Issue | - | Tùy chỉnh Xboss |
| Số ngày kể từ hành động cuối cùng | Days since last action | Difference in days between last action and current date | Tùy chỉnh Xboss |
| Mã màu | Color Index | - | Tùy chỉnh Xboss |
| Email người dùng | User Email | - | Tùy chỉnh Xboss |
| Hành động cuối cùng | Last Action | - | Tùy chỉnh Xboss |
| Ngày hành động tiếp theo | Next Action Date | - | Tùy chỉnh Xboss |
| Được nêu bởi | Raised by | - | Tùy chỉnh Xboss |
| Người giải quyết | Solvers | - | Tùy chỉnh Xboss |
| Có thể thấy giai đoạn tiếp theo | Can see next stage | - | Tùy chỉnh Xboss |
| Hoàn thành / Tất cả | Done / Total | - | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | - | Tùy chỉnh Xboss |
| Các tệp đính kèm khác | Orther Attachments | - | Tùy chỉnh Xboss |
| Has Checklist Task Instance Ids | Has Checklist Task Instance Ids | - | Tùy chỉnh Xboss |
| Checklist Task Instance Ids | Checklist Task Instance Ids | Chọn các tác vụ trong danh sách kiểm tra. | Tùy chỉnh Xboss |
| Checklist progress rate | Checklist progress rate | Xem tỷ lệ hoàn thành của danh sách kiểm tra. | Tùy chỉnh Xboss |
| Checklists Readonly | Checklists Readonly | Cài đặt quyền chỉ đọc cho danh sách kiểm tra. | Tùy chỉnh Xboss |
| Quantity Done | Quantity Done | Số lượng đã hoàn thành. | Tùy chỉnh Xboss |
| Quantity Total | Quantity Total | Tổng số lượng cần thực hiện. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Starting Date | Ngày bắt đầu thực hiện. | Tùy chỉnh Xboss |
| Ngày kết thúc | Ending Date | Ngày kết thúc thực hiện. | Tùy chỉnh Xboss |
| Là Giai đoạn Đóng | Is Closed Stage | Xác định giai đoạn đóng. | Tùy chỉnh Xboss |
| Trạng thái của giai đoạn | Stage State | Trạng thái hiện tại của giai đoạn. | Tùy chỉnh Xboss |
| Dự án | Project | Chọn dự án để quản lý. | Tùy chỉnh Xboss |
| Đề xuất | Proposal | Nội dung đề xuất. | Tùy chỉnh Xboss |
| Code | Code | Mã định danh của vấn đề. | Tùy chỉnh Xboss |
| Được gán bởi trưởng nhóm | Assigned By Leader | Người trưởng nhóm chỉ định. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Người phê duyệt yêu cầu. | Tùy chỉnh Xboss |
| Người Chỉ Đạo | Resolve Approver | Người chỉ đạo giải quyết. | Tùy chỉnh Xboss |
| Vấn đề có thể chuyển sang tác vụ | Can Transfer To Task | Cho phép chuyển vấn đề thành tác vụ. | Tùy chỉnh Xboss |
| Loại Vấn Đề | Category | Chọn loại vấn đề. | Tùy chỉnh Xboss |
| Báo cáo cho | Report To | Danh sách người nhận báo cáo. | Tùy chỉnh Xboss |
| Vấn đề cha | Parent Issue | Liên kết với vấn đề cha. | Tùy chỉnh Xboss |
| Tiến độ Danh sách kiểm tra | Progress Checklist | Mô tả tiến độ danh sách kiểm tra. | Tùy chỉnh Xboss |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Allow Next Stage User | Danh sách người phụ trách giai đoạn tiếp theo. | Tùy chỉnh Xboss |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Allow Next Stage User | Cho phép cấu hình người phụ trách giai đoạn tiếp theo. | Tùy chỉnh Xboss |
| Chỉ chuyển giai đoạn bởi người phê duyệt | Move stage by approver only | Chỉ cho phép người phê duyệt chuyển giai đoạn. | Tùy chỉnh Xboss |
| Bị lỗi | Is Error | Đánh dấu vấn đề bị lỗi. | Tùy chỉnh Xboss |
| Văn bản Lỗi | Text Error | Mô tả chi tiết lỗi. | Tùy chỉnh Xboss |
| Là Hoàn thành | Is Done | Đánh dấu trạng thái hoàn thành. | Tùy chỉnh Xboss |
| Là Hoàn thành | Is Readonly Basic Info | Cài đặt quyền chỉ đọc thông tin cơ bản. | Tùy chỉnh Xboss |
| Ngày Hoàn thành Chỉ đọc | Readonly Done Date | Cài đặt quyền chỉ đọc ngày hoàn thành. | Tùy chỉnh Xboss |
| Tuyến cha | Parent Path | Đường dẫn phân cấp của vấn đề. | Tùy chỉnh Xboss |
| Mức độ | Level | Mức độ phân cấp của vấn đề. | Tùy chỉnh Xboss |
| Cảnh báo Hạn chót | Due Warning | Cài đặt cảnh báo hạn chót. | Tùy chỉnh Xboss |
| Remaning Duration | Remaning Duration | Thời gian còn lại. | Tùy chỉnh Xboss |
| Domain Partner As Internal User | Domain Partner As Internal User | - | Tùy chỉnh Xboss |
| Là dự án nội bộ | Is Internal Project | Xác định dự án nội bộ. | Tùy chỉnh Xboss |
| Đã chuyển sang tác vụ | Transferred Task Id | Liên kết với tác vụ đã chuyển. | Tùy chỉnh Xboss |
| Người hỗ trợ | Supporters | Danh sách người hỗ trợ. | Tùy chỉnh Xboss |
| Ngày hoàn tất | Done Date | Ngày hoàn tất thực tế. | Tùy chỉnh Xboss |
| Team | Team | Chọn nhóm thực hiện. | Tùy chỉnh Xboss |
| Quá hạn | Overdue | Đánh dấu trạng thái quá hạn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Phát sinh | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Là Hoàn thành là đúng |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Số ngày kể từ ngày tạo | Tự tính | tự tính từ Create date, Hành động cuối cùng, Cập nhật giai đoạn lần cuối | - | Luôn sửa được |
| Hạn chót | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Liên hệ | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi Là Hoàn thành là đúng |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới | - | Luôn sửa được |
| Ghi chú riêng | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái kanban | Người dùng nhập | mặc định Bình thường | Luôn bắt buộc | Luôn sửa được |
| Email | Người dùng nhập | điền khi đổi Liên hệ; điền khi đổi Dự án | - | Khóa khi Là Hoàn thành là đúng |
| Email của người theo dõi | Người dùng nhập | - | - | Luôn sửa được |
| Ngày giao | Người dùng nhập | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | - | Khóa khi Là Hoàn thành là đúng |
| Ngày đóng | Hệ thống điền | - | - | Không sửa tay |
| Ngày | Người dùng nhập | - | - | Luôn sửa được |
| Cập nhật giai đoạn lần cuối | Người dùng nhập | mặc định fields.Datetime.now | - | Luôn sửa được |
| Kênh | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Mức độ ưu tiên | Người dùng nhập | mặc định Thấp | - | Luôn sửa được |
| Giai đoạn | Hệ thống điền | tự điền lúc tạo mới; điền khi đổi Dự án | - | Không sửa tay |
| Dự án | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Nhiệm vụ ban đầu khác sai |
| Thời hạn | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ ban đầu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đếm số nhiệm vụ giải quyết vấn đề | Tự tính | tự tính từ Vấn đề đang giải quyết | - | Luôn sửa được |
| Vấn đề đang giải quyết | Người dùng nhập | - | - | Luôn sửa được |
| Ngày giao | Tự tính | tự tính từ Create date, Ngày đóng, Ngày giao (có lưu) | - | Luôn sửa được |
| Ngày đóng | Tự tính | tự tính từ Create date, Ngày đóng, Ngày giao (có lưu) | - | Luôn sửa được |
| Người Phụ Trách | Người dùng nhập | mặc định False; điền khi đổi Nhiệm vụ ban đầu; điền khi đổi Team | - | Khóa khi Là Hoàn thành là đúng |
| Số giờ làm việc để phân công vấn đề | Tự tính | tự tính từ Create date, Ngày đóng, Ngày giao (có lưu) | - | Luôn sửa được |
| Số giờ làm việc để kết thúc vấn đề | Tự tính | tự tính từ Create date, Ngày đóng, Ngày giao (có lưu) | - | Luôn sửa được |
| Số ngày kể từ hành động cuối cùng | Tự tính | tự tính từ Create date, Hành động cuối cùng, Cập nhật giai đoạn lần cuối | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Email người dùng | Tự lấy | lấy từ Người Phụ Trách | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hành động cuối cùng | Hệ thống điền | - | - | Không sửa tay |
| Ngày hành động tiếp theo | Tự tính | tự tính từ Activity ids | - | Luôn sửa được |
| Được nêu bởi | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Là Hoàn thành là đúng |
| Người giải quyết | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Có thể thấy giai đoạn tiếp theo | Tự tính | tự tính từ Người Phụ Trách, Người giải quyết, Create uid, Được nêu bởi | - | Luôn sửa được |
| Hoàn thành / Tất cả | Tự tính | tự tính | - | Luôn sửa được |
| Tệp đính kèm | Tự tính | tự tính | - | Luôn sửa được |
| Các tệp đính kèm khác | Tự tính | tự tính | - | Luôn sửa được |
| Has Checklist Task Instance Ids | Tự tính | tự tính từ Task checklists | - | Luôn sửa được |
| Checklist Task Instance Ids | Tự tính | tự tính từ Task checklists | - | Luôn sửa được |
| Checklist progress rate | Tự tính | tự tính từ Checklist Task Instance Ids | - | Luôn sửa được |
| Checklists Readonly | Tự tính | tự tính | - | Luôn sửa được |
| Quantity Done | Tự tính | tự tính từ Checklist Task Instance Ids | - | Luôn sửa được |
| Quantity Total | Tự tính | tự tính từ Checklist Task Instance Ids | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Là Giai đoạn Đóng | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Trạng thái của giai đoạn | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Đề xuất | Người dùng nhập | - | - | Luôn sửa được |
| Code | Người dùng nhập | - | - | Luôn sửa được |
| Được gán bởi trưởng nhóm | Người dùng nhập | - | - | Luôn sửa được |
| Người phê duyệt | Người dùng nhập | điền khi đổi Được nêu bởi | - | Khóa khi Là Hoàn thành là đúng |
| Người Chỉ Đạo | Người dùng nhập | điền khi đổi Người Phụ Trách | - | Khóa khi Là Hoàn thành là đúng |
| Vấn đề có thể chuyển sang tác vụ | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Loại Vấn Đề | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Báo cáo cho | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Vấn đề cha | Người dùng nhập | - | - | Luôn sửa được |
| Tiến độ Danh sách kiểm tra | Tự tính | tự tính | - | Luôn sửa được |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Tự tính | tự tính từ Create uid, Người Phụ Trách, Được nêu bởi, Giai đoạn | - | Luôn sửa được |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Tự tính | tự tính từ Create uid, Người Phụ Trách, Được nêu bởi, Giai đoạn | - | Luôn sửa được |
| Chỉ chuyển giai đoạn bởi người phê duyệt | Tự tính | tự tính từ Create uid, Người Phụ Trách, Được nêu bởi, Giai đoạn | - | Luôn sửa được |
| Bị lỗi | Tự tính | mặc định False; tự tính từ Người Phụ Trách, Team, Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Văn bản Lỗi | Tự tính | tự tính từ Người Phụ Trách, Team, Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Là Hoàn thành | Tự tính | tự tính từ Giai đoạn (có lưu) | - | Luôn sửa được |
| Là Hoàn thành | Tự tính | tự tính từ Giai đoạn (có lưu) | - | Luôn sửa được |
| Ngày Hoàn thành Chỉ đọc | Tự tính | tự tính từ Create uid | - | Luôn sửa được |
| Tuyến cha | Người dùng nhập | - | - | Luôn sửa được |
| Mức độ | Tự tính | tự tính từ Vấn đề cha | - | Luôn sửa được |
| Cảnh báo Hạn chót | Tự tính | tự tính từ Hạn chót, Ngày hoàn tất | - | Luôn sửa được |
| Remaning Duration | Tự tính | tự tính từ Hạn chót, Ngày hoàn tất | - | Luôn sửa được |
| Domain Partner As Internal User | Tự tính | tự tính từ Là dự án nội bộ (có lưu) | - | Luôn sửa được |
| Là dự án nội bộ | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Đã chuyển sang tác vụ | Người dùng nhập | - | - | Luôn sửa được |
| Người hỗ trợ | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hoàn tất | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Team | Người dùng nhập | - | - | Khóa khi Là Hoàn thành là đúng |
| Quá hạn | Tự tính | tự tính từ Hạn chót | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái kanban:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bình thường | - |
| Đã bị chặn | - |
| Sẵn sàng cho giai đoạn kế tiếp | - |

Giá trị của Mức độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thấp | - |
| Bình thường | - |

Giá trị của Cảnh báo Hạn chót:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sắp đến hạn | - |
| Quá hạn | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới
- Trạng thái kanban: mặc định Bình thường
- Ngày giao: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Cập nhật giai đoạn lần cuối: mặc định fields.Datetime.now
- Mức độ ưu tiên: mặc định Thấp
- Người Phụ Trách: mặc định False; điền khi đổi Nhiệm vụ ban đầu; điền khi đổi Team
- Được nêu bởi: mặc định tính lúc tạo mới [Code]
- Bị lỗi: mặc định False; tự tính từ Người Phụ Trách, Team, Ngày bắt đầu, Ngày kết thúc
- Giai đoạn: tự điền lúc tạo mới; điền khi đổi Dự án
- Dự án: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhiệm vụ ban đầu: hệ thống điền Người Phụ Trách
- Khi đổi Team: hệ thống điền Người Phụ Trách
- Khi đổi Dự án: hệ thống điền Giai đoạn, Email, Liên hệ
- Khi đổi Liên hệ: hệ thống điền Email
- Khi đổi Người Phụ Trách: hệ thống điền Người Chỉ Đạo
- Khi đổi Được nêu bởi: hệ thống điền Người phê duyệt

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Ngày giao (gán thêm khi lưu mới), Ngày giao, Ngày đóng, Số giờ làm việc để phân công vấn đề, Số giờ làm việc để kết thúc vấn đề, Là Hoàn thành,  Domain Partner As Internal User

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_show_issue_solving_task | luôn hiện | issue solving tasks | Tùy chỉnh Xboss | có |
| Next Stage | luôn hiện | - | Tùy chỉnh Xboss | có |
| Transfer to task | ẩn khi Nhiệm vụ ban đầu khác sai hoặc Vấn đề có thể chuyển sang tác vụ là sai | - | Tùy chỉnh Xboss | có |
| Next Stage | ẩn khi Là Hoàn thành là đúng hoặc Chỉ chuyển giai đoạn bởi người phê duyệt là đúng hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai | - | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai | - | Tùy chỉnh Xboss | có |
| open_tasks | luôn hiện | - | Tùy chỉnh Xboss | có |

Mức tin cậy: [UI]

- Kích hoạt: nút Hiển thị tác vụ giải quyết vấn đề trên Vấn đề dự án
- Ai được chạy: issue solving tasks. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy hành động từ cấu hình mặc định của tác vụ dự án
  2. Hệ thống lọc hành động để chỉ hiển thị các tác vụ có liên kết với Vấn đề dự án hiện tại
  3. Hệ thống thiết lập ngữ cảnh mặc định cho tác vụ mới bao gồm: Dự án, Người dùng và Vấn đề dự án hiện tại
  4. Hệ thống cập nhật thêm tùy chọn tạo mới vào ngữ cảnh
- Dữ liệu tự lấy: Dự án lấy từ Dự án; Người dùng lấy từ Người dùng; Vấn đề dự án lấy từ Vấn đề dự án
- Kết quả: hiển thị danh sách tác vụ liên quan đến vấn đề hiện tại; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Bình thường hoặc Đã bị chặn. Thiếu thì hệ thống báo "You are not allow to approve this issue"
- Các bước xử lý:
  1. Kiểm tra người dùng hiện tại có trong danh sách người được phép phê duyệt hay không
  2. Kiểm tra số lượng giai đoạn kế tiếp của giai đoạn hiện tại
  3. Nếu số lượng giai đoạn kế tiếp lớn hơn 1, hệ thống mở cửa sổ chọn giai đoạn kế tiếp
  4. Nếu số lượng giai đoạn kế tiếp bằng 1, hệ thống xác định giai đoạn kế tiếp
  5. Nếu giai đoạn kế tiếp có tồn tại và trạng thái của giai đoạn đó là Sẵn sàng cho giai đoạn kế tiếp, hệ thống mở cửa sổ chọn giai đoạn kế tiếp
  6. Nếu giai đoạn kế tiếp có tồn tại và trạng thái khác Sẵn sàng cho giai đoạn kế tiếp, hệ thống cập nhật giai đoạn kế tiếp cho Vấn đề dự án
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Giai đoạn được cập nhật; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Transfer to task
- Kích hoạt: nút Transfer to task trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Nhiệm vụ ban đầu khác sai hoặc Vấn đề có thể chuyển sang tác vụ là sai. Thiếu thì hệ thống báo "Receiver is missing, can not transfer issue to tasks"
- Các bước xử lý:
  1. Hệ thống kiểm tra người dùng thực hiện hành động.
  2. Hệ thống xác định danh sách người nhận dựa trên cấp bậc quản lý của người thực hiện và giới hạn cấp độ từ Tài khoản phân tích.
  3. Hệ thống lấy dữ liệu cơ bản bao gồm: Người thực hiện, Người tạo, Tên, Ngày mở, Hạn định, Tài khoản phân tích, Loại dự án, Nhóm, Người hỗ trợ, Người báo cáo và Liên kết vấn đề dự án.
  4. Hệ thống xác định dự án đích dựa trên cấu hình tại Giai đoạn.
  5. Hệ thống tạo các tác vụ mới cho từng người nhận trong danh sách.
  6. Hệ thống thiết lập quan hệ cha con giữa các tác vụ mới nếu có.
  7. Hệ thống cập nhật ID tác vụ cuối cùng vào Vấn đề dự án.
- Dữ liệu tự lấy:
    - Người thực hiện lấy từ Người thực hiện
    - Người tạo lấy từ Đối tác của Người phê duyệt
    - Tên lấy từ Tên
    - Ngày mở lấy từ Ngày mở
    - Hạn định lấy từ Hạn định
    - Tài khoản phân tích lấy từ Tài khoản phân tích
    - Loại dự án lấy từ Loại dự án
    - Nhóm lấy từ Nhóm
    - Người hỗ trợ lấy từ Người hỗ trợ
    - Người báo cáo lấy từ Người báo cáo
    - Liên kết vấn đề dự án lấy từ ID của Vấn đề dự án
- Kết quả: trường ID tác vụ chuyển đổi được cập nhật; sinh các tác vụ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Refuse
- Kích hoạt: nút Refuse trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Chỉ chuyển giai đoạn bởi người phê duyệt là sai hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai
- Các bước xử lý:
  1. Hệ thống xác định giai đoạn trước đó dựa trên loại công việc thuộc dự án hiện tại và có thứ tự nhỏ hơn giai đoạn hiện tại.
  2. Hệ thống mở cửa sổ chuyển giai đoạn mới với thông tin mặc định là giai đoạn trước đó và đánh dấu là từ chối.
- Dữ liệu tự lấy: Giai đoạn trước lấy từ loại công việc thuộc dự án hiện tại và có thứ tự nhỏ hơn giai đoạn hiện tại.
- Kết quả: Hệ thống mở giao diện chuyển giai đoạn mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu công việc mở trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách công việc thuộc dự án của vấn đề này.
  2. Hệ thống thiết lập bộ lọc hiển thị các công việc có mã vấn đề là vấn đề hiện tại.
  3. Hệ thống thiết lập giá trị mặc định cho dự án và tài khoản phân tích là dự án của vấn đề hiện tại.
  4. Hệ thống thiết lập giá trị mặc định cho mã vấn đề là vấn đề hiện tại.
- Dữ liệu tự lấy: dự án lấy từ dự án của vấn đề; tài khoản phân tích lấy từ tài khoản phân tích của vấn đề; mã vấn đề lấy từ ID của vấn đề
- Kết quả: không có trường nào đổi giá trị; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Next Stage
- Kích hoạt: nút Next Stage trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định giai đoạn kế tiếp dựa trên danh sách các giai đoạn chuyển tiếp của giai đoạn hiện tại.
  2. Nếu giai đoạn hiện tại có duy nhất một giai đoạn chuyển tiếp, hệ thống lấy giai đoạn đó.
  3. Nếu không, hệ thống tìm giai đoạn kế tiếp trong danh sách. Nếu không có kế tiếp, hệ thống tìm giai đoạn trước đó.
  4. Hệ thống mở cửa sổ mới để tạo và gán giai đoạn kế tiếp cho Vấn đề dự án.
- Dữ liệu tự lấy: ID giai đoạn kế tiếp lấy từ danh sách giai đoạn chuyển tiếp của giai đoạn hiện tại
- Kết quả: sinh chứng từ ở trạng thái Sẵn sàng cho giai đoạn kế tiếp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Next Stage
- Kích hoạt: nút Next Stage trên Vấn đề dự án
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Sẵn sàng cho giai đoạn kế tiếp hoặc Chỉ chuyển giai đoạn bởi người phê duyệt là đúng hoặc Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo là sai
- Các bước xử lý:
  1. Kiểm tra số lượng giai đoạn được thiết lập để chuyển đến:
     - Nếu số lượng lớn hơn 1: Hệ thống mở cửa sổ mới để chọn giai đoạn tiếp theo.
     - Nếu số lượng bằng 1: Hệ thống xác định giai đoạn tiếp theo dựa trên cấu hình.
  2. Xác định giai đoạn tiếp theo:
     - Tìm vị trí của giai đoạn hiện tại trong danh sách cấu hình.
     - Lấy giai đoạn kế tiếp ngay sau vị trí hiện tại.
     - Nếu không có giai đoạn kế tiếp, lấy giai đoạn trước đó.
  3. Kiểm tra trạng thái của giai đoạn tiếp theo:
     - Nếu trạng thái là Sẵn sàng cho giai đoạn kế tiếp: Hệ thống mở cửa sổ mới để chọn giai đoạn tiếp theo.
     - Nếu khác: Hệ thống cập nhật giai đoạn mới cho Vấn đề dự án.
  4. Cập nhật dữ liệu:
     - Cập nhật Giai đoạn.
     - Cập nhật Ngày cập nhật giai đoạn cuối cùng.
     - Cập nhật Ngày cập nhật giai đoạn cuối cùng bằng thời điểm hiện tại.
     - Cập nhật Trạng thái Kanban thành Bình thường (nếu không có trong dữ liệu cập nhật).
     - Cập nhật Ngày mở nếu có thay đổi Người phụ trách.
     - Thêm người theo dõi.
- Dữ liệu tự lấy: không có
- Kết quả: Giai đoạn thay đổi; cập nhật Ngày cập nhật giai đoạn cuối cùng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: thêm người theo dõi
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có dữ liệu giai đoạn, nếu có thì cập nhật ngày đóng dựa trên loại công việc của giai đoạn đó [Code]
  2. Hệ thống kiểm tra nếu có người tạo và chưa có ngày mở, hệ thống tự động gán ngày mở là thời điểm hiện tại cộng thêm 10 giây [Code]
  3. Hệ thống tạo mới chứng từ với cấu hình không lưu nhật ký gửi thư
  4. Hệ thống thực hiện cập nhật số thứ tự mã vấn đề
  5. Hệ thống thêm người theo dõi cho vấn đề
- Dữ liệu tự lấy: ngày đóng lấy từ loại công việc của giai đoạn; ngày mở lấy từ thời gian hiện tại
- Kết quả: sinh chứng từ ở trạng thái Bình thường; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Mở từ nút Next Stage. Người dùng cần chọn bản ghi Vấn đề dự án trước khi mở.

Các trường nhập và mặc định:
- Vấn đề: không bắt buộc, không có mặc định.
- Tác vụ: không bắt buộc, mặc định lấy từ Vấn đề.
- Trạng thái mới: không bắt buộc, mặc định lấy từ chứng từ liên quan.
- Tập tin: không bắt buộc, không có mặc định.
- Bình luận: không bắt buộc, không có mặc định.
- Đính kèm báo cáo: không bắt buộc, mặc định lấy từ chứng từ liên quan.
- Lý do: không bắt buộc, không có mặc định.
- Bị từ chối: không bắt buộc, không có mặc định.

Nút Confirm hiển thị theo điều kiện trên màn hình.

Kết quả:
- Hệ thống cập nhật giai đoạn mới và ngày hoàn thành cho Vấn đề dự án.
- Nếu có Bình luận, hệ thống tạo tin nhắn mới cho Vấn đề dự án.
- Nếu có Tập tin, hệ thống cập nhật liên kết tập tin với Vấn đề dự án.
- Nếu Vấn đề dự án có ngày hoàn thành và trạng thái mới là hoàn thành, hệ thống cập nhật ngày hoàn thành cho Vấn đề dự án.
- Nếu Vấn đề dự án được đánh dấu Bị từ chối và có Lý do, hệ thống đăng nội dung Lý do vào phần bình luận của Vấn đề dự án.

Hệ thống chưa xác định khả năng hủy của wizard [?].
Hệ thống chưa xác định giới hạn số bản ghi khi xử lý hàng loạt [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Giai đoạn | "Please check all issue solving tasks which must be done, cancel!" | [?] |
| Lưu thay đổi Giai đoạn | "Need to move task solving issue to Review, Completed or Cancel status" | [?] |
| Lưu thay đổi Giai đoạn | "Need to move task solving issue to Completed or Cancel status" | [?] |
| Bấm nút Transfer to task | "Receiver is missing, can not transfer issue to tasks" | [?] |
| Bấm nút Approve | "You are not allow to approve this issue" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Phát sinh | Bình thường | Cho phép sửa |
| Hạn chót | Bình thường | Cho phép sửa |
| Liên hệ | Bình thường | Cho phép sửa |
| Email | Bình thường | Cho phép sửa |
| Ngày giao | Bình thường | Cho phép sửa |
| Ngày đóng | Bình thường | Không cho phép sửa tay |
| Thẻ | Bình thường | Cho phép sửa |
| Giai đoạn | Bình thường | Không cho phép sửa |
| Dự án | Bình thường | Cho phép sửa |
| Nhiệm vụ ban đầu | Bình thường | Khóa khi luôn khóa trên một số màn hình |
| Người Phụ Trách | Bình thường | Cho phép sửa |
| Email người dùng | Bình thường | Không cho phép sửa (tự tính hoặc tự lấy) |
| Hành động cuối cùng | Bình thường | Không cho phép sửa |
| Được nêu bởi | Bình thường | Cho phép sửa |
| Người giải quyết | Bình thường | Cho phép sửa |
| Dự án | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Người phê duyệt | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Người Chỉ Đạo | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Loại Vấn Đề | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Báo cáo cho | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Ngày hoàn tất | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi luôn khóa trên một số màn hình |
| Team | Sẵn sàng cho giai đoạn kế tiếp | Khóa khi Là Hoàn thành là đúng |
| Dự án | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Nhiệm vụ ban đầu | Đã bị chặn | Khóa khi luôn khóa trên một số màn hình |
| Người Phụ Trách | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Email người dùng | Đã bị chặn | Không cho phép sửa (tự tính hoặc tự lấy) |
| Hành động cuối cùng | Đã bị chặn | Không cho phép sửa |
| Được nêu bởi | Đã bị chặn | Khóa khi Là Hoần thành là đúng |
| Người giải quyết | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Người phê duyệt | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Người Chỉ Đạo | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Loại Vấn Đề | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Báo cáo cho | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |
| Ngày hoàn tất | Đã bị chặn | Khóa khi luôn khóa trên một số màn hình |
| Team | Đã bị chặn | Khóa khi Là Hoàn thành là đúng |

Chi tiết thêm/xóa:
*   Hệ thống yêu cầu kiểm tra tất cả các nhiệm vụ giải quyết vấn đề phải được hoàn thành trước khi hủy.
*   Hệ thống yêu cầu di chuyển nhiệm vụ giải quyết vấn đề sang trạng thái Đang xem xét, Đã hoàn thành hoặc Hủy.
*   Việc thêm hoặc xóa dữ liệu trong các trạng thái cụ thể chưa xác định [?].

Xóa chứng từ:
*   Không thể xóa các bản ghi có nhiệm vụ giải quyết vấn đề. Người dùng phải xóa hoặc lưu trữ các nhiệm vụ này trước khi thực hiện xóa bản ghi.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ Vấn đề dự án.

Hệ thống không có hành động tự động hoặc gửi email tự động cho nghiệp vụ này.

Hệ thống không có các tác vụ tự động liên quan đến Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hục động tự động không có.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự tạo cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động tự động hoặc thông báo tự động cho Vấn đề dự án.

Hệ thống không có các hành động

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Vấn đề dự án

Truy cập và quyền xem
Người dùng xem báo cáo tại mục Issues. Quyền xem và các loại hình xem cụ thể chưa xác định [?].

Tham số lọc và nguồn dữ liệu
Báo cáo hiển thị dữ liệu từ danh sách các vấn đề dự án. Các tham số lọc và điều kiện chọn dòng chưa xác định [?].

Định dạng và trình bày
Báo cáo có các kiểu xem sau:
*   Kanban
*   Tree
*   Form
*   Calendar
*   Graph
*   Pivot
*   Activity

In ấn và xuất dữ liệu
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| Portal | có | - | - | - |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền đọc, ghi, tạo và xóa bản ghi. Người dùng thuộc nhóm Cổng thông tin chỉ có quyền đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người và nhóm:
- Người dùng thuộc nhóm Người quản lý dự án thấy tất cả bản ghi.
- Người dùng thuộc nhóm Người dùng chỉ thấy bản ghi nếu thuộc quyền sở hữu hoặc có quyền theo dõi.
- Người dùng thuộc nhóm Người dùng dự án chỉ thấy bản ghi nếu là người giải quyết, người tạo, người phê duyệt hoặc người giải quyết phê duyệt.
- Người dùng thuộc nhóm Người dùng chỉ có quyền xóa bản ghi do chính họ tạo ra.
- Hệ thống áp dụng quy tắc đa công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Các trường và nút chức năng được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền như gửi tin nhắn và quản lý người theo dõi.

> **Lưu ý:** Quy tắc lọc bản ghi của hệ thống yêu cầu các điều kiện toàn cục phải thỏa mãn đồng thời, trong khi các quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Vấn đề đang giải quyết | Danh sách dòng con của chứng từ | Tác vụ |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_issue.md](../../_tech/du_an_thi_cong/project_issue.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
