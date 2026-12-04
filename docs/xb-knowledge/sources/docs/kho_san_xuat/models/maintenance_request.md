---
title: Yêu cầu Bảo trì
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: maintenance.request
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Yêu cầu Bảo trì

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Yêu cầu bảo trì là chứng từ quản lý các yêu cầu bảo trì.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Đang thực hiện chuyển sang Sẵn sàng cho giai đoạn kế tiếp hoặc Lưu trữ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create Job Order, Create Material Requisition, Job Order, Material Requisition, Lưu thay đổi, Tạo mới
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu Bảo trì: Tạo lệnh công việc từ yêu cầu bảo trì như thế nào?
Cách hỏi khác: Cách tạo Job Order từ yêu cầu bảo trì?
Người dùng nhấn nút Create Job Order khi trạng thái yêu cầu là Create Task [?]. Hệ thống kiểm tra trường Dự án, sau đó tạo mới công việc với các thông tin như Tên, Mô tả, Người thực hiện và Dự án lấy từ dữ liệu của yêu cầu bảo trì. Hệ thống tự động gán công việc vào trường Mã đơn hàng và cập nhật ID của yêu cầu bảo trì vào công việc.
Xem mục Create Job Order.

#### Yêu cầu Bảo trì: Tạo yêu cầu vật tư từ yêu cầu bảo trì như thế nào?
Cách hỏi khác: Cách tạo yêu cầu mua vật tư?
Người dùng nhấn nút Create Material Requisition khi trạng thái yêu cầu là Create Requisition [?]. Hệ thống kiểm tra các thông tin về dòng vật tư, địa điểm đến, nhân viên và phòng ban, sau đó tạo mới chứng từ yêu cầu mua hàng với các thông tin như ngày yêu cầu, phòng ban, nhân viên, công ty, lý do, địa điểm đến, tên và yêu cầu bảo trì.
Xem mục Create Material Requisition.

#### Yêu cầu Bảo trì: Tại sao không thể tạo lệnh công việc?
Cách hỏi khác: Tại sao không tạo được Job Order?
Hệ thống yêu cầu trạng thái của yêu cầu bảo trì phải là Create Task [?]. Nếu không thỏa mãn điều kiện này, hệ thống báo lỗi "Please set Project".
Xem mục Create Job Order.

#### Yêu cầu Bảo trì: Tại sao không thể tạo yêu cầu vật tư?
Cách hỏi khác: Tại sao không tạo được yêu cầu mua vật tư?
Hệ thống yêu cầu trạng thái của yêu cầu bảo trì phải là Create Requisition [?]. Hệ thống yêu cầu chọn đầy đủ các thông tin về dòng vật tư, địa điểm đến, nhân viên và phòng ban của nhân viên.
Xem mục Create Material Requisition.

#### Yêu cầu Bảo trì: Làm thế nào để mở lại một yêu cầu bảo trì đã thực hiện?
Cách hỏi khác: Cách mở lại yêu cầu bảo trì?
Người dùng nhấn nút Reopen Request khi yêu cầu không ở trạng thái Lưu trữ.
Xem mục Mở lại yêu cầu.

#### Yêu cầu Bảo trì: Làm thế nào để hủy một yêu cầu bảo trì?
Cách hỏi khác: Cách hủy yêu cầu bảo trì?
Người dùng nhấn nút Cancel khi yêu cầu đang ở trạng thái Lưu trữ.
Xem mục Hủy yêu cầu.

#### Yêu cầu Bảo trì: Hệ thống tự động điền những thông tin nào khi nhấn nút Create Material Requisition?
Cách hỏi khác: Tạo yêu cầu vật tư tự động lấy gì; Thông tin yêu cầu vật tư
Hệ thống tự lấy ngày yêu cầu từ thời điểm hiện tại, phòng ban từ phòng ban của nhân viên yêu cầu, nhân viên từ nhân viên yêu cầu, công ty từ công ty của người dùng, lý do từ tên thiết bị, địa điểm đến từ địa điểm đến, tên từ tên yêu cầu và yêu cầu bảo trì từ ID yêu cầu bảo trì.
Xem mục Create Material Requisition.

#### Yêu cầu Bảo trì: Hệ thống có tự động tạo chứng từ nào khi tạo yêu cầu bảo trì không?
Cách hỏi khác: Liên kết phân hệ khác; Tạo yêu cầu bảo trì có tạo gì không
Khi tạo hoặc cập nhật Yêu cầu Bảo trì, hệ thống tự động tạo hoặc cập nhật các chứng từ Danh mục kiểm tra thiết bị và Yêu cầu vật tư.
Xem mục Liên kết phân hệ khác.

#### Yêu cầu Bảo trì: Hệ thống lấy thông tin gì cho đơn hàng sửa chữa khi tạo Công việc dự án từ Yêu cầu Bảo trì?
Cách hỏi khác: Tạo công việc dự án lấy thông tin gì
Hệ thống lấy Tên từ Tên của Yêu cầu Bảo trì, Mô tả từ Mô tả của Yêu cầu Bảo trì, Người thực hiện từ Nhân viên yêu cầu và Dự án từ Dự án tùy chỉnh.
Xem mục Liên kết phân hệ khác.

#### Yêu cầu Bảo trì: Hệ thống xử lý như thế nào khi thay đổi Thiết bị trên yêu cầu bảo trì?
Cách hỏi khác: Thay đổi thiết bị thì sao; Cập nhật thiết bị
Hệ thống xóa các dòng trong Danh mục kiểm tra và Vật tư hiện tại, sau đó lấy danh sách kiểm tra và danh sách vật tư từ Thiết bị mới để tạo mới vào yêu cầu bảo trì.
Xem mục Lưu thay đổi.

#### Yêu cầu Bảo trì: Hệ thống tự động tạo bản sao yêu cầu bảo trì khi nào?
Cách hỏi khác: Tự động tạo bản sao; Lặp lại bảo trì
Nếu là loại Bảo trì phòng ngừa và có cấu hình lặp lại, hệ thống tự động tạo bản sao của Yêu cầu Bảo trì với ngày bảo trì mới và giai đoạn mặc định nếu ngày bảo trì tiếp theo chưa quá ngày bảo trì đến hạn.
Xem mục Lưu thay đổi.

#### Yêu cầu Bảo trì: Có thể xóa chứng từ khi đang ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào; Cho phép xóa khi nào
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Maintenance ‣ Maintenance ‣ Maintenance Requests để quản lý các yêu cầu bảo trì.

Các danh mục cần khai báo trước bao gồm:
*   Công ty
*   Danh mục
*   Thiết bị
*   Kỹ thuật viên
*   Giai đoạn
*   Đội ngũ
*   Nhân viên
*   Đề nghị Phê duyệt
*   Lô/Sê-ri
*   Destination Location
*   Joborder Id
*   Material Requisition Employee
*   Project
*   Operation Type
*   Job Order

Hệ thống không có cấu hình tham số cần bật trước khi sử dụng.
Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Đang thực hiện -> Đã bị chặn -> Sẵn sàng cho giai đoạn kế tiếp / Lưu trữ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đang thực hiện | Sẵn sàng cho giai đoạn kế tiếp | Create Task | - | Create Task khác sai |
| Đang thực hiện | Sẵn sàng cho giai đoạn kế tiếp | Create Requisition | - | Create Requisition khác sai |
| Đang thực hiện | Sẵn sàng cho giai đoạn kế tiếp | Job Order | - | Create Task khác đúng |
| Đang thực hiện | Sẵn sàng cho giai đoạn kế tiếp | Material Requisition | - | Create Requisition khác đúng |
| Đang thực hiện | Lưu trữ | Cancel | - | - |
| Không Lưu trữ | Đang thực hiện | Reopen Request | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới yêu cầu bảo trì
1. Truy cập menu Maintenance Requests.
2. Nhấn nút tạo mới để khởi tạo yêu cầu.
3. Nhập các thông tin bắt buộc:
    - Chủ đề
    - Công ty
    - Trạng thái kanban
    - Đội ngũ
4. Hệ thống lưu trữ yêu cầu với trạng thái ban đầu.

### Tạo lệnh công việc
1. Khi trạng thái là Create Task khác sai, nhấn nút Create Job Order.
2. Hệ thống cập nhật trường Create Task và Joborder Id.

### Tạo yêu cầu vật tư
1. Khi trạng thái là Create Requisition khác sai, nhấn nút Create Material Requisition.
2. Hệ thống cập nhật trường Create Requisition.

### Xác nhận lệnh công việc
1. Khi trạng thái là Create Task khác đúng, nhấn nút Job Order.

### Xác nhận yêu cầu vật tư
1. Khi trạng thái là Create Requisition khác đúng, nhấn nút Material Requisition.

### Mở lại yêu cầu
1. Khi yêu cầu không ở trạng thái Lưu trữ, nhấn nút Reopen Request.

### Hủy yêu cầu
1. Khi yêu cầu ở trạng thái Lưu trữ, nhấn nút Cancel.

## Kịch bản minh họa

Kịch bản này mô tả quy trình tạo Công việc dự án khi yêu cầu bảo trì đang ở trạng thái Đang thực hiện.

Số liệu minh họa:
- Tên: Bảo trì máy phát điện
- Mô tả: Thay dầu và kiểm tra bộ lọc
- Người yêu cầu: Nguyễn Văn A
- Dự án: Dự án bảo trì định kỳ 2024

Các bước thực hiện:
1. Người dùng chọn yêu cầu bảo trì đang ở trạng thái Đang thực hiện.
2. Người dùng nhấn nút Create Job Order.
3. Hệ thống kiểm tra trường Dự án.
4. Hệ thống tạo mới Công việc dự án với các thông tin sau:
   - Tên: Bảo trì máy phát điện
   - Mô tả: Thay dầu và kiểm tra mô tả
   - Người thực hiện: Nguyễn Văn A
   - Dự án: Dự án bảo trì định kỳ 2024
   - Đánh dấu là đơn hàng công việc
5. Hệ thống gán công việc vừa tạo vào trường Mã đơn hàng của Yêu cầu Bảo trì.
6. Hệ thống cập nhật ID của Yêu cầu Bảo trì vào công việc.
7. Hệ thống cập nhật trạng thái Yêu cầu Bảo trì thành Đã tạo công việc.
8. Hệ thống điều hướng người dùng đến danh sách Công việc dự án với bộ lọc theo Yêu cầu Bảo trì hiện tại.

Kết quả:
- Hệ thống sinh ra một Công việc dự án mới ở trạng thái Sẵn sàng cho giai đoạn kế tiếp.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các bút toán kế toán hoặc phiếu kho liên quan đến việc tạo Công việc dự án chưa xác định [?].

### Tạo Yêu cầu mua vật tư từ Y yêu cầu Bảo trì

Kịch bản này mô tả quy trình tạo Yêu cầu mua vật tư khi yêu cầu bảo trì đang ở trạng thái Đang thực hiện.

Số liệu minh họa:
- Tên thiết bị: Máy nén khí A1
- Nhân viên yêu cầu: Trần Thị B
- Kho đến: Kho vật tư phụ tùng
- Danh sách vật tư: Lọc dầu (Số lượng: 2, Đơn vị tính: Cái)

Các bước thực hiện:
1. Người dùng chọn yêu cầu bảo trì đang ở trạng thái Đang thực hiện.
2. Người dùng nhấn nút Create Material Requisition.
3. Hệ thống kiểm tra các trường: dòng vật tư, địa điểm đến, nhân viên và phòng ban của nhân viên.
4. Hệ thống xác định tên yêu cầu từ tên thiết bị.
5. Hệ thống tạo mới chứng từ Yêu cầu mua vật tư với các thông tin sau:
   - Ngày yêu cầu: [Thời điểm hiện tại]
   - Phòng ban: [Phòng ban của nhân viên yêu cầu]
   - Nhân viên: Trần Thị B
   - Công ty: [Công ty của người dùng hiện tại]
   - Lý do: Máy nén khí A1
   - Kho đến: Kho vật tư phụ tùng
   - Tên: Máy nén khí A1
   - Yêu cầu bảo trì: Liên kết với yêu cầu bảo trì hiện tại
6. Hệ thống tạo các dòng yêu cầu mua hàng từ danh sách vật tư đã chọn với thông tin: sản phẩm, số lượng, đơn vị tính, mô tả và loại yêu cầu nội bộ.

Kết quả:
- Hệ thống thay đổi giá trị Create Requisition.
- Hệ thống sinh chứng từ yêu cầu mua hàng ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các bút toán kế toán hoặc phiếu kho liên quan đến việc tạo Yêu cầu mua vật tư chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (42 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Chủ đề | Subjects | Nhập tiêu đề của yêu cầu bảo trì. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty quản lý yêu cầu. | Chuẩn Odoo |
| Mô tả | Description | Mô tả chi tiết nội dung yêu cầu bảo trì. | Chuẩn Odoo |
| Ngày yêu cầu | Request Date | Ngày gửi yêu cầu bảo trì. | Chuẩn Odoo |
| Được tạo bởi người dùng | Created by User | Người dùng tạo yêu cầu. | Chuẩn Odoo |
| Danh mục | Category | Chọn danh mục thiết bị bảo trì. | Chuẩn Odoo |
| Thiết bị | Equipment | Chọn thiết bị cần bảo trì. | Chuẩn Odoo |
| Kỹ thuật viên | Technician | Chỉ định kỹ thuật viên phụ trách. | Chuẩn Odoo |
| Giai đoạn | Stage | Chọn giai đoạn xử lý yêu cầu. | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | Chọn mức độ ưu tiên của yêu cầu. | Chuẩn Odoo |
| Mã màu | Color Index | - | Chuẩn Odoo |
| Ngày đóng | Close Date | Ngày hoàn tất bảo trì. | Chuẩn Odoo |
| Trạng thái kanban | Kanban State | - | Chuẩn Odoo |
| Lưu trữ | Archive | Ẩn yêu cầu bảo trì mà không xóa. | Chuẩn Odoo |
| Kiểu bảo dưỡng | Maintenance Type | Chọn kiểu bảo dưỡng. | Chuẩn Odoo |
| Ngày đã lên lịch | Scheduled Date | Ngày lên lịch bảo trì cho đội kỹ thuật. | Chuẩn Odoo |
| Đội ngũ | Team | Chọn đội bảo dưỡng phụ trách. | Chuẩn Odoo |
| Thời hạn | Duration | Thời gian thực hiện bảo trì tính bằng giờ. | Chuẩn Odoo |
| Yêu cầu đã hoàn thành | Done | - | Chuẩn Odoo |
| Hướng dẫn | Instruction | Chọn loại hướng dẫn. | Chuẩn Odoo |
| PDF | PDF | Đính kèm tệp PDF hướng dẫn. | Chuẩn Odoo |
| Google Slide | Google Slide | Dán đường dẫn Google Slide hướng dẫn. | Chuẩn Odoo |
| Văn bản | Text | Nhập nội dung hướng dẫn bằng văn bản. | Chuẩn Odoo |
| Lặp lại | Recurrent | Đánh dấu yêu cầu bảo trì lặp lại. | Chuẩn Odoo |
| Lặp lại mỗi | Repeat Every | Số lần lặp lại định kỳ. | Chuẩn Odoo |
| Đơn vị tính lặp lại | Repeat Unit | Chọn đơn vị tính cho việc lặp lại. | Chuẩn Odoo |
| Cho đến | Until | Chọn loại hình lặp lại. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Ngày kết thúc chu kỳ lặp lại. | Chuẩn Odoo |
| Nhân viên | Employee | Chọn nhân viên liên quan. | Chuẩn Odoo |
| Đề nghị Phê duyệt | Approval Request | - | Tùy chỉnh Xboss |
| Lô/Sê-ri | Lot/Serial | Chọn lô hoặc số sê-ri. | Tùy chỉnh Xboss |
| Maintenance Request Material | Maintenance Request Material | - | Tùy chỉnh Xboss |
| Material Equipment Checklist | Material Equipment Checklist | - | Tùy chỉnh Xboss |
| Destination Location | Destination Location | - | Tùy chỉnh Xboss |
| Joborder Id | Joborder Id | - | Tùy chỉnh Xboss |
| Material Requisition Employee | Material Requisition Employee | - | Tùy chỉnh Xboss |
| Create Task | Create Task | - | Tùy chỉnh Xboss |
| Create Requisition | Create Requisition | - | Tùy chỉnh Xboss |
| Project | Project | - | Tùy chỉnh Xboss |
| Operation Type | Operation Type | - | Tùy chỉnh Xboss |
| Job Order | Job Order | Chọn công việc dự án liên quan. | Tùy chỉnh Xboss |
| Job Order | Job Order | Chọn công việc dự án liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Chủ đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Ngày yêu cầu | Người dùng nhập | mặc định fields.Date.context_today | - | Khóa khi luôn khóa trên một số màn hình |
| Được tạo bởi người dùng | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên (có lưu) | - | Luôn sửa được |
| Danh mục | Tự lấy | lấy từ Thiết bị ; mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thiết bị | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Kỹ thuật viên | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Công ty, Thiết bị  (có lưu) | - | Luôn sửa được |
| Giai đoạn | Người dùng nhập | mặc định _default_stage | - | Luôn sửa được |
| Mức độ ưu tiên | Người dùng nhập | - | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đóng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái kanban | Người dùng nhập | mặc định Đang thực hiện | Luôn bắt buộc | Luôn sửa được |
| Lưu trữ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Kiểu bảo dưỡng | Người dùng nhập | mặc định Khắc phục | - | Luôn sửa được |
| Ngày đã lên lịch | Người dùng nhập | - | - | Luôn sửa được |
| Đội ngũ | Tự tính | mặc định _get_default_team_id; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Công ty, Thiết bị  (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Thời hạn | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu đã hoàn thành | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Hướng dẫn | Người dùng nhập | mặc định Văn bản | - | Luôn sửa được |
| PDF | Người dùng nhập | - | Khi Hướng dẫn là PDF | Luôn sửa được |
| Google Slide | Người dùng nhập | - | Khi Hướng dẫn là Google Slide | Luôn sửa được |
| Văn bản | Người dùng nhập | - | - | Luôn sửa được |
| Lặp lại | Tự tính | tự tính từ Kiểu bảo dưỡng (có lưu) | - | Luôn sửa được |
| Lặp lại mỗi | Người dùng nhập | mặc định 1 | Khi Lặp lại | Luôn sửa được |
| Đơn vị tính lặp lại | Người dùng nhập | mặc định Tuần | Khi Lặp lại | Luôn sửa được |
| Cho đến | Người dùng nhập | mặc định Mãi mãi | Khi Lặp lại | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | Khi Cho đến là Cho đến | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định _default_employee_get | - | Luôn sửa được |
| Đề nghị Phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Lô/Sê-ri | Tự lấy | lấy từ Thiết bị | - | Luôn sửa được |
| Maintenance Request Material | Người dùng nhập | - | - | Luôn sửa được |
| Material Equipment Checklist | Người dùng nhập | - | - | Luôn sửa được |
| Destination Location | Người dùng nhập | - | - | Luôn sửa được |
| Joborder Id | Người dùng nhập | - | - | Luôn sửa được |
| Material Requisition Employee | Người dùng nhập | - | - | Luôn sửa được |
| Create Task | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Create Requisition | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Project | Người dùng nhập | - | - | Luôn sửa được |
| Operation Type | Người dùng nhập | mặc định _get_picking_in | Luôn bắt buộc | Luôn sửa được |
| Job Order | Người dùng nhập | - | - | Luôn sửa được |
| Job Order | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Mức độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Rất thấp | - |
| Thấp | - |
| Bình thường | - |
| Cao | - |

Giá trị của Trạng thái kanban:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đang thực hiện | - |
| Đã bị chặn | - |
| Sẵn sàng cho giai đoạn kế tiếp | - |

Giá trị của Kiểu bảo dưỡng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khắc phục | - |
| Phòng ngừa | - |

Giá trị của Hướng dẫn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| PDF | - |
| Google Slide | - |
| Văn bản | - |

Giá trị của Đơn vị tính lặp lại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | - |
| Tuần | - |
| Tháng | - |
| Năm | - |

Giá trị của Cho đến:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mãi mãi | - |
| Cho đến | - |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]
- Ngày yêu cầu: mặc định fields.Date.context_today
- Được tạo bởi người dùng: mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên (có lưu)
- Danh mục: lấy từ Thiết bị ; mặc định theo màn hình hoặc nút mở chứng từ
- Giai đoạn: mặc định _default_stage
- Trạng thái kanban: mặc định Đang thực hiện
- Lưu trữ: mặc định False
- Kiểu bảo dưỡng: mặc định Khắc phục
- Đội ngũ: mặc định _get_default_team_id; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Công ty, Thiết bị  (có lưu)
- Hướng dẫn: mặc định Văn bản
- Lặp lại mỗi: mặc định 1
- Đơn vị tính lặp lại: mặc định Tuần
- Cho đến: mặc định Mãi mãi
- Nhân viên: mặc định _default_employee_get
- Create Task: mặc định False
- Create Requisition: mặc định False
- Operation Type: mặc định _get_picking_in
- Kỹ thuật viên: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Công ty, Thiết bị  (có lưu)
- Thiết bị : mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Được tạo bởi người dùng, Đội ngũ, Kỹ thuật viên, Lặp lại

Khi bấm nút:
- Create Job Order: ghi Create Task, Joborder Id
- Create Material Requisition: ghi Create Requisition

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Cancel | ẩn khi Lưu trữ | - | Chuẩn Odoo | có |
| Reopen Request | ẩn khi không Lưu trữ | - | Chuẩn Odoo | có |
| Create Job Order | ẩn khi Create Task khác sai | - | Tùy chỉnh Xboss | có |
| Create Material Requisition | ẩn khi Create Requisition khác sai | - | Tùy chỉnh Xboss | có |
| Job Order | ẩn khi Create Task khác đúng | - | Tùy chỉnh Xboss | có |
| Material Requisition | ẩn khi Create Requisition khác đúng | - | Tùy chỉnh Xboss | có |

#### Create Job Order
- Kích hoạt: nút Create Job Order trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đang thực hiện. Thiếu thì hệ thống báo "Please set Project"
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Dự án.
  2. Hệ thống tạo mới công việc với các thông tin:
     - Tên lấy từ Tên
     - Mô tả lấy từ Mô tả
     - Người thực hiện lấy từ Người yêu cầu
     - Dự án lấy từ Dự án
     - Đánh dấu là đơn hàng công việc
  3. Hệ thống gán công việc vừa tạo vào trường Mã đơn hàng của Yêu cầu Bảo trì.
  4. Hệ thống cập nhật ID của Yêu cầu Bảo trì vào công việc.
  5. Hệ thống đánh dấu Yêu cầu Bảo trì là đã có công việc.
  6. Hệ thống mở giao diện danh sách đơn hàng công việc với bộ lọc theo Yêu cầu Bảo trì hiện tại.
- Dữ liệu tự lấy: Tên lấy từ Tên; Mô tả lấy từ Mô tả; Người thực hiện lấy từ Người yêu cầu; Dự án lấy từ Dự án
- Kết quả: Tạo mới công việc; sinh công việc ở trạng thái Sẵn sàng cho giai đoạn kế tiếp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: mở giao diện danh sách đơn hàng công việc
- Hoàn tác: không hoàn tác được

#### Create Material Requisition
- Kích hoạt: nút Create Material Requisition trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đang thực hiện. Thiếu thì hệ thống báo "Select Material Lines.", "Select Destination Location.", "Select Employee.", "Select Department on Employee."
- Các bước xử lý:
  1. Kiểm tra dòng vật tư, địa điểm đến, nhân viên và phòng ban của nhân viên.
  2. Xác định tên yêu cầu từ tên thiết bị.
  3. Tạo chứng từ yêu cầu mua hàng với các thông tin: ngày yêu cầu, phòng ban, nhân viên, công ty, lý do, địa điểm đến, tên, yêu cầu bảo trì và các trường tùy chỉnh.
  4. Tạo các dòng yêu cầu mua hàng từ danh sách vật tư đã chọn với thông tin: sản phẩm, số lượng, đơn vị tính, mô tả và loại yêu cầu nội bộ.
- Dữ liệu tự lấy: ngày yêu cầu lấy từ thời điểm hiện tại; phòng ban lấy từ phòng ban của nhân viên; nhân viên lấy từ nhân viên yêu cầu; công ty lấy từ công ty của người dùng; lý do lấy từ tên thiết bị; địa điểm đến lấy từ địa điểm đến; tên lấy từ tên yêu cầu; yêu cầu bảo trì lấy từ ID yêu cầu bảo trì; các trường tùy chỉnh lấy từ các trường tương ứng.
- Kết quả: Create Requisition thay đổi giá trị; sinh chứng từ yêu cầu mua hàng ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Job Order
- Kích hoạt: nút Job Order trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Create Task khác đúng
- Các bước xử lý:
  1. Hệ thống lọc danh sách các tác vụ có ID liên kết với Yêu cầu Bảo trì hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Material Requisition
- Kích hoạt: nút Material Requisition trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách yêu cầu mua hàng có mã định danh liên kết với yêu cầu bảo trì hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Nếu thay đổi Thiết bị:
     - Xóa các dòng trong Danh mục kiểm tra và Vật tư hiện tại của Yêu cầu Bảo trì.
     - Lấy danh sách kiểm tra từ Thiết bị mới và tạo mới vào Danh mục kiểm tra của Yêu cầu Bảo trì.
     - Lấy danh sách vật tư từ Thiết bị mới và tạo mới vào Vật tư của Yêu cầu Bảo trì (nếu mô tả không trống).
  2. Thiết lập lại trạng thái Kanban thành Đang thực hiện nếu có thay đổi về Giai đoạn.
  3. Nếu là loại Bảo trì phòng ngừa và có cấu hình lặp lại:
     - Xác định ngày bảo trì tiếp theo dựa trên đơn vị lặp lại và khoảng cách lặp lại.
     - Nếu loại lặp lại là mãi mãi hoặc ngày bảo trì tiếp theo chưa quá ngày bảo trì đến hạn, hệ thống tự động tạo bản sao của Yêu cầu Bảo trì với ngày bảo trì mới và giai đoạn mặc định.
  4. Nếu có thay đổi về Nhân viên: Đăng ký theo dõi cho người dùng của Nhân viên đó.
  5. Nếu có thay đổi về Giai đoạn:
     - Cập nhật ngày đóng cho các yêu cầu thuộc giai đoạn Đã hoàn thành.
     - Xóa ngày đóng cho các yêu cầu chưa thuộc giai đoạn Đã hoàn thành.
     - Gửi phản hồi hoạt động cho các yêu cầu thuộc giai đoạn Đã hoàn thành.
     - Cập nhật hoạt động cho các yêu cầu chưa thuộc giai đoạn Đã hoàn thành.
  6. Nếu có thay đổi về Ngày bảo trì hoặc Thiết bị:
     - Cập nhật hoạt động bảo trì.
     - Nếu cần hoạt động mới, hệ thống sẽ xóa hoạt động cũ và tạo hoạt động mới.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái Đang thực hiện; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động, gửi phản hồi hoạt động, đăng ký theo dõi
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống tạo mới Yêu cầu Bảo trì
  2. Hệ thống thêm người theo dõi cho yêu cầu bảo trì nếu có thông tin người sở hữu hoặc người dùng
  3. Hệ thống gán Đội ngũ cho yêu cầu bảo trì dựa trên Đội ngũ của Thiết bị nếu yêu cầu có Thiết bị nhưng chưa có Đội ngũ
  4. Hệ thống thiết lập Ngày đóng là ngày hiện tại nếu yêu cầu đang ở giai đoạn hoàn thành nhưng chưa có Ngày đóng
  5. Hệ thống xóa Ngày đóng nếu yêu cầu không ở giai đoạn hoàn thành nhưng đã có Ngày đóng
  6. Hệ thống cập nhật hoạt động cho yêu cầu bảo trì
  7. Hệ thống đăng ký nhận thông báo cho người dùng nếu có thông tin nhân viên
  8. Nếu yêu cầu có Thiết bị, hệ thống thực hiện các bước sau:
     - Tạo các bản ghi Danh mục kiểm tra từ Danh mục kiểm tra của Thiết bị
     - Tạo các bản ghi Vật tư từ Vật tư của Thiết bị với mô tả là tên sản phẩm
- Dữ liệu tự lấy: Đội ngũ lấy từ Thiết bị; Ngày đóng lấy từ ngày hiện tại
- Kết quả: Yêu cầu Bảo trì ở trạng thái Đang thực hiện; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Reopen Request
- Kích hoạt: nút Reopen Request trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đã bị chặn
- Các bước xử lý:
  1. Hệ thống tìm kiếm giai đoạn đầu tiên trong danh sách giai đoạn bảo trì dựa trên thứ tự tăng dần.
  2. Hệ thống cập nhật trạng thái lưu trữ của yêu cầu về trạng thái không lưu trữ.
  3. Hệ thống cập nhật giai đoạn của yêu cầu thành giai đoạn đầu tiên tìm được.
  4. Hệ thống xóa các bản ghi trong danh sách kiểm tra thiết bị và danh sách vật tư của yêu cầu.
  5. Hệ thống tạo mới các bản ghi kiểm tra thiết bị từ danh sách kiểm tra thiết bị của thiết bị được chọn.
  6. Hệ thống tạo mới các bản ghi vật tư từ danh sách vật tư của thiết bị được chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái Đang thực hiện; sinh chứng từ ở trạng thái Sẵn sàng cho giai đoạn kế tiếp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Yêu cầu Bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trường Lưu trữ thành đúng
  2. Hệ thống cập nhật trường Bảo trì định kỳ thành sai
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái chuyển sang Đã bị chặn; sinh chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create Job Order | "Please set Project" | [?] |
| Bấm nút Create Material Requisition | "Select Material Lines." | [?] |
| Bấm nút Create Material Requisition | "Select Destination Location." | [?] |
| Bấm nút Create Material Requisition | "Select Employee." | [?] |
| Bấm nút Create Material Requisition | "Select Department on Employee." | [?] |
| Lưu thay đổi Lặp lại mỗi | "Repeat Interval cannot be less than 1." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Đang thực hiện | Đã bị chặn | Sẵn sàng cho giai đoạn kế tiếp |
| :--- | :--- | :--- | :--- |
| Công ty | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Ngày yêu cầu | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Danh mục | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày đóng | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Đề nghị Phê duyệt | Không sửa tay | Không sửa tay | Không sửa tay |
| Job Order | Không sửa tay | Không sửa tay | Không sửa tay |

Chi tiết thêm/xóa:
- Hệ thống kiểm tra khoảng thời gian lặp lại. Nếu khoảng thời gian lặp lại nhỏ hơn 1, hệ thống báo lỗi: Repeat Interval cannot be less than 1. [Code]

Xóa chứng từ:
- Hệ thống cho phép xóa chứng từ ở trạng thái Đang thực hiện. [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động (Server Action) hoặc gửi email tự động cho yêu cầu bảo trì.

Hệ thống không có các việc cần làm (To-do) tự động.

Hệ thống ghi vết thay đổi cho các trường sau khi có tác động:
* Ngày yêu cầu
* Kỹ thuật viên
* Giai đoạn
* Trạng thái kanban

Hệ thống thực hiện các tác động phụ khi cập nhật hoặc chỉnh sửa bản ghi:
* Cập nhật hoặc xóa phản hồi hoạt động
* Cập nhật hoặc xóa lịch trình hoạt động

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi tạo hoặc cập nhật Yêu cầu Bảo trì, hệ thống tự động tạo hoặc cập nhật các chứng từ sau:
*   Danh mục kiểm tra thiết bị
*   Yêu cầu vật tư

Khi thực hiện tạo Công việc dự án từ Yêu cầu Bảo trì, hệ thống kiểm tra các điều kiện sau:
*   Phải chọn Dự án tùy chỉnh.
*   Hệ thống tạo mới Công việc dự án với các thông tin:
    *   Tên: Lấy từ Tên của Yêu cầu Bảo trì.
    *   Mô tả: Lấy từ Mô tả của Yêu cầu Bảo trì.
    *   Người thực hiện: Lấy từ Nhân viên yêu cầu.
    *   Đơn hàng sửa chữa tùy chỉnh là đơn hàng sản xuất: Được thiết lập là đúng.
    *   Dự án: Lấy từ Dự án tùy chỉnh.
*   Hệ thống gán Đơn hàng sửa chữa cho Yêu cầu Bảo trì.
*   Hệ thống cập nhật Yêu cầu bảo trì trên Công việc dự án.
*   Hệ thống thiết lập trạng thái Đã tạo công việc trên Yêu cầu Bảo trì.
*   Hệ thống điều hướng người dùng đến giao diện danh sách Công việc dự án với bộ lọc Yêu cầu bảo trì là ID của Yêu cầu Bảo trì hiện tại.

Khi thực hiện tạo Yêu cầu mua vật tư từ Yêu cầu Bảo trì, hệ thống kiểm tra các điều kiện sau:
*   Phải chọn Danh sách vật tư.
*   Phải chọn Kho đến.
*   Phải chọn Nhân viên yêu cầu.
*   Phải chọn Bộ phận trên Nhân viên yêu cầu.
*   Hệ thống tạo mới Yêu cầu mua vật tư với các thông tin:
    *   Ngày yêu cầu: Lấy thời điểm hiện tại.
    *   Bộ phận: Lấy từ Bộ phận của Nhân viên yêu cầu.
    *   Nhân viên: Lấy từ Nhân viên yêu cầu.
    *   Công ty: Lấy từ công ty của người dùng hiện tại.
    *   Lý do: Lấy từ Tên thiết bị (nếu không có mô tả).
    *   Kho đến: Lấy từ Kho đến.
    *   Tên: Lấy từ Tên của Yêu cầu Bảo trì.
    *   Yêu cầu bảo trì: Liên kết với Yêu cầu Bảo trì hiện tại.
    *   Đơn hàng sửa chữa tùy chỉnh: Liên kết với Đơn hàng sửa chữa (nếu có).
    *   Loại phiếu xuất nhập: Liên kết với Loại phiếu xuất nhập (nếu có).

> **Lưu ý:** Các bút toán kế toán hoặc phiếu kho liên quan đến việc tạo **Yêu cầu mua vật tự** hoặc **Công việc dự án** chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Print Maintenance Request

Vị trí mở báo cáo
Người dùng mở báo cáo từ danh sách Yêu cầu Bảo trì.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ danh sách Yêu cầu Bảo trì.

Định dạng
PDF.

Khổ giấy
Chưa xác định [?].

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa yêu cầu bảo trì. Quy tắc lọc áp dụng cho mọi người đảm bảo người dùng chỉ thấy các yêu cầu bảo trì thuộc sở hữu của chính họ hoặc có liên quan đến đối tác của họ. Quản trị viên yêu cầu bảo trì có quyền truy cập toàn bộ bản ghi. Hệ thống áp dụng quy tắc đa công ty dựa trên trường công ty để lọc dữ liệu theo công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng chạy với quyền hệ thống để vượt phân quyền [?]. Vai trò quản trị viên yêu cầu bảo trì có quyền xem toàn bộ dữ liệu. Vai trò người dùng cơ bản chỉ xem được dữ liệu cá nhân.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Maintenance Request Material | Danh sách dòng con của chứng từ | - |
| Material Equipment Checklist | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-017 | Trường Lot/Serial không hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy thông tin lô hàng trên yêu cầu bảo trì. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên vì trường này chỉ dùng để lưu trữ dữ liệu liên quan đến thiết bị. |
| HT-KHO-018 | Trường Mã đơn hàng chưa xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên. |
| HT-KHO-019 | Trường Loại hình lấy hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc các view chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/maintenance_request.md](../../_tech/kho_san_xuat/maintenance_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
