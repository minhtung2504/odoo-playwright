---
title: Loại khen thưởng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.award.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Loại khen thưởng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại khen thưởng là danh mục dùng để quản lý các loại khen thưởng khác nhau.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới, cập nhật và xóa loại khen thưởng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới loại khen thưởng?
Cách hỏi khác: Cách tạo loại khen thưởng mới?; Các bước tạo loại khen thưởng?
Nhấn nút tạo mới, nhập thông tin vào trường Tên và nhấn nút lưu.
Xem mục Tạo mới Loại khen thưởng.

#### Loại khen thưởng: Người dùng nhóm Nhân viên khen thưởng có quyền gì?
Cách hỏi khác: Quyền của nhóm Nhân viên khen thưởng?; Nhân viên khen thưởng được làm gì?
Người dùng thuộc nhóm Nhân viên khen thưởng có quyền xem, tạo và sửa bản ghi.
Xem mục Phân quyền.

#### Loại khen thưởng: Người dùng nhóm Người dùng cơ bản có quyền gì?
Cách hỏi khác: Quyền của nhóm Người dùng cơ bản?; Nhóm Người dùng cơ bản được làm gì?
Người dùng thuộc nhóm Người dùng cơ bản có quyền xem bản ghi.
Xem mục Phân quyền.

#### Làm thế nào để xóa loại khen thưởng?
Cách hỏi khác: Cách xóa loại khen thưởng?; Xóa loại khen thưởng như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Tại sao không thể xóa loại khen thưởng?
Cách hỏi khác: Điều kiện xóa loại khen thưởng?; Tại sao không xóa được loại khen thưởng?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Làm thế nào để sửa loại khen thưởng?
Cách hỏi khác: Cách cập nhật loại khen thưởng?; Sửa loại khen thưởng như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Loại khen thưởng: Ai có quyền tạo mới loại khen thưởng?
Cách hỏi khác: quyền tạo loại khen thưởng; ai được tạo loại khen thưởng
Người dùng thuộc nhóm Quản trị khen thưởng và nhóm Nhân viên khen thưởng có quyền tạo bản ghi. Người dùng thuộc nhóm Người dùng cơ bản không có quyền này. Xem mục Phân quyền.

#### Loại khen thưởng: Trường Kích hoạt mặc định là gì?
Cách hỏi khác: mặc định trường Kích hoạt; giá trị mặc định của Kích hoạt
Trường Kích hoạt mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Configuration ‣ Awards ‣ Award Type.

Danh mục cần khai báo trước:
- Tên (bắt buộc).

Tham số cần bật:
- Không có.

Cách cấp số chứng từ:
- Không có.

## Quy trình

Loại khen thưởng không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới loại khen thưởng.
- Cập nhật thông tin loại khen thưởng.
- Xóa loại khen thưởng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Loại khen thưởng
1. Truy cập menu Award Type.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào trường Tên.
4. Nhấn nút lưu.

Kết quả: Hệ thống tạo mới bản ghi Loại khen thưởng.

## Kịch bản minh họa

Kịch bản 1: Tạo mới loại khen thưởng cơ bản

1. Truy cập menu Loại khen thưởng và chọn tạo mới.
2. Nhập các thông tin cần thiết cho loại khen thưởng.
3. Hệ thống tự điền các trường chưa xác định [?].
4. Nhấn Lưu để hoàn tất.
5. Hệ thống cho phép cập nhật thông tin loại khen thưởng sau khi tạo.
6. Hệ thống cho phép xóa loại khen thưởng.

Kịch bản 2: Cập nhật thông tin loại khen thưởng

1. Chọn loại khen thưởng cần chỉnh sửa từ danh sách.
2. Thay đổi các thông tin cần thiết.
3. Nhấn Lưu để cập nhật thay đổi.
4. Hệ thống cho phép xóa loại khen thưởng.

Chứng từ và bút toán

- Chứng từ được sinh: Chưa xác định [?].
- Bút toán: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của bản ghi. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả chi tiết cho bản ghi. | Tùy chỉnh Xboss |
| Kích hoạt | Active | Đánh dấu bản ghi đang hoạt động hay không. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Kích hoạt | Người dùng nhập | mặc định True | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Kích hoạt: mặc định True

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
| Hr Award User | có | có | có | - |
| Hr Award Manager | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị khen thưởng có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên khen thưởng có quyền xem, tạo và sửa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản có quyền xem bản ghi.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền.

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm mà người dùng thuộc về. Người dùng thuộc nhóm Quản trị khen thưởng sẽ có quyền của nhóm Nhân viên khen thưởng do quan hệ kế thừa.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_award_type.md](../../_tech/nhan_su_luong/hr_award_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
