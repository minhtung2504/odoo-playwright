---
title: Kiểu cấu trúc lương
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.payroll.structure.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Kiểu cấu trúc lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kiểu cấu trúc lương là danh mục để quản lý các thành phần trong cấu trúc lương.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới, lưu và xác nhận thông tin cấu trúc lương.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kiểu cấu trúc lương: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới?; Thông tin mặc định khi tạo mới
Hệ thống tự động tính Khung Giờ làm việc Mặc định và Quốc gia lúc tạo mới. Xem mục Giá trị tự động điền.

#### Kiểu cấu trúc lương: Ai có quyền thực hiện các thao tác trên loại cấu trúc lương?
Cách hỏi khác: Ai được quyền quản lý cấu trúc lương?; Phân quyền cấu trúc lương
Người dùng thuộc nhóm Quản lý hợp đồng được quyền xem, tạo, sửa và xóa loại cấu trúc lương. Xem mục Phân quyền.

#### Kiểu cấu trúc lương: Hệ thống lọc dữ liệu dựa trên tiêu chí nào?
Cách hỏi khác: Quy tắc lọc dữ liệu cấu trúc lương?; Cách hệ thống lọc bản ghi
Hệ thống lọc dựa trên quốc gia của loại cấu trúc lương trùng với danh sách quốc gia của các công ty người dùng đang chọn. Xem mục Phân quyền.

#### Kiểu cấu trúc lương: Có các loại cấu trúc lương nào cần khai báo trước?
Cách hỏi khác: Cần khai báo những gì trước khi dùng?; Danh mục cấu trúc lương cần khai báo
Người dùng cần khai báo Khung Giờ làm việc Mặc định, Cấu trúc lương thông thường và Cấu trúc Lương tháng 13. Xem mục Cấu hình trước khi dùng.

#### Kiểu cấu trúc lương: Có quy tắc chặn nào khi tạo hoặc sửa cấu trúc lương không?
Cách hỏi khác: Tại sao không lưu được cấu trúc lương?; Điều kiện ràng buộc cấu trúc lương
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Kiểu cấu trúc lương: Trường Khung Giờ làm việc Mặc định được lấy từ đâu?
Cách hỏi khác: Khung Giờ làm việc Mặc định tự động điền như thế nào?; Trường Khung Giờ làm việc Mặc định lấy từ đâu?
Trường này được mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Kiểu cấu trúc lương: Trường Quốc gia được tự động điền như thế nào?
Cách hỏi khác: Quốc gia tự động lấy từ đâu?; Trường Quốc gia có tự điền không?
Trường Quốc gia được mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Payroll ‣ Configuration ‣ Payroll Entry ‣ Salary Structure Type.

Các danh mục cần khai báo trước:
*   Khung Giờ làm việc Mặc định
*   Cấu trúc lương thông thường
*   Cấu trúc Lương tháng 13

Cách cấp số chứng từ: không có.

## Quy trình

Kiểu cấu trúc lương không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới kiểu cấu trúc lương.
2. Lưu và xác nhận thông tin cấu trúc lương.
3. Quản lý và chỉnh sửa các thành phần trong cấu trúc lương.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu để chọn chức năng tạo mới.
2. Nhập thông tin vào trường Tên.
3. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới bản ghi với thông tin Tên đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới và quản lý cấu trúc lương

1. Người dùng tạo mới một Kiểu cấu trúc lương.
2. Người dùng nhập các thông tin cấu trúc lương và nhấn Lưu.
3. Hệ thống lưu thông tin cấu trúc lương.
4. Người dùng quản lý và chỉnh sửa các thành phần trong cấu trúc lương.

Số liệu minh họa:
- Tên cấu trúc lương: Cấu trúc lương cơ bản.
- Các thành phần: Lương cơ bản, Phụ cấp, Trừ bảo hiểm.

Trạng thái:
- Kiểu cấu trúc lương không có trường trạng thái.

Trường hệ thống tự điền:
- Chưa xác định [?].

Chứng từ được sinh:
- Chưa xác định [?].

Bút toán Nợ/Có:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Chuẩn bị ghi đè |
| Khung Giờ làm việc Mặc định | Default Working Hours | Khung Giờ làm việc Mặc định | Chuẩn bị ghi đè |
| Quyền lợi tiền lương | Salary Benefits Ids | - | Tùy chỉnh Xboss |
| Cấu trúc lương thông thường | Regular Salary Structure | Cấu trúc lương thông thường | Tùy chỉnh Xboss |
| Cấu trúc Lương tháng 13 | 13th-Month Salary Structure | Cấu trúc Lương tháng 13 | Tùy chỉnh Xboss |
| Cấu trúc lương | Salary Structures | Cấu trúc lương | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Khung Giờ làm việc Mặc định | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Quyền lợi tiền lương | Người dùng nhập | - | - | Luôn sửa được |
| Cấu trúc lương thông thường | Người dùng nhập | - | - | Luôn sửa được |
| Cấu trúc Lương tháng 13 | Người dùng nhập | - | - | Luôn sửa được |
| Cấu trúc lương | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Khung Giờ làm việc Mặc định: mặc định tính lúc tạo mới [Code]
- Quốc gia: mặc định tính lúc tạo mới [Code]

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
| hr contract manager | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý hợp đồng được quyền xem, tạo, sửa và xóa loại cấu trúc lương.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo dữ liệu đa công ty. Hệ thống lọc dựa trên quốc gia của loại cấu trúc lương trùng với danh sách quốc gia của các công ty người dùng đang chọn.

Mẫu dữ liệu này có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm.

Hệ thống không có chức năng chạy quyền hệ thống [?]. Vai trò Quản lý hợp đồng có quyền thực hiện các thao tác trên loại cấu trúc lương [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Quyền lợi tiền lương | Danh sách dòng con của chứng từ | Gói lương Quyền lợi |
| Cấu trúc lương | Danh sách dòng con của chứng từ | Cấu trúc lương |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-065 | Trường Lợi ích lương không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_structure_type.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_structure_type.md](../../_tech/nhan_su_luong/hr_payroll_structure_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
