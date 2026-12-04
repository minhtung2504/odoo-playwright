---
title: sale.order.retention
linh_vuc: Dự án & Thi công
loai: chung_tu
model: sale.order.retention
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# sale.order.retention

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### sale.order.retention: Giữ tiền: Giá trị đã thanh toán được tính như thế nào?
Cách hỏi khác: Cách tính giá trị đã thanh toán; Công thức tính giá trị đã thanh toán
Hệ thống lấy trị tuyệt đối của tổng số dư trừ đi trị tuyệt đối của tổng số dư còn lại của các dòng có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán. Nếu không có dòng nào khớp với tài khoản mặc định của nhật ký, giá trị là 0.0. Ví dụ minh họa: Các dòng có số dư là 500.000 và số dư còn lại là 100.000. Giá trị đã thanh toán là 400.000.
Xem mục Công thức tính

#### sale.order.retention: Giữ tiền: Tổng giá trị của đơn hàng được tính như thế nào?
Cách hỏi khác: Cách tính tổng giá trị; Công thức tính tổng giá trị
Hệ thống lấy giá trị từ trường Tổng giá trị của đơn hàng liên quan. Nếu đơn hàng không tồn tại, giá trị là 0.0. Ví dụ minh họa: Đơn hàng có Tổng giá trị là 10.000.000. Giá trị của bản ghi giữ tiền là 10.000.000.
Xem mục Công thức tính

#### sale.order.retention: Giữ tiền: Tại sao không thể chỉnh sửa các bút toán?
Cách hỏi khác: Tại sao không sửa được bút toán; Lỗi không sửa được bút toán
Các bút toán không thể chỉnh sửa khi trạng thái của chứng từ ở trạng thái Khóa khi luôn khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái

#### sale.order.retention: Đơn hàng giữ lại: Giá trị đã thanh toán được tính như thế nào?
Cách hỏi khác: Cách tính giá trị đã thanh toán; Công thức tính giá trị đã thanh toán
Giá trị đã thanh toán là giá trị tuyệt đối của tổng số dư trừ đi giá trị tuyệt đối của tổng số dư còn lại. Hệ thống lọc các dòng của bút toán có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán để tính toán. Ví dụ số liệu minh họa: Các dòng có số dư là 500.000 và số dư còn lại là 100.000. Giá trị đã thanh toán là 400.000.
Xem mục Công thức tính.

#### sale.order.retention: Đơn hàng giữ lại: Tổng giá trị của đơn hàng được tính như thế nào?
Cách hỏi khác: Cách tính tổng giá trị; Công thức tính tổng giá trị
Tổng giá trị là tổng giá trị của đơn hàng. Hệ thống lấy giá trị từ trường Tổng giá trị của đơn hàng liên quan. Ví dụ số liệu minh họa: Đơn hàng có Tổng giá trị là 10.000.000. Giá trị của bản ghi giữ tiền là 10.000.000.
Xem mục Công thức tính.

#### sale.order.retention: Đơn hàng giữ lại: Những trường nào được tự động điền khi lưu?
Cách hỏi khác: Trường nào tự động điền; Các trường tự động cập nhật
Các trường bao gồm Các bút toán, Tổng giá trị, Giá trị giữ thực tế và Giá trị đã thanh toán. Các trường này được hệ thống tự động tính toán và gán giá trị khi lưu chứng từ.
Xem mục Giá trị tự động điền.

#### sale.order.retention: Đơn hàng giữ lại: Ai có quyền thực hiện các thao tác trên đơn hàng giữ lại?
Cách hỏi khác: Phân quyền đơn hàng giữ lại; Ai được quyền chỉnh sửa đơn hàng giữ lại
Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với đơn hàng giữ lại. Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền.

#### sale.order.retention: Đơn hàng giữ lại: Các bút toán có thể chỉnh sửa khi nào?
Cách hỏi khác: Có thể sửa bút toán không; Điều kiện chỉnh sửa bút toán
Các bút toán không thể chỉnh sửa khi trạng thái của chứng từ ở trạng thái Khóa khi luôn khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước:
* Đơn hàng
* Tiền tệ
* Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản giữ tiền đơn hàng đơn giản

Đơn hàng được tạo với Tổng giá trị là 10.000.000 (số liệu minh họa). Hệ thống ghi nhận bản ghi giữ tiền liên quan đến đơn hàng này với Giá trị giữ thực tế là 10.000.000.

Hệ thống tự điền các giá trị sau:
- Tổng giá trị: 10.000.000.
- Giá trị giữ thực tế: 10.000.000 (tính từ tổng giá trị các bút toán liên quan đến đơn hàng).
- Giá trị đã thanh toán: 0.0 (do không có dòng nào khớp với tài khoản mặc định của nhật ký kế toán).

Chứng từ được sinh ra bao gồm các bút toán liên quan đến đơn hàng. Bút toán được ghi nhận theo quy tắc:
- Nợ: Tài khoản lấy từ cấu hình.
- Có: Tài khoản lấy từ cấu hình.

### Kịch bản giữ tiền có thanh toán một phần

Đơn hàng có Tổng giá trị là 10.000.000 (số liệu minh họa). Đơn hàng có 2 bản ghi giữ tiền với các bút toán tương ứng là 1.000.000 và 2.000.000.

Hệ thống tự điền các giá trị sau:
- Tổng giá trị: 10.000.000.
- Giá trị giữ thực tế: 3.000.000 (tổng giá trị của các bút toán liên quan đến đơn hàng).
- Giá trị đã thanh toán: 400.000 (tính bằng cách lấy trị tuyệt đối của tổng số dư 500.000 trừ đi trị tuyệt đối của tổng số dư còn lại 100.000 của các dòng khớp với tài khoản mặc định của nhật ký).

Chứng từ được sinh ra bao gồm các bút toán liên quan đến đơn hàng. Bút toán được ghi nhận theo quy tắc:
- Nợ: Tài khoản lấy từ cấu hình.
- Có: Tài khoản lấy từ cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Sale Order | Sale Order | Chọn đơn bán hàng. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty. | Tùy chỉnh Xboss |
| Các bút toán | Journal Entries | Xem danh sách các bút toán. | Tùy chỉnh Xboss |
| Tổng giá trị | Amount Total | Xem tổng giá trị của đơn hàng. | Tùy chỉnh Xboss |
| Giá trị giữ thực tế | Actual Amount | Xem giá trị giữ thực tế. | Tùy chỉnh Xboss |
| Giá trị đã thanh toán | Amount Paid | Xem giá trị đã thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Sale Order | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Sale Order | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Sale Order | - | Luôn sửa được |
| Các bút toán | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng giá trị | Tự tính | tự tính từ Sale Order (có lưu) | - | Luôn sửa được |
| Giá trị giữ thực tế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Giá trị đã thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Các bút toán, Tổng giá trị, Giá trị giữ thực tế, Giá trị đã thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị giữ thực tế
Công thức: Tổng giá trị của các bút toán liên quan đến đơn hàng.
Cách tính: Hệ thống lấy danh sách các bút toán từ các bản ghi giữ tiền liên quan đến đơn hàng, sau đó cộng tổng giá trị của các bút toán này. [Code]
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].
Trường hợp biên: Nếu đơn hàng không tồn tại hoặc không có bản ghi giữ tiền liên quan, giá trị là 0.0.
Ví dụ minh họa: Đơn hàng có 2 bản ghi giữ tiền với các bút toán tương ứng là 1.000.000 và 2.000.000. Giá trị giữ thực tế là 3.000.000.

Giá trị đã thanh toán
Công thức: Giá trị tuyệt đối của tổng số dư trừ đi giá trị tuyệt đối của tổng số dư còn lại.
Cách tính: Hệ thống lọc các dòng của bút toán có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán. Giá trị được tính bằng cách lấy trị tuyệt đối của tổng số dư trừ đi trị tuyệt đối của tổng số dư còn lại của các dòng này. [Code]
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].
Trường hợp biên: Nếu không có dòng nào khớp với tài khoản mặc định của nhật ký, giá trị là 0.0.
Ví dụ minh họa: Các dòng có số dư là 500.000 và số dư còn lại là 100.000. Giá trị đã thanh toán là 400.000.

Tổng giá trị
Công thức: Tổng giá trị của đơn hàng.
Cách tính: Hệ thống lấy giá trị từ trường Tổng giá trị của đơn hàng liên quan. Nếu đơn hàng không tồn tại, giá trị là 0.0. [Code]
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].
Trường hợp biên: Nếu đơn hàng không tồn tại, giá trị là 0.0.
Ví dụ minh họa: Đơn hàng có Tổng giá trị là 10.000.000. Giá trị của bản ghi giữ tiền là 10.000.000.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Các bút toán | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Các bút toán: Không thể chỉnh sửa khi trạng thái của chứng từ ở trạng thái Khóa khi luôn khóa trên một số màn hình [?].
- Xóa chứng từ: Chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với đơn hàng giữ lại.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với dữ liệu đa công ty, hệ thống có trường công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.

Vai trò người dùng cơ bản có quyền thực hiện các thao tác trên đơn hàng giữ lại. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-054 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán và lưu trữ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_retention.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ đơn hàng và phục vụ tính toán các trường số tiền. |
| HT-DA-055 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán của các trường Tổng tiền, Thực tế, và Đã thanh toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_retention.md#trường) | Giữ nguyên vì trường Công ty được thiết lập để lấy giá trị từ đơn hàng và lưu trữ dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/sale_order_retention.md](../../_tech/du_an_thi_cong/sale_order_retention.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
