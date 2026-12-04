---
title: Phiếu giá IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: construction.ipc
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Phiếu giá IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý IPC
- [Ai thao tác](#phân-quyền): Người dùng quản lý chứng từ IPC
- [Quy trình](#quy-trình): Tạo chứng từ, tính toán dữ liệu, ghi nhận giá trị nghiệm thu và yêu cầu thanh toán
- [Trường và công thức chính](#công-thức-tính): Tổng tiền tính bằng Tổng giá trị điều chỉnh cộng Tổng thuế cộng Số tiền điều chỉnh IPC
- [Nút chính](#nút-bấm-và-chức-năng): Nút Compute cập nhật các trường giá trị hợp đồng và thuế
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Invoicing, Project, và Customers

## Hỏi đáp nhanh

#### Phiếu giá IPC: Nút Tính toán dùng để làm gì?
Cách hỏi khác: Cách cập nhật các trường Giá trị Hợp đồng và Thuế?; Nút Tính toán có tác dụng gì?
Nút này cập nhật các trường: Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế), Giá trị Thuế Hợp đồng & Phụ lục hợp đồng, Tổng giá trị Hợp đồng & Phụ lục Hợp đồng.
Điều kiện sử dụng là khi trạng thái là Đã phê duyệt hoặc Chỉ đọc hoặc Có thể hủy bỏ không.
Xem mục Quy trình.

#### Phiếu giá IPC: Làm thế nào để cập nhật đơn giá của tất cả BOQs?
Cách hỏi khác: Cách cập nhật đơn giá BOQ; Nút Update Prices dùng để làm gì?
Nhấn nút Update Prices để cập nhật đơn giá của tất cả BOQs dựa trên tỷ lệ phần trăm mới.
Nút này hiển thị khi trạng thái là Chỉ đọc.
Xem mục Quy trình.

#### Phiếu giá IPC: Tại sao không thể bấm nút Yêu cầu thanh toán?
Cách hỏi khác: Tại sao nút Request Payment không hiển thị?; Điều kiện để hiện nút Yêu cầu thanh toán là gì?
Nút này hiển thị khi không có Giao dịch ngoại tệ hoặc Số lượng bút toán là < 1.
Nút này cũng hiển thị khi không Cho phép yêu cầu thanh toán.
Xem mục Quy trình.

#### Phiếu giá IPC: Làm thế nào để tạo bút toán thủ công?
Cách hỏi khác: Cách tạo bút toán thủ công; Nút Tạo bút toán thủ công hiển thị khi nào?
Nhấn nút Tạo bút toán thủ công khi không có lệnh Tạo khoản giữ lại hoặc khi trạng thái là đã Tạo bút toán.
Xem mục Quy trình.

#### Phiếu giá IPC: Làm thế nào để xem các bút toán kế toán liên quan?
Cách hỏi khác: Cách xem bút toán; Nút Xem bút toán kế toán hiển thị khi nào?
Nhấn nút Xem bút toán kế toán khi số lượng bút toán là 0.
Hệ thống sẽ hiển thị các bút toán kế toán liên quan.
Xem mục Xem và kiểm tra.

#### Phiếu giá IPC: Làm thế nào để xem hóa đơn CDI?
Cách hỏi khác: Cách xem hóa đơn CDI; Nút Xem hóa đơn CDI hiển thị khi nào?
Nhấn nút Xem hóa đơn CDI khi không có giao dịch Ngoại thương hoặc số lượng hóa đơn CDI là 0.
Hệ thống sẽ hiển thị các hóa đơn CDI.
Xem mục Xem và kiểm tra.

#### Phiếu giá IPC: Cách tính Giá trị thanh toán đợt này?
Cách hỏi khác: Công thức tính Giá trị thanh toán đợt này; Giá trị thanh toán đợt này tính như thế nào?
Giá trị thanh toán đợt này = Giá trị thực hiện (Sau VAT) - Tổng (Số tiền thu hồi + Số tiền khấu trừ + Số tiền giữ lại).
Ví dụ: Giá trị thực hiện (Sau VAT) là 1000, Số tiền thu hồi là 100, Số tiền khấu trừ là 50, Số tiền giữ lại là 50 thì Giá trị thanh toán đợt này là 800 (số liệu minh họa).
Xem mục Công thức tính.

#### Phiếu giá IPC: Giá trị thanh toán đợt này tính như thế nào?
Cách hỏi khác: Công thức tính giá trị thanh toán đợt này; Cách tính số tiền thanh toán đợt này
Giá trị thanh toán đợt này bằng Giá trị thực hiện (Sau VAT) trừ đi Tổng (Số tiền thu hồi + Số tiền khấu trừ + Số tiền giữ lại).
Ví dụ:
- Giá trị thực hiện (Sau VAT): 1000
- Số tiền thu hồi: 100
- Số tiền khấu trừ: 50
- Số tiền giữ lại: 50
- Giá trị thanh toán đợt này: 1000 - (100 + 50 + 50) = 800 (số liệu minh họa)
Xem mục Công thức tính

#### Phiếu giá IPC: Số tiền đã điều chỉnh được tính như thế nào?
Cách hỏi khác: Cách tính số tiền đã điều chỉnh; Công thức tính số tiền điều chỉnh
Số tiền đã điều chỉnh bằng Tổng (Giá trị điều chỉnh chưa thuế của từng dòng BOQ).
Ví dụ:
- Dòng BOQ 1: Giá trị chưa thuế là 100, Giá trị điều chỉnh chưa thuế là 10
- Dòng BOQ 2: Giá trị chưa thuế là 200, Giá trị điều chỉnh chưa thuế là 20
- Số tiền đã điều chỉnh = 10 + 20 = 30 (số liệu minh họa)
Xem mục Công thức tính

#### Phiếu giá IPC: Tạm ứng của khách hàng lấy từ đâu?
Cách hỏi khác: Trường Tạm ứng của khách hàng lấy từ đâu; Có thể sửa lại Tạm ứng của khách hàng không?
Trường này lấy từ Số tiền tạm ứng trên đơn bán hàng. Nếu không có đơn bán hàng, giá trị bằng 0.
Ví dụ:
- Số tiền tạm ứng trên đơn bán hàng: 500
- Tạm ứng của khách hàng: 500 (số liệu minh họa)
Xem mục Công thức tính

#### Phiếu giá IPC: Giá trị nghiệm thu lũy kế tính như thế nào?
Cách hỏi khác: Cách tính giá trị nghiệm thu lũy kế; Công thức giá trị nghiệm thu lũy kế
Giá trị nghiệm thu lũy kế bằng Giá trị đã nghiệm thu trước đó cộng với Giá trị IPC cuối cùng.
Ví dụ:
- Giá trị đã nghiệm thu trước đó: 500
- Giá trị IPC cuối cùng: 200
- Giá trị nghiệm thu lũy kế: 700 (số liệu minh họa)
Xem mục Công thức tính

#### Phiếu giá IPC: Tổng tiền (Total Amount) tính như thế nào?
Cách hỏi khác: Cách tính Tổng tiền; Công thức tính Total Amount
Tổng tiền bằng Tổng giá trị điều chỉnh cộng Tổng thuế cộng Số tiền điều chỉnh IPC. Nếu phương thức tính thuế là 'round_globally', hệ thống tính toán dựa trên các dòng cơ sở và kết quả thuế từ hệ thống thuế. Nếu không, hệ thống tính tổng thuế từ các dòng BOQ.
Ví dụ:
- Tổng giá trị điều chỉnh: 100
- Tổng thuế: 10
- Số tiền điều chỉnh IPC: 50
- Tổng tiền: 100 + 10 + 50 = 160 (số liệu minh họa)
Xem mục Công thức tính

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào các đường dẫn sau để quản lý chứng từ:
- Invoicing ‣ Vendors ‣ IPC
- Project ‣ IPC ‣ Customer IPC
- Invoicing ‣ Customers ‣ IPC

Các danh mục cần khai báo trước bao gồm:
- Dự án
- Loại IPC
- Nhà thầu
- Tài khoản phân tích
- Công ty
- Kỹ sư công trường
- Người phê duyệt
- Trạng thái
- Người phụ trách
- Tiền tệ
- Quản lý dự án
- Gói thầu
- Sản phẩm giữ lại
- Sản phẩm thu hồi tạm ứng
- Khách hàng
- Hợp đồng nhà đầu tư
- Hợp đồng nhà thầu
- Sổ nhật ký
- Phiếu giá IPC
- Điều chỉnh IPC
- Assigned Accountant
- Progress Report Approver

Các tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ:
Hệ thống tự động cấp số dựa trên loại chứng từ:
- Chứng từ khách hàng: CUST/IPC/ [Số thứ tự]
- Chứng từ nhà cung cấp: VENDOR/IPC/ [Số thứ tự]

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo và hiển thị thông tin đơn hàng/hóa đơn:
   - Nút Tạo đơn mua hàng hiển thị khi không hiển thị đơn mua hàng/hóa đơn nhà cung cấp hoặc Lựa chọn là Tạo Đơn mua hàng hoặc Số lượng hóa đơn nhà cung cấp > 0.
   - Nút Tạo đơn mua hàng hiển thị khi Lựa chọn khác Tạo Hóa đơn NCC.
   - Nút Chọn Đơn mua hàng đã có hiển thị khi Lựa chọn khác Tạo Hóa đơn NCC.
   - Nút Tạo Hóa đơn khách hàng hiển thị khi Lựa chọn khác Hóa đơn khách hàng.
   - Nút Chọn Hóa đơn khách hàng đã có hiển thị khi Lựa chọn khác Hóa đơn khách hàng.
   - Nút Hiển thị đơn mua hàng hiển thị khi Số đơn hàng là 0 hoặc Lựa chọn là Tạo Hóa đơn NCC.
   - Nút Hiển thị Hóa đơn nhà cung cấp hiển thị khi Số lượng hóa đơn nhà cung cấp là 0 hoặc Lựa chọn là Tạo Đơn mua hàng.
   - Nút Hiển thị Hóa đơn khách hàng hiển thị khi Số lượng hóa đơn khách hàng là 0 hoặc Lựa chọn khác Hóa đơn khách hàng.
   - Nút Hiển thị Hóa đơn điều chỉnh giảm hiển thị khi Số lượng hóa đơn điều chỉnh giảm là 0.
   - Nút Hiển thị Hóa đơn điều chỉnh giảm khách hàng hiển thị khi Số lượng hóa đơn điều chỉnh giảm là 0.

2. Tính toán và cập nhật dữ liệu:
   - Nút Tính toán tự động cập nhật các trường: Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế), Giá trị Thuế Hợp đồng & Phụ lục hợp đồng, Tổng giá trị Hợp đồng & Phụ lục Hợp đồng khi trạng thái là Đã phê duyệt hoặc Chỉ đọc hoặc Có thể hủy bỏ không.
   - Nút Cập nhật giá cập nhật đơn giá của tất cả BOQs dựa trên tỷ lệ phần trăm mới khi trạng thái là Chỉ đọc.
   - Nút Cập nhật phân bổ phân tích hiển thị khi trạng thái là Chỉ đọc hoặc Có thể hủy bỏ không hoặc Đã phê duyệt hoặc Đã thanh toán.
   - Nút Cập nhật thuế hiển thị khi trạng thái là Chỉ đọc hoặc Có thể hủy bỏ không hoặc Đã phê duyệt hoặc Đã thanh toán.

3. Ghi nhận và yêu cầu thanh toán:
   - Nút Ghi nhận giá trị nghiệm thu hiển thị khi không có Giao dịch ngoại tệ hoặc không hiển thị Ghi nhận giá trị nghiệm thu.
   - Nút Yêu cầu thanh toán hiển thị khi không có Giao dịch ngoại tệ hoặc Số lượng bút toán là < 1.
   - Nút Yêu cầu thanh toán hiển thị khi không Cho phép yêu cầu thanh toán.
   - Nút Tạo bút toán thủ công hiển thị khi không Tạo khoản giữ lại hoặc Đã tạo bút toán.

4. Xem các thông tin liên quan:
   - Nút Xem bút toán hiển thị khi Số lượng bút toán là 0.
   - Nút Xem phiếu nhập kho hiển thị khi Số lượng phiếu nhập kho là 0.
   - Nút Xem thanh toán biến động hiển thị khi Số lượng thanh toán biến động là 0.
   - Nút Xem thanh toán tạm tính hiển thị khi Số lượng thanh toán tạm tính là 0.
   - Nút Xem thanh toán tạm tính thu hồi hiển thị khi Số lượng thanh toán tạm tính thu hồi là 0.
   - Nút Xem hóa đơn CDI hiển thị khi không có Giao dịch ngoại tệ hoặc Số lượng hóa đơn CDI là 0.
   - Nút Xem yêu cầu quy trình hiển thị khi Số lượng yêu cầu là 0.
   - Nút Gửi bằng Email luôn hiển thị.

> **Lưu ý:** Các hành vi thay đổi dữ liệu hoặc hiển thị điều kiện phụ thuộc vào các trường cấu hình và trạng thái hiện tại của chứng từ.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn menu Customer IPC hoặc Preview Vendor IPC để bắt đầu tạo chứng từ.
2. Nhấn nút Create Purchase Order khi chưa hiển thị đơn mua hàng/hóa đơn nhà cung cấp hoặc khi lựa chọn là Tạo Hóa đơn NCC hoặc Số đơn hàng > 0.
3. Nhấn nút Create Vendor Bill khi chưa hiển thị đơn mua hàng/hóa đơn nhà cung cấp hoặc khi lựa chọn là Tạo Đơn mua hàng hoặc Số lượng hóa đơn nhà cung cấp > 0.
4. Nhấn nút Create Customer Invoice khi lựa chọn khác Hóa đơn khách hàng.
5. Nhấn nút Create Vendor Bill khi lựa chọn khác Tạo Hóa đơn NCC.
6. Nhấn nút Create Manual Entries khi không có lệnh Tạo khoản giữ lại hoặc khi trạng thái là đã Tạo bút toán.
7. Nhấn nút Recognize Acceptance Value khi không có giao dịch Ngoại thương hoặc không hiển thị nút này.
8. Nhấn nút Request Payment khi không có giao dịch Ngoại thương hoặc số lượng bút toán kế toán nhỏ hơn 1.
9. Nhấn nút Payment Request khi không bật Cho phép yêu cầu thanh toán.
10. Nhấn nút Send by Email để gửi thông tin qua email.
11. Nhấn nút View để xem chi tiết.
12. Nhấn nút show_purchase_order_ipc_construction khi Số đơn hàng là 0 hoặc Lựa chọn là Tạo Hóa đơn NCC.
13. Nhấn nút show_vendor_bill_ipc_construction khi Số lượng hóa đơn nhà cung cấp là 0 hoặc Lựa chọn là Tạo Đơn mua hàng.
14. Nhấn nút show_customer_invoice_ipc_construction khi Số lượng hóa đơn khách hàng là 0 hoặc Lựa chọn khác Hóa đơn khách hàng.
15. Nhấn nút Select Existed Vendor Bill khi lựa chọn khác Tạo Hóa đơn NCC.
16. Nhấn nút Select Existed Customer Invoice khi lựa chọn khác Hóa đơn khách hàng.
17. Nhấn nút show_vendor_credit_note_ipc_construction khi Số lượng hóa đơn điều chỉnh giảm là 0.
18. Nhấn nút show_customer_credit_note_ipc_construction khi Số lượng hóa đơn điều chỉnh giảm là 0.
19. Nhấn nút Xem bút toán kế toán khi số lượng bút toán kế toán là 0.
20. Nhấn nút Xem phiếu nhập kho khi số lượng phiếu nhập kho là 0.
21. Nhấn nút action_view_variation_payment_ipcs khi số lượng thanh toán biến động là 0.
22. Nhấn nút Xem thanh toán tạm tính khi số lượng thanh toán tạm tính là 0.
23. Nhấn nút Xem thanh toán tạm tính thu hồi khi số lượng thanh toán tạm tính thu hồi là 0.
24. Nhấn nút Xem hóa đơn CDI khi không có giao dịch Ngoại thương hoặc số lượng hóa đơn CDI là 0.
25. Nhấn nút action_view_workflow_request khi số lượng yêu cầu là 0.
26. Nhấn nút update_analytic_distribution khi trạng thái là Chỉ đọc hoặc Có thể hủy bỏ không hoặc Đã phê duyệt hoặc Đã thanh toán.
27. Nhấn nút update_tax khi trạng thái là Chỉ đọc hoặc Có thể hủy bỏ không hoặc Đã phê duyệt hoặc Đã thanh toán.
28. Nhấn nút Compute khi trạng thái là Đã phê duyệt hoặc Chỉ đọc hoặc Có thể hủy bỏ không để cập nhật các trường: Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế), Giá trị Thuế Hợp đồng & Phụ lục hợp đồng, Tổng giá trị Hợp đồng & Phụ lục Hợp đồng.
29. Nhấn nút Update Prices khi trạng thái là Chỉ đọc.

> **Quan trọng:** Việc nhấn nút Update Prices sẽ cập nhật đơn giá của tất cả BOQs dựa trên tỷ lệ phần trăm mới.

Kết quả sau khi thực hiện: Hệ thống khởi tạo chứng từ mới với các trường bắt buộc gồm Số IPC, Dự án, Công ty.

### Xem và kiểm tra
1. Nhấn nút View để xem thông tin chi tiết của chứng từ.
2. Nhấn nút Xem bút toán kế toán để xem các bút toán kế toán liên quan khi số lượng bút toán là 0.
3. Nhấn nút Xem phiếu nhập kho để xem các phiếu nhập kho liên quan khi số lượng phiếu nhập kho là 0.
4. Nhấn nút action_view_variation_payment_ipcs để xem các thanh toán biến động khi số lượng thanh toán biến động là 0.
5. Nhấn nút Xem thanh toán tạm tính để xem các thanh toán tạm tính khi số lượng thanh toán tạm tính là 0.
6. Nhấn nút Xem thanh toán tạm tính thu hồi để xem các thanh toán tạm tính thu hồi khi số lượng thanh toán tạm tính thu hồi là 0.
7. Nhấn nút Xem hóa đơn CDI để xem các hóa đơn CDI khi không có giao dịch Ngoại thương hoặc số lượng hóa đơn CDI là 0.
8. Nhấn nút action_view_workflow_request để xem các yêu cầu khi số lượng yêu cầu là 0.

Kết quả sau khi thực hiện: Hệ thống hiển thị thông tin chi tiết hoặc danh sách liên quan đến chứng từ.

## Kịch bản minh họa

Kịch bản này mô tả quá trình tạo Phiếu giá IPC cho khách hàng khi có các dòng báo giá và thực hiện thu hồi tạm ứng.

1. Khởi tạo và chọn loại chứng từ: Người dùng chọn Lựa chọn là Tạo Hóa đơn khách hàng. Hệ thống hiển thị nút Chọn Hóa đơn khách hàng đã có.
2. Nhập dữ liệu báo giá: Người dùng nhập các dòng báo giá. Ví dụ:
   - Dòng báo giá 1: Giá trị chưa thuế là 100, Giá trị điều chỉnh chưa thuế là 10.
   - Dòng báo giá 2: Giá trị chưa thuế là 200, Giá trị điều chỉnh chưa thuế là 20.
3. Tính toán giá trị: Người dùng nhấn nút Tính toán. Hệ thống tự động cập nhật:
   - Số tiền đã điều chỉnh: 30 (số liệu minh họa).
   - Giá trị hợp đồng: 1000 (số liệu minh họa).
   - Tổng tiền: 160 (số liệu minh họa).
4. Xác nhận thu hồi tạm ứng: Người dùng thực hiện hành động tạo thu hồi thanh toán tạm tính. Hệ thống tự động tạo Phiếu giá IPC.
5. Kiểm tra thu hồi: Hệ thống kiểm tra điều kiện:
   - Tạm ứng của khách hàng: 500 (số liệu minh họa).
   - Số tiền thu hồi tạm ứng: 500 (số liệu minh họa).
   - Kết quả: Đã hoàn tất thu hồi tạm ứng: Đúng (số liệu minh họa).
6. Xem thông tin liên quan: Người dùng nhấn nút Hiển thị hóa đơn khách hàng. Hệ thống mở cửa sổ hành động và lọc danh sách hóa đơn theo điều kiện: ID của Phiếu giá IPC hiện tại, loại chứng từ là hóa đơn xuất, và không phải là khoản tạm ứng.

### Kịch bản 2: Tạo Phiếu giá IPC cho nhà thầu và tạo đơn mua hàng

Kịch bản này mô tả quá trình tạo Phiếu giá IPC cho nhà thầu và hệ thống tự động tạo Đơn mua hàng khi có Sản phẩm giữ lại.

1. Khởi tạo và chọn loại chứng từ: Người dùng chọn Lựa chọn là Tạo Đơn mua hàng. Hệ thống hiển thị nút Hiển thị Hóa đơn nhà cung cấp.
2. Nhập dữ liệu báo giá: Người dùng nhập các dòng báo giá và chọn Sản phẩm giữ lại với Số tiền giữ lại lớn hơn 0.
3. Tính toán giá trị: Người dùng nhấn nút Tính toán. Hệ thống tự động cập nhật:
   - Giá trị nghiệm thu lũy kế: 700 (số liệu minh họa).
   - Giá trị thanh toán đợt này: 800 (số liệu minh họa).
   - Tổng tiền: 160 (số liệu minh họa).
4. Liên kết hệ thống: Do người dùng chọn Sản phẩm giữ lại, hệ thống tự động tạo Đơn mua và các Dòng đơn mua hàng khi thỏa mãn điều kiện:
   - Đã chọn Sản phẩm giữ lại.
   - Đã chọn Sản phẩm thu hồi trước.
5. Xem thông tin liên quan: Người dùng nhấn nút Hiển thị Hóa đơn nhà cung cấp. Hệ thống mở cửa sổ hành động để hiển thị các bút toán liên quan đến Phiếu giá IPC này, lọc theo điều kiện: ID của Phiếu giá IPC, loại bút toán là hóa đơn đầu vào và không phải là khoản tạm ứng. Hệ thống thiết lập ngữ cảnh mặc định cho loại bút toán là hóa đơn đầu vào và hiển thị tài khoản tin cậy.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (134 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số lượng hóa đơn nhà cung cấp | Vendor Bill Count | Số lượng hóa đơn nhà cung cấp liên quan. | Tùy chỉnh Xboss |
| Số đơn hàng | Purchase Order Count | Số lượng đơn hàng liên quan. | Tùy chỉnh Xboss |
| Số IPC | IPC Number | Số IPC để định danh chứng từ. | Tùy chỉnh Xboss |
| Dự án | Project | Dự án thực hiện công việc. | Tùy chỉnh Xboss |
| Loại IPC | IPC Type | Phân loại IPC khách hàng hoặc chủ đầu tư. | Tùy chỉnh Xboss |
| Nhà thầu | Contractor / SubContractor | Nhà thầu thực hiện công việc. | Tùy chỉnh Xboss |
| Ngày nghiệm thu | Acceptance Certificate Date | Ngày nghiệm thu công việc. | Tùy chỉnh Xboss |
| Dòng BOQ | BOQ Lines | Danh sách các dòng BOQ. | Tùy chỉnh Xboss |
| Giá trị sau thuế | Total Amount | Giá trị sau thuế của chứng từ. | Tùy chỉnh Xboss |
| Giá trị giữ lại | Retention Amount | Số tiền giữ lại của chứng từ. | Tùy chỉnh Xboss |
| Giá trị phải thanh toán ròng | Net Payable Amount | Số tiền phải thanh toán ròng. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết nội dung. | Tùy chỉnh Xboss |
| Tài khoản phân tích | Analytic Account | Tài khoản phân tích cho chứng từ. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý chứng từ. | Tùy chỉnh Xboss |
| Thu hồi tạm ứng | Advance Recovery | Số tiền thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Giá trị đã nghiệm thu trước đó | Previous Certified Amount | Giá trị đã nghiệm thu trước đó. | Tùy chỉnh Xboss |
| Giá trị nghiệm thu lũy kế | Cumulative Certified Amount | Giá trị nghiệm thu lũy kế. | Tùy chỉnh Xboss |
| Kỹ sư công trường | Site Engineer | Người phụ trách tại công trường. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Người phê duyệt chứng từ. | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái hiện tại của IPC. | Tùy chỉnh Xboss |
| Thẻ | Tags | Các thẻ gắn cho IPC. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | - | Tùy chỉnh Xboss |
| Ghi chú nội bộ | Internal Notes | Ghi chú nội bộ cho chứng từ. | Tùy chỉnh Xboss |
| Lựa chọn | Option | Lựa chọn bổ sung cho IPC. | Tùy chỉnh Xboss |
| Chỉ đọc | Stage Readonly | Trạng thái chỉ đọc của giai đoạn. | Tùy chỉnh Xboss |
| Hiển thị đơn mua hàng/hóa đơn nhà cung cấp | Show Po Vendor Bill | Hiển thị đơn mua hàng và hóa đơn. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Trạng thái hoạt động của chứng từ. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Quản lý dự án | Project Manager | Người quản lý dự án. | Tùy chỉnh Xboss |
| Gói thầu | Job Order | Gói thầu thực hiện công việc. | Tùy chỉnh Xboss |
| Có thể hủy bỏ không | Is Cancel | Cho phép hủy bỏ chứng từ. | Tùy chỉnh Xboss |
| Sản phẩm giữ lại | Retention Product | Sản phẩm dùng để giữ lại. | Tùy chỉnh Xboss |
| Tỷ lệ giữ lại (%) | Retention (%) | Tỷ lệ phần trăm giữ lại. | Tùy chỉnh Xboss |
| Sản phẩm thu hồi tạm ứng | Advance Recovery Product | Sản phẩm dùng để thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Tạm ứng của khách hàng | Customer Advance Payment | Số tiền tạm ứng của khách hàng. | Tùy chỉnh Xboss |
| Tạm ứng nhà thầu | Subcontractor Advance Payment | Tạm ứng của nhà thầu. | Tùy chỉnh Xboss |
| Khách hàng | Customer | Khách hàng liên quan. | Tùy chỉnh Xboss |
| Hợp đồng nhà đầu từ | Sale Contract | Hợp đồng nhà đầu tư. | Tùy chỉnh Xboss |
| Hợp đồng nhà thầu | Subcontractor Contract | Hợp đồng nhà thầu. | Tùy chỉnh Xboss |
| Giá trị khoản phạt | Penalty Amount | Giá trị khoản phạt. | Tùy chỉnh Xboss |
| Lý do phạt | Penalty Reason | Ghi lý do phạt. | Tùy chỉnh Xboss |
| Là IPC khách hàng / Chủ đầu tư | Is Customer Ipc | Xác định loại IPC khách hàng hoặc chủ đầu tư. | Tùy chỉnh Xboss |
| Số lượng hóa đơn khách hàng | Customer Invoice Count | Số lượng hóa đơn khách hàng đã phát hành. | Tùy chỉnh Xboss |
| Các khoản khấu trừ | Deductions | Chọn các khoản khấu trừ. | Tùy chỉnh Xboss |
| Điều khoản thu hồi tạm ứng | Advance Payment Deduction Terms | Chọn điều khoản thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Tỷ lệ thu hồi tạm ứng | Advance Payment deduction Percentage | - | Tùy chỉnh Xboss |
| Tỷ lệ tạm ứng | Advance Payment Percentage | Ghi tỷ lệ tạm ứng. | Tùy chỉnh Xboss |
| Đã hoàn tất thu hồi tạm ứng | Advance Recovery Completed | Đánh dấu việc hoàn tất thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Tổng giá trị hợp đồng | Total Contract Amount | Ghi tổng giá trị hợp đồng. | Tùy chỉnh Xboss |
| Giá trị đã xuất hóa đơn lũy kế | Invoice to Date Amount | Ghi giá trị đã xuất hóa đơn lũy kế. | Tùy chỉnh Xboss |
| Giá trị thanh toán theo tiến độ còn lại | Remaining Progress Billing | Ghi giá trị thanh toán theo tiến độ còn lại. | Tùy chỉnh Xboss |
| Giá trị đã xuất hóa đơn đến kỳ trước | Previously Invoiced Due | Ghi giá trị đã xuất hóa đơn đến kỳ trước. | Tùy chỉnh Xboss |
| Giá trị hóa đơn hiện tại | Current Invoice Amount | Ghi giá trị hóa đơn hiện tại. | Tùy chỉnh Xboss |
| Số tiền đã thanh toán | Less Paid Amount | Ghi tổng số tiền đã thanh toán. | Tùy chỉnh Xboss |
| Tổng giá trị đến hạn | Total Due Amount | Ghi tổng giá trị đến hạn. | Tùy chỉnh Xboss |
| Phân bổ phân tích | Analytic Distribution | Ghi phân bổ phân tích. | Tùy chỉnh Xboss |
| Loại thuế | Tax | Chọn loại thuế. | Tùy chỉnh Xboss |
| Is Approved | Is Approved | Đánh dấu trạng thái phê duyệt. | Tùy chỉnh Xboss |
| Is Paid | Is Paid | Đánh dấu trạng thái thanh toán. | Tùy chỉnh Xboss |
| Trạng thái hoá đơn | Invoice Status | Chọn trạng thái hóa đơn. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | Chọn sổ nhật ký. | Tùy chỉnh Xboss |
| Các khoản thu hồi | Recoveries | Chọn các khoản thu hồi. | Tùy chỉnh Xboss |
| Các khoản giữ lại | Retentions | Chọn các khoản giữ lại. | Tùy chỉnh Xboss |
| Tạo khoản giữ lại | Display Create Retention | Đánh dấu hiển thị tạo khoản giữ lại. | Tùy chỉnh Xboss |
| Is Created Entries | Is Created Entries | - | Tùy chỉnh Xboss |
| Mốc thanh toán | Payment Milestone | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ghi ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc đợt nghiệm thu | End Date | Ghi ngày kết thúc đợt nghiệm thu. | Tùy chỉnh Xboss |
| Số biên bản nghiệm thu | Acceptance Certificate Number | Ghi số biên bản nghiệm thu. | Tùy chỉnh Xboss |
| Giá trị điều chỉnh IPC | IPC Adjustment Amount | Ghi giá trị điều chỉnh IPC. | Tùy chỉnh Xboss |
| Giá trị IPC cuối cùng | Final IPC Amount | Ghi giá trị IPC cuối cùng. | Tùy chỉnh Xboss |
| Giá trị thu hồi | Recovery Amount | Ghi giá trị thu hồi. | Tùy chỉnh Xboss |
| Giá trị thu hồi luỹ kế đến hiện tại | Cumulative Recovery Amount | Ghi giá trị thu hồi lũy kế. | Tùy chỉnh Xboss |
| Giá trị khấu trừ | Deduction Amount | Ghi giá trị khấu trừ. | Tùy chỉnh Xboss |
| Tổng giá trị (Trước thuế) | Total Amount Untaxed | Ghi tổng giá trị trước thuế. | Tùy chỉnh Xboss |
| Tổng giá trị thuế | Total Amount Tax | Ghi tổng giá trị thuế. | Tùy chỉnh Xboss |
| Tổng giá trị thuế | Tax Totals | Ghi tổng giá trị thuế. | Tùy chỉnh Xboss |
| Summary Amount Table | Summary Amount Table | Ghi bảng tổng hợp số tiền. | Tùy chỉnh Xboss |
| Giá trị thanh toán kỳ trước | Previous Payment Amount | Ghi giá trị thanh toán kỳ trước. | Tùy chỉnh Xboss |
| Giá trị thanh toán đợt này | Current Payment Amount | Ghi giá trị thanh toán đợt này. | Tùy chỉnh Xboss |
| Giá trị thanh toán luỹ kế đến hiện tại | Cumulative Payment Amount | Lưu trữ giá trị thanh toán lũy kế đến hiện tại. | Tùy chỉnh Xboss |
| Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế) | Contract and Appendix Untaxed Amount | Lưu trữ giá trị hợp đồng và phụ lục chưa bao gồm thuế. | Tùy chỉnh Xboss |
| Giá trị Thuế Hợp đồng & Phụ lục hợp đồng | Contract and Appendix Tax Amount | Lưu trữ giá trị thuế của hợp đồng và phụ lục. | Tùy chỉnh Xboss |
| Tổng giá trị Hợp đồng & Phụ lục Hợp đồng | Contract and Appendix Total Amount | Lưu trữ tổng giá trị hợp đồng và phụ lục. | Tùy chỉnh Xboss |
| Bảng giá trị thanh toán | Payment Amount Table | Hiển thị bảng tổng hợp giá trị thanh toán. | Tùy chỉnh Xboss |
| Giá trị thực hiện (Trước VAT) | Executed Value (Before VAT) | Lưu trữ danh sách giá trị thực hiện trước thuế. | Tùy chỉnh Xboss |
| Giá trị thuế VAT | Executed Value (VAT) | Lưu trữ danh sách giá trị thuế. | Tùy chỉnh Xboss |
| Giá trị thực hiện (Sau VAT) | Executed Value (After VAT) | Lưu trữ danh sách giá trị thực hiện sau thuế. | Tùy chỉnh Xboss |
| Giá trị thực hiện (Trước VAT) | Executed Value (Before VAT) | Lưu trữ tổng giá trị thực hiện trước thuế. | Tùy chỉnh Xboss |
| Giá trị thuế VAT | Executed Value (VAT) | - | Tùy chỉnh Xboss |
| Giá trị thực hiện (Sau VAT) | Executed Value (After VAT) | Lưu trữ tổng giá trị thực hiện sau thuế. | Tùy chỉnh Xboss |
| Các bút toán | Journal Entries | Lưu trữ danh sách các bút toán liên quan. | Tùy chỉnh Xboss |
| Journal Entries Count | Journal Entries Count | Lưu trữ số lượng bút toán loại loại bút toán. | Tùy chỉnh Xboss |
| Số lượng hóa đơn điều chỉnh giảm | Vendor Credit Note Count | Lưu trữ số lượng hóa đơn điều chỉnh giảm cho nhà cung cấp. | Tùy chỉnh Xboss |
| Số lượng hóa đơn điều chỉnh giảm | Customer Credit Note Count | Lưu trữ số lượng hóa đơn điều chỉnh giảm cho khách hàng. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Lưu trữ loại thanh toán. | Tùy chỉnh Xboss |
| Đã bao gồm thanh toán tạm thời chưa? | Include Interim Payment? | Xác định xem đã bao gồm thanh toán tạm thời chưa. | Tùy chỉnh Xboss |
| Đã bao gồm khoản thanh toán phát sinh chưa? | Include Variation Payment? | - | Tùy chỉnh Xboss |
| Phần trăm tạm ứng | Advance Percentage | Lưu trữ phần trăm tạm ứng. | Tùy chỉnh Xboss |
| Phiếu giá IPC | Interim Payment IPC | Lưu trữ phiếu giá IPC cho thanh toán tạm thời. | Tùy chỉnh Xboss |
| Các phiếu giá IPC | Interim Payment IPCs | Lưu trữ danh sách các phiếu giá IPC cho thanh toán tạm thời. | Tùy chỉnh Xboss |
| Điều chỉnh IPC | Adjusted IPC | Lưu trữ phiếu giá IPC điều chỉnh. | Tùy chỉnh Xboss |
| Variation Payment IPCs | Variation Payment IPCs | Lưu trữ danh sách các phiếu giá IPC cho thanh toán phát sinh. | Tùy chỉnh Xboss |
| Các phiếu giá IPC thu hồi | Interim Payment Recovery IPCs | Lưu trữ danh sách các phiếu giá IPC thu hồi. | Tùy chỉnh Xboss |
| Variation Payment Ipc Count | Variation Payment Ipc Count | Lưu trữ số lượng phiếu giá IPC thanh toán phát sinh. | Tùy chỉnh Xboss |
| Interim Payment Ipc Count | Interim Payment Ipc Count | Lưu trữ số lượng phiếu giá IPC thanh toán tạm thời. | Tùy chỉnh Xboss |
| Interim Payment Recovery Ipc Count | Interim Payment Recovery Ipc Count | Lưu trữ số lượng phiếu giá IPC thu hồi. | Tùy chỉnh Xboss |
| Contract Ref No | Contract Ref No | Lưu trữ số tham chiếu hợp đồng. | Tùy chỉnh Xboss |
| Số tiền đã điều chỉnh | Adjustment Amount | Lưu trữ số tiền đã điều chỉnh. | Tùy chỉnh Xboss |
| Tổng tiền sau điều chỉnh | Total Adjustment Amount | Lưu trữ tổng tiền sau điều chỉnh. | Tùy chỉnh Xboss |
| Sections | Sections | Lưu trữ danh sách các phần của hạng mục BOQ. | Tùy chỉnh Xboss |
| Assigned Accountant | Assigned Accountant | Lưu trữ kế toán chịu trách nhiệm. | Tùy chỉnh Xboss |
| Contract Type | Contract Type | Lưu trữ loại hợp đồng. | Tùy chỉnh Xboss |
| Pickings | Pickings | Lưu trữ danh sách các phiếu kho. | Tùy chỉnh Xboss |
| Returned Pickings | Returned Pickings | Lưu trữ danh sách các phiếu kho trả lại. | Tùy chỉnh Xboss |
| Pickings Count | Pickings Count | Lưu trữ số lượng phiếu kho. | Tùy chỉnh Xboss |
| Vendor Price Approval F3 Data | Vendor Price Approval F3 Data | Lưu trữ dữ liệu phê duyệt giá nhà cung cấp F3. | Tùy chỉnh Xboss |
| Customer Price Approval F3 Data | Customer Price Approval F3 Data | Lưu trữ dữ liệu phê duyệt giá khách hàng F3. | Tùy chỉnh Xboss |
| Vendor Price Approval F4 Data | Vendor Price Approval F4 Data | Lưu trữ dữ liệu phê duyệt giá nhà cung cấp F4. | Tùy chỉnh Xboss |
| Customer Price Approval F4 Data | Customer Price Approval F4 Data | Lưu trữ dữ liệu phê duyệt giá khách hàng F4. | Tùy chỉnh Xboss |
| Vendor Price Approval F5 Data | Vendor Price Approval F5 Data | - | Tùy chỉnh Xboss |
| Customer Price Approval F5 Data | Customer Price Approval F5 Data | - | Tùy chỉnh Xboss |
| Gói thầu | Construction Package | Lưu tên gói thầu của khách hàng hoặc chủ đầu tư. | Tùy chỉnh Xboss |
| Giá trị hợp đồng | Contract Value | Lưu giá trị hợp đồng của khách hàng hoặc chủ đầu tư. | Tùy chỉnh Xboss |
| Phụ lục hợp đồng | Contract Appendix | Lưu thông tin phụ lục hợp đồng. | Tùy chỉnh Xboss |
| Foreign Trade | Foreign Trade | Xác định xem có giao dịch ngoại thương hay không. | Tùy chỉnh Xboss |
| Show Recognize Acceptance Value | Show Recognize Acceptance Value | - | Tùy chỉnh Xboss |
| CDI Invoices | CDI Invoices | - | Tùy chỉnh Xboss |
| CDI Invoices Count | CDI Invoices Count | - | Tùy chỉnh Xboss |
| Progress Report Approver | Progress Report Approver | - | Tùy chỉnh Xboss |
| Cho phép yêu cầu thanh toán | Allow Payment Request | Cho phép hoặc không cho phép yêu cầu thanh toán. | Tùy chỉnh Xboss |
| Request Count | Request Count | Lưu số lượng yêu cầu trong quy trình. | Tùy chỉnh Xboss |
| IPC Aggregated Tax Lines | IPC Aggregated Tax Lines | - | Tùy chỉnh Xboss |
| Tax calculation rounding method | Tax calculation rounding method | Chọn phương thức làm tròn khi tính thuế. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số lượng hóa đơn nhà cung cấp | Tự tính | mặc định 0; tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số đơn hàng | Tự tính | mặc định 0; tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số IPC | Người dùng nhập | mặc định New; gán thêm khi lưu mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Dự án | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Loại IPC | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư (có lưu) | - | Khóa khi Chỉ đọc là đúng |
| Nhà thầu | Người dùng nhập | - | Khi Là IPC khách hàng / Chủ đầu tư là sai | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Ngày nghiệm thu | Người dùng nhập | mặc định fields.Date.today | - | Khóa khi Chỉ đọc là đúng |
| Dòng BOQ | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Giá trị sau thuế | Tự tính | tự tính từ Dòng BOQ, Trạng thái, Giá trị điều chỉnh IPC (có lưu) | Khi theo điều kiện trên màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị giữ lại | Tự tính | tự tính từ Giá trị nghiệm thu lũy kế, Tỷ lệ giữ lại (%), Trạng thái, Các khoản giữ lại (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Giá trị phải thanh toán ròng | Tự tính | tự tính từ Giá trị nghiệm thu lũy kế, Giá trị giữ lại, Thu hồi tạm ứng, Trạng thái (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mô tả | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Tài khoản phân tích | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi Chỉ đọc là đúng |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Thu hồi tạm ứng | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Giá trị đã nghiệm thu trước đó | Tự tính | tự tính từ Dự án, Nhà thầu, Trạng thái, Dự án (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị nghiệm thu lũy kế | Tự tính | tự tính từ Giá trị đã nghiệm thu trước đó, Giá trị sau thuế, Trạng thái, Giá trị đã nghiệm thu trước đó (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Kỹ sư công trường | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Người phê duyệt | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Trạng thái | Người dùng nhập | mặc định _default_stage | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Chỉ đọc là đúng |
| Ghi chú nội bộ | Người dùng nhập | - | - | Luôn sửa được |
| Lựa chọn | Người dùng nhập | tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Chỉ đọc là đúng |
| Chỉ đọc | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Hiển thị đơn mua hàng/hóa đơn nhà cung cấp | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tiền tệ | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Khi theo điều kiện trên màn hình | Không sửa tay |
| Quản lý dự án | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi Chỉ đọc là đúng |
| Gói thầu | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Có thể hủy bỏ không | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Sản phẩm giữ lại | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Tỷ lệ giữ lại (%) | Người dùng nhập | điền khi đổi Dự án | - | Luôn sửa được |
| Sản phẩm thu hồi tạm ứng | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Tạm ứng của khách hàng | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tạm ứng nhà thầu | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Khách hàng | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Hợp đồng nhà đầu từ | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Hợp đồng nhà thầu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị khoản phạt | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Lý do phạt | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Là IPC khách hàng / Chủ đầu tư | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Số lượng hóa đơn khách hàng | Tự tính | mặc định 0; tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Các khoản khấu trừ | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Điều khoản thu hồi tạm ứng | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Tỷ lệ thu hồi tạm ứng | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Tỷ lệ tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Đã hoàn tất thu hồi tạm ứng | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Thu hồi tạm ứng, Tạm ứng của khách hàng, Tạm ứng nhà thầu (có lưu) | - | Luôn sửa được |
| Tổng giá trị hợp đồng | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị đã xuất hóa đơn lũy kế | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Giá trị thanh toán theo tiến độ còn lại | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Giá trị đã xuất hóa đơn đến kỳ trước | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Giá trị hóa đơn hiện tại | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Số tiền đã thanh toán | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Tổng giá trị đến hạn | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư, Thu hồi tạm ứng, Giá trị khoản phạt, Tạm ứng của khách hàng (có lưu) | - | Luôn sửa được |
| Phân bổ phân tích | Người dùng nhập | - | - | Khóa khi Chỉ đọc |
| Loại thuế | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc Có thể hủy bỏ không hoặc Is Approved hoặc Is Paid |
| Is Approved | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Is Paid | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Trạng thái hoá đơn | Tự tính | mặc định Không có hóa đơn; tự tính từ Phiếu giá IPC (có lưu) | - | Khóa khi Chỉ đọc |
| Sổ nhật ký | Tự tính | tự tính (có lưu) | Luôn bắt buộc trên màn hình | Không sửa tay (tự tính hoặc tự lấy) |
| Các khoản thu hồi | Người dùng nhập | - | - | Khóa khi Chỉ đọc |
| Các khoản giữ lại | Người dùng nhập | - | - | Khóa khi Chỉ đọc |
| Tạo khoản giữ lại | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Is Created Entries | Tự tính | tự tính | - | Luôn sửa được |
| Mốc thanh toán | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Ngày bắt đầu | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Ngày kết thúc đợt nghiệm thu | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Số biên bản nghiệm thu | Người dùng nhập | - | - | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Giá trị điều chỉnh IPC | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị IPC cuối cùng | Tự tính | tự tính từ Tổng giá trị (Trước thuế), Giá trị điều chỉnh IPC (có lưu) | - | Luôn sửa được |
| Giá trị thu hồi | Tự tính | tự tính từ Các khoản thu hồi (có lưu) | - | Luôn sửa được |
| Giá trị thu hồi luỹ kế đến hiện tại | Tự tính | tự tính từ Các khoản thu hồi | - | Luôn sửa được |
| Giá trị khấu trừ | Tự tính | tự tính từ Các khoản khấu trừ (có lưu) | - | Luôn sửa được |
| Tổng giá trị (Trước thuế) | Tự tính | tự tính từ Dòng BOQ, Trạng thái, Giá trị điều chỉnh IPC (có lưu) | - | Luôn sửa được |
| Tổng giá trị thuế | Tự tính | tự tính từ Dòng BOQ, Trạng thái, Giá trị điều chỉnh IPC (có lưu) | - | Luôn sửa được |
| Tổng giá trị thuế | Tự tính | tự tính từ Lang, Giá trị sau thuế, Tổng giá trị (Trước thuế), Tiền tệ | - | Luôn sửa được |
| Summary Amount Table | Tự tính | tự tính từ Tổng giá trị (Trước thuế), Tổng giá trị thuế, Giá trị sau thuế, Tạm ứng nhà thầu | - | Luôn sửa được |
| Giá trị thanh toán kỳ trước | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị thanh toán đợt này | Tự tính | tự tính từ Giá trị thực hiện (Sau VAT), Các khoản thu hồi, Các khoản khấu trừ, Các khoản giữ lại (có lưu) | - | Luôn sửa được |
| Giá trị thanh toán luỹ kế đến hiện tại | Tự tính | tự tính từ Giá trị thanh toán kỳ trước, Giá trị thanh toán đợt này | - | Luôn sửa được |
| Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế) | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị Thuế Hợp đồng & Phụ lục hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Tổng giá trị Hợp đồng & Phụ lục Hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Bảng giá trị thanh toán | Tự tính | tự tính từ Giá trị thanh toán kỳ trước, Giá trị thanh toán đợt này, Giá trị thanh toán luỹ kế đến hiện tại, Tạm ứng nhà thầu | - | Luôn sửa được |
| Giá trị thực hiện (Trước VAT) | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thuế VAT | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thực hiện (Sau VAT) | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thực hiện (Trước VAT) | Tự tính | tự tính từ Giá trị thực hiện (Trước VAT) | - | Luôn sửa được |
| Giá trị thuế VAT | Tự tính | tự tính từ Giá trị thuế VAT | - | Luôn sửa được |
| Giá trị thực hiện (Sau VAT) | Tự tính | tự tính từ Giá trị thực hiện (Sau VAT) | - | Luôn sửa được |
| Các bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Journal Entries Count | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng hóa đơn điều chỉnh giảm | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng hóa đơn điều chỉnh giảm | Tự tính | tự tính | - | Luôn sửa được |
| Loại thanh toán | Người dùng nhập | mặc định Tiến độ thanh toán | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đã bao gồm thanh toán tạm thời chưa? | Người dùng nhập | mặc định False | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đã bao gồm khoản thanh toán phát sinh chưa? | Người dùng nhập | mặc định False | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phần trăm tạm ứng | Người dùng nhập | mặc định 0.0 | - | Khóa khi Chỉ đọc |
| Phiếu giá IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Các phiếu giá IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Điều chỉnh IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Variation Payment IPCs | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Các phiếu giá IPC thu hồi | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Variation Payment Ipc Count | Tự tính | tự tính từ Variation Payment IPCs, Các phiếu giá IPC, Các phiếu giá IPC thu hồi | - | Luôn sửa được |
| Interim Payment Ipc Count | Tự tính | tự tính từ Variation Payment IPCs, Các phiếu giá IPC, Các phiếu giá IPC thu hồi | - | Luôn sửa được |
| Interim Payment Recovery Ipc Count | Tự tính | tự tính từ Variation Payment IPCs, Các phiếu giá IPC, Các phiếu giá IPC thu hồi | - | Luôn sửa được |
| Contract Ref No | Tự lấy | lấy từ Hợp đồng nhà thầu | - | Luôn sửa được |
| Số tiền đã điều chỉnh | Tự tính | tự tính từ Dòng BOQ, Trạng thái, Giá trị điều chỉnh IPC (có lưu) | - | Luôn sửa được |
| Tổng tiền sau điều chỉnh | Tự tính | tự tính từ Dòng BOQ, Trạng thái, Giá trị điều chỉnh IPC (có lưu) | - | Luôn sửa được |
| Sections | Tự tính | tự tính từ Dòng BOQ | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Assigned Accountant | Người dùng nhập | - | - | Khóa khi Chỉ đọc là đúng |
| Contract Type | Tự lấy | lấy từ Hợp đồng nhà thầu | - | Luôn sửa được |
| Pickings | Người dùng nhập | - | - | Luôn sửa được |
| Returned Pickings | Người dùng nhập | - | - | Luôn sửa được |
| Pickings Count | Tự tính | tự tính từ Pickings | - | Luôn sửa được |
| Vendor Price Approval F3 Data | Tự tính | tự tính | - | Luôn sửa được |
| Customer Price Approval F3 Data | Tự tính | tự tính | - | Luôn sửa được |
| Vendor Price Approval F4 Data | Tự tính | tự tính | - | Luôn sửa được |
| Customer Price Approval F4 Data | Tự tính | tự tính | - | Luôn sửa được |
| Vendor Price Approval F5 Data | Tự tính | tự tính | - | Luôn sửa được |
| Customer Price Approval F5 Data | Tự tính | tự tính | - | Luôn sửa được |
| Gói thầu | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư | - | Luôn sửa được |
| Giá trị hợp đồng | Tự tính | tự tính từ Là IPC khách hàng / Chủ đầu tư | - | Luôn sửa được |
| Phụ lục hợp đồng | Tự lấy | lấy từ Hợp đồng nhà thầu | - | Luôn sửa được |
| Foreign Trade | Người dùng nhập | mặc định False | - | Khóa khi luôn khóa trên một số màn hình |
| Show Recognize Acceptance Value | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| CDI Invoices | Người dùng nhập | - | - | Luôn sửa được |
| CDI Invoices Count | Tự tính | tự tính từ CDI Invoices | - | Luôn sửa được |
| Progress Report Approver | Tự lấy | lấy từ Hợp đồng nhà thầu | - | Luôn sửa được |
| Cho phép yêu cầu thanh toán | Tự lấy | lấy từ Trạng thái | - | Luôn sửa được |
| Request Count | Tự tính | tự tính | - | Luôn sửa được |
| IPC Aggregated Tax Lines | Tự tính | tự tính từ Dòng BOQ, Tiền tệ (có lưu) | - | Luôn sửa được |
| Tax calculation rounding method | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Lựa chọn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tạo Hóa đơn NCC | Tạo hóa đơn nhà cung cấp từ dữ liệu đơn mua hàng |
| Tạo Đơn mua hàng | Tạo đơn mua hàng từ dữ liệu hóa đơn nhà cung cấp |
| Hóa đơn khách hàng | Tạo hóa đơn khách hàng từ dữ liệu đơn hàng |

Giá trị của Điều khoản thu hồi tạm ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khấu trừ khoản thanh toán đầu tiên | - |
| Khấu trừ theo % cho mỗi khoản thanh toán | - |
| Khấu trừ khoản thanh toán cuối cùng | - |
| Khấu trừ cho bất kỳ khoản thanh toán | - |

Giá trị của Trạng thái hoá đơn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có hóa đơn | - |
| To Invoice | - |
| Đã đầy đủ hóa đơn | - |

Giá trị của Loại thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khoản thanh toán tạm thời | - |
| Thu hồi phiếu giá IPC | - |
| Thanh toán biến đổi khối lượng | - |
| Tiến độ thanh toán | - |
| Điều chỉnh giá trị tiến độ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số lượng hóa đơn nhà cung cấp: mặc định 0; tự tính
- Số đơn hàng: mặc định 0; tự tính
- Số IPC: mặc định New; gán thêm khi lưu mới
- Ngày nghiệm thu: mặc định fields.Date.today
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định _default_stage
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Đang hoạt động: mặc định True
- Tiền tệ: mặc định tính lúc tạo mới [Code]
- Số lượng hóa đơn khách hàng: mặc định 0; tự tính
- Trạng thái hoá đơn: mặc định Không có hóa đơn; tự tính từ Phiếu giá IPC (có lưu)
- Loại thanh toán: mặc định Tiến độ thanh toán
- Đã bao gồm thanh toán tạm thời chưa?: mặc định False
- Đã bao gồm khoản thanh toán phát sinh chưa?: mặc định False
- Phần trăm tạm ứng: mặc định 0.0
- Foreign Trade: mặc định False
- Lựa chọn: tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ
- Là IPC khách hàng / Chủ đầu tư: mặc định theo màn hình hoặc nút mở chứng từ
- Đã hoàn tất thu hồi tạm ứng: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Thu hồi tạm ứng, Tạm ứng của khách hàng, Tạm ứng nhà thầu (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Dự án: hệ thống điền Tài khoản phân tích, Quản lý dự án, Tỷ lệ giữ lại (%)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Số IPC (gán thêm khi lưu mới), Trạng thái hoá đơn, Đã hoàn tất thu hồi tạm ứng, Loại IPC, Giá trị sau thuế, Giá trị giữ lại, Giá trị phải thanh toán ròng, Giá trị đã nghiệm thu trước đó, Giá trị nghiệm thu lũy kế, Tạm ứng của khách hàng, Tạm ứng nhà thầu, Tổng giá trị hợp đồng, Giá trị đã xuất hóa đơn lũy kế, Giá trị thanh toán theo tiến độ còn lại, Giá trị đã xuất hóa đơn đến kỳ trước, Giá trị hóa đơn hiện tại, Số tiền đã thanh toán, Tổng giá trị đến hạn, Sổ nhật ký, Giá trị IPC cuối cùng, Giá trị thu hồi, Giá trị khấu trừ, Tổng giá trị (Trước thuế), Tổng giá trị thuế, Giá trị thanh toán đợt này, Số tiền đã điều chỉnh, Tổng tiền sau điều chỉnh, IPC Aggregated Tax Lines

Khi bấm nút:
- Compute: ghi Tổng giá trị Hợp đồng & Phụ lục Hợp đồng, Giá trị Thuế Hợp đồng & Phụ lục hợp đồng, Giá trị Hợp đồng & Phụ lục Hợp đồng (Chưa bao gồm thuế)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Purchase Order | ẩn khi không Hiển thị đơn mua hàng/hóa đơn nhà cung cấp hoặc Lựa chọn là Tạo Hóa đơn NCC hoặc Số đơn hàng > 0 | - | Tùy chỉnh Xboss | có |
| Create Vendor Bill | ẩn khi không Hiển thị đơn mua hàng/hóa đơn nhà cung cấp hoặc Lựa chọn là Tạo Đơn mua hàng hoặc Số lượng hóa đơn nhà cung cấp > 0 | - | Tùy chỉnh Xboss | có |
| Send by Email | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| show_purchase_order_ipc_construction | ẩn khi Số đơn hàng là 0 hoặc Lựa chọn là Tạo Hóa đơn NCC | - | Tùy chỉnh Xboss | chưa lập |
| show_vendor_bill_ipc_construction | ẩn khi Số lượng hóa đơn nhà cung cấp là 0 hoặc Lựa chọn là Tạo Đơn mua hàng | - | Tùy chỉnh Xboss | có |
| Create Customer Invoice | ẩn khi Lựa chọn khác Hóa đơn khách hàng | - | - | có |
| show_customer_invoice_ipc_construction | ẩn khi Số lượng hóa đơn khách hàng là 0 hoặc Lựa chọn khác Hóa đơn khách hàng | - | Tùy chỉnh Xboss | có |
| Create Vendor Bill | ẩn khi Lựa chọn khác Tạo Hóa đơn NCC | - | - | có |
| View | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Vendor Bill | ẩn khi Lựa chọn khác Tạo Hóa đơn NCC | - | Tùy chỉnh Xboss | chưa lập |
| Select Existed Vendor Bill | ẩn khi Lựa chọn khác Tạo Hóa đơn NCC | - | Tùy chỉnh Xboss | chưa lập |
| show_vendor_credit_note_ipc_construction | ẩn khi Số lượng hóa đơn điều chỉnh giảm là 0 | - | Tùy chỉnh Xboss | có |
| action_view_journal_entry | ẩn khi Journal Entries Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| update_analytic_distribution | ẩn khi Chỉ đọc hoặc Có thể hủy bỏ không hoặc Is Approved hoặc Is Paid | analytic accounting | Tùy chỉnh Xboss | chưa lập |
| update_tax | ẩn khi Chỉ đọc hoặc Có thể hủy bỏ không hoặc Is Approved hoặc Is Paid | - | Tùy chỉnh Xboss | chưa lập |
| Compute | ẩn khi Is Approved hoặc Chỉ đọc hoặc Có thể hủy bỏ không | - | Tùy chỉnh Xboss | chưa lập |
| Create Manual Entries | ẩn khi không Tạo khoản giữ lại hoặc Is Created Entries | - | Tùy chỉnh Xboss | chưa lập |
| Update Prices | ẩn khi Chỉ đọc | - | Tùy chỉnh Xboss | có |
| Select Existed Customer Invoice | ẩn khi Lựa chọn khác Hóa đơn khách hàng | - | Tùy chỉnh Xboss | chưa lập |
| show_customer_credit_note_ipc_construction | ẩn khi Số lượng hóa đơn điều chỉnh giảm là 0 | - | Tùy chỉnh Xboss | có |
| action_view_picking | ẩn khi Pickings Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_variation_payment_ipcs | ẩn khi Variation Payment Ipc Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_interim_payment_ipcs | ẩn khi Interim Payment Ipc Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_interim_payment_recovery_ipcs | ẩn khi Interim Payment Recovery Ipc Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_cdi_invoices | ẩn khi không Foreign Trade hoặc CDI Invoices Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Recognize Acceptance Value | ẩn khi không Foreign Trade hoặc không Show Recognize Acceptance Value | - | Tùy chỉnh Xboss | chưa lập |
| Request Payment | ẩn khi không Foreign Trade hoặc Journal Entries Count < 1 | - | Tùy chỉnh Xboss | chưa lập |
| Payment Request | ẩn khi không Cho phép yêu cầu thanh toán | - | Tùy chỉnh Xboss | có |
| action_view_workflow_request | ẩn khi Request Count là 0 | - | Tùy chỉnh Xboss | chưa lập |

- Kích hoạt: nút Hiển thị hóa đơn điều chỉnh giảm trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng hóa đơn điều chỉnh giảm là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các bút toán có ID liên kết với Phiếu giá IPC hiện tại, loại bút toán là Hoàn tiền và không phải là Tạm ứng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị hóa đơn nhà cung cấp trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng hóa đơn nhà cung cấp là 0 hoặc Lựa chọn là Tạo Đơn mua hàng
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động để hiển thị các bút toán liên quan đến Phiếu giá IPC này.
  2. Hệ thống lọc danh sách bút toán theo điều kiện: ID của Phiếu giá IPC, loại bút toán là hóa đơn đầu vào và không phải là khoản tạm ứng.
  3. Hệ thống thiết lập ngữ cảnh mặc định cho loại bút toán là hóa đơn đầu vào và hiển thị tài khoản tin cậy.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Hệ thống hiển thị danh sách hóa đơn nhà cung cấp liên quan đến Phiếu giá IPC
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị hóa đơn khách hàng trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng hóa đơn khách hàng là 0 hoặc Lựa chọn khác Hóa đơn khách hàng
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động để hiển thị danh sách hóa đơn
  2. Hệ thống lọc danh sách hóa đơn theo điều kiện: ID của Phiếu giá IPC hiện tại, loại chứng từ là hóa đơn xuất, và không phải là khoản tạm ứng
  3. Hệ thống thiết lập giá trị mặc định cho loại chứng từ là hóa đơn xuất
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Hệ thống hiển thị danh sách hóa đơn phù hợp với điều kiện lọc
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị hóa đơn điều chỉnh giảm cho xây dựng trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng hóa đơn điều chỉnh giảm là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các chứng từ loại hoàn tiền (out_refund) không phải là khoản tạm ứng, có liên kết với Phiếu giá IPC hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Vendor Bill
- Kích hoạt: nút Create Vendor Bill trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Phải chọn Sản phẩm giữ lại và Sản phẩm thu hồi trước. Thiếu thì hệ thống báo "Please select a Retention product before proceeding." và "Please select a Advance Recovery Product before proceeding."
- Các bước xử lý:
  1. Hệ thống lấy thông tin từ Sản phẩm thu hồi, Sản phẩm giữ lại và các dòng trong báo giá để chuẩn bị dữ liệu hóa đơn.
  2. Hệ thống tạo hóa đơn nhà cung cấp với thông tin:
     - Đối tác: lấy từ Nhà thầu
     - Loại chứng từ: Hóa đơn mua vào
     - Ngày hóa đơn: lấy từ Ngày
     - Số tham chiếu: lấy từ Tên
     - ID Phiếu giá IPC: lấy từ ID của Phiếu giá IPC hiện tại
  3. Hệ thống tạo các dòng hóa đơn cho từng dòng trong báo giá (loại trừ các dòng ghi chú hoặc phân đoạn).
  4. Nếu Sản phẩm giữ lại có Số tiền giữ lại lớn hơn 0, hệ thống tạo thêm dòng cho Sản phẩm giữ lại.
  5. Nếu Sản phẩm thu hồi có Số tiền thu hồi trước lớn hơn 0, hệ thống tạo thêm dòng cho Sản phẩm thu hồi trước.
  6. Hệ thống mở giao diện hóa đơn vừa tạo.
- Dữ liệu tự lấy:
  - Đối tác lấy từ Nhà thầu
  - Ngày hóa đơn lấy từ Ngày
  - Số tham chiếu lấy từ Tên
  - Sản phẩm lấy từ Sản phẩm
  - Số lượng lấy từ Số lượng
  - Đơn vị tính lấy từ Đơn vị tính
  - Mô tả lấy từ Mô tả
  - Đơn giá lấy từ Đơn giá
- Kết quả: sinh hóa đơn nhà cung cấp ở trạng thái nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Purchase Order
- Kích hoạt: nút Create Purchase Order trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Sản phẩm giữ lại và Sản phẩm thu hồi trước phải được chọn. Thiếu thì hệ thống báo "Please select a Retention product before proceeding." và "Please select a Advance Recovery Product before proceeding."
- Các bước xử lý:
  1. Hệ thống kiểm tra Sản phẩm giữ lại và Sản phẩm thu hồi trước.
  2. Hệ thống chuẩn bị dữ liệu đơn mua hàng với thông tin nhà thầu, ngày đặt hàng, nguồn gốc và liên kết với Phiếu giá IPC.
  3. Hệ thống tạo đơn mua hàng mới.
  4. Hệ thống duyệt qua các dòng trong báo giá:
     - Nếu là dòng hiển thị hoặc ghi chú, hệ thống tạo dòng đơn mua hàng với số lượng và đơn giá bằng 0.
     - Nếu là dòng sản phẩm, hệ thống tạo dòng đơn mua hàng với thông tin sản phẩm, số lượng, đơn vị tính, mô tả và đơn giá.
  5. Nếu có Sản phẩm giữ lại và Số tiền giữ lại lớn hơn 0, hệ thống tạo dòng sản phẩm giữ lại với đơn giá là giá trị âm của Số tiền giữ lại.
  6. Nếu có Sản phẩm thu hồi trước và Số tiền thu hồi trước lớn hơn 0, hệ thống tạo dòng sản phẩm thu hồi trước với đơn giá là giá trị âm của Số tiền thu hồi trước.
  7. Hệ thống mở giao diện đơn mua hàng mới với bộ lọc hiển thị đơn hàng vừa tạo.
- Dữ liệu tự lấy: Ngày đặt hàng lấy từ ngày hiện tại; Nguồn lấy từ tên Phiếu giá IPC; Nhà thầu lấy từ Nhà thầu trên Phiếu giá IPC
- Kết quả: sinh đơn mua hàng ở trạng thái chuẩn; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

####  Update Prices
- Kích hoạt: nút Update Prices trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Loại thanh toán phải là thanh toán tạm tính. Thiếu thì hệ thống báo "This IPC is not an interim payment."
- Các bước xử lý:
  1. Hệ thống xác định trường nguồn dựa trên loại phiếu: nếu là Phiếu giá IPC cho khách hàng thì lấy từ trường đơn hàng bán, nếu là Phiếu giá IPC cho nhà cung cấp thì lấy từ trường đơn hàng mua.
  2. Hệ thống duyệt qua các dòng trong danh mục khối lượng (BOQ).
  3. Hệ thống bỏ qua các dòng thuộc loại phần hoặc ghi chú.
  4. Hệ thống tính toán và cập nhật Giá đơn vị bằng cách lấy Giá đơn vị của trường nguồn nhân với Tỷ lệ phần trăm thanh toán chia cho 100.
- Dữ liệu tự lấy: Giá đơn vị lấy từ trường nguồn xác định tại bước 1
- Kết quả: Giá đơn vị của các dòng trong danh mục khối lượng được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Payment Request
- Kích hoạt: nút Payment Request trên Phiếu giá IPC
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: hệ thống tìm kiếm hóa đơn đầu vào dựa trên các điều kiện: ID phiếu giá IPC, nhà thầu, loại chứng từ là hóa đơn đầu vào, trạng thái không phải hủy, loại tiền và công ty. Nếu không tìm thấy hóa đơn, hệ thống báo "No vendor bills found for %(ipc_name)s."
- Các bước xử lý:
  1. Hệ thống tìm kiếm hóa đơn đầu vào phù hợp với dữ liệu trên Phiếu giá IPC.
  2. Hệ thống lấy hành động tạo yêu cầu thanh toán từ hóa đơn tìm được.
  3. Hệ thống thiết lập giá trị mặc định cho trường Số tiền thanh toán hiện tại lấy từ trường Số tiền thanh toán hiện tại của Phiếu giá IPC.
  4. Hệ thống thực thi hành động tạo yêu cầu thanh toán.
- Dữ liệu tự lấy: Số tiền thanh toán hiện tại lấy từ Phiếu giá IPC
- Kết quả: sinh chứng từ Payment Request; trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Compute, Create Manual Entries, Create Vendor Bill, Recognize Acceptance Value, Request Payment, Select Existed Customer Invoice, Select Existed Vendor Bill, Send by Email, View, action_view_cdi_invoices, action_view_interim_payment_ipcs, action_view_interim_payment_recovery_ipcs, action_view_journal_entry, action_view_picking, action_view_variation_payment_ipcs, action_view_workflow_request, show_purchase_order_ipc_construction, update_analytic_distribution, update_tax.

## Công thức tính

Số tiền đã điều chỉnh
Công thức: Tổng (Giá trị điều chỉnh chưa thuế của từng dòng BOQ)
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ:
- Dòng BOQ 1: Giá trị chưa thuế là 100, Giá trị điều chỉnh chưa thuế là 10
- Dòng BOQ 2: Giá trị chưa thuế là 200, Giá trị điều chỉnh chưa thuế là 20
- Số tiền đã điều chỉnh = 10 + 20 = 30 (số liệu minh họa)

Đã hoàn tất thu hồi tạm ứng
Công thức: (Tạm ứng của khách hàng hoặc Tạm ứng nhà thầu) và (Số tiền thu hồi tạm ứng >= Tạm ứng của khách hàng hoặc Tạm ứng nhà thầu)
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Nếu là IPC khách hàng, hệ thống lấy Tạm ứng của khách hàng. Nếu là IPC nhà thầu, hệ thống lấy Tạm ứng nhà thầu.
Ví dụ:
- Tạm ứng của khách hàng: 100
- Số tiền thu hồi tạm ứng: 100
- Đã hoàn tất thu hồi tạm ứng: Đúng (số liệu minh họa)

Sections
Công thức: Không có
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ: Không có

CDI Invoices Count
Công thức: Số lượng bản ghi trong CDI Invoices
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ: Không có

Giá trị hợp đồng
Công thức: Tổng tiền của đơn hàng liên kết
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Nếu là IPC khách hàng, lấy từ đơn bán hàng. Nếu là IPC nhà thầu, lấy từ đơn mua hàng.
Ví dụ:
- Tổng tiền đơn hàng: 1000
- Giá trị hợp đồng: 1000 (số liệu minh họa)

Gói thầu
Công thức: Không có
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ: Không có

Giá trị nghiệm thu lũy kế
Công thức: Giá trị đã nghiệm thu trước đó + Giá trị IPC cuối cùng
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ:
- Giá trị đã nghiệm thu trước đó: 500
- Giá trị IPC cuối cùng: 200
- Giá trị nghiệm thu lũy kế: 700 (số liệu minh họa)

Giá trị thanh toán luỹ kế đến hiện tại
Công thức: Giá trị thanh toán kỳ trước + Giá trị thanh toán đợt này
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ:
- Giá trị thanh toán kỳ trước: 300
- Giá trị thanh toán đợt này: 100
- Giá trị thanh toán luỹ kế đến hiện tại: 400 (số liệu minh họa)

Giá trị thu hồi luỹ kế đến hiện tại
Công thức: Tổng (Giá trị thu hồi lũy kế của các khoản thu hồi)
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ: Không có

Giá trị hóa đơn hiện tại
Công thức: Không có
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ: Không có

Giá trị thanh toán đợt này
Công thức: Giá trị thực hiện (Sau VAT) - Tổng (Số tiền thu hồi + Số tiền khấu trừ + Số tiền giữ lại)
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Không có
Ví dụ:
- Giá trị thực hiện (Sau VAT): 1000
- Số tiền thu hồi: 100
- Số tiền khấu trừ: 50
- Số tiền giữ lại: 50
- Giá trị thanh toán đợt này: 1000 - (100 + 50 + 50) = 800 (số liệu minh họa)

Tạm ứng của khách hàng
Công thức: Số tiền tạm ứng trên đơn bán hàng
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Nếu không có đơn bán hàng, giá trị bằng 0.
Ví dụ:
- Số tiền tạm ứng trên đơn bán hàng: 500
- Tạm ứng của khách hàng: 500 (số liệu minh họa)

Tổng tiền (Total Amount)
Công thức: Tổng giá trị điều chỉnh + Tổng thuế + Số tiền điều chỉnh IPC
Làm tròn: Không có
Ngày: Không có
Tỷ giá: Không có
Trường hợp biên: Nếu phương thức tính thuế là 'round_globally', hệ thống tính toán dựa trên các dòng cơ sở và kết quả thuế từ hệ thống thuế. Nếu không, hệ thống tính tổng thuế từ các dòng BOQ.
Ví dụ:
- Tổng giá trị điều chỉnh: 100
- Tổng thuế: 10
- Số tiền điều chỉnh IPC: 50
- Tổng tiền: 100 + 10 + 50 = 160 (số liệu minh họa)

## Wizard

Trình soạn thảo email được mở từ nút Send by Email.

Người dùng cần chọn bản ghi Phiếu giá IPC trước khi mở trình soạn thảo.

Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
- Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Thông báo chính: Giá trị mặc định chưa xác định [?].
- Sử dụng mẫu: Giá trị mặc định theo màn hình hoặc nút mở chứng từ.
- Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Bố cục email thông báo: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
- Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lữu).
- Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
- Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
- Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
- Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
- ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Miền hiệu lực: Giá trị mặc định chưa xác định [?].
- Người phụ trách: Giá trị mặc định chưa xác định [?].
- Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lưu).
- Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu).
- Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
- Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu).

Kết quả:
- Nút Save cập nhật trường Tệp đính kèm.
- Nút Cancel cập nhật trường Tiêu đề.
- Nút Save Template cập nhật trường Tiêu đề.
- Nút Send hiển thị khi trường Là một nhật ký được chọn.
- Nút Log hiển thị khi trường Là một nhật ký không được chọn.

Người dùng có thể hủy thao tác bằng nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Loại thanh toán, Phần trăm tạm ứng | "Advance percentage is required." | [?] |
| Lưu thay đổi Loại thanh toán, Phần trăm tạm ứng | "The advance percentage must be between 0 and 100." | [?] |
| Bấm nút Create Purchase Order | "Please select a Retention product before proceeding." | [?] |
| Bấm nút Create Purchase Order | "Please select a Advance Recovery Product before proceeding." | [?] |
| Bấm nút Create Vendor Bill | "Please select a Retention product before proceeding." | [?] |
| Bấm nút Create Vendor Bill | "Please select a Advance Recovery Product before proceeding." | [?] |
| Bấm nút  Update Prices | "This IPC is not an interim payment." | [?] |
| Bấm nút Payment Request | "No vendor bills found for %(ipc_name)s." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Số lượng hóa đơn nhà cung cấp | Không sửa tay (tự tính hoặc tự lấy) |
| Số đơn hàng | Không sửa tay (tự tính hoặc tự lấy) |
| Số IPC | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Dự án | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Loại IPC | Khóa khi Chỉ đọc là đúng |
| Nhà thầu | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Ngày nghiệm thu | Khóa khi Chỉ đọc là đúng |
| Dòng BOQ | Khóa khi Chỉ đọc là đúng |
| Giá trị sau thuế | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị giữ lại | Khóa khi luôn khóa trên một số màn hình |
| Giá trị phải thanh toán ròng | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mô tả | Khóa khi Chỉ đọc là đúng |
| Tài khoản phân tích | Khóa khi Chỉ đọc là đúng |
| Công ty | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Thu hồi tạm ứng | Khóa khi Chỉ đọc là đúng |
| Giá trị đã nghiệm thu trước đó | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị nghiệm thu lũy kế | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Kỹ sư công trường | Khóa khi Chỉ đọc là đúng |
| Người phê duyệt | Khóa khi Chỉ đọc là đúng |
| Thẻ | Khóa khi Chỉ đọc là đúng |
| Người phụ trách | Khóa khi Chỉ đọc là đúng |
| Lựa chọn | Khóa khi Chỉ đọc là đúng |
| Tiền tệ | Không sửa tay |
| Quản lý dự án | Khóa khi Chỉ đọc là đúng |
| Gói thầu | Khóa khi Chỉ đọc là đúng |
| Sản phẩm giữ lại | Khóa khi Chỉ đọc là đúng |
| Sản phẩm thu hồi tạm ứng | Khóa khi Chỉ đọc là đúng |
| Tạm ứng của khách hàng | Khóa khi luôn khóa trên một số màn hình |
| Tạm ứng nhà thầu | Khóa khi luôn khóa trên một số màn hình |
| Khách hàng | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Hợp đồng nhà đầu từ | Khóa khi Chỉ đọc là đúng hoặc luôn khóa trên một số màn hình |
| Hợp đồng nhà thầu | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị khoản phạt | Khóa khi Chỉ đọc là đúng |
| Lý do phạt | Khóa khi Chỉ đọc là đúng |
| Số lượng hóa đơn khách hàng | Không sửa tay (tự tính hoặc tự lấy) |
| Các khoản khấu trừ | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Điều khoản thu hồi tạm ứng | Khóa khi Chỉ đọc là đúng |
| Tỷ lệ thu hồi tạm ứng | Khóa khi Chỉ đọc là đúng |
| Tổng giá trị hợp đồng | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phân bổ phân tích | Khóa khi Chỉ đọc |
| Loại thuế | Khóa khi Chỉ đọc hoặc Có thể hủy bỏ không hoặc Is Approved hoặc Is Paid |
| Trạng thái hoá đơn | Khóa khi Chỉ đọc |
| Sổ nhật ký | Không sửa tay (tự tính hoặc tự lấy) |
| Các khoản thu hồi | Khóa khi Chỉ đọc |
| Các khoản giữ lại | Khóa khi Chỉ đọc |
| Mốc thanh toán | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Ngày bắt đầu | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Ngày kết thúc đợt nghiệm thu | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Số biên bản nghiệm thu | Khóa khi Chỉ đọc hoặc luôn khóa trên một số màn hình |
| Giá trị thực hiện (Trước VAT) | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thuế VAT | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thực hiện (Sau VAT) | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Loại thanh toán | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đã bao gồm thanh toán tạm thời chưa? | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đã bao gồm khoản thanh toán phát sinh chưa? | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phần trăm tạm ứng | Khóa khi Chỉ đọc |
| Phiếu giá IPC | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Các phiếu giá IPC | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Điều chỉnh IPC | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Variation Payment IPCs | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |

Thêm mới hoặc sửa đổi dữ liệu chỉ được thực hiện khi trạng thái của chứng từ cho phép.

Xóa chứng từ chỉ được thực hiện khi chứng từ không ở trạng thái hoạt động. Nếu chứng từ đang hoạt động, hệ thống sẽ ngăn chặn hành động xóa và yêu cầu thực hiện lưu trữ thay thế.

> **Lưu ý:** Hệ thống yêu cầu trường Phần trăm tạm ứng phải có giá trị và nằm trong khoảng từ 0 đến 100.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Lập lịch tự động
Không có.

Hành động tự động
Hệ thống thực hiện hành động tự động thông qua hành động máy chủ khi có sự kiện tác động.
- Điều kiện kích hoạt: Khi người dùng thực hiện hành động trên cổng thông tin.
- Bản ghi bị tác động: Phiếu giá IPC.
- Hành động: Hệ thống tìm kiếm giai đoạn có tên chứa từ "submit" hoặc "Chờ xác nhận". Nếu tìm thấy, hệ thống cập nhật trường Trạng thái tùy chỉnh của bản ghi tương ứng với ID của giai đoạn đó.
- Người nhận: Không có.

Thông báo qua Email
Hệ thống gửi thông báo qua Email cho các trường hợp sau:

Gửi IPC qua Email
- Tiêu đề: Interim Payment Certificate IPC ({{ object.name }})
- Người nhận: Email của nhà thầu trên bản ghi.

Thông báo trả Hồ sơ thanh toán (IPC) về Nháp
- Tiêu đề: [HỒ SƠ THANH TOÁN IPC] Hồ sơ "{{ object.name }}" bị trả về kiểm tra lại.
- Người nhận: Email định dạng của người tạo bản ghi.

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
- Trạng thái
- Thẻ

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Phiếu giá IPC, hệ thống tự động tạo các chứng từ liên quan đến đơn mua và hóa đơn nhà cung cấp.

#### Tạo đơn mua hàng
Hệ thống tạo Đơn mua và các Dòng đơn mua hàng khi thỏa mãn các điều kiện sau:
*   Đã chọn Sản phẩm giữ lại.
*   Đã chọn Sản phẩm thu hồi trước.

Hệ thống tạo các dòng đơn mua hàng dựa trên danh sách dòng báo giá. Đối với các dòng có loại hiển thị là phần hoặc ghi chú, hệ thống tạo dòng với số lượng và đơn giá bằng 0. Các dòng khác được tạo với thông tin sản phẩm, số lượng, đơn vị tính, mô tả và đơn giá.

Nếu Sản phẩm giữ lại được chọn và Số tiền giữ lại lớn hơn 0, hệ thống tạo thêm dòng giữ lại.
Nếu Sản phẩm thu hồi trước được chọn và Số tiền thu hồi trước lớn hơn 0, hệ thống tạo thêm dòng thu hồi trước.

#### Tạo hóa đơn nhà cung cấp
Hệ thống tạo Bút toán hoặc hóa đơn và các Dòng bút toán khi thỏa mãn các điều kiện sau:
*   Đã chọn Sản phẩm giữ lại.
*   Đã chọn Sản phẩm thu hồi trước.

Hệ thống tạo các dòng bút toán dựa trên danh sách dòng báo giá. Đối với các dòng có loại hiển thị là phần hoặc ghi chú, hệ thống tạo dòng bút toán với tên và loại hiển thị tương ứng. Các dòng khác được tạo với thông tin sản phẩm, số lượng, đơn vị tính, mô tả và đơn giá.

Nếu Sản phẩm giữ lại được chọn và Số tiền giữ lại lớn hơn 0, hệ thống tạo thêm dòng giữ lại.
Nếu Sản phẩm thu hồi trước được chọn và Số tiền thu hồi trước lớn hơn 0, hệ thống tạo thêm dòng thu hồi trước.

#### Các hành động khác
*   Hệ thống thực hiện hành động tạo Phiếu giá IPC khi thực hiện hành động tạo thu hồi thanh toán tạm tính.
*   Hệ thống thực hiện hành động tạo Phiếu giá IPC khi thực hiện hành động điều chỉnh giá trị.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### IPC Report
*   Nơi mở: Nút in trong chứng từ Phiếu giá IPC.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Phiếu giá IPC.
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   Gộp bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Construction Value Sheet
*   Nơi mở: Nút in trong chứng từ Phiếu giá IPC.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Phiếu giá IPC.
*   Định dạng: Controller.
*   Khổ giấy: Chưa xác định [?].
*   Gộp bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Construction Value Sheet PDF
*   Nơi mở: Nút in trong chứng từ Phiếu giá IPC.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Phiếu giá IPC.
*   Định dạng: Controller.
*   Khổ giấy: Chưa xác định [?].
*   Gộp bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Payment Summary
*   Nơi mở: Nút in trong chứng từ Phiếu giá IPC.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Phiếu giá IPC.
*   Định dạng: Controller.
*   Khổ giấy: Chưa xác định [?].
*   Gộp bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Payment Summary PDF
*   Nơi mở: Nút in trong chứng từ Phiếu giá IPC.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ chứng từ Phiếu giá IPC.
*   Định dạng: Controller.
*   Khổ giấy: Chưa xác định [?].
*   Gộp bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing | có | có | có | có |
| User | có | có | có | có |
| Portal | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm kế toán và nhóm dự án có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm cổng thông tin chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo dữ liệu đa công ty. Bản ghi có trường công ty và quy tắc lọc cho phép người dùng thấy dữ liệu của công ty đang chọn hoặc các bản ghi không định nghĩa công ty. Riêng người dùng cổng thông tin chỉ thấy bản ghi thuộc quyền quản lý của họ.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết.

Vai trò của người dùng thuộc nhóm kế toán và nhóm dự án chưa xác định [?].
Vai trò của người dùng thuộc nhóm cổng thông tin chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng BOQ | Danh sách dòng con của chứng từ | Chi tiết hạng mục BOQ |
| Các khoản khấu trừ | Danh sách dòng con của chứng từ | Các khoản khấu trừ IPC |
| Các khoản thu hồi | Danh sách dòng con của chứng từ | Khoản thu hồi trên IPC |
| Các khoản giữ lại | Danh sách dòng con của chứng từ | Khoản giữ lại trên IPC |
| Giá trị thực hiện (Trước VAT) | Danh sách dòng con của chứng từ | Giá trị thực hiện (Trước VAT) |
| Giá trị thuế VAT | Danh sách dòng con của chứng từ | Giá trị thuế VAT |
| Giá trị thực hiện (Sau VAT) | Danh sách dòng con của chứng từ | Giá trị thực hiện (Sau VAT) |
| Các bút toán | Danh sách dòng con của chứng từ | Bút toán |
| Sections | Danh sách dòng con của chứng từ | Chi tiết hạng mục BOQ |
| Pickings | Danh sách dòng con của chứng từ | phiếu kho |
| Returned Pickings | Danh sách dòng con của chứng từ | phiếu kho |
| IPC Aggregated Tax Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/construction_ipc.md](../../_tech/du_an_thi_cong/construction_ipc.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
