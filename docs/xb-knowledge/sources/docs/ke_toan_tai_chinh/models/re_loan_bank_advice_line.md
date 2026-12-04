---
title: re.loan.bank.advice.line
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: re.loan.bank.advice.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.bank.advice.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Lệnh chuyển khoản vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo và nhập thông tin chi tiết cho từng dòng của chứng từ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Liên kết
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi thanh toán nếu thanh toán đã liên kết với dòng Advice khác
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo chứng từ Thanh toán khi thực hiện thanh toán khoản vay

## Hỏi đáp nhanh

#### re.loan.bank.advice.line: Dòng Advice: Bấm nút Liên kết (Link) trên chứng từ thì hệ thống làm gì?
Cách hỏi khác: Nút Liên kết có tác dụng gì?; Khi bấm Liên kết hệ thống xử lý thế nào?
Hệ thống cập nhật thông tin thanh toán vào dòng Advice và ghi nhận thông tin từ dòng Advice vào bản ghi Thanh toán. Hệ thống gửi thông báo liên kết thanh toán với ghi chú vào nhật ký của Advice. Xem mục Wizard.

#### re.loan.bank.advice.line: Dòng Advice: Hệ thống tự động điền thông tin nào khi chọn dòng Advice?
Cách hỏi khác: Thông tin nào tự động điền khi chọn dòng Advice?; Các trường tự động điền là gì?
Hệ thống tự động điền trường Allowed Payment Ids từ dòng Advice và điền mặc định trường Thanh toán khi đổi dòng Advice. Xem mục Wizard.

#### re.loan.bank.advice.line: Dòng Advice: Tại sao không lưu được thay đổi cho Thanh toán?
Cách hỏi khác: Lỗi lưu thay đổi Thanh toán là gì?; Tại sao báo lỗi Payment is already linked?
Hệ thống báo lỗi "Payment %s is already linked to another advice line." khi cố lưu thay đổi Thanh toán đã được liên kết với một dòng Advice khác. Xem mục Quy tắc chặn.

#### re.loan.bank.advice.line: Dòng Advice: Khi thực hiện thanh toán khoản vay, hệ thống có tạo chứng từ gì không?
Cách hỏi khác: Thanh toán khoản vay có tạo chứng từ gì?; Hệ thống tạo gì khi thanh toán khoản vay?
Hệ thống tạo chứng từ Thanh toán dựa trên logic xử lý thanh toán khoản vay. Xem mục Liên kết phân hệ khác.

#### re.loan.bank.advice.line: Advice line: Hệ thống có cho phép chọn lại Advice line đã liên kết không?
Cách hỏi khác: Có được chọn lại Advice line không; Giới hạn chọn Advice line
Hệ thống không cho phép chọn Advice line đã được liên kết với một thanh toán khác. Hệ thống cũng không cho phép chọn thanh toán nếu thanh toán đó đã được liên kết với một ghi chú hoặc một Advice line khác. Xem mục Wizard.

#### re.loan.bank.advice.line: Advice line: Khi thực hiện thanh toán khoản vay thì hệ thống tạo chứng từ gì?
Cách hỏi khác: Thanh toán khoản vay tạo chứng từ gì; Liên kết phân hệ khác
Khi thực hiện thanh toán khoản vay, hệ thống tạo chứng từ Thanh toán. Hệ thống tạo chứng từ Thanh toán dựa trên logic xử lý thanh toán khoản vay. Xem mục Liên kết phân hệ khác.

#### re.loan.bank.advice.line: Advice line: Tại sao hệ thống báo lỗi khi lưu thay đổi thanh toán?
Cách hỏi khác: Lỗi Payment is already linked; Lỗi liên kết thanh toán
Hệ thống báo lỗi "Payment %s is already linked to another advice line." khi người dùng cố gắng lưu thay đổi thanh toán cho một bản ghi đã được liên kết. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### re.loan.bank.advice.line: Advice line: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Phân quyền chứng từ; Ai được làm
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
* Tài khoản ngân hàng
* Sổ nhật ký
* Thanh toán
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo và nhập thông tin chi tiết cho từng dòng của chứng từ.
2. Kiểm tra và xác nhận các thông tin liên quan đến giao dịch ngân hàng.
3. Lưu trữ và quản lý dữ liệu dòng chứng từ trong hệ thống.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ **Lệnh chuyển khoản vay** không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Chưa xác định [?].
2. Chưa xác định [?].
Kết quả: Chưa xác định [?].

## Kịch bản minh họa

Khi thực hiện thanh toán khoản vay, hệ thống tạo chứng từ Thanh toán.

Bước 1: Tạo và nhập thông tin chi tiết cho từng dòng của chứng từ
Người dùng nhập thông tin chi tiết cho từng dòng của chứng từ. Hệ thống lưu trữ và quản lý dữ liệu dòng chứng từ trong hệ thống.

Bước 2: Kiểm tra và xác nhận các thông tin liên quan đến giao dịch ngân hàng
Người dùng kiểm tra và xác nhận các thông tin liên quan đến giao dịch ngân hàng.

Bước 3: Hệ thống tạo chứng từ Thanh toán
Hệ thống tạo chứng từ Thanh toán dựa trên logic xử lý thanh toán khoản vay.

Số liệu minh họa:
*   Số tiền thanh toán: 10.000.000 VNĐ.
*   Chứng từ Thanh toán được tạo với số tiền 10.000.000 VNĐ.
*   Bút toán Nợ/Có của chứng từ Thanh toán chưa xác định [?].
*   Trạng thái và điều kiện tạo chứng từ chưa xác định [?].

> **Quan trọng:** Hệ thống tạo chứng từ Thanh toán dựa trên logic xử lý thanh toán khoản vay.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày tính lãi | Interest date | Ngày xác định để tính toán lãi. | Tùy chỉnh Xboss |
| Số tiền gốc | Principal | Số tiền gốc của khoản vay. | Tùy chỉnh Xboss |
| Số tiền lãi | Interest | Số tiền lãi phát sinh. | Tùy chỉnh Xboss |
| Số tài khoản | Bank account number | - | Tùy chỉnh Xboss |
| Tài khoản ngân hàng | Bank account | Tài khoản ngân hàng dùng để nhận hoặc chuyển tiền. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | Sổ nhật ký kế toán sử dụng cho giao dịch. | Tùy chỉnh Xboss |
| Mã nội bộ | Internal note | Ghi chú nội bộ cho nghiệp vụ. | Tùy chỉnh Xboss |
| Use imported principal and interest | Use imported principal and interest | Giữ nguyên số tiền gốc và lãi từ file nhập. | Tùy chỉnh Xboss |
| Thanh toán | Payment | Tham chiếu đến chứng từ thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày tính lãi | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền gốc | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền lãi | Người dùng nhập | - | - | Luôn sửa được |
| Số tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản ngân hàng | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| Mã nội bộ | Người dùng nhập | - | - | Luôn sửa được |
| Use imported principal and interest | Người dùng nhập | - | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Mở từ nút Liên kết (Link) trên chứng từ. Người dùng cần chọn bản ghi Advice và Advice line trước khi thực hiện.

Các trường nhập và mặc định:
- Advice: Luôn bắt buộc.
- Advice line: Luôn bắt buộc.
- Allowed Payment Ids: Tự tính từ Advice line.
- Thanh toán: Luôn bắt buộc, mặc định điền khi đổi Advice line.

Kết quả:
Hệ thống cập nhật thông tin thanh toán vào Advice line và ghi nhận thông tin từ Advice line vào bản ghi Thanh toán. Hệ thống gửi thông báo liên kết thanh toán với ghi chú vào nhật ký của Advice.

> **Lưu ý:** Hệ thống không cho phép chọn Advice line đã được liên kết với một thanh toán khác.

> **Lưu ý:** Hệ thống không cho phép chọn thanh toán nếu thanh toán đó đã được liên kết với một ghi chú hoặc một Advice line khác.

Hành động này chỉ thực hiện được trên một bản ghi duy nhất. Việc hủy bỏ không được xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Thanh toán | "Payment %s is already linked to another advice line." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa dòng.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện thanh toán khoản vay, hệ thống tạo chứng từ Thanh toán.

Lưu ý:
> **Quan trọng:** Hệ thống tạo chứng từ Thanh toán dựa trên logic xử lý thanh toán khoản vay.

Trạng thái và điều kiện tạo chứng từ chưa xác định [?].
Bút toán Nợ/Có của chứng từ Thanh toán chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống.

Vai trò cụ thể làm được gì chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-187 | Trường Ngày lãi suất không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai giao diện. |
| HT-KT-188 | Trường Lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md#trường) | Giữ nguyên vì trường này không ảnh hưởng đến chức năng hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
