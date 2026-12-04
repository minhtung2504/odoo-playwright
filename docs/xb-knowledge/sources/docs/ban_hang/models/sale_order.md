---
title: Đơn mua hàng
linh_vuc: Dự án & Thi công
loai: chung_tu
model: sale.order
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Đơn mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đơn mua hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem trước và kiểm tra, Cập nhật thông tin, Xử lý đơn hàng, Phê duyệt và gửi, Xử lý thanh toán và giao hàng, Quản trị và khóa
- [Trường và công thức chính](#công-thức-tính): Số tiền trước thuế là tổng giá trị các dòng sản phẩm, Thuế là tổng tiền thuế các dòng sản phẩm, Tổng là Số tiền trước thuế cộng Thuế
- [Nút chính](#nút-bấm-và-chức-năng): Preview, Confirm, Cancel, Set to Quotation, Update Prices, Update Taxes, Lock, Unlock, Renew, Upsell, Close, Create Amendment, Advance Payment, Register Payment, Create Customer IPC, Task Deliverable, Create Invoice, Create Invoices, Create Invoices from Deliveries, Create Invoice from Deliveries, Create Project, Create Job Cost Sheet, Import Sale Order Line, Capture Transaction, Void Transaction, Send by Email, Send PRO-FORMA Invoice, Manager Approval, action_view_purchase_orders, action_view_delivery, action_view_project_ids, action_view_milestone, action_view_task, action_view_timesheet, action_view_appendices, action_view_job_cost_sheet, action_view_job_cost_sheet_purchase_order, action_view_amendments, action_view_joint_venture_advance_payments, action_view_customer_ipc, action_view_invoice, button_add_to_order, Order Line, Discount, Catalog, update_analytic_distribution, action_open_subscription_history, action_open_subscription_logs, Hành động chi phí, Cancel
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Sales

## Hỏi đáp nhanh

#### Đơn mua hàng: Làm thế nào để hủy đơn hàng?
Cách hỏi khác: Cách hủy đơn hàng?; Làm sao để hủy đơn hàng?
Nhấn Cancel theo điều kiện trên màn hình. Đơn hàng bị hủy.
Xem mục Hủy.

#### Đơn mua hàng: Làm thế nào để cập nhật đơn giá sản phẩm?
Cách hỏi khác: Cập nhật giá sản phẩm như thế nào?; Cách cập nhật đơn giá?
Nhấn Update Prices khi Bảng giá đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật đơn giá của tất cả sản phẩm dựa trên danh mục giá mới. Đơn giá sản phẩm được cập nhật.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Làm thế nào để cập nhật thuế?
Cách hỏi khác: Cập nhật thuế như thế nào?; Cách cập nhật thuế?
Nhấn Update Taxes khi Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật tất cả các loại thuế dựa trên vị trí tài chính đang chọn. Thuế được cập nhật.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Làm thế nào để khóa hoặc mở khóa đơn hàng?
Cách hỏi khác: Cách khóa đơn hàng?; Làm sao để mở khóa đơn hàng?
Nhấn Lock khi đơn hàng ở trạng thái Đã khoá hoặc Trạng thái khác sale để khóa đơn hàng. Nhấn Unlock khi đơn hàng không ở trạng thái Đã khoá để mở khóa đơn hàng.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Làm thế nào để thực hiện thanh toán trước?
Cách hỏi khác: Cách thanh toán trước?; Làm sao để thanh toán trước?
Nhấn Advance Payment khi không phải Là hợp đồng liên danh ?, Trạng thái khác sale hoặc Trạng thái hóa đơn là invoiced. Đơn hàng thực hiện thanh toán trước.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Tại sao không thể thực hiện một số hành động?
Cách hỏi khác: Tại sao không làm được?; Điều kiện để thực hiện hành động là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Đơn mua hàng: Cách tính thuế?
Cách hỏi khác: Thuế được tính như thế nào?; Công thức tính thuế?
Hệ thống tính toán dựa trên cấu hình phương thức tính thuế của công ty. Nếu chọn "Tính tròn toàn cầu", hệ thống tính toán dựa trên kết quả từ bảng thuế. Nếu không, hệ thống lấy tổng giá trị thuế của các dòng sản phẩm.
Ví dụ: Nếu đơn hàng có tổng thuế là 10, hệ thống sẽ lấy giá trị 10 nếu không chọn "Tính tròn toàn cầu".
Xem mục Công thức tính.

#### Đơn mua hàng: Cách tính tổng tiền?
Cách hỏi khác: Tổng tiền tính thế nào?; Công thức tính tổng?
Số tiền trước thuế + Thuế.
Ví dụ: Nếu số tiền trước thuế là 100 và Thuế là 10, tổng tiền sẽ là 110.
Xem mục Công thức tính.

#### Đơn mua hàng: Ai có quyền khóa đơn hàng?
Cách hỏi khác: Ai được quyền khóa đơn hàng?; Quyền khóa đơn hàng?
Người dùng có quyền Administrator.
Xem mục Bảng chuyển trạng thái.

#### Đơn mua hàng: Ai có quyền xem đơn hàng?
Cách hỏi khác: Ai được xem đơn hàng?; Quyền xem đơn hàng?
Người dùng có quyền purchase user.
Xem mục Bảng chuyển trạng thái.

#### Đơn mua hàng: Làm thế nào để cập nhật đơn giá?
Cách hỏi khác: Cách cập nhật đơn giá?; Cập nhật đơn giá như thế nào?
Nhấn Update Prices khi Bảng giá đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật đơn giá của tất cả sản phẩm dựa trên danh mục giá mới.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Làm thế nào để cập nhật thuế?
Cách hỏi khác: Cách cập nhật thuế?; Cập nhật thuế như thế nào?
Nhấn Update Taxes khi Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật tất cả các loại thuế dựa trên vị trí tài chính đang chọn.
Xem mục Đảo hoặc điều chỉnh.

#### Đơn mua hàng: Làm thế nào để hủy đơn hàng?
Cách hỏi khác: Cách hủy đơn hàng?; Hủy đơn hàng như thế nào?
Nhấn Cancel theo điều kiện trên màn hình.
Xem mục Hủy.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: Sales → Orders → Quotations.

Danh mục cần khai báo trước:
- Công ty
- Khách hàng
- Sổ nhật ký hoá đơn
- Địa chỉ lập hoá đơn
- Địa chỉ giao hàng
- Vị trí tài chính
- Điều khoản thanh toán
- Bảng giá
- Tiền tệ
- Nhân viên kinh doanh
- Đội ngũ kinh doanh
- Chiến dịch
- Phương tiện
- Nguồn
- Tài khoản phân tích
- Quốc gia tính thuế
- Task
- Advance Payment Link
- Dự án
- Mẫu báo giá
- Incoterm
- Kho hàng
- Origin blanket order
- Đơn mua liên công ty
- Thuê bao gốc

Tham số cần bật: không có.

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy tắc tùy chỉnh. Số chứng từ có tiền tố là SUB/CONTRACT/ và độ dài cố định là 5 ký tự.

## Quy trình

Chứng từ không có trường trạng thái, các bước chính của chức năng bao gồm:

Các bước chính của chức năng:
1. Xem trước và kiểm tra: Sử dụng nút Xem trước để kiểm tra nội dung đơn mua hàng trước khi thực hiện các bước tiếp theo.
2. Cập nhật thông tin: Sử dụng nút Cập nhật Giá để cập nhật đơn giá sản phẩm dựa trên Bảng giá mới hoặc nút Cập nhật Thuế để cập nhật dựa trên Vị trí tài chính hiện tại.
3. Xử lý đơn hàng: Thực hiện các thao tác như Giảm giá, Đặt hàng, hoặc Nhập dòng đơn hàng từ tệp tin.
4. Phê duyệt và gửi: Thực hiện Phê duyệt của Quản lý và gửi đơn hàng qua Email hoặc tạo Hóa đơn dự thảo.
5. Xử lý thanh toán và giao hàng: Thực hiện Đăng ký thanh toán, tạo Lệnh giao hàng hoặc tạo Hóa đơn từ các Lệnh giao hàng.
6. Quản trị và khóa: Sử dụng các nút Khóa, Mở khóa hoặc Hủy để quản lý trạng thái hoạt động của đơn hàng.

Bảng chuyển trạng thái:

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Create Invoices | - | luôn |
| - | - | Capture Transaction | - | không Giao dịch được ủy quyền |
| - | - | Void Transaction | - | không Giao dịch được ủy quyền |
| - | - | Create Invoice | - | Trạng thái hóa đơn khác to invoice |
| - | - | Send by Email | - | Trạng thái khác draft |
| - | - | Send PRO-FORMA Invoice | proforma sales | Trạng thái khác draft hoặc Số lượng hoá đơn ≥ 1 |
| - | - | Confirm | - | Trạng thái khác sent |
| - | - | Unlock | Administrator | không Đã khoá |
| - | - | Preview | - | luôn |
| - | - | Cancel | - | theo điều kiện trên màn hình |
| - | - | Set to Quotation | - | Trạng thái khác cancel |
| - | - | Lock | Administrator | Đã khoá hoặc Trạng thái khác sale |
| - | - | Xem hóa đơn | - | Số lượng đơn mua hàng đã được tạo là 0 |
| - | - | Update Prices | - | không Bảng giá đã thay đổi hoặc Trạng thái thuộc [sale, cancel] |
| - | - | Catalog | - | luôn |
| - | - | Discount | discount per so line | luôn |
| - | - | Update Taxes | - | không Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [sale, cancel] |
| - | - | Order Line | - | luôn |
| - | - | Manager Approval | - | Trạng thái thuộc [sent, sale, cancel] |
| - | - | Create Customer IPC | - | Is Customer Contract khác đúng |
| - | - | Xem Customer IPC | - | Is Customer Contract khác đúng |
| - | - | Thêm vào đơn hàng | - | theo điều kiện trên màn hình |
| - | - | Xem đơn mua hàng | purchase user | Số lượng đơn mua hàng đã được tạo là 0 |
| - | - | Xem lệnh giao hàng | User | Lệnh giao hàng là 0 |
| - | - | Cập nhật phân bổ phân tích | analytic accounting | Trạng thái khác draft |
| - | - | Nhập dòng đơn hàng | security sale order | Trạng thái khác draft |
| - | - | Hành động chi phí từ đơn hàng | - | # chi phí là 0 |
| - | - | Register Payment | advance payment sale | Trạng thái thuộc [done, cancel] hoặc Trạng thái hóa đơn là invoiced |
| - | - | Renew | - | không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale |
| - | - | Upsell | - | không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale |
| - | - | Close | - | không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale |
| - | - | Xem lịch sử thuê bao | - | không Là đơn thuê bao ? và không Là đơn gia tăng hoặc Đếm lịch sử thuê bao ≤ 1 |
| - | - | Xem nhật ký thuê bao | - | không Là đơn thuê bao ? |
| - | - | Create Invoice from Deliveries | - | Trạng thái khác sale |
| - | - | Create Invoices from Deliveries | - | luôn |
| - | - | Create Project | Administrator | không Hiển thị nút Tạo dự án |
| - | - | Xem ID dự án | project user | không Hiển thị nút Dự án |
| - | - | Xem mốc thời gian | project milestone | không Là mốc thời gian của sản phẩm hoặc không Dự án hoặc Trạng thái là draft |
| - | - | Xem nhiệm vụ | project user | không Hiển thị nút Nhiệm vụ |
| - | - | Xem số giờ đã ghi nhận | hr timesheet user | không Hiển thị nút Số giờ đã ghi nhận |
| - | - | Xem phụ lục | - | không Is Customer Contract |
| - | - | Create Job Cost Sheet | job costing user, Administrator | Job Costing Count > 0 |
| - | - | Xem bảng chi phí công việc | job costing user, Administrator | luôn |
| - | - | Xem đơn mua hàng trong bảng chi phí công việc | job costing user, Administrator | luôn |
| - | - | Create Customer IPC | - | Is Customer Contract khác đúng |
| - | - | Task Deliverable | - | Is Customer Contract khác đúng |
| - | - | Task Deliverable | - | Is Customer Contract khác đúng |
| - | - | Xem sửa đổi | - | Amendment Count là 0 |
| - | - | Create Amendment | - | Trạng thái không thuộc (sale, done) |
| - | - | Xem thanh toán tạm ứng liên doanh | - | Trạng thái khác sale hoặc không Là hợp đồng liên danh ? hoặc SL phiếu tạm ứng HĐ Liên Danh là 0 |
| - | - | Advance Payment | - | không Là hợp đồng liên danh ? hoặc Trạng thái khác sale hoặc Trạng thái hóa đơn là invoiced |

## Hướng dẫn thao tác

1. Chọn Mã đơn hàng, Công ty, Khách hàng, Ngày đặt hàng, Địa chỉ lập hoá đơn, Địa chỉ giao hàng, Chính sách vận chuyển và Kho hàng.
2. Nhấn Preview để xem trước nội dung.
3. Nhấn Confirm để xác nhận đơn hàng.
Kết quả: Đơn hàng được chuyển sang trạng thái xác nhận.

### Xác nhận
1. Nhấn Confirm khi đơn hàng ở trạng thái khác sent.
Kết quả: Đơn hàng được xác nhận.

### Hủy
1. Nhấn Cancel theo điều kiện trên màn hình.
Kết quả: Đơn hàng bị hủy.

### Đảo hoặc điều chỉnh
1. Nhấn Set to Quotation khi đơn hàng ở trạng thái khác cancel.
Kết quả: Đơn hàng được chuyển về trạng thái báo giá.
2. Nhấn Update Prices khi Bảng giá đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật đơn giá của tất cả sản phẩm dựa trên danh mục giá mới.
Kết quả: Cập nhật đơn giá sản phẩm.
3. Nhấn Update Taxes khi Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [sale, cancel]. Hệ thống sẽ yêu cầu xác nhận việc cập nhật tất cả các loại thuế dựa trên vị trí tài chính đang chọn.
Kết quả: Cập nhật thuế.
4. Nhấn Lock khi đơn hàng ở trạng thái Đã khoá hoặc Trạng thái khác sale.
Kết quả: Đơn hàng bị khóa.
5. Nhấn Unlock khi đơn hàng không ở trạng thái Đã khoá.
Kết quả: Đơn hàng được mở khóa.
6. Nhấn Renew khi không phải Là đơn thuê bao ?, không phải Là đơn gia tăng và Trạng thái khác sale.
Kết quả: Đơn hàng được gia hạn.
7. Nhấn Upsell khi không phải Là đơn thuê bao ?, không phải Là đơn gia tăng và Trạng thái khác sale.
Kết quả: Đơn hàng được bán thêm.
8. Nhấn Close khi không phải Là đơn thuê bao ?, không phải Là đơn gia tăng và Trạng thái khác sale.
Kết quả: Đơn hàng được đóng.
9. Nhấn Create Amendment khi Trạng thái không thuộc (sale, done).
Kết quả: Tạo bản sửa đổi cho đơn hàng.
10. Nhấn Advance Payment khi không phải Là hợp đồng liên danh ?, Trạng thái khác sale hoặc Trạng thái hóa đơn là invoiced.
Kết quả: Thực hiện thanh toán trước.
11. Nhấn Register Payment khi Trạng thái thuộc [done, cancel] hoặc Trạng thái hóa đơn là invoiced.
Kết quả: Đăng ký thanh toán.
12. Nhấn Create Customer IPC khi Is Customer Contract khác đúng.
Kết quả: Tạo IPC cho khách hàng.
13. Nhấn Task Deliverable khi Is Customer Contract khác đúng.
Kết quả: Gán sản phẩm bàn giao cho nhiệm vụ.
14. Nhấn Create Invoice khi Trạng thái hóa đơn khác to invoice.
Kết quả: Tạo hóa đơn.
15. Nhấn Create Invoices luôn.
Kết quả: Tạo hóa đơn.
16. Nhấn Create Invoices from Deliveries khi Trạng thái khác sale.
Kết quả: Tạo hóa đơn từ lệnh giao hàng.
17. Nhấn Create Invoice from Deliveries luôn.
Kết quả: Tạo hóa đơn từ lệnh giao hàng.
18. Nhấn Create Project khi không Hiển thị nút Tạo dự án.
Kết quả: Tạo dự án mới.
19. Nhấn Create Job Cost Sheet khi Job Costing Count > 0.
Kết quả: Tạo bảng tính chi phí công việc.
20. Nhấn Import Sale Order Line khi Trạng thái khác draft.
Kết quả: Nhập dòng đơn hàng bán.
21. Nhấn Capture Transaction khi không Giao dịch được ủy quyền.
Kết quả: Ghi nhận giao dịch.
22. Nhấn Void Transaction khi không Giao dịch được ủy quyền. Hệ thống yêu cầu xác nhận việc hủy giao dịch vì hành động này không thể hoàn tác.
Kết quả: Hủy giao dịch.
23. Nhấn Send by Email khi Trạng thái khác draft.
Kết quả: Gửi đơn hàng qua email.
24. Nhấn Send PRO-FORMA Invoice khi Trạng thái khác draft hoặc Số lượng hoá đơn ≥ 1.
Kết quả: Gửi hóa đơn tạm tính.
25. Nhấn Manager Approval khi Trạng thái thuộc [sent, sale, cancel].
Kết quả: Duyệt bởi quản lý.
26. Nhấn action_view_purchase_orders khi Số lượng đơn mua hàng đã được tạo là 0.
Kết quả: Xem đơn mua hàng.
27. Nhấn action_view_delivery khi Lệnh giao hàng là 0.
Kết quả: Xem lệnh giao hàng.
28. Nhấn action_view_project_ids khi không Hiển thị nút Dự án.
Kết quả: Xem danh sách dự án.
29. Nhấn action_view_milestone khi không Là mốc thời gian của sản phẩm hoặc không Dự án hoặc Trạng thái là draft.
Kết quả: Xem mốc thời gian.
30. Nhấn action_view_task khi không Hiển thị nút Nhiệm vụ.
Kết quả: Xem nhiệm vụ.
31. Nhấn action_view_timesheet khi không Hiển thị nút Số giờ đã ghi nhận.
Kết quả: Xem bảng chấm công.
32. Nhấn action_view_appendices khi không Is Customer Contract.
Kết quả: Xem phụ lục.
33. Nhấn action_view_job_cost_sheet luôn.
Kết quả: Xem bảng tính chi phí công việc.
34. Nhấn action_view_job_cost_sheet_purchase_order luôn.
Kết quả: Xem bảng tính chi phí công việc của đơn mua hàng.
35. Nhấn action_view_amendments khi Amendment Count là 0.
Kết quả: Xem các bản sửa đổi.
36. Nhấn action_view_joint_venture_advance_payments khi Trạng thái khác sale hoặc không Là hợp đồng liên danh ? hoặc SL phiếu tạm ứng HĐ Liên Danh là 0.
Kết quả: Xem các khoản thanh toán trước của hợp đồng liên danh.
37. Nhấn action_view_customer_ipc khi Is Customer Contract khác đúng.
Kết quả: Xem IPC khách hàng.
38. Nhấn action_view_invoice khi Số lượng hoá đơn là 0.
Kết quả: Xem hóa đơn.
39. Nhấn button_add_to_order theo điều kiện trên màn hình.
Kết quả: Thêm vào đơn hàng.
40. Nhấn Order Line luôn.
Kết quả: Xem dòng đơn hàng.
41. Nhấn Discount luôn.
Kết quả: Áp dụng chiết khấu.
42. Nhấn Catalog luôn.
Kết quả: Xem danh mục.
43. Nhấn update_analytic_distribution khi Trạng thái khác draft.
Kết quả: Cập nhật Phân bổ theo chiều phân tích.
44. Nhấn action_open_subscription_history khi không Là đơn thuê bao ? và không Là đơn gia tăng hoặc Đếm lịch sử thuê bao ≤ 1.
Kết quả: Mở lịch sử thuê bao.
45. Nhấn action_open_subscription_logs khi không Là đơn thuê bao ?.
Kết quả: Mở nhật ký thuê bao.
46. Nhấn Hành động chi phí khi # chi phí là 0.
Kết quả: Chưa xác định [?].
47. Nhấn Cancel theo điều kiện trên màn hình.
Kết quả: Hủy đơn hàng.

## Kịch bản minh họa

Kịch bản này mô tả quy trình xử lý một đơn hàng đơn giản gồm một sản phẩm dịch vụ.

1. Khởi tạo đơn hàng: Người dùng tạo đơn hàng với 1 sản phẩm dịch vụ, số lượng là 2 và đơn giá là 100.
2. Hệ thống tự động tính toán:
   - Số tiền trước thuế: 200 (Số liệu minh họa).
   - Tổng: 200 (Số liệu minh họa).
   - Số tiền hóa đơn đã thanh toán: 0.
   - Số tiền còn lại: 200.
3. Xác nhận đơn hàng: Người dùng nhấn nút Confirm.
   - Hệ thống kiểm tra và xác thực các dòng đơn hàng trong gói đăng ký.
   - Hệ thống kiểm tra các dòng đơn hàng có tham chiếu đến đơn hàng khung.
   - Hệ thống cập nhật trạng thái đơn hàng sang Bán hàng.
   - Hệ thống cập nhật Ngày đơn hàng là thời điểm hiện tại.
   - Hệ thống thực hiện xác thực thuế trên đơn bán hàng.
   - Hệ thống tạo đơn mua hàng liên công ty nếu cấu hình cho phép.
   - Hệ thống gửi email xác nhận và thông báo đơn hàng (nếu có cấu hình).
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
4. Kết quả: Trạng thái đơn hàng chuyển sang Bán hàng. Hệ thống gửi email xác nhận và thông báo đơn hàng.

### Đơn hàng thép và Bảng tính chi phí công việc

Kịch bản này mô tả quy trình xử lý đơn hàng thép và tạo Bảng tính chi phí công việc.

1. Khởi tạo đơn hàng: Người dùng tạo đơn hàng có 2 sản phẩm, mỗi sản phẩm có giá 100.000. Tổng tiền trước giảm giá là 200.000 (Số liệu minh họa).
2. Kiểm tra điều kiện: Người dùng nhấn nút Create Job Cost Sheet.
   - Hệ thống kiểm tra các dòng sản phẩm thuộc loại đơn hàng thép.
   - Nếu là đơn hàng thép, hệ thống yêu cầu phải có đầy đủ thông tin Barem và Nhà sản xuất trên mỗi dòng đơn hàng.
   - Hệ thống kiểm tra xem đơn hàng đã có Bảng tính chi phí công việc chưa.
3. Xử lý tạo Bảng tính chi phí công việc:
   - Hệ thống chuẩn bị dữ liệu bao gồm: Tên, Số thứ tự, Đối tác, Đơn mua hàng, Dự án, Loại hình kinh doanh.
   - Hệ thống xác định mẫu báo cáo:
     - Nếu không phải là hợp đồng khách hàng và loại đơn hàng là đơn hàng thép, mẫu báo cáo là mẫu vật liệu thép.
     - Nếu không phải là hợp đồng khách hàng và loại đơn hàng là đơn hàng khác, mẫu báo cáo là mẫu vật liệu khác.
   - Hệ thống tạo mới Bảng tính chi phí công việc.
   - Hệ thống lấy dữ liệu từ các dòng sản phẩm (loại trừ các dòng ghi chú và dòng phân đoạn) để tạo các dòng chi phí công việc tương ứng.
   - Hệ thống cập nhật các dòng chi phí công việc vào Bảng tính chi phí công việc vừa tạo.
4. Kết quả: Sinh Bảng tính chi phí công việc ở trạng thái chưa xác định [?]. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (158 trường); 11 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Hạng mục | Category Note | Ghi chú cho các hạng mục đơn hàng. | Tùy chỉnh Xboss |
| Mã đơn hàng | Order Reference | Mã đơn hàng dùng để định danh đơn hàng. | Chuẩn Odoo |
| Công ty | Company Id | Chọn công ty quản lý đơn hàng. | Chuẩn Odoo |
| Khách hàng | Customer | Chọn khách hàng cho đơn hàng. | Chuẩn bị ghi đè |
| Trạng thái | Status | Theo dõi trạng thái hiện tại của đơn hàng. | Chuẩn Odoo |
| Đã khoá | Locked | Đánh dấu đơn hàng đã bị khóa. | Chuẩn Odoo |
| Mã tham chiếu khách hàng | Customer Reference | Ghi lại mã tham chiếu từ phía khách hàng. | Chuẩn Odoo |
| Ngày giao hàng | Delivery Date | Ngày cam kết giao hàng cho khách hàng. | Chuẩn Odoo |
| Ngày đặt hàng | Order Date | Ghi lại ngày đặt hàng hoặc ngày xác nhận. | Chuẩn Odoo |
| Chứng từ gốc | Source Document | Liên kết với chứng từ gốc tạo ra đơn hàng. | Chuẩn Odoo |
| Mã thanh toán | Payment Ref. | Mã thanh toán của đơn hàng này. | Chuẩn Odoo |
| Chữ ký online | Online signature | Yêu cầu khách hàng ký tên trực tuyến. | Chuẩn Odoo |
| Thanh toán online | Online payment | Yêu cầu khách hàng thanh toán trực tuyến. | Chuẩn Odoo |
| Tỷ lệ thanh toán trước | Prepayment percentage | Tỷ lệ phần trăm cần thanh toán trước. | Chuẩn Odoo |
| Chữ ký | Signature | Lưu trữ chữ ký của khách hàng. | Chuẩn Odoo |
| Ký bởi | Signed By | Ghi lại người thực hiện ký. | Chuẩn Odoo |
| Đã ký vào | Signed On | Ghi lại thời điểm thực hiện ký. | Chuẩn Odoo |
| Ngày hết hạn | Expiration | Ngày hết hạn của đơn hàng. | Chuẩn Odoo |
| Sổ nhật ký hoá đơn | Invoicing Journal | Chọn sổ nhật ký để xuất hóa đơn. | Chuẩn Odoo |
| Điều khoản và điều kiện | Terms and conditions | Ghi chú các điều khoản và điều kiện. | Chuẩn Odoo |
| Địa chỉ lập hoá đơn | Invoice Address | Địa chỉ nhận hóa đơn của khách hàng. | Chuẩn Odoo |
| Địa chỉ giao hàng | Delivery Address | Địa chỉ giao hàng cho khách hàng. | Chuẩn Odoo |
| Vị trí tài chính | Fiscal Position | Xác định vị trí tài chính cho đơn hàng. | Chuẩn Odoo |
| Điều khoản thanh toán | Payment Terms | Chọn điều khoản thanh toán cho đơn hàng. | Chuẩn Odoo |
| Bảng giá | Pricelist | Chọn bảng giá áp dụng cho đơn hàng. | Chuẩn Odoo |
| Tiền tệ | Currency Id | Chọn loại tiền tệ cho đơn hàng. | Chuẩn Odoo |
| Nhân viên kinh doanh | Salesperson | Ghi nhận nhân viên kinh doanh phụ trách. | Chuẩn Odoo |
| Đội ngũ kinh doanh | Sales Team | Ghi nhận đội ngũ kinh doanh phụ trách. | Chuẩn Odoo |
| Chi tiết đơn hàng | Order Lines | Danh sách các sản phẩm trong đơn hàng. | Chuẩn Odoo |
| Số tiền trước thuế | Untaxed Amount | Số tiền trước thuế của đơn hàng. | Chuẩn Odoo |
| Thuế | Taxes | Số tiền thuế của đơn hàng. | Chuẩn Odoo |
| Tổng | Total | Tổng số tiền của đơn hàng. | Chuẩn Odoo |
| Số tiền cần xuất hóa đơn | Amount to invoice | Số tiền cần xuất hóa đơn. | Chuẩn Odoo |
| Số lượng hoá đơn | Invoice Count | Số lượng hóa đơn đã xuất. | Chuẩn Odoo |
| Trạng thái hóa đơn | Invoice Status | Trạng thái của các hóa đơn. | Chuẩn Odoo |
| Giao dịch được ủy quyền | Authorized Transactions | - | Chuẩn Odoo |
| Số tiền đã trả | Amount Paid | Số tiền khách hàng đã thanh toán. | Chuẩn Odoo |
| Chiến dịch | Campaign Id | Liên kết với chiến dịch bán hàng. | Chuẩn Odoo |
| Phương tiện | Medium Id | Ghi nhận phương tiện tiếp cận khách hàng. | Chuẩn Odoo |
| Nguồn | Source Id | Ghi nhận nguồn gốc của đơn hàng. | Chuẩn Odoo |
| Tài khoản phân tích | Analytic Account | Gán tài khoản phân tích cho dữ liệu. | Chuẩn Odoo |
| Thẻ | Tags | Gắn thẻ để phân loại dữ liệu. | Chuẩn Odoo |
| Số tiền trước chiết khấu | Amount Before Discount | Số tiền trước khi áp dụng chiết khấu. | Chuẩn Odoo |
| Mã quốc gia | Country code | Mã quốc gia của đơn hàng. | Chuẩn Odoo |
| Ngày dự kiến | Expected Date | Ngày dự kiến giao hàng cho khách hàng. | Chuẩn Odoo |
| Cảnh báo hạn mức tín dụng cho đối tác | Partner Credit Warning | Cảnh báo về hạn mức tín dụng của đối tác. | Chuẩn Odoo |
| Phương pháp làm tròn thuế | Tax Calculation Rounding Method | Chọn phương pháp làm tròn thuế. | Chuẩn Odoo |
| Quốc gia tính thuế | Tax Country Id | Quốc gia áp dụng tính thuế. | Chuẩn Odoo |
| Tổng thuế | Tax Totals | Hiển thị tổng số tiền thuế. | Chuẩn bị ghi đè |
| Vị trí tài chính đã thay đổi | Has Fiscal Position Changed | Đánh dấu vị trí tài chính đã thay đổi. | Chuẩn Odoo |
| Có bảng giá đang hoạt động | Has Active Pricelist | Kiểm tra sự hiện diện của bảng giá hoạt động. | Chuẩn Odoo |
| Bảng giá đã thay đổi | Has Pricelist Changed | Đánh dấu bảng giá đã thay đổi. | Chuẩn Odoo |
| Task | Task | Liên kết với công việc cụ thể. | Tùy chỉnh Xboss |
| Project Description | Project Description | Mô tả chi tiết nội dung dự án. | Tùy chỉnh Xboss |
| Start Date | Start Date | Ngày bắt đầu thực hiện hợp đồng. | Tùy chỉnh Xboss |
| End Date | End Date | Ngày kết thúc thực hiện hợp đồng. | Tùy chỉnh Xboss |
| Số hợp đồng | Contract Reference Number | Số tham chiếu của hợp đồng. | Tùy chỉnh Xboss |
| Is Customer Contract | Is Customer Contract | Xác định loại hợp đồng khách hàng. | Tùy chỉnh Xboss |
| Advance Payment Amount | Advance Payment Amount | Số tiền đặt cọc trước. | Tùy chỉnh Xboss |
| Advance Payment Percentage | Advance Payment Percentage | Tỷ lệ phần trăm đặt cọc. | Tùy chỉnh Xboss |
| Advance Payment Link | Advance Payment Link | Liên kết với giao dịch thanh toán. | Tùy chỉnh Xboss |
| Advance Payment Deduction Terms | Advance Payment Deduction Terms | Chọn điều khoản khấu trừ đặt cọc. | Tùy chỉnh Xboss |
| Penalty Amount | Penalty Amount | Số tiền phạt vi phạm hợp đồng. | Tùy chỉnh Xboss |
| Dự án | Customer Contract Project | Liên kết với dự án thực hiện. | Tùy chỉnh Xboss |
| Custom Product Type Check | Custom Product Type Check | Kiểm tra loại sản phẩm tùy chỉnh. | Tùy chỉnh Xboss |
| Warning Message | Warning Message | Hiển thị thông báo cảnh báo. | Tùy chỉnh Xboss |
| Advance Payment deduction Percentage | Advance Payment deduction Percentage | Tỷ lệ phần trăm khấu trừ đặt cọc. | Tùy chỉnh Xboss |
| Mẫu báo giá | Quotation Template | Chọn mẫu báo giá chuẩn. | Chuẩn Odoo |
| Chi tiết sản phẩm tuỳ chọn | Optional Products Lines | Danh sách các sản phẩm tùy chọn. | Chuẩn Odoo |
| Số lượng đơn mua hàng đã được tạo | Number of Purchase Order Generated | Số lượng đơn mua hàng đã tạo. | Chuẩn Odoo |
| Incoterm | Incoterm | Chọn điều khoản thương mại quốc tế. | Chuẩn Odoo |
| Địa điểm Incoterm | Incoterm Location | Địa điểm giao nhận hàng hóa. | Chuẩn Odoo |
| Chính sách vận chuyển | Shipping Policy | Chọn chính sách vận chuyển hàng. | Chuẩn Odoo |
| Kho hàng | Warehouse | Chọn kho hàng xuất hàng. | Chuẩn Odoo |
| Lệnh giao hàng | Delivery Orders | Số lượng lệnh giao hàng. | Chuẩn Odoo |
| Trạng thái giao hàng | Delivery Status | Trạng thái hiện tại của giao hàng. | Chuẩn Odoo |
| Ngày hiệu lực | Effective Date | Ngày hoàn thành đơn giao hàng đầu tiên. | Chuẩn Odoo |
| Dữ liệu JSON cho tiện ích chú thích | JSON data for the popover widget | Dữ liệu cho tiện ích chú thích. | Chuẩn Odoo |
| Lấy hàng muộn | Has late picking | Đánh dấu tùy chọn lấy hàng muộn. | Chuẩn Odoo |
| Display Manufacturer | Display Manufacturer | Hiển thị thông tin nhà sản xuất. | Tùy chỉnh Xboss |
| Số ngày để xác nhận | Days To Confirm | Tính số ngày từ khi tạo đến khi đặt hàng. | Tùy chỉnh Xboss |
| Có chiết khấu | Has Discount | Đánh dấu đơn hàng có chiết khấu. | Tùy chỉnh Xboss |
| Số tiền hóa đơn đã thanh toán | Amount Invoice Paid | Số tiền hóa đơn đã thanh toán. | Tùy chỉnh Xboss |
| Số tiền còn lại | Amount Residual | Số tiền còn lại sau khi thanh toán. | Tùy chỉnh Xboss |
| Display Product Packaging | Display Product Packaging | - | Tùy chỉnh Xboss |
| Is Required Journal | Is Required Journal | - | Tùy chỉnh Xboss |
| Ghi chú báo giá | Quotation Notes | Lưu trữ các ghi chú báo giá. | Tùy chỉnh Xboss |
| Sections | Sections | Phân loại các phần của đơn hàng. | Tùy chỉnh Xboss |
| Phân bổ theo chiều phân tích | Analytic Distribution | - | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | - | Tùy chỉnh Xboss |
| Additional Detail ID | Additional Detail ID | - | Tùy chỉnh Xboss |
| Origin blanket order | Origin blanket order | - | Tùy chỉnh Xboss |
| # chi phí | # of Expenses | Số lượng chi phí phát sinh. | Chuẩn Odoo |
| Sh Account Payment Ids | Sh Account Payment Ids | - | Tùy chỉnh Xboss |
| Residual amount | Residual amount | - | Tùy chỉnh Xboss |
| Tự động sinh đơn bán | Auto Generated Sales Order | Đánh dấu đơn bán được tạo tự động. | Tùy chỉnh Xboss |
| Đơn mua liên công ty | Inter-Company Purchase Order | Liên kết với đơn mua hàng liên công ty. | Tùy chỉnh Xboss |
| Doanh thu định kỳ hàng tháng | Monthly Recurring Revenue | - | Tùy chỉnh Xboss |
| MRR Order Log | MRR Order Log | - | Tùy chỉnh Xboss |
| Là đơn gia tăng | Is Upselling | - | Tùy chỉnh Xboss |
| Thuê bao gốc | Original Subscription | - | Tùy chỉnh Xboss |
| Original Subscription Child | Original Subscription Child | - | Tùy chỉnh Xboss |
| Đơn thuê bao cha | Parent Subscription | - | Tùy chỉnh Xboss |
| Thuê bao con | Child Subscriptions | - | Tùy chỉnh Xboss |
| Đếm lịch sử thuê bao | Subscription History Count | - | Tùy chỉnh Xboss |
| Ngày xuất hóa đơn gần nhất | Last Invoice Date | - | Tùy chỉnh Xboss |
| Hạn chót Thanh toán | Payment Due Date | Technical field to store the due date of making payment for this subscription. | Tùy chỉnh Xboss |
| Ngày đóng | Date To Close | Technical field to store the date that the system will automatic close this subscription. | Tùy chỉnh Xboss |
| Tự động Gia hạn | Auto Renewal | Automatic renew this subscription when reaching its end date. | Tùy chỉnh Xboss |
| Nhật ký MRR | Mrr Logs | - | Tùy chỉnh Xboss |
| Nhật ký đơn bán thực tế | Actual Sale Order Log Ids | - | Tùy chỉnh Xboss |
| Lý do đóng | Closing Reasons | - | Tùy chỉnh Xboss |
| Ghi chú | Closing Note | - | Tùy chỉnh Xboss |
| Ngày đóng | Closing Date | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Subscr Date Start | - | Tùy chỉnh Xboss |
| Hóa đơn thuê bao | Subscription Invoices | - | Tùy chỉnh Xboss |
| Số lượng hóa đơn thuê bao | Subscription Invoice Count | - | Tùy chỉnh Xboss |
| Tổng tiền Cần Thanh toán | Amount To Pay | Số tiền khách hàng cần thanh toán. | Tùy chỉnh Xboss |
| Là đơn thuê bao ? | Is Subscription | - | Tùy chỉnh Xboss |
| Chu kỳ | Recurrence Id | - | Tùy chỉnh Xboss |
| Số kỳ | Number Of Period | Số kỳ thanh toán của đơn hàng. | Tùy chỉnh Xboss |
| Ngày Thanh toán Tiếp theo | Next Invoice Date | Ngày thanh toán tiếp theo. | Tùy chỉnh Xboss |
| Kiểu thuê bao | Subscription Type | Kiểu thuê bao của đơn hàng. | Tùy chỉnh Xboss |
| Nhiệm vụ | Tasks | Số lượng nhiệm vụ. | Chuẩn Odoo |
| Hiển thị dự án | Display project | Hiển thị dự án trên giao diện. | Chuẩn Odoo |
| Dự án | Project | Dự án không tính phí để tạo nhiệm vụ. | Chuẩn Odoo |
| Dự án | Projects | Các dự án trong đơn bán hàng. | Chuẩn Odoo |
| Số lượng dự án | Number of Projects | Số lượng dự án. | Chuẩn Odoo |
| Số mốc thời gian | Milestone Count | Số lượng mốc thời gian. | Chuẩn Odoo |
| Là mốc thời gian của sản phẩm | Is Product Milestone | Xác định sản phẩm là mốc thời gian. | Chuẩn Odoo |
| Hiển thị nút Tạo dự án | Show Create Project Button | Hiển thị nút tạo dự án. | Chuẩn Odoo |
| Hiển thị nút Dự án | Show Project Button | Hiển thị nút dự án. | Chuẩn Odoo |
| Hiển thị nút Nhiệm vụ | Show Task Button | Hiển thị nút nhiệm vụ. | Chuẩn Odoo |
| Hoạt động bảng chấm công | Timesheet activities | Số lượng hoạt động bảng chấm công. | Chuẩn Odoo |
| Đơn vị mã hóa bảng chấm công | Timesheet Encode Uom Id | Đơn vị đo lường cho bảng chấm công. | Chuẩn Odoo |
| Tổng thời lượng bảng chấm công | Timesheet Total Duration | Tổng thời lượng bảng chấm công. | Chuẩn Odoo |
| Hiển thị nút Số giờ đã ghi nhận | Show Hours Recorded Button | Hiển thị nút số giờ đã ghi nhận. | Chuẩn Odoo |
| Các khoản giữ lại | Retentions | Các khoản giữ lại. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Các phiếu giá IPC. | Tùy chỉnh Xboss |
| Advance Tracking | Advance Tracking | Theo dõi khoản tạm ứng. | Tùy chỉnh Xboss |
| Type | Type | Loại đơn mua hàng. | Tùy chỉnh Xboss |
| Construction Item | Construction Item | Mục xây dựng. | Tùy chỉnh Xboss |
| Gói thầu | Construction Package | Gói thầu. | Tùy chỉnh Xboss |
| Job Costing Count | Job Costing Count | Số lượng tính giá công việc. | Tùy chỉnh Xboss |
| Contract Details | Contract Details | Chi tiết hợp đồng. | Tùy chỉnh Xboss |
| Job Costing PO Count | Job Costing PO Count | Số lượng đơn mua hàng tính giá công việc. | Tùy chỉnh Xboss |
| IPC Count | IPC Count | Số lượng phiếu giá IPC. | Tùy chỉnh Xboss |
| Appendices Count | Appendices Count | Số lượng phụ lục. | Tùy chỉnh Xboss |
| Loại | Contract Order Type | Loại đơn hàng. | Tùy chỉnh Xboss |
| Kế hoạch S-Curve | S-Curve Plans | Kế hoạch S-Curve. | Tùy chỉnh Xboss |
| Amendment | Amendment | Các bản sửa đổi. | Tùy chỉnh Xboss |
| Amendment Count | Amendment Count | Số lượng bản sửa đổi. | Tùy chỉnh Xboss |
| Has Amendment | Has Amendment | Xác định đơn hàng có bản sửa đổi. | Tùy chỉnh Xboss |
| Current Version | Current Version | Phiên bản hiện tại. | Tùy chỉnh Xboss |
| Là hợp đồng liên danh ? | Is Joint Venture Agreement ? | Xác định hợp đồng liên danh. | Tùy chỉnh Xboss |
| Phiếu tạm ứng hợp đồng liên danh | Joint Venture Advance Payments | Các phiếu tạm ứng hợp đồng liên danh. | Tùy chỉnh Xboss |
| SL phiếu tạm ứng HĐ Liên Danh | Joint Venture Advance Payment Count | Số lượng phiếu tạm ứng hợp đồng liên danh. | Tùy chỉnh Xboss |
| Sale Aggregated Tax Lines | Sale Aggregated Tax Lines | Các dòng thuế gộp của đơn hàng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Hạng mục | Người dùng nhập | - | - | Luôn sửa được |
| Mã đơn hàng | Người dùng nhập | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Khách hàng | Hệ thống điền | mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Khách hàng | Luôn bắt buộc | Chỉ ở trạng thái draft, sent |
| Trạng thái | Hệ thống điền | mặc định draft | - | Không sửa tay |
| Đã khoá | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Mã tham chiếu khách hàng | Người dùng nhập | - | - | Luôn sửa được |
| Ngày giao hàng | Người dùng nhập | - | - | Khóa khi Trạng thái là cancel hoặc Đã khoá hoặc Trạng thái thuộc [cancel, done] |
| Ngày đặt hàng | Người dùng nhập | mặc định fields.Datetime.now | Luôn bắt buộc | Khóa khi Trạng thái thuộc [cancel, sale] |
| Chứng từ gốc | Người dùng nhập | - | - | Luôn sửa được |
| Mã thanh toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Chữ ký online | Tự tính | tự tính từ Công ty, Mẫu báo giá (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Thanh toán online | Tự tính | điền khi đổi Tỷ lệ thanh toán trước; tự tính từ Công ty, Mẫu báo giá (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Tỷ lệ thanh toán trước | Tự tính | tự tính từ Thanh toán online, Mẫu báo giá (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Chữ ký | Người dùng nhập | - | - | Luôn sửa được |
| Ký bởi | Người dùng nhập | - | - | Khóa khi Chữ ký |
| Đã ký vào | Người dùng nhập | - | - | Khóa khi Chữ ký |
| Ngày hết hạn | Tự tính | tự tính từ Công ty, Mẫu báo giá (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Sổ nhật ký hoá đơn | Tự tính | tự tính từ Mẫu báo giá (có lưu) | Khi Is Required Journal và Trạng thái thuộc (draft, sent) | Khóa khi Số lượng hoá đơn khác 0 và Trạng thái là sale |
| Điều khoản và điều kiện | Tự tính | tự tính từ Khách hàng, Khách hàng, Mẫu báo giá (có lưu) | - | Khóa khi Trạng thái thuộc [sale, done, cancel] |
| Địa chỉ lập hoá đơn | Tự tính | tự tính từ Khách hàng (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là cancel hoặc Đã khoá |
| Địa chỉ giao hàng | Tự tính | tự tính từ Khách hàng (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là cancel hoặc Đã khoá |
| Vị trí tài chính | Tự tính | tự tính từ Địa chỉ giao hàng, Khách hàng, Công ty (có lưu) | - | Luôn sửa được |
| Điều khoản thanh toán | Tự tính | tự tính từ Khách hàng, Là đơn thuê bao ? (có lưu) | - | Luôn sửa được |
| Bảng giá | Tự tính | tự tính từ Khách hàng, Công ty (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Tiền tệ | Tự tính | tự tính từ Bảng giá, Công ty (có lưu) | - | Luôn sửa được |
| Nhân viên kinh doanh | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Khách hàng (có lưu) | - | Luôn sửa được |
| Đội ngũ kinh doanh | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Khách hàng, Nhân viên kinh doanh (có lưu) | - | Luôn sửa được |
| Chi tiết đơn hàng | Người dùng nhập | điền khi đổi Mẫu báo giá | - | Khóa khi Trạng thái là cancel hoặc Đã khoá |
| Số tiền trước thuế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Thuế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số tiền cần xuất hóa đơn | Tự tính | tự tính từ Tiền tệ, Tổng (có lưu) | - | Luôn sửa được |
| Số lượng hoá đơn | Tự tính | tự tính | - | Luôn sửa được |
| Trạng thái hóa đơn | Tự tính | tự tính từ Trạng thái (có lưu) | - | Luôn sửa được |
| Giao dịch được ủy quyền | Tự tính | tự tính từ Giao dịch | - | Luôn sửa được |
| Số tiền đã trả | Tự tính | tự tính từ Giao dịch | - | Luôn sửa được |
| Chiến dịch | Người dùng nhập | - | - | Luôn sửa được |
| Phương tiện | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản phân tích | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi Số lượng hoá đơn khác 0 và Trạng thái là sale |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền trước chiết khấu | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mã quốc gia | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Ngày dự kiến | Tự tính | tự tính từ Ngày đặt hàng, Trạng thái, Chính sách vận chuyển | - | Luôn sửa được |
| Cảnh báo hạn mức tín dụng cho đối tác | Tự tính | tự tính từ Công ty, Khách hàng, Tổng | - | Luôn sửa được |
| Phương pháp làm tròn thuế | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Quốc gia tính thuế | Tự tính | tự tính từ Công ty, Vị trí tài chính | - | Luôn sửa được |
| Tổng thuế | Tự tính | tự tính từ Lang, Tổng, Số tiền trước thuế, Tiền tệ | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí tài chính đã thay đổi | Người dùng nhập | điền khi đổi Vị trí tài chính | - | Luôn sửa được |
| Có bảng giá đang hoạt động | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Bảng giá đã thay đổi | Người dùng nhập | điền khi đổi Công ty; điền khi đổi Bảng giá | - | Luôn sửa được |
| Task | Người dùng nhập | - | - | Luôn sửa được |
| Project Description | Người dùng nhập | - | - | Luôn sửa được |
| Start Date | Người dùng nhập | - | - | Luôn sửa được |
| End Date | Người dùng nhập | - | - | Luôn sửa được |
| Số hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Is Customer Contract | Người dùng nhập | mặc định False; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Advance Payment Amount | Người dùng nhập | điền khi đổi Advance Payment Percentage | - | Luôn sửa được |
| Advance Payment Percentage | Người dùng nhập | - | - | Luôn sửa được |
| Advance Payment Link | Người dùng nhập | - | - | Luôn sửa được |
| Advance Payment Deduction Terms | Người dùng nhập | - | - | Luôn sửa được |
| Penalty Amount | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | Khi Is Customer Contract là sai | Luôn sửa được |
| Custom Product Type Check | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Warning Message | Hệ thống điền | - | - | Không sửa tay |
| Advance Payment deduction Percentage | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu báo giá | Tự tính | tự tính (có lưu) | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Chi tiết sản phẩm tuỳ chọn | Người dùng nhập | điền khi đổi Mẫu báo giá | - | Khóa khi Trạng thái thuộc [cancel, sale] |
| Số lượng đơn mua hàng đã được tạo | Tự tính | tự tính | - | Luôn sửa được |
| Incoterm | Người dùng nhập | - | - | Luôn sửa được |
| Địa điểm Incoterm | Người dùng nhập | - | - | Luôn sửa được |
| Chính sách vận chuyển | Người dùng nhập | mặc định Càng sớm càng tốt | Luôn bắt buộc | Khóa khi Trạng thái không thuộc [draft, sent] |
| Kho hàng | Tự tính | tự tính từ Nhân viên kinh doanh, Công ty (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là sale |
| Lệnh giao hàng | Tự tính | tự tính từ Lệnh chuyển hàng | - | Luôn sửa được |
| Trạng thái giao hàng | Tự tính | tự tính từ Lệnh chuyển hàng (có lưu) | - | Luôn sửa được |
| Ngày hiệu lực | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Dữ liệu JSON cho tiện ích chú thích | Tự tính | tự tính | - | Luôn sửa được |
| Lấy hàng muộn | Tự tính | tự tính | - | Luôn sửa được |
| Display Manufacturer | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Số ngày để xác nhận | Tự tính | tự tính từ Ngày đặt hàng, Ngày tạo (có lưu) | - | Luôn sửa được |
| Có chiết khấu | Tự tính | tự tính | - | Luôn sửa được |
| Số tiền hóa đơn đã thanh toán | Tự tính | tự tính từ Giao dịch, Chi tiết đơn hàng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền còn lại | Tự tính | tự tính từ Số tiền hóa đơn đã thanh toán, Tổng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Display Product Packaging | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Is Required Journal | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Ghi chú báo giá | Tự tính | tự tính từ Trạng thái (có lưu) | - | Khóa khi Trạng thái khác draft |
| Sections | Tự tính | tự tính từ Chi tiết đơn hàng | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phân bổ theo chiều phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Additional Detail ID | Người dùng nhập | - | - | Luôn sửa được |
| Origin blanket order | Tự lấy | lấy từ Chi tiết đơn hàng | - | Luôn sửa được |
| # chi phí | Tự tính | tự tính từ Chi phí | - | Luôn sửa được |
| Sh Account Payment Ids | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Residual amount | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tự động sinh đơn bán | Người dùng nhập | - | - | Luôn sửa được |
| Đơn mua liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Doanh thu định kỳ hàng tháng | Tự tính | tự tính từ Chi tiết đơn hàng (có lưu) | - | Luôn sửa được |
| MRR Order Log | Tự tính | tự tính từ Đơn thuê bao cha, Nhật ký MRR | - | Luôn sửa được |
| Là đơn gia tăng | Người dùng nhập | - | - | Luôn sửa được |
| Thuê bao gốc | Hệ thống điền | - | - | Không sửa tay |
| Original Subscription Child | Người dùng nhập | - | - | Luôn sửa được |
| Đơn thuê bao cha | Hệ thống điền | - | - | Không sửa tay |
| Thuê bao con | Người dùng nhập | - | - | Luôn sửa được |
| Đếm lịch sử thuê bao | Tự tính | tự tính từ Thuê bao con, Original Subscription Child | - | Luôn sửa được |
| Ngày xuất hóa đơn gần nhất | Tự tính | mặc định False; tự tính (có lưu) | - | Luôn sửa được |
| Hạn chót Thanh toán | Tự tính | tự tính từ Là đơn thuê bao ?, Trạng thái, Điều khoản thanh toán, Ngày Thanh toán Tiếp theo (có lưu) | - | Luôn sửa được |
| Ngày đóng | Tự tính | tự tính từ Là đơn thuê bao ?, Trạng thái, Subscr date end, Hạn chót Thanh toán (có lưu) | - | Luôn sửa được |
| Tự động Gia hạn | Người dùng nhập | mặc định True | - | Khóa khi Trạng thái thuộc [done, cancel] |
| Nhật ký MRR | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký đơn bán thực tế | Tự tính | tự tính từ Đơn thuê bao cha, Nhật ký MRR | - | Luôn sửa được |
| Lý do đóng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ghi chú | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày đóng | Hệ thống điền | - | - | Không sửa tay |
| Ngày bắt đầu | Hệ thống điền | - | Khi theo điều kiện trên màn hình | Chỉ ở trạng thái draft, sent |
| Hóa đơn thuê bao | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng hóa đơn thuê bao | Tự tính | tự tính | - | Luôn sửa được |
| Tổng tiền Cần Thanh toán | Tự tính | tự tính từ Trạng thái, Tổng, Chi tiết đơn hàng | - | Luôn sửa được |
| Là đơn thuê bao ? | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Trạng thái thuộc [cancel, done, sale] |
| Chu kỳ | Người dùng nhập | - | Khi Là đơn thuê bao ? | Khóa khi Là đơn gia tăng hoặc Trạng thái thuộc [sale, done, cancel] |
| Số kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [cancel, done, sale] |
| Ngày Thanh toán Tiếp theo | Tự tính | tự tính từ Subscr date end, Trạng thái (có lưu) | - | Luôn sửa được |
| Kiểu thuê bao | Tự tính | tự tính từ Là đơn thuê bao ?, Is renew, Là đơn gia tăng | - | Luôn sửa được |
| Nhiệm vụ | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị dự án | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dự án | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Trạng thái không thuộc [draft, sent] |
| Dự án | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng dự án | Tự tính | tự tính | - | Luôn sửa được |
| Số mốc thời gian | Tự tính | tự tính | - | Luôn sửa được |
| Là mốc thời gian của sản phẩm | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị nút Tạo dự án | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị nút Dự án | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị nút Nhiệm vụ | Tự tính | tự tính | - | Luôn sửa được |
| Hoạt động bảng chấm công | Tự tính | tự tính | - | Luôn sửa được |
| Đơn vị mã hóa bảng chấm công | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Tổng thời lượng bảng chấm công | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị nút Số giờ đã ghi nhận | Tự tính | tự tính | - | Luôn sửa được |
| Các khoản giữ lại | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu giá IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Advance Tracking | Người dùng nhập | - | - | Luôn sửa được |
| Type | Người dùng nhập | - | Khi không Is Customer Contract | Khóa khi Trạng thái là cancel |
| Construction Item | Người dùng nhập | - | - | Luôn sửa được |
| Gói thầu | Người dùng nhập | - | - | Luôn sửa được |
| Job Costing Count | Tự tính | tự tính từ Mã đơn hàng | - | Luôn sửa được |
| Contract Details | Người dùng nhập | - | - | Luôn sửa được |
| Job Costing PO Count | Tự tính | tự tính | - | Luôn sửa được |
| IPC Count | Tự tính | tự tính từ Phiếu giá IPC | - | Luôn sửa được |
| Appendices Count | Tự tính | tự tính | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Type | - | Luôn sửa được |
| Kế hoạch S-Curve | Người dùng nhập | - | - | Luôn sửa được |
| Amendment | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Amendment Count | Tự tính | tự tính từ Amendment | - | Luôn sửa được |
| Has Amendment | Tự tính | tự tính từ Amendment | - | Luôn sửa được |
| Current Version | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Là hợp đồng liên danh ? | Tự tính | tự tính từ Type (có lưu) | - | Luôn sửa được |
| Phiếu tạm ứng hợp đồng liên danh | Người dùng nhập | - | - | Luôn sửa được |
| SL phiếu tạm ứng HĐ Liên Danh | Tự tính | tự tính | - | Luôn sửa được |
| Sale Aggregated Tax Lines | Tự tính | tự tính từ Chi tiết đơn hàng, Tiền tệ (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Advance Payment Deduction Terms:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Deduct from First Payment | Khấu trừ từ lần thanh toán đầu tiên. |
| Deduct Gradually % wise from Each Payment | Khấu trừ dần theo tỷ lệ phần trăm từ mỗi lần thanh toán. |
| Deduct from Last Payment | Khấu trừ từ lần thanh toán cuối cùng. |
| Deduct with any Payment | Khấu trừ với bất kỳ lần thanh toán nào. |

Giá trị của Chính sách vận chuyển:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Càng sớm càng tốt | - |
| Khi tất cả sản phẩm đã sẵn sàng | - |

Giá trị của Trạng thái giao hàng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa giao | - |
| Đã bắt đầu | - |
| Đã giao một phần | - |
| Đã giao hết | - |

Giá trị của Kiểu thuê bao:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Gốc | - |
| Gia hạn | - |
| Gia tăng | - |

## Giá trị tự động điền

Lúc tạo mới:
- Mã đơn hàng: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định draft
- Đã khoá: mặc định False
- Ngày đặt hàng: mặc định fields.Datetime.now
- Is Customer Contract: mặc định False; mặc định theo màn hình hoặc nút mở chứng từ
- Chính sách vận chuyển: mặc định Càng sớm càng tốt
- Ngày xuất hóa đơn gần nhất: mặc định False; tự tính (có lưu)
- Tự động Gia hạn: mặc định True
- Đội ngũ kinh doanh: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Khách hàng, Nhân viên kinh doanh (có lưu)
- Nhân viên kinh doanh: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Khách hàng (có lưu)
- Khách hàng: mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Khách hàng
- Là đơn thuê bao ?: mặc định theo màn hình hoặc nút mở chứng từ
- Dự án: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Công ty: hệ thống điền Bảng giá đã thay đổi
- Khi đổi Bảng giá: hệ thống điền Bảng giá đã thay đổi
- Khi đổi Vị trí tài chính: hệ thống điền Vị trí tài chính đã thay đổi
- Khi đổi Tỷ lệ thanh toán trước: hệ thống điền Thanh toán online
- Khi đổi Advance Payment Percentage: hệ thống điền Advance Payment Amount
- Khi đổi Dự án: hệ thống điền Tài khoản phân tích
- Khi đổi Mẫu báo giá: hệ thống điền Chi tiết đơn hàng, Chi tiết sản phẩm tuỳ chọn

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã đơn hàng (gán thêm khi lưu mới), Ngày xuất hóa đơn gần nhất, Đội ngũ kinh doanh, Nhân viên kinh doanh, Thanh toán online, Chữ ký online, Tỷ lệ thanh toán trước, Ngày hết hạn, Sổ nhật ký hoá đơn, Điều khoản và điều kiện, Địa chỉ lập hoá đơn, Địa chỉ giao hàng, Vị trí tài chính, Điều khoản thanh toán, Bảng giá, Tiền tệ, Tỷ giá, Số tiền trước thuế, Thuế, Tổng, Số tiền cần xuất hóa đơn, Trạng thái hóa đơn, Custom Product Type Check, Mẫu báo giá, Kho hàng, Trạng thái giao hàng, Ngày hiệu lực, Số ngày để xác nhận, Số tiền hóa đơn đã thanh toán, Số tiền còn lại, Ghi chú báo giá, Doanh thu định kỳ hàng tháng, Hạn chót Thanh toán, Ngày đóng, Ngày Thanh toán Tiếp theo, Là hợp đồng liên danh ?, Sale Aggregated Tax Lines

Khi bấm nút:
- update_analytic_distribution: ghi Phân bổ theo chiều phân tích

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Invoices | luôn hiện | - | - | có |
| Capture Transaction | ẩn khi không Giao dịch được ủy quyền | - | Chuẩn Odoo | chưa lập |
| Void Transaction | ẩn khi không Giao dịch được ủy quyền | - | Chuẩn Odoo | chưa lập |
| Create Invoice | ẩn khi Trạng thái hóa đơn khác to invoice | - | - | có |
| Send by Email | ẩn khi Trạng thái khác draft | - | Chuẩn Odoo | chưa lập |
| Send PRO-FORMA Invoice | ẩn khi Trạng thái khác draft hoặc Số lượng hoá đơn ≥ 1 | proforma sales | Chuẩn Odoo | chưa lập |
| Confirm | ẩn khi Trạng thái khác sent | - | Chuẩn bị ghi đè | có |
| Unlock | ẩn khi không Đã khoá | Administrator | Chuẩn Odoo | chưa lập |
| Preview | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Cancel | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| Set to Quotation | ẩn khi Trạng thái khác cancel | - | Chuẩn Odoo | chưa lập |
| Lock | ẩn khi Đã khoá hoặc Trạng thái khác sale | Administrator | Chuẩn Odoo | chưa lập |
| action_view_invoice | ẩn khi Số lượng hoá đơn là 0 | - | Chuẩn Odoo | chưa lập |
| Update Prices | ẩn khi không Bảng giá đã thay đổi hoặc Trạng thái thuộc [sale, cancel] | - | Chuẩn Odoo | chưa lập |
| Catalog | luôn hiện | - | - | có |
| Discount | luôn hiện | discount per so line | Chuẩn Odoo | chưa lập |
| Update Taxes | ẩn khi không Vị trí tài chính đã thay đổi hoặc Trạng thái thuộc [sale, cancel] | - | Chuẩn Odoo | chưa lập |
| Order Line | luôn hiện | - | - | có |
| Manager Approval | ẩn khi Trạng thái thuộc [sent, sale, cancel] | - | - | có |
| Create Customer IPC | ẩn khi Is Customer Contract khác đúng | - | - | có |
| action_view_customer_ipc | ẩn khi Is Customer Contract khác đúng | - | Tùy chỉnh Xboss | chưa lập |
| button_add_to_order | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_view_purchase_orders | ẩn khi Số lượng đơn mua hàng đã được tạo là 0 | purchase user | Chuẩn Odoo | chưa lập |
| action_view_delivery | ẩn khi Lệnh giao hàng là 0 | User | Chuẩn Odoo | chưa lập |
| update_analytic_distribution | ẩn khi Trạng thái khác draft | analytic accounting | Tùy chỉnh Xboss | có |
| Import Sale Order Line | ẩn khi Trạng thái khác draft | security sale order | - | có |
| %(sale_expense.hr_expense_action_from_sale_order)d | ẩn khi # chi phí là 0 | - | - | có |
| Register Payment | ẩn khi Trạng thái thuộc [done, cancel] hoặc Trạng thái hóa đơn là invoiced | advance payment sale | - | có |
| Renew | ẩn khi không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale | - | Tùy chỉnh Xboss | chưa lập |
| Upsell | ẩn khi không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale | - | Tùy chỉnh Xboss | chưa lập |
| Close | ẩn khi không Là đơn thuê bao ? hoặc Là đơn gia tăng hoặc Trạng thái khác sale | - | - | có |
| action_open_subscription_history | ẩn khi không Là đơn thuê bao ? và không Là đơn gia tăng hoặc Đếm lịch sử thuê bao ≤ 1 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_subscription_logs | ẩn khi không Là đơn thuê bao ? | - | Tùy chỉnh Xboss | chưa lập |
| Create Invoice from Deliveries | ẩn khi Trạng thái khác sale | - | Tùy chỉnh Xboss | có |
| Create Invoices from Deliveries | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Project | ẩn khi không Hiển thị nút Tạo dự án | Administrator | Chuẩn Odoo | chưa lập |
| action_view_project_ids | ẩn khi không Hiển thị nút Dự án | project user | Chuẩn Odoo | chưa lập |
| action_view_milestone | ẩn khi không Là mốc thời gian của sản phẩm hoặc không Dự án hoặc Trạng thái là draft | project milestone | Chuẩn Odoo | chưa lập |
| action_view_task | ẩn khi không Hiển thị nút Nhiệm vụ | project user | Chuẩn Odoo | chưa lập |
| action_view_timesheet | ẩn khi không Hiển thị nút Số giờ đã ghi nhận | hr timesheet user | Chuẩn Odoo | chưa lập |
| action_view_appendices | ẩn khi không Is Customer Contract | - | Tùy chỉnh Xboss | chưa lập |
| Create Job Cost Sheet | ẩn khi Job Costing Count > 0 | job costing user, Administrator | Tùy chỉnh Xboss | có |
| action_view_job_cost_sheet | luôn hiện | job costing user, Administrator | Tùy chỉnh Xboss | có |
| action_view_job_cost_sheet_purchase_order | luôn hiện | job costing user, Administrator | Tùy chỉnh Xboss | có |
| Create Customer IPC | ẩn khi Is Customer Contract khác đúng | - | - | có |
| Task Deliverable | ẩn khi Is Customer Contract khác đúng | - | Tùy chỉnh Xboss | chưa lập |
| Task Deliverable | ẩn khi Is Customer Contract khác đúng | - | Tùy chỉnh Xboss | chưa lập |
| action_view_amendments | ẩn khi Amendment Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Create Amendment | ẩn khi Trạng thái không thuộc (sale, done) | - | Tùy chỉnh Xboss | có |
| action_view_joint_venture_advance_payments | ẩn khi Trạng thái khác sale hoặc không Là hợp đồng liên danh ? hoặc SL phiếu tạm ứng HĐ Liên Danh là 0 | - | Tùy chỉnh Xboss | có |
| Advance Payment | ẩn khi không Là hợp đồng liên danh ? hoặc Trạng thái khác sale hoặc Trạng thái hóa đơn là invoiced | - | Tùy chỉnh Xboss | chưa lập |

#### Confirm
- Kích hoạt: nút Confirm trên Đơn mua hàng
- Ai được chạy: không xác định [?]
- Điều kiện trước: Trạng thái đơn hàng phải là dự thảo hoặc đã gửi. Nếu không hệ thống báo "The following orders are not in a state requiring confirmation: %s"
- Các bước xử lý:
  1. Hệ thống kiểm tra và xác thực các dòng đơn hàng trong gói đăng ký (Subscription)
  2. Hệ thống kiểm tra các dòng đơn hàng có tham chiếu đến đơn hàng khung (Blanket Order) xem còn số lượng khả dụng không
  3. Hệ thống kiểm tra các giá trị xác nhận đơn hàng
  4. Hệ thống thực hiện ghi dữ liệu xác nhận đơn hàng:
    - Trạng thái chuyển sang bán hàng (sale)
    - Ngày đơn hàng được cập nhật là thời điểm hiện tại (hoặc lấy từ trường Ngày đơn hàng nếu có trong ngữ cảnh)
  5. Hệ thống thực hiện xác thực thuế trên đơn bán hàng
  6. Hệ thống thực hiện ghi dữ liệu đơn hàng
  7. Hệ thống kiểm tra và tạo đơn mua hàng liên công ty nếu cấu hình cho phép
  8. Hệ thống kiểm tra và tạo đơn mua hàng liên công ty tự động nếu thỏa mãn điều kiện cấu hình
  9. Hệ thống thực hiện khóa đơn hàng nếu cấu hình cho phép
  10. Hệ thống gửi email xác nhận đơn hàng nếu có cấu hình gửi email
  11. Hệ thống gửi email thông báo đơn hàng nếu có mẫu email trong mẫu đơn bán hàng
- Dữ liệu tự lấy: Ngày đơn hàng lấy từ trường Ngày đơn hàng (nếu có trong ngữ cảnh)
- Kết quả: Trạng thái đơn hàng đổi thành bán hàng; sinh đơn hàng ở trạng thái bán hàng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email xác nhận đơn hàng; gửi email thông báo đơn hàng; ghi hoạt động cảnh báo nếu địa chỉ giao hàng thay đổi; cập nhật ngày hạn chót cho các chuyển động kho liên quan
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Đơn mua hàng
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác dự thảo.
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Phân bổ theo chiều phân tích trên đơn hàng.
  2. Nếu trường Phân bổ theo chiều phân tích trống, hệ thống bỏ qua.
  3. Hệ thống gán giá trị từ trường Phân bổ theo chiều phân tích của đơn hàng cho tất cả các dòng sản phẩm trong đơn hàng.
- Dữ liệu tự lấy: Phân bổ theo chiều phân tích lấy từ đơn hàng
- Kết quả: Phân bổ theo chiều phân tích của các dòng sản phẩm thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Job Cost Sheet
- Kích hoạt: nút Create Job Cost Sheet trên Đơn mua hàng
- Ai được chạy: job costing user, Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số lượng tính toán chi phí công việc > 0. Thiếu thì hệ thống báo "Job Cost Sheet already created for this Sale Order." [Code]
- Các bước xử lý:
  1. Hệ thống kiểm tra các dòng sản phẩm thuộc loại đơn hàng thép. Nếu là đơn hàng thép, hệ thống yêu cầu phải có đầy đủ thông tin Barem và Nhà sản xuất trên mỗi dòng đơn hàng. Nếu thiếu, hệ thống báo "Steel orders require Barem and Manufacturer on every order line before creating the Job Cost Sheet. Please fill in the following lines: [Danh sách dòng thiếu]"
  2. Hệ thống kiểm tra xem Đơn mua hàng đã có Bảng tính chi phí công việc chưa. Nếu đã có, hệ thống báo "Job Cost Sheet already created for this Sale Order."
  3. Hệ thống chuẩn bị dữ liệu cho Bảng tính chi phí công việc bao gồm: Tên, Số thứ tự, Đối tác, Đơn mua hàng, Dự án, Loại hình kinh doanh.
  4. Hệ thống xác định mẫu báo cáo dựa trên loại đơn hàng:
     - Nếu không phải là hợp đồng khách hàng và loại đơn hàng là đơn hàng thép, mẫu báo cáo là mẫu vật liệu thép.
     - Nếu không phải là hợp đồng khách hàng và loại đơn hàng là đơn hàng khác, mẫu báo cáo là mẫu vật liệu khác.
  5. Hệ thống tạo mới Bảng tính chi phí công việc.
  6. Hệ thống lấy dữ liệu từ các dòng sản phẩm (loại trừ các dòng ghi chú và dòng phân đoạn) để tạo các dòng chi phí công việc tương ứng.
  7. Hệ thống cập nhật các dòng chi phí công việc vào Bảng tính chi phí công việc vừa tạo.
  8. Hệ thống mở giao diện xem Bảng tính chi phí công việc với bộ lọc hiển thị đúng bản ghi vừa tạo.
- Dữ liệu tự lấy: Tên, Số thứ tự, Đối tác, Đơn mua hàng, Dự án, Loại hình kinh doanh lấy từ Đơn mua hàng
- Kết quả: sinh Bảng tính chi phí công việc ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Invoice from Deliveries
- Kích hoạt: nút Create Invoice from Deliveries trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái đơn hàng phải là đã xác nhận. Thiếu thì hệ thống báo "Invoices can only be created from confirmed sales orders."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn hàng.
  2. Hệ thống kiểm tra dữ liệu đơn hàng qua quy trình kiểm tra đơn hàng.
  3. Hệ thống mở cửa sổ hướng dẫn tạo hóa đơn từ đơn hàng với các giá trị mặc định:
     - Phía hóa đơn: bán hàng
     - Công ty: công ty của đơn hàng
     - Khách hàng: khách hàng trên đơn hàng
     - Danh sách đơn hàng: danh sách đơn hàng hiện tại
- Dữ liệu tự lấy: Phía hóa đơn lấy từ cấu hình mặc định; Công ty lấy từ đơn hàng; Khách hàng lấy từ khách hàng trên đơn hàng; Danh sách đơn hàng lấy từ đơn hàng hiện tại
- Kết quả: mở cửa sổ hướng dẫn tạo hóa đơn; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Amendment
- Kích hoạt: nút Create Amendment trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái đơn hàng phải thuộc (sale, done). Thiếu thì hệ thống báo "You can only create an amendment for a confirmed Sale Order."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn hàng.
  2. Hệ thống xác định số phiên bản mới nhất từ danh sách các sửa đổi hiện có.
  3. Hệ thống tạo mới một bản ghi sửa đổi với thông tin:
     - Đơn hàng liên kết: ID của đơn hàng hiện tại.
     - Số phiên bản: Số phiên bản mới nhất cộng thêm 1.
     - Ngày sửa đổi: Ngày hiện tại.
  4. Hệ thống mở giao diện biểu mẫu của bản ghi sửa đổi vừa tạo.
- Dữ liệu tự lấy: Số phiên bản lấy từ giá trị lớn nhất của các bản ghi sửa đổi hiện có (mặc định là 0)
- Kết quả: sinh chứng từ sửa đổi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem các khoản thanh toán hợp đồng liên danh trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác bán hoặc không là hợp đồng liên danh hoặc Số lượng phiếu tạm ứng HĐ Liên Danh là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị các bút toán có mã hợp đồng liên danh trùng với mã hợp đồng liên danh của đơn hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ hiển thị danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem bảng tính giá thành công việc của đơn mua hàng trên Đơn mua hàng
- Ai được chạy: job costing user, Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động dựa trên ID của đơn mua hàng hiện tại
  2. Hệ thống lọc danh sách các bản ghi có ID đơn mua hàng tương ứng
  3. Hệ thống hiển thị giao diện hành động dựa trên cấu hình của yêu cầu báo giá
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem chi tiết giá thành công việc trên Đơn mua hàng
- Ai được chạy: job costing user, Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm kiếm các bản ghi trong bảng tính giá thành có liên kết với Đơn mua hàng hiện tại.
  2. Hệ thống tìm kiếm các công việc có liên kết với Đơn mua hàng hiện tại.
  3. Hệ thống lấy danh sách bản ghi từ các công việc đã tìm thấy ở bước 2.
  4. Hệ thống mở giao diện danh sách bản tính giá thành với bộ lọc gồm các bản ghi tìm được ở bước 1 và bước 3.
  5. Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới bản ghi trong giao diện này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách bản tính giá thành; không có chứng từ nào được sinh mới; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy):  Update Prices,  Update Taxes, Advance Payment, Cancel, Capture Transaction, Create Project, Discount, Lock, Preview, Renew, Send PRO-FORMA Invoice, Send by Email, Set to Quotation, Task Deliverable, Unlock, Upsell, Void Transaction, action_open_subscription_history, action_open_subscription_logs, action_view_amendments, action_view_appendices, action_view_customer_ipc, action_view_delivery, action_view_invoice, action_view_milestone, action_view_project_ids, action_view_purchase_orders, action_view_task, action_view_timesheet.

## Công thức tính

Số tiền trước thuế
*   Công thức: Tổng giá trị của các dòng sản phẩm trong đơn hàng (không bao gồm loại hiển thị).
*   Cách tính: Hệ thống tính toán dựa trên cấu hình phương thức tính thuế của công ty. Nếu chọn "Tính tròn toàn cầu", hệ thống tính toán dựa trên kết quả từ bảng thuế. Nếu không, hệ thống lấy tổng giá trị của các dòng sản phẩm.
*   Làm tròn: Chưa xác định [?].

Thuế
*   Công thức: Tổng tiền thuế của các dòng sản phẩm trong đơn hàng.
*   Cách tính: Hệ thống tính toán dựa trên cấu hình phương thức tính thuế của công ty. Nếu chọn "Tính tròn toàn cầu", hệ thống tính toán dựa trên kết quả từ bảng thuế. Nếu không, hệ thống lấy tổng giá trị thuế của các dòng sản phẩm.
*   Làm tròn: Chưa xác định [?].

Tổng
*   Công thức: Số tiền trước thuế + Thuế.
*   Cách tính: Hệ thống tính toán dựa trên cấu hình phương thức tính thuế của công ty. Nếu chọn "Tính tròn toàn cầu", hệ thống tính toán dựa trên kết quả từ bảng thuế. Nếu không, hệ thống lấy tổng giá trị của các dòng sản phẩm (bao gồm cả thuế).
*   Làm tròn: Chưa xác định [?].

Số tiền hóa đơn đã thanh toán
*   Công thức: Tổng (Số tiền đã thanh toán của các dòng trong Chi tiết đơn hàng).
*   Cách tính: Hệ thống cộng dồn giá trị từ các dòng sản phẩm đã được thanh toán.

Số tiền còn lại
*   Công thức: Tổng - Số tiền hóa đơn đã thanh toán.
*   Cách tính: Hệ thống lấy tổng giá trị đơn hàng trừ đi số tiền đã thanh toán.

Tổng tiền Cần Thanh toán
*   Công thức: Hệ thống gọi hàm tính toán dựa trên Trạng thái, Tổng và Chi tiết đơn hàng.
*   Cách tính: Chưa xác định [?].

Nhật ký đơn bán thực tế
*   Công thức: Tổng (Số tiền của các dòng trong Nhật ký MRR).
*   Cách tính: Nếu đơn hàng có liên kết với Đơn thuê bao, hệ thống lấy dữ liệu từ Nhật ký MRR của Đơn thuê bao đó. Nếu không, hệ thống lấy dữ liệu từ Nhật ký MRR của chính đơn hàng đó.

Số lượng sửa đổi (Amendment Count)
*   Công thức: Số lượng các bản sửa đổi có trạng thái là "Đã xác nhận".
*   Cách tính: Hệ thống đếm số lượng bản ghi trong danh sách các bản sửa đổi có trạng thái xác nhận.

Số lượng phụ lục (Appendices Count)
*   Công thức: Số lượng bản ghi trong bảng thay đổi đơn hàng xây dựng có liên quan đến đơn hàng này.
*   Cách tính: Hệ thống tìm kiếm và đếm số lượng bản ghi có ID gốc trùng với ID của đơn hàng.

Phiên bản hiện tại (Current Version)
*   Công thức: Giá trị lớn nhất của Số hiệu phiên bản trong các bản sửa đổi đã xác nhận.
*   Cách tính: Hệ thống tìm các bản sửa đổi có trạng thái xác nhận và lấy số hiệu phiên bản cao nhất. Nếu không có bản sửa đổi nào, giá trị mặc định là 0.

Kiểm tra loại sản phẩm tùy chỉnh (Custom Product Type Check)
*   Công thức: Trạng thái kiểm tra dựa trên loại sản phẩm trong đơn hàng.
*   Cách tính: Hệ thống kiểm tra xem có dòng sản phẩm nào không phải là "Dịch vụ" hay không. Nếu có, giá trị là True và hiển thị cảnh báo. Nếu tất cả đều là "Dịch vụ", giá trị là False.

Ngày đóng
*   Công thức: Ngày nhỏ nhất trong các ngày cần so sánh.
*   Cách tính: Áp dụng khi đơn hàng là Đơn thuê bao và có trạng thái là "Bán". Hệ thống so sánh các ngày sau: Ngày kết thúc thuê bao, Ngày đến hạn thanh toán của đơn hàng, và Ngày đến hạn thanh toán của các đơn hàng con. Ngày đóng là ngày sớm nhất trong danh sách này.

Ví dụ minh họa
*   Ví dụ 1: Đơn hàng có 2 sản phẩm, mỗi sản phẩm có giá 100.000. Tổng tiền trước giảm giá là 200.000. [Test]
*   Ví dụ 2: Đơn hàng có 1 sản phẩm dịch vụ với số lượng 2, đơn giá 100. Tổng tiền là 200. Khi mới tạo, Số tiền hóa đơn đã thanh toán là 0 và Số tiền còn lại là 200. [Test]

## Wizard

Mở từ nút Send by Email.

Cần chọn bản ghi Đơn mua hàng trước khi mở.

Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
- Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Thông báo chính: Giá trị mặc định chưa xác định [?].
- Sử dụng mẫu: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ.
- Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Bố cục email thông báo: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
- Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lữu).
- Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lữu).
- Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
- Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
- Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lữu).
- Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
- ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lữu).
- Miền hiệu lực: Giá trị mặc định chưa xác định [?].
- Người phụ trách: Giá trị mặc định chưa xác định [?].
- Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu).
- Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu).
- Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo báo chính, Miền hiệu lực (có lữu).
- Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lữu).
- Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu).
- Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lữu).
- Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
- Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lữu).
- Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lữu).

Kết quả:
- Nút Send: Hiển thị khi Là một nhật ký.
- Nút Log: Hiển thị khi không Là một nhật ký.
- Nút Save Template: Hiển thị theo điều kiện trên màn hình, cập nhật trường Tiêu đề.
- Nút Save: Luôn hiển thị, cập nhật trường Tệp đính kèm.
- Nút Cancel: Luôn hiển thị, cập nhật trường Tiêu đề.

Có thể hủy được.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Khách hàng | "The customer must be equal to the blanket order lines customer" | [?] |
| Lưu thay đổi Is Customer Contract | "Subcontract products cannot be used on commercial sales orders." | [?] |
| Lưu | "You cannot delete Sale Contracts that are not in Draft state." | [?] |
| Bấm nút Confirm | "Cannot confirm order %s as one of the lines refers to a blanket order that has no remaining quantity." | [?] |
| Bấm nút Create Invoice from Deliveries | "Invoices can only be created from confirmed sales orders." | [?] |
| Bấm nút Create Invoices from Deliveries | "Invoices can only be created from confirmed sales orders." | [?] |
| Bấm nút Create Job Cost Sheet | "Job Cost Sheet already created for this Sale Order." | [?] |
| Bấm nút Create Amendment | "You can only create an amendment for a confirmed Sale Order." | [?] |
| Lưu thay đổi Công ty, Chi tiết đơn hàng | "Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from other companies (%(bad_products)s)." | [?] |
| Lưu thay đổi Tỷ lệ thanh toán trước | "Prepayment percentage must be a valid percentage." | [?] |
| Lưu | "You can not delete a sent quotation or a confirmed sales order. You must first cancel it." | [?] |
| Lưu thay đổi Công ty, Chi tiết sản phẩm tuỳ chọn | "Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from other companies (%(bad_products)s)." | [?] |
| Bấm nút Confirm | "The following orders are not in a state requiring confirmation: %s" | [?] |
| Bấm nút Cancel | "You cannot cancel a locked order. Please unlock it first." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A confirmed sales order requires a confirmation date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã đơn hàng | Luôn khóa trên một số màn hình | Khóa |
| Công ty | Luôn khóa trên một số màn hình | Khóa |
| Khách hàng | Draft, Sent | Cho phép |
| Trạng thái | - | Không sửa tay |
| Ngày giao hàng | Cancel, Đã khoá, [cancel, done] | Khóa |
| Ngày đặt hàng | [cancel, sale] | Khóa |
| Mã thanh toán | Luôn khóa trên một số màn hình | Khóa |
| Chữ ký online | [cancel, sale] | Khóa |
| Thanh toán online | [cancel, sale] | Khóa |
| Tỷ lệ thanh toán trước | [cancel, sale] | Khóa |
| Ký bởi | Khi có Chữ ký | Khóa |
| Đã ký vào | Khi có Chữ ký | Khóa |
| Ngày hết hạn | [cancel, sale] | Khóa |
| Sổ nhật ký hoá đơn | Số lượng hoá đơn khác 0 và Trạng thái là sale | Khóa |
| Điều khoản và điều kiện | [sale, done, cancel] | Khóa |
| Địa chỉ lập hoá đơn | Cancel, Đã khoá | Khóa |
| Địa chỉ giao hàng | Cancel, Đã khoá | Khóa |
| Bảng giá | [cancel, sale] | Khóa |
| Chi tiết đơn hàng | Cancel, Đã khoá | Khóa |
| Tài khoản phân tích | Số lượng hoá đơn khác 0 và Trạng thái là sale | Khóa |
| Số tiền trước chiết khấu | Luôn khóa trên một số màn hình | Khóa |
| Tổng thuế | Luôn khóa trên một số màn hình | Khóa |
| Warning Message | - | Không sửa tay |
| Mẫu báo giá | [cancel, sale] | Khóa |
| Chi tiết sản phẩm tuỳ chọn | [cancel, sale] | Khóa |
| Chính sách vận chuyển | Không thuộc [draft, sent] | Khóa |
| Kho hàng | sale | Khóa |
| Số tiền hóa đơn đã thanh toán | Luôn khóa trên một số màn hình | Khóa |
| Số tiền còn lại | Luôn khóa trên một số màn hình | Khóa |
| Ghi chú báo giá | Khác draft | Khóa |
| Sections | Luôn khóa trên một số màn hình | Khóa |
| Sh Account Payment Ids | Luôn khóa trên một số màn hình | Khóa |
| Residual amount | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đơn mua liên công ty | - | Không sửa tay |
| Thuê bao gốc | - | Không sửa tay |
| Đơn thuê bao cha | - | Không sửa tay |
| Tự động Gia hạn | [done, cancel] | Khóa |
| Lý do đóng | Luôn khóa trên một số màn hình | Khóa |
| Ghi chú | Luôn khóa trên một số màn hình | Khóa |
| Ngày đóng | - | Không sửa tay |
| Ngày bắt đầu | Draft, Sent | Cho phép |
| Là đơn thuê bao ? | [cancel, done, sale] | Khóa |
| Chu kỳ | Là đơn gia tăng hoặc [sale, done, cancel] | Khóa |
| Số kỳ | [cancel, done, sale] | Khóa |
| Hiển thị dự án | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dự án | Không thuộc [draft, sent] | Khóa |
| Phiếu giá IPC | Luôn khóa trên một số màn hình | Khóa |
| Type | cancel | Khóa |
| Amendment | Luôn khóa trên một số màn hình | Khóa |
| Current Version | Luôn khóa trên một số màn hình | Khóa |

#### Chi tiết thêm/xóa
Hệ thống kiểm tra các điều kiện sau khi thêm hoặc sửa đổi:
*   Công ty sản phẩm: Đơn hàng không được chứa sản phẩm thuộc công ty khác với công ty của đơn hàng.
*   Tỷ lệ thanh toán trước: Phải là một tỷ lệ hợp lệ.
*   Sản phẩm tùy chọn: Đơn hàng không được chứa sản phẩm thuộc công ty khác với công ty của đơn hàng.
*   Sản phẩm thuê bao: Sản phẩm thuê bao không được sử dụng trên đơn hàng bán thương mại.

#### Xóa chứng từ
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động sau:
*   Cập nhật trạng thái Đăng ký: Chạy mỗi 1 giờ. Trạng thái hoạt động: Bật.
*   Cảnh báo trước khi đóng Đăng ký: Chạy mỗi 1 ngày. Trạng thái hoạt động: Bật.

Các tác vụ này chạy theo cấu hình khi cài [?].

#### Hành động tự động
Hệ thống hỗ trợ các hành động sau trên Đơn mua hàng:
*   Đánh dấu báo giá đã gửi: Đánh dấu trạng thái báo giá đã gửi.
*   Chia sẻ: Thực hiện chia sẻ đơn hàng.
*   Rút ngắn đường dẫn trong mô tả dòng: Thực hiện rút ngắn các đường dẫn URL trong phần mô tả của dòng sản phẩm.

#### Email thông báo
Hệ thống gửi các loại email sau đến khách hàng:
*   Báo giá: Gửi khi đơn hàng ở trạng thái dự thảo hoặc đã gửi.
*   Xác nhận đơn hàng: Gửi khi đơn hàng ở trạng thái chờ xử lý.
*   Đã thanh toán: Gửi khi đơn hàng ở trạng thái chờ xử lý.
*   Hủy đơn hàng: Gửi khi đơn hàng bị hủy.
*   Yêu cầu thanh toán Đăng ký: Gửi thông báo cần thanh toán cho gói Đăng ký.
*   Thông báo trước khi đóng Đăng ký: Gửi thông báo gói Đăng ký sắp hết hạn.
*   Thông báo khi gia hạn Đăng ký: Gửi thông báo gói Đăng ký đã được gia hạn.
*   Bán thêm (Upsell): Gửi thông báo gói Đăng ký đã được cập nhật.
*   Thông báo khi đóng Đăng ký: Gửi thông báo gói Đăng ký đã bị đóng.

#### Việc cần làm và theo dõi
Hệ thống tự động tạo các hoạt động và ghi lại lịch sử thay đổi cho các trường sau:
*   Khách hàng
*   Trạng thái
*   Bảng giá
*   Nhân viên kinh doanh
*   Đội ngũ kinh doanh
*   Số tiền trước thuế
*   Tổng
*   Là hợp đồng liên danh [?]

Hệ thống tự động tạo lịch hoạt động hoặc thông báo khi thực hiện các hành động:
*   Gửi thông báo đơn hàng.
*   Hủy đơn hàng.
*   Cập nhật thuế.
*   Cập nhật giá.
*   Tạo hóa đơn.
*   Tạo hoạt động bán thêm.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Đơn mua hàng, hệ thống tự động tạo hoặc cập nhật các chứng từ và dữ liệu liên quan sau:

Hóa đơn và Bút toán
*   Bút toán hoặc hóa đơn: Hệ thống tạo bút toán hoặc hóa đơn khi thực hiện các thao tác liên quan đến việc tạo hóa đơn từ đơn hàng.
*   Hóa đơn tạm ứng bán hàng: Hệ thống tạo hóa đơn tạm ứng bán hàng khi thực hiện các thao tác liên quan đến việc tạo hóa đơn tạm ứng.

Dữ liệu phân tích
*   Chứng từ khác: Hệ thống chuẩn bị dữ liệu cho việc tạo tài khoản phân tích.
*   Chứng từ khác: Hệ thống tạo tài khoản phân tích.

Đơn bán và Nhật ký
*   Đơn bán: Hệ thống tạo đơn bán mới.
*   Log cho MRR: Hệ thống ghi lại nhật ký cho MRR.

Chi tiết bán hàng
*   Chi tiết bán hàng: Hệ thống cập nhật thông tin cho chi tiết bán hàng.

Điều chỉnh đơn hàng
*   Chứng từ khác: Hệ thống tạo chứng từ điều chỉnh khi người dùng thực hiện hành động tạo điều chỉnh.
    *   Điều kiện: Chỉ cho phép tạo điều chỉnh khi Đơn mua hàng ở trạng thái Đã xác nhận hoặc Hoàn thành.
    *   Hành vi: Hệ thống lấy số phiên bản lớn nhất hiện tại của các điều chỉnh, cộng thêm 1 để tạo phiên bản mới và ghi nhận ngày điều chỉnh là ngày hiện tại.

> **Lưu ý:** Các bút toán Nợ/Có được ghi nhận dựa trên cấu hình của hệ thống.

Các thông tin về việc phát sinh sang kế toán, kho, dự án, lương chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Quotation / Order
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: PDF
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### PRO-FORMA Invoice
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: PDF
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### Timesheets
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: PDF
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM08] Other Material Quotation
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM06] Steel Material Quotation
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM06] Steel Material Quotation (Trading)
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

### [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF)
*   Vị trí mở: Đơn mua hàng
*   Người xem: Chưa xác định [?]
*   Tham số lọc: Chưa xác định [?]
*   Nguồn dữ liệu và điều kiện chọn dòng: Đơn mua hàng
*   Định dạng: Chưa xác định [?]
*   Khổ giấy: Chưa xác định [?]
*   In nhiều bản ghi: Chưa xác định [?]
*   Ngôn ngữ in: Chưa xác định [?]
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Portal | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | - | - |
| Show Full Accounting Features | có | có | - | - |
| User: Own Documents Only | có | có | có | - |
| Administrator | có | có | có | có |
| User | có | có | - | - |
| Administrator | có | - | - | - |

Hệ thống phân quyền dựa trên quyền hạn của nhóm và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của các nhóm mà người dùng thuộc về. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường Công ty trên đơn hàng và quy tắc lọc dữ liệu theo công ty đang chọn. Các nhóm người dùng khác nhau sẽ thấy các nút và menu khác nhau. Một số chức năng được thực thi vượt phân quyền để đảm bảo nghiệp vụ.

Nhóm Quản lý bán hàng có quyền xem, tạo, chỉnh sửa và xóa đơn hàng. Nhóm Nhân viên bán hàng có quyền xem và chỉnh sửa đơn hàng cá nhân hoặc đơn hàng không có người phụ trách. Khách hàng trên cổng thông tin chỉ có quyền xem và xóa đơn hàng cá nhân của họ.

> **Lưu ý:** Các quyền cụ thể của từng vai trò khác ngoài các nhóm trên chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết đơn hàng | Danh sách dòng con của chứng từ | Chi tiết bán hàng |
| Chi tiết sản phẩm tuỳ chọn | Danh sách dòng con của chứng từ | Tùy chọn bán |
| Lệnh chuyển hàng | Danh sách dòng con của chứng từ | Lệnh chuyển hàng |
| Ghi chú báo giá | Danh sách dòng con của chứng từ | - |
| Sections | Danh sách dòng con của chứng từ | Chi tiết bán hàng |
| Additional Detail ID | Danh sách dòng con của chứng từ | - |
| Chi phí | Danh sách dòng con của chứng từ | Chi phí |
| Sh Account Payment Ids | Danh sách dòng con của chứng từ | thanh toán |
| Original Subscription Child | Danh sách dòng con của chứng từ | Đơn mua hàng |
| Thuê bao con | Danh sách dòng con của chứng từ | Đơn mua hàng |
| Nhật ký MRR | Danh sách dòng con của chứng từ | Log cho MRR |
| Nhật ký đơn bán thực tế | Danh sách dòng con của chứng từ | Log cho MRR |
| Các khoản giữ lại | Danh sách dòng con của chứng từ | - |
| Phiếu giá IPC | Danh sách dòng con của chứng từ | Phiếu giá (IPC) |
| Advance Tracking | Danh sách dòng con của chứng từ | - |
| Contract Details | Danh sách dòng con của chứng từ | - |
| Kế hoạch S-Curve | Danh sách dòng con của chứng từ | Kế hoạch sản lượng thanh toán |
| Amendment | Danh sách dòng con của chứng từ | - |
| Phiếu tạm ứng hợp đồng liên danh | Danh sách dòng con của chứng từ | Bút toán |
| Sale Aggregated Tax Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-BH-001 | Hệ thống sử dụng tham chiếu cứng đến giao diện đơn đặt hàng đăng ký gói dịch vụ để mở cửa sổ hiển thị sau khi thực hiện hành động làm mới đơn hàng. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cần thiết để điều hướng người dùng đến đúng giao diện sau khi thực hiện hành động làm mới. |
| HT-BH-002 | Hệ thống mở cửa sổ đơn hàng đăng ký khi thực hiện hành động nâng cấp đơn hàng. Hệ thống tự động chuẩn bị giá trị mặc định cho các trường thông tin trên đơn hàng đăng ký khi thực hiện hành động lặp lại. | Việc sử dụng tham chiếu cứng đến giao diện đơn hàng đăng ký xác định hành vi mở đúng giao diện và gán giá trị mặc định chính xác. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_order.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ban_hang/sale_order.md](../../_tech/ban_hang/sale_order.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
