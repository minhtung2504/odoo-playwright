---
title: Chi tiết lãi suất khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrow.interest.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết lãi suất khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý lãi suất của khoản vay
- [Ai thao tác](#phân-quyền): Người dùng quản lý lãi suất khoản vay
- [Quy trình](#quy-trình): Xem chi tiết lãi suất và các thông tin liên quan
- [Trường và công thức chính](#công-thức-tính): Từ Ngày bằng Ngày lãi cuối cùng của Giải ngân
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chi tiết lãi suất khoản vay: Hệ thống cấp số chứng từ tự động như thế nào?
Cách hỏi khác: Quy tắc cấp số chứng từ là gì?; Số chứng từ tự động cấp thế nào?
Hệ thống tự động cấp số chứng từ theo quy tắc BLI00001 với tiền tố BLI và độ dài 5 ký tự. Xem mục Cấu hình trước khi dùng.

#### Chi tiết lãi suất khoản vay: Khi lưu chứng từ, trường Từ Ngày được tính toán như thế nào?
Cách hỏi khác: Từ Ngày tự động điền thế nào?; Cách tính Từ Ngày?
Từ Ngày được lấy từ trường Ngày lãi cuối cùng của Giải ngân. Ví dụ: Nếu Giải ngân có Ngày lãi cuối cùng là 01/01/2023 thì Từ Ngày sẽ là 01/01/2023. Xem mục Công thức tính.

#### Chi tiết lãi suất khoản vay: Làm thế nào để tạo mới chứng từ lãi suất?
Cách hỏi khác: Cách tạo mới chứng từ lãi suất?; Các bước tạo mới?
Người dùng truy cập menu Interests, nhấn nút tạo mới và nhập thông tin vào trường Giải ngân. Xem mục Hướng dẫn thao tác.

#### Chi tiết lãi suất khoản vay: Tại sao trường Chi tiết Hoá đơn không cho sửa?
Cách hỏi khác: Tại sao không sửa được Chi tiết Hoá đơn?; Trường Chi tiết Hoá đơn bị khóa?
Trường Chi tiết Hoá đơn không cho sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết lãi suất khoản vay: Trường Từ Ngày có tự động điền không?
Cách hỏi khác: Từ Ngày có tự động lấy giá trị không; Từ Ngày lấy từ đâu
Trường Từ Ngày tự động lấy giá trị từ trường Ngày lãi cuối cùng của Giải ngân khi lưu chứng từ. Người dùng không thể sửa lại giá trị này.
Xem mục Giá trị tự động điền.

#### Chi tiết lãi suất khoản vay: Ai có quyền tạo và chỉnh sửa chứng từ lãi suất?
Cách hỏi khác: Ai được phép tạo chứng từ lãi suất; Phân quyền cho chứng từ lãi suất
Người dùng thuộc nhóm Quản trị khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Kế toán chỉ có quyền xem.
Xem mục Phân quyền.

#### Chi tiết lãi suất khoản vay: Báo cáo lãi suất lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo lãi suất; Báo cáo lãi suất hiển thị gì
Báo cáo hiển thị dữ liệu từ danh sách các khoản vay.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Loan Mngt. ‣ Borrowing ‣ Interests.

Các danh mục cần khai báo trước:
* Giải ngân
* Công ty
* Hợp đồng
* Đối tác
* Tiền tệ

Hệ thống tự động cấp số chứng từ theo quy tắc: BLI00001.

Số chứng từ được cấp dựa trên tiền tố BLI và độ dài 5 ký tự.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Xem chi tiết lãi suất của khoản vay.
2. Xem các thông tin liên quan đến lãi suất.

## Hướng dẫn thao tác

1. Truy cập menu Interests.
2. Nhấn nút tạo mới để khởi tạo chứng từ.
3. Nhập thông tin vào trường Giải ngân.
4. Lưu chứng từ để hệ thống cấp số tự động theo quy ước BLI [Code].

Kết quả: Hệ thống tạo mới chứng từ với số thứ tự bắt đầu bằng BLI và yêu cầu nhập trường Giải ngân.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản xem chi tiết lãi suất khoản vay

Người dùng xem chi tiết lãi suất của một khoản vay cụ thể để kiểm tra thông tin lãi suất phát sinh.

1. Truy cập vào danh sách Giải ngân và chọn một bản ghi.
2. Hệ thống hiển thị thông tin liên quan đến lãi suất.
3. Hệ thống tự động điền trường Từ Ngày dựa trên giá trị của trường Ngày lãi cuối cùng từ bản ghi Giải ngân được chọn.
4. Ví dụ: Nếu Giải ngân có Ngày lãi cuối cùng là 01/01/2023 (số liệu minh họa), khi chọn Giải ngân này, hệ thống sẽ hiển thị Từ Ngày là 01/01/2023.

Chứng từ được sinh: Không có.
Bút toán: Không có.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giải ngân | Disbursement | Chọn kế hoạch giải ngân tương ứng. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Tình trạng Giải ngân | Disbursement Status | Xem trạng thái giải ngân. | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | Chọn hợp đồng liên quan. | Tùy chỉnh Xboss |
| Đối tác | Partner Id | Nhập đối tác liên quan. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Chi tiết Hoá đơn | Bill Lines | Xem chi tiết các dòng hóa đơn. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | - | Tùy chỉnh Xboss |
| Giá trị Lên Hoá đơn | Billed Amount | Xem giá trị đã lên hóa đơn. | Tùy chỉnh Xboss |
| Giá trị Chờ lên Hoá đơn | To Bill Amount | Xem giá trị còn chờ lên hóa đơn. | Tùy chỉnh Xboss |
| Lên hoá đơn đầy đủ | Fully Billed | Xác định xem đã lên hóa đơn đầy đủ chưa. | Tùy chỉnh Xboss |
| Từ Ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giải ngân | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Công ty | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Tình trạng Giải ngân | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Hợp đồng | Tự lấy | lấy từ Giải ngân | - | Khóa khi theo điều kiện trên màn hình |
| Đối tác | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Chi tiết Hoá đơn | Hệ thống điền | - | - | Không sửa tay |
| Hoá đơn | Tự tính | - | - | Luôn sửa được |
| Giá trị Lên Hoá đơn | Tự tính | - | - | Luôn sửa được |
| Giá trị Chờ lên Hoá đơn | Tự tính | - | - | Luôn sửa được |
| Lên hoá đơn đầy đủ | Người dùng nhập | - | - | Luôn sửa được |
| Từ Ngày | Tự tính | tự tính từ Giải ngân (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Từ Ngày

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Từ Ngày lấy từ trường Ngày lãi cuối cùng của Giải ngân.

Công thức:
Từ Ngày = Ngày lãi cuối cùng của Giải ngân.

Làm tròn: Không có.
Ngày: Tính cả ngày đầu và ngày cuối.
Tỷ giá: Không có.
Trường hợp biên: Không có.

Ví dụ minh họa:
Giả sử Giải ngân có Ngày lãi cuối cùng là 01/01/2023. Khi chọn Giải ngân này, Từ Ngày sẽ là 01/01/2023.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Giải ngân | Khóa khi theo điều kiện trên màn hình | Không |
| Hợp đồng | Khóa khi theo điều kiện trên màn hình | Không |
| Chi tiết Hoá đơn | Không sửa tay | Không |

Chi tiết thêm/xóa:
Chưa xác định [?]

Chi tiết xóa chứng từ:
Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Truy cập và quyền xem
Người dùng xem báo cáo tại mục Phân tích. Quyền xem được xác định dựa trên quyền truy cập của người dùng đối với dữ liệu khoản vay.

Tham số lọc
Không có.

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo hiển thị dữ liệu từ danh sách các khoản vay.

Định dạng và khổ giấy
Không có.

Gộp bản ghi
Không có.

Ngôn ngữ in
Không có.

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép thấy dữ liệu của công ty đang chọn. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống hỗ trợ chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết Hoá đơn | Danh sách dòng con của chứng từ | Phát sinh KT |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-020 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | Giữ nguyên. |
| HT-KT-021 | Trường Hóa đơn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ hoặc chưa được gán vào giao diện. |
| HT-KT-022 | Trường Billed Amount và Fully Billed hiện diện trong mô hình nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì các trường này có thể được sử dụng cho mục đích kỹ thuật hoặc tính toán nội bộ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
