---
title: Yêu cầu OCR hóa đơn nhà cung cấp
linh_vuc: Mua hàng
loai: chung_tu
model: vendor.bill.ocr.request
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Yêu cầu OCR hóa đơn nhà cung cấp

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Yêu cầu OCR hóa đơn nhà cung cấp
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Hệ thống tiếp nhận yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái Đang chờ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Process Now và Match PO
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu OCR hóa đơn nhà cung cấp: Nút Process Now thực hiện những hành động gì?
Cách hỏi khác: Bấm Process Now thì hệ thống làm gì; Chức năng của nút Process Now là gì?
<đáp: Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi. Hệ thống thực hiện xử lý OCR và gửi yêu cầu vào hàng đợi với tối đa 3 lần thử lại. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc và cập nhật hoạt động OCR cho đơn mua hàng.
Xem mục Nút bấm và chức năng.>

#### Yêu cầu OCR hóa đơn nhà cung cấp: Tại sao không thể nhấn nút Match PO khi yêu cầu đang ở trạng thái Sẵn sàng?
Cách hỏi khác: Tại sao không khớp được đơn hàng khi trạng thái là Sẵn sàng; Điều kiện để bấm Match PO là gì?
<đáp: Hệ thống yêu cầu trạng thái của yêu cầu phải khác Sẵn sàng để thực hiện khớp đơn hàng.
Xem mục Nút bấm và chức năng.>

#### Yêu cầu OCR hóa đơn nhà cung cấp: Nút Match PO thực hiện các bước xử lý nào?
Cách hỏi khác: Bấm Match PO thì hệ thống làm gì; Quy trình của nút Match PO là gì?
<đáp: Hệ thống duyệt qua danh sách hóa đơn nhập đến và thực hiện khớp lệnh cho các dòng hóa đơn.
Xem mục Nút bấm và chức năng.>

#### Hệ thống tự động thực hiện gì khi tạo mới yêu cầu OCR hóa đơn nhà cung cấp?
Cách hỏi khác: Khi tạo mới có gì tự động; Quy trình tự động khi tạo mới là gì?
<đáp: Hệ thống lấy số thứ tự cho trường Tên từ chuỗi Yêu cầu OCR hóa đơn nhà cung cấp. Hệ thống sinh yêu cầu OCR ở trạng thái Đang chờ.
Xem mục Nút bấm và chức năng.>

#### Yêu cầu OCR hóa đơn nhà cung cấp: Làm thế nào để thực hiện khớp đơn mua hàng?
Cách hỏi khác: Cách khớp đơn hàng; Quy trình khớp đơn mua hàng là gì?
<đáp: Chọn yêu cầu có trạng thái khác Sẵn sàng và nhấn nút Match PO. Hệ thống sẽ thực hiện đối chiếu dữ liệu giữa hóa đơn và đơn mua hàng.
Xem mục Hướng dẫn thao tác.>

#### Yêu cầu OCR hóa đơn nhà cung cấp: Các trường nào không thể chỉnh sửa sau khi tạo?
Cách hỏi khác: Những thông tin nào bị khóa không cho sửa?; Có trường nào không cho sửa tay không?
Các trường Mã yêu cầu, Đơn mua hàng, Công ty, Tên file, Trạng thái, Thông báo lỗi, Phản hồi gốc của AI và UUID tác vụ nền đều không cho sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Ai có quyền thực hiện các thao tác trên yêu cầu OCR?
Cách hỏi khác: Ai được phép xem và tạo yêu cầu OCR?; Phân quyền cho yêu cầu OCR như thế nào?
Người dùng thuộc nhóm Nhân viên mua hàng có quyền xem và tạo yêu cầu OCR. Người dùng thuộc nhóm Quản lý mua hàng có quyền đầy đủ bao gồm xem, tạo, sửa, xóa và thực hiện các thao tác liên quan.
Xem mục Phân quyền.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Hệ thống tự động lấy dữ liệu nào khi tạo mới?
Cách hỏi khác: Có trường nào tự động điền khi tạo mới không?; Các trường tự động điền là gì?
Mã yêu cầu mặc định là / và Trạng thái mặc định là Đang chờ.
Xem mục Giá trị tự động điền.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Nút Process Now có tác động gì đến hệ thống?
Cách hỏi khác: Nhấn Process Now thì hệ thống làm gì?; Quy trình xử lý khi nhấn Process Now?
Hệ thống cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi. Hệ thống thực hiện xử lý OCR và gửi yêu cầu vào hàng đợi với tối đa 3 lần thử lại. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc và cập nhật hoạt động OCR cho đơn mua hàng.
Xem mục Nút bấm và chức năng.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Việc khớp đơn mua hàng (Match PO) thực hiện như thế nào?
Cách hỏi khác: Nút Match PO dùng để làm gì?; Quy trình khớp đơn mua hàng?
Hệ thống duyệt qua danh sách hóa đơn nhập đến và thực hiện khớp lệnh cho các dòng hóa đơn.
Xem mục Nút bấm và chức năng.

#### Yêu cầu OCR hóa đơn nhà cung cấp: Hệ thống có tạo ra bút toán hay phiếu kho nào không?
Cách hỏi khác: Có liên kết với phân hệ kế toán hay kho không?; Hành động này có phát sinh bút toán không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Inbound Bill OCR Requests.

Các danh mục cần khai báo trước:
* Đơn mua hàng
* Công ty

Cách cấp số chứng từ: Hệ thống tự động cấp số theo định dạng OCR/YYYY/XXXXX, trong đó XXXX là số thứ tự có độ dài 5 ký tự.

Không có tham số cần bật.

## Quy trình

Đang chờ -> Đang xử lý -> Sẵn sàng / Lỗi

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đang chờ | Đang xử lý | Process Now | - | Trạng thái khác Lỗi |
| Đang xử lý | Sẵn sàng | - | - | Chưa xác định [?] |
| Đang xử lý | Lỗi | - | - | Chưa xác định [?] |
| Đang chờ | Sẵn sàng | Match PO | - | Trạng thái khác Sẵn sàng |

Các bước chính của chức năng:

1. Hệ thống tiếp nhận yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái Đang chờ.
2. Người dùng nhấn nút Process Now để chuyển yêu cầu sang trạng thái Đang xử lý.
3. Hệ thống thực hiện xử lý và chuyển sang trạng thái Sẵn sàng hoặc Lỗi.
4. Người dùng nhấn nút Match PO khi yêu cầu không ở trạng thái Sẵn sàng để thực hiện khớp đơn hàng.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới yêu cầu OCR hóa đơn nhà cung cấp

1. Chọn Mã yêu cầu để tạo mới.
2. Nhập thông tin vào các trường:
   - Đơn mua hàng
   - File PDF
3. Nhấn Process Now để bắt đầu xử lý.
4. Hệ thống tạo số Mã yêu cầu theo định dạng OCR/năm/số thứ tự.

Kết quả: Hệ thống khởi tạo yêu cầu OCR với mã định danh riêng và chuẩn bị dữ liệu để xử lý.

### Khớp đơn mua hàng

1. Chọn yêu cầu có trạng thái khác Sẵn sàng.
2. Nhấn Match PO để thực hiện khớp với đơn mua hàng.

Kết quả: Hệ thống thực hiện đối chiếu dữ liệu giữa hóa đơn và đơn mua hàng.

> **Lưu ý:** Các bước xử lý yêu cầu OCR phụ thuộc vào trạng thái hiện tại của chứng từ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xử lý yêu cầu OCR hóa đơn nhà cung cấp

#### Kịch bản xử lý thành công
Người dùng tạo mới một yêu cầu OCR hóa đơn nhà cung cấp. Hệ thống tự động lấy số thứ tự cho trường Tên từ chuỗi Yêu cầu OCR hóa đơn nhà cung cấp và khởi tạo bản ghi ở trạng thái Đang chờ.

Người dùng nhấn nút Process Now để chuyển yêu cầu sang trạng thái Đang xử lý. Hệ thống thực hiện các bước sau:
1. Cập nhật trạng thái thành Đang chờ và xóa thông báo lỗi.
2. Thực hiện xử lý OCR và gửi yêu cầu vào hàng đợi với tối đa 3 lần thử lại.
3. Cập nhật mã định danh công việc vào trường mã định danh công việc.
4. Cập nhật hoạt động OCR cho đơn mua hàng.

Sau khi xử lý, hệ thống chuyển trạng thái sang Sẵn sàng hoặc Lỗi (chưa xác định [?]). Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Tên: Yêu cầu 001
- Trạng thái ban đầu: Đang chờ
- Trạng thái sau khi nhấn Process Now: Đang chờ
- Trạng thái sau khi xử lý: Sẵn sàng
- Bút toán: Nợ tài khoản lấy từ trường cấu hình; Có tài khoản lấy từ trường cấu hình.

#### Kịch bản khớp đơn hàng
Người dùng kiểm tra yêu cầu OCR hóa đơn nhà cung cấp đang ở trạng thái Đang chờ. Người dùng nhấn nút Match PO để thực hiện khớp đơn hàng.

Hệ thống thực hiện các bước sau:
1. Duyệt qua danh sách hóa đơn nhập đến.
2. Thực hiện khớp lệnh cho các dòng hóa đơn.

Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình. Trạng thái và kết quả cụ thể của bước này chưa xác định [?].

Số liệu minh họa:
- Trạng thái trước khi khớp: Đang chờ
- Bút toán: Nợ tài khoản lấy từ trường cấu hình; Có tài khoản lấy từ trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã yêu cầu | Request ID | Dùng để định danh yêu cầu. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Order | Liên kết với Đơn mua hàng. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| File PDF | PDF File | Lưu trữ tệp tin PDF. | Tùy chỉnh Xboss |
| Tên file | Filename | Hiển thị tên tệp tin. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái xử lý. | Tùy chỉnh Xboss |
| Thông báo lỗi | Error Message | Hiển thị nội dung lỗi. | Tùy chỉnh Xboss |
| Phản hồi gốc của AI | AI Raw Response | Lưu trữ phản hồi gốc từ AI. | Tùy chỉnh Xboss |
| UUID tác vụ nền | Queue Job UUID | - | Tùy chỉnh Xboss |
| Đang chạy | Job Running | Xác định tác vụ đang chạy. | Tùy chỉnh Xboss |
| Hóa đơn đầu vào đã tạo | Generated Inbound Bills | Danh sách hóa đơn đầu vào. | Tùy chỉnh Xboss |
| Số hóa đơn | Bills Count | Số lượng hóa đơn đã tạo. | Tùy chỉnh Xboss |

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
  2. Hệ thống thực hiện xử lý OCR và gửi yêu cầu vào hàng đợi với tối đa 3 lần thử lại.
  3. Hệ thống cập nhật mã định danh công việc vào trường mã định danh công việc.
  4. Hệ thống cập nhật hoạt động OCR cho đơn mua hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đang chờ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Match PO
- Kích hoạt: nút Match PO trên Yêu cầu OCR hóa đơn nhà cung cấp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Sẵn sàng
- Các bước xử lý:
  1. Hệ thống duyệt qua danh sách hóa đơn nhập đến
  2. Hệ thống thực hiện khớp lệnh cho các dòng hóa đơn
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự cho trường Tên từ chuỗi Yêu cầu OCR hóa đơn nhà cung cấp
- Dữ liệu tự lấy: Tên lấy từ chuỗi Yêu cầu OCR hóa đơn nhà cung cấp
- Kết quả: Tên đổi giá trị; sinh Yêu cầu OCR hóa đơn nhà cung cấp ở trạng thái Đang chờ; bút toán Nợ/Có theo trường cấu hình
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
*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện yêu cầu OCR hóa đơn nhà cung cấp, hệ thống thực hiện các hành động sau:

Tệp đính kèm
Hệ thống tạo mới một bản ghi trong danh sách tệp đính kèm.

Liên kết với các phân hệ khác
Chưa xác định [?] các bút toán kế toán, phiếu kho, dự án hoặc lương phát sinh từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên mua hàng có quyền xem và tạo yêu cầu OCR hóa đơn nhà cung cấp. Người dùng thuộc nhóm Quản lý mua hàng có quyền đầy đủ bao gồm xem, tạo, sửa, xóa và thực hiện các thao tác liên quan.

Quy tắc lọc bản ghi áp dụng cho mọi người cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Hệ thống gộp quyền truy cập mẫu dữ liệu qua nhóm và quy tắc lọc bản ghi. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.

Mẫu dữ liệu có trường Công ty và có quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để kiểm tra cấu hình AI, xử lý OCR, tìm hóa đơn điện tử và gọi dịch vụ AI.

Vai trò Nhân viên mua hàng có thể xem và tạo yêu cầu OCR [Code]. Vai trò Quản lý mua hàng có thể thực hiện đầy đủ các thao tác trên yêu cầu OCR [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hóa đơn đầu vào đã tạo | Danh sách dòng con của chứng từ | Hóa đơn đầu vào |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-036 | Hệ thống trích xuất thời gian chờ từ tiêu đề Retry-After trong phản hồi lỗi của OpenAI nếu có. Nếu quá trình chuyển đổi giá trị sang số nguyên bị lỗi, hệ thống bỏ qua và trả về giá trị rỗng. | Việc bỏ qua lỗi chuyển đổi giá trị không làm ảnh hưởng đến quy trình nghiệp vụ chính. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý ngoại lệ cho phản hợp hồi từ bên thứ ba. |
| HT-KT-037 | Hệ thống kiểm tra sự hiện diện của khóa API cho tích hợp ChatGPT trước khi cho phép sử dụng tính năng AI. | Việc kiểm tra này đảm bảo người dùng không gặp lỗi hệ thống khi chưa cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-038 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hóa đơn đầu vào từ nhà cung cấp được đồng bộ hóa, nhằm đảm bảo việc truy xuất dữ liệu đầy đủ từ các hóa đơn đã được đồng bộ. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu hóa đơn đầu vào, tránh việc bị hạn chế bởi quy trình phân quyền của các hóa đơn cũ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-039 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình tích hợp ChatGPT và lấy thông tin mô hình ngôn ngữ. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo hệ thống có thể đọc được các thông số cấu hình chung của ứng dụng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
