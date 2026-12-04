---
title: Phạm vi áp dụng của Kế hoạch Phân tích
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.analytic.applicability
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Phạm vi áp dụng của Kế hoạch Phân tích

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch Phân tích
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thiết lập phạm vi áp dụng và thực hiện các bước nghiệp vụ liên quan
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phạm vi áp dụng của Kế hoạch Phân tích: Hệ thống tự động điền thông tin gì khi tạo mới:
Cách hỏi khác: Khi tạo mới hệ thống điền gì; thông tin tự động điền
Hệ thống tự động điền trường Công ty lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Phạm vi áp dụng của Kế hoạch Phân tích: Công ty: trường này tự động lấy từ đâu
Cách hỏi khác: trường công ty tự điền thế nào, công ty lấy từ đâu
Hệ thống tự động tính toán trường Công ty khi tạo mới chứng từ.
Xem mục Giá trị tự động điền.

#### Phạm vi áp dụng của Kế hoạch Phân tích: Phân quyền: ai có quyền thực hiện các thao tác trên Kế hoạch Phân tích
Cách hỏi khác: quyền truy cập kế hoạch phân tích, ai được làm
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng cần thuộc ít nhất một nhóm có quyền để thực hiện các thao tác.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

không có

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Thiết lập phạm vi áp dụng của Kế hoạch Phân tích.
2. Thực hiện các bước nghiệp vụ liên quan đến Kế hoạch Phân tích.

## Hướng dẫn thao tác

Chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thiết lập phạm vi áp dụng của Kế hoạch Phân tích

Người dùng thực hiện thiết lập phạm vi áp dụng cho Kế hoạch Phân tích. Hệ thống cho phép thực hiện các bước nghiệp vụ liên quan đến Kế hoạch Phân tích sau khi thiết lập.

Các bước thực hiện:
1. Thiết lập phạm vi áp dụng của Kế hoạch Phân tích.
2. Thực hiện các bước nghiệp vụ liên quan đến Kế hoạch Phân tích.

Trạng thái hệ thống:
- Chứng từ không có trường trạng thái.

Các trường hệ thống tự điền:
- Chưa xác định [?].

Chứng từ được sinh:
- Chưa xác định [?].

Bút toán Nợ/Có:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Miền | Domain | - | Chuẩn bị ghi đè |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Miền | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Miền:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thông tin khác | - |
| Material Plan | - |
| Material Purchase Requisition | - |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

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

- Thêm/Sửa: Chưa xác định [?].
- Xóa: Chưa xác định [?].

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
| analytic accounting | có | có | có | có |
| Show Full Accounting Features | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thuộc ít nhất một nhóm có quyền để thực hiện các thao tác. Hệ thống kiểm tra quyền dựa trên trường công ty và quy tắc lọc công ty hiện có. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền khi cần thiết. Vai trò cụ thể của người dùng phụ thuộc vào các nhóm được gán [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_analytic_applicability.md](../../_tech/ke_toan_tai_chinh/account_analytic_applicability.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
