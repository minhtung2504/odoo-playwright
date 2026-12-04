---
title: Kế hoạch Giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrow.disbursement
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kế hoạch Giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch Giải ngân là chức năng quản lý các bản ghi Giải ngân khoản vay.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới kế hoạch giải ngân và chỉnh sửa thông tin kế hoạch.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kế hoạch Giải ngân: Sổ nhật ký bị khóa khi nào?
Cách hỏi khác: Tại sao không sửa được Sổ nhật ký?
Không thể sửa khi hệ thống khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Hợp đồng bị khóa khi nào?
Cách hỏi khác: Tại sao không sửa được Hợp đồng?
Không thể sửa khi hệ thống khóa theo điều kiện trên màn hình.
Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Ai có quyền tạo và sửa bản ghi Giải ngân?
Cách hỏi khác: Ai được phép chỉnh sửa kế hoạch giải ngân?; Quyền hạn của người dùng quản lý khoản vay là gì?
Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi Giải ngân khoản vay.
Xem mục Phân quyền.

#### Kế hoạch Giải ngân: Hệ thống có quy định chặn nào khi tạo mới không?
Cách hỏi khác: Có quy tắc chặn nào không?; Tại sao không tạo được bản ghi?
Chưa xác định [?].
Xem mục Các trường.

#### Kế hoạch Giải ngân: Ai có quyền tạo và sửa bản ghi Giải ngân?
Cách hỏi khác: Ai được quyền chỉnh sửa kế hoạch giải ngân; Phân quyền cho kế hoạch giải ngân
Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi Giải ngân khoản vay. Xem mục Phân quyền.

#### Kế hoạch Giải ngân: Hệ thống tự động cấp số chứng từ như thế nào?
Cách hỏi khác: Cách cấp số chứng từ; Quy tắc đánh số
Hệ thống tự động cấp số chứng từ theo quy tắc định danh BLD và độ dài 5 ký tự. Ví dụ: BLD00001 là số liệu minh họa. Xem mục Tạo mới Kế hoạch Giải ngân.

#### Kế hoạch Giải ngân: Các trường nào tự động điền khi lưu?
Cách hỏi khác: Trường tự động điền là gì; Giá trị tự động điền
Thanh toán và Bút toán Sổ nhật ký được tự động điền khi lưu. Xem mục Giá trị tự động điền.

#### Kế hoạch Giải ngân: Người dùng kế toán có được xem bản ghi không?
Cách hỏi khác: Kế toán có xem được không; Quyền xem của kế toán
Người dùng kế toán có quyền xem bản ghi Giải ngân khoản vay. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Invoicing ‣ Loan Mngt. ‣ Borrowing ‣ Disbursements để thực hiện các thao tác liên quan đến Kế hoạch Giải ngân.

Các danh mục cần khai báo trước khi sử dụng:
*   Đối tác
*   Tiền tệ
*   Công ty
*   Tài khoản khoản vay
*   Sổ nhật ký
*   Hợp đồng

Hệ thống tự động cấp số chứng từ theo quy tắc định danh BLD và độ dài 5 ký tự.

## Quy trình

Kế hoạch Giải ngân không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới kế hoạch giải ngân.
- Xem chi tiết và chỉnh sửa thông tin kế hoạch.
- Thực hiện các thao tác nghiệp vụ liên quan đến kế hoạch giải ngân.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Kế hoạch Giải ngân
1. Truy cập menu Disbursements.
2. Chọn tạo mới Kế hoạch Giải ngân.
3. Nhập thông tin vào trường Hợp đồng.
4. Hệ thống tự động cấp số chứng từ theo định dạng BLD (ví dụ: BLD00001 là số liệu minh họa).
5. Nhấn Lưu.

Kết quả: Hệ thống tạo mới bản ghi Kế hoạch Giải ngân với số chứng từ tự động và lưu thông tin Hợp đồng.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới kế hoạch giải ngân
Người dùng tạo mới một kế hoạch giải ngân với các thông tin cơ bản. Hệ thống cho phép xem chi tiết và chỉnh sửa thông tin kế hoạch sau khi tạo.

Các bước thực hiện:
1. Tạo mới kế hoạch giải ngân.
2. Xem chi tiết và chỉnh sửa thông tin kế hoạch.
3. Thực hiện các thao tác nghiệp vụ liên quan đến kế hoạch giải ngân.

Số liệu minh họa:
- Các thông tin chi tiết của kế hoạch giải ngân chưa xác định [?].
- Các thao tác nghiệp vụ liên quan đến kế hoạch giải ngân chưa xác định [?].

Chứng từ và bút toán:
- Chứng từ được sinh chưa xác định [?].
- Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đối tác | Partner Id | Chọn đối tác liên quan đến khoản vay. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ cho giao dịch. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý khoản vay. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Account Id | Chọn tài khoản kế toán cho khoản vay. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal Id | Chọn sổ nhật ký cho giao dịch. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Chọn các khoản thanh toán liên quan. | Tùy chỉnh Xboss |
| Bút toán Sổ nhật ký | Journal Entries | Bút toán sổ nhật ký liên quan. | Tùy chỉnh Xboss |
| Hợp đồng | Contract | Chọn hợp đồng vay làm cơ sở. | Tùy chỉnh Xboss |
| Hoàn gốc | Refunds | Lập lịch hoàn gốc cho khoản vay. | Tùy chỉnh Xboss |
| Lãi | Interests | Lập lịch tính lãi cho khoản vay. | Tùy chỉnh Xboss |
| Khớp Thanh toán | Payment Matches | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đối tác | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Tài khoản khoản vay | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Sổ nhật ký | Tự lấy | lấy từ Hợp đồng | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Bút toán Sổ nhật ký | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Hợp đồng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Hoàn gốc | Người dùng nhập | - | - | Luôn sửa được |
| Lãi | Người dùng nhập | - | - | Luôn sửa được |
| Khớp Thanh toán | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thanh toán, Bút toán Sổ nhật ký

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
| Sổ nhật ký | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Hợp đồng | Khóa khi theo điều kiện trên màn hình | Không thể sửa |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Sổ nhật ký: Không thể sửa khi hệ thống khóa trên một số màn hình.
*   Hợp đồng: Không thể sửa khi hệ thống khóa theo điều kiện trên màn hình.
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Phân tích Giải ngân
*   Đường dẫn: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu: dữ liệu từ các bản ghi Giải ngân
*   Điều kiện chọn dòng: không có
*   Định dạng: hiển thị dưới dạng cây (tree), biểu mẫu (form), bảng xoay (pivot), biểu đồ (graph) và lịch (calendar)
*   Khổ giấy: không có
*   Gộp bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Mức tin cậy: [Code+View]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi Giải ngân khoản vay. Quyền truy cập được gộp từ các nhóm kế thừa, trong đó nhóm Quản lý khoản vay kế thừa từ nhóm Người dùng kế toán.

Quy tắc lọc bản ghi áp dụng cho mọi người dùng, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Bản ghi Giải ngân khoản vay có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.

Vai trò của người dùng được xác định như sau:
- Người dùng kế toán: Có quyền xem bản ghi Giải ngân khoản vay [Code].
- Người dùng quản lý khoản vay: Có quyền xem, tạo, sửa và xóa bản ghi Giải ngân khoản vay [Code].
- Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hoàn gốc | Danh sách dòng con của chứng từ | Chi tiết hoàn gốc khoản vay |
| Lãi | Danh sách dòng con của chứng từ | Chi tiết lãi suất khoản vay |
| Khớp Thanh toán | Danh sách dòng con của chứng từ | Khớp thanh toán giải ngân vay |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-013 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên. |
| HT-KT-014 | Trường Tài khoản được định nghĩa nhưng chưa xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán hoặc liên kết dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên vì trường này được thiết lập để lấy giá trị từ Hợp đồng và phục vụ việc tính toán các dòng thanh toán. |
| HT-KT-015 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên vì trường này được tính toán tự động và có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
