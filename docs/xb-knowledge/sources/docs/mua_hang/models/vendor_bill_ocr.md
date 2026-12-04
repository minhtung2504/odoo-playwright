---
title: Yêu cầu OCR hóa đơn nhà cung cấp
linh_vuc: Mua hàng
loai: chung_tu
model: vendor.bill.ocr.request
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Yêu cầu OCR hóa đơn nhà cung cấp

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Yêu cầu OCR hóa đơn nhà cung cấp
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Đang chờ sang Đang xử lý bằng nút Process Now khi trạng thái khác Lỗi
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Process Now cập nhật trạng thái Đang chờ và gửi yêu cầu xử lý OCR
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nút Process Now trên yêu cầu OCR hóa đơn nhà cung cấp làm gì?
Cách hỏi khác: Bấm nút Process Now thì hệ thống xử lý như thế nào?; Chức năng của nút Process Now là gì?
Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi. Hệ thống gửi yêu cầu xử lý OCR vào hàng đợi với tối đa 3 lần thử lại. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc và cập nhật hoạt động OCR cho đơn mua hàng liên quan.
Xem mục Nút bấm và chức năng.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Tại sao không thể chỉnh sửa thủ công trường Mã yêu cầu hoặc Đơn mua hàng?
Cách hỏi khác: Tại sao hệ thống khóa trường Mã yêu cầu?; Có thể sửa Đơn mua hàng không?
Hệ thống không cho phép chỉnh sửa thủ công các trường Mã yêu cầu, Đơn mua hàng, Công ty, Trạng thái, Thông báo lỗi, Phản hồi gốc của AI và UUID tác vụ nền.
Xem mục Sửa và xóa theo trạng thái.

#### Nút Match PO trên yêu cầu OCR hóa đơn nhà cung cấp có tác dụng gì?
Cách hỏi khác: Bấm Match PO thì hệ thống làm gì?; Chức năng của nút Match PO là gì?
Hệ thống duyệt qua danh sách hóa đơn nhập vào và thực hiện khớp lệnh cho các dòng hóa hàng nhập vào.
Xem mục Nút bấm và chức năng.

#### Khi nào hệ thống tự động tạo mới bản ghi yêu cầu OCR hóa đơn nhà cung cấp?
Cách hỏi khác: Hệ thống tự động tạo bản ghi khi nào?; Quy trình tự động tạo mới là gì?
Hệ thống tự động chạy khi tạo mới yêu cầu OCR hóa đơn nhà cung cấp. Hệ thống lấy số thứ tự từ chuỗi yêu cầu OCR hóa đơn để gán vào trường Tên và thực hiện tạo mới bản ghi ở trạng thái Đang chờ.
Xem mục Nút bấm và chức năng.

#### Làm thế nào để xử lý yêu cầu OCR hóa đơn nhà cung cấp khi đang ở trạng thái Đang chờ?
Cách hỏi khác: Cách xử lý yêu cầu ở trạng thái Đang chờ?; Nhấn nút nào để xử lý?
Chọn yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái khác Lỗi và nhấn nút Process Now. Hệ thống sẽ cập nhật trạng thái thành Đang chờ và gửi yêu cầu xử lý OCR vào hàng đợi.
Xem mục Hướng dẫn thao tác.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Trường Đơn mua hàng có thể chỉnh sửa sau khi lưu không?
Cách hỏi khác: Đơn mua hàng có cho phép sửa sau khi tạo yêu cầu không?
Không. Hệ thống không cho phép chỉnh sửa thủ công trường Đơn mua hàng.
Xem mục Sửa và xóa theo trạng thái.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Trường Công ty có thể chỉnh sửa sau khi lưu không?
Cách hỏi khác: Đơn mua hàng có cho phép sửa Công ty không?
Không. Hệ thống không cho phép chỉnh sửa thủ công trường Công ty.
Xem mục Sửa và xóa theo trạng thái.

#### Ai có quyền tạo yêu cầu OCR hóa đơn nhà cung cấp?
Cách hỏi khác: Quyền tạo yêu cầu OCR thuộc về ai?
Người dùng thuộc nhóm Người mua hàng có quyền xem và tạo yêu cầu OCR hóa đơn nhà cung cấp. Người dùng thuộc nhóm Quản lý mua hàng có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa và xóa.
Xem mục Phân quyền.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Trạng thái mặc định khi tạo mới yêu cầu là gì?
Cách hỏi khác: Trạng thái ban đầu của yêu cầu OCR là gì?
Trạng thái mặc định là Đang chờ.
Xem mục Giá trị tự động điền.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Hệ thống có tạo bút toán hay phiếu kho khi thực hiện yêu cầu OCR không?
Cách hỏi khác: Thực hiện yêu cầu OCR có phát sinh bút toán hay phiếu kho không?
Chưa xác định [?].
Xem mục Liên kết phân hệ khác.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Nút Process Now thực hiện những gì?
Cách hỏi khác: Chức năng của nút Process Now là gì?
Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi. Hệ thống gửi yêu cầu xử lý OCR vào hàng đợi với tối đa 3 lần thử lại. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc. Hệ thống cập nhật hoạt động OCR cho đơn mua hàng liên quan.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Inbound Bill OCR Requests.

Các danh mục cần khai báo trước:
* Đơn mua hàng
* Công ty

Số thứ tự chứng từ được cấp tự động theo quy tắc: OCR/[Năm]/[Số thứ tự] (ví dụ: OCR/2024/00001).

Không có tham số cần bật.

## Quy trình

Đang chờ -> Đang xử lý -> Sẵn sàng / Lỗi

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đang chờ | Đang xử lý | Process Now | - | Trạng thái khác Lỗi |
| Đang xử lý | Sẵn sàng | - | - | Chưa xác định [?] |
| Đang xử lý | Lỗi | - | - | Chưa xác định [?] |
| Đang chờ | Sẵn sàng | Match PO | - | Trạng thái khác Sẵn sàng |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới yêu cầu OCR hóa đơn nhà cung cấp
1. Chọn mục yêu cầu OCR hóa đơn nhà cung cấp.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
   - Mã yêu cầu
   - Đơn mua hàng
   - File PDF
4. Nhấn nút Lưu.
Kết quả: Hệ thống tạo mới yêu cầu với số thứ tự định dạng OCR/YYYY/00000.

### Khớp đơn mua hàng
1. Chọn yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái khác Sẵn sàng.
2. Nhấn nút Match PO.
Kết quả: Hệ thống thực hiện khớp đơn mua hàng.

### Xử lý yêu cầu
1. Chọn yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái khác Lỗi.
2. Nhấn nút Process Now.
Kết quả: Hệ thống thực hiện xử lý yêu cầu.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xử lý yêu cầu OCR hóa đơn nhà cung cấp

Khi tạo mới yêu cầu OCR hóa đơn nhà cung cấp, hệ thống tự động lấy số thứ tự từ chuỗi yêu cầu OCR hóa đơn để gán vào trường Tên và tạo mới bản ghi ở trạng thái Đang chờ.

Khi người dùng nhấn nút Process Now trên yêu cầu OCR hóa đơn nhà cung cấp (điều kiện: trạng thái khác Lỗi):
1. Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi.
2. Hệ thống gửi yêu cầu xử lý OCR vào hàng đợi với tối đa 3 lần thử lại.
3. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc.
4. Hệ thống cập nhật hoạt động OCR cho đơn mua hàng liên quan.
5. Hệ thống cập nhật trạng thái thành Đang chờ.
6. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Chuỗi yêu cầu OCR hóa đơn: "REQ-001"
- Tên: "REQ-001"
- Trạng thái ban đầu: Đang chờ
- Trạng thái sau xử lý: Đang chờ
- Bút toán: Nợ và Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống tạo tệp đính kèm khi thực hiện yêu cầu OCR hóa đơn nhà cung cấp.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã yêu cầu | Request ID | Dùng để định danh Mã yêu cầu. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Order | Liên kết với Đơn mua hàng. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn Công ty quản lý. | Tùy chỉnh Xboss |
| File PDF | PDF File | Lưu trữ File PDF. | Tùy chỉnh Xboss |
| Tên file | Filename | Hiển thị Tên file. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi Trạng thái xử lý. | Tùy chỉnh Xboss |
| Thông báo lỗi | Error Message | Hiển thị Thông báo lỗi. | Tùy chỉnh Xboss |
| Phản hồi gốc của AI | AI Raw Response | Lưu trữ Phản hồi gốc của AI. | Tùy chỉnh Xboss |
| UUID tác vụ nền | Queue Job UUID | - | Tùy chỉnh Xboss |
| Đang chạy | Job Running | Hiển thị trạng thái Đang chạy. | Tùy chỉnh Xboss |
| Hóa đơn đầu vào đã tạo | Generated Inbound Bills | Danh sách Hóa đơn đầu vào đã tạo. | Tùy chỉnh Xboss |
| Số hóa đơn | Bills Count | Hiển thị Số hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã yêu cầu | Hệ thống điền | mặc định /; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Đơn mua hàng | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Công ty | Tự lấy | lấy từ Đơn mua hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| File PDF | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tên file | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Hệ thống điền | mặc định Đang chờ | - | Không sửa tay |
| Thông báo lỗi | Hệ thống điền | - | - | Không sửa tay |
| Phản hồi gốc của AI | Hệ thống điền | - | - | Không sửa tay |
| UUID tác vụ nền | Hệ thống điền | - | - | Không sửa tay |
| Đang chạy | Tự tính | tự tính | - | Luôn sửa được |
| Hóa đơn đầu vào đã tạo | Người dùng nhập | - | - | Luôn sửa được |
| Số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đang chờ | Đang chờ xử lý |
| Đang xử lý | - |
| Sẵn sàng | Đanh sàng xử lý |
| Lỗi | Đang chờ xử lý |

## Giá trị tự động điền

Lúc tạo mới:
- Mã yêu cầu: mặc định /; gán thêm khi lưu mới
- Trạng thái: mặc định Đang chờ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã yêu cầu (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Process Now | ẩn khi Trạng thái khác Lỗi | - | Tùy chỉnh Xboss | có |
| Match PO | ẩn khi Trạng thái khác Sẵn sàng | - | Tùy chỉnh Xboss | có |

#### Process Now
- Kích hoạt: nút Process Now trên Yêu cầu OCR hóa đơn nhà cung cấp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Lỗi.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi.
  2. Hệ thống gửi yêu cầu xử lý OCR vào hàng đợi với tối đa 3 lần thử lại.
  3. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc.
  4. Hệ thống cập nhật hoạt động OCR cho đơn mua hàng liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đang chờ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Match PO
- Kích hoạt: nút Match PO trên Yêu cầu OCR hóa đơn nhà cung cấp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Sẵn sàng
- Các bước xử lý:
  1. Hệ thống duyệt qua danh sách hóa đơn nhập vào
  2. Hệ thống thực hiện khớp lệnh cho các dòng hóa đơn nhập vào
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự từ chuỗi yêu cầu OCR hóa đơn để gán vào trường Tên
  2. Thực hiện tạo mới bản ghi
- Dữ liệu tự lấy: Tên lấy từ chuỗi yêu cầu OCR hóa đơn
- Kết quả: tạo mới bản ghi ở trạng thái Đang chờ; bút toán Nợ/Có theo trường cấu hình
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
| Mã yêu cầu | Tất cả | Không sửa tay |
| Đơn mua hàng | Tất cả | Không sửa tay |
| Công ty | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Tên file | Tất cả | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Tất cả | Không sửa tay |
| Thông báo lỗi | Tất cả | Không sửa tay |
| Phản hồi gốc của AI | Tất cả | Không sửa tay |
| UUID tác vụ nền | Tất cả | Không sửa tay |

Chi tiết điều kiện:
- Hệ thống không cho phép chỉnh sửa thủ công các trường Mã yêu cầu, Đơn mua hàng, Công ty, Trạng thái, Thông báo lỗi, Phản hồi gốc của AI và UUID tác vụ nền.
- Trường Tên file bị khóa khi hệ thống thiết lập khóa trên một số màn hình nhất định.
- Chưa xác định [?] điều kiện cụ thể để thêm hoặc xóa chứng từ.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện yêu cầu OCR hóa đơn nhà cung cấp, hệ thống tạo tệp đính kèm.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người mua hàng có quyền xem và tạo yêu cầu OCR hóa đơn nhà cung cấp. Người dùng thuộc nhóm Quản lý mua hàng có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, hệ thống đảm bảo dữ liệu giữa các công ty được tách biệt. Các quyền truy cập được gộp theo nhóm: quyền của nhóm con được thừa kế từ nhóm cha.

Các chức năng như kiểm tra cấu hình AI, xử lý OCR, tìm hóa đơn điện tử và gọi dịch vụ AI được thực hiện vượt phân quyền để đảm bảo hệ thống vận hành đúng chức năng. Các trường, nút và menu không được ẩn theo nhóm [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hóa đơn đầu vào đã tạo | Danh sách dòng con của chứng từ | Hóa đơn đầu vào |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-037 | Hệ thống kiểm tra sự hiện diện của khóa API cho tích hợp ChatGPT trước khi cho phép sử dụng tính năng AI. | Việc sử dụng quyền hệ thống để đọc cấu hình hệ thống là cần thiết để kiểm tra điều kiện cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho việc kiểm tra cấu hình hệ thống. |
| HT-KT-038 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hóa đơn đầu vào từ nhà cung cấp được đồng bộ hóa, truy xuất dữ liệu hóa đơn điện tử và các dịch vụ liên quan. | Việc sử dụng quyền hệ thống giúp truy xuất dữ liệu hóa đơn đầu vào. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-039 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình tích hợp ChatGPT và lấy thông tin mô hình ngôn ngữ. | Việc sử dụng quyền hệ thống là cần thiết để đọc cấu hình hệ thống và đảm bảo tính toàn vẹn của dữ liệu cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/vendor_bill_ocr_request.md](../../_tech/mua_hang/vendor_bill_ocr_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
