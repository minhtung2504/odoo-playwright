---
title: Lập kế hoạch vai trò
linh_vuc: -
loai: chung_tu
model: planning.role
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Lập kế hoạch vai trò

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý kế hoạch vai trò
- [Ai thao tác](#phân-quyền): Người dùng kế hoạch và Quản trị kế hoạch
- [Quy trình](#quy-trình): Tạo mới và cập nhật thông tin kế hoạch vai trò
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lập kế hoạch vai trò: Tại sao không thể xóa hoặc sửa bản ghi?
Cách hỏi khác: Điều kiện xóa và sửa là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Lập kế hoạch vai trò: Làm thế nào để tạo mới kế hoạch vai trò?
Cách hỏi khác: Các bước tạo mới là gì?
Người dùng truy cập menu Roles, nhập thông tin vào trường Tên và hệ thống lưu bản ghi mới. Xem mục Tạo mới.

#### Lập kế hoạch vai trò: Người dùng nhóm Người dùng kế hoạch có quyền gì?
Cách hỏi khác: Quyền của Người dùng kế hoạch là gì?
Người dùng thuộc nhóm Người dùng kế hoạch chỉ có quyền xem. Xem mục Phân quyền.

#### Lập kế hoạch vai trò: Người dùng nhóm Quản trị kế hoạch có quyền gì?
Cách hỏi khác: Quyền của Quản trị kế hoạch là gì?
Người dùng thuộc nhóm Quản trị kế hoạch có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Xem mục Phân quyền.

#### Lập kế hoạch vai trò: Trường Đang hoạt động tự động điền giá trị nào?
Cách hỏi khác: Trạng thái hoạt động mặc định là gì?; trường Đang hoạt động tự động điền gì?
Trường Đang hoạt động mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

#### Lập kế hoạch vai trò: Trường Công ty được lấy từ đâu khi tạo mới?
Cách hỏi khác: Công ty tự động điền từ đâu?; trường Công ty lấy giá trị từ đâu?
Trường Công ty mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Lập kế hoạch vai trò: Trường Màu sắc mặc định là gì?
Cách hỏi khác: Màu sắc mặc định là gì?; trường Màu sắc tự động điền gì?
Trường Màu sắc mặc định là giá trị mặc định của màu sắc khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn Planning ‣ Configuration ‣ Roles để thiết lập các thông tin cần thiết.

Người dùng cần khai báo các danh mục sau:
* Công ty
* Tên

Hệ thống không có tham số cần bật trước khi sử dụng.
Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới kế hoạch vai trò.
2. Cập nhật thông tin kế hoạch vai trò.
3. Lưu và xác nhận kế hoạch vai trò.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Roles.
2. Nhập thông tin vào trường Tên.
3. Hệ thống lưu bản ghi mới.

Kết quả: Bản ghi kế hoạch vai trò được tạo thành công.

## Kịch bản minh họa

Người dùng tạo mới kế hoạch vai trò để thiết lập các thông tin cần thiết.

1. Người dùng chọn tạo mới kế hoạch vai trò.
2. Người dùng nhập các thông tin vào các trường tương ứng.
3. Người dùng nhấn Lưu để lưu thông tin.
4. Người dùng nhấn Xác nhận để hoàn tất kế hoạch.

Hệ thống tự điền các trường dựa trên dữ kiện hiện có chưa xác định [?].
Chứng từ được sinh ra sau khi người dùng nhấn Xác nhận.
Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Trạng thái hoạt động của bản ghi. | Tùy chỉnh Xboss |
| Tên | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Màu sắc | Color | Màu sắc hiển thị trên hệ thống. | Tùy chỉnh Xboss |
| Nhân viên | Resources | Danh sách nhân viên tích hợp. | Tùy chỉnh Xboss |
| Trình tự | Sequence | Trứ tự hiển thị của bản ghi. | Tùy chỉnh Xboss |
| Lập kế hoạch thuộc tính ca làm | Planning Slot Properties | Lập kế hoạch thuộc tính ca làm. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lị bản ghi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định _get_default_color | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | - | - | Luôn sửa được |
| Lập kế hoạch thuộc tính ca làm | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Màu sắc: mặc định _get_default_color
- Công ty: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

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
| user | có | - | - | - |
| User | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị kế hoạch có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng kế hoạch chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không có công ty. Hệ thống kiểm tra quyền dựa trên sự kết hợp của quyền mẫu dữ liệu và nhóm người dùng. Đối với nhiều công ty, hệ thống kiểm tra trường công ty và áp dụng quy tắc lọc theo công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò của Người dùng kế hoạch là [?].
Vai trò của Quản trị kế hoạch là [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/planning_role.md](../../_tech/nhan_su_luong/planning_role.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
