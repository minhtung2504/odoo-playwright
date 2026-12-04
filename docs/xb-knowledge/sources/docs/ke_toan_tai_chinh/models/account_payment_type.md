---
title: Kiểu thanh toán
linh_vuc: Kế toán – Mở rộng
loai: chung_tu
model: account.payment.type
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Kiểu thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kiểu thanh toán là cấu hình thiết lập các loại thanh toán.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới và cập nhật thông tin Kiểu thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Tạo mới tự động tạo các dòng Kiểu thanh toán tương ứng với sổ nhật ký.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi mã hoặc loại thanh toán đã tồn tại.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hập hệ tạo mới Dòng loại thanh toán liên kết với phân hệ kế toán.

## Hỏi đáp nhanh

#### Tại sao không lưu được Kiểu thanh toán?
Cách hỏi khác: Lỗi khi lưu Kiểu thanh toán; Tại sao báo lỗi trùng mã?
Hệ thống báo lỗi "The combination code/payment type already exists!" khi mã hoặc loại thanh toán đã tồn tại. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Làm thế nào để tạo mới Kiểu thanh toán?
Cách hỏi khác: Các bước tạo Kiểu thanh toán; Hướng dẫn tạo mới?
Nhấn nút Tạo và nhập các thông tin bắt buộc gồm Tên, Mã và Loại thanh toán. Nhấn Lưu để hệ thống tạo mới bản ghi với các thông tin đã nhập. Xem mục Hướng dẫn thao tác.

#### Kiểu thanh toán: Dữ liệu nào được tự động lấy khi tạo mới?
Cách hỏi khác: Các trường tự động điền là gì?; Hệ thống lấy dữ liệu từ đâu?
Hệ thống lấy tên từ tên Kiểu thanh toán, loại thanh toán từ loại thanh toán của Kiểu thanh toán và sổ nhật ký từ sổ nhật ký tìm được. Xem mục Tạo mới.

#### Kiểu thanh toán: Ai có quyền thực hiện các thao tác trên Loại khoản thanh toán?
Cách hỏi khác: Phân quyền cho Loại khoản thanh toán; Ai được phép chỉnh sửa?
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với Loại khoản thanh toán. Xem mục Phân quyền.

#### Kiểu thanh toán: Việc tạo mới Dòng loại thanh toán có liên kết với phân hệ nào không?
Cách hỏi khác: Liên kết với kế toán như thế nào?; Có ghi sổ sang kế toán không?
Khi tạo mới Dòng loại thanh toán, hệ thống thực hiện tạo mới bản ghi tương ứng trong phân hệ kế toán. Trạng thái và hành vi cụ thể của việc liên kết này chưa xác định [?]. Xem mục Liên kết phân hệ khác.

#### Kiểu thanh toán: Hệ thống có cho phép sửa hoặc xóa khi nào?
Cách hỏi khác: Điều kiện xóa và sửa là gì?; Có được xóa chứng từ không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Kiểu thanh toán: Hệ thống có báo lỗi gì khi lưu?
Cách hỏi khác: Lỗi trùng mã là gì?; Thông báo khi lưu là gì?
Hệ thống báo "The combination code/payment type already exists!" khi lưu nếu vi phạm ràng buộc cơ sở dữ liệu. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn Invoicing ‣ Configuration ‣ Accounting ‣ Payment Types để thiết lập các loại thanh toán.

Các trường bắt buộc phải khai báo bao gồm:
* Tên
* Mã
* Loại thanh toán

Không có danh mục cần khai báo trước.
Không có cách cấp số chứng từ.

## Quy trình

Kiểu thanh toán không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới Kiểu thanh toán.
2. Cập nhật thông tin Kiểu thanh toán.
3. Xóa Kiểu thanh toán.

## Hướng dẫn thao tác

1. Chọn mục Kiểu thanh toán từ menu.
2. Nhấn nút Tạo.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Mã
   - Loại thanh toán
4. Nhấn Lưu.
Kết quả: Hệ thống tạo mới bản ghi Kiểu thanh toán với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Kiểu thanh toán

Khi người dùng tạo mới Dòng loại thanh toán, hệ thống tự động thực hiện các bước sau:

1. Hệ thống tạo mới Kiểu thanh toán.
2. Hệ thống lọc các Kiểu thanh toán có loại là inbound hoặc outbound.
3. Hệ thống lấy danh sách sổ nhật ký dựa trên miền của mã loại thanh toán.
4. Hệ thống tạo mới các dòng Kiểu thanh toán tương ứng với mỗi sổ nhật ký tìm được.

Dữ liệu hệ thống tự điền:
- Tên: lấy từ tên Kiểu thanh toán.
- Loại thanh toán: lấy từ loại thanh toán của Kiểu thanh toán.
- Sổ nhật ký: lấy từ sổ nhật ký tìm được.

Kết quả:
- Hệ thống sinh các dòng Kiểu thanh toán mới ở trạng thái chưa xác định [?].

Chứng từ và bút toán:
- Hệ thống tạo mới bản ghi tương ứng trong phân hệ kế toán.
- Bút toán Nợ/Có: chưa xác định [?].

> **Lưu ý:** Trạng thái và hành vi cụ thể của việc liên kết này chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của đối tượng. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh của đối tượng. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Loại hình thức thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại thanh toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thu | Nhận tiền vào tài khoản |
| Chi | Phống tiền từ tài khoản |
| Chuyển tiền nội bộ | Chuyển tiền giữa các tài khoản nội bộ |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống tạo mới Kiểu thanh toán
  2. Hệ thống lọc các Kiểu thanh toán có loại là 'inbound' hoặc 'outbound'
  3. Hệ thống lấy danh sách sổ nhật ký dựa trên miền của mã loại thanh toán
  4. Hệ thống tạo mới các dòng Kiểu thanh toán tương ứng với mỗi sổ nhật ký tìm được
- Dữ liệu tự lấy: tên lấy từ tên Kiểu thanh toán; loại thanh toán lấy từ loại thanh toán của Kiểu thanh toán; sổ nhật ký lấy từ sổ nhật ký tìm được
- Kết quả: sinh các dòng Kiểu thanh toán mới ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "The combination code/payment type already exists!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện

*   Thêm mới: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo mới Dòng loại thanh toán, hệ thống thực hiện tạo mới bản ghi tương ứng trong phân hệ kế toán.

Trạng thái và hành vi cụ thể của việc liên kết này chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với Loại khoản thanh toán.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng và quy tắc toàn cục. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường Công ty và không có quy tắc lọc theo công ty.

Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền. Vai trò của người dùng thuộc nhóm Người dùng nội bộ chưa được xác định cụ thể [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_payment_type.md](../../_tech/ke_toan_tai_chinh/account_payment_type.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
