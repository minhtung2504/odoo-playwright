---
title: Hợp đồng Cho Vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.lending.order
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Hợp đồng Cho Vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hợp đồng Cho Vay là chứng từ quản lý các khoản vay của khách hàng.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý cho vay có quyền xem tạo sửa và xóa bản ghi.
- [Quy trình](#quy-trình): Người dùng tạo mới hợp đồng cho vay và cập nhật thông tin chi tiết.
- [Trường và công thức chính](#công-thức-tính): Số lượt thanh toán bằng tổng số bản ghi thanh toán liên kết với hợp đồng.
- [Nút chính](#nút-bấm-và-chức-năng): Hệ thống tự động lấy số thứ tự tiếp theo và gán vào trường Tên.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi số tiền cho vay nhỏ hơn tổng số tiền giải ngân.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hợp đồng Cho Vay: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: -
Các thông tin tự động điền; Thông tin mặc định khi tạo mới
Hệ thống mặc định tính Tài khoản khoản vay và Sổ nhật ký lúc tạo mới. Xem mục Giá trị tự động điền.

#### Hợp đồng Cho Vay: Làm thế nào để biết số lượt thanh toán của hợp đồng?
Cách hỏi khác: -
Cách tính số lượt thanh toán; Xem số lượt thanh toán
Số lượt thanh toán được tính bằng tổng số bản ghi thanh toán có liên kết với Hợp đồng Cho Vay. Ví dụ: Nếu một Hợp đồng Cho Vay có 3 bản ghi thanh toán liên kết, Số lượt thanh toán = 3. Xem mục Công thức tính.

#### Hợp đồng Cho Vay: Hệ thống cấp số cho hợp đồng như thế nào?
Cách hỏi khác: -
Cách cấp số hợp đồng; Định dạng số hợp đồng
Hệ thống tự động cấp số theo chuỗi bắt đầu bằng LLC và có độ dài 5 ký tự. Xem mục Cấu hình trước khi dùng.

#### Hợp đồng Cho Vay: Làm thế nào để tính thuế cho hợp đồng?
Cách hỏi khác: -
Cách tính thuế; Thuế của hợp đồng
Hệ thống xác định các loại thuế dựa trên Sản phẩm và Công ty. Hệ thống lấy danh sách thuế từ Sản phẩm, sau đó lọc theo Công ty của Hợp đồng Cho Vay. Nếu Hợp đồng Cho Vay không có Sản phẩm hoặc không có loại thuế nào được định nghĩa cho Sản phẩm đó tại Công ty, trường Thuế sẽ không có giá trị. Xem mục Công thức tính.

#### Hợp đồng Cho Vay: Nút Tạo mới có tác dụng gì?
Cách hỏi khác: -
Nút Tạo mới làm gì; Chức năng nút Tạo mới
Hệ thống lấy số thứ tự tiếp theo từ chuỗi định danh của Hợp đồng Cho Vay và gán vào trường Tên. Kết quả là Tên thay đổi giá trị và sinh Hợp đồng Cho Vay. Xem mục Nút bấm và chức năng.

#### Hợp đồng Cho Vay: Trường Thuế lấy dữ liệu từ đâu?
Cách hỏi khác: Thuế lấy từ đâu; Cách lấy dữ liệu trường Thuế
Hệ thống lấy danh sách thuế từ Sản phẩm, sau đó lọc theo Công ty của Hợp đồng Cho Vay. Nếu Hợp đồng Cho Vay không có Sản phẩm hoặc không có loại thuế nào được định nghĩa cho Sản phẩm đó tại Công ty, trường Thuế sẽ không có giá trị.
Xem mục Công thức tính.

#### Hợp đồng Cho Vay: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường tự động điền khi tạo mới; Các trường mặc định khi tạo mới
Tài khoản khoản vay và Sổ nhật ký mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Hợp đồng Cho Vay: Ai có quyền tạo và sửa hợp đồng?
Cách hỏi khác: Ai được quyền sửa hợp đồng; Phân quyền cho hợp đồng
Người dùng thuộc nhóm Quản lý cho vay được quyền xem, tạo, sửa và xóa bản ghi đơn vay. Người dùng thuộc nhóm Kế toán chỉ có quyền xem bản ghi đơn vay.
Xem mục Phân quyền.

#### Hợp đồng Cho Vay: Hệ thống có cho phép xóa hợp đồng không?
Cách hỏi khác: Có xóa được hợp đồng không; Cách xóa hợp đồng
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Hợp đồng Cho Vay: Hệ thống có cho phép sửa hợp đồng khi đã lưu không?
Cách hỏi khác: Có sửa được hợp đồng không; Điều kiện sửa hợp đồng
Hệ thống kiểm tra số tiền cho vay của hợp đồng không được nhỏ hơn tổng số tiền giải ngân. Nếu vi phạm, hệ thống hiển thị thông báo: "You must not have the loan amount of the contract less than the total disbursement amount(%)".
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Đường dẫn menu: Invoicing ‣ Loan Mngt. ‣ Lending ‣ Contracts

Các danh mục cần khai báo trước:
*   Tài khoản khoản vay
*   Sổ nhật ký
*   Điều khoản thanh toán lãi vay

Cách cấp số chứng từ: Hệ thống tự động cấp số theo chuỗi bắt đầu bằng LLC và có độ dài 5 ký tự.

## Quy trình

Hợp đồng Cho Vay không có trường trạng thái.

### Quy trình thực hiện
1. Tạo mới hợp đồng cho vay.
2. Cập nhật thông tin chi tiết hợp đồng.
3. Lưu và quản lý dữ liệu hợp đồng.

## Hướng dẫn thao tác

1. Truy cập menu Contracts.
2. Chọn chức năng tạo mới Hợp đồng Cho Vay.
3. Hệ thống cấp số tự động theo định dạng LLC.
4. Kết quả: Hệ thống tạo mới bản ghi với số hợp đồng bắt đầu bằng LLC.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo mới Hợp đồng Cho Vay

Hệ thống tự động thực hiện các bước sau khi tạo mới Hợp đồng Cho Vay:

1. Hệ thống lấy số thứ tự tiếp theo từ chuỗi định danh của Hợp đồng Cho Vay và gán vào trường Tên.
2. Hệ thống sinh Hợp đồng Cho Vay ở trạng thái chưa xác định [?].
3. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Ví dụ minh họa:
Giả sử hệ thống tạo mới một Hợp đồng Cho Vay.
- Trường Tên được hệ thống tự động điền dựa trên chuỗi định danh.
- Hệ thống sinh Hợp đồng Cho Vay.
- Bút toán được ghi nhận theo các tài khoản được cấu hình trên hệ thống.

### Kịch bản tính toán Số lượt thanh toán

Hệ thống tính toán Số lượt thanh toán dựa trên các bản ghi thanh toán liên kết với Hợp đồng Cho Vay.

Ví dụ minh họa:
Giả sử một Hợp đồng Cho Vay có 3 bản ghi thanh toán liên kết.
- Số lượt thanh toán = 3.

Ví dụ minh họa:
Nếu một Hợp đồng Cho Vay không có bất kỳ bản ghi thanh toán nào liên kết.
- Số lượt thanh toán = 0.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (16 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Kế hoạch Giải ngân | Disbursement Plan lines | Lưu trữ danh sách kế hoạch giải ngân. | Tùy chỉnh Xboss |
| Hoàn gốc | Principal Refunds | Lưu trữ danh sách chi tiết dòng hoàn gốc cho vay. | Tùy chỉnh Xboss |
| SL Khoản Giải ngân | Disbursements Count | Hiển thị số lượng dòng hoàn gốc. | Tùy chỉnh Xboss |
| Lãi | Interests | Lưu trữ danh sách chi tiết dòng lãi cho vay. | Tùy chỉnh Xboss |
| Tổng lãi | Interests Count | Hiển thị tổng số lượng dòng lãi. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | Liên kết với các hóa đơn liên quan. | Tùy chỉnh Xboss |
| Khớp Khoản Giải ngân & Thanh toán | Disbursements & Payments Matches | Lưu trữ thông tin khớp khoản giải ngân và thanh toán. | Tùy chỉnh Xboss |
| Khớp Hoàn Gốc & Thanh toán | Refunds & Payments Matches | Lưu trữ thông tin khớp khoản hoàn gốc và thanh toán. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Lưu trữ danh sách các khoản thanh toán. | Tùy chỉnh Xboss |
| Payments Count | Payments Count | Hiển thị số lượng các khoản thanh toán. | Tùy chỉnh Xboss |
| Phân bổ Quản trị | Analytic Distribution | Phân bổ quản trị cho các hóa đơn của hợp đồng. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Account Id | Xác định tài khoản khoản vay. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal Id | Sổ nhật ký dùng để xuất hóa đơn lãi vay. | Tùy chỉnh Xboss |
| Thuế | Tax Ids | - | Tùy chỉnh Xboss |
| Điều khoản thanh toán lãi vay | Payment Term Id | Xác định điều khoản thanh toán lãi vay. | Tùy chỉnh Xboss |
| History | History | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Kế hoạch Giải ngân | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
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
| Điều khoản thanh toán lãi vay | Người dùng nhập | - | - | Luôn sửa được |
| History | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |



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
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy số thứ tự tiếp theo từ chuỗi định danh của Hợp đồng Cho Vay và gán vào trường Tên.
- Dữ liệu tự lấy: Tên lấy từ chuỗi định danh của Hợp đồng Cho Vay
- Kết quả: Tên thay đổi giá trị; sinh Hợp đồng Cho Vay ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Số lượt thanh toán
Số lượt thanh toán được tính bằng tổng số bản ghi thanh toán có liên kết với Hợp đồng Cho Vay.
Công thức: Số lượt thanh toán = Tổng số bản ghi thanh toán liên kết với Hợp đồng Cho Vay.
Số lượt thanh toán được tính dựa trên dữ liệu từ các bản ghi thanh toán hiện có trong hệ thống.

Số dòng hoàn tiền
không có

Số dòng lãi
không có

Số lượng Khoản Giải ngân
không có

Thuế
Hệ thống xác định các loại thuế dựa trên Sản phẩm và Công ty.
Công thức: Thuế = Các loại thuế gắn với Sản phẩm tại Công ty tương ứng.
Hệ thống lấy danh sách thuế từ Sản phẩm, sau đó lọc theo Công ty của Hợp đồng Cho Vay.
Nếu Hợp đồng Cho Vay không có Sản phẩm hoặc không có loại thuế nào được định nghĩa cho Sản phẩm đó tại Công ty, trường Thuế sẽ không có giá trị.
Kết quả cuối cùng được ánh xạ dựa trên Vị trí tài chính của Hợp đồng Cho Vay.

Ví dụ minh họa
Giả sử một Hợp đồng Cho Vay có 3 bản ghi thanh toán liên kết.
Số lượt thanh toán = 3.
Số liệu minh họa.

Ví dụ biên
Nếu một Hợp đồng Cho Vay không có bất kỳ bản ghi thanh toán nào liên kết.
Số lượt thanh toán = 0.
Số liệu minh họa.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Loan amount, Kế hoạch Giải ngân | "You must not have the loan amount of the contract less than the total disbursement amount(%s)." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Kế hoạch Giải ngân | Khóa khi theo điều kiện trên màn hình [?] |
| Khớp Khoản Giải ngân & Thanh toán | Khóa khi luôn khóa trên một số màn hình [?] |
| Khớp Hoàn Gốc & Thanh toán | Khóa khi luôn khóa trên một số màn hình [?] |
| History | Khóa khi luôn khóa trên một số màn hình [?] |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

Điều kiện chỉnh sửa

Hệ thống kiểm tra số tiền cho vay của hợp đồng không được nhỏ hơn tổng số tiền giải ngân. Nếu vi phạm, hệ thống hiển thị thông báo: "You must not have the loan amount of the contract less than the total disbursement amount(%)".

> **Lưu ý:** Hệ thống không cho phép xóa chứng từ ở bất kỳ trạng thái nào do chưa có dữ kiện xác định [?].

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

Mức tin cậy: [Code]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý cho vay được quyền xem, tạo, sửa và xóa bản ghi đơn vay. Người dùng thuộc nhóm Kế toán chỉ có quyền xem bản ghi đơn vay.

Quy tắc lọc bản ghi áp dụng cho mọi người dùng, chỉ cho phép xem dữ liệu của công ty đang chọn. Bản ghi đơn vay có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty.

Các quyền truy cập được gộp từ nhóm người dùng. Người dùng thuộc nhóm Quản lý cho vay có quyền của nhóm Kế toán do nhóm này kế thừa từ nhóm Kế toán.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò của người dùng thuộc nhóm Quản lý cho vay là [?].
Vai trò của người dùng thuộc nhóm Kế toán là [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Kế hoạch Giải ngân | Danh sách dòng con của chứng từ | Kế hoạch Giải ngân |
| Hoàn gốc | Danh sách dòng con của chứng từ | Chi tiết dòng hoàn gốc cho vay |
| Lãi | Danh sách dòng con của chứng từ | Chi tiết dòng lãi cho vay |
| Khớp Khoản Giải ngân & Thanh toán | Danh sách dòng con của chứng từ | Khớp khoản thanh toán Giản ngân Cho Vay |
| Khớp Hoàn Gốc & Thanh toán | Danh sách dòng con của chứng từ | Khớp khoản thanh toán hoàn gốc cho vay |
| Thanh toán | Danh sách dòng con của chứng từ | Thanh toán |
| History | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-023 | Trường Số lượng hoàn tiền không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc tính toán nội bộ. |
| HT-KT-024 | Trường Lãi suất/Số dòng lãi không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên vì trường này không ảnh hưởng đến quy trình nghiệp vụ. |
| HT-KT-025 | Trường Hóa đơn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_lending_order.md](../../_tech/ke_toan_tai_chinh/loan_lending_order.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
