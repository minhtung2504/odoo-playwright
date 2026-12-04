---
title: Chi tiết hoàn gốc khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrow.refund.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết hoàn gốc khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ chi tiết hoàn gốc khoản vay
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản trị khoản vay
- [Quy trình](#quy-trình): Tạo mới và cập nhật thông tin chi tiết hoàn gốc khoản vay
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chi tiết hoàn gốc khoản vay: Hệ thống cấp số chứng từ như thế nào khi tạo mới?
Cách hỏi khác: Số hiệu chứng từ tự động cấp thế nào?
Hệ thống tự động cấp số chứng từ bắt đầu bằng tiền tố BLR và 5 chữ số tiếp theo. Xem mục Cấu hình trước khi dùng.

#### Chi tiết hoàn gốc khoản vay: Có thể chỉnh sửa trường Khớp Thanh toán không?
Cách hỏi khác: Có sửa được Khớp Thanh toán không?; Chỉnh sửa Khớp Thanh toán.
Trường Khớp Thanh toán không cho phép sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết hoàn gốc khoản vay: Làm thế nào để tạo mới một bản ghi hoàn gốc khoản vay?
Cách hỏi khác: Các bước tạo mới hoàn gốc khoản vay; Hướng dẫn tạo mới.
Người dùng truy cập menu Principal Refunds, chọn tạo mới chứng từ và nhập thông tin vào trường Giải ngân rồi nhấn Lưu. Xem mục Tạo mới Chi tiết hoàn gốc khoản vay.

#### Chi tiết hoàn gốc khoản vay: Ai có quyền thực hiện các thao tác trên bản ghi vay và hoàn trả?
Cách hỏi khác: Ai được phép chỉnh sửa khoản vay?; Phân quyền cho nhóm Quản trị khoản vay?
Người dùng thuộc nhóm Quản trị khoản vay có quyền thực hiện các thao tác trên bản ghi vay và hoàn trả.
Xem mục Phân quyền.

#### Chi tiết hoàn gốc khoản vay: Các trường nào bắt buộc phải nhập khi tạo mới?
Cách hỏi khác: Trường nào là bắt buộc?; Cần nhập thông tin gì khi tạo mới?
Trường Giải ngân là trường bắt buộc phải nhập.
Xem mục Tạo mới Chi tiết hoàn gốc khoản vay.

#### Chi tiết hoàn gốc khoản vay: Các trường nào không cho phép chỉnh sửa?
Cách hỏi khác: Trường nào bị khóa?; Có sửa được trường Khớp Thanh toán không?
Trường Giải ngân bị khóa khi theo điều kiện trên màn hình và trường Khớp Thanh toán không cho sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết hoàn gốc khoản vay: Báo cáo Borrowing Loan Refund xem ở đâu?
Cách hỏi khác: Xem báo cáo hoàn trả khoản vay ở đâu?; Đường dẫn báo cáo Borrowing Loan Refund?
Người dùng xem báo cáo tại mục Phân tích với tên Borrowing Loan Refund.
Xem mục Báo cáo liên quan.

#### Chi tiết hoàn gốc khoản vay: Hệ thống có tự động điền giá trị nào không?
Cách hỏi khác: Có trường nào tự nhảy giá trị không?; Giá trị tự động điền?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu theo đường dẫn: Invoicing ‣ Loan Mngt. ‣ Borrowing ‣ Principal Refunds.

Các danh mục cần khai báo trước gồm:
* Giải ngân
* Hợp đồng
* Tiền tệ
* Đối tác
* Công ty
* Sổ nhật ký
* Tài khoản khoản vay

Hệ thống tự động cấp số chứng từ theo quy ước bắt đầu bằng tiền tố BLR.

Không có tham số cần bật.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo mới chi tiết hoàn gốc khoản vay.
2. Cập nhật thông tin chi tiết hoàn gốc khoản vay.
3. Xem chi tiết hoàn gốc khoản vay.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Chi tiết hoàn gốc khoản vay
1. Truy cập menu Principal Refunds.
2. Chọn tạo mới chứng từ Chi tiết hoàn gốc khoản vay.
3. Nhập thông tin vào trường Giải ngân.
4. Lưu chứng từ.
Kết quả: Hệ thống tạo mới chứng từ với số hiệu bắt đầu bằng BLR và có 5 chữ số tiếp theo.

> **Lưu ý:** Trường **Giải ngân** là trường bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản hoàn gốc khoản vay đơn giản
1. Tạo mới chi tiết hoàn gốc khoản vay.
2. Cập nhật thông tin chi tiết hoàn gốc khoản vay.
3. Xem chi tiết hoàn gốc khoản vay.

Hệ thống chưa xác định các trường tự điền [?].
Hệ thống chưa xác định các chứng từ được sinh [?].
Hệ thống chưa xác định các bút toán Nợ/Có [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giải ngân | Disbursement | Chọn kế hoạch giải ngân cho khoản vay. | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | Chọn hợp đồng cho khoản vay. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ cho khoản vay. | Tùy chỉnh Xboss |
| Khớp Thanh toán | Payment Matches | Xem danh sách các khoản thanh toán đã khớp. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Chọn các khoản thanh toán hoàn gốc khoản vay. | Tùy chỉnh Xboss |
| Bút toán Sổ nhật ký | Journal Entries | Xem danh sách các bút toán sổ nhật ký. | Tùy chỉnh Xboss |
| Đối tác | Partner Id | Chọn đối tác cho khoản vay. | Tùy chỉnh Xboss |
| Công ty | Company Id | Nhập công ty quản lý khoản vay. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal Id | Nhập sổ nhật ký cho khoản vay. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Account Id | Chọn tài khoản kế toán cho khoản vay. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giải ngân | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Hợp đồng | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |
| Khớp Thanh toán | Hệ thống điền | - | - | Không sửa tay |
| Thanh toán | Tự tính | - | - | Luôn sửa được |
| Bút toán Sổ nhật ký | Tự tính | - | - | Luôn sửa được |
| Đối tác | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Sổ nhật ký | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |
| Tài khoản khoản vay | Tự lấy | lấy từ Hợp đồng | - | Luôn sửa được |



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
| Giải ngân | Khóa khi theo điều kiện trên màn hình | Không |
| Khớp Thanh toán | Không sửa tay | Không |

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

Truy cập và quyền xem
Người dùng xem báo cáo tại mục Phân tích với tên Borrowing Loan Refund. Quyền xem của người dùng chưa xác định [?].

Tham số lọc
Tham số lọc chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Nguồn dữ liệu chưa xác định [?]. Điều kiện chọn dòng chưa xác định [?].

Định dạng và khổ giấy
Định dạng chưa xác định [?]. Khổ giấy chưa xác định [?].

Gộp bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị khoản vay có quyền xem, tạo, sửa và xóa bản ghi. Nhóm này kế thừa quyền từ nhóm Người dùng kế toán.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm Quản trị khoản vay, chỉ cho phép xem dữ liệu của công ty đang chọn hoặc công ty không xác định [?]. Bản ghi có trường Công ty và hệ thống có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.

Vai trò của người dùng thuộc nhóm Quản trị khoản vay là thực hiện các thao tác trên bản ghi vay và hoàn trả. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Khớp Thanh toán | Danh sách dòng con của chứng từ | Khớp khoản thanh toán hoàn gốc khoản vay |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-016 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc trong các wizard. |
| HT-KT-017 | Trường Chứng từ kế toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc các view chưa được quét. |
| HT-KT-018 | Trường Đối tác không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên. |
| HT-KT-019 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập để lấy giá trị từ đơn hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
