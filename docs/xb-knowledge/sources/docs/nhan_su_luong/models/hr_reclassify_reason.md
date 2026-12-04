---
title: Lý do
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.reclassify.reason
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Lý do

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Các bước chính của chức năng chưa xác định [?]
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lý do: Tại sao không có quyền xóa bản ghi?
Cách hỏi khác: Tại sao không xóa được; quyền xóa
Người dùng thuộc nhóm Nhân viên lý do tái phân loại không có quyền Xóa. Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền

#### Lý do: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có tự động điền không; thông tin tự động
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền

#### Lý do: Khi nào có thể thêm hoặc xóa chứng từ?
Cách hỏi khác: Khi nào được thêm; khi nào được xóa
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái

#### Lý do: Các bước thực hiện chức năng này là gì?
Cách hỏi khác: Quy trình thực hiện; các bước thực hiện
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình

#### Lý do: Nhân viên có quyền tạo chứng từ không?
Cách hỏi khác: Nhân viên có được tạo không?; quyền tạo của nhân viên?
Người dùng thuộc nhóm Nhân viên lý do tái phân loại có quyền Đọc, Ghi và Tạo bản ghi.
Xem mục Phân quyền.

#### Lý do: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có trường nào tự động điền không?; dữ liệu tự động điền?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng chưa xác định [?].

## Hướng dẫn thao tác

1. Chọn mục Lý do từ danh sách.
2. Nhập Tên.
3. Nhấn nút để lưu.

Kết quả: Hệ thống tạo mới chứng từ với thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chứng từ được tạo với các thông tin cơ bản. Do quy trình các bước chính của chức năng chưa xác định [?], các bước thực hiện chưa được mô tả. Hệ thống chưa xác định [?] các trường tự điền và các chứng từ được sinh ra từ kịch bản này. Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Lý do | Reason | Lý do | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lý do | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| reclassify manager | có | có | có | có |
| reclassify user | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị lý do tái phân loại có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Người dùng thuộc nhóm Nhân viên lý do tái phân loại có quyền Đọc, Ghi và Tạo bản ghi nhưng không có quyền Xóa.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng và các quy tắc toàn cục. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường Công ty và không có quy tắc lọc theo công ty.

Các nút và menu được hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống chưa được xác định [?]. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_reclassify_reason.md](../../_tech/nhan_su_luong/hr_reclassify_reason.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
