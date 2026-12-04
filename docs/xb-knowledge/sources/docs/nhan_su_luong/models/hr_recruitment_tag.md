---
title: Thẻ tuyển dụng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.recruitment.tag
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Thẻ tuyển dụng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thẻ tuyển dụng là danh mục dùng để quản lý thông tin tuyển dụng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới thẻ tuyển dụng và cập nhật thông tin chi tiết.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu tên thẻ tuyển dụng không duy nhất.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới thẻ tuyển dụng?
Cách hỏi khác: Cách tạo thẻ tuyển dụng; Các bước tạo thẻ tuyển dụng
Người dùng thực hiện tạo mới thẻ tuyển dụng tại menu Recruitment Tag và nhập các thông tin bắt buộc. Sau đó nhấn Lưu để hệ thống tạo mới thẻ tuyển dụng với các thông tin bắt buộc.
Xem mục Hướng dẫn thao tác.

#### Tại sao không lưu được thẻ tuyển dụng?
Cách hỏi khác: Lỗi khi lưu thẻ tuyển dụng; Tại sao báo lỗi khi lưu
Hệ thống báo lỗi "Recruitment tag name must be unique" khi tên thẻ tuyển dụng không duy nhất. Người dùng cần kiểm tra và đảm bảo tên thẻ tuyển dụng không bị trùng lặp.
Xem mục Quy tắc chặn.

#### Ai có quyền xóa thẻ tuyển dụng?
Cách hỏi khác: Ai được quyền xóa thẻ; Quyền xóa thẻ tuyển dụng
Người dùng thuộc nhóm Nhân viên tuyển dụng có quyền Đọc, Ghi, Tạo và Xóa đối với Thẻ tuyển dụng. Người dùng thuộc nhóm Ứng viên tại chi nhánh chỉ có quyền Đọc.
Xem mục Phân quyền.

#### Thẻ tuyển dụng có tự động điền thông tin nào không?
Cách hỏi khác: Các trường tự động điền của thẻ tuyển dụng; Có trường nào tự động điền không
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Làm thế nào để chỉnh sửa thẻ tuyển dụng?
Cách hỏi khác: Cách sửa thẻ tuyển dụng; Chỉnh sửa thẻ tuyển dụng
Người dùng cập nhật thông tin chi tiết trên thẻ và nhấn Lưu.
Xem mục Quy trình.

#### Thẻ tuyển dụng: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có trường nào tự động điền không?; Các trường tự động điền là gì?
Không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### Thẻ tuyển dụng: Có công thức tính toán nào cho thẻ này không?
Cách hỏi khác: Cách tính toán trên thẻ tuyển dụng; Công thức tính thẻ tuyển dụng.
Không có công thức tính riêng. Xem mục Công thức tính.

#### Thẻ tuyển dụng: Có liên kết sang phân hệ nào không?
Cách hỏi khác: Ghi sổ sang kế toán hay kho không?; Liên kết phân hệ khác.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Thẻ tuyển dụng: Có báo cáo nào liên quan không?
Cách hỏi khác: Xem báo cáo thẻ tuyển dụng; Báo cáo liên quan.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Recruitment ‣ Configuration ‣ UTMs ‣ Recruitment Tag.

Không có danh mục cần khai báo trước.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Thẻ tuyển dụng không có trường trạng thái.

### Quy trình thực hiện
1. Tạo mới thẻ tuyển dụng.
2. Cập nhật thông tin chi tiết trên thẻ.
3. Lưu và quản lý danh sách thẻ tuyển dụng.

## Hướng dẫn thao tác

1. Truy cập menu Recruitment Tag.
2. Thực hiện tạo mới thẻ tuyển dụng.
3. Nhập các thông tin bắt buộc.
4. Lưu thông tin.

Kết quả: Hệ thống tạo mới thẻ tuyển dụng với các thông tin bắt buộc.

## Kịch bản minh họa

1. Người dùng tạo mới thẻ tuyển dụng và nhập các thông tin chi tiết.
2. Hệ thống lưu trữ thông tin và hiển thị trong danh sách thẻ tuyển dụng.
3. Hệ thống tự điền các trường thông tin dựa trên dữ liệu nhập vào [?].
4. Chứng từ được sinh ra là Thẻ tuyển dụng.
5. Bút toán Nợ/Có: chưa xác định [?].

### Kịch bản cập nhật thông tin thẻ tuyển dụng
1. Người dùng chọn thẻ tuyển dụng cần cập nhật từ danh sách.
2. Người dùng chỉnh sửa các thông tin chi tiết trên thẻ.
3. Hệ thống cập nhật trạng thái dữ liệu mới sau khi lưu.
4. Chứng từ được sinh ra là Thẻ tuyển dụng.
5. Bút toán Nợ/Có: chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên yêu cầu tuyển dụng | Name | Tên yêu cầu tuyển dụng dùng để định danh yêu cầu. | Tùy chỉnh Xboss |
| Màu | Color | Màu dùng để phân loại yêu cầu tuyển dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên yêu cầu tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Màu | Người dùng nhập | - | - | Luôn sửa được |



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Recruitment tag name must be unique" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Chưa xác định [?] các trường có thể sửa hoặc xóa tại trạng thái nào.
Chưa xác định [?] các trường có thể thêm hoặc xóa tại trạng thái nào.
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| Officer: Manage all applicants | có | có | có | có |
| site candidate | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên tuyển dụng có quyền Đọc, Ghi, Tạo và Xóa đối với Thẻ tuyển dụng. Người dùng thuộc nhóm Ứng viên tại chi nhánh chỉ có quyền Đọc đối với Thẻ tuyển dụng.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết.

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm kế thừa. Người dùng thuộc nhóm **Nhân viên tuyển dụng** có quyền của cả nhóm **Người dùng nhân sự** và **Người phỏng vấn tuyển dụng**.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_recruitment_tag.md](../../_tech/nhan_su_luong/hr_recruitment_tag.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
