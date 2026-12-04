---
title: Yêu cầu cấp thiết bị
linh_vuc: -
loai: chung_tu
model: equipment.allocation
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Yêu cầu cấp thiết bị

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý yêu cầu cấp thiết bị
- [Ai thao tác](#phân-quyền): Người dùng và Quản lý thiết bị
- [Quy trình](#quy-trình): Người dùng tạo yêu cầu, Quản lý thiết bị phê duyệt và cấp phát thiết bị
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Allocate, Return, Cancel, Set To New
- [Chặn chính](#quy-tắc-chặn): Thông báo khi thiết bị đã được phân bổ hoặc chưa chọn thiết bị
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu cấp thiết bị: Bấm nút Allocate thì hệ thống làm gì?
Cách hỏi khác: Nút Allocate có tác dụng gì?; Khi nhấn Allocate hệ thống thay đổi những gì?
Hệ thống kiểm tra trạng thái thiết bị, cập nhật trạng thái yêu cầu thành Đã phân bổ và cập nhật thông tin thiết bị gồm: Người nhận, Nhân viên phụ trách, Phòng ban và Ngày phân bổ. Điều kiện trước là trạng thái thiết bị phải là Sẵn sàng. Xem mục Allocate.

#### Yêu cầu cấp thiết bị: Tại sao không bấm được nút Allocate?
Cách hỏi khác: Tại sao hệ thống báo thiết bị không khả dụng?; Lỗi khi bấm Allocate là gì?
Hệ thống báo "This equipment is not available. If it already allocated somewhere else, please check the equipment allocation history and return the equipment first." khi trạng thái thiết bị không phải là Sẵn sàng. Xem mục Quy tắc chặn.

#### Yêu cầu cấp thiết bị: Làm thế nào để hủy bỏ yêu cầu cấp thiết bị?
Cách hỏi khác: Cách hủy yêu cầu?; Làm sao để hủy bỏ yêu cầu?
Người dùng nhấn nút Cancel khi trạng thái yêu cầu không thuộc (Đã xác nhận, Đã duyệt). Hệ thống sẽ hiển thị cửa sổ mới để thực hiện việc hủy yêu cầu cấp thiết bị. Xem mục Hủy bỏ.

#### Yêu cầu cấp thiết bị: Bấm nút Confirm thì hệ thống làm gì?
Cách hỏi khác: Nút Confirm dùng để làm gì?; Khi nhấn Confirm hệ thống thay đổi gì?
Hệ thống cập nhật trạng thái yêu cầu thành xác nhận. Điều kiện trước là trạng thái yêu cầu khác Chờ xác nhận. Xem mục Confirm.

#### Yêu cầu cấp thiết bị: Làm thế nào để đặt lại yêu cầu mới?
Cách hỏi khác: Cách đưa yêu cầu về trạng thái mới?; Làm sao để reset yêu cầu?
Người dùng nhấn nút Set To New khi trạng thái yêu cầu khác Đã hủy bỏ. Hệ thống sẽ thiết lập lại các trường: Trạng thái yêu cầu, Đã phê duyệt bởi, Thu hồi bởi và Ngày thu hồi. Xem mục Đặt lại mới.

#### Yêu cầu cấp thiết bị: Tại sao không bấm được nút Approve?
Cách hỏi khác: Tại sao không phê duyệt được?; Lỗi khi bấm Approve là gì?
Hệ thống báo "Please select an equipment first." khi người dùng chưa chọn thiết bị trước khi nhấn nút Approve. Xem mục Quy tắc chặn.

#### Yêu cầu cấp thiết bị: ai có quyền phê duyệt yêu cầu?
Cách hỏi khác: ai được phép phê duyệt; quyền phê duyệt yêu cầu
Người dùng cần có quyền Equipment Manager để thực hiện phê duyệt. Hệ thống sẽ cập nhật Trạng thái yêu cầu và Đã phê duyệt bởi khi nhấn nút Approve.
Xem mục Phê duyệt.

#### Yêu cầu cấp thiết bị: làm thế nào để cấp phát thiết bị?
Cách hỏi khác: cách thực hiện cấp phát; quy trình cấp thiết bị
Người dùng cần có quyền Equipment Manager và chọn yêu cầu có trạng thái khác Đã duyệt. Nhấn nút Allocate để hệ thống cập nhật trạng thái và thông tin thiết bị gồm Người nhận, Nhân viên phụ trách, Phòng ban và Ngày phân bổ.
Xem mục Cấp thiết bị.

#### Yêu cầu cấp thiết bị: làm thế nào để trả lại thiết bị?
Cách hỏi khác: quy trình trả thiết bị; cách trả lại thiết bị
Người dùng cần có quyền Equipment Manager và chọn yêu cầu có trạng thái khác Đã cấp. Nhấn nút Return để hệ thống cập nhật trạng thái, người trả thiết bị và ngày trả.
Xem mục Trả thiết bị.

#### Yêu cầu cấp thiết bị: làm thế nào để hủy bỏ yêu cầu?
Cách hỏi khác: cách hủy yêu cầu; quy trình hủy bỏ yêu cầu
Chọn yêu cầu có trạng thái không thuộc Đã xác nhận hoặc Đã duyệt. Nhấn nút Cancel để hệ thống cập nhật trạng thái yêu cầu.
Xem mục Hủy bỏ.

#### Yêu cầu cấp thiết bị: làm thế nào để đặt lại yêu cầu mới?
Cách hỏi khác: cách đặt lại yêu cầu; quy trình Set To New
Chọn yêu cầu có trạng thái khác Đã hủy bỏ. Nhấn nút Set To New để hệ thống cập nhật các trường Ngày thu hồi, Thu hồi bởi, Trạng thái yêu cầu và Đã phê duyệt bởi.
Xem mục Đặt lại mới.

#### Yêu cầu cấp thiết bị: các trường nào tự động điền khi tạo mới?
Cách hỏi khác: trường nào tự động điền; các trường mặc định khi tạo mới
Loại cấp mặc định là On-demand, Ngày đã lên lịch mặc định là ngày hiện tại, Trạng thái yêu cầu mặc định là Chờ xác nhận, Cấp cho mặc định là Nhân viên. Các trường Công ty và Người yêu cầu được hệ thống tự động tính toán lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Yêu cầu cấp thiết bị: làm thế nào để xác nhận yêu cầu?
Cách hỏi khác: cách xác nhận yêu cầu; quy trình xác nhận
Chọn yêu cầu có trạng thái khác Chờ xác nhận. Nhấn nút Confirm để hệ thống cập nhật Trạng thái yêu cầu.
Xem mục Xác nhận.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Maintenance ‣ Equipment ‣ Allocation Requests.

Các danh mục cần khai báo trước:
* Công ty
* Danh mục thiết bị
* Thiết bị
* Nhân viên
* Phòng ban
* Người yêu cầu
* Đã phê duyệt bởi
* Thu hồi bởi
* Đã hủy bỏ bởi
* Đề nghị phê duyệt

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Mức tin cậy: [Code]

Các bước chính của chức năng:
1. Người dùng tạo yêu cầu cấp thiết bị.
2. Người dùng nhấn Confirm để chuyển trạng thái yêu cầu.
3. Quản lý thiết bị nhấn Approve để phê duyệt yêu cầu.
4. Quản lý thiết bị nhấn Allocate để thực hiện cấp phát.
5. Quản lý thiết bị nhấn Return khi thiết bị được trả lại.
6. Người dùng nhấn Cancel để hủy bỏ yêu cầu nếu trạng thái yêu cầu không phải là Đã xác nhận hoặc Đã duyệt.
7. Người dùng nhấn Set To New để đưa yêu cầu về trạng thái mới khi trạng thái yêu cầu khác Đã hủy bỏ.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Confirm** | - | Trạng thái yêu cầu khác Chờ xác nhận |
| - | - | **Approve** | Equipment Manager | Trạng thái yêu cầu khác Đã xác nhận |
| - | - | **Allocate** | Equipment Manager | Trạng thái yêu cầu khác Đã duyệt |
| - | - | **Return** | Equipment Manager | Trạng thái yêu cầu khác Đã cấp |
| - | - | **Cancel** | - | Trạng thái yêu cầu không thuộc (Đã xác nhận, Đã duyệt) |
| - | - | **Set To New** | - | Trạng thái yêu cầu khác Đã hủy bỏ |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Allocation Requests.
2. Nhấn nút tạo mới để tạo Yêu cầu cấp thiết bị.
3. Nhập các thông tin bắt buộc:
    - Tiêu đề
    - Loại cấp
    - Công ty
    - Danh mục thiết bị
    - Ngày đã lên lịch
    - Cấp cho
    - Người yêu cầu
4. Nhấn lưu để tạo mới yêu cầu.

### Xác nhận
1. Chọn yêu cầu có Trạng thái yêu cầu khác Chờ xác nhận.
2. Nhấn nút Confirm.
3. Hệ thống cập nhật Trạng thái yêu cầu.

### Phê duyệt
1. Chọn yêu cầu có Trạng thái yêu cầu khác Đã xác nhận.
2. Nhấn nút Approve.
3. Hệ thống cập nhật Trạng thái yêu cầu và Đã phê duyệt bởi.
4. Người thực hiện cần có quyền Equipment Manager.

### Cấp thiết bị
1. Chọn yêu cầu có Trạng thái yêu cầu khác Đã duyệt.
2. Nhấn nút Allocate.
3. Hệ thống cập nhật Trạng thái yêu cầu.
4. Người thực hiện cần có quyền Equipment Manager.

### Trả thiết bị
1. Chọn yêu cầu có Trạng thái yêu cầu khác Đã cấp.
2. Nhấn nút Return.
3. Hệ thống cập nhật Trạng thái yêu cầu.
4. Người thực hiện cần có quyền Equipment Manager.

### Hủy bỏ
1. Chọn yêu cầu có Trạng thái yêu cầu không thuộc Đã xác nhận hoặc Đã duyệt.
2. Nhấn nút Cancel.
3. Hệ thống cập nhật trạng thái yêu cầu.

### Đặt lại mới
1. Chọn yêu cầu có Trạng thái yêu cầu khác Đã hủy bỏ.
2. Nhấn nút Set To New.
3. Hệ thống cập nhật các trường:
    - Ngày thu hồi
    - Thu hồi bởi
    - Trạng thái yêu cầu
    - Đã phê duyệt bởi

## Kịch bản minh họa

Mức tin cậy: [Code]

### Cấp phát thiết bị thành công
Kịch bản này mô tả quy trình từ khi người dùng yêu cầu đến khi thiết bị được cấp phát thành công.

1. Người dùng tạo yêu cầu cấp thiết bị với trạng thái ban đầu là Chờ xác nhận.
2. Người dùng nhấn Confirm để chuyển trạng thái yêu cầu thành xác nhận.
3. Quản lý thiết bị nhấn Approve để chuyển trạng thái yêu cầu thành Đã duyệt.
4. Quản lý thiết bị nhấn Allocate để thực hiện cấp phát.
5. Hệ thống cập nhật trạng thái yêu cầu thành Đã cấp.
6. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Số lượng thiết bị: 1
- Trạng thái cuối cùng: Đã cấp

### Trả thiết bị sau khi sử dụng
Kịch bản này mô tả quy trình xử lý khi thiết bị được trả lại từ người dùng.

1. Thiết bị đang ở trạng thái Đã cấp.
2. Quản lý thiết bị nhấn Return để thực hiện trả thiết bị.
3. Hệ thống tự động cập nhật các thông tin sau:
   - Trạng thái yêu cầu: Returned
   - Người trả thiết bị: Người dùng hiện tại
   - Ngày trả: Thời điểm hiện tại
4. Hệ thống thực hiện trả thiết bị.
5. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống không cho phép hoàn tác hành động trả thiết bị.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề | Subject | Tên của yêu cầu cấp phát thiết bị. | Tùy chỉnh Xboss |
| Loại cấp | Allocation Type | Loại hình cấp phát thiết bị. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý thiết bị. | Tùy chỉnh Xboss |
| Danh mục thiết bị | Equipment Category | Danh mục loại thiết bị. | Tùy chỉnh Xboss |
| Thiết bị | Equipment | Thiết bị cụ thể được cấp phát. | Tùy chỉnh Xboss |
| Ngày đã lên lịch | Scheduled Date | Ngày dự kiến cấp phát thiết bị. | Tùy chỉnh Xboss |
| Trạng thái yêu cầu | Request Status | Trạng thái hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Cấp cho | Allocate To | Hình thức cấp phát thiết bị. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Nhân viên được cấp phát thiết bị. | Tùy chỉnh Xboss |
| Phòng ban | Department | Phòng ban của nhân viên được cấp phát. | Tùy chỉnh Xboss |
| Người yêu cầu | Request Owner | Người tạo yêu cầu cấp phát. | Tùy chỉnh Xboss |
| Đã phê duyệt bởi | Approved By | Người phê duyệt yêu cầu cấp phát. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết nội dung yêu cầu. | Tùy chỉnh Xboss |
| Ngày thu hồi | Return Date | Ngày hoàn tất thu hồi thiết bị. | Tùy chỉnh Xboss |
| Thu hồi bởi | Return To | Người thực hiện thu hồi thiết bị. | Tùy chỉnh Xboss |
| Đã hủy bỏ bởi | Cancelled By | Người thực hiện hủy bỏ yêu cầu. | Tùy chỉnh Xboss |
| Lý do hủy | Close Reason | Lý do hủy bỏ yêu cầu cấp phát. | Tùy chỉnh Xboss |
| Đề nghị phê duyệt | Approval Request | Đề nghị phê duyệt liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại cấp | Người dùng nhập | mặc định On-demand | Luôn bắt buộc | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Danh mục thiết bị | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Thiết bị | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái yêu cầu không thuộc [Chờ xác nhận, Đã xác nhận] hoặc luôn khóa trên một số màn hình |
| Ngày đã lên lịch | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Trạng thái yêu cầu | Hệ thống điền | mặc định Chờ xác nhận | - | Không sửa tay |
| Cấp cho | Người dùng nhập | mặc định Nhân viên | Luôn bắt buộc | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Nhân viên | Tự tính | tự tính từ Cấp cho (có lưu) | Khi Cấp cho là Nhân viên | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Phòng ban | Tự tính | tự tính từ Cấp cho (có lưu) | Khi Cấp cho là Phòng ban | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Người yêu cầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái yêu cầu khác Chờ xác nhận |
| Đã phê duyệt bởi | Hệ thống điền | - | - | Không sửa tay |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Ngày thu hồi | Hệ thống điền | - | - | Không sửa tay |
| Thu hồi bởi | Hệ thống điền | - | - | Không sửa tay |
| Đã hủy bỏ bởi | Hệ thống điền | - | - | Không sửa tay |
| Lý do hủy | Người dùng nhập | - | - | Luôn sửa được |
| Đề nghị phê duyệt | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Loại cấp:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| On-demand | Cấp phát cho mục đích cụ thể |
| Không thời hạn | Cấp phát không giới hạn thời gian |

Giá trị của Trạng thái yêu cầu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chờ xác nhận | Yêu cầu đang chờ người quản lý xác nhận |
| Đã xác nhận | Yêu cầu đã được người quản lý xác nhận |
| Đã duyệt | Tình trạng yêu cầu đã được phê duyệt |
| Đã cấp | Thiết bị đã được cấp phát |
| Đã thu hồi | Thiết bị bị thu hồi |
| Đã hủy bỏ | Tình trạng yêu cầu bị hủy bỏ |

Giá trị của Cấp cho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | Cấp cho cá nhân |
| Phòng ban | Cập cho đơn vị/phòng ban |

## Giá trị tự động điền

Lúc tạo mới:
- Loại cấp: mặc định On-demand
- Công ty: mặc định tính lúc tạo mới [Code]
- Ngày đã lên lịch: mặc định fields.Date.context_today
- Trạng thái yêu cầu: mặc định Chờ xác nhận
- Cấp cho: mặc định Nhân viên
- Người yêu cầu: mặc định tính lúc tạo mới [Code]
- Thiết bị: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Nhân viên, Phòng ban

Khi bấm nút:
- Confirm: ghi Trạng thái yêu cầu
- Approve: ghi Đã phê duyệt bởi, Trạng thái yêu cầu
- Allocate: ghi Trạng thái yêu cầu
- Return: ghi Trạng thái yêu cầu
- Set To New: ghi Đã phê duyệt bởi, Ngày thu hồi, Trạng thái yêu cầu, Thu hồi bởi

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái yêu cầu khác Chờ xác nhận | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái yêu cầu khác Đã xác nhận | Equipment Manager | Tùy chỉnh Xboss | có |
| Allocate | ẩn khi Trạng thái yêu cầu khác Đã duyệt | Equipment Manager | Tùy chỉnh Xboss | có |
| Return | ẩn khi Trạng thái yêu cầu khác Đã cấp | Equipment Manager | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái yêu cầu không thuộc (Đã xác nhận, Đã duyệt) | - | Tùy chỉnh Xboss | có |
| Set To New | ẩn khi Trạng thái yêu cầu khác Đã hủy bỏ | - | Tùy chỉnh Xboss | có |

#### Set To New
- Kích hoạt: nút Set To New trên Yêu cầu cấp thiết bị
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái yêu cầu khác Đã hủy bỏ.
- Các bước xử lý:
  1. Thiết lập Trạng thái yêu cầu thành mới
  2. Thiết lập Đã phê duyệt bởi thành trống
  3. Thiết lập Thu hồi bởi thành trống
  4. Thiết lập Ngày thu hồi thành trống
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái yêu cầu; Đã phê duyệt bởi; Thu hồi bởi; Ngày thu hồi đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Return
Mức tin cậy: [UI]

#### Return
- Kích hoạt: nút Return trên Yêu cầu cấp thiết bị
- Ai được chạy: Equipment Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái yêu cầu khác Đã cấp.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái yêu cầu thành Returned
  2. Hệ thống cập nhật Người trả thiết bị là người dùng hiện tại
  3. Hệ thống cập nhật Ngày trả là thời điểm hiện tại
  4. Hệ thống thực hiện trả thiết bị
- Dữ liệu tự lấy: Người trả thiết bị lấy từ người dùng hiện tại; Ngày trả lấy từ thời gian hiện tại
- Kết quả: Trạng thái yêu cầu đổi giá trị; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Yêu cầu cấp thiết bị
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái yêu cầu khác Chờ xác nhận.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái yêu cầu thành xác nhận.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái yêu cầu đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Yêu cầu cấp thiết bị
- Ai được chạy: Equipment Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái yêu cầu khác Đã xác nhận. Thiếu thì hệ thống báo "Please select an equipment first."
- Các bước xử lý:
  1. Hệ thống kiểm tra thiết bị đã chọn.
  2. Hệ thống cập nhật Trạng thái yêu cầu thành Đã phê duyệt.
  3. Hệ thống cập nhật Đã phê duyệt bởi là người dùng hiện tại.
- Dữ liệu tự lấy: Đã phê duyệt bởi lấy từ người dùng hiện tại
- Kết quả: Trạng thái yêu cầu đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Allocate
- Kích hoạt: nút Allocate trên Yêu cầu cấp thiết bị
- Ai được chạy: Equipment Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái thiết bị phải là Sẵn sàng. Thiếu thì hệ thống báo "This equipment is not available. If it already allocated somewhere else, please check the equipment allocation history and return the equipment first."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái thiết bị
  2. Hệ thống cập nhật Trạng thái yêu cầu thành Đã phân bổ
  3. Hệ thống cập nhật thông tin thiết bị gồm: Người nhận, Nhân viên phụ trách, Phòng ban và Ngày phân bổ
- Dữ liệu tự lấy: Ngày phân bổ lấy từ ngày hiện tại
- Kết quả: Trạng thái yêu cầu đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Yêu cầu cấp thiết bị
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái yêu cầu không thuộc (Đã xác nhận, Đã duyệt)
- Các bước xử lý:
  1. Hệ thống hiển thị cửa sổ mới để thực hiện việc hủy yêu cầu cấp thiết bị.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mở từ nút Cancel.
Cần chọn bản ghi Yêu cầu cấp thiết bị trước khi mở.
Các trường nhập và mặc định:
- Yêu cầu cấp thiết bị: Luôn bắt buộc, mặc định là -.
- Lý do: Luôn bắt buộc, mặc định là -.

Kết quả: Hệ thống thực hiện hủy bỏ yêu cầu cấp thiết bị và hiển thị thông báo thành công.
Nút Cancel Request hiển thị luôn để thực hiện hành động.
Hành động này có thể hủy được.
Số lượng bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Trạng thái yêu cầu, Thiết bị | "Equipment %s is already allocated." | [?] |
| Bấm nút Approve | "Please select an equipment first." | [?] |
| Bấm nút Allocate | "This equipment is not available. If it already allocated somewhere else, please check the equipment allocation history and return the equipment first." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Loại cấp | Khác Chờ xác nhận | Khóa |
| Danh mục thiết bị | Khác Chờ xác nhận | Khóa |
| Thiết bị | Không thuộc [Chờ xác nhận, Đã xác nhận] hoặc luôn khóa trên một số màn hình | Khóa |
| Ngày đã lên lịch | Khác Chờ xác nhận | Khóa |
| Cấp cho | Khác Chờ xác nhận | Khóa |
| Nhân viên | Khác Chờ xác nhận | Khóa |
| Phòng ban | Khác Chờ xác nhận | Khóa |
| Người yêu cầu | Khác Chờ xác nhận | Khóa |
| Trạng thái yêu cầu | - | Không sửa tay |
| Đã phê duyệt bởi | - | Không sửa tay |
| Ngày thu hồi | - | Không sửa tay |
| Thu hồi bởi | - | Không sửa tay |
| Đã hủy bỏ bởi | - | Không sửa tay |
| Đề nghị phê duyệt | - | Không sửa tay |

Chi tiết bổ sung:
*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Hệ thống kiểm tra trạng thái thiết bị trước khi thực hiện hành động xóa. Nếu thiết bị đã được phân bổ, hệ thống hiển thị thông báo: "Equipment %s is already allocated." [Code]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản có quyền xem, tạo, sửa và xóa bản ghi phân bổ thiết bị. Quy tắc lọc áp dụng cho mọi người trong nhóm này: chỉ thấy bản ghi có người yêu cầu là chính mình.

Đối với các bản ghi có trạng thái mới, người dùng cơ bản được phép tạo và chỉnh sửa nhưng không được xem. Quản lý thiết bị có quyền đầy đủ trên mọi bản ghi. Hệ thống có trường công ty và áp dụng quy tắc lọc theo công ty. Các nút Phê duyệt, Phân bổ và Trả lại bị ẩn với nhóm người dùng cơ bản.

Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò quản lý thiết bị có quyền thực hiện các thao tác quản trị [?].

> **Lưu ý:** Quy tắc lọc bản ghi yêu cầu thỏa mãn đồng thời các điều kiện nếu thuộc cùng một nhóm, nhưng chỉ cần thỏa mãn một trong các điều kiện nếu thuộc các nhóm khác nhau.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/equipment_allocation.md](../../_tech/hanh_chinh/equipment_allocation.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
