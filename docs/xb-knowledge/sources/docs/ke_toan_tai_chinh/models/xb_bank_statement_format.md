---
title: xb.bank.statement.format
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.statement.format
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# xb.bank.statement.format

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Định dạng sao kê ngân hàng là cấu hình để thiết lập thông tin cơ bản của mẫu báo cáo ngân hàng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng nhập liệu định dạng sao kê ngân hàng, kiểm tra đối soát dữ liệu và xác nhận vào hệ thống.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo Mã định dạng sao kê phải duy nhất khi lưu chứng từ.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### xb.bank.statement.format: Định dạng sao kê: Khi tạo mới định dạng sao kê, hệ thống tự động điền những thông tin nào?
Cách hỏi khác: Các trường mặc định khi tạo mới; Giá trị mặc định của định dạng sao kê
Hệ thống tự động điền các giá trị sau: Sequence mặc định là 10, Active mặc định là True, Parser Type mặc định là Sao kê trực tuyến VN (Excel) và File Extension mặc định là xlsx.
Xem mục Giá trị tự động điền.

#### xb.bank.statement.format: Định dạng sao kê: Có thể xóa định dạng sao kê ở trạng thái nào?
Cách hỏi khác: Cho phép xóa khi nào; Xóa định dạng sao kê
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.statement.format: Định dạng sao kê: Có thể chỉnh sửa định dạng sao kê khi nào?
Cách hỏi khác: Cho phép sửa khi nào; Sửa định dạng sao kê
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.statement.format: Định dạng sao kê: Làm thế nào để tạo mới một định dạng sao kê?
Cách hỏi khác: Các bước tạo mới; Cách thiết lập cấu hình định dạng
Người dùng truy cập menu Định dạng sao kê, chọn tạo mới và nhập các thông tin bắt buộc gồm Tên, Mã, Loại trình xử lý sau đó nhấn Lưu.
Xem mục Tạo mới.

#### xb.bank.statement.format: Định dạng sao kê: Các trường nào bắt buộc phải nhập khi tạo mới?
Cách hỏi khác: thông tin bắt buộc định dạng sao kê; cần nhập gì khi tạo mới
Người dùng phải nhập các thông tin bắt buộc gồm Tên, Mã và Loại trình xử lý. Xem mục Cấu hình trước khi dùng.

#### xb.bank.statement.format: Định dạng sao kê: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: trường tự động điền định dạng sao kê; mặc định khi tạo mới
Hệ thống tự động điền các trường sau: Sequence mặc định là 10, Active mặc định là True, Parser Type mặc định là Sao kê trực tuyến VN (Excel) và File Extension mặc định là xlsx. Xem mục Giá trị tự động điền.

#### xb.bank.statement.format: Định dạng sao kê: Hệ thống có quy định số thứ tự chứng từ không?
Cách hỏi khác: số thứ tự chứng từ định dạng sao kê
Số thứ tự chứng từ không có. Xem mục Cấu hình trước khi dùng.

#### xb.bank.statement.format: Định dạng sao kê: Hệ thống có cho phép xóa định dạng sao kê không?
Cách hỏi khác: xóa định dạng sao kê; xóa bản ghi định dạng
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Định dạng sao kê.

Các trường bắt buộc khai báo:
* Tên
* Mã
* Loại trình xử lý

Số thứ tự chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Nhập liệu định dạng sao kê ngân hàng.
- Kiểm tra và đối soát dữ liệu.
- Xác nhận dữ liệu vào hệ thống.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Định dạng sao kê.
2. Chọn tạo mới để thiết lập cấu hình định dạng.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Mã
   - Loại trình xử lý
4. Lưu chứng từ.
Kết quả: Hệ thống tạo mới bản ghi định dạng sao kê với các thông tin cơ bản.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập và xác nhận dữ liệu sao kê ngân hàng

1. Nhập liệu định dạng sao kê ngân hàng.
2. Kiểm tra và đối soát dữ liệu.
3. Xác nhận dữ liệu vào hệ thống.

Hệ thống tự điền các trường dựa trên dữ liệu định dạng sao kê ngân hàng.

Chứng từ được sinh sau khi xác nhận dữ liệu vào hệ thống.

Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của hệ thống.

Số liệu minh họa:
- Số tiền: 1.000.000 VNĐ.
- Trạng thái: Chưa xác định [?].

> **Lưu ý:** Các bước kiểm tra và đối soát dữ liệu chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của đối tượng. | Tùy chỉnh Xboss |
| Code | Code | Mã định danh của đối tượng. | Tùy chỉnh Xboss |
| Sequence | Sequence | Thứ tự hiển thị của đối tượng. | Tùy chỉnh Xboss |
| Active | Active | Trạng thái kích hoạt của đối tượng. | Tùy chỉnh Xboss |
| Parser Type | Parser Type | Loại định dạng dữ liệu. | Tùy chỉnh Xboss |
| File Extension | File Extension | Đuôi định dạng của tệp tin. | Tùy chỉnh Xboss |
| Description | Description | Mô tả chi tiết về đối tượng. | Tùy chỉnh Xboss |
| Sample Filename | Sample Filename | Tên tệp mẫu dùng để kiểm tra hoặc làm tài liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Code | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Sequence | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Parser Type | Người dùng nhập | mặc định Sao kê trực tuyến VN (Excel) | Luôn bắt buộc | Luôn sửa được |
| File Extension | Người dùng nhập | mặc định xlsx | - | Luôn sửa được |
| Description | Người dùng nhập | - | - | Luôn sửa được |
| Sample Filename | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Parser Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sao kê trực tuyến VN (Excel) | Loại định dạng sao kê từ ngân hàng Việt Nam. |

## Giá trị tự động điền

Lúc tạo mới:
- Sequence: mặc định 10
- Active: mặc định True
- Parser Type: mặc định Sao kê trực tuyến VN (Excel)
- File Extension: mặc định xlsx

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Mã định dạng sao kê phải duy nhất." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Billing | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên kế toán có quyền xem mẫu báo cáo ngân hàng, trong khi Quản lý kế toán có quyền xem, tạo, chỉnh sửa và xóa.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng: quyền truy cập mẫu dữ liệu được gộp qua nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền [?].

Vai trò Nhân viên kế toán có quyền xem mẫu báo cáo ngân hàng.
Vai trò Quản lý kế toán có quyền xem, tạo, chỉnh sửa và xóa mẫu báo cáo ngân hàng.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_statement_format.md](../../_tech/ke_toan_tai_chinh/xb_bank_statement_format.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
