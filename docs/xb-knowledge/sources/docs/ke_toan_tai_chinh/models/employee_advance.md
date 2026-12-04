---
title: Tạm ứng nhân viên
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: employee.advance
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Tạm ứng nhân viên

Tạm ứng nhân viên là chứng từ dùng để quản lý các khoản tiền nhân viên đề nghị nhận trước để phục vụ công việc. Nhân viên và bộ phận kế toán sử dụng chứng từ này để theo dõi quá trình phê duyệt, thanh toán và hoàn ứng. Chứng từ có các trạng thái chính gồm Cần Nộp, Đã Trình, Đã phê duyệt, Bị từ chối, Hoàn thành và Đã hủy.

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Tạm ứng nhân viên dùng để quản lý các yêu cầu và thanh toán tiền tạm ứng cho nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Cần Nộp -> Đã Trình -> Đã phê duyệt / Bị từ chối -> Hoàn thành / Đã hủy
- [Trường và công thức chính](#công-thức-tính): Số dư: Tổng số tiền được duyệt - Tổng số tiền đã thanh toán (không tính các khoản thanh toán ở trạng thái Hủy)
- [Nút chính](#nút-bấm-và-chức-năng): Cập nhật phân bổ phân tích, Xem phiếu hoàn ứng, Xem phân tích dự án, Xem thanh toán, Xem danh sách giải ngân, Xem yêu cầu mua hàng, Mở bảng tính chi phí công việc
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tạm ứng nhân viên: Làm thế nào để xem các phiếu hoàn ứng?
Cách hỏi khác: Xem hoàn ứng; Xem danh sách hoàn ứng
Nhấn nút Xem hoàn ứng khi SL Hoàn ứng là 0. Hệ thống xác định danh sách các phiếu hoàn ứng liên quan đến các dòng tạm ứng của chứng từ hiện tại. Nếu danh sách có nhiều hơn 1 phiếu, hệ thống mở cửa sổ danh sách các phiếu này. Nếu danh sách chỉ có 1 phiếu, hệ thống mở trực tiếp giao diện biểu mẫu của phiếu hoàn ứng đó.
Xem mục Hướng dẫn thao tác.

#### Tạm ứng nhân viên: Làm thế nào để xem yêu cầu mua hàng còn mở?
Cách hỏi khác: Xem yêu cầu mua hàng; Xem danh sách yêu cầu mua hàng
Nhấn nút Xem yêu cầu mua hàng còn mở khi SL Yêu cầu mua hàng là 0. Hệ thống mở cửa sổ danh sách yêu cầu mua hàng với bộ lọc lọc theo các yêu cầu mua hàng có trong chứng từ hiện tại. Hệ thống thiết lập chế độ không cho phép tạo mới và không cho phép xóa trong cửa sổ yêu cầu mua hàng.
Xem mục Nút bấm và chức năng.

#### Tạm ứng nhân viên: Làm thế nào để xem danh sách giải ngân?
Cách hỏi khác: Xem giải ngân; Xem danh sách giải ngân
Nhấn nút Xem danh sách giải ngân khi Loan Disbursement Count là 0. Hệ thống xác định hành động mở cửa sổ xem danh sách giải ngân liên quan đến chứng từ hiện tại. Hệ thống lọc danh sách giải ngân dựa trên ID của chứng từ Tạm ứng nhân viên. Nếu số lượng giải ngân bằng 1, hệ thống hiển thị trực tiếp giao diện biểu mẫu của bản ghi giải ngân đầu tiên.
Xem mục Nút bấm và chức năng.

#### Tạm ứng nhân viên: Làm thế nào để tính số tiền còn lại?
Cách hỏi khác: Cách tính số tiền còn lại; Công thức số tiền còn lại
Số tiền còn lại được tính bằng công thức: `max(0, Tổng số tiền được duyệt - Số tiền đã thanh toán)`. Nếu kết quả phép tính là số âm, hệ thống lấy giá trị 0. Ví dụ: Nếu Tổng số tiền được duyệt là 1.000.000 VNĐ và Số tiền đã thanh toán là 400.000 VNĐ, thì Số tiền còn lại là 600.000 VNĐ.
Xem mục Công thức tính.

#### Tạm ứng nhân viên: Làm thế nào để tính số dư?
Cách hỏi khác: Cách tính số dư; Công thức số dư
Số dư được tính bằng công thức: `Tổng số tiền được duyệt - Tổng số tiền đã thanh toán (không tính các khoản thanh toán ở trạng thái Hủy)`.
Ví dụ: Nếu Tổng số tiền được duyệt là 1.000.000 VNĐ và Số tiền đã thanh toán là 400.000 VNĐ, thì Số dư là 600.000 VNĐ.
Xem mục Công thức tính.

#### Tạm ứng nhân viên: Tại sao không thể sửa Ngày đề nghị khi trạng thái đã qua bước Cần Nộp?
Cách hỏi khác: Tại sao không sửa được ngày đề nghị; Khóa ngày đề nghị
Hệ thống khóa trường Ngày đề nghị khi trạng thái của chứng từ khác Cần Nộp.
Xem mục Sửa và xóa theo trạng thái.

#### Tạm ứng nhân viên: Làm thế nào để thực hiện thanh toán?
Cách hỏi khác: Bấm nút Pay; Thực hiện thanh toán
Nhấn nút Pay khi trạng thái không thuộc (validate, Hoàn thành) hoặc Số dư là 0. Hệ thống thực hiện thanh toán.
Xem mục Thanh toán.

#### Tạm ứng nhân viên: Số tiền còn lại tính thế nào?
Cách hỏi khác: Cách tính số tiền còn lại; Công thức tính số tiền còn lại
Số tiền còn lại được tính bằng giá trị lớn nhất giữa 0 và kết quả của phép tính (Tổng số tiền được duyệt - Số tiền đã thanh toán).
Xem mục Công thức tính.

#### Tạm ứng nhân viên: Trường Tiền tệ lấy dữ liệu từ đâu?
Cách hỏi khác: Tiền tệ tự động lấy từ đâu; Trường Tiền tệ có sửa được không
Trường Tiền tệ lấy từ tiền tệ của công ty, nếu không có thì lấy từ tiền tệ mặc định của hệ thống.
Xem mục Công thức tính.

#### Tạm ứng nhân viên: Số lượng tài liệu được tính như thế nào?
Cách hỏi khác: Cách tính số lượng tài liệu
Số lượng tài liệu bằng tổng số lượng tài liệu chính cộng với số lượng tài liệu bổ sung.
Xem mục Công thức tính.

#### Tạm ứng nhân viên: Ai có quyền xem báo cáo BM.01TT - Advance Request Report?
Cách hỏi khác: Quyền xem báo cáo BM.01TT
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Tạm ứng nhân viên: Hệ thống có tự động tạo hoạt động gì không?
Cách hỏi khác: Tự động tạo hoạt động gì?
Hệ thống tự động tạo hoạt động Tạo hoạt động: Thanh toán Tạm ứng khi bản ghi Tạm ứng nhân viên được cập nhật hoặc tạo mới nếu trạng thái của bản ghi là Đã xác nhận.
Xem mục Tự động chạy và thông báo.

#### Tạm ứng nhân viên: Có thể xóa chứng từ khi nào?
Cách hỏi khác: Điều kiện xóa chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Employee Advance ‣ Requests/Declarations ‣ Advances hoặc Invoicing ‣ Advance & Expense & RFPs ‣ Advances.

Các danh mục cần khai báo trước:
* Người đề nghị
* Chức vụ
* Phòng ban
* Công ty
* Sổ nhật ký tạm ứng nhân viên
* Tiền tệ
* Người chịu trách nhiệm
* Yêu cầu mua hàng
* Tự động điền
* Gói thầu

Cách cấp số chứng từ: không có.

## Quy trình

Cần Nộp -> Đã Trình -> Đã phê duyệt / Bị từ chối -> Hoàn thành / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Cần Nộp | Đã Trình | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã Trình | Đã phê duyệt | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã Trình | Bị từ chối | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã phê duyệt | Hoàn thành | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Cần Nộp | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

1. Truy cập menu Advances để tạo mới chứng từ Tạm ứng nhân viên.
2. Nhập các thông tin bắt buộc gồm: Ngày đề nghị, Người đề nghị và Tiền tệ.
3. Nhấn nút Create Payment (điều kiện hiển thị theo quy định trên màn hình).
4. Hệ thống tạo mới chứng từ.

### Thanh toán
1. Nhấn nút Pay khi trạng thái không thuộc (validate, Hoàn thành) hoặc Số dư là 0.
2. Hệ thống thực hiện thanh toán.

### Điều chỉnh và Phân bổ
1. Nhấn nút Adjust Approved Amount (điều kiện hiển thị theo quy định trên màn hình) để điều chỉnh số tiền đã duyệt.
2. Nhấn nút Allocate Payments (điều kiện hiển thị theo quy định trên màn hình) để phân bổ thanh toán.

### Xem báo cáo và Phân tích
1. Nhấn nút Xem thanh toán để xem các khoản thanh toán.
2. Nhấn nút Xem phân tích dự án để xem phân tích dự án.
3. Nhấn nút Cập nhật phân bổ phân tích khi trạng thái khác Cần Nộp để cập nhật phân bổ phân tích.

### Quản lý tài liệu
1. Nhấn nút Xem tệp đính kèm khi Số lượng tài liệu là 0 để mở tệp đính kèm.
2. Nhấn nút Export List Attachment Files để xuất danh sách tệp đính kèm.
3. Nhấn nút Download ZIP File để tải xuống tệp nén.

### Các thao tác khác
1. Nhấn nút Reconcile (điều kiện hiển thị theo quy định trên màn hình) để đối soát.
2. Nhấn nút Remove (điều kiện hiển thị theo quy định trên màn hình) để xóa.
3. Nhấn nút Xem hoàn ứng khi SL Hoàn ứng là 0 để xem các khoản hoàn ứng.
4. Nhấn nút Mở bảng chi phí công việc khi SL Dự toán chi phí - PAKD là 0 để mở bảng chi phí công việc.
5. Nhấn nút Mở các dòng chi phí công việc khi SL Mục chi phí là 0 để mở các dòng chi phí công việc.
6. Nhấn nút Mở yêu cầu mua hàng khi SL Yêu cầu mua hàng là 0 để mở yêu cầu mua hàng.
7. Nhấn nút Xem giải ngân cho vay khi Loan Disbursement Count là 0 để xem các khoản giải ngân cho vay.
8. Nhấn nút Create Disbursement (điều kiện hiển thị theo quy định trên màn hình) hoặc Add Disbursement (điều kiện hiển thị theo quy định trên màn hình) để tạo hoặc thêm khoản giải ngân.

## Kịch bản minh họa

Nhân viên tạo yêu cầu Tạm ứng nhân viên với trạng thái Cần Nộp. Hệ thống tự động lấy Tiền tệ từ tiền tệ của công ty hoặc tiền tệ mặc định của hệ thống. Nhân viên nhập các dòng sản phẩm, hệ thống tự động tính toán Tổng số tiền và Tổng số tiền được duyệt dựa trên tổng các dòng trong danh sách dòng của chứng từ.

Nhân viên thực hiện các bước sau:
1. Tạo chứng từ với trạng thái Cần Nộp.
2. Chuyển sang trạng thái Đã Trình (Chưa xác định [?] nút hoặc điều kiện).
3. Chuyển sang trạng thái Đã phê duyệt (Chưa xác định [?] nút hoặc điều kiện).
4. Chuyển sang trạng thái Hoàn thành (Chưa xác định [?] nút hoặc điều kiện).

Tại thời điểm trạng thái là Đã phê duyệt, giả sử các thông số sau (số liệu minh họa):
- Tổng số tiền được duyệt: 1.000.000 VNĐ
- Số tiền đã thanh toán: 400.000 VNĐ
- Số tiền còn lại: 600.000 VNĐ (Hệ thống tính toán bằng công thức: `max(0, Tổng số tiền được duyệt - Số tiền đã thanh toán)`)
- Số dư: 600.000 VNĐ (Hệ thống tính toán bằng công thức: `Tổng số tiền được duyệt - Tổng số tiền đã thanh toán`)

Nhân viên nhấn nút Xem phiếu hoàn ứng để kiểm tra các phiếu hoàn ứng liên quan đến các dòng tạm ứng của chứng từ hiện tại. Hệ thống kiểm tra điều kiện Số lượng tài liệu (Số lượng tài liệu chính cộng với số lượng tài liệu bổ sung) và SL Hoàn ứng phải bằng 0 để hiển thị danh sách phiếu.

> **Lưu ý:** Hệ thống thực hiện tạo Chi tiết phân bổ nguồn vốn khi thực hiện các thao tác liên quan đến Tạm ứng nhân viên.

### Kịch bản 2: Tạm ứng nhân viên và cập nhật phân bổ phân tích

Nhân viên tạo chứng từ Tạm ứng nhân viên và thực hiện các bước chuyển trạng thái từ Cần Nộp qua Đã Trình và Đã phê duyệt (Chưa xác định [?] nút hoặc điều kiện).

Sau khi chứng từ ở trạng thái Đã phê duyệt, nhân viên nhấn nút Cập nhật phân bổ phân tích. Hệ thống thực hiện các bước sau:
1. Kiểm tra nếu trường Phân bổ phân tích của chứng từ trống thì bỏ qua.
2. Kiểm tra nếu chứng từ có các dòng thì thực hiện cập nhật.
3. Xác định các dòng có Phân bổ phân tích và có liên kết với Bảng giá thành công việc hoặc Dòng chi phí công việc.
4. Tính toán lại Phân bổ phân tích cho các dòng xác định ở bước 3.
5. Cập nhật Phân bổ phân tích cho các dòng còn lại từ trường Phân bổ phân tích của chứng từ.

Kết quả là Phân bổ phân tích của các dòng thay đổi, không sinh chứng từ mới. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Nhân viên có thể nhấn nút Xem phân tích dự án để xem danh sách tài khoản phân tích dự án thuộc dự án của phiếu này (Chưa xác định [?] điều kiện và kết quả).

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (48 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã | Code | Định danh cho yêu cầu. | Tùy chỉnh Xboss |
| Ngày đề nghị | Requested Date | Ngày gửi yêu cầu. | Tùy chỉnh Xboss |
| Người đề nghị | Requestor | Nhân viên thực hiện yêu cầu. | Tùy chỉnh Xboss |
| Chức vụ | Job Position | Chức vụ của người đề nghị. | Tùy chỉnh Xboss |
| Phòng ban | Department | Phòng ban của người đề nghị. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý yêu cầu. | Tùy chỉnh Xboss |
| Sổ nhật ký tạm ứng nhân viên | Employee Advance Journal | Sổ nhật ký dành cho tạm ứng nhân viên. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ của yêu cầu. | Tùy chỉnh Xboss |
| Chi tiết tạm ứng | Advance Lines | Danh sách chi tiết tạm ứng. | Tùy chỉnh Xboss |
| Kiểm tra tài khoản tạm ứng nhân viên | Check Account Advance Employee | Technical field, used to warn the user to set up an Advance Account on the employee or company. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Danh sách các phiếu thanh toán. | Tùy chỉnh Xboss |
| Tình trạng thanh toán | Payment Status | Trạng thái thanh toán hiện tại. | Tùy chỉnh Xboss |
| Có thanh toán chưa thanh toán | Has Outstanding Payments | Cảnh báo các thanh toán chưa hoàn tất. | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái phê duyệt của yêu cầu. | Tùy chỉnh Xboss |
| Tổng số tiền | Total Amount | Tổng số tiền yêu cầu. | Tùy chỉnh Xboss |
| Tổng số tiền được duyệt | Total Approved Amount | Tổng số tiền được phê duyệt. | Tùy chỉnh Xboss |
| Số dư | Balance | Số dư còn lại cần thanh toán. | Tùy chỉnh Xboss |
| Số lượng tài liệu | Document Count | Số lượng tài liệu đính kèm. | Tùy chỉnh Xboss |
| Người chịu trách nhiệm | Responsible | Người chịu trách nhiệm xử lý. | Tùy chỉnh Xboss |
| Số tiền cấn trừ | Reconcile Amount | Số tiền dùng để cấn trừ. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Trạng thái hoạt động của yêu cầu. | Tùy chỉnh Xboss |
| Ngày trả | Date Return | Ngày hoàn trả tiền. | Tùy chỉnh Xboss |
| Được chỉnh sửa bởi người dùng hiện tại | Is Editable By Current User | Quyền chỉnh sửa của người dùng. | Tùy chỉnh Xboss |
| SL thanh toán | Payments Count | Số lượng phiếu thanh toán. | Tùy chỉnh Xboss |
| Tham chiếu thanh toán | Payment Reference | Số tham chiếu thanh toán. | Tùy chỉnh Xboss |
| Tài liệu chính | Main Attachments | Các tài liệu chính. | Tùy chỉnh Xboss |
| Tài liệu đính kèm bổ sung | Additional Attachments | - | Tùy chỉnh Xboss |
| PHÂN BỔ NGUỒN VỐN | Allocated Payments | Danh sách phân bổ nguồn vốn. | Tùy chỉnh Xboss |
| Tài khoản phân tích | Analytic Accounts | Các tài khoản phân tích. | Tùy chỉnh Xboss |
| Chi tiết tạm ứng | Expense Advance Lines | Danh sách chi tiết tạm ứng. | Tùy chỉnh Xboss |
| SL Hoàn ứng | Reimbursement Count | Số lượng yêu cầu hoàn ứng. | Tùy chỉnh Xboss |
| Hoàn ứng | Reimbursements | Danh sách các yêu cầu hoàn ứng. | Tùy chỉnh Xboss |
| Widget Công nợ Có/Nợ chưa đối soát | Outstanding Credits Debits Widget | Widget hiển thị công nợ chưa đối soát. | Tùy chỉnh Xboss |
| Có các khoản cấn trừ | Has Outstanding | Cảnh báo các khoản cấn trừ. | Tùy chỉnh Xboss |
| Chi tiết thanh toán | Payments Widget | Widget hiển thị chi tiết thanh toán. | Tùy chỉnh Xboss |
| Số tiền còn lại | Residual Amount | Số tiền còn lại sau thanh toán. | Tùy chỉnh Xboss |
| Đã tạo UNC chưa ? | Is Payment Order Created | Trạng thái tạo lệnh thanh toán. | Tùy chỉnh Xboss |
| Giải ngân vay | Loan Disbursements | Danh sách các khoản giải ngân. | Tùy chỉnh Xboss |
| Loan Disbursement Count | Loan Disbursement Count | Số lượng khoản giải ngân. | Tùy chỉnh Xboss |
| Loại | Workflow Type | Loại quy trình phê duyệt. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Material Purchase Requisition | Chọn yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Tự động điền | Auto-complete | Hệ thống tự động điền yêu cầu mua hàng. | Tùy chỉnh Xboss |
| YCMH hợp lệ | Available Material Requisition Ids | Danh sách yêu cầu mua hàng hợp lệ. | Tùy chỉnh Xboss |
| SL Yêu cầu mua hàng | Material Purchase Requisition Count | Số lượng yêu cầu mua hàng. | Tùy chỉnh Xboss |
| SL Dự toán chi phí - PAKD | Job Sheet Count | Số lượng dự toán chi phí - PAKD. | Tùy chỉnh Xboss |
| SL Mục chi phí | Job Cost Line Count | Số lượng mục chi phí. | Tùy chỉnh Xboss |
| Hạn thanh toán theo hợp đồng | Contract Due Date | Ngày hạn thanh toán theo hợp đồng. | Tùy chỉnh Xboss |
| Gói thầu | Subcontractor Job | Chọn gói thầu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã | Hệ thống điền | mặc định / | Khi Trạng thái là Cần Nộp | Không sửa tay |
| Ngày đề nghị | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Khóa khi Trạng thái khác Cần Nộp |
| Người đề nghị | Người dùng nhập | mặc định _get_default_employee | Luôn bắt buộc | Khóa khi Trạng thái khác Cần Nộp |
| Chức vụ | Tự tính | tự tính từ Người đề nghị (có lưu) | - | Luôn sửa được |
| Phòng ban | Tự tính | tự tính từ Người đề nghị (có lưu) | - | Khóa khi Trạng thái khác Cần Nộp |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Cần Nộp |
| Sổ nhật ký tạm ứng nhân viên | Người dùng nhập | mặc định _get_default_journal | - | Khóa khi Trạng thái là Hoàn thành |
| Tiền tệ | Tự tính | tự tính từ Công ty, Người đề nghị (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Cần Nộp |
| Chi tiết tạm ứng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Cần Nộp |
| Kiểm tra tài khoản tạm ứng nhân viên | Tự tính | tự tính từ Người đề nghị | - | Luôn sửa được |
| Thanh toán | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng thanh toán | Tự tính | tự tính từ Số dư, Tổng số tiền, Trạng thái, Có thanh toán chưa thanh toán (có lưu) | - | Luôn sửa được |
| Có thanh toán chưa thanh toán | Tự tính | tự tính từ Thanh toán | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định Cần Nộp | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng số tiền | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tổng số tiền được duyệt | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số dư | Tự tính | tự tính từ Tổng số tiền được duyệt, Thanh toán (có lưu) | - | Luôn sửa được |
| Số lượng tài liệu | Tự tính | tự tính | - | Luôn sửa được |
| Người chịu trách nhiệm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền cấn trừ | Tự tính | tự tính từ Thanh toán, Tiền tệ (có lưu) | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Ngày trả | Người dùng nhập | - | - | Khóa khi Trạng thái khác Cần Nộp |
| Được chỉnh sửa bởi người dùng hiện tại | Tự tính | tự tính từ Tình trạng thanh toán | - | Luôn sửa được |
| SL thanh toán | Tự tính | tự tính từ Thanh toán | - | Luôn sửa được |
| Tham chiếu thanh toán | Tự tính | tự tính từ Thanh toán | - | Luôn sửa được |
| Tài liệu chính | Tự tính | tự tính | - | Luôn sửa được |
| Tài liệu đính kèm bổ sung | Tự tính | tự tính | - | Luôn sửa được |
| PHÂN BỔ NGUỒN VỐN | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tài khoản phân tích | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Chi tiết tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| SL Hoàn ứng | Tự tính | tự tính | - | Luôn sửa được |
| Hoàn ứng | Tự tính | tự tính | - | Luôn sửa được |
| Widget Công nợ Có/Nợ chưa đối soát | Tự tính | tự tính | - | Luôn sửa được |
| Có các khoản cấn trừ | Tự tính | tự tính | - | Luôn sửa được |
| Chi tiết thanh toán | Tự tính | tự tính từ Tổng số tiền được duyệt, Tổng số tiền được duyệt | - | Luôn sửa được |
| Số tiền còn lại | Tự tính | tự tính từ Tổng số tiền được duyệt, Tổng số tiền được duyệt (có lưu) | - | Luôn sửa được |
| Đã tạo UNC chưa ? | Người dùng nhập | - | - | Luôn sửa được |
| Giải ngân vay | Người dùng nhập | - | - | Luôn sửa được |
| Loan Disbursement Count | Tự tính | tự tính từ Giải ngân vay | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Yêu cầu mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tự động điền | Người dùng nhập | điền khi đổi Tự động điền | - | Luôn sửa được |
| YCMH hợp lệ | Tự tính | tự tính từ Partner id, Công ty, Tiền tệ | - | Luôn sửa được |
| SL Yêu cầu mua hàng | Tự tính | tự tính từ Yêu cầu mua hàng | - | Luôn sửa được |
| SL Dự toán chi phí - PAKD | Tự tính | tự tính | - | Luôn sửa được |
| SL Mục chi phí | Tự tính | tự tính | - | Luôn sửa được |
| Hạn thanh toán theo hợp đồng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Cần Nộp |
| Gói thầu | Người dùng nhập | - | - | Khóa khi Trạng thái khác Cần Nộp |

### Trường lựa chọn

Giá trị của Tình trạng thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa thanh toán | Chưa thực hiện thanh toán. |
| Thanh toán một phần | Đã thanh toán một phần. |
| Đã thanh toán | Đã thanh toán đầy đủ. |
| Đã đối soát | Đã thực hiện đối soát. |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cần Nộp | Đang chờ gửi yêu cầu. |
| Đã Trình | Đần chờ duyệt. |
| Đã phê duyệt | Đã được phê duyệt. |
| Bị từ chối | Đã bị từ chối. |
| Hoàn thành | Đần chờ hoàn thành. |
| Đã hủy | Đã bị hủy bỏ. |

## Giá trị tự động điền

Lúc tạo mới:
- Mã: mặc định /
- Ngày đề nghị: mặc định fields.Date.today
- Người đề nghị: mặc định _get_default_employee
- Công ty: mặc định tính lúc tạo mới [Code]
- Sổ nhật ký tạm ứng nhân viên: mặc định _get_default_journal
- Trạng thái: mặc định Cần Nộp
- Đang hoạt động: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chức vụ, Phòng ban, Tiền tệ, Tình trạng thanh toán, Tổng số tiền, Tổng số tiền được duyệt, Số dư, Số tiền cấn trừ, Tài khoản phân tích, Số tiền còn lại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Pay | ẩn khi Trạng thái không thuộc (validate, Hoàn thành) hoặc Số dư là 0 | User, Show Full Accounting Features | - | có |
| action_open_attachments | ẩn khi Số lượng tài liệu là 0 | - | Tùy chỉnh Xboss | chưa lập |
| update_analytic_distribution | ẩn khi Trạng thái khác Cần Nộp | analytic accounting | Tùy chỉnh Xboss | có |
| action_view_payments | luôn hiện | User, Show Full Accounting Features | Tùy chỉnh Xboss | có |
| action_view_reimbursements | ẩn khi SL Hoàn ứng là 0 | - | Tùy chỉnh Xboss | có |
| Create Payment | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Export List Attachment Files | luôn hiện | - | - | có |
| Download ZIP File | luôn hiện | - | - | có |
| Adjust Approved Amount | ẩn khi theo điều kiện trên màn hình | approval adjust amount | - | có |
| Allocate Payments | ẩn khi theo điều kiện trên màn hình | approval allocation payments | - | có |
| Create Payment | ẩn khi theo điều kiện trên màn hình | account invoice, account readonly | - | có |
| action_view_project_analytics | luôn hiện | - | Tùy chỉnh Xboss | có |
| Remove | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reconcile | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_view_loan_disbursements | ẩn khi Loan Disbursement Count là 0 | loan user | Tùy chỉnh Xboss | có |
| Create Disbursement | ẩn khi theo điều kiện trên màn hình | loan user | - | có |
| Add Disbursement | ẩn khi theo điều kiện trên màn hình | loan user | - | có |
| action_open_job_cost_sheet | ẩn khi SL Dự toán chi phí - PAKD là 0 | - | Tùy chỉnh Xboss | có |
| action_open_job_cost_lines | ẩn khi SL Mục chi phí là 0 | - | Tùy chỉnh Xboss | có |
| action_open_material_purchase_requisition | ẩn khi SL Yêu cầu mua hàng là 0 | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Tạm ứng nhân viên
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Cần Nộp.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu trường Phân bổ phân tích của chứng từ trống thì bỏ qua.
  2. Hệ thống kiểm tra nếu chứng từ có các dòng thì thực hiện cập nhật.
  3. Hệ thống xác định các dòng có Phân bổ phân tích và có liên kết với Bảng giá thành công việc hoặc Dòng chi phí công việc.
  4. Hệ thống tính toán lại Phân bổ phân tích cho các dòng xác định ở bước 3.
  5. Hệ thống cập nhật Phân bổ phân tích cho các dòng còn lại từ trường Phân bổ phân tích của chứng từ.
- Dữ liệu tự lấy: Phân bổ phân tích lấy từ Phân bổ phân tích của chứng từ
- Kết quả: Phân bổ phân tích của các dòng thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phiếu hoàn ứng trên Tạm ứng nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Hoàn ứng là 0
- Các bước xử lý:
  1. Hệ thống xác định danh sách các phiếu hoàn ứng liên quan đến các dòng tạm ứng của chứng từ hiện tại.
  2. Nếu danh sách có nhiều hơn 1 phiếu, hệ thống mở cửa sổ danh sách các phiếu này.
  3. Nếu danh sách chỉ có 1 phiếu, hệ thống mở trực tiếp giao diện biểu mẫu của phiếu hoàn ứng đó.
  4. Hệ thống thiết lập ngữ cảnh cho phép xem nhưng không cho phép tạo mới hoặc xóa phiếu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện phiếu hoàn ứng; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phân tích dự án trên Tạm ứng nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách tài khoản phân tích dự án thuộc dự án của phiếu này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem thanh toán trên Tạm ứng nhân viên
- Ai được chạy: User, Show Full Accounting Features. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng thanh toán liên quan.
  2. Nếu số lượng thanh toán khác 1, hệ thống lọc danh sách thanh toán dựa trên các ID thanh toán hiện có.
  3. Nếu số lượng thanh toán bằng 1, hệ thống mở giao diện biểu mẫu của thanh toán duy nhất đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách giải ngân trên Tạm ứng nhân viên
- Ai được chạy: loan user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Loan Disbursement Count là 0. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động mở cửa sổ xem danh sách giải ngân liên quan đến chứng từ hiện tại
  2. Hệ thống lọc danh sách giải ngân dựa trên ID của chứng từ Tạm ứng nhân viên
  3. Nếu số lượng giải ngân bằng 1, hệ thống hiển thị trực tiếp giao diện biểu mẫu của bản ghi giải ngân đầu tiên
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem yêu cầu mua hàng còn mở trên Tạm ứng nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Yêu cầu mua hàng là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách yêu cầu mua hàng với bộ lọc lọc theo các yêu cầu mua hàng có trong chứng từ hiện tại.
  2. Hệ thống thiết lập chế độ không cho phép tạo mới và không cho phép xóa trong cửa sổ yêu cầu mua hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở bảng tính chi phí công việc trên Tạm ứng nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Dự toán chi phí - PAKD là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động để hiển thị danh sách các bảng tính chi phí công việc có ID nằm trong danh sách các dòng của chứng từ hiện tại
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Danh sách dòng chi phí công việc mở trên Tạm ứng nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Mục chi phí là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các dòng chi phí công việc có ID nằm trong danh sách của trường ID dòng chi phí công việc trên chứng từ
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): action_open_attachments.

## Công thức tính

Tổng số tiền
*   Công thức: Tổng các dòng trong danh sách dòng của chứng từ.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Tổng số tiền được duyệt
*   Công thức: Tổng các dòng trong danh sách dòng của chứng từ.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Số tiền còn lại
*   Công thức: `max(0, Tổng số tiền được duyệt - Số tiền đã thanh toán)`
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Nếu kết quả phép tính là số âm, hệ thống lấy giá trị 0.

Số dư
*   Công thức: `Tổng số tiền được duyệt - Tổng số tiền đã thanh toán (không tính các khoản thanh toán ở trạng thái Hủy)`
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Kiểm tra tài khoản tạm ứng nhân viên
*   Công thức: Nếu tài khoản tạm ứng của nhân viên hoặc của công ty có tồn tại thì đánh dấu là Đúng, ngược lại là Sai.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Tiền tệ
*   Công thức: Lấy từ tiền tệ của công ty, nếu không có thì lấy từ tiền tệ mặc định của hệ thống.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Số lượng tài liệu
*   Công thức: Tổng số lượng tài liệu chính cộng với số lượng tài liệu bổ sung.
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Không có.

Ví dụ minh họa
*   Tổng số tiền được duyệt: 1.000.000 VNĐ
*   Số tiền đã thanh toán: 400.000 VNĐ
*   Số tiền còn lại: 600.000 VNĐ
*   Số dư: 600.000 VNĐ

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Người đề nghị | "The employee '%s' you've selected has no Work Contact specified. Please specify one for this employee first." | [?] |
| Lưu thay đổi Mã | "The code '%s' already exists in the system. Please check again." | [?] |
| Lưu thay đổi Mã | "The code '%s' already exists in Expense. Please check again." | [?] |
| Lưu | "You cannot delete this document because a document number has already been generated. Please archive it instead of deleting." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã | Tất cả | Không sửa tay |
| Ngày đề nghị | Cần Nộp | Cho phép sửa |
| Ngày đề nghị | Khác Cần Nộp | Khóa |
| Người đề nghị | Cần Nộp | Cho phép sửa |
| Người đề nghị | Khác Cần Nộp | Khóa |
| Phòng ban | Cần Nộp | Cho phép sửa |
| Phòng ban | Khác Cần Nộp | Khóa |
| Công ty | Cần Nộp | Cho phép sửa |
| Công ty | Khác Cần Nộp | Khóa |
| Sổ nhật ký tạm ứng nhân viên | Khác Hoàn thành | Cho phép sửa |
| Sổ nhật ký tạm ứng nhân viên | Hoàn thành | Khóa |
| Tiền tệ | Cần Nộp | Cho phép sửa |
| Tiền tệ | Khác Cần Nộp | Khóa |
| Chi tiết tạm ứng | Cần Nộp | Cho phép sửa |
| Chi tiết tạm ứng | Khác Cần Nộp | Khóa |
| Thanh toán | Tất cả | Không sửa tay |
| Trạng thái | Một số màn hình | Khóa |
| Tổng số tiền | Một số màn hình | Khóa |
| Tổng số tiền được duyệt | Một số màn hình | Khóa |
| Người chịu trách nhiệm | Một số màn hình | Khóa |
| Ngày trả | Cần Nộp | Cho phép sửa |
| Ngày trả | Khác Cần Nộp | Khóa |
| PHÂN BỔ NGUỒN VỐN | Một số màn hình | Khóa |
| Tài khoản phân tích | Một số màn hình | Khóa |
| Hạn thanh toán theo hợp đồng | Cần Nộp | Cho phép sửa |
| Hạn thanh toán theo hợp đồng | Khác Cần Nộp | Khóa |
| Gói thầu | Cần Nộp | Cho phép sửa |
| Gói thầu | Khác Cần Nộp | Khóa |

Thêm và xóa chứng từ

*   Thêm: Cho phép thêm khi trạng thái chưa xác định [?].
*   Xóa: Cho phép xóa khi trạng thái chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra mã chứng từ trùng lặp với các chứng từ khác trong hệ thống hoặc trong mục Chi phí.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống tự động tạo hoạt động Tạo hoạt động: Thanh toán Tạm ứng khi bản ghi Tạm ứng nhân viên được cập nhật hoặc tạo mới.

Điều kiện kích hoạt
Hệ thống kiểm tra điều kiện sau để kích hoạt hành động:
*   Trạng thái của bản ghi là Đã xác nhận.

Bản ghi bị tác động
*   Bản ghi Tạm ứng nhân viên thỏa mãn điều kiện trên sẽ được hệ thống xử lý.

Người nhận
*   Chưa xác định [?].

Hành động tự động
Hệ thống thực hiện hành động Tạo hoạt động: Thanh toán Tạm ứng với trạng thái Hoạt động tiếp theo.

Cron
Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo Chi tiết phân bổ nguồn vốn khi thực hiện các thao tác liên quan đến Tạm ứng nhân viên.

Chưa xác định [?] loại chứng từ cụ thể, trạng thái cụ thể hoặc các bút toán Nợ/Có phát sinh sang kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Mức tin cậy: [UI]

### BM.01TT - Advance Request Report
* Vị trí mở: Trong danh sách Tạm ứng nhân viên.
* Quyền xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu: Dữ liệu từ danh sách Tạm ứng nhân viên.
* Điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

### Employee Advance Analysis
* Vị trí mở: Trong danh sách Tạm ứng nhân viên.
* Quyền xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu: Dữ liệu từ danh sách Tạm ứng nhân viên.
* Kiểu xem: Bảng xoay (Pivot) và Biểu đồ (Graph).

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| loan user | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên nhóm người dùng và quyền hạn của từng loại tài liệu. Quy tắc lọc toàn cục áp dụng cho mọi người phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống hỗ trợ đa công ty với trường công ty trên tài liệu và quy tắc lọc theo công ty đang chọn. Các nhóm người dùng khác nhau sẽ thấy các nút và menu khác nhau tùy theo quyền được gán. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa tài liệu. Nhóm người dùng vay chỉ có quyền đọc tài liệu liên kết với khoản vay. Nhóm người dùng cấp ứng trước cho nhân viên có quyền xem toàn bộ dữ liệu. Người dùng nội bộ chỉ thấy dữ liệu thuộc quyền quản lý cá nhân hoặc được phân công.

> **Lưu ý:** Các chức năng như Thanh toán, Điều chỉnh số tiền đã phê duyệt, Phân bổ thanh toán, Tạo thanh toán, Tạo giải ngân và Thêm giải ngân được giới hạn theo nhóm.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết tạm ứng | Danh sách dòng con của chứng từ | Chi tiết tạm ứng |
| Thanh toán | Danh sách dòng con của chứng từ | Phiếu thanh toán |
| PHÂN BỔ NGUỒN VỐN | Danh sách dòng con của chứng từ | Chi tiết phân bổ nguồn vốn |
| Chi tiết tạm ứng | Danh sách dòng con của chứng từ | Chi tiết tạm ứng |
| Giải ngân vay | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/employee_advance.md](../../_tech/ke_toan_tai_chinh/employee_advance.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
