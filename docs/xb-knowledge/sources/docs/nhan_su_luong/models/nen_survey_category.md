---
title: Danh mục khảo sát
linh_vuc: -
loai: chung_tu
model: survey.category
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Danh mục khảo sát

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Danh mục khảo sát là danh mục dùng cho khảo sát.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới danh mục khảo sát, xem chi tiết danh mục khảo sát, chỉnh sửa danh mục khảo sát, xóa danh mục khảo sát.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Danh mục khảo sát: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: trường tự động điền; mặc định là gì?
Trường Thứ tự mặc định là 10. Trường Khảo sát SOP mặc định theo màn hình hoặc nút mở chứng từ.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước: Danh mục khảo sát.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Danh mục khảo sát không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới danh mục khảo sát.
- Xem chi tiết danh mục khảo sát.
- Chỉnh sửa danh mục khảo sát.
- Xóa danh mục khảo sát.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Survey Category.
2. Nhập thông tin vào trường Tên.
3. Hệ thống lưu bản ghi mới.

Kết quả: Danh mục khảo sát mới được tạo thành công.

## Kịch bản minh họa

1. Người dùng chọn Tạo mới trong danh mục khảo sát.
2. Người dùng nhập các thông tin cần thiết vào các trường tương ứng.
3. Hệ thống lưu thông tin danh mục khảo sát.
4. Người dùng có thể xem chi tiết hoặc chỉnh sửa danh mục khảo sát sau khi tạo.
5. Hệ thống cho phép xóa danh mục khảo sát.

Số liệu minh họa:
- Tên danh mục: Khảo sát thị trường khu vực A.
- Nội dung: Thu thập dữ liệu khách hàng tiềm năng.
- Các trường khác: chưa xác định [?].

Chứng từ và bút toán:
- Hệ thống không sinh chứng từ.
- Hệ thống không phát sinh bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của mục này. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Thứ tự hiển thị của mục. | Tùy chỉnh Xboss |
| Performance Appraisal | Performance Appraisal | Đánh dấu mục thuộc loại Đánh giá năng lực. | Tùy chỉnh Xboss |
| Phản hồi khảo sát | Survey Feedback | Đánh dấu mục thuộc loại Phản hồi khảo sát. | Tùy chỉnh Xboss |
| Khảo sát SOP | SOP Survey | Đánh giá mục thuộc loại Khảo sát SOP. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Performance Appraisal | Người dùng nhập | - | - | Luôn sửa được |
| Phản hồi khảo sát | Người dùng nhập | - | - | Luôn sửa được |
| Khảo sát SOP | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10
- Khảo sát SOP: mặc định theo màn hình hoặc nút mở chứng từ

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

Chi tiết điều kiện chỉnh sửa và xóa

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
| User | có | - | - | - |
| Administrator | có | có | có | có |
| survey sop manager | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị khảo sát có quyền xem, tạo, chỉnh sửa và xóa dữ liệu khảo sát. Người dùng thuộc nhóm Người dùng khảo sát và nhóm Quản trị khảo sát SOP chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người nhưng chưa xác định [?] vì không có quy tắc lọc nào được thiết lập. Hệ thống kiểm tra quyền truy cập dựa trên sự gộp nhóm: người dùng có quyền nếu thuộc ít nhất một nhóm có quyền hoặc thuộc nhóm kế thừa. Đối với dữ liệu đa công ty, mẫu dữ liệu khảo sát không có trường công ty và không có quy tắc lọc theo công ty.

Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/survey_category.md](../../_tech/nhan_su_luong/survey_category.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
