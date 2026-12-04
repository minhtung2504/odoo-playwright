---
title: Mục chữ ký Giá trị
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.request.item.value
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Mục chữ ký Giá trị

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để quản lý các mục chữ ký giá trị.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới mục chữ ký giá trị, nhập thông tin chi tiết và lưu xác nhận.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mục chữ ký Giá trị: Khi nào có thể chỉnh sửa dữ liệu?
Cách hỏi khác: Sửa dữ liệu lúc nào?; Cho phép sửa khi nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Mục chữ ký Giá trị: Ai có quyền truy cập vào mẫu dữ liệu giá trị yêu cầu ký?
Cách hỏi khác: Ai được quyền xem dữ liệu này?; Phân quyền cho mục này thế nào
Vai trò người dùng ký có quyền truy cập vào mẫu dữ liệu giá trị yêu cầu ký.
Xem mục Phân quyền.

#### Mục chữ ký Giá trị: Có trường nào tự động điền giá trị không?
Cách hỏi khác: Hệ thống tự điền gì?; Có tự động điền không
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước:
*   Mục yêu cầu chữ ký
*   Mục chữ ký
*   Yêu cầu chữ ký

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới mục chữ ký giá trị.
2. Nhập thông tin chi tiết cho mục chữ ký giá trị.
3. Lưu và xác nhận thông tin.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Giá trị
Chưa xác định [?]

## Kịch bản minh họa

1. Người dùng chọn tạo mới mục chữ ký giá trị.
2. Người dùng nhập các thông tin chi tiết cho mục chữ ký giá trị.
3. Người dùng nhấn Lưu và xác nhận thông tin.
4. Hệ thống lưu trữ thông tin mục chữ ký giá trị.
5. Hệ thống không tự động điền các trường dữ liệu [?].
6. Hệ thống không sinh chứng từ hoặc bút toán trong quy trình này [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mục yêu cầu chữ ký | Signature Request item | Chọn mục yêu cầu chữ ký. | Tùy chỉnh Xboss |
| Mục chữ ký | Signature Item | Chọn mục chữ ký. | Tùy chỉnh Xboss |
| Yêu cầu chữ ký | Signature Request | Chọn yêu cầu chữ ký. | Tùy chỉnh Xboss |
| Giá trị | Value | Nhập giá trị. | Tùy chỉnh Xboss |
| Giá trị khung | Frame Value | Nhập giá trị khung. | Tùy chỉnh Xboss |
| Khung có hash | Frame Has Hash | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mục yêu cầu chữ ký | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mục chữ ký | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Yêu cầu chữ ký | Tự lấy | lấy từ Mục yêu cầu chữ ký | Luôn bắt buộc | Luôn sửa được |
| Giá trị | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị khung | Người dùng nhập | - | - | Luôn sửa được |
| Khung có hash | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| Giá trị | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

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
| sign user | - | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty. Hiện tại, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo luồng nghiệp vụ.

Vai trò người dùng ký [?] có quyền truy cập vào mẫu dữ liệu giá trị yêu cầu ký. [Code]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-205 | Trường Signature Request item chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm hoặc trên các view khác chưa được quét. |
| HT-KT-206 | Trường Signature Item chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên |
| HT-KT-207 | Trường Yêu cầu ký duyệt không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này là trường liên quan và chỉ dùng để lưu trữ hoặc xử lý logic nội bộ. |
| HT-KT-208 | Trường Giá trị không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng ẩn hoặc xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_request_item_value.md](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
