---
title: Mã Quy tắc Tăng ca
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.overtime.rule.code
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Mã Quy tắc Tăng ca

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mã Quy tắc Tăng ca là danh mục để thiết lập các thông tin quy tắc tăng ca.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới và thiết lập các thông tin quy tắc tăng ca.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu mã không duy nhất.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mã Quy tắc Tăng ca: Hệ thống báo lỗi gì khi lưu mã trùng nhau?
Cách hỏi khác: Tại sao không lưu được mã trùng?; Lỗi khi lưu mã trùng
Hệ thống báo lỗi "The code must be unique" khi lưu mã không duy nhất.
Xem mục Quy tắc chặn.

#### Mã Quy tắc Tăng ca: Tỷ lệ chi trả mặc định là bao nhiêu khi tạo mới?
Cách hỏi khác: Tỷ lệ chi trả mặc định?; Giá trị mặc định của tỷ lệ chi trả
Tỷ lệ chi trả mặc định là 100.0 khi tạo mới.
Xem mục Giá trị tự động điền.

#### Mã Quy tắc Tăng ca: Làm thế nào để tạo mới mã quy tắc?
Cách hỏi khác: Các bước tạo mã quy tắc; Cách tạo mới mã quy tắc
Người dùng truy cập menu Overtime Codes, chọn nút tạo mới, nhập Mã và Tỷ lệ chi trả rồi nhấn nút lưu.
Xem mục Tạo mới Mã Quy tắc Tăng ca.

#### Mã Quy tắc Tăng ca: Những trường nào là bắt buộc khi tạo mới?
Cách hỏi khác: Trường bắt buộc khi tạo mã?; Cần nhập gì khi tạo mã
Người dùng phải nhập Mã và Tỷ lệ chi trả.
Xem mục Cấu hình trước khi dùng.

#### Mã Quy tắc Tăng ca: Làm thế nào để xem mã quy tắc?
Cách hỏi khác: Ai có quyền xem mã quy tắc?; Cách xem mã quy tắc
Người dùng thuộc nhóm Người dùng cơ bản có quyền xem.
Xem mục Phân quyền.

#### Mã Quy tắc Tăng ca: Ai có quyền xóa mã quy tắc tăng ca?
Cách hỏi khác: Ai được xóa; Quyền xóa mã quy tắc
Người dùng thuộc nhóm Quản trị tăng ca có quyền xem, tạo, sửa và xóa bản ghi.
Xem mục Phân quyền.

#### Mã Quy tắc Tăng ca: Người dùng cơ bản có thể tạo mới mã quy tắc không?
Cách hỏi khác: Người dùng cơ bản có quyền tạo không; Quyền tạo của người dùng cơ bản
Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem.
Xem mục Phân quyền.

#### Mã Quy tắc Tăng ca: Hệ thống báo lỗi gì khi lưu mã trùng?
Cách hỏi khác: Lỗi khi lưu mã trùng; Thông báo lỗi mã trùng
Hệ thống báo "The code must be unique" khi lưu nếu mã không duy nhất.
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Overtime ‣ Configuration ‣ Overtime Codes.

Các danh mục cần khai báo trước:
- Kiểu nhật ký công việc.

Các trường bắt buộc nhập:
- Mã.
- Tỷ lệ chi trả.

Cách cấp số chứng từ: không có.

## Quy trình

Mã Quy tắc Tăng ca không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới và thiết lập các thông tin quy tắc tăng ca.
2. Lưu và cập nhật quy tắc vào hệ thống.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Mã Quy tắc Tăng ca
1. Truy cập menu Overtime Codes.
2. Chọn nút tạo mới.
3. Nhập thông tin vào các trường bắt buộc:
   - Mã
   - Tỷ lệ chi trả
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới Mã Quy tắc Tăng ca với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Mã Quy tắc Tăng ca

1. Người dùng tạo mới Mã Quy tắc Tăng ca.
2. Người dùng nhập các thông tin quy tắc tăng ca.
3. Người dùng nhấn Lưu để cập nhật quy tắc vào hệ thống.

Hệ thống tự điền: Chưa xác định [?].
Chứng từ được sinh: Chưa xác định [?].
Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã | Code | Mã dùng để tính toán lương làm thêm giờ. | Tùy chỉnh Xboss |
| Tỷ lệ chi trả | Pay Rate | Tỷ lệ chi trả tính trên lương cơ bản. | Tùy chỉnh Xboss |
| Nghỉ lễ | Holiday | Đánh dấu quy tắc cho việc làm thêm giờ vào ngày nghỉ lễ. | Tùy chỉnh Xboss |
| Kiểu nhật ký công việc | Work Entry Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tỷ lệ chi trả | Người dùng nhập | mặc định 100.0 | Luôn bắt buộc | Luôn sửa được |
| Nghỉ lễ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Kiểu nhật ký công việc | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Tỷ lệ chi trả: mặc định 100.0
- Nghỉ lễ: mặc định False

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The code must be unique" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ Mã Quy tắc Tăng ca.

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
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị tăng ca có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập nên chưa xác định [?]. Hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm người dùng. Người dùng thuộc nhóm Quản trị tăng ca có quyền đầy đủ vì nhóm này kế thừa từ nhóm Nhân viên tăng ca.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_overtime_rule_code.md](../../_tech/nhan_su_luong/hr_overtime_rule_code.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
