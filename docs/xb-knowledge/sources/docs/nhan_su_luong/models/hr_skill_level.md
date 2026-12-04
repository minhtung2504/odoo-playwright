---
title: Cấp độ kỹ năng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.skill.level
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Cấp độ kỹ năng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Khi lưu hệ thống báo lỗi tên cấp độ kỹ năng phải duy nhất cho mỗi loại kỹ năng và tiến độ phải là số từ 0 đến 100.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cấp độ kỹ năng: Khi cập nhật trường Cấp độ kỹ năng thì điều gì xảy ra?
Cách hỏi khác: Cập nhật cấp độ kỹ năng ảnh hưởng gì; Hệ thống tự động làm gì khi đổi cấp độ?
Hệ thống tự động cập nhật trường Cấp độ mặc định trên các bản ghi thuộc Loại kỹ năng của chứng từ này thành trống. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng: Có thể xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở đâu; Cho phép xóa khi nào?
Chưa xác định [?].
Xem mục Các trường.

#### Cấp độ kỹ năng: Có thể sửa chứng từ ở trạng thái nào?
Cách hỏi khác: Cho phép sửa khi nào?
Chưa xác định [?].
Xem mục Các trường.

#### Cấp độ kỹ năng: Có thể thêm chứng từ ở trạng thái nào?
Cách hỏi khác: Thêm chứng từ khi nào?
Chứng từ được thêm ở mọi trạng thái. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng: Trường Cấp độ kỹ năng có thể sửa được không?
Cách hỏi khác: Có thể thay đổi Cấp độ kỹ năng không?; Sửa Cấp độ kỹ năng như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Cấp độ kỹ năng: Ai có quyền tạo và xóa bản ghi?
Cách hỏi khác: Ai được phép tạo bản ghi?; Ai có quyền xóa?
Người dùng thuộc nhóm Nhân sự và Cán bộ kỹ năng có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Người dùng cơ bản chỉ có quyền Đọc. Xem mục Phân quyền.

#### Cấp độ kỹ năng: Hệ thống có cho phép xóa chứng từ không?
Cách hỏi khác: Có xóa được chứng từ không?; Xóa chứng từ ở trạng thái nào?
Chứng từ được xóa ở trạng thái chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng: Khi cập nhật Cấp độ kỹ năng thì hệ thống thay đổi gì?
Cách hỏi khác: Cập nhật Cấp độ kỹ năng có tác động gì?; Hệ thống tự động cập nhật gì khi đổi Cấp độ kỹ năng?
Khi cập nhật trường Cấp độ kỹ năng, hệ thống tự động cập nhật trường Cấp độ mặc định trên các bản ghi thuộc Loại kỹ năng của chứng từ này thành trống. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở chứng từ tại đường dẫn: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhập thông tin vào trường Tên.
3. Hệ thống chưa xác định [?] các bước tiếp theo và kết quả sau khi thực hiện.

## Kịch bản minh họa

Chưa xác định [?] các bước thực hiện của chức năng này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên kỹ năng. | Chuẩn Odoo |
| Tiến độ | Progress | Theo dõi tiến độ học tập từ 0% đến 100%. | Chuẩn Odoo |
| Trình độ mặc định | Default Level | Chọn làm cấp độ mặc định khi chọn kỹ năng này. | Chuẩn Odoo |
| Mã | Code | - | Tùy chỉnh Xboss |
| Cấp độ kỹ năng | Level | Xác định cấp độ của kỹ năng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiến độ | Người dùng nhập | - | - | Luôn sửa được |
| Trình độ mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Cấp độ kỹ năng | Người dùng nhập | mặc định 1 | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Cấp độ kỹ năng: mặc định 1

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The level name must be unique for each skill type." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Progress should be a number between 0 and 100." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Cấp độ kỹ năng | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa chứng từ
Chứng từ được thêm ở mọi trạng thái. Chứng từ được xóa ở trạng thái chưa xác định [?].

Cập nhật cấp độ kỹ năng
Khi cập nhật trường Cấp độ kỹ năng, hệ thống tự động cập nhật trường Cấp độ mặc định trên các bản ghi thuộc Loại kỹ năng của chứng từ này thành trống.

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
| user | có | - | - | - |
| Officer Settings Skill Framework | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự và Cán bộ kỹ năng có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Người dùng cơ bản chỉ có quyền Đọc.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự gộp các quyền từ các nhóm mà người dùng tham gia. Trong trường hợp có nhiều nhóm, người dùng chỉ cần thuộc một nhóm có quyền là được chấp nhận. Các quy tắc toàn cục yêu cầu phải thỏa mãn đồng thời tất cả điều kiện.

Mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?]. Vai trò cụ thể của từng nhóm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_skill_level.md](../../_tech/nhan_su_luong/hr_skill_level.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
