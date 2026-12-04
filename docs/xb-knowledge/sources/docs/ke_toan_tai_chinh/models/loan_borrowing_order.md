---
title: Hợp đồng Vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrowing.order
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Hợp đồng Vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hợp đồng Vay là chứng từ dùng để quản lý các khoản vay và các điều kiện liên quan.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi.
- [Quy trình](#quy-trình): Nháp sang Chờ hóa đơn rồi sang Lên hóa đơn đầy đủ hoặc Không có gì để lên Hoá đơn.
- [Trường và công thức chính](#công-thức-tính): Số lượng dòng lãi bằng số lượng bản ghi trong danh sách dòng lãi.
- [Nút chính](#nút-bấm-và-chức-năng): Nút Tạo mới tự động lấy số thứ tự cho trường Tên và sinh Hợp đồng Vay.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Loan amount hoặc Khoản Giải ngân nếu số tiền vay nhỏ hơn tổng giải ngân.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hợp đồng Vay: Hệ thống tự động lấy thông tin gì khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới; Thông tin mặc định khi tạo hợp đồng vay
Hệ thống tự động lấy số thứ tự cho trường Tên từ chuỗi số của hệ thống. Các trường Tài khoản khoản vay và Sổ nhật ký được mặc định tính lúc tạo mới. Xem mục Nút bấm và chức năng.

#### Hợp đồng Vay: Số hiệu chứng từ được tạo như thế nào?
Cách hỏi khác: Quy tắc cấp số chứng từ; Cách hệ thống đặt số hiệu hợp đồng
Hệ thống tự động cấp số chứng từ với tiền tố BLC và độ dài 5 ký tự. Số thứ tự được lấy từ chuỗi định danh Borrowing Loan Contract Sequence. Xem mục Cấu hình trước khi dùng.

#### Hợp đồng Vay: Làm thế nào để biết số lượng dòng lãi của hợp đồng?
Cách hỏi khác: Cách tính số lượng dòng lãi; Xem số lượng dòng lãi
Hệ thống tính toán dựa trên số lượng bản ghi hiện có trong danh sách dòng lãi của Hợp đồng Vay. Ví dụ: Nếu có 3 bản ghi trong danh sách dòng lãi, số lượng dòng lãi là 3. Xem mục Công thức tính.

#### Hợp đồng Vay: Làm thế nào để biết số lượng thanh toán của hợp đồng?
Cách hỏi khác: Cách tính số lượng thanh toán; Xem tổng số thanh toán
Hệ thống đếm tổng số bản ghi thanh toán có liên kết với Hợp đồng Vay. Xem mục Công thức tính.

#### Hợp đồng Vay: Có thể chỉnh sửa các trường trong nhóm Khoản Giải ngân không?
Cách hỏi khác: Có sửa được Khoản Giải ngân không; Chỉnh sửa trạng thái Khoản Giải ngân
Không. Các trường trong nhóm Khoản Giải ngân bị khóa khi theo điều kiện trên màn hình. Xem mục Sửa và xóa theo trạng trị.

#### Hợp đồng Vay: Số lượng thanh toán được tính như thế nào?
Cách hỏi khác: Cách tính số lượng thanh toán; Công thức tính thanh toán
Xem mục Công thức tính.
Số lượng thanh toán bằng tổng số bản ghi thanh toán có liên kết với Hợp đồng Vay. Ví dụ: Nếu có 2 bản ghi thanh toán liên kết với hợp đồng, hệ thống hiển thị số lượng thanh toán là 2.

#### Hợp đồng Vay: Trường Tài khoản khoản vay và Sổ nhật ký có tự động điền không?
Cách hỏi khác: Tài khoản khoản vay tự điền không; Sổ nhật ký tự điền không
Xem mục Giá trị tự động điền.
Hệ thống mặc định tính giá trị cho Tài khoản khoản vay và Sổ nhật ký lúc tạo mới.

#### Hợp đồng Vay: Ai có quyền quản lý và chỉnh sửa hợp đồng?
Cách hỏi khác: Ai được quyền xem sửa hợp đồng; Phân quyền hợp đồng vay
Xem mục Phân quyền.
Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi. Các quyền truy cập được gộp từ nhóm kế thừa, trong đó nhóm Quản lý khoản vay kế thừa từ nhóm Người dùng kế toán.

#### Hợp đồng Vay: Hệ thống có cho phép sửa Khoản Giải ngân không?
Cách hỏi khác: Có sửa được Khoản Giải ngân không; Chỉnh sửa khoản giải ngân
Xem mục Sửa và xóa theo trạng thái.
Không. Trường Khoản Giải ngân bị khóa khi theo điều kiện trên màn hình.

## Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Loan Mngt. ‣ Borrowing ‣ Contracts để thực hiện các thiết lập.

Người dùng cần khai báo các danh mục sau trước khi sử dụng:
*   Tài khoản khoản vay
*   Sổ nhật ký
*   Điều khoản thanh toán lãi vay

Hệ thống tự động cấp số chứng từ theo quy tắc:
*   Tiền tố: BLC
*   Độ dài: 5 ký tự
*   Số thứ tự được lấy từ chuỗi định danh Borrowing Loan Contract Sequence.

Không có tham số cần bật trước khi sử dụng.

## Quy trình

Nháp -> Chờ hóa đơn -> Lên hoá đơn đầy đủ / Không có gì để lên Hoá đơn

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Chờ hóa đơn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ hóa đơn | Lên hoá đơn đầy đủ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ hóa đơn | Không có gì để lên Hoá đơn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

1. Truy cập menu Contracts.
2. Chọn chức năng tạo mới để khởi tạo Hợp đồng Vay.
3. Hệ thống tự động cấp số chứng từ theo định dạng BLC và số thứ tự tăng dần.
Kết quả: Một bản ghi Hợp đồng Vay mới được tạo với số hiệu bắt đầu bằng BLC.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản 1: Tạo mới Hợp đồng Vay

Hệ thống tự động thực hiện các bước sau khi tạo mới:

1. Hệ thống lấy số thứ tự cho trường Tên từ chuỗi số của hệ thống.
2. Hệ thống cập nhật giá trị cho trường Tên.
3. Hệ thống khởi tạo Hợp đồng Vay ở trạng thái chưa xác định [?].
4. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Tên: [Số thứ tự hệ thống]
- Trạng thái: chưa xác diện [?]

Chứng từ và bút toán:
- Hệ thống sinh Hợp đồng Vay.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (17 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Khoản Giải ngân | Disbursements | Lưu danh sách các khoản giải ngân. | Tùy chỉnh Xboss |
| Hoàn gốc | Principal Refunds | Lưu danh sách các khoản hoàn gốc. | Tùy chỉnh Xboss |
| SL Khoản Giải ngân | Refund Lines Count | Hiển thị số lượng khoản giải ngân. | Tùy chỉnh Xboss |
| Lãi | Interests | Lưu danh sách các khoản lãi. | Tùy chỉnh Xboss |
| Tổng lãi | Interests Count | Hiển thị tổng số tiền lãi. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | Lưu danh sách các hóa đơn. | Tùy chỉnh Xboss |
| Khớp Khoản Giải ngân & Thanh toán | Disbursements & Payments Matches | Lưu danh sách các bản khớp giải ngân và thanh toán. | Tùy chỉnh Xboss |
| Khớp Hoàn Gốc & Thanh toán | Refunds & Payments Matches | Lưu danh sách các bản khớp hoàn gốc và thanh toán. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Lưu danh sách các khoản thanh toán. | Tùy chỉnh Xboss |
| Payments Count | Payments Count | Hiển thị số lượng các khoản thanh toán. | Tùy chỉnh Xboss |
| Phân bổ Quản trị | Analytic Distribution | Lưu cấu hình phân bổ quản trị. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Account Id | Lưu tài khoản kế toán cho khoản vay. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal Id | Lưu sổ nhật ký dùng cho hóa đơn lãi vay. | Tùy chỉnh Xboss |
| Thuế | Tax Ids | Lưu danh sách các loại thuế. | Tùy chỉnh Xboss |
| Tình trạng Hoá đơn | Billing Status | Hiển thị tình trạng hóa đơn. | Tùy chỉnh Xboss |
| Điều khoản thanh toán lãi vay | Payment Term Id | Lưu điều khoản thanh toán cho lãi vay. | Tùy chỉnh Xboss |
| History | History | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Khoản Giải ngân | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Hoàn gốc | Người dùng nhập | - | - | Luôn sửa được |
| SL Khoản Giải ngân | Tự tính | tự tính từ Hoàn gốc | - | Luôn sửa được |
| Lãi | Người dùng nhập | - | - | Luôn sửa được |
| Tổng lãi | Tự tính | tự tính từ Lãi | - | Luôn sửa được |
| Hoá đơn | Người dùng nhập | - | - | Luôn sửa được |
| Khớp Khoản Giải ngân & Thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Khớp Hoàn Gốc & Thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Payments Count | Tự tính | tự tính từ Thanh toán | - | Luôn sửa được |
| Phân bổ Quản trị | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản khoản vay | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Thuế | Tự tính | tự tính từ Product id, Company id (có lưu) | - | Luôn sửa được |
| Tình trạng Hoá đơn | Người dùng nhập | - | - | Luôn sửa được |
| Điều khoản thanh toán lãi vay | Người dùng nhập | - | - | Luôn sửa được |
| History | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |

### Trường lựa chọn

Giá trị của Tình trạng Hoá đơn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có gì để lên Hoá đơn | - |
| Chờ hóa đơn | - |
| Lên hoá đơn đầy đủ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Tài khoản khoản vay: mặc định tính lúc tạo mới [Code]
- Sổ nhật ký: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thuế

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự cho trường Tên từ chuỗi số của hệ thống.
- Dữ liệu tự lấy: Tên lấy từ chuỗi số của hệ thống
- Kết quả: Tên đổi giá trị; sinh Hợp đồng Vay ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Số lượng dòng lãi
Công thức: Số lượng dòng lãi = Số lượng bản ghi trong danh sách dòng lãi.
Hệ thống tính toán dựa trên số lượng bản ghi hiện có trong danh sách dòng lãi của Hợp đồng Vay.

Số lượng thanh toán
Công thức: Số lượng thanh toán = Tổng số bản ghi thanh toán liên quan đến Hợp đồng Vay.
Hệ thống đếm tổng số bản ghi thanh toán có liên kết với Hợp đồng Vay.

Số lượng dòng hoàn tiền
Công thức: không có.

Thuế
Công thức: không có.

Số lượng Khoản Giải ngân
Công thức: không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Loan amount, Khoản Giải ngân | "You must not have the loan amount of the contract less than the total disbursement amount(%s)." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Khoản Giải ngân | Khóa khi theo điều kiện trên màn hình | Không |
| Khớp Khoản Giải ngân & Thanh toán | Khóa khi luôn khóa trên một số màn hình | Không |
| Khớp Hoàn Gốc & Thanh toán | Khóa khi luôn khóa trên một số màn hình | Không |
| History | Khóa khi luôn khóa trên một số màn hình | Không |

Chi tiết điều kiện:
*   Thêm/Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra số tiền vay của hợp đồng không được nhỏ hơn tổng số tiền giải ngân. Nếu vi phạm, hệ thống hiển thị thông báo: "You must not have the loan amount of the contract less than the total disbursement amount(%)."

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
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi. Quy tắc lọc áp dụng cho mọi người cho phép chỉ thấy dữ liệu của công ty đang chọn. Bản ghi Khoản vay có trường Công ty và có quy tắc lọc theo công ty. Các quyền truy cập được gộp từ nhóm kế thừa, trong đó nhóm Quản lý khoản vay kế thừa từ nhóm Người dùng kế toán. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Khoản Giải ngân | Danh sách dòng con của chứng từ | Kế hoạch Giải ngân |
| Hoàn gốc | Danh sách dòng con của chứng từ | Chi tiết hoàn gốc khoản vay |
| Lãi | Danh sách dòng con của chứng từ | Chi tiết lãi suất khoản vay |
| Khớp Khoản Giải ngân & Thanh toán | Danh sách dòng con của chứng từ | Khớp thanh toán giải ngân vay |
| Khớp Hoàn Gốc & Thanh toán | Danh sách dòng con của chứng từ | Khớp khoản thanh toán hoàn gốc khoản vay |
| Thanh toán | Danh sách dòng con của chứng từ | Thanh toán |
| History | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-012 | Trường Hoàn tiền gốc không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrowing_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrowing_order.md](../../_tech/ke_toan_tai_chinh/loan_borrowing_order.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
