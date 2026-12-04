---
title: Mục chữ ký Loại
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.item.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Mục chữ ký Loại

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý các loại chữ ký.
- [Ai thao tác](#phân-quyền): Người ký
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác trên Mục chữ ký Loại và hệ thống xử lý nghiệp vụ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Tự động điền trường đối tác báo lỗi Malformed expression.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mục chữ ký Loại: Tại sao không lưu được khi thay đổi trường đối tác?
Cách hỏi khác: Lỗi khi lưu thay đổi đối tác; Tại sao báo lỗi Malformed expression
Hệ thống báo lỗi "Malformed expression: %(exp)s" khi người dùng lưu thay đổi Tự động điền trường đối tác. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Mục chữ ký Loại: Các trường nào là bắt buộc khi tạo mới?
Cách hỏi khác: Những thông tin nào cần nhập khi tạo mới?
Người dùng phải nhập các trường Tên Trường, Loại, Tiền tip, Chiều rộng mặc định và Chiều cao mặc định. Xem mục Tạo mới.

#### Mục chữ ký Loại: Các giá trị mặc định khi tạo mới là gì?
Cách hỏi khác: Giá trị mặc định của loại chữ ký; Các trường mặc định khi tạo mới
Khi tạo mới, hệ thống tự động điền các giá trị sau: Loại là Văn bản, Tiền tip là fill in, Chiều rộng mặc định là 0.15 và Chiều cao mặc định là 0.015. Xem mục Giá trị tự động điền.

#### Mục chữ ký Loại: Ai có quyền thực hiện các thao tác trên loại chữ ký?
Cách hỏi khác: Ai được quyền tạo và sửa loại chữ ký?
Người dùng thuộc nhóm Người ký có quyền xem, tạo, sửa và xóa các bản ghi trong loại chữ ký. Xem mục Phân quyền.

#### Mục chữ ký Loại: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: trường mặc định khi tạo mới; các giá trị mặc định của loại chữ ký
Hệ thống tự động điền các giá trị sau: Loại là Văn bản, Tiền tip là fill in, Chiều rộng mặc định là 0.15 và Chiều cao mặc định là 0.015.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Sign ‣ Configuration ‣ Field Types.

Hệ thống không yêu cầu khai báo danh mục trước.

Hệ thống không yêu cầu bật tham số nào trước khi sử dụng.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Người dùng thực hiện các thao tác nghiệp vụ trên Mục chữ ký Loại.
- Hệ thống thực hiện các xử lý nghiệp vụ liên quan đến Mục chữ ký Loại.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Field Types.
2. Chọn nút tạo mới.
3. Nhập các thông tin bắt buộc:
    - Tên Trường
    - Loại
    - Tiền tip
    - Chiều rộng mặc định
    - Chiều cao mặc định
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới bản ghi với các thông tin đã nhập.

> **Lưu ý:** Các trường Tên Trường, Loại, Tiền tip, Chiều rộng mặc định và Chiều cao mặc định là bắt buộc.

## Kịch bản minh họa

Người dùng thực hiện các thao tác nghiệp vụ trên Mục chữ ký Loại. Hệ thống thực hiện các xử lý nghiệp vụ liên quan đến Mục chữ ký Loại.

Chứng từ được sinh sau khi hoàn tất các thao tác trên Mục chữ ký Loại.

Hệ thống tự điền các trường dựa trên dữ kiện của Mục chữ ký Loại.

Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của Mục chữ ký Loại.

> **Lưu ý:** Các bước xử lý cụ thể của hệ thống và các trường tự động điền chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên Trường | Field Name | Dùng để đặt tên cho đối tượng. | Tùy chỉnh Xboss |
| Loại | Type | Dùng để phân loại loại hình. | Tùy chỉnh Xboss |
| Tiền tip | Tip | Dường cho gợi ý khi ký. | Tùy chỉnh Xboss |
| Trình giữ chỗ | Placeholder | Hiển thị văn bản mẫu trong trường. | Tùy chỉnh Xboss |
| Chiều rộng mặc định | Default Width | Thiết lập chiều rộng mặc định. | Tùy chỉnh Xboss |
| Chiều cao mặc định | Default Height | Thiết lập chiều cao mặc định. | Tùy chỉnh Xboss |
| Tự động điền trường đối tác | Auto-fill Partner Field | Tên trường trên đối tác để tự động điền khi ký. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên Trường | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Văn bản | Luôn bắt buộc | Luôn sửa được |
| Tiền tip | Người dùng nhập | mặc định fill in | Luôn bắt buộc | Luôn sửa được |
| Trình giữ chỗ | Người dùng nhập | - | - | Luôn sửa được |
| Chiều rộng mặc định | Người dùng nhập | mặc định 0.15 | Luôn bắt buộc | Luôn sửa được |
| Chiều cao mặc định | Người dùng nhập | mặc định 0.015 | Luôn bắt buộc | Luôn sửa được |
| Tự động điền trường đối tác | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chữ ký | Dùng cho chữ ký |
| Ký nháy | Dùng cho ký nháy |
| Văn bản | Dùng cho văn bản |
| Văn bản nhiều dòng | Dùng cho văn bản nhiều dòng |
| Ô đánh dấu | Dùng cho ô đánh dấu |
| Lựa chọn | Dùng cho lựa chọn |

## Giá trị tự động điền

Lúc tạo mới:
- Loại: mặc định Văn bản
- Tiền tip: mặc định fill in
- Chiều rộng mặc định: mặc định 0.15
- Chiều cao mặc định: mặc định 0.015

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
| Lưu thay đổi Tự động điền trường đối tác | "Malformed expression: %(exp)s" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm | Khả năng xóa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Trạng thái cho phép xóa |
| :--- | :--- |
| - | - |

Chưa xác định [?] khả năng thêm hoặc xóa cho các trường thuộc Mục chữ ký Loại.
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| sign user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người ký được quyền xem, tạo, sửa và xóa các bản ghi trong loại chữ ký.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với hệ thống đa công ty, mẫu dữ liệu này không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò Người ký có quyền thực hiện các thao tác trên loại chữ ký [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_item_type.md](../../_tech/ke_toan_tai_chinh/sign_item_type.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
