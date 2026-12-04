---
title: Chi phí
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: hr.expense
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi phí

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý và xem báo cáo chi phí.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chờ báo cáo, Để Trình, Đã Trình, Đã phê duyệt, Hoàn tất hoặc Bị từ chối.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create Report, View Report, Split Expense, Lưu thay đổi.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Đề nghị thanh toán, Chia sẻ chi phí.

## Hỏi đáp nhanh

#### Chi phí: Làm thế nào để chia tách chi phí?
Cách hỏi khác: Cách tách chi phí; nút Split Expense
Người dùng nhấn nút Split Expense khi trạng thái là Báo cáo chi phí hoặc Sản phẩm có chi phí. Hệ thống thực hiện chia tách chi phí.
Xem mục Hướng dẫn thao tác.

#### Chi phí: Khi nào hệ thống cho phép tạo báo cáo?
Cách hỏi khác: Điều kiện tạo báo cáo; nút Create Report
Hệ thống cho phép tạo báo cáo khi trạng thái là Chờ báo cáo và thỏa mãn điều kiện Số lượng đính kèm ≤ 0 hoặc Báo cáo chi phí. Các chi phí được chọn phải có sản phẩm, thuộc về cùng một công ty và chưa được báo cáo trước đó.
Xem mục Quy trình.

#### Chi phí: Bấm nút Create Report thì hệ thống làm gì?
Cách hỏi khác: Nút Create Report hoạt động thế nào; quy trình tạo báo cáo
Hệ thống kiểm tra các điều kiện báo cáo, phân loại chi phí thành chi phí cá nhân và chi phí công ty, sau đó tạo báo cáo tương ứng. Hệ thống sinh báo cáo ở trạng thái Chờ báo cáo và tạo bút toán Nợ/Có theo trường cấu hình.
Xem mục Nút bấm và chức năng.

#### Chi phí: Tại sao không thể sửa trường Đơn giá khi đang ở trạng thái Chờ báo cáo?
Cách hỏi khác: Lỗi sửa đơn giá; khóa trường đơn giá
Trường Đơn giá bị khóa khi ở trạng thái Chờ báo cáo.
Xem mục Sửa và xóa theo trạng thái.

#### Chi phí: Làm thế nào để xem báo cáo?
Cách hỏi khác: Xem báo cáo; nút View Report
Người dùng nhấn nút View Report khi trạng thái không phải là Báo cáo chi phí hoặc Số lượng đính kèm < 1. Hệ thống hiển thị báo cáo.
Xem mục Hướng dẫn thao tác.

#### Chi phí: Xử lý thế nào khi thao tác sai ở trạng thái Chờ báo cáo?
Cách hỏi khác: Cách xóa báo cáo; xóa chứng từ sai
Người dùng có thể xóa chứng từ khi ở trạng thái Chờ báo cáo. Hệ thống cho phép thêm mới chứng từ trong trạng thái này.
Xem mục Sửa và xóa theo trạng thái.

#### Chi phí: Làm thế nào để chia tách chi phí?
Cách hỏi khác: Cách chia tách chi phí; Chia tách chi phí như thế nào?
Người dùng mở Báo cáo chi phí hoặc Sản phẩm có chi phí và nhấn nút Split Expense. Hệ thống sẽ thực hiện chia tách chi phí.
Xem mục Chia tách chi phí.

#### Chi phí: Làm thế nào để xem báo cáo?
Cách hỏi khác: Xem báo cáo như thế nào?; Cách xem báo cáo
Người dùng mở Báo cáo chi phí hoặc trường hợp Số lượng đính kèm < 1 và nhấn nút View Report. Hệ thống sẽ hiển thị báo cáo.
Xem mục Xem báo cáo.

#### Chi phí: Các trường nào có thể chỉnh sửa khi ở trạng thái Chờ báo cáo?
Cách hỏi khác: Chỉnh sửa trường nào khi Chờ báo cáo?; Trường nào cho phép sửa ở trạng thái Chờ báo cáo?
Người dùng có thể chỉnh sửa các trường: Mô tả, Ngày hóa đơn, Nhân viên, Danh mục, Đơn vị tính, Số lượng, Ghi chú Nội bộ, Tiền thuế, Tổng (nguyên tệ), Tổng, Thanh toán bởi, Tài khoản, Bao gồm thuế, Ngày vào sổ, Số hóa đơn, Nhà cung cấp, Tạo hóa đơn, Ngày đến hạn, Project, Job Order, Photo 1, Photo 2, Photo 3, Photo 4, Khách hàng cần xuất lại hóa đơn, Bồi hoàn ở Phiếu lương, Phân bổ phân tích.
Xem mục Sửa và xóa theo trạng thái.

#### Chi phí: Hệ thống có liên kết với phân hệ nào khác không?
Cách hỏi khác: Liên kết với phân hệ nào?; Có kết nối với phân hệ khác không?
Khi thực hiện hành động xác nhận chi phí, hệ thống tạo mới chứng từ Đề nghị thanh toán và mở giao diện biểu mẫu để người dùng tiếp tục xử lý. Khi thực hiện hành động chia sẻ chi phí, hệ thống tạo mới các bản ghi trong Chia sẻ chi phí và hiển thị cửa sổ Tính năng chia sẻ chi phí để người dùng thực hiện phân bổ.
Xem mục Liên kết phân hệ khác.

#### Chi phí: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Ai được phép làm?; Quyền hạn của người dùng
Hệ thống kiểm tra quyền hạn nếu chi phí đang ở trạng thái khác Đã Trình hoặc Chờ báo cáo và người dùng không thuộc nhóm quản lý chi phí. Hệ thống cũng kiểm tra quyền truy cập ghi trên báo cáo chi phí và quyền chỉnh sửa báo cáo chi phí khi có liên kết.
Xem mục Lưu thay đổi.

#### Chi phí: Dữ liệu trên báo cáo My Expenses lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo My Expenses; Báo cáo My Expenses lấy từ đâu?
Nguồn dữ liệu của báo cáo My Expenses là từ Chi phí.
Xem mục My Expenses.

## Cấu hình trước khi dùng

Truy cập các menu sau để quản lý và xem báo cáo chi phí:
*   Expenses ‣ My Expenses ‣ My Expenses
*   Expenses ‣ My Expenses ‣ Expenses to Process
*   Expenses ‣ Reporting ‣ Expenses Analysis
*   Approval ‣ Overview ‣ Expenses

Người dùng cần khai báo các danh mục sau trước khi lập chứng từ:
*   Nhân viên
*   Công ty
*   Danh mục
*   Đơn vị tính
*   Danh mục đơn vị
*   Báo cáo chi phí
*   Tiền tệ
*   Báo cáo đơn vị tiền tệ của công ty
*   Tài khoản
*   Đề nghị công tác
*   Loại
*   Tóm tắt
*   Được trả bởi phòng ban
*   Nhà cung cấp
*   Project
*   Job Order
*   Khách hàng cần xuất lại hóa đơn
*   Phiếu lương
*   Định khoản
*   Đơn mua hàng
*   Hợp đồng mua hàng
*   Yêu cầu mua hàng
*   Phương án kinh doanh
*   Mục chi phí
*   Phòng ban

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Chờ báo cáo -> Để Trình -> Đã Trình -> Đã phê duyệt -> Hoàn tất / Bị từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chờ báo cáo | Để Trình | Create Report | - | Số lượng đính kèm ≤ 0 hoặc Báo cáo chi phí |
| Để Trình | Đã Trình | - | - | Chưa xác định [?] |
| Đã Trình | Đã phê duyệt | - | - | Chưa xác định [?] |
| Đã phê duyệt | Hoàn tất | - | - | Chưa xác định [?] |
| Đã phê duyệt | Bị từ chối | - | - | Chưa xác định [?] |

### Các bước chính của chức năng

1. Tạo báo cáo: Người dùng nhấn nút Create Report khi trạng thái là Chờ báo cáo và thỏa mãn điều kiện Số lượng đính kèm ≤ 0 hoặc Báo cáo chi phí.
2. Xem báo cáo: Người dùng nhấn nút View Report khi trạng thái không phải là Báo cáo chi phí hoặc Số lượng đính kèm < 1.
3. Chia tách chi phí: Người dùng nhấn nút Split Expense khi trạng thái là Báo cáo chi phí hoặc Sản phẩm có chi phí.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Báo cáo chi phí
1. Truy cập menu Expenses hoặc My Expenses hoặc Expenses Analysis.
2. Chọn tạo mới Báo cáo chi phí.
3. Nhập các thông tin bắt buộc:
    - Mô tả
    - Nhân viên
    - Công ty
    - Số lượng
    - Đơn giá
    - Tiền tệ
4. Nhấn Create Report.
Kết quả: Hệ thống tạo mới Báo cáo chi phí với các thông tin đã nhập.

### Chia tách chi phí
1. Mở Báo cáo chi phí hoặc Sản phẩm có chi phí.
2. Nhấn Split Expense.
Kết quả: Hệ thống thực hiện chia tách chi phí.

### Xem báo cáo
1. Mở Báo cáo chi phí hoặc trường hợp Số lượng đính kèm < 1.
2. Nhấn View Report.
Kết quả: Hệ thống hiển thị báo cáo.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo báo cáo chi phí

Người dùng thực hiện quy trình báo cáo chi phí từ trạng thái Chờ báo cáo.

1. Khởi tạo: Người dùng tạo chứng từ Chi phí với trạng thái Chờ báo cáo. Hệ thống tự động sinh báo cáo ở trạng thái Chờ báo cáo và ghi nhận bút toán Nợ/Có theo trường cấu hình.
2. Chọn báo cáo: Người dùng nhấn nút Create Report. Hệ thống kiểm tra các điều kiện:
    - Số tiền lớn hơn 0.
    - Chưa được báo cáo trước đó.
    - Thuộc cùng một nhân viên.
    - Có sản phẩm.
    - Thuộc cùng một công ty.
3. Phân loại và tạo báo cáo: Hệ thống phân loại chi phí thành chi phí cá nhân (Phương thức thanh toán là 'own_account') và chi phí công ty. Hệ thống tạo báo cáo cho chi phí cá nhân và chi phí công ty (nếu có cả hai loại) hoặc tạo báo cáo cho tất cả chi phí (nếu chỉ có một loại).
4. Kết quả: Hệ thống trả về giao diện báo cáo mới ở trạng thái Chờ báo cáo và ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Chi phí 1: 100.000 VNĐ, Phương thức thanh toán: 'own_account'.
- Chi phí 2: 200.000 VNĐ, Phương thức thanh toán: 'company_account'.
- Hệ thống sẽ tạo báo cáo bao gồm cả Chi phí 1 và Chi phí 2.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (88 trường); 3 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô tả | Description | Nhập tên của hóa đơn. | Chuẩn Odoo |
| Ngày hóa đơn | Bill Date | Ghi lại ngày phát hành hóa đơn. | Chuẩn bị ghi đè |
| Nhân viên | Employee | Chọn nhân viên thực hiện chi phí. | Chuẩn bị ghi đè |
| Công ty | Company | Chọn công ty quản lý chi phí. | Chuẩn Odoo |
| Danh mục | Category | Chọn danh mục sản phẩm. | Chuẩn bị ghi đè |
| Mô tả Sản phẩm | Product Description | Mô tả chi tiết sản phẩm. | Chuẩn Odoo |
| Đơn vị tính | Unit of Measure | Chọn đơn vị tính của sản phẩm. | Chuẩn Odoo |
| Danh mục đơn vị | UoM Category | Chọn danh mục đơn vị tính. | Chuẩn Odoo |
| Sản phẩm có chi phí | Product Has Cost | - | Chuẩn Odoo |
| Liệu thuế có được xác định trên một sản phẩm đã chọn hay không | Whether tax is defined on a selected product | Xác định sản phẩm có thuế. | Chuẩn Odoo |
| Số lượng | Quantity | Nhập số lượng sản phẩm. | Chuẩn bị ghi đè |
| Ghi chú Nội bộ | Internal Notes | Ghi chú nội bộ cho hóa đơn. | Chuẩn Odoo |
| Số lượng đính kèm | Number of Attachments | Số lượng tệp đính kèm. | Chuẩn Odoo |
| Trạng thái | Status | Theo dõi trạng thái báo cáo chi phí. | Chuẩn Odoo |
| Báo cáo chi phí | Expense Report | Liên kết với báo cáo chi phí. | Chuẩn Odoo |
| Trùng chi phí | Duplicate Expense Ids | Quản lý các chi phí trùng lặp. | Chuẩn bị ghi đè |
| Tiền thuế (nguyên tệ) | Tax amount in Currency | Số tiền thuế theo đơn vị tiền tệ gốc. | Chuẩn bị ghi đè |
| Tiền thuế | Tax amount | Số tiền thuế theo đơn vị tiền tệ công ty. | Chuẩn bị ghi đè |
| Tổng (nguyên tệ) | Total In Currency | Tổng số tiền theo đơn vị tiền tệ gốc. | Chuẩn bị ghi đè |
| Tổng thành tiền (nguyên tệ) | Total Untaxed Amount In Currency | - | Chuẩn bị ghi đè |
| Tổng | Total | Tổng số tiền cuối cùng. | Chuẩn bị ghi đè |
| Đơn giá | Unit Price | Nhập đơn giá sản phẩm. | Chuẩn bị ghi đè |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Chuẩn Odoo |
| Báo cáo đơn vị tiền tệ của công ty | Report Company Currency | Xác định đơn vị tiền tệ của công ty. | Chuẩn Odoo |
| Is currency_id khác với company_currency_id | Is currency_id different from the company_currency_id | Xác định việc sử dụng nhiều loại tiền tệ. | Chuẩn Odoo |
| Tỷ giá | Currency Rate | Nhập tỷ giá chuyển đổi. | Chuẩn Odoo |
| Nhãn tỷ giá tiền tệ | Label Currency Rate | Nhãn hiển thị cho tỷ giá. | Chuẩn Odoo |
| Thanh toán bởi | Paid By | Chọn phương thức thanh toán. | Chuẩn bị ghi đè |
| Tài khoản | Account | Chọn tài khoản kế toán. | Chuẩn bị ghi đè |
| Bao gồm thuế | Included taxes | Chọn các loại thuế áp dụng. | Chuẩn bị ghi đè |
| Ngày vào sổ | Accounting Date | Ghi lại ngày hạch toán vào sổ. | Chuẩn bị ghi đè |
| Is Editable By Current User | Is Editable By Current User | Xác định quyền chỉnh sửa của người dùng. | Chuẩn Odoo |
| Kiểu hiển thị | Display Type | Chọn kiểu hiển thị thông tin. | Tùy chỉnh Xboss |
| Đề nghị công tác | Travel request | Liên kết với đề nghị công tác. | Tùy chỉnh Xboss |
| Loại | Type | Chọn hình thức đi công tác. | Tùy chỉnh Xboss |
| Tóm tắt | Summary | Liên kết với mục tóm tắt. | Tùy chỉnh Xboss |
| Được trả bởi phòng ban | Paid by department | Chọn phòng ban chi trả. | Tùy chỉnh Xboss |
| Số hóa đơn | Bill Number | Nhập số hóa đơn. | Tùy chỉnh Xboss |
| Số tiền ước tính | Estimated Amount | Nhập số tiền ước tính. | Tùy chỉnh Xboss |
| Ngày và giờ | Date and time | Ghi lại ngày và giờ phát sinh. | Tùy chỉnh Xboss |
| Nhà cung cấp | Vendor | Chọn nhà cung cấp cung cấp hàng hóa hoặc dịch vụ. | Tùy chỉnh Xboss |
| Tạo hóa đơn | Create Invoice | Đánh dấu để tạo hóa đơn từ chi phí này. | Tùy chỉnh Xboss |
| Ký hiệu hóa đơn | Serial Number | Nhập ký hiệu hóa đơn. | Tùy chỉnh Xboss |
| Ngày đến hạn | Due Date | - | Tùy chỉnh Xboss |
| Ghi chú | Remarks | Nhập ghi chú bổ sung. | Tùy chỉnh Xboss |
| Loại bút toán | Move Type | Chọn loại bút toán cho chi phí. | Tùy chỉnh Xboss |
| Project | Project | Chọn dự án liên quan đến chi phí. | Tùy chỉnh Xboss |
| Job Order | Job Order | Chọn công việc dự án liên quan. | Tùy chỉnh Xboss |
| Photo 1 | Photo 1 | Đính kèm ảnh 1. | Tùy chỉnh Xboss |
| Photo 2 | Photo 2 | Đính kèm ảnh 2. | Tùy chỉnh Xboss |
| Photo 3 | Photo 3 | Đính kèm ảnh 3. | Tùy chỉnh Xboss |
| Photo 4 | Photo 4 | Đính kèm ảnh 4. | Tùy chỉnh Xboss |
| Photo 5 | Photo 5 | Đính kèm ảnh 5. | Tùy chỉnh Xboss |
| Khách hàng cần xuất lại hóa đơn | Customer to Reinvoice | Chọn đơn hàng để xuất lại hóa đơn. | Chuẩn Odoo |
| Có thể xuất lại hóa đơn | Can be reinvoiced | Đánh dấu nếu chi phí có thể xuất lại hóa đơn. | Chuẩn Odoo |
| Bồi hoàn ở Phiếu lương | Reimbursed in Payslip | Đánh dấu để bồi hoàn qua phiếu lương. | Tùy chỉnh Xboss |
| Phiếu lương | Payslip | Chọn phiếu lương liên quan. | Tùy chỉnh Xboss |
| Số tiền được duyệt | Approved Amount | Số tiền thực tế được phê duyệt. | Tùy chỉnh Xboss |
| Số tiền hóa đơn | Bill Amount | Số tiền ghi trên hóa đơn. | Tùy chỉnh Xboss |
| Định khoản | Journal Item | Chọn dòng định khoản chi tiết. | Tùy chỉnh Xboss |
| Tài khoản phân tích nguồn | Original Analytic Accounts | Chọn tài khoản phân tích nguồn. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Order | Chọn đơn mua hàng liên quan. | Tùy chỉnh Xboss |
| Loại | Workflow Type | Chọn loại quy trình. | Tùy chỉnh Xboss |
| Định khoản | Journal Items | Chọn các dòng định khoản bổ sung. | Tùy chỉnh Xboss |
| Định khoản | Journal Items | Xem danh sách các dòng định khoản. | Tùy chỉnh Xboss |
| Hóa đơn không hợp lệ ? | Is Invalid ? | - | Tùy chỉnh Xboss |
| Trường chỉ xem | Is Readonly | - | Tùy chỉnh Xboss |
| Diễn giải thuế | Tax Description | Nhập diễn giải về thuế. | Tùy chỉnh Xboss |
| Hợp đồng mua hàng | Blanket Order | Chọn hợp đồng mua hàng. | Tùy chỉnh Xboss |
| Tổng thành tiền | Total Untaxed Amount | Số tiền trước thuế. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Material Requisition | Chọn yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Phương án kinh doanh | Job Cost Sheet | Chọn phương án kinh doanh. | Tùy chỉnh Xboss |
| Mục chi phí | Job Cost Line | Mục chi phí liên quan. | Tùy chỉnh Xboss |
| Phân bổ phân tích | Analytic Distribution | Phân bổ chi phí cho các tài khoản phân tích. | Tùy chỉnh Xboss |
| Tên TK | Account Name | Nhập tên tài khoản. | Tùy chỉnh Xboss |
| MST NCC | Vendor VAT | Nhập mã số thuế của nhà cung cấp. | Tùy chỉnh Xboss |
| Địa chỉ NCC | Vendor Address | - | Tùy chỉnh Xboss |
| Loại | Operation Type | Chọn loại nghiệp vụ. | Tùy chỉnh Xboss |
| Tỷ giá | Currency Rate | Nhập tỷ giá quy đổi. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban quản lý. | Tùy chỉnh Xboss |
| Mã phiếu | Sheet Code | Mã phiếu dùng để định danh phiếu. | Tùy chỉnh Xboss |
| Giai đoạn phê duyệt | Approval Stage | Giai đoạn phê duyệt xác định bước quy trình hiện tại. | Tùy chỉnh Xboss |
| Trạng thái | Sheet State | Trạng thái hiển thị trạng thái hiện tại của phiếu. | Tùy chỉnh Xboss |
| Là hợp đồng liên danh | Is Joint Venture Agreement | Là hợp đồng liên danh dùng để xác định loại hợp đồng. | Tùy chỉnh Xboss |
| Số tiền đã thanh toán | Paid Amount | Số tiền đã thanh toán ghi lại số tiền đã trả. | Tùy chỉnh Xboss |
| Loại hợp đồng liên danh | Joint Venture Agreement Type | Loại hợp đồng liên danh dùng để phân loại hợp đồng. | Tùy chỉnh Xboss |
| Số tiền còn lại | Remain Amount | Số tiền còn lại hiển thị số tiền còn nợ. | Tùy chỉnh Xboss |
| Nhóm thuế | Group Tax | Nhóm thuế dùng để phân loại nhóm thuế. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô tả | Tự tính | tự tính từ Danh mục (có lưu) | Luôn bắt buộc | Khóa khi không Is Editable By Current User hoặc Trạng thái khác draft |
| Ngày hóa đơn | Người dùng nhập | mặc định fields.Date.context_today; điền khi đổi Ngày và giờ | Luôn bắt buộc trên màn hình | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Nhân viên | Tự lấy | mặc định _default_employee_id; lấy từ Báo cáo chi phí | Luôn bắt buộc | Khóa khi không Is Editable By Current User hoặc luôn khóa trên một số màn hình |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Danh mục | Người dùng nhập | điền khi đổi Loại | Luôn bắt buộc trên màn hình | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Mô tả Sản phẩm | Tự tính | tự tính từ Lang, Danh mục | - | Luôn sửa được |
| Đơn vị tính | Tự tính | tự tính (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Danh mục đơn vị | Tự lấy | lấy từ Danh mục | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sản phẩm có chi phí | Tự tính | tự tính | - | Luôn sửa được |
| Liệu thuế có được xác định trên một sản phẩm đã chọn hay không | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi không Is Editable By Current User hoặc không Sản phẩm có chi phí hoặc không Is Editable By Current User |
| Ghi chú Nội bộ | Người dùng nhập | - | - | Khóa khi không Is Editable By Current User hoặc Trạng thái khác draft |
| Số lượng đính kèm | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Tự tính | mặc định Chờ báo cáo; tự tính từ Báo cáo chi phí (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Báo cáo chi phí | Hệ thống điền | - | - | Không sửa tay |
| Trùng chi phí | Tự tính | tự tính từ Nhân viên, Danh mục, Tổng (nguyên tệ), Nhân viên | - | Luôn sửa được |
| Tiền thuế (nguyên tệ) | Tự tính | tự tính từ Đơn giá, Số lượng, Bao gồm thuế, Tiền tệ (có lưu) | - | Khóa khi Trường chỉ xem |
| Tiền thuế | Tự tính | tự tính từ Tiền thuế (nguyên tệ), Tổng thành tiền (nguyên tệ), Tổng (nguyên tệ), Tiền tệ (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác draft |
| Tổng (nguyên tệ) | Tự tính | tự tính từ Tổng thành tiền (nguyên tệ), Tiền thuế (nguyên tệ) (có lưu) | - | Khóa khi không Is Editable By Current User hoặc không Is currency_id khác với company_currency_id hoặc Sản phẩm có chi phí hoặc không Is Editable By Current User |
| Tổng thành tiền (nguyên tệ) | Tự tính | tự tính từ Đơn giá, Số lượng, Bao gồm thuế, Tiền tệ (có lưu) | - | Luôn sửa được |
| Tổng | Tự tính | tự tính từ Tiền thuế (nguyên tệ), Tổng thành tiền (nguyên tệ), Tổng (nguyên tệ), Tiền tệ (có lưu) | - | Khóa khi không Is Editable By Current User hoặc Sản phẩm có chi phí hoặc Trạng thái khác draft hoặc Sản phẩm có chi phí |
| Đơn giá | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tiền tệ | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Sản phẩm có chi phí (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc không Is Editable By Current User |
| Báo cáo đơn vị tiền tệ của công ty | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Is currency_id khác với company_currency_id | Tự tính | tự tính từ Tiền tệ, Báo cáo đơn vị tiền tệ của công ty | - | Luôn sửa được |
| Tỷ giá | Tự tính | tự tính từ Tiền tệ, Tổng (nguyên tệ), Ngày hóa đơn, Tiền tệ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nhãn tỷ giá tiền tệ | Tự tính | tự tính từ Tiền tệ, Tổng (nguyên tệ), Ngày hóa đơn, Tiền tệ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thanh toán bởi | Tự lấy | mặc định Nhân viên (để bồi hoàn); lấy từ Báo cáo chi phí | - | Khóa khi không Is Editable By Current User hoặc Báo cáo chi phí |
| Tài khoản | Tự tính | tự tính từ Danh mục, Công ty, Danh mục, Công ty (có lưu) | - | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Bao gồm thuế | Tự tính | tự tính từ Danh mục, Công ty (có lưu) | - | Khóa khi không Is Editable By Current User hoặc không Sản phẩm có chi phí hoặc không Is Editable By Current User |
| Ngày vào sổ | Tự tính | tự tính (có lưu) | Khi Tạo hóa đơn | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Is Editable By Current User | Tự tính | tự tính | - | Luôn sửa được |
| Kiểu hiển thị | Người dùng nhập | - | - | Luôn sửa được |
| Đề nghị công tác | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Người dùng nhập | - | - | Luôn sửa được |
| Tóm tắt | Người dùng nhập | - | - | Luôn sửa được |
| Được trả bởi phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Số hóa đơn | Người dùng nhập | - | Khi Tạo hóa đơn | Khóa khi Trạng thái thuộc [Đã phê duyệt, Hoàn tất, Bị từ chối, Để Trình] hoặc Trường chỉ xem |
| Số tiền ước tính | Người dùng nhập | - | - | Luôn sửa được |
| Ngày và giờ | Người dùng nhập | - | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | Khi Tạo hóa đơn | Khóa khi Trạng thái thuộc [Đã phê duyệt, Hoàn tất, Bị từ chối, Để Trình] hoặc Trạng thái khác draft |
| Tạo hóa đơn | Tự lấy | lấy từ Báo cáo chi phí | - | Khóa khi Trạng thái thuộc [Đã phê duyệt, Hoàn tất, Bị từ chối, Để Trình] hoặc Trạng thái khác draft |
| Ký hiệu hóa đơn | Người dùng nhập | - | - | Khóa khi Trường chỉ xem |
| Ngày đến hạn | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã phê duyệt, Hoàn tất, Bị từ chối, Để Trình] hoặc Trạng thái khác draft |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Loại bút toán | Tự tính | tự tính từ Tổng (nguyên tệ), Tạo hóa đơn, Tổng (nguyên tệ), Tạo hóa đơn (có lưu) | - | Luôn sửa được |
| Project | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Job Order | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Photo 1 | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Photo 2 | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Photo 3 | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Photo 4 | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Photo 5 | Người dùng nhập | - | - | Luôn sửa được |
| Khách hàng cần xuất lại hóa đơn | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Có thể xuất lại hóa đơn (có lưu) | - | Khóa khi không Is Editable By Current User hoặc Trạng thái thuộc [Hoàn tất, Bị từ chối] |
| Có thể xuất lại hóa đơn | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Bồi hoàn ở Phiếu lương | Người dùng nhập | mặc định False; điền khi đổi Thanh toán bởi | - | Khóa khi Trạng thái thuộc [Đã phê duyệt, Hoàn tất, Để Trình] |
| Phiếu lương | Hệ thống điền | - | - | Không sửa tay |
| Số tiền được duyệt | Tự tính | tự tính từ Tổng (nguyên tệ) (có lưu) | - | Luôn sửa được |
| Số tiền hóa đơn | Người dùng nhập | - | - | Luôn sửa được |
| Định khoản | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản phân tích nguồn | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Đơn mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Báo cáo chi phí | - | Luôn sửa được |
| Định khoản | Người dùng nhập | - | - | Luôn sửa được |
| Định khoản | Người dùng nhập | - | - | Luôn sửa được |
| Hóa đơn không hợp lệ ? | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Trường chỉ xem | Tự tính | tự tính | - | Luôn sửa được |
| Diễn giải thuế | Người dùng nhập | - | - | Khóa khi Trường chỉ xem |
| Hợp đồng mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tổng thành tiền | Tự tính | tự tính từ Tiền thuế (nguyên tệ), Tổng thành tiền (nguyên tệ), Tổng (nguyên tệ), Tiền tệ (có lưu) | - | Luôn sửa được |
| Yêu cầu mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Phương án kinh doanh | Người dùng nhập | - | - | Khóa khi Trường chỉ xem |
| Mục chi phí | Người dùng nhập | - | - | Khóa khi Trường chỉ xem |
| Phân bổ phân tích | Tự tính | tự tính từ Danh mục, Phương án kinh doanh, Mục chi phí, Danh mục | - | Khóa khi không Is Editable By Current User hoặc Trường chỉ xem |
| Tên TK | Tự lấy | lấy từ Tài khoản | - | Không sửa tay (tự tính hoặc tự lấy) |
| MST NCC | Tự lấy | lấy từ Nhà cung cấp | - | Không sửa tay (tự tính hoặc tự lấy) |
| Địa chỉ NCC | Tự lấy | lấy từ Nhà cung cấp | - | Không sửa tay (tự tính hoặc tự lấy) |
| Loại | Tự tính | tự tính từ Báo cáo chi phí, Định khoản (có lưu) | - | Luôn sửa được |
| Tỷ giá | Tự tính | tự tính từ Định khoản (có lưu) | - | Luôn sửa được |
| Phòng ban | Tự lấy | lấy từ Báo cáo chi phí | - | Luôn sửa được |
| Mã phiếu | Tự lấy | lấy từ Báo cáo chi phí | - | Luôn sửa được |
| Giai đoạn phê duyệt | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Trạng thái | Tự lấy | lấy từ Báo cáo chi phí | - | Luôn sửa được |
| Là hợp đồng liên danh | Tự lấy | lấy từ Báo cáo chi phí | - | Luôn sửa được |
| Số tiền đã thanh toán | Tự tính | tự tính từ Tổng (nguyên tệ) (có lưu) | - | Luôn sửa được |
| Loại hợp đồng liên danh | Người dùng nhập | mặc định Chi phí hoạt động | - | Luôn sửa được |
| Số tiền còn lại | Tự tính | tự tính từ Tổng (nguyên tệ), Số tiền đã thanh toán (có lưu) | - | Luôn sửa được |
| Nhóm thuế | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chờ báo cáo | Chưa có nội dung báo cáo |
| Để Trình | Đang chờ phê duyệt |
| Đã Trình | Đã gửi yêu cầu phê duyệt |
| Đã phê duyệt | Đấy nội dung đã được phê duyệt |
| Hoàn tất | Đường trình phê duyệt đã |
| Bị từ chối | - |

Giá trị của Thanh toán bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên (để bồi hoàn) | Nhân viên tự trả tiền trước |
| Công ty | Công các ty trả tiền |
| Phòng ban | Phòng ban chi trả tiền |

Giá trị của Kiểu hiển thị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tổng cộng | Hiển thị tổng số tiền |
| chi tiết | Hiển thị chi tiết từng dòng |

Giá trị của Loại bút toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hóa đơn nhà cung cấp | - |
| Hóa đơn điều chỉnh giảm | - |
| Bút toán | - |

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giữ lại bảo hành | Giữ lại tiền bảo hành |
| Thu hồi HTTC | Cyrtalized |

Giá trị của Loại hợp đồng liên danh:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chi phí hoạt động | Chi phí hoạt động |
| Chi phí phụ trợ xây dựng | Chi phí phụ trợ chiếm xây dựng |

## Giá trị tự động điền

Lúc tạo mới:
- Ngày hóa đơn: mặc định fields.Date.context_today; điền khi đổi Ngày và giờ
- Nhân viên: mặc định _default_employee_id; lấy từ Báo cáo chi phí
- Công ty: mặc định tính lúc tạo mới [Code]
- Số lượng: mặc định 1
- Trạng thái: mặc định Chờ báo cáo; tự tính từ Báo cáo chi phí (có lưu)
- Tiền tệ: mặc định tính lúc tạo mới [Code]; tự tính từ Sản phẩm có chi phí (có lưu)
- Thanh toán bởi: mặc định Nhân viên (để bồi hoàn); lấy từ Báo cáo chi phí
- Bồi hoàn ở Phiếu lương: mặc định False; điền khi đổi Thanh toán bởi
- Hóa đơn không hợp lệ ?: mặc định False
- Loại hợp đồng liên danh: mặc định Chi phí hoạt động
- Khách hàng cần xuất lại hóa đơn: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Có thể xuất lại hóa đơn (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Ngày và giờ: hệ thống điền Ngày hóa đơn
- Khi đổi Thanh toán bởi: hệ thống điền Bồi hoàn ở Phiếu lương
- Khi đổi Loại: hệ thống điền Danh mục

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trạng thái, Tiền tệ, Khách hàng cần xuất lại hóa đơn, Mô tả, Đơn vị tính, Tiền thuế (nguyên tệ), Tiền thuế, Tổng (nguyên tệ), Tổng thành tiền (nguyên tệ), Tổng, Tài khoản, Bao gồm thuế, Ngày vào sổ, Loại bút toán, Số tiền được duyệt, Tài khoản phân tích nguồn, Tổng thành tiền, Loại, Tỷ giá, Giai đoạn phê duyệt, Số tiền đã thanh toán, Số tiền còn lại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Report | ẩn khi Số lượng đính kèm ≤ 0 hoặc Báo cáo chi phí | - | Chuẩn Odoo | có |
| View Report | ẩn khi không Báo cáo chi phí hoặc Số lượng đính kèm < 1 | - | Chuẩn Odoo | có |
| Split Expense | ẩn khi Báo cáo chi phí hoặc Sản phẩm có chi phí | - | Chuẩn Odoo | có |

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Kiểm tra quyền hạn: Nếu chi phí đang ở trạng thái khác Đã Trình hoặc Chờ báo cáo và người dùng không thuộc nhóm quản lý chi phí, hệ thống báo "You don't have the rights to bypass the validation process of this expense." [Code]
  2. Kiểm tra quyền chỉnh sửa: Nếu chi phí có liên kết với báo cáo chi phí, hệ thống kiểm tra quyền truy cập ghi trên báo cáo chi phí. Nếu không có quyền, hệ thống báo "You are not authorized to edit this expense report." [Code]
  3. Kiểm tra quyền chỉnh sửa báo cáo: Nếu chi phí có liên kết với báo cáo chi phí và các trường thuế, phân bổ phân tích hoặc tài khoản được chỉnh sửa, hệ thống kiểm tra xem chi phí có cho phép chỉnh sửa hay không. Nếu không, hệ thống báo "You are not authorized to edit this expense report." [Code]
  4. Thực hiện ghi dữ liệu: Hệ thống thực thi việc lưu thay đổi.
  5. Cập nhật thông tin nhân viên: Nếu chi phí có liên kết với báo cáo chi phí, hệ thống kiểm tra số lượng nhân viên trong báo cáo chi phí. Nếu chỉ có 1 nhân viên, hệ thống cập nhật nhân viên cho báo cáo chi phí. Nếu có nhiều hơn 1 nhân viên, hệ thống gỡ bỏ liên kết báo cáo chi phí của chi phí đó. [Code]
  6. Cập nhật báo cáo chi phí: Nếu báo cáo chi phí bị thay đổi, hệ thống xử lý các tệp đính kèm liên quan đến báo cáo chi phí cũ và sao chép các tệp đính kèm từ chi phí sang báo cáo chi phí mới. [Code]
  7. Kiểm tra theo dõi chi phí: Nếu không có trong ngữ cảnh tắt theo dõi, hệ thống xác định các trường cần theo dõi trong báo cáo chi phí. [Code]
  8. Thực hiện ghi dữ liệu: Hệ thống thực thi việc lưu thay đổi.
  9. Ghi nhật ký theo dõi: Nếu có các trường cần theo dõi và có dữ liệu ban đầu, hệ thống xác định các chi phí cần theo dõi (có báo cáo chi phí và trạng thái báo cáo chi phí khác Đã Trình). Hệ thống ghi nhật ký thay đổi cho các trường được theo dõi và gửi thông báo cập nhật dòng chi phí đến báo cáo chi phí. [Code]
  10. Kiểm tra thuế: Nếu không có trong ngữ cảnh bỏ qua kiểm tra thuế, hệ thống kiểm tra các chi phí có trạng thái Đã Trình. Nếu có thay đổi về tổng số tiền thuế, hệ thống báo "When in submitted status, you may only adjust the tax type or remove non-taxable taxes" [Code]
  11. Thực hiện ghi dữ liệu: Hệ thống thực thi việc lưu thay đổi.
- Dữ liệu tự lấy: không có
- Kết quả: Báo cáo chi phí được cập nhật; không có
- Tác động phụ: ghi chatter; gửi thông báo cập nhật dòng chi phí đến báo cáo chi phí [Code]
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống tạo bản ghi mới từ dữ liệu nhập vào.
  2. Hệ thống lấy danh sách mã tài liệu từ trường Mã tài liệu xây dựng riêng của chứng từ liên quan đến dòng chi phí.
  3. Hệ thống thêm tài liệu vào yêu cầu dựa trên danh sách mã tài liệu đã lấy.
- Dữ liệu tự lấy: Mã tài liệu xây dựng riêng lấy từ chứng từ liên quan đến dòng chi phí
- Kết quả: sinh chứng từ ở trạng thái Chờ báo cáo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Report trên Chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Chờ báo cáo, dữ liệu bắt buộc:
  - Chỉ các chi phí có số tiền lớn hơn 0 mới được chọn báo cáo
  - Các chi phí được chọn phải đang ở trạng thái Chờ báo cáo và chưa được báo cáo trước đó
  - Các chi phí được chọn phải thuộc về cùng một nhân viên
  - Các chi phí được chọn phải có sản phẩm
  - Các chi phí được chọn phải thuộc về cùng một công ty
  - Nếu không thỏa mãn, hệ thống báo "You cannot report twice the same line!", "You cannot report the expenses without amount!", "You cannot report the expenses for different employees in the same report.", "You can not create report without category.", "You cannot report expenses for different companies in the same report."
- Các bước xử lý:
  1. Kiểm tra các điều kiện báo cáo
  2. Phân loại chi phí thành chi phí cá nhân (Phương thức thanh toán là 'own_account') và chi phí công ty
  3. Tạo báo cáo cho chi phí cá nhân và chi phí công ty (nếu có cả hai loại) hoặc tạo báo cáo cho tất cả chi phí (nếu chỉ có một loại)
  4. Trả về giao diện báo cáo mới
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh báo cáo ở trạng thái Chờ báo cáo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Split Expense
- Kích hoạt: nút Split Expense trên Báo cáo chi phí hoặc Sản phẩm có chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tính toán giá trị chia đôi dựa trên tổng số tiền của chi phí hiện tại.
  2. Hệ thống thực hiện làm tròn giá trị chia đôi theo quy tắc làm tròn lên và làm tròn xuống dựa trên số thập phân của loại tiền tệ.
  3. Hệ thống tạo mới hai bản ghi chi phí với giá trị đã làm tròn.
  4. Hệ thống gán thông tin sản phẩm, thuế, loại tiền tệ, công ty, phân bổ phân tích, nhân viên và đơn hàng bán cho các bản ghi mới.
  5. Hệ thống tạo cửa sổ báo cáo để hiển thị các bản ghi vừa chia tách.
- Dữ liệu tự lấy: các trường lấy từ chi phí hiện tại
- Kết quả: sinh 2 chứng từ Chi phí ở trạng thái Chờ báo cáo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View Report
- Kích hoạt: nút View Report trên Chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Báo cáo chi phí hoặc Số lượng đính kèm < 1
- Các bước xử lý:
  1. Hệ thống hiển thị giao diện báo cáo chi phí
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bồi hoàn ở Phiếu lương, Tiền tệ, Công ty | "Could not set Reimbursed in Payslip for the expense '%s [%s]' while its currency differs from the corresponding company's currency. You may need to uncheck the Reimbursed in Payslip first." | [?] |
| Lưu thay đổi Là hợp đồng liên danh, Số tiền đã thanh toán, Tổng (nguyên tệ), Số tiền còn lại | "The remain amount cannot be negative." | [?] |
| Lưu thay đổi Là hợp đồng liên danh, Số tiền đã thanh toán, Tổng (nguyên tệ), Số tiền còn lại | "The paid amount cannot be greater than the total amount." | [?] |
| Lưu | "You cannot delete a posted or approved expense." | [?] |
| Bấm nút Create Report | "You are not authorized to edit this expense." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô tả | Chờ báo cáo | Cho phép sửa |
| Ngày hóa đơn | Chờ báo cáo | Cho phép sửa |
| Nhân viên | Chờ báo cáo | Cho phép sửa |
| Công ty | Chờ báo cáo | Không cho phép sửa |
| Danh mục | Chờ báo cáo | Cho phép sửa |
| Đơn vị tính | Chờ báo cáo | Cho phép sửa |
| Danh mục đơn vị | Chờ báo cáo | Không cho phép sửa |
| Số lượng | Chờ báo cáo | Cho phép sửa |
| Ghi chú Nội bộ | Chờ báo cáo | Cho phép sửa |
| Số lượng đính kèm | Chờ báo cáo | Khóa |
| Trạng thái | Chờ báo cáo | Không cho phép sửa |
| Báo cáo chi phí | Chờ báo cáo | Không cho phép sửa |
| Tiền thuế (nguyên tệ) | Chờ báo cáo | Khóa |
| Tiền thuế | Chờ báo cáo | Cho phép sửa |
| Tổng (nguyên tệ) | Chờ báo cáo | Cho phép sửa |
| Tổng | Chờ báo cáo | Cho phép sửa |
| Đơn giá | Chờ báo cáo | Khóa |
| Tiền tệ | Chờ báo cáo | Khóa |
| Báo cáo đơn vị tiền tệ của công ty | Chờ báo cáo | Không cho phép sửa |
| Tỷ giá | Chờ báo cáo | Không cho phép sửa |
| Nhãn tỷ giá tiền tệ | Chờ báo cáo | Không cho phép sửa |
| Thanh toán bởi | Chờ báo cáo | Cho phép sửa |
| Tài khoản | Chờ báo cáo | Cho phép sửa |
| Bao gồm thuế | Chờ báo cáo | Cho phép sửa |
| Ngày vào sổ | Chờ báo cáo | Cho phép sửa |
| Số hóa đơn | Chờ báo cáo | Cho phép sửa |
| Nhà cung cấp | Chờ báo cáo | Cho phép sửa |
| Tạo hóa đơn | Chờ báo cáo | Cho phép sửa |
| Ký hiệu hóa đơn | Chờ báo cáo | Khóa |
| Ngày đến hạn | Chờ báo cáo | Cho phép sửa |
| Project | Chờ báo cáo | Cho phép sửa |
| Job Order | Chờ báo cáo | Cho phép sửa |
| Photo 1 | Chờ báo cáo | Cho phép sửa |
| Photo 2 | Chờ báo cáo | Cho phép sửa |
| Photo 3 | Chờ báo cáo | Cho phép sửa |
| Photo 4 | Chờ báo cáo | Cho phép sửa |
| Khách hàng cần xuất lại hóa đơn | Chờ báo cáo | Cho phép sửa |
| Có thể xuất lại hóa đơn | Chờ báo cáo | Khóa |
| Bồi hoàn ở Phiếu lương | Chờ báo cáo | Cho phép sửa |
| Phiếu lương | Chờ báo cáo | Không cho phép sửa |
| Diễn giải thuế | Chờ báo cáo | Khóa |
| Phương án kinh doanh | Chờ báo cáo | Khóa |
| Mục chi phí | Chờ báo cáo | Khóa |
| Phân bổ phân tích | Chờ báo cáo | Cho phép sửa |
| Tên TK | Chờ báo cáo | Không cho phép sửa |
| MST NCC | Chờ báo cáo | Không cho phép sửa |
| Địa chỉ NCC | Chờ báo cáo | Không cho phép sửa |
| Các trường khác | Để Trình, Đã phê duyệt, Bị từ chối, Hoàn tất | Khóa |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm mới chứng từ khi ở trạng thái Chờ báo cáo.
- Hệ thống cho phép xóa chứng từ khi ở trạng thái Chờ báo cáo.

Xóa chứng từ:
- Chứng từ chỉ có thể xóa khi ở trạng thái Chờ báo cáo.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo

Cron
Không có.

Hành động tự động
Hệ thống thực hiện các hành động sau:
*   Gửi thông báo nội bộ cho hành động phê duyệt trùng lặp.
*   Gửi thông báo nội bộ cho hành động gửi email thành công.
*   Ghi nhật ký theo dõi dòng chi phí.

Email
Hệ thống gửi email với tiêu đề "Trip Details: [Tên yêu cầu đi công tác]" đến người dùng có liên quan.

Việc cần làm
Hệ thống thực hiện các tác vụ sau:
*   Gửi thông báo nội bộ cho hành động phê duyệt trùng lặp.
*   Gửi thông báo nội bộ cho hành động gửi email thành công.
*   Ghi nhật ký theo dõi dòng chi phí.

Theo dõi trên chứng từ
Hệ thống theo dõi các thay đổi sau trên chứng từ Chi phí:
*   Nhân viên
*   Danh mục
*   Số lượng
*   Tiền thuế (nguyên tệ)
*   Tổng (nguyên tệ)
*   Tổng thành tiền (nguyên tệ)
*   Tổng
*   Đơn giá
*   Tỷ giá
*   Thanh toán bởi
*   Tài khoản
*   Bao gồm thuế
*   Khách hàng cần xuất lại hóa đơn

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên chứng từ Chi phí, hệ thống thực hiện các hành động sau:

Đề nghị thanh toán
Khi thực hiện hành động xác nhận chi phí, hệ thống tạo mới chứng từ Đề nghị thanh toán. Hệ thống mở giao diện biểu mẫu của chứng từ này để người dùng tiếp tục xử lý.

Chia sẻ chi phí
Khi thực hiện hành động chia sẻ chi phí, hệ thống tạo mới các bản ghi trong Chia sẻ chi phí. Sau đó, hệ thống hiển thị cửa sổ Tính năng chia sẻ chi phí để người dùng thực hiện phân bổ.

Gửi thông báo
Hệ thống gửi thông báo thành công sau khi xử lý chi phí.

Lưu ý:
Các hành động tạo chứng từ hoặc gửi thông báo diễn ra dựa trên các nút chức năng tương ứng trên giao diện. Các bút toán kế toán hoặc phiếu kho liên quan chưa được xác định [?].

## Báo cáo liên quan

Truy cập tại mục Phân tích.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Chi phí.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: biểu đồ, bảng xoay, cây, biểu mẫu.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: chưa xác định [?].

### My Expenses
Truy cập tại mục Phân tích.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Chi phí.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: cây, thẻ, biểu mẫu, biểu đồ, bảng xoay, hoạt động.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| Team Approver | có | có | có | có |
| Administrator | có | có | có | có |
| Officer | có | - | - | - |
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu một người dùng thuộc nhiều nhóm, họ có quyền của tất cả các nhóm đó. Quy tắc lọc bản ghi áp dụng cho mọi người hoặc cho nhóm cụ thể tùy theo cấu hình. Đối với quy tắc toàn cục, tất cả các điều kiện phải thỏa mãn đồng thời; đối với quy tắc nhóm, chỉ cần một điều kiện thỏa mãn.

Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty để đảm bảo dữ liệu riêng biệt. Các trường, nút và menu hiển thị hoặc ẩn dựa trên nhóm người dùng được gán. Một số chức năng được thiết lập để vượt phân quyền nhằm phục vụ các tác vụ hệ thống.

Quy tắc lọc bản ghi:
- Nhân viên: Chỉ thấy các bản ghi thuộc quyền sở hữu cá nhân hoặc có liên quan đến thông tin liên hệ của họ.
- Nhân viên (quyền cơ bản): Chỉ thấy bản ghi của chính mình khi ở trạng thái dự thảo hoặc đã báo cáo.
- Nhân viên (không được sửa đổi): Không được chỉnh sửa bản ghi nếu không ở trạng thái dự thảo hoặc đã báo cáo.
- Nhân viên quản lý nhóm: Chỉ thấy bản ghi thuộc quyền quản lý của họ.
- Nhân viên quản lý chi phí: Chỉ thấy bản ghi thuộc công ty đang chọn.
- Nhân viên lương: Chỉ thấy các bản ghi đã được thanh toán trong phiếu lương.

Vai trò và quyền hạn:
- Nhân viên lương: Có quyền xem bản ghi [?].
- Nhân viên quản lý chi phí: Có quyền đọc, ghi, tạo và xóa bản ghi.
- Nhân viên quản lý nhóm: Có quyền đọc, ghi, tạo và xóa bản ghi.
- Nhân viên (quyền cơ bản): Có quyền đọc, ghi, tạo và xóa bản ghi.

> **Lưu ý:** Các quy tắc lọc bản ghi được áp dụng đồng thời để giới hạn phạm vi dữ liệu hiển thị cho từng nhóm người dùng.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tệp đính kèm | Danh sách dòng con của chứng từ | Tài liệu đính kèm |
| Định khoản | Danh sách dòng con của chứng từ | Chi tiết bút toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/hr_expense.md](../../_tech/ke_toan_tai_chinh/hr_expense.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
