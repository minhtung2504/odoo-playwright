---
title: analytic.plan.fields.mixin
linh_vuc: -
loai: chung_tu
model: analytic.plan.fields.mixin
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# analytic.plan.fields.mixin

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Kế hoạch phân tích
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Khi lưu thay đổi hệ thống báo At least one analytic account must be set
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Làm thế nào để sửa hoặc xóa chứng từ này?
Cách hỏi khác: Cách chỉnh sửa chứng từ; Cách xóa chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Hệ thống có tự động điền thông tin nào cho kế hoạch phân tích không?
Cách hỏi khác: Có trường nào tự động điền không?; Giá trị tự động điền.
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Ai có quyền truy cập vào các bản ghi này?
Cách hỏi khác: Phân quyền truy cập; Ai được xem dữ liệu?
Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng phải thỏa mãn đồng thời các quy tắc lọc toàn cục và ít nhất một quy tắc lọc nhóm. Xem mục Phân quyền.

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Có thể xóa chứng từ này không?
Cách hỏi khác: Xóa chứng từ; Cho phép xóa không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Có thể sửa chứng từ sau khi lưu không?
Cách hỏi khác: Chỉnh sửa sau khi lưu; Sửa chứng từ.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### analytic.plan.fields.mixin: Kế hoạch phân tích: Hệ thống có gửi dữ liệu sang phân hệ khác không?
Cách hỏi khác: Liên kết phân hệ; Ghi sang kho hay kế toán?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
- Project Account
- Analytic Account
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Kế hoạch phân tích không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

### Xác nhận
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

### Hủy
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Do dữ kiện chưa xác định [?], không có kịch bản cụ thể cho chức năng này.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Project Account | Project Account | Chọn tài khoản kế toán cho dự án. | Tùy chỉnh Xboss |
| Analytic Account | Analytic Account | Chọn tài khoản phân tích cho dự án. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Project Account | Người dùng nhập | - | - | Luôn sửa được |
| Analytic Account | Tự tính | tự tính từ Analytic plan id | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| Lưu thay đổi Lambda self: self. get plan fnames() | "At least one analytic account must be set" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

> **Lưu ý:** Hệ thống yêu cầu phải thiết lập ít nhất một tài khoản phân tích khi thực hiện các thao tác liên quan đến tài khoản.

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người hoặc cho nhóm cụ thể. Để truy cập được bản ghi, người dùng phải thỏa mãn đồng thời các quy tắc lọc toàn cục và ít nhất một quy tắc lọc nhóm.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền thông qua hàm hệ thống.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-140 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các kế hoạch phân tích bắt buộc từ mọi công ty. | Hệ thống truy cập dữ liệu từ mọi công ty để thực hiện các phép tính toán liên quan đến kế hoạch phân tích. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-141 | Trường Tài khoản phân tích không hiển thị trên giao diện người dùng. Trường này được dùng để tìm kiếm và hiển thị quan hệ một-nhiều. | Không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#trường) | Giết nguyên vì đây là kỹ vào kỹ thuật để hỗ trợ tìm kiếm và hiển thị dữ liệu. |
| HT-KT-142 | Trường Tài khoản phân tích tự động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ mục đích tính toán và tìm kiếm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
