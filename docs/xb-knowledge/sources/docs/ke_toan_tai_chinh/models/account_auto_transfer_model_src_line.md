---
title: Tài khoản của Nguồn Mô hình kết tài khoản tự động
linh_vuc: Kế toán – Kết chuyển tự động
loai: chung_tu
model: account.auto.transfer.model.src.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Tài khoản của Nguồn Mô hình kết tài khoản tự động

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới tài khoản của nguồn mô hình và hệ thống tự động kết tài khoản.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Khi nào có thể thêm chứng từ?
Cách hỏi khác: Thêm chứng từ ở trạng thái nào?; Điều kiện tạo mới chứng từ?
Chứng từ được thêm khi ở trạng thái chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Hệ thống tự động điền gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo mới là gì?; Trình tự mặc định là bao nhiêu?
Hệ thống mặc định Trình tự là 10 và Kiểu tiền tố tài khoản là Mã tiền tố.
Xem mục Giá trị tự động điền.

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Người dùng thuộc nhóm Chỉ xem kế toán có quyền gì?
Cách hỏi khác: Nhóm Chỉ xem kế toán được làm gì?; Quyền của người dùng chỉ xem?
Người dùng thuộc nhóm Chỉ xem kế toán chỉ có quyền Đọc.
Xem mục Phân quyền.

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Người dùng thuộc nhóm Người dùng kế toán có quyền gì?
Cách hỏi khác: Nhóm Người dùng kế toán được làm gì?; Quyền của người dùng kế toán?
Người dùng thuộc nhóm Người dùng kế toán có quyền Đọc, Ghi, Tạo và Xóa.
Xem mục Phân quyền.

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Trường Trình tự mặc định là bao nhiêu?
Cách hỏi khác: giá trị mặc định của trình tự; trình tự mặc định là gì?
Trường Trình tự mặc định là 10 khi tạo mới.
Xem mục Giá trị tự động điền.

#### Tài khoản của Nguồn Mô hình kết tài khoản tự động: Trường Kiểu tiền tố tài khoản mặc định là gì?
Cách hỏi khác: kiểu tiền tố mặc định; giá trị mặc định của kiểu tiền tố?
Trường Kiểu tiền tố tài khoản mặc định là Mã tiền tố khi tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Để sử dụng chức năng này, thực hiện các bước cấu hình sau:

Danh mục cần khai báo:
Người dùng cần khai báo các danh mục sau trước khi sử dụng:
*   Mô hình kết chuyển tự động
*   Công ty

Tham số cần bật:
không có

Cách cấp số chứng từ:
không có

Đường dẫn menu:
không có

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới tài khoản của nguồn mô hình.
2. Hệ thống tự động kết tài khoản.

## Hướng dẫn thao tác

Chưa xác định [?] các bước thực hiện và các nút chức năng cho tác vụ này.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới và kết tài khoản tự động
1. Tạo mới tài khoản của nguồn mô hình.
2. Hệ thống tự động kết tài khoản.
3. Hệ thống tự điền các trường liên quan đến việc kết tài khoản [?].
4. Hệ thống sinh chứng từ [?].
5. Hệ thống ghi nhận bút toán Nợ/Có với tài khoản lấy từ trường cấu hình [?].

> **Lưu ý:** Các bước thực hiện và chứng từ phát sinh chưa được xác định từ dữ kiện cung cấp.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình tự | Sequence | - | Tùy chỉnh Xboss |
| Mô hình kết chuyển tự động | Auto Transfer Model Id | - | Tùy chỉnh Xboss |
| Công ty | Company Id | - | Tùy chỉnh Xboss |
| Tiền tố mã Tài khoản | Account Code Prefix | - | Tùy chỉnh Xboss |
| Kiểu tiền tố tài khoản | Account Prefix Type | - | Tùy chỉnh Xboss |
| Tài khoản | Accounts | - | Tùy chỉnh Xboss |
| Kiểu tài khoản | Account Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Mô hình kết chuyển tự động | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mô hình kết chuyển tự động | - | Luôn sửa được |
| Tiền tố mã Tài khoản | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kiểu tiền tố tài khoản | Người dùng nhập | mặc định Mã tiền tố | Luôn bắt buộc | Luôn sửa được |
| Tài khoản | Tự tính | tự tính từ Tiền tố mã Tài khoản, Kiểu tiền tố tài khoản, Công ty | - | Luôn sửa được |
| Kiểu tài khoản | Tự tính | tự tính từ Tiền tố mã Tài khoản, Kiểu tiền tố tài khoản, Công ty | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu tiền tố tài khoản:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mã tiền tố | - |
| Chính xác | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Kiểu tiền tố tài khoản: mặc định Mã tiền tố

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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài khoản của Nguồn Mô hình | Chưa xác định [?] | Chưa xác định [?] |
| Kết tài khoản tự động | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa chứng từ

Chứng từ được thêm khi ở trạng thái chưa xác định [?].

Xóa chứng từ

Chứng từ được xóa khi ở trạng thái chưa xác định [?].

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
| Show Full Accounting Features | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Người dùng thuộc nhóm Chỉ xem kế toán chỉ có quyền Đọc.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Các vai trò cụ thể:
- Người dùng kế toán: Có quyền Đọc, Ghi, Tạo, Xóa [Code].
- Chỉ xem kế toán: Chỉ có quyền Đọc [Code].
- Người dùng hệ thống: [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-115 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên. |
| HT-KT-116 | Trường Mô hình chuyển đổi tự động không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | cần hỏi khách |
| HT-KT-117 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lọc dữ liệu. |
| HT-KT-118 | Trường Mã tiền tố tài khoản không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập hoặc xem thông tin Mã tiền tố tài khoản trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và ràng buộc dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
