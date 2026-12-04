---
title: Phiếu hỗ trợ
linh_vuc: -
loai: chung_tu
model: helpdesk.ticket
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Phiếu hỗ trợ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý đánh giá và phiếu hỗ trợ
- [Ai thao tác](#phân-quyền): Người dùng có quyền đánh giá hỗ trợ
- [Quy trình](#quy-trình): Nháp đến Xám, Xanh lá, Đỏ
- [Trường và công thức chính](#công-thức-tính): Ngày giao, Thời lượng chờ Phân công, Ngày đóng, Email được Định dạng, Kanban State Label, Thời lượng đã Xử lý, SLAs, Trạng thái SLA
- [Nút chính](#nút-bấm-và-chức-năng): Xem tất cả đánh giá, Tạo mới Phiếu hỗ trợ
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Loại yêu cầu, Đội hỗ trợ; Lưu thay đổi Giai đoạn
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phiếu hỗ trợ: Làm thế nào để tạo mới một phiếu hỗ trợ?
Cách hỏi khác: Cách tạo phiếu hỗ trợ mới; Tạo phiếu hỗ trợ mới
Xem mục Tạo mới Phiếu hỗ trợ.
Truy cập menu My Tickets hoặc All Tickets, chọn tạo mới Phiếu hỗ trợ. Nhập các thông tin bắt buộc gồm Tiêu đề, Loại yêu cầu và Đội hỗ trợ, sau đó nhấn lưu để tạo phiếu.

#### Phiếu hỗ trợ: Hệ thống tự động tính toán Thời lượng chờ Phân công như thế nào?
Cách hỏi khác: Cách tính thời gian chờ phân công; Thời lượng chờ Phân công tính thế nào
Xem mục Thời lượng chờ Phân công.
Hệ thống tính bằng cách lấy Ngày giao trừ đi Ngày tạo. Đơn vị tính là Giờ. Nếu không có Ngày giao, giá trị bằng 0.0. Ví dụ: Nếu yêu cầu được tạo vào lúc 08:00 ngày 01/01 và được phân công vào lúc 10:00 ngày 01/01, Thời lượng chờ Phân công là 2 giờ. (Số liệu minh họa)

#### Phiếu hỗ trợ: Hệ thống tự động tính toán Thời lượng đã Xử lý như thế nào?
Cách hỏi khác: Cách tính thời gian xử lý; Thời lượng đã Xử lý tính thế nào
Xem mục Thời lượng đã Xử lý.
Hệ thống tính bằng cách lấy Ngày đóng trừ đi Ngày giao. Đơn vị tính là Giờ. Nếu không có Ngày giao hoặc không có Ngày đóng, giá trị bằng 0.0. Ví dụ: Nếu yêu cầu được phân công vào lúc 08:00 ngày 01/01 và đóng vào lúc 10:00 ngày 01/01, Thời lượng đã Xử lý là 2 giờ. (Số liệu minh họa)

#### Phiếu hỗ trợ: Tại sao không thể thay đổi trạng thái sang Hủy?
Cách hỏi khác: Tại sao không cho hủy phiếu?; Lỗi không cho đổi trạng thái sang Hủy
Chưa xác định [?]
Xem mục Các trường.

#### Phiếu hỗ trợ: Tại sao hệ thống báo lỗi khi thay đổi Loại yêu cầu hoặc Đội hỗ trợ?
Cách hỏi khác: Lỗi không cho đổi loại yêu cầu; Lỗi đổi đội hỗ trợ
Chưa xác định [?]
Xem mục Các trường.

#### Phiếu hỗ trợ: Thời lượng đã Xử lý được tính như thế nào?
Cách hỏi khác: Cách tính thời lượng xử lý; Công thức tính thời lượng xử lý
Thời lượng đã Xử lý được tính bằng cách lấy Ngày đóng trừ đi Ngày giao. Đơn vị tính là Giờ và tính cả ngày đầu và ngày cuối. Nếu không có Ngày giao hoặc không có Ngày đóng, giá trị sẽ bằng 0.0. Ví dụ: Nếu yêu cầu được phân công vào lúc 08:00 ngày 01/01 và đóng vào lúc 10:00 ngày 01/01, Thời lượng đã Xử lý là 2 giờ. (Số liệu minh họa)
Xem mục Công thức tính

#### Phiếu hỗ trợ: Trường Email được lấy từ đâu?
Cách hỏi khác: Email lấy từ đâu; Nguồn dữ liệu trường Email
Hệ thống tự động lấy địa chỉ email từ trường Email của đối tác tương ứng khi có dữ liệu tại trường Người yêu cầu.
Xem mục Công thức tính

#### Phiếu hỗ trợ: Các trường Xếp hạng hiển thị công khai, Đánh giá của khách hàng, Tần suất xếp hạng lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu đánh giá khách hàng; Các trường xếp hạng lấy từ đâu
Các trường này lấy giá trị từ cấu hình của Đội hỗ trợ.
Xem mục Công thức tính

#### Phiếu hỗ trợ: Khi tạo mới, các trường Giai đoạn, Người phụ trách, Phòng ban và Số điện thoại được tự động điền như thế nào?
Cách hỏi khác: Cách tự động điền thông tin khi tạo mới; Các trường tự động lấy khi tạo phiếu
Giai đoạn lấy từ danh sách giai đoạn của nhóm hỗ trợ. Người phụ trách lấy từ người phụ trách mặc định của nhóm hỗ trợ. Phòng ban lấy từ phòng ban của người tạo. Số điện thoại lấy từ đối tác hoặc người tạo.
Xem mục Nút bấm và chức năng

#### Phiếu hỗ trợ: Ai có quyền xóa phiếu hỗ trợ?
Cách hỏi khác: Quyền xóa phiếu hỗ trợ; Ai được xóa phiếu
Người dùng hệ thống có quyền xóa nhưng bị giới hạn bởi quy tắc lọc chỉ cho phép xóa bản ghi do chính họ tạo ra. Nhóm quản trị hỗ trợ có quyền xem toàn bộ yêu cầu hỗ trợ.
Xem mục Phân quyền

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Helpdesk ‣ Tickets ‣ My Tickets hoặc Helpdesk ‣ Tickets ‣ All Tickets.

Các danh mục cần khai báo trước:
* Loại yêu cầu
* Phân công cho
* Đội hỗ trợ
* Người yêu cầu
* Giai đoạn
* Công ty
* Phòng ban yêu cầu

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Xám / Xanh lá / Đỏ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | Xám | - | - | - |
| - | Xanh lá | - | - | - |
| - | Đỏ | - | - | - |

Các bước chính của chức năng:
1. Xem tất cả đánh giá: Người dùng có quyền đánh giá hỗ trợ có thể xem danh sách tất cả đánh giá.
2. Trạng thái hiển thị:
- Xám: Trạng thái bình thường.
- Xanh lá: Trạng thái hoàn tất.
- Đỏ: Trạng thái bị chặn.

Chưa xác định [?] các điều kiện chuyển đổi trạng thái và người thực hiện hành động.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xem danh sách đánh giá
1. Truy cập menu My Tickets hoặc All Tickets.
2. Nhấn nút Xem tất cả đánh giá.
3. Hệ thống hiển thị danh sách các đánh giá dựa trên điều kiện hiển thị trên màn hình.

### Tạo mới Phiếu hỗ trợ
1. Truy cập menu My Tickets hoặc All Tickets.
2. Chọn tạo mới Phiếu hỗ trợ.
3. Nhập các thông tin bắt buộc:
   - Tiêu đề
   - Loại yêu cầu
   - Đội hỗ trợ
4. Nhấn lưu để tạo phiếu.

## Kịch bản minh họa

Người dùng tạo mới một Phiếu hỗ trợ để yêu cầu hỗ trợ kỹ thuật.

1. Hệ thống tự động thiết lập giai đoạn đầu tiên và chỉ định người tạo làm người thực hiện.
2. Hệ thống xác định danh sách nhóm hỗ trợ từ dữ liệu đầu vào.
3. Hệ thống kiểm tra giai đoạn của phiếu hỗ trợ; nếu không có giai đoạn, hệ thống lấy giai đoạn đầu tiên của nhóm hỗ trợ.
4. Hệ thống kiểm tra người phụ trách; nếu không có người phụ trách, hệ thống lấy người phụ trách mặc định của nhóm hỗ trợ.
5. Hệ thống kiểm tra phòng ban của người tạo; nếu không có phòng ban trên phiếu, hệ thống lấy phòng ban của người tạo.
6. Hệ thống kiểm tra số điện thoại; nếu có đối tác nhưng không có số điện thoại, hệ thống lấy số điện thoại của đối tác hoặc số điện thoại di động của người tạo.
7. Hệ thống thực hiện tạo phiếu hỗ trợ.
8. Hệ thống thêm người theo dõi cho phiếu hỗ các hỗ trợ.
9. Hệ thống kiểm tra trường gửi thông báo qua email; nếu có, hệ thống tìm kiếm các địa chỉ email từ trường người theo dõi qua email và đăng ký nhận thông báo cho các địa chỉ này.

Kết quả:
*   Hệ thống sinh ra Phiếu hỗ trợ ở trạng thái Xám.
*   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
*   Hệ thống gửi email thông báo (nếu có cấu hình).

Số liệu minh họa:
*   Người tạo thuộc phòng ban Kỹ thuật.
*   Nhóm hỗ trợ có người phụ trách mặc định là Nhân viên A.
*   Đối tác có số điện thoại 0123456789.
*   Phiếu hỗ trợ được tạo với các thông tin trên và hệ thống tự động điền phòng ban Kỹ thuật, người phụ trách Nhân viên A và số điện thoại 0123456789.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (41 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề | Subject | Tiêu đề | Tùy chỉnh Xboss |
| Gợi ý mô tả | Description Hint | Gợi ý mô tả | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết yêu cầu hỗ trợ của khách hàng. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Đang hoạt động | Tùy chỉnh Xboss |
| Trình tự | Sequence | Thứ tự hiển thị danh sách yêu cầu. | Tùy chỉnh Xboss |
| Các loại phiếu được hỗ trợ | Allowed Type Ids | Các loại phiếu được hỗ trợ | Tùy chỉnh Xboss |
| Loại yêu cầu | Ticket Type | Phân loại loại yêu cầu hỗ trợ. | Tùy chỉnh Xboss |
| Đính kèm | Attachments | Các tệp đính kèm của yêu cầu. | Tùy chỉnh Xboss |
| Thẻ phân loại | Tags | Các thẻ phân loại yêu cầu. | Tùy chỉnh Xboss |
| Phân công cho | Assigned To | Người chịu trách nhiệm xử lý yêu cầu. | Tùy chỉnh Xboss |
| Đội hỗ trợ | Helpdesk Team | Đội hỗ trợ xử lý yêu cầu. | Tùy chỉnh Xboss |
| Độ ưu tiên | Priority | Mức độ ưu tiên của yêu cầu. | Tùy chỉnh Xboss |
| Người yêu cầu | Partner | Người yêu cầu hoặc liên hệ. | Tùy chỉnh Xboss |
| Email | Email | Địa chỉ email của người yêu cầu. | Tùy chỉnh Xboss |
| Email được Định dạng | Formatted Email | Địa chỉ email được định dạng. | Tùy chỉnh Xboss |
| Tên liên lạc | Contact Name | Tên của người liên lạc. | Tùy chỉnh Xboss |
| Gửi email thông báo | Send Notification Email | Gửi email thông báo khi thay đổi giai đoạn. | Tùy chỉnh Xboss |
| Giai đoạn | Stage | Giai đoạn xử lý yêu cầu. | Tùy chỉnh Xboss |
| Trạng thái kanban | Kanban State | Trạng thái trên bảng Kanban. | Tùy chỉnh Xboss |
| Ngày giao | Assign Date | Thời điểm yêu cầu được giao cho nhân viên. | Tùy chỉnh Xboss |
| Ngày đóng | Close Date | Thời điểm yêu cầu được đóng. | Tùy chỉnh Xboss |
| Thời lượng chờ Phân công | Assigning Duration | Thời gian chờ từ lúc tạo đến khi giao. | Tùy chỉnh Xboss |
| Thời lượng đã Xử lý | Resolving Duration | Thời gian xử lý từ khi giao đến khi đóng. | Tùy chỉnh Xboss |
| Vòng đời của Yêu cầu Hỗ trợ | Ticket Life | Tổng thời gian vòng đời yêu cầu. | Tùy chỉnh Xboss |
| Chỉ số màu | Color Index | Chỉ số màu sắc hiển thị. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý yêu cầu. | Tùy chỉnh Xboss |
| Đánh giá của khách hàng | Customer Ratings | Phương thức nhận phản hồi của khách hàng. | Tùy chỉnh Xboss |
| Tần suất xếp hạng | Rating Frequency | Tần suất gửi yêu cầu đánh giá. | Tùy chỉnh Xboss |
| Xếp hạng hiển thị công khai | Rating visible publicly | Hiển thị đánh giá trên cổng thông tin. | Tùy chỉnh Xboss |
| Kanban Blocked Explanation | Kanban Blocked Explanation | Giải thích trạng thái bị chặn trên Kanban. | Tùy chỉnh Xboss |
| Giải thích hợp lệ của Kanban | Kanban Valid Explanation | Giải thích trạng thái hoàn thành trên Kanban. | Tùy chỉnh Xboss |
| Kanban Ongoing Explanation | Kanban Ongoing Explanation | Giải thích trạng thái đang xử lý trên Kanban. | Tùy chỉnh Xboss |
| Kanban State Label | Kanban State Label | Nhãn hiển thị trạng thái Kanban. | Tùy chỉnh Xboss |
| SLAs | SLAs | Các cam kết mức độ dịch vụ. | Tùy chỉnh Xboss |
| Trạng thái SLA | SLA Status | Trạng thái các cam kết dịch vụ. | Tùy chỉnh Xboss |
| Thuộc tính | Properties | Các thuộc tính bổ sung của yêu cầu. | Tùy chỉnh Xboss |
| Phòng ban yêu cầu | Department | Phòng ban yêu cầu hỗ trợ. | Tùy chỉnh Xboss |
| Điện thoại | Phone | Số điện thoại liên hệ. | Tùy chỉnh Xboss |
| Thời hạn xử lý | Deadline | Thời hạn cuối cùng phải xử lý. | Tùy chỉnh Xboss |
| Thời gian kế hoạch | Planned Date | Thời gian dự kiến hoàn thành. | Tùy chỉnh Xboss |
| Danh sách email người cùng theo dõi | Emails to Followers | Danh sách email người cùng theo dõi | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Gợi ý mô tả | Tự lấy | lấy từ Loại yêu cầu | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Các loại phiếu được hỗ trợ | Tự lấy | lấy từ Đội hỗ trợ | - | Luôn sửa được |
| Loại yêu cầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ phân loại | Người dùng nhập | - | - | Luôn sửa được |
| Phân công cho | Người dùng nhập | tự điền lúc tạo mới; gán thêm khi lưu mới; điền khi đổi Đội hỗ trợ | - | Luôn sửa được |
| Đội hỗ trợ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Độ ưu tiên | Người dùng nhập | mặc định Không Ưu tiên | - | Luôn sửa được |
| Người yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Email | Tự tính | điền khi đổi Người yêu cầu; tự tính từ Người yêu cầu (có lưu) | - | Luôn sửa được |
| Email được Định dạng | Tự tính | tự tính từ Tên liên lạc, Email | - | Luôn sửa được |
| Tên liên lạc | Người dùng nhập | - | - | Luôn sửa được |
| Gửi email thông báo | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Giai đoạn | Người dùng nhập | tự điền lúc tạo mới; gán thêm khi lưu mới; điền khi đổi Đội hỗ trợ | - | Luôn sửa được |
| Trạng thái kanban | Người dùng nhập | mặc định Xám | - | Luôn sửa được |
| Ngày giao | Tự tính | tự tính từ Phân công cho (có lưu) | - | Luôn sửa được |
| Ngày đóng | Tự tính | tự tính từ Giai đoạn (có lưu) | - | Luôn sửa được |
| Thời lượng chờ Phân công | Tự tính | tự tính từ Ngày giao (có lưu) | - | Luôn sửa được |
| Thời lượng đã Xử lý | Tự tính | tự tính từ Ngày giao, Ngày đóng (có lưu) | - | Luôn sửa được |
| Vòng đời của Yêu cầu Hỗ trợ | Tự tính | tự tính từ Ngày đóng (có lưu) | - | Luôn sửa được |
| Chỉ số màu | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Đội hỗ trợ; tự điền lúc tạo mới | - | Luôn sửa được |
| Đánh giá của khách hàng | Tự tính | tự tính từ Đội hỗ trợ (có lưu) | - | Luôn sửa được |
| Tần suất xếp hạng | Tự tính | tự tính từ Đội hỗ trợ (có lưu) | Khi Đánh giá của khách hàng là Xếp hạng định kỳ | Luôn sửa được |
| Xếp hạng hiển thị công khai | Tự tính | tự tính từ Đội hỗ trợ (có lưu) | - | Luôn sửa được |
| Kanban Blocked Explanation | Tự lấy | lấy từ Giai đoạn | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giải thích hợp lệ của Kanban | Tự lấy | lấy từ Giai đoạn | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kanban Ongoing Explanation | Tự lấy | lấy từ Giai đoạn | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kanban State Label | Tự tính | tự tính từ Giai đoạn, Trạng thái kanban | - | Luôn sửa được |
| SLAs | Tự tính | tự tính từ Đội hỗ trợ, Thẻ phân loại, Độ ưu tiên, Loại yêu cầu (có lưu) | - | Luôn sửa được |
| Trạng thái SLA | Tự tính | tự tính từ SLAs (có lưu) | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban yêu cầu | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Điện thoại | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Thời hạn xử lý | Người dùng nhập | - | - | Luôn sửa được |
| Thời gian kế hoạch | Người dùng nhập | - | - | Luôn sửa được |
| Danh sách email người cùng theo dõi | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không Ưu tiên | - |
| Ưu tiên Thấp | - |
| Ưu tiên Cao | - |
| Khẩn cấp | - |

Giá trị của Trạng thái kanban:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Xám | - |
| Xanh lá | - |
| Đỏ | - |

Giá trị của Đánh giá của khách hàng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Xếp hạng khi thay đổi giai đoạn | - |
| Xếp hạng định kỳ | - |
| Không xếp hạng | - |

Giá trị của Tần suất xếp hạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hàng ngày | - |
| Hàng tuần | - |
| Hai lần một tháng | - |
| Mỗi tháng một lần | - |
| Hàng quý | - |
| Hàng năm | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Trình tự: mặc định 10
- Đội hỗ trợ: mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ
- Độ ưu tiên: mặc định Không Ưu tiên
- Gửi email thông báo: mặc định False
- Trạng thái kanban: mặc định Xám
- Công ty: lấy từ Đội hỗ trợ; tự điền lúc tạo mới
- Giai đoạn: tự điền lúc tạo mới; gán thêm khi lưu mới; điền khi đổi Đội hỗ trợ
- Phân công cho: tự điền lúc tạo mới; gán thêm khi lưu mới; điền khi đổi Đội hỗ trợ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Đội hỗ trợ: hệ thống điền Giai đoạn, Phân công cho
- Khi đổi Người yêu cầu: hệ thống điền Email

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giai đoạn (gán thêm khi lưu mới), Phân công cho (gán thêm khi lưu mới), Phòng ban yêu cầu (gán thêm khi lưu mới), Điện thoại (gán thêm khi lưu mới), Email, Ngày giao, Ngày đóng, Thời lượng chờ Phân công, Thời lượng đã Xử lý, Vòng đời của Yêu cầu Hỗ trợ, Đánh giá của khách hàng, Tần suất xếp hạng, Xếp hạng hiển thị công khai, SLAs, Trạng thái SLA

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_view_all_rating | ẩn khi theo điều kiện trên màn hình | helpdesk rating | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem tất cả đánh giá trên Phiếu hỗ trợ
- Ai được chạy: helpdesk rating. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trường cho phép hiển thị đánh giá.
  2. Nếu cho phép hiển thị đánh giá, hệ thống điều hướng người dùng đến trang đánh giá trên website.
  3. Nếu không cho phép hiển thị đánh giá, hệ thống mở cửa sổ xem danh sách đánh giá của phiếu hiện tại với bộ lọc mặc định theo tên phiếu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thiết lập ngữ cảnh cho giai đoạn đầu tiên và người tạo là người thực hiện.
  2. Hệ thống xác định danh sách nhóm hỗ trợ từ dữ liệu đầu vào.
  3. Hệ thống kiểm tra giai đoạn của phiếu hỗ trợ; nếu không có giai đoạn, hệ thống lấy giai đoạn đầu tiên của nhóm hỗ trợ.
  4. Hệ thống kiểm tra người phụ trách; nếu không có người phụ trách, hệ thống lấy người phụ trách mặc định của nhóm hỗ trợ.
  5. Hệ thống kiểm tra phòng ban của người tạo; nếu không có phòng ban trên phiếu, hệ thống lấy phòng ban của người tạo.
  6. Hệ thống kiểm tra số điện thoại; nếu có đối tác nhưng không có số điện thoại, hệ thống lấy số điện thoại của đối tác hoặc số điện thoại di động của người tạo.
  7. Hệ thống thực hiện tạo phiếu hỗ trợ.
  8. Hệ thống thêm người theo dõi cho phiếu hỗ trợ.
  9. Hệ thống kiểm tra trường gửi thông báo qua email; nếu có, hệ thống tìm kiếm các địa chỉ email từ trường người theo dõi qua email và đăng ký nhận thông báo cho các địa chỉ này.
- Dữ liệu tự lấy:
    - Giai đoạn lấy từ danh sách giai đoạn của nhóm hỗ trợ
    - Người phụ trách lấy từ người phụ trách mặc định của nhóm hỗ trợ
    - Phòng ban lấy từ phòng ban của người tạo
    - Số điện thoại lấy từ đối tác hoặc người tạo
- Kết quả: sinh Phiếu hỗ trợ ở trạng thái Xám; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email thông báo (nếu có cấu hình)
- Hoàn tác: không hoàn tác được

## Công thức tính

Ngày giao
Hệ thống tự động ghi nhận thời điểm nhân viên được phân công xử lý yêu cầu.
*   Điều kiện: Khi có người dùng được chỉ định cho trường Phân công cho.
*   Giá trị: Thời điểm hiện tại của hệ thống. [Code]

Thời lượng chờ Phân công
Thời lượng tính từ khi tạo yêu cầu đến khi có người nhận trách nhiệm xử lý.
*   Công thức: Thời lượng chờ Phân công = Ngày giao - Ngày tạo.
*   Đơn vị: Giờ.
*   Làm tròn: Không có thông tin về làm tròn.
*   Ngày: Tính cả ngày đầu và ngày cuối.
*   Trường hợp biên: Nếu không có Ngày giao, giá trị bằng 0.0.
*   Ví dụ: Nếu yêu cầu được tạo vào lúc 08:00 ngày 01/01 và được phân công vào lúc 10:00 ngày 01/01, Thời lượng chờ Phân công là 2 giờ. (Số liệu minh họa)

Ngày đóng
Hệ thống tự động ghi nhận thời điểm yêu cầu được hoàn tất.
*   Điều kiện: Khi người dùng thực hiện thao tác và Giai đoạn hiện tại là giai đoạn đóng.
*   Giá trị: Thời điểm hiện tại của hệ thống. [Code]

Email được Định dạng
Hiển thị thông tin liên lạc của người gửi theo định dạng chuẩn.
*   Công thức: Email được Định dạng = Định dạng (Tên liên lạc, Email).
*   Điều kiện: Nếu có dữ liệu tại trường Email.
*   Trường hợp biên: Nếu không có dữ liệu tại trường Email, giá trị là chuỗi trống.

Email
Hệ thống tự động lấy địa chỉ email của đối tác.
*   Điều kiện: Khi có dữ liệu tại trường Người yêu cầu.
*   Giá trị: Lấy từ trường Email của đối tác tương ứng.

Kanban State Label
Nhãn hiển thị trên bảng Kanban dựa trên trạng thái hiện tại.
*   Công thức:
    *   Nếu Trạng thái kanban là 'normal': Kanban State Label = Nhãn bình thường.
    *   Nếu Trạng thái kanban là 'blocked': Kanban State Label = Nhãn bị chặn.
    *   Trường hợp khác: Kanban State Label = Nhãn hoàn thành.
*   Lưu ý: Các giá trị Nhãn được lấy từ cấu hình của hệ thống.

Xếp hạng hiển thị công khai, Đánh giá của khách hàng, Tần suất xếp hạng
Các trường này lấy giá trị từ cấu hình của Đội hỗ trợ.
*   Xếp hạng hiển thị công khai: Lấy từ cấu hình của Đội hỗ trợ.
*   Đánh giá của khách hàng: Lấy từ cấu hình của Đội hỗ trợ.
*   Tần suất xếp hạng: Lấy từ cấu hình của Đội hỗ trợ.

Thời lượng đã Xử lý
Thời lượng tính từ khi bắt đầu phân công đến khi đóng yêu cầu.
*   Công thức: Thời lượng đã Xử lý = Ngày đóng - Ngày giao.
*   Đơn vị: Giờ.
*   Làm tròn: Không có thông tin về làm tròn.
*   Ngày: Tính cả ngày đầu và ngày cuối.
*   Trường hợp biên: Nếu không có Ngày giao hoặc không có Ngày đóng, giá trị bằng 0.0.
*   Ví dụ: Nếu yêu cầu được phân công vào lúc 08:00 ngày 01/01 và đóng vào lúc 10:00 ngày 01/01, Thời lượng đã Xử lý là 2 giờ. (Số liệu minh họa)

SLAs
Hệ thống tự động xác định các cam kết mức độ dịch vụ dựa trên các tiêu chí sau:
*   Điều kiện:
    *   Độ ưu tiên của yêu cầu >= Độ ưu tiên tối thiểu của SLA.
    *   Đội hỗ trợ của yêu cầu khớp với Đội hỗ trợ của SLA.
    *   Loại yêu cầu nằm trong danh sách Loại yêu cầu của SLA (nếu có).
    *   Thẻ phân loại nằm trong danh sách Thẻ phân loại của SLA (nếu có).

Trạng thái SLA
Hệ thống tự động xác định trạng thái dựa trên các SLA đã được gán.
*   Công thức: Trạng thái SLA được tính dựa trên danh sách các SLA hiện có.
*   Trường hợp biên: Chưa xác định [?].

Ví dụ kiểm chứng
*   Kiểm tra thời lượng: Một yêu cầu được tạo vào ngày 15/09/2021 lúc 03:30:30. Nếu được phân công và đóng vào cùng thời điểm, hệ thống tính toán chính xác độ lệch thời gian quy đổi ra giờ. [Test]
*   Kiểm tra thời lượng xử lý: Hệ thống tính toán đúng khoảng cách giữa Ngày đóng và Ngày giao. [Test]

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Loại yêu cầu, Đội hỗ trợ | "The ticket type '%s' is not available for the team '%s'. Please change the type or adjust the team settings." | [?] |
| Lưu thay đổi Giai đoạn | "You do not have the right set to Cancelled for Ticket '%s', only the Team Leader can do this." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Giải thích hợp lệ của Kanban | Xám | Không sửa tay (tự tính hoặc tự lấy) |
| Kanban Blocked Explanation | Xám | Không sửa tay (tự tính hoặc tự lấy) |
| Kanban Ongoing Explanation | Xám | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết điều kiện:

*   Thêm mới: Hệ thống cho phép thêm mới phiếu hỗ trợ ở mọi trạng thái.
*   Xóa: Hệ thống cho phép xóa phiếu hỗ trợ ở mọi trạng thái.
*   Cập nhật:
    *   Người dùng nội bộ có quyền đọc phiếu hỗ trợ có thể thay đổi trạng thái Kanban hoặc ghi chú kèm tệp đính kèm.
    *   Khi cập nhật trạng thái, hệ thống tự động gán người dùng dựa trên thông tin của nhóm nếu thông tin người dùng không được cung cấp.
    *   Trạng thái Kanban được cập nhật thành Xám nếu chỉ có trường trạng thái được thay đổi.
    *   Trạng thái hủy chỉ dành cho Trưởng nhóm.
    *   Loại phiếu hỗ trợ phải phù hợp với cài đặt của nhóm.

> **Lưu ý:** Việc thay đổi trạng thái hoặc loại phiếu hỗ trợ có thể bị hạn chế dựa trên quyền hạn của người dùng và cấu hình của nhóm.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện gửi đánh giá cho Phiếu hỗ trợ thông qua tác vụ tự động định kỳ. Tác vụ này được cấu hình theo cấu hình khi cài [?].

Hành động tự động
Hệ thống gửi thông báo qua email cho các trường hợp sau:
*   Phiếu hỗ trợ mới: Gửi đến người dùng có địa chỉ email được thiết lập trên thông tin liên hệ của phiếu.
*   Phiếu hỗ trợ được phân công: Gửi đến người dùng có địa chỉ email được thiết lập trên thông tin liên hệ của phiếu nếu địa chỉ này khác với địa chỉ email của người quản trị hệ thống.
*   Phiếu hỗ trợ được giải quyết: Gửi đến người dùng có địa chỉ email được thiết lập trên thông tin liên hệ của phiếu nếu địa chỉ này khác với địa chỉ email của người quản trị hệ thống.
*   Phiếu hỗ trợ bị hủy: Gửi đến người dùng có địa chỉ email được thiết lập trên thông tin liên hệ của phiếu nếu địa chỉ này khác với địa chỉ email của người quản trị hệ thống.
*   Yêu cầu đánh giá: Gửi đến người dùng có địa chỉ email được thiết lập trên thông tin liên hệ của phiếu nếu địa chỉ này khác với địa chỉ email của người quản trị hệ thống.

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên Phiếu hỗ trợ:
*   Tiêu đề
*   Loại yêu cầu
*   Phân công cho
*   Đội hỗ trợ
*   Độ ưu tiên
*   Giai đoạn
*   Trạng thái kanban
*   Ngày giao
*   Ngày đóng
*   Kanban State Label

Tác động phụ
Hệ thống tự động thực hiện các hành động sau:
*   Thông báo tin nhắn
*   Đăng tin nhắn mới

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Tickets Priority
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

### My Tickets
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

### All Tickets
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Portal | có | - | có | - |
| user | có | có | có | có |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, hệ thống cấp quyền cao nhất từ các nhóm đó. Quy tắc lọc bản ghi áp dụng cho mọi người dùng nếu không định nhóm, và áp dụng cho nhóm nếu thuộc nhóm quy định. Đối với dữ liệu đa công ty, hệ thống có trường công ty và quy tắc lọc theo công ty để người dùng chỉ thấy dữ liệu của công ty đang chọn.

Nhóm người dùng Portal chỉ có quyền xem và tạo yêu cầu hỗ trợ, trong khi nhóm người dùng hệ thống và nhóm người dùng hỗ trợ có quyền đầy đủ hơn. Cụ thể, người dùng hệ thống có quyền tạo, đọc, ghi và xóa, nhưng quyền xóa bị giới hạn bởi quy tắc lọc chỉ cho phép xóa bản ghi do chính họ tạo ra. Nhóm quản trị hỗ trợ có quyền xem toàn bộ yêu cầu hỗ trợ. Các nhóm người dùng khác có quyền xem dựa trên việc được gán làm nhân viên hoặc thuộc nhóm quản lý.

> **Lưu ý:** Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ hệ thống như ghi và thêm người theo dõi.

Các chức năng và menu sẽ bị ẩn nếu nhóm người dùng không có quyền truy cập mẫu dữ liệu tương ứng. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Đính kèm | Danh sách dòng con của chứng từ | tệp đính kèm |
| Trạng thái SLA | Danh sách dòng con của chứng từ | Trạng thái SLA |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-019 | Hệ thống tự động gửi thông báo cho Trưởng nhóm khi có yêu cầu mới được tạo bởi người dùng khác không phải Trưởng nhóm. Việc gửi thông báo này được thực hiện với quyền hệ thống để đảm bảo thông báo luôn được gửi đi thành công. | Việc sử dụng quyền hệ thống ở đây là cần thiết để vượt qua các hạn chế về quyền truy cập của người dùng, đảm bảo thông báo được gửi đến Trưởng nhóm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/helpdesk_ticket.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-020 | Trường Nhãn Trạng Thái Kanban không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/helpdesk_ticket.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các view dạng Kanban hoặc các báo cáo tùy chỉnh trong tương lai. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/helpdesk_ticket.md](../../_tech/hanh_chinh/helpdesk_ticket.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
