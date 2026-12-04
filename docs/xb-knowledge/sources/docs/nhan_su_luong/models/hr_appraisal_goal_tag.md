---
title: Thẻ mục tiêu đánh giá
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.appraisal.goal.tag
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Thẻ mục tiêu đánh giá

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thẻ mục tiêu đánh giá không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu (ràng buộc cơ sở dữ liệu) báo A tag with the same name already exists.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thẻ mục tiêu đánh giá: Làm thế nào để tạo mới thẻ?
Cách hỏi khác: Cách tạo thẻ mới; tạo thẻ mới như thế nào
Người dùng truy cập menu Tags, nhập thông tin vào trường Tên và nhấn lưu. Hệ thống hiển thị thông tin sau khi lưu thành công.
Xem mục Tạo mới.

#### Thẻ mục tiêu đánh giá: Hệ thống có tự động điền màu sắc cho thẻ mới không?
Cách hỏi khác: Màu sắc mặc định của thẻ; tự động điền màu sắc
Hệ thống tự động điền màu sắc mặc định khi tạo mới. Giá trị lấy từ cấu hình mặc định của hệ thống.
Xem mục Giá trị tự động điền.

#### Thẻ mục tiêu đánh giá: Người dùng thông thường có quyền gì đối với thẻ?
Cách hỏi khác: Quyền của người dùng thông thường; người dùng thông thường được làm gì
Người dùng thông thường chỉ có quyền xem dữ liệu.
Xem mục Phân quyền.

#### Thẻ mục tiêu đánh giá: Làm thế nào để xem danh sách thẻ?
Cách hỏi khác: Xem danh sách thẻ; xem thẻ
Người dùng truy cập menu Tags để xem danh sách.
Xem mục Tạo mới.

#### Thẻ mục tiêu đánh giá: Hệ thống có quy định cách cấp số cho thẻ không?
Cách hỏi khác: Cách đánh số thẻ; quy tắc cấp số
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn Appraisals ‣ Configuration ‣ Tags để thiết lập các thông tin cần thiết.

Hệ thống yêu cầu khai báo trường Tên.

Không có danh mục cần chọn trước.

Không có quy định về cách cấp số chứng từ.

## Quy trình

Thẻ mục tiêu đánh giá không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Tags.
2. Nhập thông tin vào trường Tên.
3. Hệ thống hiển thị thông tin sau khi lưu.

Kết quả: Hệ thống tạo mới bản ghi thành công.

## Kịch bản minh họa

1. Người dùng tạo thẻ mục tiêu đánh giá mới.
2. Hệ thống tự điền các trường dựa trên cấu hình [?].
3. Hệ thống không phát sinh chứng từ và không có bút toán Nợ/Có trong dữ kiện.
4. Thẻ mục tiêu đánh giá không có trường trạng thái.

### Kịch bản 2: Cập nhật thẻ mục tiêu đánh giá
1. Người dùng cập nhật thông tin cho thẻ mục tiêu đánh giá hiện có.
2. Hệ thống không phát sinh chứng từ và không có bút toán Nợ/Có trong dữ kiện.
3. Thẻ mục tiêu đánh giá không có trường trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của đối tượng. | Tùy chỉnh Xboss |
| Màu sắc | Color | Chọn màu sắc cho đối tượng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định _get_default_color | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Màu sắc: mặc định _get_default_color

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
| Lưu (ràng buộc cơ sở dữ liệu) | "A tag with the same name already exists." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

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
| hr appraisal manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị đánh giá được quyền xem, tạo, sửa và xóa dữ liệu. Người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

> **Lưu ý:** Quyền truy cập được gộp từ quyền nhóm và quyền mẫu dữ liệu. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-096 | Trường Màu sắc không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_appraisal_goal_tag.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_appraisal_goal_tag.md](../../_tech/nhan_su_luong/hr_appraisal_goal_tag.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
