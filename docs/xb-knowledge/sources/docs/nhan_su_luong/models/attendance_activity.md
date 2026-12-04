---
title: Hoạt động vào/ra
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: attendance.activity
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hoạt động vào/ra

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hoạt động điểm danh
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập hoạt động vào và nhập hoạt động ra
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Tên hoạt động điểm danh phải là duy nhất
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hoạt động vào/ra: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có thông tin nào tự động điền không?; Hệ thống có tự động điền gì không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Hoạt động vào/ra: Tại sao không lưu được hoạt động vào/ra khi trùng tên?
Cách hỏi khác: Tại sao không lưu được khi trùng tên?; Tại sao hệ thống báo lỗi khi lưu?
Hệ thống báo lỗi "The Name of the attendance activity must be unique!" vì tên hoạt động vào/ra phải là duy nhất.
Xem mục Quy tắc chặn.

#### Hoạt động vào/ra: Người dùng nội bộ có thể chỉnh sửa hoạt động vào/ra không?
Cách hỏi khác: Người dùng nội bộ có quyền chỉnh sửa không?; Người dùng nội bộ có được sửa không?
Người dùng nội bộ chỉ có quyền xem dữ liệu.
Xem mục Phân quyền.

#### Hoạt động vào/ra: Quản trị thiết bị điểm danh có quyền gì?
Cách hỏi khác: Vai trò Quản trị thiết bị điểm danh được làm gì?; Quyền của Quản trị thiết bị điểm danh?
Vai trò này có quyền xem, tạo, chỉnh sửa và xóa dữ liệu.
Xem mục Phân quyền.

#### Hoạt động vào/ra: Hệ thống có quy định về trạng thái của hoạt động vào/ra không?
Cách hỏi khác: Có trạng thái cho hoạt động vào/ra không?; Trạng thái của hoạt động vào/ra là gì?
Chứng từ không có trường trạng thái.
Xem mục Quy trình.

#### Hoạt động vào/ra: Hệ thống có tự động điền thông tin nào cho hoạt động vào/ra không?
Cách hỏi khác: Có trường nào tự động lấy dữ liệu không?; Các trường tự động điền là gì?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Attendances ‣ Attendance Machines ‣ Attendance Activity.

Danh mục cần khai báo trước: không có.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Nhập hoạt động vào
- Nhập hoạt động ra

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Attendance Activity.
2. Nhập thông tin vào trường Tên.
3. Hệ thống lưu bản ghi mới.

Kết quả: Bản ghi hoạt động vào/ra được tạo thành công.

## Kịch bản minh họa

Mức tin cậy: [?]

### Hoạt động vào
1. Nhập hoạt động vào hệ thống.
2. Hệ thống tự điền các trường dựa trên dữ liệu nhập.
3. Chứng từ được tạo với trạng thái hoạt động vào.
4. Hệ thống ghi nhận bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình.
- Có: Tài khoản lấy từ trường cấu hình.
5. Chứng từ được lưu và hoàn tất.

### Hoạt động ra
1. Nhập hoạt động ra hệ thống.
2. Hệ thống tự điền các trường dựa trên dữ liệu nhập.
3. Chứng từ được tạo với trạng thái hoạt động ra.
4. Hệ thống ghi nhận bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình.
- Có: Tài khoản lấy từ trường cấu hình.
5. Chứng từ được lưu và hoàn tất.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên hoạt động điểm danh | Tùy chỉnh Xboss |
| Trạng thái vào/ra | Attendance Status | Các trạng thái vào/ra của hoạt động này | Tùy chỉnh Xboss |
| SL trạng thái | Status Count | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trạng thái vào/ra | Người dùng nhập | - | - | Luôn sửa được |
| SL trạng thái | Tự tính | tự tính từ Trạng thái vào/ra | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "The Name of the attendance activity must be unique!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Hoạt động vào/ra | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Việc thêm hoặc xóa chứng từ chưa xác định [?].
- Việc xóa chứng từ chưa xác định [?].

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
| attendance devices manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị thiết bị điểm danh có quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Người dùng thuộc nhóm Người dùng nội bộ chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường Công ty trên mẫu dữ liệu này nên không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

Vai trò Quản trị thiết bị điểm danh có quyền thực hiện các thao tác trên dữ liệu điểm danh. Vai trò Người dùng nội bộ chỉ có quyền xem dữ liệu.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Trạng thái vào/ra | Danh sách dòng con của chứng từ | Trạng thái vào/ra |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/attendance_activity.md](../../_tech/nhan_su_luong/attendance_activity.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
