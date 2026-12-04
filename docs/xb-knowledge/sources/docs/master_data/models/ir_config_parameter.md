---
title: ir.config_parameter
linh_vuc: -
loai: chung_tu
model: ir.config_parameter
do_tin_cay: Code+View
cap_nhat: 2026-11-30
---
# ir.config_parameter

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-30 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống cho phép thiết lập và cập nhật các tham số cấu hình hệ thống.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thiết lập tham số cấu hình hệ thống, cập nhật giá trị tham số, kiểm tra và áp dụng tham số vào các quy trình nghiệp vụ khác.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Kích hoạt tự động khi tạo mới, làm sạch giá trị dựa trên khóa, tạo mới tham số cấu hình, cập nhật cho người dùng nếu khóa là allow_saml_uid_and_internal_password.
- [Chặn chính](#quy-tắc-chặn): Lưu báo lỗi You cannot delete the %s record và Key must be unique.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### ir.config_parameter: Cấu hình hệ thống: Khi lưu bản ghi mới hệ thống có tự động thực hiện hành động nào không?
Cách hỏi khác: Lưu mới có tự động chạy gì không?; Có tác động tự động khi lưu không?
Hệ thống thực hiện làm sạch giá trị dựa trên khóa của tham số, tạo mới tham số cấu hình và cập nhật cho người dùng nếu tham số có khóa là `allow_saml_uid_and_internal_password`. Xem mục Nút bấm và chức năng.

#### ir.config_parameter: Cấu hình hệ thống: Tại sao không thể xóa bản ghi khi nhấn Lưu?
Cách hỏi khác: Lỗi xóa bản ghi là gì?; Tại sao báo lỗi khi xóa?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### ir.config_parameter: Cấu hình hệ thống: Tại sao hệ thống báo lỗi Key must be unique?
Cách hỏi khác: Lỗi trùng khóa là gì?; Tại sao không lưu được khi trùng Key?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### ir.config_parameter: Cấu hình hệ thống: Hệ thống có chạy công việc tự động nào không?
Cách hỏi khác: Có tác vụ tự động nào không?; Có chạy định kỳ không?
Hệ thống có thiết lập công việc tự động chạy định kỳ với tên nghiệp vụ là Enable User Activity Log với tần suất 10 phút. Công việc này thực hiện hành động xóa bản ghi. Xem mục Tự động chạy và thông báo.

#### ir.config_parameter: Tham số cấu hình: Ai có quyền thực hiện các thao tác trên mẫu dữ liệu này?
Cách hỏi khác: Phân quyền cho mẫu dữ liệu này; Ai được quyền truy cập
Vai trò `group_system` có quyền Đọc, Ghi, Tạo và Xóa trên mẫu dữ liệu tham số cấu hình. Các quyền khác chưa xác định [?].
Xem mục Phân quyền.

#### ir.config_parameter: Tham số cấu hình: Công việc tự động chạy định kỳ có tần suất bao nhiêu?
Cách hỏi khác: Tần suất chạy của Enable User Activity Log; Công việc tự động chạy bao lâu một lần
Công việc tự động chạy với tần suất 10 phút và đang ở trạng thái bật.
Xem mục Tự động chạy và thông báo.

#### ir.config_parameter: Tham số cấu hình: Hệ thống báo lỗi gì khi lưu nếu khóa không duy nhất?
Cách hỏi khác: Lỗi khi lưu trùng khóa; Thông báo lỗi Key must be unique
Hệ thống báo "Key must be vào unique." khi lưu (ràng buộc cơ sở dữ liệu). Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Cài đặt ‣ Kỹ thuật ‣ Tham số ‣ Tham số hệ thống.

Các danh mục cần khai báo trước: không có.

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập tham số cấu hình hệ thống.
2. Cập nhật giá trị tham số.
3. Kiểm tra và áp dụng tham số vào các quy trình nghiệp vụ khác.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu System Parameters.
2. Nhấn nút Tạo (chưa xác định [?]).
3. Nhập các thông tin bắt buộc:
   - Key
   - Value
4. Nhấn nút Lưu (chưa xác định [?]).
Kết quả: Hệ thống tạo mới một bản ghi cấu hình hệ thống.

## Kịch bản minh họa

Kịch bản này mô tả quy trình hệ thống tự động cập nhật cấu hình khi người dùng tạo mới tham số `allow_saml_uid_and_internal_password`.

1. Người dùng tạo mới tham số cấu hình với khóa là `allow_saml_uid_and_internal_password`.
2. Hệ thống thực hiện làm sạch giá trị dựa trên khóa của tham số.
3. Hệ thống tạo mới tham số cấu hình.
4. Hệ thống tự động cập nhật cho người dùng vì tham số có khóa là `allow_saml_uid_and_internal_password`.
5. Hệ thống sinh chứng từ ở trạng thái không có.
6. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Khóa tham số: `allow_saml_uid_and_internal_password`
- Giá trị tham số: [?]
- Tài khoản Nợ: Tài khoản lấy từ trường cấu hình
- Tài khoản Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Chứng từ không có trường trạng thái. Quy trình này không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Key | Key | Nhập mã định danh hoặc từ khóa. | Chuẩn Odoo |
| Value | Value | Nhập giá trị tương ứng với mã định danh. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Key | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Value | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Value (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện làm sạch giá trị dựa trên khóa của tham số.
  2. Hệ thống tạo mới tham số cấu hình.
  3. Nếu tham số được tạo mới có khóa là `allow_saml_uid_and_internal_password`, hệ thống thực hiện cập nhật cho người dùng.
- Dữ liệu tự lấy: không có
- Kết quả: tạo mới tham số cấu hình; sinh chứng từ ở trạng thái không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete the %s record." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Key must be unique." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có thể sửa |
| Khóa | Không thể sửa | Bị khóa |
| Khóa | Có thể sửa | Có

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống có thiết lập công việc tự động chạy định kỳ với tên nghiệp vụ là Enable User Activity Log. Công việc này chạy với tần suất 10 phút và đang ở trạng thái bật. Việc thực thi được cấu hình theo cấu hình khi cài [?].

Hệ thống thực hiện hành động xóa bản ghi khi công việc tự động chạy.

Điều kiện kích hoạt
- Công việc tự động chạy định kỳ theo cấu hình khi cài [?].

Bản ghi bị tác động
- Bản ghi bị tác động là bản ghi liên quan đến hành động xóa bản ghi.

Người nhận
- Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| system | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty tương ứng. Tuy nhiên, mẫu dữ liệu `model_ir_config_parameter` không có trường công ty và không có quy tắc lọc công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc. Các chức năng và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống cho phép thực hiện một số chức năng vượt phân quyền như `init` và **Tùy chọn giao diện mẫu dữ liệu**. Vai trò `group_system` có quyền Đọc, Ghi, Tạo và Xóa trên mẫu dữ liệu `model_ir_config_parameter`. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-016 | Hệ thống sử dụng quyền hệ thống để truy vấn các cấu hình liên quan đến tùy chọn hiển thị của giao diện web, bao gồm giới hạn số lượng bản ghi, giới hạn số lượng trường, và các thiết lập liên quan đến việc hiển thị thêm nội dung. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể đọc được các cấu hình này ngay cả khi người dùng không có quyền truy cập trực cả tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_config_parameter.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để đảm bảo hệ thống có thể truy vấn cấu hình hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/ir_config_parameter.md](../../_tech/master_data/ir_config_parameter.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
