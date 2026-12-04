---
title: Thanh toán Giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.disbursement.payment
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Thanh toán Giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Thanh toán Giải ngân
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới và xác nhận thanh toán giải ngân
- [Trường và công thức chính](#công-thức-tính): Giá trị Khớp bằng tổng Giá trị Khớp của các khoản thanh toán giải ngân khớp với chứng từ này
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo chứng từ Thanh toán khi thực hiện thao tác trên chứng từ Thanh toán Giải ngân

## Hỏi đáp nhanh

#### Thanh toán Giải ngân: Làm thế nào để hủy chứng từ?
Cách hỏi khác: Cách hủy thanh toán giải ngân?
Chọn chứng từ cần hủy và nhấn nút chưa xác định [?].
Xem mục Hủy.

#### Thanh toán Giải ngân: Giá trị Khớp được tính toán như thế nào?
Cách hỏi khác: Công thức tính Giá trị Khớp?
Giá trị Khớp bằng tổng Giá trị Khớp của các khoản thanh toán giải ngân khớp với chứng từ này. Nếu không có khoản thanh toán giải ngân nào khớp, Giá trị Khớp bằng 0.0.
Ví dụ: Nếu chứng từ có các khoản thanh toán giải ngân khớp với các Giá trị Khớp sau:
* Khoản 1: 100.000
* Khoản 2: 200.000
Giá trị Khớp của chứng từ là 300.000.
Xem mục Công thức tính.

#### Thanh toán Giải ngân: Hệ thống có tự động tạo chứng từ Thanh toán không?
Cách hỏi khác: Liên kết với chứng từ Thanh toán?
Hệ thống thực hiện tạo chứng từ Thanh toán khi thực hiện các thao tác trên chứng từ Thanh toán Giải ngân.
Xem mục Liên kết phân hệ khác.

#### Thanh toán Giải ngân: Giá trị Khớp có được tự động điền không?
Cách hỏi khác: Trường Giá trị Khớp có tự động cập nhật?
Giá trị Khớp được tự động điền khi lưu chứng từ.
Xem mục Giá trị tự động điền.

#### Thanh toán Giải ngân: Ai có quyền xem và chỉnh sửa chứng từ này?
Cách hỏi khác: Phân quyền thanh toán giải ngân; Ai được quyền sửa thanh toán giải ngân
Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi thanh toán giải ngân. Người dùng thuộc nhóm Kế toán có quyền xem bản ghi thanh toán giải ngân.
Xem mục Phân quyền.

#### Thanh toán Giải ngân: Hệ thống có tự động tạo chứng từ Thanh toán không?
Cách hỏi khác: Liên kết với chứng từ Thanh toán; Tạo chứng từ Thanh toán tự động
Hệ thống thực hiện tạo chứng từ Thanh toán khi thực hiện các thao tác trên chứng từ Thanh toán Giải ngân.
Xem mục Liên kết phân hệ khác.

#### Thanh toán Giải ngân: Trường Giá trị Khớp có tự động điền không?
Cách hỏi khác: Giá trị Khớp tự động lấy từ đâu; Trường Giá trị Khớp tự điền
Giá trị Khớp được tự động điền khi lưu chứng từ.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới thanh toán giải ngân.
- Xác nhận thanh toán giải ngân.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Thanh toán Giải ngân không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Chọn chức năng chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ Thanh toán Giải ngân với các thông tin đã nhập.

### Xác nhận
1. Chọn chứng từ cần xác nhận.
2. Nhấn nút chưa xác định [?].
Kết quả: Chứng từ chuyển sang trạng thái đã xác nhận.

### Hủy
1. Chọn chứng từ cần hủy.
2. Nhấn nút chưa xác định [?].
Kết quả: Chứng từ chuyển sang trạng thái đã hủy.

## Kịch bản minh họa

Người dùng tạo mới chứng từ Thanh toán Giải ngân với các thông tin cơ bản. Hệ thống tự động tính toán Giá trị Khớp dựa trên các khoản thanh toán giải ngân khớp với chứng từ này.

Ví dụ minh họa:
*   Khoản 1: 100.000
*   Khoản 2: 200.000
*   Giá trị Khớp của chứng từ là 300.000.

Khi người dùng thực hiện Xác nhận thanh toán giải ngân, hệ thống thực hiện tạo chứng từ Thanh toán.

Bút toán và dữ liệu liên kết:
Chưa xác định [?].

> **Lưu ý:** Quy tắc làm tròn, ngày tính toán và tỷ giá của Giá trị Khớp chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giá trị Khớp | Matched Amount | Giá trị Khớp dùng để ghi nhận số tiền khớp với khoản thanh toán. | Tùy chỉnh Xboss |
| Khớp khoản thanh toán Giải ngân cho vay | Loan Lend Disbursement Payment Match Ids | Khớp khoản thanh toán Giải ngân cho vay dùng để quản lý danh sách các khoản thanh toán khớp. | Tùy chỉnh Xboss |
| Khớp thanh toán giải ngân vay | Loan Borrow Disbursement Payment Match Ids | Khớp thanh toán giải ngân vay dùng để quản lý danh sách các khoản thanh toán khớp. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty dùng để xác định đơn vị quản lý giao dịch. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giá trị Khớp | Tự tính | tự tính từ Payment type (có lưu) | - | Luôn sửa được |
| Khớp khoản thanh toán Giải ngân cho vay | Người dùng nhập | - | - | Luôn sửa được |
| Khớp thanh toán giải ngân vay | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giá trị Khớp

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị Khớp
Công thức: Giá trị Khớp = Tổng Giá trị Khớp của các khoản thanh toán giải ngân khớp với chứng từ này.
*   Làm tròn: Không có thông tin về quy tắc làm tròn [?].
*   Ngày: Không có thông tin về ngày tính toán [?].
*   Tỷ giá: Không có thông tin về tỷ giá [?].
*   Trường hợp biên: Nếu không có khoản thanh toán giải ngân nào khớp, Giá trị Khớp bằng 0.0.

Ví dụ minh họa
Giả sử chứng từ có các khoản thanh toán giải ngân khớp với các Giá trị Khớp sau:
*   Khoản 1: 100.000
*   Khoản 2: 200.000
Giá trị Khớp của chứng từ là 300.000.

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

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên chứng từ Thanh toán Giải ngân, hệ thống thực hiện tạo chứng từ Thanh toán.

Trạng thái và điều kiện:
Chưa xác định [?].

Bút toán và dữ liệu liên kết:
Chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi thanh toán giải ngân. Người dùng thuộc nhóm Kế toán có quyền xem bản ghi thanh toán giải ngân.

Quy tắc lọc bản ghi áp dụng cho mọi người và đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn vì hệ thống có trường công ty và quy tắc lọc theo công ty. Các quyền truy cập được gộp theo nhóm: người dùng có quyền nếu thuộc ít nhất một nhóm có quyền hoặc có quyền qua kế thừa nhóm.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Khớp khoản thanh toán Giải ngân cho vay | Danh sách dòng con của chứng từ | Khớp khoản thanh toán Giản ngân Cho Vay |
| Khớp thanh toán giải ngân vay | Danh sách dòng con của chứng từ | Khớp thanh toán giải ngân vay |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-157 | Trường Công ty không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_disbursement_payment.md#trường) | Giữ nguyên vì trường này được dùng để lưu trữ dữ liệu và phục vụ tính toán nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_disbursement_payment.md](../../_tech/ke_toan_tai_chinh/loan_disbursement_payment.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
