---
title: Phân tích Vay/Cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.report
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Phân tích Vay/Cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Phân tích Vay/Cho vay dùng để xem báo cáo và phân tích khoản vay.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo sang Xác nhận hoặc Huỷ; Xác nhận sang Đã thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân tích Vay/Cho vay: Có thể thêm mới dữ liệu khi trạng thái là Xác nhận không?
Cách hỏi khác: Cho phép thêm mới khi nào?
Hệ thống chỉ cho phép thêm mới khi trạng trạng thái là Dự thảo. Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Vay/Cho vay: Làm thế nào để tạo mới một bản ghi phân tích vay?
Cách hỏi khác: Cách tạo mới; Các bước tạo mới
Truy cập menu Loan Analysis, thực hiện tạo mới chứng từ và nhập các thông tin bắt buộc trước khi lưu. Xem mục Tạo mới.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Reporting ‣ Loan ‣ Loan Analysis để xem báo cáo và phân tích khoản vay.

Các danh mục cần khai báo trước gồm:
*   Đối tác
*   Công ty

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Dự thảo -> Xác nhận -> Đã thanh toán / Huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Xác nhận | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Xác nhận | Đã thanh toán | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Dự thảo | Huỷ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Loan Analysis.
2. Thực hiện tạo mới chứng từ.
3. Nhập các thông tin bắt buộc.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Phân tích Vay/Cho vay với các thông tin đã nhập.

## Kịch bản minh họa

Dựa trên dữ kiện hiện có, quy trình xử lý hồ sơ gồm các trạng thái: Dự thảo, Xác nhận, Đã thanh toán và Huỷ.

#### Kịch bản 1: Hồ sơ được phê duyệt và thanh toán

1. Tạo hồ sơ mới ở trạng thái Dự thảo.
2. Chuyển trạng thái sang Xác nhận. Các bước thực hiện và điều kiện chuyển đổi chưa xác định [?].
3. Chuyển trạng thái sang Đã thanh toán. Các bước thực hiện và điều kiện chuyển đổi chưa xác định [?].

Số liệu minh họa:
- Số tiền vay: 100.000.000 VNĐ.
- Thời hạn vay: 12 tháng.

Chứng từ và bút toán:
- Hệ thống chưa xác định [?] chứng từ được sinh và các bút toán Nợ/Có tương ứng.

#### Kịch bản 2: Hồ sơ bị hủy

1. Tạo hồ sơ mới ở trạng thái Dự thảo.
2. Chuyển trạng thái sang Huỷ. Các bước thực hiện và điều kiện chuyển đổi chưa xác định [?].

Số liệu minh họa:
- Số tiền vay: 50.000.000 VNĐ.

Chứng từ và bút toán:
- Hệ thống chưa xác định [?] chứng từ được sinh và các bút toán Nợ/Có tương ứng.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tham chiếu | Ref. | Dùng để định danh và quản lý hồ sơ. | Tùy chỉnh Xboss |
| Hợp đồng | Contract | Dùng để định danh hợp đồng. | Tùy chỉnh Xboss |
| Tình trạng | Status | Hiển thị trạng thái hiện tại của hồ sơ. | Tùy chỉnh Xboss |
| Ngày | Date | Dùng để ghi nhận ngày lập hồ sơ. | Tùy chỉnh Xboss |
| Ngày đề nghị | Date Confirmed | Dùng để ghi nhận ngày đề nghị. | Tùy chỉnh Xboss |
| Ngày đến hạn | Due Date | Dùng để xác định ngày đến hạn. | Tùy chỉnh Xboss |
| Tổng tiền | Amount | Dùng để ghi nhận tổng số tiền. | Tùy chỉnh Xboss |
| Đối tác | Partner | Dùng để chọn đối tác liên quan. | Tùy chỉnh Xboss |
| Kiểu Giao dịch | Transaction Type | Dùng để phân loại kiểu giao dịch. | Tùy chỉnh Xboss |
| Kiểu Vay | Loan Type | Nhận diện kiểu vay. | Tùy chỉnh Xboss |
| Công ty | Company | Dùng để chọn công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tham chiếu | Hệ thống điền | - | - | Không sửa tay |
| Hợp đồng | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng | Hệ thống điền | - | - | Không sửa tay |
| Ngày | Hệ thống điền | - | - | Không sửa tay |
| Ngày đề nghị | Hệ thống điền | - | - | Không sửa tay |
| Ngày đến hạn | Hệ thống điền | - | - | Không sửa tay |
| Tổng tiền | Hệ thống điền | - | - | Không sửa tay |
| Đối tác | Hệ thống điền | - | - | Không sửa tay |
| Kiểu Giao dịch | Hệ thống điền | - | - | Không sửa tay |
| Kiểu Vay | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chưa hoàn thiện thông tin |
| Xác nhận | Đã được phê duyệt |
| Đã thanh toán | Đừa được thanh toán |
| Huỷ | Giao dịch không còn hiệu lực |

Giá trị của Kiểu Giao dịch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giải ngân | - |
| Hoàn gốc | - |
| Lãi | - |

Giá trị của Kiểu Vay:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Vay | - |
| Cho Vay | - |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Dự thảo | Xác nhận | Đã thanh toán | Huỷ |
| :--- | :--- | :--- | :--- | :--- |
| Tham chiếu | Có | Không | Không | Không |
| Hợp đồng | Có | Không | Không | Không |
| Tình trạng | Có | Không | Không | Không |
| Ngày | Có | Không | Không | Không |
| Ngày đề nghị | Có | Không | Không | Không |
| Ngày đến hạn | Có | Không | Không | Không |
| Tổng tiền | Có | Không | Không | Không |
| Đối tác | Có | Không | Không | Không |
| Kiểu Giao dịch | Có | Không | Không | Không |
| Kiểu Vay | Có | Không | Không | Không |
| Công ty | Có | Không | Không | Không |

Chi tiết điều kiện:
*   Thêm mới: Cho phép thêm mới khi trạng thái là Dự thảo.
*   Xóa: Cho phép xóa chứng từ khi trạng thái là Dự thảo.

> **Lưu ý:** Các trường thông tin đều không cho phép chỉnh sửa sau khi chuyển sang trạng thái Xác nhận, Đã thanh toán hoặc Huỷ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

* Đường dẫn truy cập: chưa xác định [?]
* Quyền xem: chưa xác định [?]
* Tham số lọc: chưa xác định [?]
* Nguồn dữ liệu: chưa xác định [?]
* Điều kiện chọn dòng: chưa xác định [?]
* Định dạng: chưa xác định [?]
* Khổ giấy: chưa xác định [?]
* Gộp bản ghi: chưa xác định [?]
* Ngôn ngữ in: chưa xác định [?]
* Lưu bản in thành tệp đính kèm: chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay được quyền xem báo cáo khoản vay. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào.

Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm kế thừa. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, dữ liệu được bảo vệ theo phạm vi công ty. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-176 | Trường Trạng thái không xuất hiện trên giao diện người dùng. | Ảnh hưởng đến hiển thị thông tin trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_report.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ việc truy vấn dữ liệu cho báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_report.md](../../_tech/ke_toan_tai_chinh/loan_report.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
