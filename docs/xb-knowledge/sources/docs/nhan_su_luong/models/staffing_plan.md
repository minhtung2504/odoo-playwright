---
title: Kế hoạch nhân sự tùy chỉnh
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: staffing.plan.custom
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Kế hoạch nhân sự tùy chỉnh

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch nhân sự tùy chỉnh dùng để lập kế hoạch công việc và năm cho nhân sự.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Bản nháp sang Đã xác nhận sang Tán thành sang Xong hoặc Đã hủy hoặc Vật bị loại bỏ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Reject, Done, Cancel, Reset to Draft và Xóa.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kế hoạch nhân sự tùy chỉnh: Nút Confirm có tác dụng gì?
Cách hỏi khác: Bấm nút Confirm thì hệ thống làm gì?
Hệ thống cập nhật trạng thái thành Đã xác nhận, cập nhật Người xác nhận là người dùng hiện tại và Ngày xác nhận là ngày hiện tại. Xem mục Confirm.

#### Kế hoạch nhân sự tùy chỉnh: Tại sao không thể xóa bản ghi kế hoạch nhân sự?
Cách hỏi khác: Tại sao không xóa được?; Lỗi xóa bản ghi
Hệ thống chỉ cho phép xóa bản ghi khi trạng thái của kế hoạch nhân sự là Bản nháp. Nếu trạng thái khác Bản nháp, hệ thống báo lỗi "You can delete only draft entry.". Xem mục Xóa.

#### Kế hoạch nhân sự tùy chỉnh: Nút Reject dùng để làm gì?
Cách hỏi khác: Bấm nút Reject thì hệ thống làm gì?
Hệ thống cập nhật trạng thái thành Vật bị loại bỏ, ghi nhận người từ chối và ngày từ chối, đồng thời xóa các chi tiết kế hoạch nhân sự liên quan. Xem mục Reject.

#### Kế hoạch nhân sự tùy chỉnh: Làm thế nào để hoàn thành một kế hoạch nhân sự?
Cách hỏi khác: Nút Done; Hoàn thành kế hoạch
Hệ thống cập nhật trạng thái thành Xong, cập nhật người thực hiện và ngày thực hiện, xóa các chi tiết kế hoạch nhân sự hiện tại và tạo mới các chi tiết kế hoạch nhân sự. Xem mục Done.

#### Kế hoạch nhân sự tùy chỉnh: Khi nhấn nút Cancel, hệ thống sẽ xử lý như thế nào?
Cách hỏi khác: Bấm nút Cancel; Hủy kế hoạch
Hệ thống cập nhật trạng thái thành Đã hủy, ghi nhận người hủy và ngày hủy, đồng thời xóa các chi tiết kế hoạch nhân sự liên quan. Xem mục Cancel.

#### Kế hoạch nhân sự tùy chỉnh: Nút Approve có tác dụng gì?
Cách hỏi khác: Bấm nút Approve thì hệ thống làm gì?
Hệ thống cập nhật trạng thái thành Tán thành, ghi nhận người phê duyệt là người dùng hiện tại và ghi nhận ngày phê duyệt là ngày hiện tại. Xem mục Approve.

#### Kế hoạch nhân sự tùy chỉnh: Kế hoạch nhân sự tự động điền: Trường Năm tự điền như thế nào?
Cách hỏi khác: Trường Năm tự điền từ đâu?; Năm tự điền như thế nào?
Trường Năm tự điền lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Kế hoạch nhân sự tùy chỉnh: Kế hoạch nhân sự tự động điền: Khi đổi Năm thì hệ thống điền gì?
Cách hỏi khác: Đổi Năm thì hệ thống điền gì?; Khi đổi Năm thì các trường nào thay đổi?
Khi đổi Năm, hệ thống tự điền trường Từ ngày và Đến ngày.
Xem mục Giá trị tự động điền.

#### Kế hoạch nhân sự tùy chỉnh: Kế hoạch nhân sự tự động điền: Khi đổi Phòng ban hệ thống điền gì?
Cách hỏi khác: Đổi Phòng ban thì hệ thống điền gì?; Khi đổi Phòng ban thì trường nào thay đổi?
Khi đổi Phòng ban, hệ thống điền Chi tiết định biên nhân sự.
Xem mục Giá trị tự động điền.

#### Kế hoạch nhân sự tùy chỉnh: Kế hoạch nhân sự tự động điền: Khi đổi Chi tiết định biên nhân sự hệ thống điền gì?
Cách hỏi khác: Đổi Chi tiết định biên nhân sự thì hệ thống điền gì?; Khi đổi Chi tiết định biên nhân sự thì trường nào thay đổi?
Khi đổi Chi tiết định biên nhân sự, hệ thống điền Vị trí.
Xem mục Giá trị tự động điền.

#### Kế hoạch nhân sự tùy chỉnh: Kế hoạch nhân sự phân quyền: Ai có quyền chỉnh sửa kế hoạch nhân sự?
Cách hỏi khác: Ai được quyền chỉnh sửa kế hoạch nhân sự?; Ai có quyền sửa bản ghi?
Nhóm người dùng có quyền xem, tạo, chỉnh sửa và xóa bản ghi kế hoạch nhân sự. Các quyền cụ thể cho từng vai trò chưa xác định [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu theo đường dẫn: Tuyển dụng ‣ Kế hoạch nhân sự ‣ Kế hoạch nhân sự.

Các danh mục cần khai báo trước:
- Phòng ban
- Được giao cho
- Công ty
- Được xác nhận bởi
- Được chấp thuận bởi
- Bị từ chối bởi
- Được thực hiện bởi
- Đã hủy bỏ bởi

Các tham số cần bật: không có.

Cách cấp số chứng từ: Hệ thống tự động cấp số theo định dạng STAFFING/PLAN/ kèm theo số thứ tự có độ dài 5 ký tự.

## Quy trình

Bản nháp -> Đã xác nhận -> Tán thành -> Xong / Đã hủy / Vật bị loại bỏ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Bản nháp | Đã xác nhận | Confirm | - | Trạng thái không thuộc Bản nháp [?] |
| Bản nháp | Đã hủy | Cancel | - | Trạng thái không thuộc Bản nháp [?] |
| Đã xác nhận | Tán thành | Approve | - | Trạng thái không thuộc Đã xác nhận [?] |
| Đã xác nhận | Vật bị loại bỏ | Reject | - | Trạng thái không thuộc Đã xác nhận [?] |
| Tán thành | Xong | Done | - | Trạng thái không thuộc Tán thành [?] |
| Đã hủy | Bản nháp | Reset to Draft | - | Trạng thái không thuộc Đã hủy [?] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Staffing Plans.
2. Chọn tạo mới kế hoạch nhân sự.
3. Nhập thông tin vào các trường Kế hoạch công việc và Năm.
4. Nhấn lưu để tạo bản ghi mới.
Kết quả: Hệ thống tạo mới bản ghi với số chứng từ thuộc dãy STAFFING/PLAN/.

### Xác nhận
1. Mở bản ghi kế hoạch nhân sự ở trạng thái Bản nháp.
2. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang Đã xác nhận.

### Phê duyệt
1. Mở bản ghi kế hoạch nhân sự ở trạng thái Đã xác nhận.
2. Nhấn nút Approve.
Kết quả: Hệ thống cập nhật trạng thái bản ghi.

### Từ chối
1. Mở bản ghi kế hoạch nhân sự ở trạng thái Đã xác nhận.
2. Nhấn nút Reject.
Kết quả: Hệ thống cập nhật trạng thái bản ghi.

### Hoàn thành
1. Mở bản ghi kế hoạch nhân sự ở trạng trị Tán thành.
2. Nhấn nút Done.
Kết quả: Hệ thống cập nhật trạng thái bản ghi.

### Hủy
1. Mở bản ghi kế hoạch nhân sự ở trạng thái Bản nháp.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang Đã hủy.

### Đưa về bản nháp
1. Mở bản ghi kế hoạch nhân sự ở trạng thái Đã hủy.
2. Nhấn nút Reset to Draft.
Kết quả: Hệ thống chuyển trạng thái bản ghi về Bản nháp.

## Kịch bản minh họa

Kế hoạch nhân sự được khởi tạo với trạng thái Bản nháp. Người dùng thực hiện các bước sau:
1. Chọn nút Confirm để chuyển trạng thái sang Đã xác nhận.
2. Chọn nút Approve để chuyển trạng thái sang Tán thành.
3. Chọn nút Done để hoàn tất quy trình.

Các bước xử lý của hệ thống:
- Hệ thống cập nhật trạng thái qua các bước: Bản nháp $\rightarrow$ Đã xác nhận $\rightarrow$ Tán thành $\rightarrow$ Xong.
- Tại bước chọn nút Done, hệ thống tự động cập nhật người thực hiện và ngày thực hiện từ người dùng hiện tại.
- Hệ thống xóa các chi tiết kế hoạch nhân sự hiện tại và tạo mới các chi tiết kế hoạch nhân sự khi chuyển sang trạng thái Xong.
- Hệ thống không sinh chứng từ mới và không có bút toán Nợ/Có nào được tạo (bút toán Nợ/Có theo trường cấu hình).

### Kịch bản từ chối kế hoạch nhân sự

Kế hoạch nhân sự đang ở trạng thái Đã xác nhận. Người quản lý thực hiện từ chối kế hoạch:
1. Chọn nút Reject để chuyển trạng thái sang Vật bị loại bỏ.

Các bước xử lý của hệ thống:
- Hệ thống cập nhật trạng thái thành Vật bị loại bỏ.
- Hệ thống tự động lấy người từ chối từ người dùng hiện tại và ngày từ chối từ ngày hiện tại.
- Hệ thống xóa các chi tiết kế hoạch nhân sự liên quan đến kế hoạch này.
- Hệ thống không sinh chứng từ mới và không có bút toán Nợ/Có nào được tạo (bút toán Nợ/Có theo trường cấu hình).

> **Lưu ý:** Các thao tác Reject và Done không thể hoàn tác được.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (25 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số | Number | - | Tùy chỉnh Xboss |
| Kế hoạch công việc | Job Plan | Đặt tên cho kế hoạch công việc. | Tùy chỉnh Xboss |
| Năm | Year | Ghi nhận năm thực hiện kế hoạch. | Tùy chỉnh Xboss |
| Vị trí | Jobs | Chọn các vị trí công việc cần định biên. | Tùy chỉnh Xboss |
| Loại | Period Type | Chọn loại kỳ hạn của kế hoạch. | Tùy chỉnh Xboss |
| Từ ngày | From Date | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | To Date | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban quản lý. | Tùy chỉnh Xboss |
| Được giao cho | Assigned To | Chọn người chịu trách nhiệm thực hiện. | Tùy chỉnh Xboss |
| Trạng thái | Status | Hiển thị trạng thái hiện tại của kế hoạch. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Ngày tạo | Create Date | Ghi nhận ngày tạo bản ghi. | Tùy chỉnh Xboss |
| Bình luận | Comment | Nhập nội dung bình luận. | Tùy chỉnh Xboss |
| Chi tiết định biên nhân sự | Staffing Plan Details | Xem danh sách chi tiết định biên nhân sự. | Tùy chỉnh Xboss |
| Được xác nhận bởi | Confirmed By | Ghi nhận người xác nhận. | Tùy chỉnh Xboss |
| Ngày xác nhận | Confirmed Date | Ghi nhận ngày xác nhận. | Tùy chỉnh Xboss |
| Được chấp thuận bởi | Approved By | Ghi nhận người phê duyệt. | Tùy chỉnh Xboss |
| Ngày phê duyệt | Approved Date | Ghi nhận ngày phê duyệt. | Tùy chỉnh Xboss |
| Bị từ chối bởi | Rejected By | Ghi nhận người từ chối. | Tùy chỉnh Xboss |
| Ngày từ chối | Rejected Date | Ghi nhận ngày từ chối. | Tùy chỉnh Xboss |
| Được thực hiện bởi | Done By | Ghi nhận người hoàn thành. | Tùy chỉnh Xboss |
| Ngày hoàn thành | Done Date | Ghi nhận ngày hoàn thành. | Tùy chỉnh Xboss |
| Đã hủy bỏ bởi | Cancelled By | Ghi nhận người hủy bỏ. | Tùy chỉnh Xboss |
| Ngày hủy bỏ | Cancelled Date | Ghi nhận ngày hủy bỏ. | Tùy chỉnh Xboss |
| Department Type | Department Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Kế hoạch công việc | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái không thuộc Bản nháp |
| Năm | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Khóa khi Trạng thái không thuộc Bản nháp |
| Vị trí | Tự tính | điền khi đổi Chi tiết định biên nhân sự; tự tính từ Chi tiết định biên nhân sự | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Tháng | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Từ ngày | Người dùng nhập | điền khi đổi Năm | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Đến ngày | Người dùng nhập | điền khi đổi Năm | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Phòng ban | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Được giao cho | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Trạng thái | Người dùng nhập | mặc định Bản nháp | - | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Ngày tạo | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Bình luận | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Chi tiết định biên nhân sự | Người dùng nhập | điền khi đổi Phòng ban | - | Khóa khi Trạng thái không thuộc Bản nháp |
| Được xác nhận bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày xác nhận | Hệ thống điền | - | - | Không sửa tay |
| Được chấp thuận bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Bị từ chối bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày từ chối | Hệ thống điền | - | - | Không sửa tay |
| Được thực hiện bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày hoàn thành | Hệ thống điền | - | - | Không sửa tay |
| Đã hủy bỏ bởi | Hệ thống điền | - | - | Không sửa tay |
| Ngày hủy bỏ | Hệ thống điền | - | - | Không sửa tay |
| Department Type | Tự lấy | lấy từ Phòng ban | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Quý | Chứng từ cho kỳ Quý |
| Tháng | Chứng từ cho kỳ Tháng |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bản nháp | - |
| Đã xác nhận | - |
| Tán thành | - |
| Xong | - |
| Đã hủy | - |
| Vật bị loại bỏ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số: mặc định tính lúc tạo mới [Code]
- Loại: mặc định Tháng
- Trạng thái: mặc định Bản nháp
- Công ty: mặc định tính lúc tạo mới [Code]
- Ngày tạo: mặc định tính lúc tạo mới [Code]
- Năm: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Phòng ban: hệ thống điền Chi tiết định biên nhân sự
- Khi đổi Chi tiết định biên nhân sự: hệ thống điền Vị trí
- Khi đổi Năm: hệ thống điền Từ ngày, Đến ngày

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái không thuộc Bản nháp | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái không thuộc Bản nháp | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái không thuộc Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi Trạng thái không thuộc Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi Trạng thái không thuộc Tán thành | - | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái không thuộc Đã hủy | - | Tùy chỉnh Xboss | có |

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Đã hủy
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Bản nháp
  2. Hệ thống xóa bỏ các bản ghi chi tiết kế hoạch nhân sự liên quan đến kế hoạch này
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Bản nháp; các trường xác nhận, ngày xác nhận, phê duyệt, ngày phê duyệt, hoàn thành, ngày hoàn thành, hủy, ngày hủy, loại bỏ, ngày loại bỏ đều được xóa bỏ; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reject
- Kích hoạt: nút Reject trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Đã xác nhận
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Vật bị loại bỏ
  2. Hệ thống ghi nhận người từ chối và ngày từ chối
  3. Hệ thống xóa các chi tiết kế hoạch nhân sự liên quan
- Dữ liệu tự lấy: Người từ chối lấy từ người dùng hiện tại; Ngày từ chối lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Vật bị loại bỏ; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Tán thành
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Xong
  2. Hệ thống cập nhật người thực hiện và ngày thực hiện
  3. Hệ thống xóa các chi tiết kế hoạch nhân sự hiện tại
  4. Hệ thống tạo mới các chi tiết kế hoạch nhân sự
- Dữ liệu tự lấy: người thực hiện lấy từ người dùng hiện tại; ngày thực hiện lấy từ ngày hiện tại
- Kết quả: trạng thái đổi thành Xong; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Bản nháp.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Đã xác nhận
  2. Hệ thống cập nhật Người xác nhận là người dùng hiện tại
  3. Hệ thống cập nhật Ngày xác nhận là ngày hiện tại
- Dữ liệu tự lấy: Người xác nhận lấy từ người dùng hiện tại; Ngày xác nhận lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi giá trị thành Đã xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Bản nháp.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã hủy
  2. Hệ thống ghi nhận người hủy và ngày hủy
  3. Hệ thống xóa các chi tiết kế hoạch nhân sự liên quan
- Dữ liệu tự lấy: Người hủy lấy từ người dùng hiện tại; Ngày hủy lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Kế hoạch nhân sự tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc Đã xác nhận
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Tán thành
  2. Hệ thống ghi nhận người phê duyệt là người dùng hiện tại
  3. Hệ thống ghi nhận ngày phê duyệt là ngày hiện tại
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Tán thành; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Bản nháp. Thiếu thì hệ thống báo "You can delete only draft entry."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Kế hoạch nhân sự tùy chỉnh.
  2. Nếu trạng thái khác Bản nháp, hệ thống dừng xử lý và báo lỗi.
  3. Nếu trạng thái là Bản nháp, hệ thống thực hiện xóa bản ghi.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: xóa bản ghi; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không có.
- Các bước xử lý:
  1. Hệ thống gọi hàm tạo mới chuẩn của Odoo.
  2. Hệ thống kiểm tra nếu trường Tên tùy chỉnh có giá trị là New thì lấy số tiếp theo từ chuỗi số kế hoạch nhân sự tùy chỉnh để gán vào trường Số.
- Dữ liệu tự lấy: Số lấy từ chuỗi số kế hoạch nhân sự tùy chỉnh
- Kết quả: trường Số đổi giá trị; sinh Kế hoạch nhân sự tùy chỉnh ở trạng thái Bản nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Số | Tất cả | Không sửa tay |
| Kế hoạch công việc | Bản nháp | Cho phép sửa |
| Năm | Bản nháp | Cho phép sửa |
| Loại | Bản nháp | Cho phép sửa |
| Từ ngày | Bản nháp | Cho phép sửa |
| Đến ngày | Bản nháp | Cho phép sửa |
| Phòng ban | Bản nháp | Cho phép sửa |
| Được giao cho | Bản nháp | Cho phép sửa |
| Công ty | Tất cả | Không sửa tay |
| Ngày tạo | Bản nháp | Cho phép sửa |
| Bình luận | Bản nháp | Cho phép sửa |
| Chi tiết định biên nhân sự | Bản nháp | Cho phép sửa |
| Được xác nhận bởi | Tất cả | Không sửa tay |
| Ngày xác nhận | Tất cả | Không sửa tay |
| Được chấp thuận bởi | Tất cả | Không sửa tay |
| Ngày phê duyệt | Tất cả | Không sửa tay |
| Bị từ chối bởi | Tất cả | Không sửa tay |
| Ngày từ chối | Tất cả | Không sửa tay |
| Được thực hiện bởi | Tất cả | Không sửa tay |
| Ngày hoàn thành | Tất cả | Không sửa tay |
| Đã hủy bỏ bởi | Tất cả | Không sửa tay |
| Ngày hủy bỏ | Tất cả | Không sửa tay |

Người dùng chỉ có thể thêm mới hoặc chỉnh sửa dữ liệu khi trạng thái của Kế hoạch nhân sự tùy chỉnh là Bản nháp.

Người dùng chỉ có thể xóa chứng từ khi trạng thái là Bản nháp.

> **Lưu ý:** Hệ thống ngăn chặn việc xóa hoặc chỉnh sửa khi trạng thái không phải là **Bản nháp**.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Staffing Plan
Mở tại: Menu Kế hoạch nhân sự > Báo cáo > Staffing Plan.
Người xem: Chưa xác định [?].
Tham số lọc: Chưa xác định [?].
Nguồn dữ liệu: Dữ liệu từ Kế hoạch nhân sự tùy chỉnh.
Điều kiện chọn dòng: Chưa xác định [?].
Định dạng: PDF.
Khổ giấy: Chưa xác định [?].
In nhiều bản ghi: Chưa xác định [?].
Ngôn ngữ in: Chưa xác định [?].
Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all applicants | có | có | có | có |
| user | có | - | - | - |

Mức tin cậy: [UI]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập vào dữ liệu được gộp từ quyền của nhóm và các quyền bổ sung. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường Công ty trên bản ghi và quy tắc lọc theo Công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo nghiệp vụ.

Nhóm người dùng có quyền xem, tạo, chỉnh sửa và xóa bản ghi kế hoạch nhân sự. Nhóm người dùng khác chỉ có quyền xem. Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết định biên nhân sự | Danh sách dòng con của chứng từ | Kế hoạch nhân sự dòng tùy chỉnh |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-040 | Hệ thống sử dụng quyền hệ thống để xóa các chi tiết kế hoạch nhân sự khi thực hiện thao tác xóa kế hoạch. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/staffing_plan_custom.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để xử lý dữ liệu liên quan. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/staffing_plan_custom.md](../../_tech/nhan_su_luong/staffing_plan_custom.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
