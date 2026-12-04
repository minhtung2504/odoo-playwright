---
title: Đề nghị đi công tác của nhân viên
linh_vuc: -
loai: chung_tu
model: employee.business.trip.request
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Đề nghị đi công tác của nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đề nghị đi công tác của nhân viên
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Bản nháp -> Đã trình -> Đã xác nhận -> Đã duyệt / Đã trả lại / Đã từ chối -> Chi phí đã nộp / Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Confirm, Approve, Reject, Reset To Draft, Send Email
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Expenses

## Hỏi đáp nhanh

#### Đề nghị đi công tác của nhân viên: Làm thế nào để xác nhận bản ghi Đã trình?
Cách hỏi khác: Cách xác nhận Đề nghị đi công tác; Làm sao để xác nhận?
Hệ thống chuyển trạng thái bản ghi sang Đã xác nhận khi người dùng nhấn nút Confirm. Điều kiện là bản ghi phải ở trạng thái Đã trình.
Xem mục Xác nhận.

#### Đề nghị đi công tác của nhân viên: Làm thế nào để phê duyệt bản ghi Đã xác nhận?
Cách hỏi khác: Cách phê duyệt Đề nghị đi công tác; Làm sao để duyệt?
Hệ thống cập nhật trạng thái phê duyệt khi người dùng nhấn nút Approve. Điều kiện là bản ghi phải ở trạng thái Đã xác nhận.
Xem mục Phê duyệt.

#### Đề nghị đi công tác của nhân viên: Làm thế nào để từ chối Đề nghị đi công tác?
Cách hỏi khác: Cách từ chối yêu cầu; Làm sao để Reject?
Hệ thống cập nhật trạng thái từ chối khi người dùng nhấn nút Reject. Điều kiện là trạng thái bản ghi không thuộc Đã xác nhận hoặc Đã trình.
Xem mục Từ chối.

#### Đề nghị đi công tác của nhân viên: Làm thế nào để đưa bản ghi trở lại trạng thái Bản nháp?
Cách hỏi khác: Cách Reset To Draft; Làm sao để đưa về bản nháp?
Hệ thống đưa bản ghi về trạng thái Bản nháp khi người dùng nhấn nút Reset To Draft. Điều kiện là trạng thái bản ghi không thuộc Đã từ chối, Đã trình hoặc Đã hủy.
Xem mục Đảo lại bản nháp.

#### Đề nghị đi công tác của nhân viên: Làm thế nào để gửi email thông báo cho nhân viên?
Cách hỏi khác: Cách gửi email thông báo; Làm sao để gửi email?
Hệ thống gửi email cho từng nhân viên trong danh sách chi phí đi công tác khi người dùng nhấn nút Send Email. Điều kiện là bản ghi phải ở trạng thái Bản nháp hoặc Đã hủy.
Xem mục Gửi email thông báo.

#### Đề nghị đi công tác của nhân viên: Tại sao không thể xác nhận bản ghi?
Cách hỏi khác: Tại sao không bấm được nút Confirm?; Tại sao hệ thống báo lỗi khi xác nhận?
Hệ thống yêu cầu người dùng phải là Quản lý bộ phận hoặc Nhân viên phụ trách chi phí nhân sự. Hệ thống sẽ báo lỗi "You must be department manager or expense officer to confirm." nếu không đủ quyền.
Xem mục Confirm.

#### Đề nghị đi công tác của nhân viên: Tại sao không thể phê duyệt bản ghi?
Cách hỏi khác: Tại sao không bấm được nút Approve?; Tại sao không duyệt được?
Hệ thống yêu cầu người dùng phải thuộc nhóm nhân viên quản lý chi phí. Hệ thống sẽ báo lỗi "You must be a expense officer to approve." nếu không đủ quyền.
Xem mục Approve.

#### Đề nghị đi công tác của nhân viên: khi thay đổi Nhân viên/ Người yêu cầu thì trường nào thay đổi?
Cách hỏi khác: đổi người yêu cầu thì trường nào tự nhảy?; thay đổi nhân viên thì gì tự điền?
Hệ thống tự điền Đề nghị phòng ban khi người dùng chọn hoặc đổi trường Nhân viên/ Người yêu cầu.
Xem mục Giá trị tự động điền.

#### Đề nghị đi công tác của nhân viên: ai có quyền xác nhận và phê duyệt?
Cách hỏi khác: ai được xác nhận?; ai được duyệt?
Người dùng phải có quyền là Quản lý bộ phận hoặc Nhân viên phụ trách chi phí nhân sự để xác nhận. Nhóm quyền cho phép phê duyệt chưa xác định [?].
Xem mục nút bấm và chức năng.

#### Đề nghị đi công tác của nhân viên: hệ thống có tự động tạo báo cáo chi phí không?
Cách hỏi khác: phê duyệt xong có tạo báo cáo không?; có tạo báo cáo chi phí không?
Khi phê duyệt Đề nghị đi công tác của nhân viên, hệ thống thực hiện tạo Báo cáo chi phí. Các bút toán hoặc phiếu kho phát sinh chưa xác định [?].
Xem mục Liên kết phân hệ khác.

#### Đề nghị đi công tác của nhân viên: nút Send Email có tác dụng gì?
Cách hỏi khác: gửi email làm gì?; nút gửi email hoạt động thế nào?
Hệ thống lấy mẫu email từ cấu hình mẫu email chi tiết chuyến công tác, duyệt danh sách chi phí đi công tác của nhân viên và gửi email cho từng nhân viên trong danh sách. Mỗi nhân viên chỉ nhận một email duy nhất.
Xem mục nút bấm và chức năng.

#### Đề nghị đi công tác của nhân viên: các trường nào không được sửa sau khi đã lưu?
Cách hỏi khác: trường nào bị khóa?; cái nào không cho sửa?
Tên, Công ty, Tiền tệ, Được xác nhận bởi, Đã duyệt bởi và Ngày đề nghị không cho sửa ở tất cả các trạng thái.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở menu theo đường dẫn: Expenses ‣ My Expenses ‣ Business Trip.

Các danh mục cần khai báo trước bao gồm:
* Nhân viên/ Người yêu cầu
* Đề nghị phòng ban
* Công ty
* Tiền tệ
* Được xác nhận bởi
* Đã duyệt bởi
* Tài khoản phân tích
* Trạng thái
* Quốc gia
* Công tác bằng
* Trả lại bởi
* Chế độ công tác khứ hồi
* Đại lý Visa
* Đại lý đặt vé

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Bản nháp -> Đã trình -> Đã xác nhận -> Đã duyệt / Đã trả lại / Đã từ chối -> Chi phí đã nộp / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Bản nháp | Đã trình | Submit | Chưa xác định [?] | Trạng thái khác Bản nháp |
| Đã trình | Đã xác nhận | Confirm | Chưa xác định [?] | Trạng thái khác Đã trình |
| Đã xác nhận | Đã duyệt | Approve | Chưa xác định [?] | Trạng thái khác Đã xác nhận |
| Đã xác nhận | Đã từ chối | Reject | Chưa xác định [?] | Trạng thái không thuộc (Đã xác nhận, Đã trình) |
| Bản nháp | Bản nháp | Reset To Draft | Chưa xác định [?] | Trạng thái không thuộc (Đã từ chối, Đã trình, Đã hủy) |
| Bản nháp | Bản nháp | Send Email | Chưa xác định [?] | Trạng thái thuộc (Bản nháp, Đã hủy) |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Business Trip.
2. Chọn tạo mới Đề nghị đi công tác của nhân viên.
3. Nhập các thông tin bắt buộc:
   - Nhân viên/ Người yêu cầu
   - Công ty
   - Đề nghị ngày khởi hành
   - Ngày hoàn trả
4. Nhấn nút Submit để lưu và chuyển trạng thái.
Kết quả: Hệ thống tạo mới bản ghi với trạng thái Bản nháp.

### Xác nhận
1. Mở bản ghi Đề nghị đi công tác của nhân viên ở trạng thái Đã trình.
2. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang Đã xác nhận.

### Phê duyệt
1. Mở bản ghi Đề nghị đi công tác của nhân viên ở trạng thái Đã xác nhận.
2. Nhấn nút Approve.
Kết quả: Hệ thống cập nhật trạng thái phê duyệt.

### Từ chối
1. Mở bản ghi Đề nghị đi công tác của nhân viên ở trạng thái không thuộc Đã xác nhận hoặc Đã trình.
2. Nhấn nút Reject.
Kết quả: Hệ thống cập nhật trạng thái từ chối.

### Đảo lại bản nháp
1. Mở bản ghi Đề nghị đi công tác của nhân viên ở trạng thái không thuộc Đã từ chối, Đã trình hoặc Đã hủy.
2. Nhấn nút Reset To Draft.
Kết quả: Hệ thống đưa bản ghi về trạng thái Bản nháp.

### Gửi email thông báo
1. Mở bản ghi Đề nghị đi công tác của nhân viên ở trạng thái Bản nháp hoặc cancel.
2. Nhấn nút Send Email.
3. Xác nhận thông báo "Send email to employees now?".
Kết quả: Hệ thống gửi email cho nhân viên.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản phê duyệt đề nghị đi công tác

Nhân viên tạo Đề nghị đi công tác với trạng thái Bản nháp. Nhân viên nhấn nút Submit để chuyển trạng thái sang Đã trình. Hệ thống kiểm tra thông tin chuyến đi và cập nhật trạng thái.

Người quản lý kiểm tra và nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.

Người quản lý nhấn nút Approve để phê duyệt. Hệ thống chuyển trạng thái sang Đã duyệt và tự động tạo Báo cáo chi phí.

Số liệu minh họa:
- Nhân viên đi công tác từ ngày 01/01 đến ngày 03/01.
- Hệ thống tự điền trạng thái Đã trình sau khi nhấn Submit.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ hành động này.

### Kịch bản từ chối đề nghị đi công tác

Nhân viên tạo Đề nghị đi công tác với trạng thái Bản nháp. Nhân viên nhấn nút Submit để chuyển trạng thái sang Đã trình.

Người quản lý kiểm tra và nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.

Người quản lý nhấn nút Reject để từ chối đề nghị. Hệ thống cập nhật trạng thái thành Đã từ chối và thực hiện kiểm tra thông tin chuyến đi.

Số liệu minh họa:
- Nhân viên đề xuất đi công tác tại TP.HCM.
- Hệ thống tự điền trạng thái Đã từ chối.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
- Hệ thống không sinh chứng từ mới trong kịch bản này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (39 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên đề nghị công tác | Tùy chỉnh Xboss |
| Nhân viên/ Người yêu cầu | Employee/Requester | Người gửi yêu cầu công tác | Tùy chỉnh Xboss |
| Đề nghị phòng ban | Request Department | Phòng ban đề xuất yêu cầu | Tùy chỉnh Xboss |
| Công ty | Company | Công ty thực hiện yêu cầu | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ sử dụng | Tùy chỉnh Xboss |
| Được xác nhận bởi | Confirmed By | Người xác nhận yêu cầu | Tùy chỉnh Xboss |
| Đã duyệt bởi | Approved By | Người phê duyệt yêu cầu | Tùy chỉnh Xboss |
| Ngày đề nghị | Request Date | Ngày gửi đề nghị | Tùy chỉnh Xboss |
| Xác nhận ngày | Confirm Date | Ngày xác nhận yêu cầu | Tùy chỉnh Xboss |
| Ngày phê duyệt | Approved Date | Ngày phê duyệt yêu cầu | Tùy chỉnh Xboss |
| Mục đích công tác | Travel Purpose | Mục đích của chuyến công tác | Tùy chỉnh Xboss |
| Tài khoản phân tích | Analytic Account | Tài khoản phân tích chi phí | Tùy chỉnh Xboss |
| Từ Vị trí | From Location | Địa điểm khởi hành | Tùy chỉnh Xboss |
| Vị trí đến | To Location | Địa điểm đến | Tùy chỉnh Xboss |
| Thành phố | City | Thành phố khởi hành | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái bang bang | Tùy chỉnh Xboss |
| Quốc gia | Country | Quốc gia khởi hành | Tùy chỉnh Xboss |
| Đường | Street | Đường đến | Tùy chỉnh Xboss |
| Đường | Street2 | Đường đến bổ sung | Tùy chỉnh Xboss |
| Thành phố | City | Thành phố đến | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái bang | Tùy chỉnh Xboss |
| Quốc gia | Country | Quốc gia đến | Tùy chỉnh Xboss |
| Mã bưu chính | Zip | Mã bưu chính | Tùy chỉnh Xboss |
| Đề nghị ngày khởi hành | Request Departure Date | Ngày khởi hành dự kiến | Tùy chỉnh Xboss |
| Ngày hoàn trả | Request Return Date | Ngày hoàn trả dự kiến | Tùy chỉnh Xboss |
| Công tác bằng | Travel By | Phương thức di chuyển đi | Tùy chỉnh Xboss |
| Trả lại bởi | Return By | Phương thức di chuyển về | Tùy chỉnh Xboss |
| Chế độ công tác khứ hồi | Return Mode Of Travel | Chế độ công tác khứ hồi | Tùy chỉnh Xboss |
| Điện thoại/ Di động | Phone/Mobile | Số điện thoại liên hệ | Tùy chỉnh Xboss |
| E-mail | Email | Địa chỉ thư điện tử | Tùy chỉnh Xboss |
| Ngày khởi hành | Available Departure Date | Ngày khởi hành thực tế | Tùy chỉnh Xboss |
| Ngày trở lại | Available Return Date | Ngày trở lại thực tế | Tùy chỉnh Xboss |
| Công tác bằng | Travel By | Phương thức di chuyển đi | Tùy chỉnh Xboss |
| Trả lại bởi | Return By | Phương thức di chuyển về | Tùy chỉnh Xboss |
| Đại lý Visa | Visa Agent | Đại lý hỗ trợ Visa | Tùy chỉnh Xboss |
| Đại lý đặt vé | Ticket Booking Agent | Đại lý đặt vé | Tùy chỉnh Xboss |
| Trạng thái | States | Trạng thái hiện tại của yêu cầu | Tùy chỉnh Xboss |
| Chi tiết | Details | Danh sách chi phí đi lại | Tùy chỉnh Xboss |
| Bảng chi phí đi lại của nhân viên | Employee Travel Expense Sheet Ids | Danh sách báo cáo chi phí | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Hệ thống điền | - | - | Không sửa tay |
| Nhân viên/ Người yêu cầu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Bản nháp |
| Đề nghị phòng ban | Người dùng nhập | điền khi đổi Nhân viên/ Người yêu cầu | - | Khóa khi Trạng thái khác Bản nháp |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Tiền tệ | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Được xác nhận bởi | Hệ thống điền | - | - | Không sửa tay |
| Đã duyệt bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày đề nghị | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Xác nhận ngày | Hệ thống điền | - | - | Không sửa tay |
| Ngày phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Mục đích công tác | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (Bản nháp, Đã trình) |
| Tài khoản phân tích | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (Bản nháp, Đã trình) |
| Từ Vị trí | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí đến | Người dùng nhập | - | - | Luôn sửa được |
| Thành phố | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia | Người dùng nhập | - | - | Luôn sửa được |
| Đường | Người dùng nhập | - | - | Luôn sửa được |
| Đường | Người dùng nhập | - | - | Luôn sửa được |
| Thành phố | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia | Người dùng nhập | - | - | Luôn sửa được |
| Mã bưu chính | Người dùng nhập | - | - | Luôn sửa được |
| Đề nghị ngày khởi hành | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Bản nháp |
| Ngày hoàn trả | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Bản nháp |
| Công tác bằng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Bản nháp |
| Trả lại bởi | Người dùng nhập | - | - | Khóa khi Trạng thái khác Bản nháp |
| Chế độ công tác khứ hồi | Người dùng nhập | - | - | Luôn sửa được |
| Điện thoại/ Di động | Người dùng nhập | - | - | Khóa khi Trạng thái khác Bản nháp |
| E-mail | Người dùng nhập | - | - | Khóa khi Trạng thái khác Bản nháp |
| Ngày khởi hành | Người dùng nhập | - | - | Luôn sửa được |
| Ngày trở lại | Người dùng nhập | - | - | Luôn sửa được |
| Công tác bằng | Người dùng nhập | - | - | Luôn sửa được |
| Trả lại bởi | Người dùng nhập | - | - | Luôn sửa được |
| Đại lý Visa | Người dùng nhập | - | - | Luôn sửa được |
| Đại lý đặt vé | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định Bản nháp | - | Luôn sửa được |
| Chi tiết | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (Bản nháp, Đã trình) |
| Bảng chi phí đi lại của nhân viên | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bản nháp | Chứng từ chưa được kiểm tra |
| Đã trình | - |
| Đã xác nhận | Chứng từ đã được người quản lý xác nhận |
| Đã duyệt | Chứng từ đã được phê duyệt |
| Đã trả lại | Chứng từ đã được yêu cầu chỉnh sửa |
| Đã từ chối | Chứng sử dụng không hợp lệ |
| Chi phí đã nộp | Chứng từ đã được thanh toán |
| Đã hủy | Chứng từ không còn giá trị |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]
- Tiền tệ: mặc định tính lúc tạo mới [Code]
- Ngày đề nghị: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Bản nháp

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhân viên/ Người yêu cầu: hệ thống điền Đề nghị phòng ban

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Trạng thái khác Bản nháp | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Trạng thái khác Đã trình | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi Trạng thái không thuộc (Đã xác nhận, Đã trình) | - | Tùy chỉnh Xboss | có |
| Send Email | ẩn khi Trạng thái thuộc (Bản nháp, cancel) | - | Tùy chỉnh Xboss | có |
| Reset To Draft | ẩn khi Trạng thái không thuộc (Đã từ chối, Đã trình, Đã hủy) | - | Tùy chỉnh Xboss | có |

#### Submit
- Kích hoạt: nút Submit trên Đề nghị đi công tác của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Bản nháp
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã trình
  2. Hệ thống thực hiện kiểm tra thông tin chuyến đi
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã trình; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Send Email
- Kích hoạt: nút Send Email trên Đề nghị đi công tác của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái thuộc (Bản nháp, Đã hủy).
- Các bước xử lý:
  1. Hệ thống lấy mẫu email từ cấu hình mẫu email chi tiết chuyến công tác.
  2. Hệ thống duyệt danh sách chi phí đi công tác của nhân viên.
  3. Hệ thống gửi email cho từng nhân viên trong danh sách chi phí đi công tác, mỗi nhân viên chỉ nhận một email duy nhất.
- Dữ liệu tự lấy: mẫu email lấy từ cấu hình mẫu email chi tiết chuyến công tác
- Kết quả: không có
- Tác động phụ: gửi email cho nhân viên
- Hoàn tác: không hoàn tác được

#### Reject
- Kích hoạt: nút Reject trên Đề nghị đi công tác của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Đã xác nhận, Đã trình)
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã từ chối
  2. Hệ thống thực hiện kiểm tra thông tin chuyến đi
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã từ chối; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset To Draft
- Kích hoạt: nút Reset To Draft trên Đề nghị đi công tác của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Đã từ chối, Đã trình, Đã hủy)
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái về Bản nháp
  2. Hệ thống thực hiện kiểm tra thông tin chuyến đi
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Bản nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Đề nghị đi công tác của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã trình. Thiếu thì hệ thống báo "You must be department manager or expense officer to confirm."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng hiện tại có phải là Quản lý bộ phận hoặc Nhân viên phụ trách chi phí nhân sự hay không.
  2. Hệ thống cập nhật Trạng thái thành Đã xác nhận.
  3. Hệ thống cập nhật Ngày xác nhận là thời điểm hiện tại.
  4. Hệ thống cập nhật Người xác nhận là người dùng hiện tại.
  5. Hệ thống thực hiện kiểm tra thông tin chuyến đi.
- Dữ liệu tự lấy: Ngày xác nhận lấy từ thời gian hiện tại; Người xác nhận lấy từ người dùng hiện tại
- Kết quả: Trạng thái đổi giá trị thành Đã xác nhận; sinh Đề nghị đi công tác của nhân viên ở trạng thái Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Đề nghị đi công tác của nhân viên
- Ai được chạy: nhóm quyền chưa xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái khác Đã xác nhận. Thiếu thì hệ thống báo "You must be a expense officer to approve."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền người dùng thuộc nhóm nhân viên quản lý chi phí
  2. Hệ thống cập nhật trạng thái thành Đã duyệt
  3. Hệ thống ghi nhận ngày duyệt và người duyệt
  4. Hệ thống thực thi quy trình duyệt chi phí
  5. Hệ thống kiểm tra thông tin chuyến đi
- Dữ liệu tự lấy: Ngày duyệt lấy từ thời điểm hiện tại; Người duyệt lấy từ người dùng hiện tại
- Kết quả: Trạng thái đổi thành Đã duyệt; sinh chứng từ ở trạng thái Đã duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện tạo bản ghi mới
  2. Hệ thống thực hiện kiểm tra thông tin chuyến đi
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Tất cả các trạng thái | Không sửa tay |
| Nhân viên/ Người yêu cầu | Bản nháp | Cho phép sửa |
| Nhân viên/ Người yêu cầu | Khác Bản nháp | Khóa |
| Đề nghị phòng ban | Bản nháp | Cho phép sửa |
| Đề nghị phòng ban | Khác Bản nháp | Khóa |
| Công ty | Tất cả các trạng thái | Không sửa tay |
| Tiền tệ | Tất cả các trạng thái | Không sửa tay |
| Được xác nhận bởi | Tất cả các trạng thái | Không sửa tay |
| Đã duyệt bởi | Tất cả các trạng thái | Không sửa tay |
| Ngày đề nghị | Tất cả các trạng thái | Không sửa tay |
| Xác nhận ngày | Tất cả các trạng thái | Không sửa tay |
| Ngày phê duyệt | Tất cả các trạng thái | Không sửa tay |
| Mục đích công tác | Bản nháp, Đã trình | Cho phép sửa |
| Mục đích công tác | Khác Bản nháp, Đã trình | Khóa |
| Tài khoản phân tích | Bản nháp, Đã trình | Cho phép sửa |
| Tài khoản phân tích | Khác Bản nháp, Đã trình | Khóa |
| Đề nghị ngày khởi hành | Bản nháp | Cho phép sửa |
| Đề nghị ngày khởi hành | Khác Bản nháp | Khóa |
| Ngày hoàn trả | Bản nháp | Cho phép sửa |
| Ngày hoàn trả | Khác Bản nháp | Khóa |
| Công tác bằng | Bản nháp | Cho phép sửa |
| Công tác bằng | Khác Bản nháp | Khóa |
| Trả lại bởi | Bản nháp | Cho phép sửa |
| Trả lại bởi | Khác Bản nháp | Khóa |
| Điện thoại/ Di động | Bản nháp | Cho phép sửa |
| Điện thoại/ Di động | Khác Bản nháp | Khóa |
| E-mail | Bản nháp | Cho phép sửa |
| E-mail | Khác Bản nháp | Khóa |
| Chi tiết | Bản nháp, Đã trình | Cho phép sửa |
| Chi tiết | Khác Bản nháp, Đã trình | Khóa |

Thêm và xóa chứng từ
*   Thêm: Cho phép thêm mới khi trạng thái là Bản nháp.
*   Xóa: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

Khi phê duyệt Đề nghị đi công tác của nhân viên, hệ thống thực hiện tạo Báo cáo chi phí.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ hành động này.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo Đề nghị đi công tác của nhân viên

Truy cập và quyền xem
Người dùng mở báo cáo từ danh sách Đề nghị đi công tác của nhân viên. Quyền xem báo cáo được quy định theo quyền truy cập vào model Đề nghị đi công tác của nhân viên.

Tham số lọc
Không có.

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các bản ghi Đề nghị đi công tác của nhân viên. Người dùng chọn các bản ghi cần in từ danh sách trước khi xuất báo cáo.

Định dạng và khổ giấy
Báo cáo sử dụng định dạng PDF với khổ giấy A4 nằm ngang.

Cách thức in
Hệ thống in nhiều bản ghi ra một tài liệu.

Ngôn ngữ in
Không có.

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập vào dữ liệu được xác định bởi quyền trên mô hình và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người dùng trong nhóm; quy tắc toàn cục yêu cầu thỏa mãn đồng thời, quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Mô hình có trường Công ty và có quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo quy trình nghiệp vụ.

Nhóm người dùng cơ bản có quyền Đọc, Ghi, Tạo và Xóa đối với yêu cầu đi công tác. Vai trò của người dùng được xác định dựa trên các nhóm được gán cho họ. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết | Danh sách dòng con của chứng từ | Chi phí |
| Bảng chi phí đi lại của nhân viên | Danh sách dòng con của chứng từ | Báo cáo chi phí |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-025 | Hệ thống sử dụng quyền hệ thống để thực hiện hành động phê duyệt chi phí sau khi trạng thái đơn yêu cầu chuyến đi được cập nhật thành đã phê duyệt. | Việc sử dụng quyền hệ thống đảm bảo quy trình phê duyệt chi phí quy chuẩn cho toàn bộ đơn yêu cầu chuyến đi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_business_trip_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-026 | Trường Xác nhận bởi không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_business_trip_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các quy trình tự động hoặc báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/employee_business_trip_request.md](../../_tech/nhan_su_luong/employee_business_trip_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
