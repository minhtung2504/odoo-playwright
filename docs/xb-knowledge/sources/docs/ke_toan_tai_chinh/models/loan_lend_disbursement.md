---
title: Kế hoạch Giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.lend.disbursement
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kế hoạch Giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch Giải ngân dùng để quản lý kế hoạch giải ngân.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới kế hoạch giải ngân, xem chi tiết và chỉnh sửa thông tin kế hoạch, xem danh sách kế các hoạch giải ngân.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kế hoạch Giải ngân: Có thể chỉnh sửa trường Sổ nhật ký không?
Cách hỏi khác: Sửa sổ nhật ký; Chỉnh sửa sổ nhật ký
Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình nhất định. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Trường Hợp đồng có thể chỉnh sửa khi nào?
Cách hỏi khác: Sửa hợp đồng; Chỉnh sửa trường hợp đồng
Không thể chỉnh sửa khi trạng thái bị khóa theo điều kiện trên màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Có thể tự chỉnh sửa trường Khớp Thanh toán không?
Cách hỏi khác: Sửa khớp thanh toán; Chỉnh sửa thủ công khớp thanh toán
Hệ thống không cho phép chỉnh sửa thủ công trường này. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Hệ thống cấp số chứng từ như thế nào?
Cách hỏi khác: Cách cấp số; Quy tắc cấp số
Hệ thống tự động cấp số chứng từ theo quy tắc định danh LLD. Xem mục Cấu hình trước khi dùng.

#### Kế hoạch Giải ngân: Làm thế nào để tạo mới một kế hoạch giải ngân?
Cách hỏi khác: Các bước tạo mới; Quy trình tạo mới.
Người dùng truy cập menu Disbursements, chọn tạo mới Kế hoạch Giải ngân, nhập thông tin vào trường Hợp đồng và nhấn nút lưu. Hệ thống tạo mới chứng từ với số hiệu bắt đầu bằng LLD và có 5 chữ số tiếp theo. Xem mục Hướng dẫn thao tác.

#### Kế hoạch Giải ngân: Trường Hợp đồng có bắt buộc phải nhập không?
Cách hỏi khác: Hợp đồng có bắt buộc không?; Trường Hợp đồng bắt buộc không?
Trường Hợp đồng là trường bắt buộc phải nhập khi tạo chứng từ. Xem mục Cấu hình trước khi dùng.

#### Kế hoạch Giải ngân: Có thể chỉnh sửa trường Sổ nhật ký khi trạng thái bị khóa không?
Cách hỏi khác: Sổ nhật ký có sửa được không?; Chỉnh sửa Sổ nhật ký.
Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình nhất định. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Có thể chỉnh sửa trường Hợp đồng khi trạng thái bị khóa không?
Cách hỏi khác: Hợp đồng có sửa được không?; Chỉnh sửa Hợp đồng.
Không thể chỉnh sửa khi trạng thái bị khóa theo điều kiện trên màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Giải ngân: Có thể chỉnh sửa thủ công trường Khớp Thanh toán không?
Cách hỏi khác: Khớp Thanh toán có sửa được không?; Chỉnh sửa Khớp Thanh toán.
Không cho phép chỉnh sửa thủ công. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Invoicing ‣ Loan Mngt. ‣ Lending ‣ Disbursements để quản lý kế hoạch giải ngân.

Các danh mục cần khai báo trước khi sử dụng:
*   Đối tác
*   Tiền tệ
*   Công ty
*   Tài khoản khoản vay
*   Sổ nhật ký
*   Hợp đồng

Hệ thống tự động cấp số chứng từ theo quy tắc định danh LLD.

Lưu ý: Trường Hợp đồng là trường bắt buộc phải nhập khi tạo chứng từ.

## Quy trình

Kế hoạch Giải ngân không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới kế hoạch giải ngân.
- Xem chi tiết và chỉnh sửa thông tin kế hoạch.
- Xem danh sách kế hoạch giải ngân.

## Hướng dẫn thao tác

1. Truy cập menu Disbursements.
2. Chọn tạo mới Kế hoạch Giải ngân.
3. Nhập thông tin vào trường Hợp đồng.
4. Nhấn nút lưu để tạo mới chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với số hiệu bắt đầu bằng LLD và có 5 chữ số tiếp theo.

> **Lưu ý:** Trường **Hợp đồng** là trường bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới kế hoạch giải ngân

1. Tạo mới kế hoạch giải ngân.
2. Xem chi tiết và chỉnh sửa thông tin kế hoạch.
3. Xem danh sách kế hoạch giải ngân.

Hệ thống không có trường trạng thái cho Kế hoạch Giải ngân.
Hệ thống không có công thức tính riêng.
Hệ thống không có phát sinh sang phân hệ khác.

Vì dữ kiện không cung cấp các trường thông tin cụ thể, các bước thực hiện và các bút toán liên quan chưa xác định [?].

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
| Sổ nhật ký | Journal Id | Chọn sổ nhật ký để ghi nhận giao dịch. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Chọn các khoản thanh toán liên quan. | Tùy chỉnh Xboss |
| Bút toán Sổ nhật ký | Journal Entries | Bút toán sổ nhật ký liên quan. | Tùy chỉnh Xboss |
| Hợp đồng | Contract | Chọn hợp đồng cho vay làm cơ sở. | Tùy chỉnh Xboss |
| Hoàn gốc | Refunds | Lập lịch hoàn gốc cho khoản vay. | Tùy chỉnh Xboss |
| Lãi | Interests | Lập lịch tính lãi cho khoản vàng. | Tùy chỉnh Xboss |
| Khớp Thanh toán | Payment Matches | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đối tác | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Tài khoản khoản vay | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Sổ nhật ký | Tự lấy | lấy từ Hợp đồng | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán | Tự tính | - | - | Luôn sửa được |
| Bút toán Sổ nhật ký | Tự tính | - | - | Luôn sửa được |
| Hợp đồng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Hoàn gốc | Người dùng nhập | - | - | Luôn sửa được |
| Lãi | Người dùng nhập | - | - | Luôn sửa được |
| Khớp Thanh toán | Hệ thống điền | - | - | Không sửa tay |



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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Sổ nhật ký | Khóa khi luôn khóa trên một số màn hình | Không |
| Hợp đồng | Khóa khi theo điều kiện trên màn hình | Không |
| Khớp Thanh toán | Không sửa tay | Không |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Sổ nhật ký: Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình nhất định.
*   Hợp đồng: Không thể chỉnh sửa khi trạng thái bị khóa theo điều kiện trên màn hình.
*   Khớp Thanh toán: Không cho phép chỉnh sửa thủ công.
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Báo cáo Giải ngân
*   Đường dẫn: Không có.
*   Người xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu: Dữ liệu từ các bản ghi Giải ngân.
*   Điều kiện chọn dòng: Không có.
*   Định dạng: Không có.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các quyền truy cập được gộp từ nhóm kế thừa: nhóm Quản lý khoản vay kế thừa quyền của nhóm Kế toán.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.

Vai trò của người dùng trong các chức năng cụ thể chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hoàn gốc | Danh sách dòng con của chứng từ | Chi tiết dòng hoàn gốc cho vay |
| Lãi | Danh sách dòng con của chứng từ | Chi tiết dòng lãi cho vay |
| Khớp Thanh toán | Danh sách dòng con của chứng từ | Khớp khoản thanh toán Giản ngân Cho Vay |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-026 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các báo cáo hoặc logic xử lý ngầm. |
| HT-KT-027 | Trường Tài khoản được định nghĩa nhưng không xuất hiện trên các giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này có thể dùng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-KT-028 | Trường Thanh toán không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán và lưu trữ dữ liệu vì trường được thiết lập để lưu trữ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và lưu trữ nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_lend_disbursement.md](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
