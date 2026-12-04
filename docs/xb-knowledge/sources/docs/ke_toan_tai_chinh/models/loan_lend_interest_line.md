---
title: Chi tiết dòng lãi cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.lend.interest.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết dòng lãi cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết dòng lãi cho vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới và nhập thông tin chi tiết cho dòng lãi cho vay
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chi tiết dòng lãi cho vay: Hệ thống cấp số chứng từ như thế nào?
Cách hỏi khác: -
Số chứng từ cấp tự động như thế nào;Cách cấp số chứng từ
Hệ thống tự động cấp số chứng từ theo quy tắc LLI00001. Số chứng từ dựa trên tiền tố LLI và có độ dài 5 ký tự.
Xem mục Cấu hình trước khi dùng.

#### Chi tiết dòng lãi cho vay: Các trường nào không cho phép chỉnh sửa thủ công?
Cách hỏi khác: -
Trường nào không cho sửa;Chỉnh sửa trường nào
Trường Chi tiết hoá đơn không cho sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Ai có quyền xem và tạo Chi tiết dòng lãi cho vay?
Cách hỏi khác: -
Ai được quyền xem;Quyền truy cập
Người dùng thuộc nhóm Quản lý cho vay được quyền xem, tạo, sửa và xóa bản ghi. Nhóm người dùng kế toán chỉ có quyền xem.
Xem mục Phân quyền.

#### Chi tiết dòng lãi cho vay: Hệ thống lọc dữ liệu cho người dùng như thế nào?
Cách hỏi khác: -
Cách lọc dữ liệu;Quy tắc hiển thị
Hệ thống áp dụng quy tắc lọc theo công ty cho mọi người dùng. Bản ghi chỉ hiển thị dữ liệu thuộc công ty đang chọn.
Xem mục Phân quyền.

#### Chi tiết dòng lãi cho vay: Các danh mục nào cần khai báo trước khi dùng?
Cách hỏi khác: -
Cần khai báo gì trước;Danh mục cần thiết
Các danh mục cần khai báo gồm Giải ngân, Công ty, Hợp đồng, Đối tác và Tiền tệ.
Xem mục Cấu hình trước khi dùng.

#### Chi tiết dòng lãi cho vay: hệ thống tự động cấp số chứng từ như thế nào?
Cách hỏi khác: quy tắc đánh số chứng từ; số hiệu chứng từ tự động?
Hệ thống tự động cấp số chứng từ theo quy tắc LLI00001. Số chứng từ được cấp dựa trên tiền tố LLI và độ dài 5 ký tự. Xem mục Cấu hình trước khi dùng.

#### Chi tiết dòng lãi cho vay: trường Giải ngân có bắt buộc không?
Cách hỏi khác: trường Giải ngân có bắt buộc nhập không?
Trường Giải ngân là trường bắt buộc phải nhập. Xem mục Tạo mới Chi tiết dòng lãi cho vay.

#### Chi tiết dòng lãi cho vay: các trường Giải ngân và Hợp đồng có cho phép sửa không?
Cách hỏi khác: có sửa được trường Giải ngân không?; Hợp đồng có cho sửa không?
Không. Các trường này bị khóa khi theo điều kiện trên màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết dòng lãi cho vay: trường Chi tiết hoá đơn có cho phép sửa không?
Cách hỏi khác: có sửa được Chi tiết hoá đơn không?
Không. Trường này không cho sửa tay. Xem mục Sửa và xóa theo trạng trị.

#### Chi tiết dòng lãi cho vay: hệ thống tự động lấy dữ liệu từ đâu khi lưu?
Cách hỏi khác: dữ liệu tự động điền từ đâu?
Hệ thống lấy từ Ngày và Số tiền khoản vay. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Loan Mngt. ‣ Lending ‣ Interests.

Các danh mục cần khai báo trước:
* Giải ngân
* Công ty
* Hợp đồng
* Đối tác
* Tiền tệ

Hệ thống tự động cấp số chứng từ theo quy tắc: LLI00001.

Số chứng từ được cấp dựa trên tiền tố LLI và độ dài 5 ký tự.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới chi tiết dòng lãi cho vay.
2. Nhập các thông tin chi tiết cho dòng lãi cho vay.
3. Lưu thông tin vào hệ thống.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Chi tiết dòng lãi cho vay
1. Truy cập menu Interests.
2. Chọn nút tạo mới để tạo Chi tiết dòng lãi cho vay.
3. Nhập thông tin vào trường Giải ngân.
4. Nhấn nút lưu để hoàn tất.
Kết quả: Hệ thống tạo mới chứng từ với số hiệu bắt đầu bằng LLI và có độ dài 5 ký tự.

> **Lưu ý:** Trường **Giải ngân** là trường bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới chi tiết dòng lãi cho vay
1. Tạo mới chi tiết dòng lãi cho vay.
2. Nhập các thông tin chi tiết cho dòng lãi cho vay.
3. Lưu thông tin vào hệ thống.
Chứng từ này không có trường trạng thái.
Hệ thống tự điền các trường chưa xác định [?].
Chứng từ được sinh chưa xác định [?].
Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giải ngân | Disbursement | Chọn kế hoạch giải ngân cho khoản vay. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý khoản vay. | Tùy chỉnh Xboss |
| Tình trạng Giải ngân | Disbursement Status | Xem trạng thái giải ngân của khoản vay. | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | Chọn hợp đồng liên quan đến khoản vay. | Tùy chỉnh Xboss |
| Đối tác | Partner Id | Chọn đối tác tham gia khoản vay. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ cho khoản vay. | Tùy chỉnh Xboss |
| Chi tiết hoá đơn | Invoice Lines | Xem danh sách chi tiết hóa đơn. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | Chọn các hóa đơn liên quan. | Tùy chỉnh Xboss |
| Đã Xuất hoá đơn | Invoiced Amount | Xem số tiền đã xuất hóa đơn. | Tùy chỉnh Xboss |
| Đã xuất đủ Hoá đơn | Fully Invoiced | Xác định xem đã xuất đủ hóa đơn chưa. | Tùy chỉnh Xboss |
| Từ Ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Số tiền khoản vay | Loan Amount | Xem số tiền của khoản vay. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giải ngân | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Công ty | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Tình trạng Giải ngân | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Hợp đồng | Tự lấy | lấy từ Giải ngân | - | Khóa khi theo điều kiện trên màn hình |
| Đối tác | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Chi tiết hoá đơn | Hệ thống điền | - | - | Không sửa tay |
| Hoá đơn | Tự tính | - | - | Luôn sửa được |
| Đã Xuất hoá đơn | Tự tính | - | - | Luôn sửa được |
| Đã xuất đủ Hoá đơn | Người dùng nhập | - | - | Luôn sửa được |
| Từ Ngày | Tự tính | tự tính từ Giải ngân (có lưu) | - | Luôn sửa được |
| Số tiền khoản vay | Tự tính | tự tính từ Giải ngân (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Từ Ngày, Số tiền khoản vay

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
| Giải ngân | Khóa khi theo điều kiện trên màn diện | Không |
| Hợp đồng | Khóa khi theo điều kiện trên màn hình | Không |
| Chi tiết hoá đơn | Không sửa tay | Không |

Chi tiết dòng lãi cho vay

*   Thêm dòng: Chưa xác định [?]
*   Xóa dòng: Chưa xác định [?]
*   Xóa chứng từ: Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mở tại: không có
Ai xem được: không có
Tham số lọc: không có
Nguồn dữ liệu: không có
Điều kiện chọn dòng: không có
Định dạng: không có
Khổ giấy: không có
In nhiều bản ghi ra một tài liệu hay gộp: không có
Ngôn ngữ in: không có
Có lưu bản in thành tệp đính kèm không: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý cho vay được quyền xem, tạo, sửa và xóa bản ghi. Nhóm người dùng kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người dùng, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết hoá đơn | Danh sách dòng con của chứng từ | Phát sinh KT |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-033 | ... | ... | Thấp | ... | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | ... |
| HT-KT-034 | Trường Hóa đơn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | Giữ nguyên. |
| HT-KT-035 | Trường Số tiền đã lập hóa đơn hiện chưa có trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc tính toán nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_lend_interest_line.md](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
