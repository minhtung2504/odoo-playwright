---
title: Thẻ mẫu chữ ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.template.tag
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Thẻ mẫu chữ ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thẻ mẫu chữ ký là chức năng cho phép tạo và quản lý các mẫu chữ ký.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới thẻ mẫu chữ ký và xác nhận thông tin để sử dụng trong các chứng từ liên quan.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo Tag name already exists khi lưu nếu tên thẻ đã tồn gộp.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới thẻ mẫu chữ ký?
Cách hỏi khác: Các bước tạo thẻ mới; Cách tạo thẻ mẫu chữ ký
Nhấn nút lưu sau khi nhập thông tin vào trường Tên thẻ để hoàn tất. Hệ thống tạo mới bản ghi Thẻ mẫu chữ ký với thông tin đã nhập. Xem mục Tạo mới.

#### Thẻ mẫu chữ ký: Hệ thống có yêu cầu cấu hình gì trước, sử dụng không?
Cách hỏi khác: Cần cài đặt gì trước khi dùng?
Hệ thống không yêu cầu khai báo danh mục hay bật tham số nào trước khi sử dụng. Xem mục Cấu hình trước khi dùng.

#### Thẻ mẫu chữ ký: Người dùng thuộc nhóm Người dùng ký có quyền gì?
Cách hỏi khác: Quyền của nhóm Người dùng ký; Nhóm Người dùng ký được làm gì?
Người dùng thuộc nhóm Người dùng ký chỉ có quyền xem các thẻ mẫu chữ ký. Xem mục Phân quyền.

#### Thẻ mẫu chữ ký: Người dùng thuộc nhóm Quản trị viên ký có quyền gì?
Cách hỏi khác: Quyền của nhóm Quản trị viên ký; Nhóm Quản trị viên ký được làm gì?
Người dùng thuộc nhóm Quản trị viên ký có quyền xem, tạo, sửa và xóa các thẻ mẫu chữ ký. Xem mục Phân quyền.

#### Hệ thống có quy định về cách cấp số chứng từ cho thẻ mẫu chữ ký không?
Cách hỏi khác: Cách đánh số thẻ mẫu chữ ký?
Hệ thống không có quy định về cách cấp số chứng từ. Xem mục Cấu hình trước khi dùng.

#### Khi tạo mới thẻ mẫu chữ ký, trường Mã màu được điền như thế nào?
Cách hỏi khác: Mã màu mặc định là gì?
Hệ thống tự động điền mã màu mặc định là [?]. Xem mục Giá trị tự động điền.

#### Thẻ mẫu chữ ký: Trường Mã màu tự động lấy giá trị từ đâu?
Cách hỏi khác: Mã màu mặc định; lấy giá trị mã màu
Hệ thống tự động lấy giá trị mặc định khi tạo mới. Xem mục Giá trị tự động điền.

#### Thẻ mẫu chữ ký: Hệ thống có yêu cầu cấu hình gì trước khi sử dụng không?
Cách hỏi khác: Cấu hình trước khi dùng; cần cài đặt gì trước
Hệ thống không yêu cầu khai báo danh mục hay bật tham số nào trước khi sử dụng. Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Sign ‣ Configuration ‣ Tags.

Hệ thống không yêu cầu khai báo danh mục trước khi sử dụng.

Hệ thống không yêu cầu bật tham số nào trước khi sử dụng.

Không có quy định về cách cấp số chứng từ.

## Quy trình

Thẻ mẫu chữ ký không có trường trạng thái.

### Các bước chính của chức năng
1. Tạo mới thẻ mẫu chữ ký.
2. Lưu và xác nhận thông tin mẫu chữ ký.
3. Sử dụng mẫu chữ ký trong các chứng từ liên quan.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Tags.
2. Chọn chức năng tạo mới Thẻ mẫu chữ ký.
3. Nhập thông tin vào trường Tên thẻ.
4. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới bản ghi Thẻ mẫu chữ ký với thông tin đã nhập.

## Kịch bản minh họa

1. Người dùng tạo mới thẻ mẫu chữ ký với các thông tin cơ bản.
2. Hệ thống lưu và xác nhận thông tin mẫu chữ ký.
3. Người dùng chọn mẫu chữ ký này khi lập các chứng từ liên quan.

Số liệu minh họa:
- Tên mẫu chữ ký: Mẫu chữ ký duyệt nội bộ.
- Nội dung: [?]
- Các trường khác: [?]

Trạng thái:
- Thẻ mẫu chữ ký không có trường trạng thái.

Chứng từ được sinh:
- Hệ thống không sinh chứng từ từ việc tạo thẻ mẫu chữ ký.

Bút toán:
- Hệ thống không phát sinh bút toán khi tạo thẻ mẫu chữ ký.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên thẻ | Tag Name | Tên thẻ | Tùy chỉnh Xboss |
| Mã màu | Color Index | Mã màu | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên thẻ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã màu | Người dùng nhập | mặc định _get_default_color | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Mã màu: mặc định _get_default_color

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
| Lưu (ràng buộc cơ sở dữ liệu) | "Tag name already exists!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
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
| sign user | có | - | - | - |
| sign manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng ký chỉ có quyền xem các thẻ mẫu chữ ký. Người dùng thuộc nhóm Quản trị viên ký có quyền xem, tạo, sửa và xóa các thẻ mẫu chữ ký.

Quy tắc lọc bản ghi áp dụng cho mọi người [?]. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu thông qua các nhóm người dùng. Đối với các dữ liệu đa công ty, mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn dựa trên nhóm người dùng [?]. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_template_tag.md](../../_tech/ke_toan_tai_chinh/sign_template_tag.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
