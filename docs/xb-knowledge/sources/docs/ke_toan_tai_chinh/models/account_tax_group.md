---
title: Nhóm thuế
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.tax.group
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Nhóm thuế

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhóm thuế là danh mục cần khai báo trước khi sử dụng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhóm thuế: Có thể xóa nhóm thuế khi nào?
Cách hỏi khác: Điều kiện xóa nhóm thuế; Khi nào được xóa nhóm thuế
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Nhóm thuế: Các trường Is Tax Exemption và Is Non-Taxable mặc định là gì?
Cách hỏi khác: Giá trị mặc định của Is Tax Exemption; Is Non-Taxable mặc định là gì
Hệ thống mặc định giá trị False cho cả hai trường này khi tạo mới.
Xem mục Giá trị tự động điền.

#### Nhóm thuế: Số thứ tự mặc định là bao nhiêu?
Cách hỏi khác: Số thứ tự mặc định; Số thứ tự tự động điền là gì
Số thứ tự mặc định là 10 khi tạo mới.
Xem mục Giá trị tự động điền.

#### Nhóm thuế: Ai có quyền quản lý nhóm thuế?
Cách hỏi khác: Vai trò Quản lý kế toán được làm gì; Ai được quyền Xem, Tạo, Sửa và Xóa nhóm thuế
Vai trò Quản lý kế toán có quyền Xem, Tạo, Sửa và Xóa nhóm thuế.
Xem mục Phân quyền.

#### Nhóm thuế: Nhân viên bán hàng có quyền gì với nhóm thuế?
Cách hỏi khác: Nhân viên bán hàng được làm gì; Quyền của Nhân viên bán hàng
Vai trò Nhân viên bán hàng có quyền Xem nhóm thuế.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Accounting ‣ Tax Groups.

Các danh mục cần khai báo trước:
- Công ty
- Tài khoản thuế phải nộp
- Tài khoản thuế phải thu
- Tài khoản ứng trước thuế
- Quốc gia
- Tài khoản đối ứng thuế GTGT

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nhóm thuế không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn chức năng tạo mới trong nhóm thuế.
2. Nhập thông tin vào các trường bắt buộc:
   - Tên
   - Công ty
3. Nhấn nút lưu để tạo chứng từ.

Kết quả: Hệ thống tạo mới chứng từ trong nhóm thuế với các thông tin đã nhập.

## Kịch bản minh họa

Chưa xác định [?] các bước xử lý của Nhóm thuế. Hệ thống thực hiện tạo mới bản ghi và xóa bộ nhớ đệm của registry. Kết quả và dữ liệu tự lấy chưa xác định [?].

### Kịch bản 2
Chưa xác định [?] các bước xử lý của Nhóm thuế. Hệ thống thực hiện tạo mới bản ghi và xóa bộ nhớ đệm của registry. Kết quả và dữ liệu tự lấy chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên nhóm thuế | Chuẩn Odoo |
| Số thứ tự | Sequence | - | Chuẩn Odoo |
| Công ty | Company Id | - | Chuẩn Odoo |
| Tài khoản thuế phải nộp | Tax Payable Account | Tài khoản đối ứng khi nộp thuế cho cơ quan nhà nước. | Chuẩn Odoo |
| Tài khoản thuế phải thu | Tax Receivable Account | Tài khoản đối ứng khi công ty được hoàn thuế. | Chuẩn Odoo |
| Tài khoản ứng trước thuế | Tax Advance Account | Tài khoản ghi nhận các khoản thanh toán thuế trước. | Chuẩn Odoo |
| Quốc gia | Country | Quốc gia áp dụng nhóm thuế này. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia áp dụng nhóm thuế này. | Chuẩn Odoo |
| Thành tiền trước đó | Preceding Subtotal | Nhãn hiển thị cho tổng tiền trước khi tính thuế. | Chuẩn Odoo |
| Là thuế VAT | Is VAT | Xác định nhóm thuế này có phải là thuế GTGT hay không. | Tùy chỉnh Xboss |
| Tài khoản đối ứng thuế GTGT | VAT Counterpart Account | Tài khoản đối ứng mặc định cho thuế GTGT. | Tùy chỉnh Xboss |
| Is Tax Exemption | Is Tax Exemption | - | Tùy chỉnh Xboss |
| Is Non-Taxable | Is Non-Taxable | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tài khoản thuế phải nộp | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản thuế phải thu | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản ứng trước thuế | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| Thành tiền trước đó | Người dùng nhập | - | - | Luôn sửa được |
| Là thuế VAT | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản đối ứng thuế GTGT | Người dùng nhập | - | - | Luôn sửa được |
| Is Tax Exemption | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Is Non-Taxable | Người dùng nhập | mặc định False | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Số thứ tự: mặc định 10
- Công ty: mặc định tính lúc tạo mới [Code]
- Is Tax Exemption: mặc định False
- Is Non-Taxable: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Quốc gia

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới bản ghi.
  2. Hệ thống xóa bộ nhớ đệm của registry.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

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

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |
| Billing Administrator | có | có | có | có |
| User: Own Documents Only | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc theo trường công ty. Quy tắc lọc này áp dụng cho mọi người.

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Quản lý kế toán có quyền Xem, Tạo, Sửa và Xóa nhóm thuế. Vai trò Nhân viên bán hàng có quyền Xem nhóm thuế. Các vai trò khác có quyền Xem nhóm thuế. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_tax_group.md](../../_tech/ke_toan_tai_chinh/account_tax_group.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
