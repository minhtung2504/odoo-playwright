---
title: Trạng thái vào/ra
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: attendance.state
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Trạng thái vào/ra

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Trạng thái thiết bị chấm công
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Các thông báo lỗi khi lưu dữ liệu trùng lặp mã số hoặc loại hoạt động
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trạng thái vào/ra: Khi nào có thể xóa trạng thái thiết bị?
Cách hỏi khác: Xóa trạng thái thiết bị như thế nào?; Điều kiện xóa dữ liệu
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### Trạng thái vào/ra: Làm thế nào để tạo mới trạng thái thiết bị?
Cách hỏi khác: Cách tạo mới trạng thái; Các bước tạo mới
Nhập các thông tin bắt buộc gồm Tên, Hoạt động, Mã số và Kiểu hoạt động. Hệ thống ghi nhận thông tin mới dựa trên các trường bắt buộc này. Xem mục Tạo mới.

#### Trạng thái vào/ra: Hệ thống có tự động điền thông tin nào khi tạo mới không?
Cách hỏi khác: Trường tự động điền; Có hiệu lực mặc định là gì?
Trường Có hiệu lực mặc định là True. Xem mục Giá trị tự động điền.

#### Trạng thái vào/ra: Trường Có hiệu lực được tự động điền như thế nào?
Cách hỏi khác: Giá trị mặc định của Có hiệu lực; Tự động điền Có hiệu lực
Trường Có hiệu lực mặc định là True khi tạo mới. Ví dụ: Khi tạo mới một trạng thái thiết bị, hệ thống tự động chọn Có hiệu lực là True. Xem mục Giá trị tự động điền.

#### Trạng thái vào/ra: Hệ thống có quy định nào về việc xóa trạng thái thiết bị không?
Cách hỏi khác: Điều kiện xóa trạng thái; Xóa dữ liệu trạng thái
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Trạng thái vào/ra: Các quy tắc lọc bản ghi áp dụng cho ai?
Cách hỏi khác: Quy tắc lọc bản ghi; Điều kiện lọc dữ liệu
Quy tắc lọc bản ghi áp dụng cho mọi người [?]. Xem mục Phân quyền.

#### Trạng thái vào/ra: Các trường bắt buộc khi tạo mới trạng thái thiết bị là gì?
Cách hỏi khác: Thông tin bắt buộc tạo mới; Các trường bắt buộc
Các thông tin bắt buộc bao gồm Tên, Hoạt động, Mã số và Kiểu hoạt động. Xem mục Tạo mới.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Attendances ‣ Attendance Machines ‣ Attendance Status.

Danh mục cần khai báo trước: không có.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Attendance Status.
2. Nhập các thông tin bắt buộc:
   - Tên
   - Hoạt động
   - Mã số
   - Kiểu hoạt động
3. Hệ thống chưa xác định các nút và số chứng từ cần thiết để hoàn tất việc tạo mới [?].

Kết quả: Hệ thống ghi nhận thông tin mới dựa trên các trường bắt buộc.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chứng từ không có trường trạng thái. Các bước chính của chức năng chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên trạng thái điểm danh. | Tùy chỉnh Xboss |
| Mã số | Code Number | Mã số định danh cho trạng thái. | Tùy chỉnh Xboss |
| Kiểu hoạt động | Activity Type | - | Tùy chỉnh Xboss |
| Có hiệu lực | Active | Trạng thái có hiệu lực để sử dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã số | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kiểu hoạt động | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Có hiệu lực | Người dùng nhập | mặc định True | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu hoạt động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đăng nhập | Nhân viên thực hiện đăng nhập vào hệ thống |
| Đăng xuất | Nhân viên thực hiện đăng xuất khỏi hệ thống |

## Giá trị tự động điền

Lúc tạo mới:
- Có hiệu lực: mặc định True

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The Code must be unique!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The state name must be unique within the same activity!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Activity Type and Activity must be unique! Please recheck if you have previously defined an attendance status with the same Activity Type and Activity" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái vào | Trạng thái ra | Khả năng chỉnh sửa | Khả năng xóa |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | Chưa xác định [?] | Chưa xác định [?] |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| attendance devices manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý thiết bị chấm công có quyền xem, tạo, sửa và xóa dữ liệu trạng thái thiết bị. Người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người [?]. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, chỉ cần một nhóm cho phép quyền truy cập là đủ. Các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện.

Mẫu dữ liệu trạng thái thiết bị không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò Quản lý thiết bị chấm công có thể thực hiện các thao tác quản trị thiết bị [?]. Vai trò Người dùng thông thường chỉ có quyền xem [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/attendance_state.md](../../_tech/nhan_su_luong/attendance_state.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
