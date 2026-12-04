---
title: xb.bank.statement.import.line
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.statement.import.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# xb.bank.statement.import.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ dòng nhập sao kê ngân hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập dữ liệu từ file sao kê, kiểm tra đối chiếu và xác nhận dữ liệu
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### xb.bank.statement.import.line: Dòng nhập báo cáo ngân hàng: Hệ thống có tự động điền trường nào khi lưu không?
Cách hỏi khác: Trường nào tự động điền; Khi lưu hệ thống điền gì?
Hệ thống tự động điền trường Khóa trùng khi lưu. Xem mục Giá trị tự động điền.

#### xb.bank.statement.import.line: Dòng nhập báo cáo ngân hàng: Tôi có quyền gì đối với dòng nhập báo cáo ngân hàng?
Cách hỏi khác: Quyền của nhóm kế toán; Tôi có quyền gì?
Người dùng thuộc nhóm Nhóm kế toán có quyền đọc, ghi, tạo và xóa đối với Dòng nhập báo cáo ngân hàng. Xem mục Phân quyền.

#### xb.bank.statement.import.line: Dòng nhập báo cáo ngân hàng: Chứng từ này có trạng thái không?
Cách hỏi khác: Có trạng thái không?
Chứng từ này không có trường trạng thái. Xem mục Quy trình.

#### xb.bank.statement.import.line: Dòng nhập báo cáo ngân hàng: Làm thế nào để kiểm tra và đối chiếu dữ liệu dòng giao dịch?
Cách hỏi khác: Cách đối chiếu dữ liệu; Kiểm tra đối chiếu như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### xb.bank.statement.import.line: Dòng nhập báo cáo ngân hàng: Hệ thống có tự động điền trường Khóa trùng không?
Cách hỏi khác: trường Khóa trùng lấy từ đâu; Khóa trùng tự động điền không
Hệ thống tự động điền trường Khóa trùng khi lưu chứng từ.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Batch Id
- Currency Id
- Company Id
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Nhập dữ liệu dòng giao dịch từ file sao kê.
2. Kiểm tra và đối chiếu dữ liệu dòng giao dịch với các thông tin liên quan.
3. Xác nhận dữ liệu dòng giao dịch để đưa vào hệ thống.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp không có thông tin về các nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể cho chứng từ dòng nhập sao kê ngân hàng, nội dung các bước thực hiện chưa xác định [?].

## Kịch bản minh họa

Kịch bản này mô tả quy trình nhập và xác nhận một dòng giao dịch đơn lẻ từ file sao kê vào hệ thống.

1. Nhập dữ liệu dòng giao dịch từ file sao kê.
2. Kiểm tra và đối chiếu dữ liệu dòng giao dịch với các thông tin liên quan.
3. Xác nhận dữ liệu dòng giao dịch để đưa vào hệ thống.

Số liệu minh họa:
- Số tiền: 1.000.000
- Nội dung: Thanh toán hóa đơn tháng 10

Các bước thực hiện:
1. Nhập dữ liệu dòng giao dịch từ file sao kê.
2. Kiểm tra và đối chiếu dữ liệu dòng giao dịch với các thông tin liên quan.
3. Xác nhận dữ liệu dòng giao dịch để đưa vào hệ thống.

Trạng thái và dữ liệu hệ thống:
- Chứng từ này không có trường trạng thái.
- Các trường hệ thống tự điền chưa xác định [?].
- Chứng từ được sinh chưa xác định [?].
- Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Batch Id | Batch Id | Xác định lô hàng nhập. | Tùy chỉnh Xboss |
| Sequence | Sequence | - | Tùy chỉnh Xboss |
| Ngày giao dịch | Transaction Date | Ghi ngày thực hiện giao dịch. | Tùy chỉnh Xboss |
| Ngày giá trị | Value Date | Ghi ngày tính toán giá trị. | Tùy chỉnh Xboss |
| Số tài khoản | Account No | Ghi số tài khoản ngân hàng. | Tùy chỉnh Xboss |
| Mã GD | Mã GD | Ghi mã giao dịch. | Tùy chỉnh Xboss |
| Nội dung | Nội dung | Ghi nội dung giao dịch. | Tùy chỉnh Xboss |
| Tiền ra | Debit | Ganh chịu tiền ra. | Tùy chỉnh Xboss |
| Tiền vào | Credit | Ghi nhận tiền vào. | Tùy chỉnh Xboss |
| Số tiền | Amount | Ghi số tiền giao dịch. | Tùy chỉnh Xboss |
| Số dư | Balance | Ghi số dư tài khoản. | Tùy chỉnh Xboss |
| Khóa trùng | Khóa trùng | Xác định khóa trùng khớp. | Tùy chỉnh Xboss |
| Currency Id | Currency Id | Xác định loại tiền tệ. | Tùy chỉnh Xboss |
| Company Id | Company Id | Xác định công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Batch Id | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Sequence | Người dùng nhập | - | - | Luôn sửa được |
| Ngày giao dịch | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày giá trị | Người dùng nhập | - | - | Luôn sửa được |
| Số tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Mã GD | Người dùng nhập | - | - | Luôn sửa được |
| Nội dung | Người dùng nhập | - | - | Luôn sửa được |
| Tiền ra | Người dùng nhập | - | - | Luôn sửa được |
| Tiền vào | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Số dư | Người dùng nhập | - | - | Luôn sửa được |
| Khóa trùng | Tự tính | tự tính từ Mã GD (có lưu) | - | Luôn sửa được |
| Currency Id | Tự lấy | lấy từ Batch Id | - | Luôn sửa được |
| Company Id | Tự lấy | lấy từ Batch Id | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Khóa trùng

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm/Sửa: Chưa xác định [?].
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
| Billing | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhóm kế toán có quyền đọc, ghi, tạo và xóa đối với Dòng nhập báo cáo ngân hàng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc. Đối với dữ liệu đa công ty, mẫu dữ liệu có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty.

Các nút chức năng và menu được hiển thị dựa trên quyền của nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò của người dùng trong các tác vụ cụ thể chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-224 | Trường Mã lô nhập khẩu không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này được sử dụng để liên kết với Mã lô nhập khẩu và xác định loại tiền tệ, công ty và khóa trùng. |
| HT-KT-225 | Trường thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên. |
| HT-KT-226 | Trường Ngày giao dịch không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu từ file nhập. |
| HT-KT-227 | Trường Ngày giá trị không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
