---
title: Kiểu Lãi suất
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.interest.rate.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Kiểu Lãi suất

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kiểu Lãi suất là danh mục cấu hình cho các nghiệp vụ liên quan.
- [Ai thao tác](#phân-quyền): Người dùng quản trị quản lý khoản vay có quyền xem tạo sửa xóa dữ liệu loại lãi suất khoản vay.
- [Quy trình](#quy-trình): Người dùng tạo mới cập nhật thông tin và cấu hình lãi suất rồi lưu để sử dụng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi số ngày trong năm hoặc sản phẩm không thuộc loại khoản vay.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kiểu Lãi suất: Các trường nào bắt buộc phải nhập khi tạo mới?
Cách hỏi khác: Cần nhập những thông tin gì khi tạo mới?; các trường bắt buộc là gì?
Người dùng phải nhập các trường Kiểu và Kỳ Lãi suất. Xem mục Cấu hình trước khi dùng.

#### Kiểu Lãi suất: Hệ thống tự động điền những gì khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới là gì?; khi tạo mới hệ thống điền gì?
Hệ thống mặc định Kỳ Lãi suất là Mỗi năm, Số ngày Cố định cho Năm là False, Số ngày của Năm là 365, Số ngày Cố định cho Tháng là False và Số ngày của Tháng là 30. Sản phẩm được tính toán lúc tạo mới. Xem mục Giá trị tự động điền.

#### Kiểu Lãi suất: Ai có quyền quản lý dữ liệu loại lãi suất khoản vay?
Cách hỏi khác: Ai được quyền xem, tạo, sửa, xóa loại lãi suất?; quyền quản lý loại lãi suất thuộc về ai?
Người dùng thuộc nhóm Quản trị quản lý khoản vay có quyền xem, tạo, sửa và xóa dữ liệu loại lãi suất khoản vay. Người dùng thông thường chỉ có quyền xem. Xem mục Phân quyền.

#### Kiểu Lãi suất: Khi đổi Kiểu thì hệ thống tự điền gì?
Cách hỏi khác: Đổi Kiểu thì trường nào tự nhảy?; khi thay đổi Kiểu hệ thống điền gì?
Khi đổi Kiểu, hệ thống điền Tên. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Loan ‣ Interest Rate Type.

Các danh mục cần khai báo trước:
*   Sản phẩm
*   Kiểu Lãi suất Quá hạn

Các trường bắt buộc nhập:
*   Kiểu
*   Kỳ Lãi suất

Cách cấp số chứng từ: không có.

## Quy trình

Kiểu Lãi suất không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới Kiểu Lãi suất.
2. Cập nhật thông tin và cấu hình lãi suất.
3. Lưu và sử dụng Kiểu Lãi suất cho các nghiệp vụ liên quan.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Kiểu Lãi suất

1. Truy cập menu Interest Rate Type.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường bắt buộc:
    - Kiểu
    - Kỳ Lãi suất
4. Nhấn nút lưu.

Kết quả: Hệ thống tạo mới bản ghi Kiểu Lãi suất với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Kiểu Lãi suất

1. Tạo mới Kiểu Lãi suất.
2. Cập nhật thông tin và cấu hình lãi suất.
3. Lưu và sử dụng Kiểu Lãi suất cho các nghiệp vụ liên quan.

Hệ thống chưa xác định các trường thông tin cụ thể và cấu hình lãi suất cần nhập [?].
Hệ thống chưa xác định các chứng từ được sinh và bút toán Nợ/Có khi sử dụng Kiểu Lãi suất [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên loại lãi suất. | Tùy chỉnh Xboss |
| Kiểu | Type | Kiểu loại lãi suất. | Tùy chỉnh Xboss |
| Lãi suất Cố định | Fixed Rate | Lãi suất cố định cho loại này. | Tùy chỉnh Xboss |
| Lãi suất Thả nổi | Floating Rates | - | Tùy chỉnh Xboss |
| Kỳ Lãi suất | Rate Period | Kỳ tính lãi suất. | Tùy chỉnh Xboss |
| Số ngày Cố định cho Năm | Fixed Days of Year | Xác định số ngày trong năm cố định. | Tùy chỉnh Xboss |
| Số ngày của Năm | Days of Year | Số ngày trong năm khi chọn cố định. | Tùy chỉnh Xboss |
| Số ngày Cố định cho Tháng | Fixed Days of Month | Xác định số ngày trong tháng cố định. | Tùy chỉnh Xboss |
| Số ngày của Tháng | Days of Month | Số ngày trong tháng khi chọn cố định. | Tùy chỉnh Xboss |
| Sản phẩm | Product | Sản phẩm dịch vụ cho mục đích kế toán. | Tùy chỉnh Xboss |
| Kiểu Lãi suất Quá hạn | Expiry Rate Type | Kiểu lãi suất áp dụng sau khi hết hạn hợp đồng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | điền khi đổi Kiểu | Khi Kiểu khác Lãi suất Cố định | Luôn sửa được |
| Kiểu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lãi suất Cố định | Người dùng nhập | - | Khi Kiểu là Lãi suất Cố định | Luôn sửa được |
| Lãi suất Thả nổi | Người dùng nhập | - | - | Luôn sửa được |
| Kỳ Lãi suất | Người dùng nhập | mặc định Mỗi năm | Luôn bắt buộc | Luôn sửa được |
| Số ngày Cố định cho Năm | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Số ngày của Năm | Người dùng nhập | mặc định 365 | Khi Số ngày Cố định cho Năm | Luôn sửa được |
| Số ngày Cố định cho Tháng | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Số ngày của Tháng | Người dùng nhập | mặc định 30 | Khi Số ngày Cố định cho Tháng | Luôn sửa được |
| Sản phẩm | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Kiểu Lãi suất Quá hạn | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lãi suất Cố định | Lãi suất được xác định trước và không thay đổi trong suốt thời hạn vay. |
| Lãi suất Thả nổi | Lý do thay đổi dựa trên chỉ số thị trường. |

Giá trị của Kỳ Lãi suất:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mỗi tuần | Tính lãi dựa trên chu kỳ tuần. |
| Mỗi tháng | Mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì mấy tháng sau thì hết |
| Mỗi năm | - |

## Giá trị tự động điền

Lúc tạo mới:
- Kỳ Lãi suất: mặc định Mỗi năm
- Số ngày Cố định cho Năm: mặc định False
- Số ngày của Năm: mặc định 365
- Số ngày Cố định cho Tháng: mặc định False
- Số ngày của Tháng: mặc định 30
- Sản phẩm: mặc định tính lúc tạo mới [Code]

Khi chọn hoặc đổi trường trên form:
- Khi đổi Kiểu: hệ thống điền Tên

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
| Lưu thay đổi Số ngày Cố định cho Tháng, Số ngày Cố định cho Năm, Số ngày của Tháng, Số ngày của Năm | "You must set Days of Year being positive" | [?] |
| Lưu thay đổi Sản phẩm | "The product '%s' is not in type of 'Loan'. You can only select the product in type of 'Loan'. Please select another product or set its type as 'Loan'." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

Thêm và xóa chứng từ
Chứng từ được thêm khi ở trạng thái chưa xác định [?].

Xóa chứng từ
Chứng từ được xóa khi ở trạng thái chưa xác định [?].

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

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị quản lý khoản vay có quyền xem, tạo, sửa và xóa dữ liệu loại lãi suất khoản vay. Người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường Công ty trên mẫu dữ liệu này và không có quy tắc lọc theo công ty. Các nút và menu được hiển thị dựa trên nhóm quyền của người dùng.

Hệ thống cho phép thực hiện các hành động vượt phân quyền trong các trường hợp đặc biệt [?]. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm mà người dùng tham gia. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Lãi suất Thả nổi | Danh sách dòng con của chứng từ | Các dòng Lãi suất thả nổi |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-162 | Trường Loại loại lãi suất hết hạn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập liệu hoặc xem thông tin tại trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_interest_rate_type.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view tùy chỉnh hoặc quy trình nghiệp vụ chưa được hiển thị. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_interest_rate_type.md](../../_tech/ke_toan_tai_chinh/loan_interest_rate_type.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
