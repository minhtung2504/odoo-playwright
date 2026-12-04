---
title: job.type
linh_vuc: Dự án & Thi công
loai: chung_tu
model: job.type
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# job.type

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại công việc là danh mục dùng để phân loại các loại công việc khác nhau.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### job.type: Loại công việc: Người dùng cơ bản có thể chỉnh sửa loại công việc không?
Cách hỏi khác: Người dùng cơ bản có quyền sửa loại công việc không?; Nhóm người dùng cơ bản có quyền gì với loại công việc?
Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền Đọc đối với loại công việc.
Xem mục Phân quyền.

#### job.type: Loại công việc: Trường Thứ tự tự động điền giá trị nào khi tạo mới?
Cách hỏi khác: Khi tạo mới loại công việc, trường Thứ tự mặc định là bao nhiêu?; Giá trị mặc định của Thứ tự là gì?
Hệ thống mặc định điền giá trị 10 cho trường Thứ tự khi tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Jobs ‣ Configuration ‣ Job Types.

Các trường bắt buộc khai báo:
- Tên
- Mã
- Loại

Không có danh mục cần khai báo trước.
Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Job Types.
2. Chọn nút Tạo (hoặc tương đương để tạo mới).
3. Nhập các thông tin bắt buộc:
   - Name
   - Code
   - Type
4. Nhấn nút Lưu.
Kết quả: Hệ thống tạo mới loại công việc với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của công việc. | Tùy chỉnh Xboss |
| Code | Code | Mã định danh cho công việc. | Tùy chỉnh Xboss |
| Type | Type | Phân loại loại hình công việc. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Thứ tự hiển thị của công việc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Code | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Type | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Material | Vật liệu |
| Labour | Nhân công |
| Overhead | Chi phí chung |

## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10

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

Chi tiết điều kiện thay đổi

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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
| Administrator | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với loại công việc. Người dùng thuộc nhóm Người dùng cơ bản có quyền Đọc đối với loại công việc.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

Vai trò Quản lý dự án có quyền quản lý loại công việc. Vai trò Người dùng cơ bản chỉ có quyền xem loại công việc.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/job_type.md](../../_tech/du_an_thi_cong/job_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
