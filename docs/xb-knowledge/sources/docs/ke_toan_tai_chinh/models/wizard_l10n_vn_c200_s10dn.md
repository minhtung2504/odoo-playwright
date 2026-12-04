---
title: wizard.l10n_vn.c200_s10dn
linh_vuc: Kế toán & Tài chính
loai: wizard
model: wizard.l10n_vn.c200_s10dn
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# wizard.l10n_vn.c200_s10dn

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Product Journal (S10-DN)
- [Ai thao tác](#phân-quyền): Người dùng thực hiện thao tác trên giao diện để nhập liệu và xử lý dữ liệu liên quan đến chứng từ
- [Quy trình](#quy-trình): Người dùng nhập liệu trên giao diện và hệ thống xử lý nghiệp vụ dựa trên dữ liệu nhập
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có phát sinh sang phân hệ khác trong dữ kiện

## Hỏi đáp nhanh

#### wizard.l10n_vn.c200_s10dn: product.journal.c200_s10dn: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?; Report Template mặc định là gì?
Hệ thống mặc định điền trường Report Template là Circular 99 khi tạo mới. Xem mục Giá trị tự động điền.

#### wizard.l10n_vn.c200_s10dn: product.journal.c200_s10dn: Tại sao không thể chỉnh sửa trường Product Description và Uom Id?
Cách hỏi khác: Tại sao không sửa được mô tả sản phẩm?; Tại sao không sửa được đơn vị tính?
Các trường Product Description và Uom Id không cho phép sửa tay vì hệ thống tự tính hoặc tự lấy dữ liệu. Xem mục Sửa và xóa theo trạng thái.

#### wizard.l10n_vn.c200_s10dn: product.journal.c200_s10dn: Chứng từ này có các trạng thái nào?
Cách hỏi khác: Trạng thái của chứng từ S10-DN; Có các trạng thái nào cho báo cáo này?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### wizard.l10n_vn.c200_s10dn: product.journal.c200_s10dn: Các trường Product Description và Uom Id có cho phép sửa thủ công không?
Cách hỏi khác: Có sửa được Product Description không; Uom Id có sửa được không?
Không, các trường này không cho phép sửa thủ công. Hệ thống tự động tính hoặc tự lấy giá trị cho các trường này.
Xem mục Sửa và xóa theo trạng thái.

#### wizard.l10n_vn.c200_s10dn: product.journal.c200_s10dn: Ai có quyền tạo mới báo cáo kho?
Cách hỏi khác: Ai được tạo báo cáo kho; Quyền tạo báo cáo kho?
Nhóm quản lý kho có quyền đọc, ghi và tạo mới đối với báo cáo kho. Các quyền này được kế thừa từ nhóm người dùng kho.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào hệ thống qua các đường dẫn sau để thực hiện các thao tác liên quan đến báo cáo:
*   Inventory ‣ Vietnam Legal Reports ‣ Product Journal (S10-DN)
*   Invoicing ‣ Reporting ‣ Stock Reports ‣ Product Journal (S10-DN)

Trước khi sử dụng, cần khai báo các danh mục sau:
*   Sản phẩm
*   Đơn vị tính
*   Mẫu báo cáo

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Người dùng thực hiện các thao tác trên giao diện để nhập liệu và xử lý dữ liệu liên quan đến chứng từ.
2. Hệ thống thực hiện các xử lý nghiệp vụ dựa trên dữ liệu được nhập.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Product Journal (S10-DN).
2. Chọn hành động tạo mới.
3. Nhập thông tin vào các trường bắt buộc:
   - Product
   - Report Template
4. Nhấn nút lưu để tạo chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập liệu và xử lý chứng từ
Người dùng thực hiện các thao tác trên giao diện để nhập liệu và xử lý dữ liệu liên quan đến chứng từ. Hệ thống thực hiện các xử lý nghiệp vụ dựa trên dữ liệu được nhập.

Do dữ kiện không cung cấp các trường thông tin cụ thể, các bước thực hiện và trạng thái của chứng từ chưa xác định [?]. Hệ thống tự điền các trường chưa xác định [?]. Chứng từ được sinh chưa xác định [?]. Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Product | Product | Chọn sản phẩm. | Tùy chỉnh Xboss |
| Product Description | Product Description | Mô tả sản phẩm. | Tùy chỉnh Xboss |
| Uom Id | Uom Id | Chọn đơn vị tính. | Tùy chỉnh Xboss |
| Report Template | Report Template | Chọn mẫu báo cáo. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Product | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Product Description | Tự lấy | lấy từ Product | - | Không sửa tay (tự tính hoặc tự lấy) |
| Uom Id | Tự lấy | lấy từ Product | - | Không sửa tay (tự tính hoặc tự lấy) |
| Report Template | Người dùng nhập | mặc định Circular 99 | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Report Template:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Circular 200 | Báo cáo theo Thông tư 200 |
| Circular 99 | Báo cáo theo Thông tư 99 |

## Giá trị tự động điền

Lúc tạo mới:
- Report Template: mặc định Circular 99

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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Product Description | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Uom Id | Không sửa tay (tự tính hoặc tự lấy) | Không |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa chứng từ tại các trạng thái cụ thể [?].
- Không có dữ kiện về việc xóa chứng từ tại các trạng thái cụ thể [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Product Journal (S10-DN)
* Vị trí mở: Chưa xác định [?]
* Quyền xem: Chưa xác định [?]
* Tham số lọc: Chưa xác định [?]
* Nguồn dữ liệu: Chưa xác định [?]
* Điều kiện chọn dòng: Chưa xác định [?]
* Định dạng: qweb-pdf
* Khổ giấy: xb_wh_vn_report_paperformat_euro_landscape
* Gộp bản ghi: Chưa xác định [?]
* Ngôn ngữ in: Chưa xác định [?]
* Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### Product Journal (S10-DN) - Circular 99
* Vị trí mở: Chưa xác định [?]
* Quyền xem: Chưa xác định [?]
* Tham số lọc: Chưa xác định [?]
* Nguồn dữ liệu: Chưa xác định [?]
* Điều kiện chọn dòng: Chưa xác định [?]
* Định dạng: qweb-pdf
* Khổ giấy: paperformat_c99_s10dn
* Gộp bản ghi: Chưa xác định [?]
* Ngôn ngữ in: Chưa xác định [?]
* Lưu bản in thành tệp đính kèm: Chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm quản lý kho có quyền đọc, ghi và tạo mới đối với báo cáo kho [Code]. Các quyền này được kế thừa từ nhóm người dùng kho. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s10dn.md](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s10dn.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
