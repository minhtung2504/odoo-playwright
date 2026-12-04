---
title: Năng lực
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.skill
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Năng lực

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Năng lực dùng để nhập thông tin năng lực của đơn vị hoặc cá nhân.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự và nhóm Cán bộ kỹ năng có quyền Xem, Đọc, Tạo, Xóa.
- [Quy trình](#quy-trình): Nhập thông tin năng lực, xem xét và phê duyệt thông tin, quản lý danh sách năng lực.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu (ràng buộc cơ sở dữ liệu) báo lỗi mã kỹ năng không duy nhất.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Năng lực: Làm thế nào để tạo mới một bản ghi năng lực?
Cách hỏi khác: Cách tạo mới kỹ năng; Các bước tạo mới năng lực
Người dùng truy cập menu Skill Types hoặc Skills, chọn nút tạo mới và nhập thông tin vào các trường Tên, Loại kỹ năng. Nhấn nút lưu để hoàn tất tạo mới bản ghi.
Xem mục Tạo mới.

#### Năng lực: Hệ thống có quy định trạng thái cho chứng từ Năng lực không?
Cách hỏi khác: Chứng từ Năng lực có trạng thái không?; Trạng thái của chứng từ Năng lực
Chứng từ Năng lực không có trường trạng thái.
Xem mục Quy trình.

#### Năng lực: Ai có quyền tạo và xóa bản ghi năng lực?
Cách hỏi khác: Ai được phép xóa năng lực?; Ai có quyền tạo năng lực?
Người dùng thuộc nhóm Nhân sự và nhóm Cán bộ kỹ năng có quyền Xem, Đọc, Tạo và Xóa bản ghi. Người dùng cơ bản chỉ có quyền Xem.
Xem mục Phân quyền.

#### Năng lực: Các trường nào được hệ thống tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?; Giá trị mặc định khi tạo mới
Trình tự mặc định là 10 và Hiệu Lực mặc định là True.
Xem mục Giá trị tự động điền.

#### Năng lực: Làm thế nào để quản lý danh sách năng lực hiện có?
Cách hỏi khác: Cách xem danh sách năng lực; Xem danh sách năng lực
Người dùng thực hiện qua các bước trong quy trình quản lý danh sách năng lực hiện có trong hệ thống.
Xem mục Quy trình.

#### Năng lực: Ai có quyền tạo và xóa bản ghi năng lực?
Cách hỏi khác: Ai được phép xóa năng lực; quyền tạo năng lực thuộc về ai
Người dùng thuộc nhóm Nhân sự và nhóm Cán bộ kỹ năng có quyền Xem, Đọc, Tạo và Xóa bản ghi.
Người dùng cơ bản chỉ có quyền Xem.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Skills Framework ‣ Skills ‣ Skills.

Người dùng cần khai báo danh mục Loại kỹ năng trước khi sử dụng.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ Năng lực không có trường trạng thái.

Các bước chính của chức năng:
- Nhập thông tin năng lực của đơn vị hoặc cá nhân.
- Xem xét và phê duyệt các thông tin năng lực đã nhập.
- Quản lý danh sách năng lực hiện có trong hệ thống.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Skill Types hoặc Skills.
2. Chọn nút tạo mới.
3. Nhập thông tin vào các trường: Tên, Loại kỹ năng.
4. Nhấn nút lưu để hoàn tất.
Kết quả: Hệ thống tạo mới bản ghi năng lực.

### Xác nhận
Chưa xác định [?].

### Hủy
Chưa xác định [?].

### Đảo hoặc điều chỉnh
Chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập và phê duyệt năng lực đơn vị
1. Người dùng nhập thông tin năng lực của đơn vị vào hệ thống.
2. Người quản lý xem xét và phê duyệt thông tin năng lực đã nhập.
3. Hệ thống lưu trữ thông tin năng lực trong danh sách năng lực hiện có.

Hệ thống tự điền các trường thông tin năng lực dựa trên dữ liệu nhập vào. Chứng từ năng lực không có trường trạng thái.

Số liệu minh họa:
- Đơn vị: Công ty A
- Loại năng lực: Quản trị hệ thống
- Mức độ: Cao

Bút toán Nợ/Có:
Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên kỹ năng dùng để định danh kỹ năng. | Chuẩn bị ghi đè |
| Loại kỹ năng | Skill Type Id | Loại kỹ năng giúp phân loại kỹ năng. | Chuẩn Odoo |
| Mã | Code | Mã định danh cho kỹ năng. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả ngắn gọn về kỹ năng. | Tùy chỉnh Xboss |
| Cấp độ Kỹ năng | Skill Levels | Các cấp độ liên quan đến kỹ năng này. | Tùy chỉnh Xboss |
| Hiệu Lực | Active | Trạng thái kích hoạt của kỹ năng. | Tùy chỉnh Xboss |
| Cấp bậc | Grades | Cấp bậc của kỹ năng. | Tùy chỉnh Xboss |
| Nhóm | Skill Type Group | Nhóm kỹ năng. | Tùy chỉnh Xboss |
| Chức danh | Jobs | Chức danh liên quan đến kỹ năng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại kỹ năng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Cấp độ Kỹ năng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Hiệu Lực | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Cấp bậc | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm | Tự lấy | lấy từ Loại kỹ năng | - | Luôn sửa được |
| Chức danh | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Hiệu Lực: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Cấp độ Kỹ năng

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The Code must be unique for each skill!" | [?] |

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
| Officer: Manage all employees | có | có | có | có |
| user | có | - | có | - |
| Officer Settings Skill Framework | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự và nhóm Cán bộ kỹ năng có quyền Xem, Đọc, Tạo và Xóa bản ghi. Người dùng cơ bản chỉ có quyền Xem.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa xác định [?].

Vai trò Nhân sự có quyền Xem, Đọc, Tạo, Xóa.
Vai trò Cán bộ kỹ năng có quyền Xem, Đọc, Tạo, Xóa.
Vai trò Người dùng cơ bản có quyền Xem.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-018 | Trường Nhóm loại kỹ năng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_skill.md](../../_tech/nhan_su_luong/hr_skill.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
