---
title: Loại vi phạm
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.violation.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Loại vi phạm

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại vi phạm là danh mục quản lý các loại vi phạm.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới và quản lý danh mục loại vi phạm.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại vi phạm: Làm thế nào để tạo mới loại vi phạm?
Cách hỏi khác: Cách tạo loại vi phạm; Các bước tạo mới
Nhấn nút tạo mới tại menu Violation Type, nhập thông tin vào trường Tên và lưu chứng từ. Hệ thống tạo mới loại vi phạm với tên đã nhập.
Xem mục Hướng dẫn thao tác.

#### Loại vi phạm: Hệ thống có tự động điền thông tin gì khi tạo mới không?
Cách hỏi khác: Thông tin mặc định khi tạo mới; Có tự động điền gì không
Trường Tích cực mặc định là True.
Xem mục Giá trị tự động điền.

#### Loại vi phạm: ai có quyền sửa loại vi phạm?
Cách hỏi khác: ai được sửa loại vi phạm?; quyền chỉnh sửa loại vi phạm?
Người dùng thuộc nhóm Quản trị kỷ luật và Nhân viên kỷ luật có quyền sửa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản không có quyền sửa. Xem mục Phân quyền.

#### Loại vi phạm: ai có quyền xem loại vi phạm?
Cách hỏi khác: ai được xem loại vi phạm?; quyền xem loại vi phạm?
Người dùng thuộc nhóm Quản trị kỷ luật, Nhân viên kỷ luật và Người dùng cơ bản đều có quyền xem bản ghi. Xem mục Phân quyền.

#### Loại vi phạm: ai có quyền xóa loại vi phạm?
Cách hỏi khác: ai được xóa loại vi phạm?; quyền xóa loại vi phạm?
Chỉ người dùng thuộc nhóm Quản trị kỷ luật có quyền xóa bản ghi. Xem mục Phân quyền.

#### Loại vi phạm: trường Tích cực có tự động điền không?
Cách hỏi khác: trường Tích cực mặc định là gì?; Tích cực tự động điền thế nào?
Trường Tích cực mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Nhân viên ‣ Cấu hình ‣ Kỷ luật ‣ Loại vi phạm.

Danh mục cần khai báo trước:
- Tên

Cách cấp số chứng từ: không có.

## Quy trình

Loại vi phạm không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới loại vi phạm.
- Lưu và quản lý danh mục loại vi phạm.

## Hướng dẫn thao tác

1. Truy cập menu Violation Type.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào trường Tên.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới loại vi phạm với tên đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới loại vi phạm

1. Người dùng chọn chức năng tạo mới loại vi phạm.
2. Người dùng nhập thông tin vào các trường của Loại vi phạm.
3. Hệ thống lưu thông tin vào danh mục.
4. Hệ thống hiển thị loại vi phạm trong danh mục quản lý.

Trạng thái:
- Loại vi phạm không có trường trạng thái.

Chứng từ được sinh:
- Không có chứng từ được sinh.

Bút toán:
- Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của đối tượng. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả chi tiết cho đối tượng. | Tùy chỉnh Xboss |
| Tích cực | Active | Đánh dấu trạng thái hoạt động của đối tượng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Tích cực | Người dùng nhập | mặc định True | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Tích cực: mặc định True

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
| Hr Discipline User | có | có | có | - |
| Hr Discipline Manager | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị kỷ luật có quyền xem, tạo, sửa và xóa bản ghi Loại vi phạm. Người dùng thuộc nhóm Nhân viên kỷ luật có quyền xem, tạo và sửa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các nút và menu không bị ẩn theo nhóm. Các chức năng chạy vượt phân quyền chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_violation_type.md](../../_tech/nhan_su_luong/hr_violation_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
