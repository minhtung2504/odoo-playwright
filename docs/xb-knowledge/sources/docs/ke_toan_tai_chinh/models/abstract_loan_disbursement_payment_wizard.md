---
title: Thanh toán giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.disbursement.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thanh toán giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thanh toán giải ngân là chứng từ dùng để xác nhận thanh toán cho các khoản vay.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo và lưu bản ghi Thanh toán giải ngân rồi nhấn nút Validate để xác nhận thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Validate xác định đơn vị kinh doanh và trung tâm chi phí rồi tạo chứng từ mới và thực hiện khớp nối.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi thanh toán cho nhiều công ty, nhiều đối tác, nhiều loại tiền tệ hoặc số tiền lớn hơn số dư.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo chứng từ Thanh toán Giải ngân và thực hiện khớp toán khi trạng thái là Đã khớp.

## Hỏi đáp nhanh

#### Thanh toán giải ngân: Tại sao hệ thống báo lỗi khi số tiền thanh toán lớn hơn số dư còn lại của các khoản vay?
Cách hỏi khác: Lỗi số tiền thanh toán lớn; Tại sao không cho thanh toán vượt quá số dư?
Hệ thống báo lỗi nếu số tiền thanh toán lớn hơn tổng số tiền còn lại của các giải ngân được chọn. Xem mục Quy tắc chặn.

#### Thanh toán giải ngân: Bấm nút Validate thì hệ thống thực hiện những gì?
Cách hỏi khác: Nút Validate làm gì?; Quy trình bấm Validate.
Hệ thống xác định đơn vị kinh doanh và trung tâm chi phí, kiểm tra sự tồn tại của các dòng giải ngân, sau đó tạo chứng từ Thanh toán giải ngân mới và thực hiện khớp nối. Nếu chứng từ mới có trạng thái Đã khớp, hệ thống sẽ thực hiện ghi sổ. Xem mục Nút bấm và chức năng.

#### Thanh toán giải ngân: Tại sao không thể bấm nút Validate khi không có khoản vay nào để giải ngân?
Cách hỏi khác: Lỗi không có khoản vay; Tại sao không bấm được Validate?
Hệ thống báo lỗi "Unable to disburse. Because there are no more loans to disburse" nếu không có dữ liệu tại các dòng giải ngân. Xem mục Nút bấm và chức năng.

#### Thanh toán giải ngân: Hệ thống có tự động điền trường nào khi tạo mới không?
Cách hỏi khác: Trường tự động điền; Tự động điền khi tạo mới.
Hệ thống tự điền trường Trung tâm chi phí khi tạo mới. Xem mục Giá trị tự động điền.

#### Thanh toán giải ngân: Hệ thống tự động điền trường nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?; Khi tạo mới có trường nào tự điền không?
Trường Trung tâm chi phí (Cost Center) tự điền lúc tạo mới. Xem mục Giá trị tự động điền.

#### Thanh toán giải ngân: Hệ thống lấy đơn vị kinh doanh và trung tâm chi phí từ đâu?
Cách hỏi khác: Đơn vị kinh doanh lấy từ đâu?; Trung tâm chi phí lấy từ đâu?
Hệ thống xác định đơn vị kinh doanh từ danh sách khoản vay và xác định trung tâm chi phí từ chứng từ để áp dụng vào chứng từ. Xem mục Nút bấm và chức năng.

#### Thanh toán giải ngân: Hệ thống có ghi sổ cho chứng từ thanh toán không?
Cách hỏi khác: Chứng từ thanh toán có được ghi sổ không?; Làm sao để ghi sổ cho chứng từ thanh toán?
Hệ thống thực hiện khớp toán và thực hiện ghi sổ cho chứng từ nếu trạng thái của chứng từ là Đã khớp. Bút toán Nợ/Có được ghi dựa trên cấu hình của trường tương ứng. Xem mục Liên kết với Kế toán.

#### Thanh toán giải ngân: Hệ thống kiểm tra điều kiện gì trước khi bấm Validate?
Cách hỏi khác: Điều kiện để bấm Validate là gì?; Cần kiểm tra gì trước khi giải ngân?
Hệ thống kiểm tra xem có dữ liệu tại các dòng giải ngân hay không. Nếu thiếu hệ thống báo lỗi "Unable to disburse. Because there are no more loans to disburse". Xem mục Nút bấm và chức năng.

#### Thanh toán giải ngân: Hệ thống báo lỗi gì khi thanh toán cho nhiều công ty cùng lúc?
Cách hỏi khác: Thanh toán cho nhiều công ty cùng lúc thì sao?; Lỗi khi thanh toán cho nhiều công ty?
Hệ thống báo lỗi "You may not make payment for disbursements to multiple companies at once". Xem mục Quy tắc chặn.

#### Thanh toán giải ngân: Hệ thống có cho phép thanh toán cho các giải ngân có loại tiền tệ khác nhau không?
Cách hỏi khác: Thanh toán cho các loại tiền tệ khác nhau được không?; Lỗi khi thanh toán nhiều loại tiền tệ?
Hệ thống báo lỗi "You may not make payment for the disbursements that are in different currencies at once". Xem mục Quy tắc chặn.

#### Thanh toán giải ngân: Hệ thống kiểm tra số tiền thanh toán như thế nào?
Cách hỏi khác: Kiểm tra số tiền thanh toán thế nào?; Giới hạn số tiền thanh toán là gì?
Hệ thống kiểm tra xem Số tiền thanh toán có lớn hơn tổng số tiền còn lại của các giải ngân được chọn hay không. Nếu lớn hơn hệ thống báo lỗi "Payment Amount should not be greater than the total remaining amount of the selected disbursement(s)". Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
* Công ty
* Cost Center
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Thanh toán giải ngân không có trường trạng thái.

### Quy trình thực hiện
1. Tạo và lưu bản ghi Thanh toán giải ngân.
2. Nhấn nút Validate để xác nhận thanh toán.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| - | - | - | - | - |
| - | - | - | - | - |

## Hướng dẫn thao tác

1. Chọn nút Validate.
2. Hệ thống hiển thị thông báo xác nhận sau khi thực hiện.

Kết quả: Thanh toán giải ngân được tạo mới và chuyển sang trạng thái đã xác nhận.

## Kịch bản minh họa

Người dùng tạo bản ghi Thanh toán giải ngân với các dòng giải ngân từ danh sách khoản vay. Hệ thống tự động lấy dữ liệu thanh toán từ các dòng giải ngân này.

Người dùng nhấn nút Validate. Hệ thống thực hiện các bước sau:
1. Xác định đơn vị kinh doanh từ các dòng giải ngân và thiết lập ngữ cảnh đơn vị kinh doanh [Code].
2. Xác định trung tâm chi phí từ trường Trung tâm chi phí và thiết lập ngữ cảnh trung tâm chi phí [Code].
3. Kiểm tra sự tồn tại của các dòng giải ngân.
4. Tạo chứng từ Thanh toán giải ngân mới với dữ liệu chuẩn bị từ các dòng giải ngân [Code].
5. Thực hiện khớp nối các chứng từ thanh toán với các dòng giải ngân [Code].
6. Vì chứng từ thanh toán mới có trạng thái Đã khớp, hệ thống thực hiện ghi sổ chứng từ [Code].

Số liệu minh họa:
- Số tiền giải ngân: 100.000.000 VNĐ.
- Chứng từ được sinh: Chứng từ Thanh toán giải ngân ở trạng thái Đã ghi sổ.
- Bút toán Nợ/Có: Ghi dựa trên cấu hình của các trường tương ứng.

> **Lưu ý:** Hệ thống yêu cầu phải có danh sách khoản vay để thực hiện giải ngân. Nếu không có khoản vay nào để giải ngân, hệ thống sẽ báo lỗi.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Cost Center | Cost Center | Chọn trung tâm chi phí. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cost Center | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Cost Center: tự điền lúc tạo mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Validate | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Validate
- Kích hoạt: nút Validate trên Thanh toán giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: có dữ liệu tại các dòng giải ngân. Thiếu thì hệ thống báo "Unable to disburse. Because there are no more loans to disburse"
- Các bước xử lý:
  1. Hệ thống xác định đơn vị kinh doanh từ các dòng giải ngân và thiết lập ngữ cảnh đơn vị kinh doanh [Code]
  2. Hệ thống xác định trung tâm chi phí từ trường Trung tâm chi phí và thiết lập ngữ cảnh trung tâm chi phí [Code]
  3. Hệ thống kiểm tra sự tồn tại của các dòng giải ngân
  4. Hệ thống tạo chứng từ Thanh toán giải ngân mới với dữ liệu chuẩn bị từ các dòng giải ngân [Code]
  5. Hệ thống thực hiện khớp nối các chứng từ thanh toán với các dòng giải ngân [Code]
  6. Nếu chứng từ thanh toán mới có trạng thái Đã khớp, hệ thống thực hiện ghi sổ chứng từ [Code]
- Dữ liệu tự lấy: dữ liệu thanh toán lấy từ các dòng giải ngân
- Kết quả: sinh chứng từ Thanh toán giải ngân ở trạng thái Đã ghi sổ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Disbursement ids | "You may not make payment for disbursements to multiple companies at once" | [?] |
| Lưu thay đổi Disbursement ids | "The payment is for the company '%s' while the matched disbursement(s) belongs to another company (%s)" | [?] |
| Lưu thay đổi Disbursement ids | "You may not make payment for the disbursements that concerning multiple partners" | [?] |
| Lưu thay đổi Disbursement ids | "You may not make payment for the disbursements that are in different currencies at once" | [?] |
| Lưu thay đổi Disbursement ids, Amount | "Payment Amount should not be greater than the total remaining amount of the selected disbursement(s)" | [?] |
| Bấm nút Validate | "Unable to disburse. Because there are no more loans to disburse" | [?] |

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

> **Lưu ý:** Hệ thống kiểm tra và thông báo lỗi khi thực hiện thanh toán giải ngân nếu phát hiện các trường hợp sau:
> - Thanh toán cho nhiều công ty cùng lúc.
> - Thanh toán cho công ty khác với công ty sở hữu giải ngân.
> - Thanh toán cho các giải ngân thuộc nhiều đối tác khác nhau.
> - Thanh toán cho các giải ngân có loại tiền tệ khác nhau.
> - Số tiền thanh toán lớn hơn tổng số tiền còn lại của các giải ngân được chọn.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Khi thực hiện hành động trên chứng từ Thanh toán Giải ngân, hệ thống thực hiện các liên kết sau:

### Liên kết với Kế toán
Khi thực hiện hành động thanh toán giải ngân, hệ thống tự động tạo chứng từ Thanh toán Giải ngân.
Hệ thống thực hiện khớp toán và thực hiện ghi sổ cho chứng từ này nếu trạng thái của chứng từ là Đã khớp.
Bút toán Nợ/Có được ghi dựa trên cấu hình của trường tương ứng.

### Liên kết với Dự án
Hệ thống xác định đơn vị kinh doanh từ danh sách khoản vay để áp dụng vào chứng từ.
Hệ thống xác định trung tâm chi phí từ chứng từ để áp dụng vào chứng từ.

> **Lưu ý:** Hệ thống yêu cầu phải có danh sách khoản vay để thực hiện giải ngân. Nếu không có khoản vay nào để giải ngân, hệ thống sẽ báo lỗi.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-098 | Trường Công ty không hiển thị trên giao diện nhưng được sử dụng để kiểm tra tính hợp lệ của dữ liệu. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement_payment_wizard.md#trường) | Giữ nguyên vì trường này là biến trung gian để thực hiện các ràng buộc kiểm tra dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_disbursement_payment_wizard.md](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
