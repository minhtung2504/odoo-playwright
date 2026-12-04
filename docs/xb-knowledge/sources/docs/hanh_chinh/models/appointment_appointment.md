---
title: Cuộc hẹn
linh_vuc: -
loai: chung_tu
model: appointment.appointment
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Cuộc hẹn

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cuộc hẹn là bản ghi quản lý lịch hẹn với các thông tin bắt buộc như Tham chiếu, Loại Cuộc hẹn, Đối tác, Người phụ trách, Đội/Nhóm, Người tham dự, Ngày Đặt lịch, Thời gian Bắt đầu, Thời gian Kết thúc, Công ty.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Cổng thông tin có quyền xem và xóa bản ghi, nhóm Sở hữu bản ghi cá nhân có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- [Quy trình](#quy-trình): Dự thảo -> Xác nhận -> Hoàn thành hoặc Hủy bỏ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirm chuyển trạng thái thành Xác nhận và tạo sự kiện lịch; nút Cancel hiển thị cửa sổ xác nhận hủy và gửi email; nút Meetings mở giao diện lịch; nút Reset to Draft cập nhật trạng thái Dự thảo và xóa bản ghi liên quan; nút Done cập nhật trạng thái Hoàn thành và thêm người theo dõi.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Thời gian Bắt đầu sau Thời gian Kết thúc hoặc khi xóa bản ghi chưa ở trạng thái Dự thảo.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo bản ghi trong Lịch Sự kiện khi Cuộc hẹn được chuyển sang trạng thái Xác nhận.

## Hỏi đáp nhanh

#### Cuộc hẹn: Nút Confirm có tác dụng gì?
Cách hỏi khác: Bấm nút Confirm thì hệ thống làm gì?; Nút Confirm dùng để làm gì?
Hệ thống lấy thông tin từ Cuộc hẹn để chuẩn bị dữ liệu cho sự kiện lịch, tạo mới một sự kiện lịch với tên theo định dạng "[Tên Cuộc hẹn] Appointment for [Loại cuộc hẹn]", thiết lập thời gian bắt đầu, thời gian kết thúc, mô tả, người phụ trách và đối tác cho sự kiện lịch, cập nhật trạng thái Cuộc hẹn thành Xác nhận và cập nhật danh sách người theo dõi nếu có thay đổi về đối tác, nhóm hoặc người phụ trách. Xem mục Confirm.

#### Cuộc hẹn: Tại sao không thể lưu khi Thời gian Bắt đầu sau Thời gian Kết thúc?
Cách hỏi khác: Hệ thống báo lỗi gì khi chọn sai thời gian?; Tại sao không lưu được khi ngày bắt đầu sau ngày kết thúc?
Hệ thống báo lỗi "The start time cannot be later than the end date." vì hệ thống kiểm tra Ngày Đặt lịch và Thời gian Kết thúc. Xem mục Quy tắc chặn.

#### Làm thế nào để đưa một cuộc hẹn đã hủy về trạng thái Dự thảo?
Cách hỏi khác: Cách đưa cuộc hẹn về dự thảo?; Làm sao để Reset to Draft?
Người dùng thuộc nhóm quyền appointment admin có thể nhấn nút Reset to Draft để cập nhật trạng thái thành Dự thảo và xóa các bản ghi trong danh sách Cuộc họp liên quan. Xem mục Reset to Draft.

#### Cuộc hẹn: Nút Cancel có tác dụng gì?
Cách hỏi khác: Bấm nút Cancel thì hệ thống làm gì?; Nút Cancel dùng để làm gì?
Hệ thống hiển thị cửa sổ xác nhận hủy cuộc hẹn và gửi email thông báo hủy cuộc hẹn dựa trên mẫu email cấu hình. Xem mục Cancel.

#### Tại sao không thể xóa cuộc hẹn ngay lập tức?
Cách hỏi khác: Tại sao không xóa được cuộc hẹn?; Hệ thống báo lỗi gì khi xóa?
Hệ thống báo lỗi "You cannot delete appointment '%s'. You must set it to draft before." vì người dùng cần đưa cuộc hẹn về trạng thái Dự thảo trước khi xóa. Xem mục Quy tắc chặn.

#### Cuộc hẹn: Nút Done có tác dụng gì?
Cách hỏi khác: Bấm nút Done thì hệ thống làm gì?; Nút Done dùng để làm gì?
Hệ thống cập nhật trạng thái thành Hoàn thành, cập nhật danh sách đối tác, nhóm và người dùng nếu có thay đổi, và thêm người theo dõi cho cuộc hẹn. Xem mục Done.

#### Cuộc hẹn: Hệ thống tự động điền những trường nào khi tạo mới?
Cách hỏi khác: Khi tạo mới có trường nào tự điền không?; Các trường mặc định khi tạo mới là gì?
Hệ thống tự động điền các trường: Tham chiếu, Người phụ trách, Ngày Đặt lịch, Công ty và Trạng thái.
Ví dụ: Khi tạo mới, hệ thống tự động lấy thời gian hiện tại cho Ngày Đặt lịch và đặt trạng thái mặc định là Dự thảo.
Xem mục Giá trị tự động điền.

#### Cuộc hẹn: Khi đổi Đối tác hoặc Người phụ trách thì hệ thống làm gì?
Cách hỏi khác: Đổi đối tác có tự điền gì không?; Thay đổi người phụ trách thì trường nào thay đổi?
Hệ thống tự điền Người tham dự khi người dùng chọn hoặc đổi trường Đối tác, Người phụ trách.
Xem mục Giá trị tự động điền.

#### Cuộc hẹn: Ai có quyền sử dụng nút Reset to Draft?
Cách hỏi khác: Ai được dùng nút đưa về dự thảo?; Nút Reset to Draft dành cho ai?
Người dùng thuộc nhóm quyền appointment admin được sử dụng nút này.
Xem mục Hướng dẫn thao tác.

#### Khi xác nhận Cuộc hẹn thì hệ thống tự động làm gì?
Cách hỏi khác: Xác nhận cuộc hẹn có tạo gì không?; Hệ thống tự động tạo gì khi xác nhận?
Hệ thống tự động tạo một bản ghi mới trong Lịch Sự kiện khi Cuộc hẹn được chuyển sang trạng thái Xác nhận.
Xem mục Liên kết phân hệ khác.

#### Các trường nào được phép sửa khi Cuộc hẹn ở trạng thái Dự thảo?
Cách hỏi khác: Trạng thái Dự thảo sửa được những gì?; Những trường nào cho phép sửa khi đang là Dự thảo?
Người dùng được phép sửa các trường: Loại Cuộc hẹn, Đối tác, Người phụ trách, Đội/Nhóm, Người tham dự, Ngày Đặt lịch, Thời gian Bắt đầu, Thời gian Kết thúc, Thời lượng và Công ty.
Xem mục Sửa và xóa theo trạng thái.

#### Hệ thống gửi thông báo gì cho Đối tác khi hủy Cuộc hẹn?
Cách hỏi khác: Hủy cuộc hẹn có gửi email không?; Thông báo hủy cuộc hẹn gửi cho ai?
Hệ thống gửi email tự động cho Đối tác liên quan đến Cuộc hẹn với nội dung thông báo Cuộc hẹn bị hủy.
Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Appointments ‣ Appointments.

Các danh mục cần khai báo trước:
*   Loại Cuộc hẹn
*   Đối tác
*   Người phụ trách
*   Đội/Nhóm
*   Công ty

Hệ thống tự động cấp số chứng từ theo định dạng APM và độ dài 5 ký tự.

Không có tham số cần bật.

## Quy trình

Dự thảo -> Xác nhận -> Hoàn thành / Hủy bỏ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Xác nhận | Confirm | - | - |
| Xác nhận | Hoàn thành | Done | - | - |
| Khác Hủy bỏ | Dự thảo | Reset to Draft | appointment admin | - |
| Không thuộc (Dự thảo, Xác nhận) | Hủy bỏ | Cancel | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút Meetings.
2. Nhập các thông tin bắt buộc:
   - Tham chiếu
   - Loại Cuộc hẹn
   - Đối tác
   - Người phụ trách
   - Đội/Nhóm
   - Người tham dự
   - Ngày Đặt lịch
   - Thời gian Bắt đầu
   - Thời gian Kết thúc
   - Công ty
3. Hệ thống cấp số tự động theo định dạng APM00000.
4. Kết quả: Cuộc hẹn được tạo mới với trạng thái Dự thảo.

### Xác nhận
1. Chọn Cuộc hẹn cần xử lý.
2. Nhấn nút Confirm.
3. Kết quả: Cuộc hẹn chuyển sang trạng thái Xác nhận.

### Hoàn thành
1. Chọn Cuộc hẹn cần xử lý.
2. Nhấn nút Done.
3. Kết quả: Cuộc hẹn chuyển sang trạng thái đã hoàn thành.

### Hủy bỏ
1. Chọn Cuộc hẹn cần xử lý.
2. Nhấn nút Cancel.
3. Kết quả: Cuộc hẹn chuyển sang trạng thái Hủy bỏ.

### Đưa về Dự thảo
1. Chọn Cuộc hẹn cần xử lý.
2. Nhấn nút Reset to Draft.
3. Kết quả: Cuộc hẹn chuyển về trạng thái Dự thảo.

> **Lưu ý:** Nút **Reset to Draft** chỉ hiển thị cho người dùng thuộc nhóm quyền appointment admin.

## Kịch bản minh họa

Người dùng tạo một Cuộc hẹn mới với các thông tin như sau (số liệu minh họa):
- Tên Cuộc hẹn: Họp dự án X
- Loại cuộc hẹn: Gặp gỡ khách hàng
- Thời gian bắt đầu: 09:00 ngày 20/10/2023
- Thời gian kết thúc: 10:00 ngày 20/10/2023
- Mô tả: Thảo luận về tiến độ dự án
- Người phụ trách: Nguyễn Văn A
- Đối tác: Công ty B
- Địa điểm: Phòng họp 1
- Thẻ: Thẻ Nội bộ
- Báo thức: 08:30

Các bước thực hiện:
1. Người dùng nhấn nút Confirm trên Cuộc hẹn ở trạng thái Dự thảo.
2. Hệ thống lấy thông tin từ Cuộc hẹn để chuẩn bị dữ liệu cho sự kiện lịch.
3. Hệ thống tạo mới một sự kiện lịch với tên "Họp dự án X Appointment for Gặp gỡ khách hàng".
4. Hệ thống thiết lập thời gian bắt đầu, thời gian kết thúc, mô tả, người phụ trách và đối tác cho sự kiện lịch.
5. Hệ thống cập nhật trạng thái Cuộc hẹn thành Xác nhận.
6. Hệ thống cập nhật danh sách người theo dõi nếu có thay đổi về đối tác, nhóm hoặc người phụ trách.

Kết quả:
- Trạng thái Cuộc hẹn chuyển sang Xác nhận.
- Hệ thống sinh một bản ghi mới trong Lịch Sự kiện ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản hủy cuộc hẹn

Người dùng thực hiện hủy một Cuộc hẹn đang ở trạng thái Xác nhận.

Các bước thực hiện:
1. Người dùng nhấn nút Cancel trên Cuộc hẹn.
2. Hệ thống hiển thị cửa sổ xác nhận hủy cuộc hẹn.
3. Hệ thống gửi email thông báo hủy cuộc hẹn dựa trên mẫu email cấu hình.

Kết quả:
- Hệ thống sinh chứng từ ở trạng thái Hủy bỏ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
- Hệ thống gửi email thông báo hủy cuộc hẹn.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (22 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tham chiếu | Reference | Dùng để đặt tên cho cuộc hẹn. | Tùy chỉnh Xboss |
| Loại Cuộc hẹn | Appointment Type | Chọn loại cuộc hẹn. | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác liên quan. | Tùy chỉnh Xboss |
| Điện thoại | Partner Phone | Nhập số điện thoại của đối tác. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Chọn người phụ trách cuộc hẹn. | Tùy chỉnh Xboss |
| Đội/Nhóm | Team | Chọn đội hoặc nhóm phụ trách. | Tùy chỉnh Xboss |
| Người tham dự | Attendees | Chọn danh sách người tham dự. | Tùy chỉnh Xboss |
| Ngày Đặt lịch | Booking Date | Chọn ngày diễn ra cuộc hẹn. | Tùy chỉnh Xboss |
| Thời gian Bắt đầu | Start Time | Chọn thời gian bắt đầu. | Tùy chỉnh Xboss |
| Thời gian Kết thúc | End Time | Chọn thời gian kết thúc. | Tùy chỉnh Xboss |
| Thời lượng | Duration | Nhập thời lượng cuộc hẹn. | Tùy chỉnh Xboss |
| Hiển thị thời lượng | Duration display | Hiển thị thời lượng cuộc hẹn. | Tùy chỉnh Xboss |
| Lịch | Meetings | Xem danh sách lịch sự kiện. | Tùy chỉnh Xboss |
| Nhắc nhở | Reminders | Chọn các loại nhắc nhở. | Tùy chỉnh Xboss |
| Địa điểm cuộc hẹn | Meeting Location | Nhập địa điểm cuộc hẹn. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Miêu tả | Description | Nhập nội dung miêu tả chi tiết. | Tùy chỉnh Xboss |
| Thẻ | Tags | Chọn các thẻ phân loại. | Tùy chỉnh Xboss |
| Trạng thái | Status | Xem trạng thái cuộc hẹn. | Tùy chỉnh Xboss |
| Cảnh báo Trùng lặp | Message Warning Duplicate | Hiển thị cảnh báo trùng lặp. | Tùy chỉnh Xboss |
| Gạch chéo | Hatched | Đánh dấu gạch chéo. | Tùy chỉnh Xboss |
| Striked | Striked | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tham chiếu | Hệ thống điền | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Loại Cuộc hẹn | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Đối tác | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Điện thoại | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Đội/Nhóm | Tự tính | tự tính từ Loại Cuộc hẹn (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Hủy bỏ, Xác nhận, Hoàn thành] |
| Người tham dự | Người dùng nhập | điền khi đổi Đối tác, Người phụ trách | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Ngày Đặt lịch | Người dùng nhập | mặc định fields.Datetime.now | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Thời gian Bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Thời gian Kết thúc | Tự tính | tự tính từ Thời gian Bắt đầu, Thời lượng (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Thời lượng | Tự tính | tự tính từ Thời gian Bắt đầu, Thời gian Kết thúc (có lưu) | - | Khóa khi Trạng thái khác Dự thảo |
| Hiển thị thời lượng | Tự tính | tự tính từ Thời lượng | - | Luôn sửa được |
| Lịch | Hệ thống điền | - | - | Không sửa tay |
| Nhắc nhở | Tự tính | tự tính từ Loại Cuộc hẹn (có lưu) | - | Luôn sửa được |
| Địa điểm cuộc hẹn | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Miêu tả | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Hệ thống điền | mặc định Dự thảo | - | Không sửa tay |
| Cảnh báo Trùng lặp | Tự tính | tự tính từ Thời gian Bắt đầu, Thời gian Kết thúc, Người phụ trách (có lưu) | - | Luôn sửa được |
| Gạch chéo | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Striked | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang được soạn thảo |
| Xác nhận | Chứng từ đã được phê duyệt |
| Hoàn thành | Chứng từ đã được xử lý xong |
| Hủy bỏ | Chứng từ không còn giá trị |

## Giá trị tự động điền

Lúc tạo mới:
- Tham chiếu: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Ngày Đặt lịch: mặc định fields.Datetime.now
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Dự thảo

Khi chọn hoặc đổi trường trên form:
- Khi đổi Đối tác, Người phụ trách: hệ thống điền Người tham dự

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tham chiếu (gán thêm khi lưu mới), Đội/Nhóm, Thời gian Kết thúc, Thời lượng, Nhắc nhở, Cảnh báo Trùng lặp

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi Trạng thái khác Xác nhận | - | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái khác Hủy bỏ | appointment admin | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái không thuộc (Dự thảo, Xác nhận) | - | Tùy chỉnh Xboss | có |
| Meetings | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Cuộc hẹn
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Dự thảo.
- Các bước xử lý:
  1. Hệ thống lấy thông tin từ Cuộc hẹn để chuẩn bị dữ liệu cho sự kiện lịch.
  2. Hệ thống tạo mới một sự kiện lịch với tên theo định dạng "[Tên Cuộc hẹn] Appointment for [Loại cuộc hẹn]".
  3. Hệ thống thiết lập thời gian bắt đầu, thời gian kết thúc, mô tả, người phụ trách và đối tác cho sự kiện lịch.
  4. Hệ thống cập nhật trạng thái Cuộc hẹn thành Xác nhận.
  5. Hệ thống cập nhật danh sách người theo dõi nếu có thay đổi về đối tác, nhóm hoặc người phụ trách.
- Dữ liệu tự lấy: tên lấy từ tên Cuộc hẹn; thời gian bắt đầu lấy từ thời gian bắt đầu; thời gian kết thúc lấy từ thời gian kết thúc; mô tả lấy từ mô tả; người phụ trách lấy từ người phụ trách; đối tác lấy từ đối tác; địa điểm lấy từ địa điểm cuộc họp; danh mục lấy từ thẻ; báo thức lấy từ báo thức.
- Kết quả: trạng thái đổi thành Xác nhận; sinh sự kiện lịch ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản.
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Cuộc hẹn
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Dự thảo, Xác nhận)
- Các bước xử lý:
  1. Hệ thống hiển thị cửa sổ xác nhận hủy cuộc hẹn
  2. Hệ thống gửi email thông báo hủy cuộc hẹn dựa trên mẫu email cấu hình
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái Hủy bỏ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email thông báo hủy cuộc hẹn
- Hoàn tác: không hoàn tác được

#### Meetings
- Kích hoạt: nút Meetings trên Cuộc hẹn
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện lịch với danh sách các cuộc họp thuộc cuộc hẹn hiện tại.
- Dữ liệu tự lấy: đối tác lấy từ danh sách đối tác của cuộc hẹn
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Cuộc hẹn / khi lưu
- Ai được chạy: appointment admin. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Hủy bỏ.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Dự thảo.
  2. Hệ thống xóa các bản ghi trong danh sách Cuộc họp liên quan.
- Dữ liệu tự lấy: -
- Kết quả: trạng thái đổi thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Cuộc hẹn
- Ai được chạy: không xác định [?]
- Điều kiện trước: Trạng thái khác Xác nhận
- Các bước xử lý:
  1. Cập nhật trạng thái thành Hoàn thành
  2. Cập nhật danh sách đối tác, nhóm và người dùng nếu có thay đổi
  3. Thêm người theo dõi cho cuộc hẹn
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Hoàn thành; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu trường Tên có giá trị là "Mới" hoặc không có giá trị.
  2. Hệ thống lấy ngày hẹn từ trường Ngày hẹn để xác định ngày tuần tự.
  3. Hệ thống tạo tên mới dựa trên chuỗi tuần tự của loại Cuộc hẹn.
  4. Hệ thống thực hiện tạo bản ghi Cuộc hẹn.
  5. Hệ thống thêm người theo dõi cho bản ghi.
- Dữ liệu tự lấy: Tên lấy từ chuỗi tuần tự của loại Cuộc hẹn
- Kết quả: bản ghi Cuộc hẹn ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mở từ nút Cancel.

Người dùng cần chọn bản ghi Cuộc hẹn trước khi mở wizard.

Các trường nhập và mặc định:
- Người nhận: Luôn bắt buộc. Giá trị mặc định tự tính từ Cuộc hẹn.
- Tác giả: Mặc định tính lúc tạo mới [Code].
- Cuộc hẹn: Không bắt buộc.
- Từ: Mặc định là _default_email_from.

Kết quả:
- Nút Send and cancel: Thực hiện hành động hủy cuộc hẹn và gửi thông báo qua email.
- Nút Cancel: Thực hiện hành động hủy cuộc hẹn.

Hệ thống cho phép hủy wizard.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Thời gian Bắt đầu, Thời gian Kết thúc | "The start date cannot be later than the end date." | [?] |
| Lưu | "You cannot delete appointment '%s'. You must set it to draft before." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tham chiếu | Tất cả | Không sửa tay |
| Loại Cuộc hẹn | Dự thảo | Cho phép sửa |
| Loại Cuộc hẹn | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Đối tác | Dự thảo | Cho phép sửa |
| Đối tác | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Người phụ trách | Dự thảo | Cho phép sửa |
| Người phụ trách | Xác nhận, Hoần thành, Hủy bỏ | Khóa |
| Đội/Nhóm | Dự thảo | Cho phép sửa |
| Đội/Nhóm | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Người tham dự | Dự thảo | Cho phép sửa |
| Người tham dự | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Ngày Đặt lịch | Dự thảo | Cho phép sửa |
| Ngày Đặt lịch | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Thời gian Bắt đầu | Dự thảo | Cho phép sửa |
| Thời gian Bắt đầu | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Thời gian Kết thúc | Dự thảo | Cho phép sửa |
| Thời gian Kết thúc | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Thời lượng | Dự thảo | Cho phép sửa |
| Thời lượng | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Lịch | Tất cả | Không sửa tay |
| Công ty | Dự thảo | Cho phép sửa |
| Công ty | Xác nhận, Hoàn thành, Hủy bỏ | Khóa |
| Trạng thái | Tất cả | Không sửa tay |

### Thêm và Xóa
Người dùng có thể thêm mới Cuộc hẹn ở bất kỳ trạng thái nào.
Người dùng có thể xóa Cuộc hẹn ở bất kỳ trạng thái nào.

> **Lưu ý:** Hệ thống kiểm tra Ngày Đặt lịch và Thời gian Kết thúc. Ngày Đặt lịch không được sau Thời gian Kết thúc.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống gửi email tự động cho Đối tác khi có các sự kiện sau:

Thông báo đặt lịch thành công
*   Nội dung: Thông báo loại Cuộc hẹn đã được đặt thành công.
*   Người nhận: Đối tác liên quan đến Cuộc hẹn.

Thông báo hủy Cuộc hẹn
*   Nội dung: Thông báo Cuộc hẹn bị hủy.
*   Người nhận: Đối tác liên quan đến Cuộc hẹn.

Hệ thống ghi vết thay đổi cho các trường sau khi có sự điều chỉnh trên Cuộc hẹn:
*   Loại Cuộc hẹn
*   Đối tác
*   Người phụ trách
*   Đội/Nhóm
*   Người tham dự
*   Ngày Đặt lịch
*   Thời gian Bắt đầu
*   Thời gian Kết thúc
*   Trạng thái

## Liên kết phân hệ khác

Khi xác nhận Cuộc hẹn, hệ thống tự động tạo một bản ghi mới trong Lịch Sự kiện.

Hệ thống thực hiện việc tạo bản ghi này khi Cuộc hẹn được chuyển sang trạng thái Xác nhận.

> **Lưu ý:** Hệ thống tạo bản ghi dựa trên các giá trị được chuẩn bị từ dữ liệu của **Cuộc hẹn**.

Các thông tin liên quan đến việc tạo bản ghi mới chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Portal | có | - | - | - |
| appointment user own | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Cổng thông tin chỉ có quyền xem và xóa bản ghi. Người dùng thuộc nhóm Sở hữu bản ghi cá nhân có quyền xem, tạo, chỉnh sửa và xóa bản ghi.

Quy tắc lọc bản ghi áp dụng cho mọi người và các nhóm cụ thể:
- Quy tắc đa công ty áp dụng cho tất cả người dùng, chỉ hiển thị dữ liệu thuộc các công ty đang chọn.
- Quy tắc Cổng thông tin áp dụng cho nhóm Cổng thông tin, chỉ hiển thị bản ghi có đối tác liên quan là con của đối tác thương mại của người dùng.
- Quy tắc Cá nhân áp dụng cho nhóm Sở hữu bản ghi cá nhân, chỉ hiển thị bản ghi do chính người dùng tạo.
- Quy tắc Người phụ trách áp dụng cho nhóm Sở hữu bản ghi cá nhân, chỉ hiển thị bản ghi có người phụ trách là chính người dùng.
- Quy tắc Người theo dõi áp dụng cho nhóm Sở hữu bản ghi cá nhân, chỉ hiển thị bản ghi có đối tác liên quan là chính người dùng.
- Quy tắc Tất cả áp dụng cho nhóm Tất cả người dùng, hiển thị mọi bản ghi.

Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm người dùng. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi có trường công ty và có quy tắc lọc theo công ty. Các nút như Reset to Draft và các menu liên quan bị ẩn dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò Cổng thông tin có quyền xem và xóa bản ghi [?].
Vai trò Sở hữu bản ghi cá nhân có quyền xem, tạo, chỉnh sửa và xóa bản ghi [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Lịch | Danh sách dòng con của chứng từ | Lịch Sự kiện |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-009 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin người dùng khi gửi thông báo tự động cho trưởng nhóm khi tạo lịch hẹn. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo hệ thống có thể truy cập và xử lý thông ý tin nhắn cho trưởng nhóm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/appointment_appointment.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để phục vụ yêu cầu nghiệp vụ cụ thể. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/appointment_appointment.md](../../_tech/hanh_chinh/appointment_appointment.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
