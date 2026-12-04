---
title: Loại IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: ipc.type
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Loại IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại IPC là danh mục để quản lý các loại công việc.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại IPC: Loại chặn: Tại sao không thể xóa chứng từ?
Cách hỏi khác: Điều kiện để xóa chứng từ là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Loại IPC: Loại chặn: Tại sao không thể thêm chứng từ?
Cách hỏi khác: Điều kiện để thêm chứng từ là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Loại trạng thái: Trạng thái mặc định của loại IPC khi tạo mới là gì?
Cách hỏi khác: Khi tạo mới loại IPC thì trường Đang hoạt động có giá trị nào?
Trường Đang hoạt động mặc định là True.
Xem mục Giá trị tự động điền.

#### Loại IPC: Loại Phân quyền: Người dùng thuộc nhóm Quản lý dự án có quyền gì?
Cách hỏi khác: Vai trò Quản lý dự án được làm gì?; quyền của nhóm Quản lý dự án?
Người dùng thuộc nhóm Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa dữ liệu.
Xem mục Phân quyền.

#### Loại IPC: Loại Tự điền: Trường Đang hoạt động được tự động điền như thế nào?
Cách hỏi khác: Trạng thái hoạt động mặc định là gì?; khi tạo mới trường Đang hoạt động tự lấy giá trị nào?
Trường Đang hoạt động mặc định là True khi tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Project → Configuration → IPC → IPC Types.

Không có danh mục cần khai báo trước.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Loại IPC không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu IPC Types.
2. Nhập Tên công việc.
3. Hệ thống lưu thông tin loại IPC mới.

Kết quả: Loại IPC được tạo thành công với tên công việc đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản loại IPC
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Thứ tự | Sequence | Số thứ tự của công việc. | Tùy chỉnh Xboss |
| Tên công việc | Name | Tên của công việc. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Trạng thái hoạt động của công việc. | Tùy chỉnh Xboss |
| Loại IPC | IPC Type | Loại IPC của công việc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Tên công việc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Loại IPC | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại IPC:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| IPC AB | IPC cho đơn vị AB |
| IPC nhà thầu | IPC thanh toán cho nhà thầu |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True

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
| Billing | có | - | - | - |
| User | có | - | - | - |
| Billing Administrator | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý hóa đơn và Quản lý dự án có quyền xem dữ liệu. Người dùng thuộc nhóm Quản lý tài khoản và Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa dữ liệu.
Hệ thống không thiết lập quy tắc lọc bản ghi cho các nhóm người dùng.
Mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty.
Các trường, nút và menu không bị ẩn theo nhóm.
Hệ thống không có chức năng chạy vượt phân quyền.
Vai trò Quản lý tài khoản có quyền RWCD [Code].
Vai trò Quản lý dự án có quyền RWCD [Code].
Vai trò Quản lý hóa đơn có quyền R [Code].
Vai trò Quản lý dự án (User) có quyền R [Code].
Quyền truy cập được gộp từ các nhóm người dùng thuộc quyền quản lý.
Quy tắc lọc bản ghi áp dụng cho mọi người chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/ipc_type.md](../../_tech/du_an_thi_cong/ipc_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
