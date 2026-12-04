---
title: Các quy tắc đối chiếu dữ liệu
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.reconcile.model.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Các quy tắc đối chiếu dữ liệu

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Các quy tắc đối chiếu dữ liệu: Hệ thống tự động điền gì khi tạo mới chứng từ?
**Cách hỏi khác:** Giá trị mặc định khi tạo mới; Tự động điền khi tạo mới
Hệ thống mặc định Số thứ tự là 10, Loại giao dịch là Phần trăm của số dư và Số tiền là 100. Số tiền được điền khi đổi Loại giao dịch. Xem mục Giá trị tự động điền.

#### Các quy tắc đối chiếu dữ liệu: Có thể chỉnh sửa thủ công trường Mô hình không?
**Cách hỏi khác:** Sửa trường Mô hình; Chỉnh sửa Mô hình
Không thể chỉnh sửa thủ công trong mọi trạng thái. Xem mục Sửa và xóa theo trạng thái.

#### Các quy tắc đối chiếu dữ liệu: Trường Số tiền mặc định là bao nhiêu?
Cách hỏi khác: Số tiền mặc định; Giá trị mặc định của Số tiền?
Khi tạo mới, hệ thống mặc định Số tiền là 100.
Số tiền này sẽ được điền khi đổi Loại giao dịch.
Xem mục Giá trị tự động điền.

#### Các quy tắc đối chiếu dữ liệu: Trường Số thứ tự mặc định là bao nhiêu?
Cách hỏi khác: Số thứ tự mặc định; Khi tạo mới Số thứ tự là bao nhiêu?
Khi tạo mới, hệ thống mặc định Số thứ tự là 10.
Xem mục Giá trị tự động điền.

#### Các quy tắc đối chiếu dữ liệu: Khi đổi Loại giao dịch hệ thống tự điền trường nào?
Cách hỏi khác: Đổi Loại giao dịch thì gì tự điền?; Thay đổi Loại giao dịch tự động điền gì?
Khi đổi Loại giao dịch, hệ thống tự điền Số tiền.
Xem mục Giá trị tự động điền.

#### Các quy tắc đối chiếu dữ liệu: Khi đổi Thuế hệ thống tự điền trường nào?
Cách hỏi khác: Đổi Thuế tự điền gì?; Thay đổi Thuế tự động điền trường nào?
Khi đổi Thuế, hệ thống tự điền Thuế đã bao gồm trong giá.
Xem mục Giá trị tự động điền.

#### Các quy tắc đối chiếu dữ liệu: Ai có quyền xem và tạo bản ghi?
Cách hỏi khác: Quyền xem và tạo bản ghi?; Ai được quyền tạo bản ghi?
Người dùng thuộc nhóm kế toán có quyền xem và tạo bản ghi [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng
Không có.

### Các quy tắc đối chiếu dữ liệu
Người dùng cần khai báo các danh mục sau trước khi lập chứng từ:
*   Mô hình
*   Công ty
*   Tài khoản

Các trường bắt buộc nhập khi lập chứng từ:
*   Tài khoản
*   Loại giao dịch
*   Số tiền

## Quy trình

Các quy tắc đối chiếu dữ liệu không có trạng thái. Các bước chính của chức năng bao gồm:
1. Thiết lập các quy tắc đối chiếu dữ liệu.
2. Kiểm tra và xác thực dữ liệu dựa trên các quy tắc đã thiết lập.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhập các thông tin bắt buộc:
   - Tài khoản
   - Loại giao dịch
   - Số tiền
3. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản đối chiếu dữ liệu cơ bản
Người dùng thiết lập các quy tắc đối chiếu dữ liệu để hệ thống kiểm tra và xác thực dữ liệu. Hệ thống thực hiện kiểm tra dựa trên các quy tắc đã thiết lập.

Các bước thực hiện:
1. Thiết lập các quy tắc đối chiếu dữ liệu.
2. Kiểm tra và xác thực dữ liệu dựa trên các quy tắc đã thiết lập.

Trạng thái và dữ liệu:
- Quy tắc đối chiếu dữ liệu không có trạng thái.
- Hệ thống tự điền: chưa xác định [?].
- Chứng từ được sinh: chưa xác định [?].
- Bút toán Nợ/Có: chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 3 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô hình | Model Id | Thiết lập mô hình để tạo bút toán khi khớp hóa đơn và thanh toán. | Chuẩn Odoo |
| Hạn độ thanh toán | Allow Payment Tolerance | - | Chuẩn Odoo |
| Chênh lệch | Payment Tolerance Param | - | Chuẩn Odoo |
| Loại | Rule Type | - | Chuẩn Odoo |
| Công ty | Company Id | Chọn công ty quản lý giao dịch. | Chuẩn Odoo |
| Tài khoản | Account | Chọn tài khoản kế toán cho bút toán. | Chuẩn Odoo |
| Nhãn hạng mục bút toán | Journal Item Label | Nhãn mô tả hạng mục bút toán. | Chuẩn Odoo |
| Loại giao dịch | Amount Type | - | Chuẩn Odoo |
| Hiển thị Bắt buộc thuế được bao gồm | Show Force Tax Included | - | Chuẩn Odoo |
| Thuế đã bao gồm trong giá | Tax Included in Price | Xác định thuế đã bao gồm trong giá bán. | Chuẩn Odoo |
| Số tiền | Amount | Nhập số tiền theo định dạng phần trăm, cố định hoặc từ nhãn. | Chuẩn Odoo |
| Thuế | Taxes | Chọn các loại thuế áp dụng. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô hình | Hệ thống điền | - | - | Không sửa tay |
| Hạn độ thanh toán | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Chênh lệch | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Tài khoản | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Nhãn hạng mục bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Loại giao dịch | Người dùng nhập | mặc định Phần trăm của số dư | Luôn bắt buộc | Luôn sửa được |
| Hiển thị Bắt buộc thuế được bao gồm | Tự tính | tự tính từ Thuế | - | Luôn sửa được |
| Thuế đã bao gồm trong giá | Người dùng nhập | điền khi đổi Thuế | - | Luôn sửa được |
| Số tiền | Người dùng nhập | mặc định 100; điền khi đổi Loại giao dịch | Luôn bắt buộc | Luôn sửa được |
| Thuế | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại giao dịch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cố định | Giao dịch thực hiện với số tiền cố định. |
| Phần trăm của số dư | Giao dịch thực hiện với tỷ lệ phần trăm của số dư hiện tại. |
| Phần trăm của dòng sao kê | Gập giao dịch thực hiện với tỷ lệ phần trăm của dòng sao kê. |
| Từ nhãn | Giao dịch thực hiện với giá trị từ nhãn. |

## Giá trị tự động điền

Lúc tạo mới:
- Số thứ tự: mặc định 10
- Loại giao dịch: mặc định Phần trăm của số dư
- Số tiền: mặc định 100; điền khi đổi Loại giao dịch

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại giao dịch: hệ thống điền Số tiền
- Khi đổi Thuế: hệ thống điền Thuế đã bao gồm trong giá

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Số tiền float

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số tiền | "The amount is not a number" | [?] |
| Lưu thay đổi Số tiền | "Statement line percentage can't be 0" | [?] |
| Lưu thay đổi Số tiền | "Balance percentage can't be 0" | [?] |
| Lưu thay đổi Số tiền | "The regex is not valid" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô hình | Tất cả các trạng thái | Không sửa tay |
| - | - | - |

Quy tắc chỉnh sửa và xóa

*   Mô hình: Không thể chỉnh sửa thủ công trong mọi trạng thái.
*   Xóa chứng từ: Chưa xác định [?].
*   Thêm dữ liệu: Chưa xác định [?].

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
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | có | - |
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các mẫu dữ liệu có trường công ty và áp dụng quy tắc lọc theo công ty. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Người dùng thuộc nhóm kế toán có quyền xem và tạo bản ghi [?]. Người dùng thuộc nhóm kế toán nâng cao có quyền chỉnh sửa và xóa bản ghi [?]. Người dùng thuộc nhóm chỉ đọc có quyền xem bản ghi [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_reconcile_model_line.md](../../_tech/ke_toan_tai_chinh/account_reconcile_model_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
