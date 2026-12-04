---
title: Thanh toán hoàn gốc khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.refund.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thanh toán hoàn gốc khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ thanh toán hoàn gốc khoản vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo chứng từ thanh toán hoàn gốc khoản vay và nhấn nút Validate để xác nhận thanh toán
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Validate xác định đơn vị kinh doanh và trung tâm chi phí để tạo chứng từ Thanh toán hoàn gốc khoản vay mới
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi thanh toán cho các khoản hoàn tiền thuộc nhiều công ty hoặc nhiều đối tác hoặc nhiều loại tiền tệ khác nhau
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo chứng từ Thanh toán hoàn gốc Khoản vay và thực hiện khớp nối các khoản hoàn trả

## Hỏi đáp nhanh

#### Thanh toán hoàn gốc khoản vay: tại sao không lưu được Danh sách hoàn tiền?
Cách hỏi khác: lỗi không cho thanh toán cho nhiều công ty cùng lúc; tại sao báo lỗi khi lưu Danh sách hoàn tiền
Hệ thống báo lỗi "You may not make payment for refunds to multiple companies at once" khi người dùng cố gắng thực hiện thanh toán cho các khoản hoàn tiền thuộc nhiều công ty cùng lúc. Người dùng cần chọn các khoản hoàn tiền thuộc cùng một công ty. Xem mục Quy tắc chặn.

#### Thanh toán hoàn gốc khoản vay: hệ thống tự động tạo chứng từ gì?
Cách hỏi khác: khi thanh toán hoàn gốc có tạo chứng từ gì không; hệ thống tự động tạo chứng từ gì khi thực hiện thanh toán
Hệ thống tự động tạo chứng từ Thanh toán Hoàn gốc Khoản vay. Hệ thống thực hiện khớp nối các khoản hoàn trả với chứng từ vừa tạo. Xem mục Liên kết phân hệ khác.

#### Thanh toán hoàn gốc khoản vay: Hệ thống thực hiện ghi sổ khi nào?
Cách hỏi khác: Điều kiện để ghi sổ là gì?; Khi nào hệ thống tự động ghi sổ?
Hệ thống thực hiện ghi sổ nếu chứng từ mới có trạng thái Đã khớp.
Xem mục Validate.

#### Thanh toán hoàn gốc khoản vay: Hệ thống có tạo chứng từ gì khi thực hiện thanh toán?
Cách hỏi khác: Thanh toán hoàn gốc khoản vay tạo ra chứng từ gì?; Quy trình tạo chứng từ?
Hệ thống tự động tạo chứng từ Thanh toán Hoàn gốc Khoản vay. Hệ thống thực hiện khớp nối các khoản hoàn trả với chứng từ vừa tạo.
Xem mục Liên kết phân hệ khác.

#### Thanh toán hoàn gốc khoản vay: Hệ thống có cho phép hoàn tác sau khi Validate không?
Cách hỏi khác: Có thể hoàn tác sau khi bấm Validate không?; Sau khi Validate có quay lại được không?
Không hoàn tác được.
Xem mục Validate.

#### Thanh toán hoàn gốc khoản vay: Hệ thống báo lỗi gì khi chọn nhiều công ty?
Cách hỏi khác: Lỗi khi chọn nhiều công ty là gì?; Tại sao không cho thanh toán cho nhiều công ty?
Hệ thống báo "You may not make payment for refunds to multiple companies at once" (Bạn không được thực hiện thanh toán cho các khoản hoàn tiền thuộc nhiều công ty cùng lúc). Người dùng cần chọn các khoản hoàn tiền thuộc cùng một công ty.
Xem mục Quy tắc chặn.

#### Thanh toán hoàn gốc khoản vay: Hệ thống có cho phép thanh toán vượt quá số dư không?
Cách hỏi khác: Lỗi khi thanh toán vượt quá số dư là gì?; Tại sao không cho thanh toán lớn hơn số dư?
Hệ thống báo "Payment Amount should not be greater than the total remaining amount of the selected refund(s)".
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Tạo chứng từ thanh toán hoàn gốc khoản vay.
2. Nhấn nút Validate để xác nhận thanh toán.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

> **Lưu ý:** Hệ thống chưa xác định [?] các bước chuyển đổi trạng thái hoặc điều kiện đi kèm cho nút **Validate**.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới thanh toán hoàn gốc khoản vay

1. Chọn nút Validate.
2. Hệ thống hiển thị thông báo hoặc chuyển trạng thái sau khi nhấn nút. [?]

Kết quả: Chứng từ được tạo mới và chuyển sang trạng thái sau khi xác nhận.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Thanh toán hoàn gốc khoản vay

Khi thực hiện thanh toán hoàn gốc khoản vay, hệ thống tự động tạo chứng từ Thanh toán Hoàn gốc Khoản vay. Hệ thống thực hiện khớp nối các khoản hoàn trả với chứng từ vừa tạo. Nếu chứng từ mới có trạng thái Đã khớp, hệ thống thực hiện ghi sổ.

### Kịch bản minh họa đầu cuối

#### Thanh toán hoàn gốc khoản vay đơn lẻ
1. Người dùng tạo chứng từ Thanh toán hoàn gốc khoản vay.
2. Người dùng nhấn nút Validate.
3. Hệ thống xác định đơn vị kinh doanh và trung tâm chi phí từ danh sách các khoản hoàn gốc.
4. Hệ thống tạo chứng từ Thanh toán hoàn gốc khoản vay mới với dữ liệu chuẩn bị từ các khoản hoàn gốc.
5. Hệ thống thực hiện khớp nối các khoản hoàn gốc với chứng từ thanh toán vừa tạo.
6. Hệ thống ghi sổ chứng từ nếu chứng từ mới ở trạng thái Đã khớp.

Số liệu minh họa:
- Số tiền hoàn gốc: 100.000.000 VNĐ.
- Chứng từ được sinh: Chứng từ Thanh toán Hoàn gốc Khoản vay với số tiền 100.000.000 VNĐ.
- Bút toán: Ghi sổ theo trường cấu hình.

Chưa xác định [?] các bút toán Nợ/Có cụ thể và các tác động đến phân hệ kế toán, kho, dự án hoặc lương từ dữ kiện được cung cấp.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company Id | Chọn công ty quản lý dữ liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Tự tính | tự tính (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Validate | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Validate
- Kích hoạt: nút Validate trên Thanh toán hoàn gốc khoản vay
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định đơn vị kinh doanh từ danh sách các khoản hoàn gốc.
  2. Hệ thống xác định trung tâm chi phí từ danh sách các khoản hoàn gốc.
  3. Hệ thống tạo chứng từ Thanh toán hoàn gốc khoản vay mới với dữ liệu chuẩn bị từ các khoản hoàn gốc.
  4. Hệ thống thực hiện khớp nối các khoản hoàn gốc với chứng từ thanh toán vừa tạo.
  5. Nếu chứng từ thanh toán mới ở trạng thái đã khớp, hệ thống thực hiện ghi sổ chứng từ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chứng từ Thanh toán hoàn gốc khoản vay được sinh ra; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Công thức tính: không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| khi người dùng lưu thay đổi Danh sách hoàn tiền | "You may not make payment for refunds to multiple companies at once" (Bạn không được thực hiện thanh toán cho các khoản hoàn tiền thuộc nhiều công ty cùng lúc) | Chọn các khoản hoàn tiền thuộc cùng một công ty |
| Lưu thay đổi Refund ids | "The payment is for the company '%s' while the matched refund(s) belongs to another company (%s)" | [?] |
| Lưu thay đổi Refund ids | "You may not make payment for the refunds that concerning multiple partners" | [?] |
| Lưu thay đổi Refund ids | "You may not make payment for the refunds that are in different currencies at once" | [?] |
| Lưu thay đổi Refund ids, Amount | "Payment Amount should not be greater than the total remaining amount of the selected refund(s)" | [?] |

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

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện thanh toán hoàn gốc khoản vay, hệ thống tự động tạo chứng từ Thanh toán Hoàn gốc Khoản vay.

Hệ thống thực hiện khớp nối các khoản hoàn trả với chứng từ vừa tạo. Nếu chứng từ mới có trạng thái Đã khớp, hệ thống thực hiện ghi sổ.

Chưa xác định [?] các bút toán Nợ/Có cụ thể và các tác động đến phân hệ kế toán, kho, dự án hoặc lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-105 | Trường Công ty không hiển thị trên giao diện nhưng được sử dụng để kiểm tra tính hợp lệ của dữ liệu. | Hục hệ thống vẫn thực hiện kiểm tra ràng buộc dữ liệu, việc thiếu hiển thị không ảnh hiện thị đến tính toàn vẹn của dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_refund_payment_wizard.md#trường) | Giất giữ nguyên vì trường này là trường tính toán và kiểm tra ràng buộc. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_refund_payment_wizard.md](../../_tech/ke_toan_tai_chinh/abstract_loan_refund_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
