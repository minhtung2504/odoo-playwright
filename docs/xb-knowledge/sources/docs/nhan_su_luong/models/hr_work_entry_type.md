---
title: Loại công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.work.entry.type
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Loại công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Loại công: Làm thế nào để tạo mới loại công?
Cách hỏi khác: Cách tạo loại công mới; Các bước tạo loại công
Nhấn nút để lưu sau khi nhập Tên và Mã lương. Hệ thống tạo mới loại công với các thông tin đã nhập. Xem mục Tạo mới.

#### Loại công: Tại sao hệ thống báo lỗi khi lưu loại công?
Cách hỏi khác: Lỗi The same code cannot be associated to multiple work entry types.; Tại sao không lưu được loại công
Hệ thống báo lỗi vì mã loại công không được trùng lặp với các loại công khác. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Loại công: Các trường nào được tự động điền khi tạo mới loại công?
Cách hỏi khác: Các giá trị mặc định khi tạo mới; Trường nào tự động điền
Hệ thống tự động điền Màu sắc mặc định là 0, Trình tự mặc định là 25, Đang hoạt động mặc định là True, Ngày nghỉ mặc định là False, Tỷ lệ lương mặc định là 1.0, Tăng ca mặc định là False và Ca đêm mặc định là False. Xem mục Giá trị tự động điền.

#### Loại công: Ai có quyền xem loại bản ghi công việc?
Cách hỏi khác: Ai được xem loại công?; Quyền xem loại công
Người dùng thuộc nhóm Nhân viên, nhóm Người dùng hệ thống và nhóm Quản trị nhân sự đều có quyền xem. Xem mục Phân quyền.

#### Loại công: Những trường nào được tự động điền khi tạo mới loại công?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?; Tự động điền những gì khi tạo mới?
Hệ thống tự động điền các giá trị sau: Màu sắc mặc định là 0, Trình tự mặc định là 25, Đang hoạt động mặc định là True, Ngày nghỉ mặc định là False, Tỷ lệ lương mặc định là 1.0, Tăng ca mặc định là False, Ca đêm mặc định là False.
Xem mục Giá trị tự động điền.

#### Loại công: Ai có quyền xem và quản lý loại bản ghi công việc?
Cách hỏi khác: Ai được quyền xem loại công?; Phân quyền cho loại bản ghi công việc như thế nào?
Vai trò Quản trị nhân sự có quyền xem, tạo, sửa và xóa loại bản ghi công việc. Vai trò Nhân viên và Người dùng hệ thống có quyền xem loại bản ghi công việc.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Configuration ‣ Time Management ‣ Time Types.

Danh mục cần khai báo trước: không có.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Loại công không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn loại công.
2. Nhập Tên.
3. Nhập Mã lương.
4. Nhấn nút để lưu.

Kết quả: Hệ thống tạo mới loại công với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Do dữ kiện chưa xác định [?], không có kịch bản minh họa cho Loại công.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên loại lương | Chuẩn Odoo |
| Mã lương | Payroll Code | Mã lương dùng để tham chiếu trong hệ thống | Chuẩn Odoo |
| Mã bên ngoài | External Code | Mã dùng để xuất dữ liệu cho bên thứ ba | Chuẩn Odoo |
| Màu sắc | Color | Màu sắc hiển thị trên giao diện | Chuẩn Odoo |
| Trình tự | Sequence | Thứ tự hiển thị của loại lương | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của loại lương | Chuẩn Odoo |
| Ngày nghỉ | Time Off | Liên kết với các loại ngày nghỉ | Chuẩn Odoo |
| Tỷ lệ lương | Payroll Rate | Tỷ lệ lương dùng để tính toán | Tùy chỉnh Xboss |
| Loại Ngày nghỉ | Time Off Type | Các loại ngày nghỉ liên quan | Chuẩn Odoo |
| Tăng ca | Overtime | Liên kết với các loại tăng ca | Tùy chỉnh Xboss |
| Quy tắc Tăng ca | Overtime Rules | Tên chưa xác định [?] | Tùy chỉnh Xboss |
| Ca đêm | Night Shift | Allow the work entry type to be linked with night shift. | Tùy chỉnh Xboss |
| Không trả lương | Is Unpaid | Loại lương không dùng để tính lương | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã lương | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã bên ngoài | Người dùng nhập | - | - | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 25 | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Ngày nghỉ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Tỷ lệ lương | Người dùng nhập | mặc định 1.0 | - | Luôn sửa được |
| Loại Ngày nghỉ | Người dùng nhập | - | - | Luôn sửa được |
| Tăng ca | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Quy tắc Tăng ca | Người dùng nhập | - | - | Luôn sửa được |
| Ca đêm | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Không trả lương | Tự tính | tự tính từ Loại Ngày nghỉ (có lưu) | - | Khóa khi Ngày nghỉ |



## Giá trị tự động điền

Lúc tạo mới:
- Màu sắc: mặc định 0
- Trình tự: mặc định 25
- Đang hoạt động: mặc định True
- Ngày nghỉ: mặc định False
- Tỷ lệ lương: mặc định 1.0
- Tăng ca: mặc định False
- Ca đêm: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Không trả lương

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The same code cannot be associated to multiple work entry types." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Không trả lương | Khóa khi Ngày nghỉ | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Trường Không trả lương không thể chỉnh sửa khi trạng thái là Khóa khi Ngày nghỉ.
- Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| Officer: Manage all employees | có | - | - | - |
| Administrator | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị nhân sự có quyền xem, tạo, sửa và xóa loại bản ghi công việc. Người dùng thuộc nhóm Nhân viên có quyền xem loại bản ghi công việc.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: người dùng có quyền nếu thuộc ít nhất một nhóm có quyền truy cập. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Các nút và menu hiển thị dựa trên nhóm quyền của người dùng. Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền cho các tác vụ hệ thống.

Vai trò Quản trị nhân sự có quyền quản lý loại bản ghi công việc.
Vai trò Nhân viên có quyền xem loại bản ghi công việc.
Vai trò Người dùng hệ thống có quyền xem loại bản ghi công việc.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Loại Ngày nghỉ | Danh sách dòng con của chứng từ | Kiểu nghỉ |
| Quy tắc Tăng ca | Danh sách dòng con của chứng từ | Quy tắc Tăng ca |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_work_entry_type.md](../../_tech/nhan_su_luong/hr_work_entry_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
