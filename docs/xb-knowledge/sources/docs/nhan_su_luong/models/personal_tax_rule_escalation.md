---
title: Quy tắc thuế TNCN lũy tiến
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: personal.tax.rule.escalation
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Quy tắc thuế TNCN lũy tiến

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quy tắc Thuế TNCN là danh mục để thiết lập các quy tắc thuế lũy tiến.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thiết lập quy tắc thuế lũy tiến và hệ thống tự động tính toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Quy tắc thuế TNCN lũy tiến: Hệ thống mặc định giá trị nào cho Cơ sở tính thuế và Thuế suất khi tạo mới?
Cách hỏi khác: -
Giá trị mặc định là 0.0 cho cả hai trường.
Xem mục Giá trị tự động điền.

#### Làm thế nào để thiết lập quy tắc thuế TNCN lũy tiến?
Cách hỏi khác: -
Cách thiết lập quy tắc thuế; Các bước tạo quy tắc thuế
Người dùng chọn mục tương ứng, nhập Quy tắc Thuế TNCN, Cơ sở tính thuế, Thuế suất và nhấn nút lưu.
Xem mục Hướng dẫn thao tác.

#### Quy tắc thuế TNCN lũy tiến: Hệ thống có cho phép xóa chứng từ không?
Cách hỏi khác: -
Có cho phép xóa không; Quy định xóa chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Quy tắc thuế TNCN lũy tiến: Người dùng thông thường có quyền gì đối với dữ liệu này?
Cách hỏi khác: -
Quyền của người dùng thông thường; Người dùng thường được làm gì
Người dùng thông thường chỉ có quyền xem mẫu dữ liệu này.
Xem mục Phân quyền.

#### Quy tắc thuế TNCN lũy tiến: Làm thế nào để hệ thống tính toán thuế?
Cách hỏi khác: -
Cách hệ thống tính thuế; Quy trình tính toán
Hệ thống tự động tính toán dựa trên các quy tắc đã thiết lập.
Xem mục Quy trình.

#### Quy tắc thuế TNCN lũy tiến: Ai có quyền quản trị và xem dữ liệu này
Cách hỏi khác: Ai được quyền chỉnh sửa dữ liệu?; Phân quyền cho ai?
Người dùng thuộc nhóm Quản trị lương có quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Người dùng thông thường chỉ có quyền xem.
Xem mục Phân quyền.

#### Quy tắc thuế TNCN lũy tiến: Quy tắc chỉnh sửa trường Quốc gia
Cách hỏi khác: Có sửa được trường Quốc gia không?; Trường Quốc gia có cho phép chỉnh sửa không?
Trường Quốc gia không thể chỉnh sửa khi hệ thống khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Các danh mục cần khai báo trước:
* Quy tắc Thuế TNCN
* Quốc gia
* Tiền tệ

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập các quy tắc thuế TNCN lũy tiến.
2. Hệ thống tự động tính toán dựa trên các quy tắc đã thiết lập.

## Hướng dẫn thao tác

1. Chọn mục tương ứng trên hệ thống.
2. Nhập các thông tin bắt buộc sau:
   - Quy tắc Thuế TNCN
   - Cơ sở tính thuế
   - Thuế suất
3. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống ghi nhận quy tắc thuế mới.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tính thuế TNCN lũy tiến
Kịch bản này mô tả quy trình từ thiết lập quy tắc đến khi hệ thống tự động tính toán.

1. Thiết lập quy tắc thuế TNCN lũy tiến.
2. Hệ thống tự động tính toán dựa trên các quy tắc đã thiết lập.

Số liệu minh họa:
- Thu nhập chịu thuế: 20.000.000 VNĐ.
- Các quy tắc thuế đã thiết lập: [?]
- Các trường hệ thống tự điền: [?]
- Chứng từ được sinh: [?]
- Bút toán Nợ/Có: [?]

> **Lưu ý:** Do dữ kiện chưa cung cấp chi tiết về các quy tắc thuế, trường tự điền, chứng từ và bút toán, các bước thực hiện cụ thể chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Quy tắc Thuế TNCN | Personal Tax Rule | Chọn quy tắc tính thuế thu nhập cá nhân. | Tùy chỉnh Xboss |
| Quốc gia | Country Id | Chọn quốc gia áp dụng quy lệ. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Cơ sở tính thuế | Tax Base | Nhập cơ sở tính thuế. | Tùy chỉnh Xboss |
| Thuế suất | Tax Rate | Nhập thuế suất áp dụng cho phần vượt quá cơ sở tính thuế. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Quy tắc Thuế TNCN | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Quốc gia | Tự lấy | lấy từ Quy tắc Thuế TNCN | - | Khóa khi luôn khóa trên một số màn hình |
| Tiền tệ | Tự lấy | lấy từ Quy tắc Thuế TNCN | - | Luôn sửa được |
| Cơ sở tính thuế | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |
| Thuế suất | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Cơ sở tính thuế: mặc định 0.0
- Thuế suất: mặc định 0.0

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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Quốc gia | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Trường Quốc gia không thể chỉnh sửa khi hệ thống khóa trên một số màn hình [?].
- Chưa xác định điều kiện thêm hoặc xóa chứng từ [?].
- Chưa xác định trạng thái cho phép xóa chứng từ [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị lương được quyền xem, tạo, chỉnh sửa và xóa dữ liệu, trong khi người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc. Đối với các quy tắc lọc, hệ thống yêu cầu tất cả các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi chỉ cần một quy tắc nhóm thỏa mãn.

Mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền.

Vai trò Quản trị lương có quyền quản trị đầy đủ trên mẫu dữ liệu này. Vai trò Người dùng thông thường có quyền xem mẫu dữ liệu này.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/personal_tax_rule_escalation.md](../../_tech/nhan_su_luong/personal_tax_rule_escalation.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
