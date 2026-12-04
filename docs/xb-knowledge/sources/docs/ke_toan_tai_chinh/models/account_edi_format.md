---
title: Định dạng EDI
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.edi.format
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Định dạng EDI

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Định dạng EDI không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới, cập nhật và xóa định dạng EDI.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu mã đã tồn tại.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo tệp đính kèm khi gửi dữ liệu định dạng EDI.

## Hỏi đáp nhanh

#### Tại sao không lưu được định dạng EDI?
Cách hỏi khác: Lỗi This code already exists là gì?; Tại sao báo lỗi mã đã tồn tại?
Hệ thống báo lỗi "This code already exists" khi thực hiện lưu do ràng buộc cơ sở dữ liệu. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Định dạng EDI: Hệ thống có tự động tạo bút toán khi gửi dữ liệu EDI không?
Cách hỏi khác: Gửi dữ liệu EDI có liên quan đến kế toán không?; Có phát sinh bút toán không?
Chưa xác định [?].
Xem mục Liên kết phân hệ khác.

#### Ai có quyền quản lý dữ liệu mẫu định dạng EDI?
Cách hỏi khác: Ai được quyền xem và sửa mẫu EDI?; Quyền hạn của nhóm kế toán hóa đơn?
Người dùng thuộc nhóm Nhóm kế toán hóa đơn có quyền xem, tạo, chỉnh sửa và xóa dữ liệu trên mẫu định dạng EDI. Quyền này được kế thừa từ Nhóm người dùng.
Xem mục Phân quyền.

#### Hệ thống có tự động điền thông tin nào cho định dạng EDI không?
Cách hỏi khác: Có trường nào tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Ai có quyền quản lý dữ liệu mẫu định dạng EDI?
Cách hỏi khác: Ai được phép xem và sửa mẫu EDI; Phân quyền mẫu EDI như thế nào?
Người dùng thuộc nhóm Nhóm kế toán hóa đơn có quyền xem, tạo, chỉnh sửa và xóa dữ liệu trên mẫu định dạng EDI. Quyền này được kế thừa từ Nhóm người dùng. Xem mục Phân quyền.

#### Định dạng EDI: Hệ thống có tạo ra bút toán kế toán hay phiếu kho khi gửi dữ liệu EDI không?
Cách hỏi khác: Gửi dữ liệu EDI có liên quan đến kế toán hay kho không?
Chưa đủ dữ liệu trong tài liệu. Xem mục Liên kết phân hệ khác.

#### Định dạng EDI: Hệ thống có tạo tệp đính kèm khi gửi dữ liệu EDI không?
Cách hỏi khác: Gửi dữ liệu EDI có tạo file đính kèm không?
Hệ thống thực hiện tạo tệp đính kèm khi thực hiện các thao tác liên quan đến việc gửi dữ liệu định dạng EDI. Xem mục Liên kết phân hệ khác.

#### Định dạng EDI: Các chức năng nào được thực hiện vượt qua phân quyền hệ thống?
Cách hỏi khác: Chức năng nào không cần phân quyền?
Hệ thống thực hiện các chức năng Chuẩn bị hóa đơn và Lấy mã truy cập hóa đơn thông qua quyền hệ thống. Xem mục Phân quyền.

## Cấu hình trước khi dùng

không có

## Quy trình

Định dạng EDI không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới định dạng EDI.
2. Cập nhật thông tin định dạng EDI.
3. Xóa định dạng EDI.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Định dạng EDI không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Do hệ thống chưa xác định [?] việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương khi thực hiện các thao tác liên quan đến việc gửi dữ liệu định dạng EDI, kịch bản chỉ mô tả quy trình tạo và cập nhật định dạng.

#### Kịch bản tạo mới định dạng EDI
1. Người dùng tạo mới định dạng EDI với các thông tin cấu hình.
2. Hệ thống lưu trữ thông tin định dạng.
3. Hệ thống tạo tệp đính kèm khi thực hiện các thao tác liên quan đến việc gửi dữ liệu định dạng EDI.

Số liệu minh họa:
- Tên định dạng: EDI_01
- Các trường cấu hình khác: [?]

Chứng từ được sinh:
- Định dạng EDI mới.
- Tệp đính kèm.

Bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (0 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "This code already exists" | [?] |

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

Mức tin cậy: [?]

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo tệp đính kèm khi thực hiện các thao tác liên quan đến việc gửi dữ liệu định dạng EDI.

Chưa xác định [?] hệ thống phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương khi thực hiện các thao tác liên quan đến việc gửi dữ liệu định dạng EDI.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Billing | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhóm kế toán hóa đơn có quyền xem, tạo, chỉnh sửa và xóa dữ liệu trên mẫu định dạng EDI. Quyền này được kế thừa từ Nhóm người dùng.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường công ty trên mẫu định dạng EDI và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm [?].

Hệ thống thực hiện các chức năng sau thông qua quyền hệ thống (vượt phân quyền):
- Chuẩn bị hóa đơn
- Lấy mã truy cập hóa đơn

Vai trò của các nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-056 | Hệ thống kiểm tra điều kiện phát hành hóa đơn điện tử dựa trên cấu hình và trạng thái hóa đơn. Các quy tắc bao gồm: hóa đơn khách hàng mới được phép phát hành; hóa đơn phải ở trạng thái Đã ghi sổ; hóa đơn không được phát lừa đổi loại tiền tệ giữa hóa đơn gốc và hóa đơn điều chỉnh; địa chỉ và mã số thuế của khách hàng, công ty và ngày hóa đơn phải hợp lệ; ngày hóa đơn phải trùng với ngày hiện tại; ngày hóa đơn phải lớn hơn hoặc bằng ngày bắt đầu phát hành hóa đơn điện tử của công ty. | Hệ thống đảm bảo tính hợp lệ của dữ liệu hóa đơn điện tử trước khi phát hành. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_edi_format.md#chuỗi-hàm-và-ghi-đè) | giữ nguyên |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_edi_format.md](../../_tech/ke_toan_tai_chinh/account_edi_format.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
