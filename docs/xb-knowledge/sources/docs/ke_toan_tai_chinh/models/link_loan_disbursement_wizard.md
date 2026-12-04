---
title: Gắn giải ngân đã có
linh_vuc: Kế toán – Cầu nối duyệt vay
loai: wizard
model: link.loan.disbursement.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Gắn giải ngân đã có

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Gắn giải ngân đã có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhấn nút Add để tạo mới hoặc bổ sung thông tin cho Gắn giải ngân đã có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Add thực hiện liên kết giải ngân hiện tại với dòng phân bổ tương ứng
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Gắn giải ngân đã có: Tại sao không thể sửa thủ công trường Allocation Line Id?
Cách hỏi khác: -
Hệ thống không cho phép chỉnh sửa thủ công trường này.
Xem mục Sửa và xóa theo trạng thái.

#### Gắn giải ngân đã có: Tại sao không thể sửa thủ công trường Khế ước nhận nợ?
Cách hỏi khác: -
Hệ thống không cho phép chỉnh sửa thủ công vì trường này tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái.

#### Gắn giải ngân đã có: Tại sao trường Người thụ hưởng bị khóa?
Cách hỏi khác: -
Trường này bị khóa khi luôn khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái.

#### Làm thế nào để tạo mới hoặc bổ sung thông tin cho Gắn giải ngân đã có?
Cách hỏi khác: -
Nhấn nút Add để tạo mới hoặc bổ sung thông tin.
Xem mục Quy trình.

#### Gắn giải ngân đã có: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Ai được phép làm; Phân quyền cho chức năng này
Người dùng thuộc nhóm Người dùng khoản vay được cấp quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến Giải ngân khoản vay. Xem mục Phân quyền.

#### Gắn giải ngân đã có: Trường Allocation Line Id có cho phép chỉnh sửa không?
Cách hỏi khác: Sửa Allocation Line Id; Có sửa được Allocation Line Id không?
Không cho phép chỉnh sửa thủ công. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Các danh mục cần khai báo trước:
* Giải ngân
* Khế ước nhận nợ
* Người thụ hưởng
* Allocation Line Id

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng:

1. Nhấn nút Add để tạo mới hoặc bổ sung thông tin cho Gắn giải ngân đã có.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Gắn giải ngân đã có

1. Nhấn nút Add.
2. Nhập thông tin vào trường Allocation Line Id.
3. Nhập thông tin vào trường Giải ngân.
4. Lưu chứng từ.

Kết quả: Hệ thống lưu thông tin giải ngân vào chứng từ.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản bổ sung thông tin gắn giải ngân

Kịch bản này mô tả việc bổ sung thông tin cho một bản ghi Gắn giải ngân đã tồn tại thông qua nút Add.

1. Người dùng nhấn nút Add trên bản ghi Gắn giải ngân đã có.
2. Hệ thống thực hiện liên kết giải ngân hiện tại với dòng phân bổ tương ứng.
3. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Giải ngân hiện tại: 100.000.000 VNĐ
- Dòng phân bổ tương ứng: 100.000.000 VNĐ
- Bút toán:
    - Nợ: Tài khoản lấy từ trường cấu hình
    - Có: Tài khoản lấy từ trường cấu hình

Trạng thái hệ thống:
- Chứng từ không có trường trạng thái.
- Các bước xử lý sau khi nhấn nút Add chưa xác định [?].
- Dữ liệu tự lấy khi thực hiện liên kết chưa xác định [?].
- Kết quả sau khi thực hiện chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Allocation Line Id | Allocation Line Id | - | Tùy chỉnh Xboss |
| Khế ước nhận nợ | Loan Note Id | - | Tùy chỉnh Xboss |
| Người thụ hưởng | Payee | - | Tùy chỉnh Xboss |
| Giải ngân | Disbursement | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Allocation Line Id | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Khế ước nhận nợ | Tự lấy | lấy từ Allocation Line Id | - | Không sửa tay (tự tính hoặc tự lấy) |
| Người thụ hưởng | Tự tính | tự tính từ Allocation Line Id | - | Khóa khi luôn khóa trên một số màn hình |
| Giải ngân | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Add | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Add
- Kích hoạt: nút Add trên Gắn giải ngân đã có
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện liên kết giải ngân hiện tại với dòng phân bổ tương ứng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Allocation Line Id | - | Không sửa tay |
| Khế ước nhận nợ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Người thụ hưởng | - | Khóa khi luôn khóa trên một số màn hiện |

Chi tiết điều kiện chỉnh sửa và xóa

*   Chỉnh sửa:
    *   Allocation Line Id: Không cho phép chỉnh sửa thủ công.
    *   Khế ước nhận nợ: Không cho phép chỉnh sửa thủ công (hệ thống tự tính hoặc tự lấy).
    *   Người thụ hưởng: Bị khóa khi luôn khóa trên một số màn hình.
*   Xóa:
    *   Chưa xác định [?].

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
| loan user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng khoản vay được cấp quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến Giải ngân khoản vay.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền trong các trường hợp đặc biệt. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/link_loan_disbursement_wizard.md](../../_tech/ke_toan_tai_chinh/link_loan_disbursement_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
