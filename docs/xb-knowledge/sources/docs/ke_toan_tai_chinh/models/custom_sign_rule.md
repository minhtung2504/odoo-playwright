---
title: Quy tắc ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: custom.sign.rule
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Quy tắc ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quy tắc ký là chức năng thiết lập quy trình ký duyệt cho các loại chứng từ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thiết lập quy tắc ký cho các loại chứng từ, xác định các bước ký duyệt, gán người ký hoặc bộ phận ký và kiểm tra điều kiện ký.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới quy tắc ký?
Cách hỏi khác: Cách tạo quy tắc ký mới?; Các bước tạo quy tắc ký?
Người dùng truy cập menu Sign Rule, nhấn nút Tạo và nhập thông tin vào các trường Mẫu nguồn, Phụ thuộc vào mẫu sau đó nhấn nút Lưu.
Xem mục Tạo mới quy tắc ký.

#### Nút Tạo trong quy tắc ký dùng để làm gì?
Cách hỏi khác: Nút Tạo có tác dụng gì?; Chức năng của nút Tạo là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Tạo mới quy tắc ký.

#### Nút Lưu trong quy tắc ký có tác dụng gì?
Cách hỏi khác: Nút Lưu dùng để làm gì?; Chức năng của nút Lưu là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Tạo mới quy tắc ký.

#### Hệ thống có quy định chặn nào cho quy tắc ký không?
Cách hỏi khác: Có quy tắc chặn nào không?; Tại sao không thực hiện được thao tác nào đó?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Quy tắc ký: Người dùng thuộc nhóm Người dùng ký có quyền gì?
Cách hỏi khác: Quyền của nhóm Người dùng ký là gì?; Nhóm Người dùng ký được làm gì?
Người dùng thuộc nhóm Người dùng ký chỉ có quyền Đọc.
Xem mục Phân quyền.

#### Quy tắc ký: Người dùng thuộc nhóm Quản trị mẫu có quyền gì?
Cách hỏi khác: Quyền của nhóm Quản trị mẫu là gì?; Nhóm Quản trị mẫu được làm gì?
Người dùng thuộc nhóm Quản trị mẫu được quyền Đọc, Ghi, Tạo, Xóa.
Xem mục Phân quyền.

#### Quy tắc ký: Ai có quyền quản trị mẫu?
Cách hỏi khác: Ai được quyền quản trị mẫu?; quyền quản trị mẫu thuộc về ai?
Xem mục Phân quyền.
Người dùng thuộc nhóm Quản trị mẫu được quyền Đọc, Ghi, Tạo, Xóa.

#### Quy tắc ký: Người dùng ký có quyền gì?
Cách hỏi khác: Người dùng ký có quyền gì?; quyền của người dùng ký là gì?
Xem mục Phân quyền.
Người dùng thuộc nhóm Người dùng ký chỉ có quyền Đọc.

#### Quy tắc ký: Quy tắc lọc bản ghi cho mẫu được quy định thế nào?
Cách hỏi khác: Quy tắc lọc bản ghi cho mẫu là gì?; lọc bản ghi cho mẫu như thế nào?
Xem mục Phân quyền.
Chưa đủ dữ liệu trong tài liệu.

#### Quy tắc ký: Vai trò của từng nhóm người dùng là gì?
Cách hỏi khác: Vai trò của các nhóm là gì?; các nhóm có vai trò gì?
Xem mục Phân quyền.
Chưa đủ dữ liệu trong tài liệu.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Sign ‣ Configuration ‣ Sign Rule.

Các danh mục cần khai báo trước:
*   Mẫu nguồn
*   Phụ thuộc vào mẫu

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Quy tắc ký không có trường trạng thái.

Các bước chính của chức năng:
- Thiết lập quy tắc ký cho các loại chứng từ.
- Xác định các bước ký duyệt theo quy trình.
- Gán người ký hoặc bộ phận ký cho từng bước.
- Kiểm tra điều kiện ký dựa trên giá trị của các trường trên chứng từ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới quy tắc ký
1. Truy cập menu Sign Rule.
2. Nhấn nút Tạo (chưa xác định [?]).
3. Nhập thông tin vào các trường:
   - Mẫu nguồn
   - Phụ thuộc vào mẫu
4. Nhấn nút Lưu (chưa xác định [?]).
Kết quả: Hệ thống tạo mới quy tắc ký với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thiết lập quy tắc ký cho loại chứng từ
Người dùng thiết lập quy tắc ký cho các loại chứng từ để quy định các bước ký duyệt theo quy trình. Hệ thống cho phép gán người ký hoặc bộ phận ký cho từng bước. Việc kiểm tra điều kiện ký dựa trên giá trị của các trường trên chứng từ.

Các bước thực hiện:
1. Thiết lập quy tắc ký cho loại chứng từ.
2. Xác định các bước ký duyệt theo quy trình.
3. Gán người ký hoặc bộ phận ký cho từng bước.
4. Hệ thống kiểm tra điều kiện ký dựa trên giá trị của các trường trên chứng từ.

Số liệu minh họa:
- Loại chứng từ: [?]
- Các bước ký duyệt: [?]
- Người ký/Bộ phận ký: [?]
- Điều kiện ký: [?]

Trạng thái và chứng từ:
- Quy tắc ký không có trường trạng thái.
- Chứng từ được sinh: [?]
- Bút toán Nợ/Có: [?]

> **Lưu ý:** Các bước ký duyệt và điều kiện ký chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của mẫu ký. | Tùy chỉnh Xboss |
| Sử dụng | Usage | Chọn mục đích sử dụng của mẫu ký. | Tùy chỉnh Xboss |
| Mẫu nguồn | Source Template | Chọn mẫu ký nguồn. | Tùy chỉnh Xboss |
| Phụ thuộc vào mẫu | Depends On Template | Chọn mẫu ký phụ thuộc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | - | Luôn sửa được |
| Sử dụng | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu nguồn | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Phụ thuộc vào mẫu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Sử dụng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hợp đồng | Dùng cho hợp đồng |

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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Chưa xác định [?]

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
| Manage template access | có | có | có | có |
| User: Own Templates | có | - | - | - |

Hệ thống phân quyền dựa trên quyền truy cập mẫu và nhóm người dùng. Quyền truy cập mẫu được gộp qua nhóm: người dùng thuộc nhóm Quản trị mẫu được quyền Đọc, Ghi, Tạo, Xóa; người dùng thuộc nhóm Người dùng ký chỉ có quyền Đọc. Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống không có trường Công ty trên mẫu nên không có quy tắc lọc theo Công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng vượt phân quyền. Vai trò của từng nhóm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-146 | Trường Sử dụng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/custom_sign_rule.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/custom_sign_rule.md](../../_tech/ke_toan_tai_chinh/custom_sign_rule.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
