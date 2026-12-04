---
title: asset.revaluation.wizard
linh_vuc: Kế toán – Tài sản cố định
loai: wizard
model: asset.revaluation.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# asset.revaluation.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ điều chỉnh giá trị tài sản
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhấn nút Revaluation để thực hiện tính toán lại giá trị
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Revaluation kiểm tra điều kiện giá trị định giá, ngày định giá và phương thức định giá
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi giá trị định giá nhỏ hơn hoặc bằng 0 hoặc ngày định giá không hợp lệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### asset.revaluation.wizard: Cửa sổ định giá lại tài sản: Tại sao không thể bấm nút Revaluation khi giá trị định giá bằng 0?
Cách hỏi khác: Lỗi Revaluation Value must be greater than 0. là gì?; Tại sao hệ thống báo lỗi giá trị định giá phải lớn hơn 0?
<đáp: Hệ thống yêu cầu Giá trị định giá phải lớn hơn 0. Hệ thống báo lỗi Revaluation Value must be greater than 0. nếu điều kiện này không thỏa mãn. Xem mục Nút bấm và chức năng.>

#### asset.revaluation.wizard: Cửa sổ định giá lại tài sản: Tại sao hệ thống báo lỗi ngày định giá không hợp lệ?
Cách hỏi khác: Lỗi Date of Revaluation must be greater than Date or First Accounting Date of Asset. là gì?; Tại sao không bấm được nút Revaluation khi chọn ngày định giá?
<đáp: Hệ thống yêu cầu Ngày định giá phải lớn hơn Ngày hoặc Ngày kế toán đầu tiên của Tài sản. Hệ thống báo lỗi Date of Revaluation must be greater than Date or First Accounting Date of Asset. nếu điều kiện không thỏa mãn. Xem mục Nút bấm và chức năng.>

#### asset.revaluation.wizard: Cửa sổ định giá lại tài sản: Hệ thống báo lỗi khi giá trị định giá lớn hơn giá trị còn lại của tài sản?
Cách hỏi khác: Lỗi Revaluation Value must be lesser than Residual Value of Asset. là gì?; Tại sao không bấm được nút Revaluation khi chọn phương thức Giảm?
<đáp: Khi chọn Phương thức là Giảm, Giá trị định giá phải nhỏ hơn Giá trị còn lại của Tài sản. Hệ thống báo lỗi Revaluation Value must be lesser than Residual Value of Asset. nếu điều kiện không thỏa mãn. Xem mục Nút bấm và chức năng.>

#### asset.revaluation.wizard: Cửa sổ định giá lại tài sản: Nút Revaluation thực hiện những gì?
Cách hỏi khác: Bấm nút Revaluation thì hệ thống làm gì?; Chức năng của nút Revaluation là gì?
<đáp: Hệ thống kiểm tra các điều kiện về Giá trị định giá, Ngày định giá và Phương thức định giá. Sau đó hệ thống tạo dòng định giá mới dựa trên tên, giá trị, phương thức và ngày định giá. Xem mục Nút bấm và chức năng.>

#### asset.revaluation.wizard: Cửa sổ định giá lại tài sản: Làm thế nào để xử lý khi hệ thống báo lỗi Revaluation Value must be greater than 0.?
Cách hỏi khác: Cách xử lý lỗi giá trị định giá lớn hơn 0?; Xử lý thế nào khi báo lỗi giá trị định giá?
<đáp: Chưa xác định [?]>
Xem mục Các trường.

#### asset.revaluation.wizard: Mẫu điều chỉnh giá trị tài sản: Ai có quyền thực hiện các thao tác trên mẫu điều chỉnh giá trị tài sản?
Cách hỏi khác: Ai được quyền thực hiện thao tác này?; Quyền hạn của nhóm quản lý tài sản?
Nhóm quản lý tài sản có quyền đọc, ghi, tạo và xóa đối với mẫu dữ liệu điều chỉnh giá trị tài sản. Vai trò quản lý tài sản có quyền thực hiện các thao tác trên mẫu điều chỉnh giá trị tài sản [?].
Xem mục Phân quyền.

#### asset.revaluation.wizard: Mẫu điều chỉnh giá trị tài sản: Hệ thống kiểm tra điều kiện gì khi bấm nút Revaluation?
Cách hỏi khác: Điều kiện để thực hiện định giá lại là gì?; Nút Revaluation yêu cầu gì?
Hệ thống kiểm tra Giá trị định giá phải lớn hơn 0, Ngày định giá phải lớn hơn Ngày hoặc Ngày kế toán đầu tiên của Tài sản, và nếu Phương thức là Giảm thì Giá trị định giá phải nhỏ hơn Giá trị còn lại của Tài sản. Nếu không thỏa mãn, hệ thống sẽ báo lỗi tương ứng.
Xem mục Nút bấm và chức năng.

#### asset.revaluation.wizard: Mẫu điều chỉnh giá trị tài sản: Khi bấm nút Revaluation hệ thống xử lý như thế nào?
Cách hỏi khác: Quy trình xử lý của nút Revaluation?; Nút Revaluation làm gì?
Hệ thống kiểm tra các điều kiện về Giá trị định giá, Ngày định giá và Phương thức định giá. Sau đó hệ thống tạo dòng định giá mới dựa trên tên, giá trị, phương thức và ngày định giá.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
Nhấn nút Revaluation để thực hiện tính toán lại giá trị.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Revaluation** | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Revaluation** [?].

## Hướng dẫn thao tác

Mức tin cậy: [Code]

### Tạo mới
1. Nhấn nút Revaluation.
2. Nhập thông tin vào các trường bắt buộc:
   - Reason
   - Date of Revaluation
   - Method
   - Value
3. Xác nhận để hoàn tất tạo mới.

Kết quả: Hệ thống tạo mới bản ghi với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản định giá tài sản

Kịch bản này mô tả quá trình thực hiện tính toán lại giá trị tài sản khi người dùng nhấn nút Revaluation.

1. Người dùng nhập các thông tin định giá bao gồm Tên, Giá trị định giá, Phương thức định giá và Ngày định giá.
2. Người dùng nhấn nút Revaluation.
3. Hệ thống kiểm tra các điều kiện sau:
   - Giá trị định giá phải lớn hơn 0.
   - Ngày định giá phải lớn hơn Ngày hoặc Ngày kế toán đầu tiên của Tài sản.
   - Nếu Phương thức là Giảm, Giá trị định giá phải nhỏ hơn Giá trị còn lại của Tài sản.
4. Nếu không thỏa mãn các điều kiện trên, hệ thống báo lỗi: "Revaluation Value must be greater than 0.", "Date of Revaluation must be greater than Date or First Accounting Date of Asset.", "Revaluation Value must be lesser than Residual Value of Asset."
5. Nếu thỏa mãn, hệ thống tạo dòng định giá mới dựa trên tên, giá trị, phương thức và ngày định giá.
6. Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
7. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Giá trị định giá: 100.000.000
- Ngày định giá: 01/01/2024
- Phương thức định giá: Giảm
- Giá trị còn lại của Tài sản: 200.000.000

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Revaluation** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Reason | Reason | Lý do | Tùy chỉnh Xboss |
| Date of Revaluation | Date of Revaluation | Ngày đánh giá lại | Tùy chỉnh Xboss |
| Method | Method | Phương pháp | Tùy chỉnh Xboss |
| Value | Value | Giá trị | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Reason | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Date of Revaluation | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Method | Người dùng nhập | mặc định Decrease | Luôn bắt buộc | Luôn sửa được |
| Value | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Method:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Decrease | Giảm giá trị |
| Increase | Phương pháp tăng giá trị |

## Giá trị tự động điền

Lúc tạo mới:
- Date of Revaluation: mặc định tính lúc tạo mới [Code]
- Method: mặc định Decrease

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Revaluation | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Revaluation
- Kích hoạt: nút Revaluation trên cửa sổ Revaluation
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Giá trị định giá phải lớn hơn 0; Ngày định giá phải lớn hơn Ngày hoặc Ngày kế toán đầu tiên của Tài sản; nếu Phương thức là Giảm, Giá trị định giá phải nhỏ hơn Giá trị còn lại của Tài sản. Thiếu thì hệ thống báo "Revaluation Value must be greater than 0.", "Date of Revaluation must be greater than Date or First Accounting Date of Asset.", "Revaluation Value must be lesser than Residual Value of Asset."
- Các bước xử lý:
  1. Hệ thống kiểm tra các điều kiện về Giá trị định giá, Ngày định giá và Phương thức định giá.
  2. Hệ thống tạo dòng định giá mới dựa trên tên, giá trị, phương thức và ngày định giá.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]
- Bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Revaluation | "Revaluation Value must be greater than 0." | [?] |
| Bấm nút Revaluation | "Date of Revaluation must be greater than Date or First Accounting Date of Asset." | [?] |
| Bấm nút Revaluation | "Revaluation Value must be lesser than Residual Value of Asset." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm quản lý tài sản có quyền đọc, ghi, tạo và xóa đối với mẫu dữ liệu điều chỉnh giá trị tài sản. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò quản lý tài sản có quyền thực hiện các thao tác trên mẫu điều chỉnh giá trị tài sản [?]. Các quy tắc lọc bản ghi hiện chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_revaluation_wizard.md](../../_tech/ke_toan_tai_chinh/asset_revaluation_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
