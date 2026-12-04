---
title: Hình thức khen thưởng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.honour.action
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hình thức khen thưởng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Hình thức khen thưởng dùng để ghi nhận các hành động khen thưởng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới Hình thức khen thưởng?
Cách hỏi khác: Các bước tạo mới; Cách tạo chứng từ mới?
Người dùng truy cập menu Honour Action, chọn chức năng tạo mới và nhập các thông tin bắt buộc gồm Tên, Thêm lương và Tùy chọn. Nhấn nút lưu để hệ thống tạo bản ghi mới với các thông tin đã nhập.
Xem mục Tạo mới.

#### Hình thức khen thưởng: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới?
Hệ thống mặc định trường Kích hoạt là True, trường Thêm lương là none và trường Tùy chọn là fix_amount.
Xem mục Giá trị tự động điền.

#### Hình thức khen thưởng: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Hệ thống tự điền thông tin gì khi tạo mới; các trường mặc định là gì?
Hệ thống tự điền Kích hoạt mặc định là True, Thêm lương mặc định là none và Tùy chọn mặc định là fix_amount.
Xem mục Giá trị tự động điền.

#### Các bước để tạo mới một Hình thức khen thưởng là gì?
Cách hỏi khác: Làm thế nào để tạo mới?
Người dùng truy cập menu Honour Action, chọn chức năng tạo mới Hình thức khen thưởng, nhập các thông tin bắt buộc gồm Tên, Thêm lương, Tùy chọn và nhấn nút lưu.
Xem mục Tạo mới.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Configuration ‣ Awards ‣ Honour Action.

Danh mục cần khai báo trước:
- Hành động

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Honour Action.
2. Chọn chức năng tạo mới Hình thức khen thưởng.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Thêm lương
   - Tùy chọn
4. Nhấn nút lưu để tạo mới chứng từ.

Kết quả: Hệ thống tạo mới một bản ghi Hình thức khen thưởng với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản khen thưởng
Do dữ kiện chưa xác định các bước chính của chức năng và quy trình thực hiện, kịch bản này chưa thể mô tả chi tiết các bước nghiệp vụ, trạng thái và bút toán phát sinh. [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết nội dung bản ghi. | Tùy chỉnh Xboss |
| Kích hoạt | Active | Trạng thái kích hoạt của bản ghi. | Tùy chỉnh Xboss |
| Thêm lương | Salary Adjustment | Loại hình thức thêm lương. | Tùy chỉnh Xboss |
| Tùy chọn | Option | Lựa chọn chi tiết cho việc thêm lương. | Tùy chỉnh Xboss |
| Ngày | Days | Số ngày tính toán cho việc thêm lương. | Tùy chỉnh Xboss |
| Số tiền | Amount | Số tiền điều chỉnh lương. | Tùy chỉnh Xboss |
| Dựa trên | Based On | Tùy chọn dựa trên cơ sở tính toán. | Tùy chỉnh Xboss |
| Hành động | Action | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Kích hoạt | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Thêm lương | Người dùng nhập | mặc định none | Luôn bắt buộc | Luôn sửa được |
| Tùy chọn | Người dùng nhập | mặc định fix_amount | Luôn bắt buộc | Luôn sửa được |
| Ngày | Người dùng nhập | - | Khi Tùy chọn là salary_day | Luôn sửa được |
| Số tiền | Người dùng nhập | - | Khi Tùy chọn là fix_amount | Luôn sửa được |
| Dựa trên | Người dùng nhập | - | Khi Tùy chọn là salary_day | Luôn sửa được |
| Hành động | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lương cơ bản | Lương cố định của nhân viên |
| Lương tổng | Tổng thu nhập của nhân viên |

## Giá trị tự động điền

Lúc tạo mới:
- Kích hoạt: mặc định True
- Thêm lương: mặc định none
- Tùy chọn: mặc định fix_amount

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng khen thưởng có quyền xem và tạo bản ghi mới. Người dùng thuộc nhóm Quản trị viên khen thưởng có quyền đầy đủ bao gồm chỉnh sửa, xóa và tạo mới.

Quy tắc lọc bản ghi áp dụng cho mọi người nhưng chưa xác định [?] vì không có quy tắc lọc nào được thiết lập. Hệ thống không có trường công ty và không có quy tắc lọc theo công ty cho mẫu dữ liệu này. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_honour_action.md](../../_tech/nhan_su_luong/hr_honour_action.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
