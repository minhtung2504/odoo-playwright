---
title: xb.bank.gateway.account
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.gateway.account
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# xb.bank.gateway.account

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Mỗi STK chỉ map một lần trên connector.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### xb.bank.gateway.account: Tài khoản: Khi tạo mới tài khoản, trường Active có tự động được chọn không?
**Cách hỏi khác:** Trường Active mặc định là gì?; Tạo mới có cần chọn Active không?
Hệ thống tự động đặt giá trị True cho trường Active khi tạo mới.
Xem mục Giá trị tự động điền.

#### xb.bank.gateway.account: Tài khoản: Có thể xóa tài khoản ở trạng thái nào?
**Cách hỏi khác:** Xóa tài khoản khi nào?; Điều kiện xóa tài khoản?
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.gateway.account: Tài khoản: Có thể sửa thông tin tài khoản khi nào?
**Cách hỏi khác:** Sửa tài khoản ở trạng thái nào?; Điều kiện sửa tài khoản?
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.gateway.account: Tài khoản: Các bước để tạo mới tài khoản là gì?
**Cách hỏi khác:** Cách tạo tài khoản; Quy trình tạo mới?
Chưa xác định [?].
Xem mục Tạo mới.

#### xb.bank.gateway.account: Tài khoản: Cần cấu hình những gì trước khi sử dụng chức năng này?
**Cách hỏi khác:** Cấu hình trước khi dùng; Cần thiết lập gì?
Người dùng cần khai báo các danh mục gồm Connector Id, Journal Id và Company Id. Hệ thống không yêu cầu bật tham số nào và không có cách cấp số chứng từ riêng.
Xem mục Cấu hình trước khi dùng.

#### xb.bank.gateway.account: Tài khoản cổng thanh toán: Ai có quyền quản lý tài khoản cổng thanh toán?
Cách hỏi khác: Ai được quyền quản lý tài khoản; quyền quản lý tài khoản cổng thanh toán
Vai trò Quản lý tài khoản có quyền Đọc, Ghi, Tạo và Xóa đối với tài khoản cổng thanh toán.
Xem mục Phân quyền.

#### xb.bank.gateway.account: Tài khoản cổng thanh toán: Trường Active có tự động điền không?
Cách hỏi khác: Trường Active tự điền thế nào; giá trị mặc định của Active
Trường Active mặc định là True khi tạo mới.
Xem mục Giá trị tự động điền.

#### xb.bank.gateway.account: Tài khoản cổng thanh toán: Hệ thống có báo lỗi gì khi lưu tài khoản?
Cách hỏi khác: Lỗi khi lưu tài khoản; báo lỗi khi lưu
Hệ thống báo "Mỗi STK chỉ map một lần trên connector" khi lưu nếu vi phạm ràng buộc cơ sở dữ liệu.
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở chứng từ tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước gồm:
* Connector Id
* Journal Id
* Company Id

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Connector Id | Connector Id | Chọn cổng kết nối. | Tùy chỉnh Xboss |
| Account Number | Account Number | Số tài khoản. | Tùy chỉnh Xboss |
| Bank Name | Bank Name | Tên ngân hàng. | Tùy chỉnh Xboss |
| Journal Id | Journal Id | Chọn sổ nhật ký. | Tùy chỉnh Xboss |
| Active | Active | Trạng thái kích hoạt. | Tùy chỉnh Xboss |
| Company Id | Company Id | Nhãn dán cho công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Connector Id | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Account Number | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bank Name | Người dùng nhập | - | - | Luôn sửa được |
| Journal Id | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Company Id | Tự lấy | lấy từ Connector Id | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Active: mặc định True

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Mỗi STK chỉ map một lần trên connector." | [?] |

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

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền từ các nhóm kế thừa. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò Quản lý tài khoản có quyền Đọc, Ghi, Tạo và Xóa đối với tài khoản cổng thanh toán [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-213 | Trường Kết nối cổng thanh toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên. |
| HT-KT-214 | Trường Số tài khoản không xuất hiện trên các giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |
| HT-KT-215 | Trường Tên ngân hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên. |
| HT-KT-216 | Trường Tài khoản sổ cái không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
