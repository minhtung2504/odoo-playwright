---
title: Dự toán chi phí - PAKD
linh_vuc: Dự án & Thi công
loai: chung_tu
model: job.costing
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Dự toán chi phí - PAKD

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dự toán chi phí
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Draft -> Đã xác nhận -> Approved -> Hoàn tất (tất toán) / Canceled
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Done, Cancel, Reset to Draft, Create Invoice, Create PR, Update Quotation, Create Revision, Update Cost/Unit, unlink_job_cost_line
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dự toán chi phí - PAKD: Làm thế nào để chuyển trạng thái từ Đã xác nhận sang Đã phê duyệt?
Cách hỏi khác: Cách phê duyệt dự toán; Làm sao để duyệt bản đã xác nhận?
Nhấn nút Approve trên chứng từ ở trạng thái Đã xác nhận. Hệ thống sẽ chuyển trạng thái sang Đã phê duyệt.
Xem mục Phê duyệt.

#### Dự toán chi phí - PAKD: Làm thế nào để hoàn tất (tất toán) một bản dự toán đã phê duyệt?
Cách hỏi khác: Cách tất toán dự toán; Làm sao để đóng bản đã phê duyệt?
Nhấn nút Done trên chứng từ ở trạng thái Đã phê duyệt. Hệ thống sẽ cập nhật Closed Date và chuyển trạng thái sang Hoàn tất (tất toán).
Xem mục Hoàn tất.

#### Dự toán chi phí - PAKD: Làm thế nào để hủy một bản dự toán?
Cách hỏi khác: Cách hủy dự toán; Làm sao để hủy bản dự thảo hoặc bản đã phê duyệt?
Nhấn nút Cancel trên chứng từ ở trạng thái Dự thảo, Đã xác nhận hoặc Đã phê duyệt. Hệ thống sẽ chuyển trạng thái sang Đã hủy.
Xem mục Hủy.

#### Dự toán chi phí - PAKD: Làm thế nào để đưa bản dự toán đã hủy về lại trạng thái Dự thảo?
Cách hỏi khác: Cách khôi phục bản đã hủy; Làm sao để Reset bản đã hủy?
Nhấn nút Reset to Draft trên chứng từ ở trạng thái Đã hủy. Hệ thống sẽ chuyển trạng thái về Dự thảo.
Xem mục Reset to Draft.

#### Dự toán chi phí - PAKD: Tại sao không thể sửa tên hoặc mô tả khi bản dự toán đã ở trạng thái Đã xác nhận?
Cách hỏi khác: Tại sao bị khóa sửa thông tin khi đã xác nhận?; Tại sao không sửa được tên khi đã phê duyệt?
Hệ thống khóa các trường Name, Job Cost Details, Mô tả, Dự án, Direct Materials, Direct Labours, Direct Overheads, Khách hàng, Job Order, Sale Reference, Labour Qty Option, Customer Invoice Billable Method, Project Team, Tags, Loại hình dịch vụ và Mẫu bản in PAKD khi chứng từ ở trạng thái Đã xác nhận, Approved, Hoàn tất (tất toán) hoặc Canceled.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Làm thế nào để tạo bản sửa đổi cho dự toán chi phí?
Cách hỏi khác: Cách tạo phiên bản mới; Làm sao để tạo Revision?
Nhấn nút Create Revision trên chứng từ ở trạng thái Next Revision. Hệ thống yêu cầu xác nhận Are you sure you want to create a revision for this job cost sheet? trước khi cập nhật Next Revision và Number.
Xem mục Tạo bản sửa đổi.

#### Dự toán chi phí - PAKD: Tại sao không thể tạo hóa đơn khi bản dự toán đang ở trạng thái Đã phê duyệt?
Cách hỏi khác: Tại sao không tạo được hóa đơn khi đã phê duyệt?; Tại sao nút Create Invoice không hoạt động?
Hệ thống chỉ cho phép tạo hóa đơn khi chọn chứng từ ở trạng thái không phải Đã xác nhận, Đã phê duyệt hoặc Hoàn tất (tất toán).
Xem mục Tạo hóa đơn.

#### Dự toán chi phí - PAKD: Khi nào được sửa tên Dự toán chi phí?
Cách hỏi khác: Khi nào được sửa tên?; Trạng thái Draft cho phép sửa. Các trạng thái Đã xác nhận, Đã phê duyệt, Hoàn tất (tất toán) và Đã hủy đều bị khóa.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Khi nào được xóa chứng từ?
Cách hỏi khác: Khi nào được xóa chứng từ?; Cho phép xóa chứng từ khi chứng từ ở trạng thái Draft hoặc Canceled.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Khi nào được sửa các trường chi phí trực tiếp?
Cách hỏi khác: Khi nào được sửa Direct Materials, Direct Labours, Direct Overheads?; Trạng thái Draft cho phép sửa. Các trạng thái Đã xác nhận, Đã phê duyệt, Hoàn tất (tất toán) và Đã hủy đều bị khóa.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Khi nào được sửa thông tin khách hàng?
Cách hỏi khác: Khi nào được sửa Khách hàng?; Trạng thái Draft cho phép sửa. Các trạng thái Đã xác nhận, Đã phê duyệt, Hoàn tất (tất toán) và Đã hủy đều bị khóa.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Số báo cáo Job Costing lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo Job Costing là gì?; Chưa xác định [?].
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Jobs ‣ Job Costs ‣ Job Cost Sheets.

Các danh mục cần khai báo trước:
- Người tạo
- Đơn vị tiền tệ
- Công ty
- Dự án
- Tài khoản phân tích
- Khách hàng
- Đơn hàng công việc
- Dự toán chi phí gốc
- Bản sửa đổi kế tiếp
- Bản sửa đổi trước đó
- Kế hoạch phân tích
- Nhóm dự án
- Đơn hàng bán
- Đính kèm chính
- Bộ phận

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy tắc từ tiền tố COST-SHEET/ với độ dài 5 ký tự.

Các trường bắt buộc nhập:
- Tên
- Khách hàng
- Phương thức lập hóa đơn khách hàng

## Quy trình

Draft -> Đã xác nhận -> Approved -> Hoàn tất (tất toán) / Canceled

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Draft | Đã xác nhận | Confirm | - | - |
| Đã xác nhận | Approved | Approve | - | - |
| Approved | Hoàn tất (tất toán) | Done | - | - |
| Draft | Canceled | Cancel | - | - |
| Canceled | Draft | Reset to Draft | - | - |
| Draft | Canceled | Cancel | - | - |
| Approved | Canceled | Cancel | - | - |
| Đã xác nhận | Canceled | Cancel | - | - |
| Approved | Canceled | Cancel | - | - |

## Hướng dẫn thao tác

1. Truy cập menu Job Cost Sheets.
2. Chọn tạo mới để bắt đầu lập Dự toán chi phí.
3. Nhập các thông tin bắt buộc gồm Name, Khách hàng và Customer Invoice Billable Method.
4. Hệ thống tự động cấp số chứng từ theo định dạng COST-SHEET/.
5. Nhấn Confirm để chuyển trạng thái sang Đã xác nhận.

### Xác nhận
1. Chọn chứng từ ở trạng thái Dự thảo.
2. Nhấn Confirm.
3. Hệ thống chuyển trạng thái sang Đã xác nhận.

### Phê duyệt
1. Chọn chứng từ ở trạng thái Đã xác nhận.
2. Nhấn Approve.
3. Hệ thống chuyển trạng thái sang Đã phê duyệt.

### Hoàn tất
1. Chọn chứng từ ở trạng thái Đã phê duyệt.
2. Nhấn Done.
3. Hệ thống cập nhật Closed Date và chuyển trạng thái sang Hoàn tất (tất toán).

### Hủy
1. Chọn chứng từ ở trạng thái Dự thảo, Đã xác nhận hoặc Đã phê duyệt.
2. Nhấn Cancel.
3. Hệ thống chuyển trạng thái sang Đã hủy.

### Reset to Draft
1. Chọn chứng từ ở trạng thái Đã hủy.
2. Nhấn Reset to Draft.
3. Hệ thống chuyển trạng thái về Dự thảo.

### Tạo hóa đơn
1. Chọn chứng từ ở trạng thái không phải Đã xác nhận, Đã phê duyệt hoặc Hoàn tất (tất toán).
2. Nhấn Create Invoice.
3. Hệ thống thực hiện tạo hóa đơn.

### Tạo yêu cầu mua hàng
1. Chọn chứng từ ở trạng thái khác Dự thảo.
2. Nhấn Create PR.
3. Hệ thống thực hiện tạo yêu cầu mua hàng.

### Cập nhật báo giá
1. Chọn chứng từ ở trạng thái khác Đã phê duyệt.
2. Nhấn Update Quotation.
3. Hệ thống yêu cầu xác nhận Update Sale Price? trước khi thực hiện.

### Tạo bản sửa đổi
1. Chọn chứng từ ở trạng thái Next Revision.
2. Nhấn Create Revision.
3. Hệ thống yêu cầu xác nhận Are you sure you want to create a revision for this job cost sheet? trước khi cập nhật Next Revision và Number.

### Xem các thông tin liên quan
* Xem đơn hàng: Nhấn action_view_purchase_orders khi số đơn hàng bằng 0.
* Xem hợp đồng nhà thầu: Nhấn action_view_subcontractor_contracts khi số hợp đồng nhà thầu bằng 0.
* Xem hóa đơn: Nhấn Open Invoices khi số hóa đơn bằng 0.
* Xem yêu cầu mua hàng: Nhấn Purchase Requisition.
* Xem đơn hàng: Nhấn Job Order.
* Xem thông tin yêu cầu: Nhấn Request Informations.
* Xem các dòng ngân sách: Nhấn Budget Lines hoặc Budgets.
* Xem ước tính công việc: Nhấn Job Estimations.
* Xem các vấn đề: Nhấn Issues.
* Xem sự kiện chi phí công việc: Nhấn show_jobcost_event.
* Xem dòng đơn hàng mua: Nhấn View Purchase Order Line.
* Xem dòng bảng chấm công nhân sự: Nhấn View HR Timesheet Line.
* Xem dòng hóa đơn nhà cung cấp: Nhấn action_view_vendor_bill_line.
* Xem dòng bảng chi phí công việc: Nhấn View Job Cost Sheet Lines.
* Xem hóa đơn: Nhấn View Invoice.
* Xem các tệp đính kèm: Nhấn attachment_tree_view.
* Xem kiểm tra: Nhấn Inspection.
* Xem yêu cầu: Nhấn show_requisition.
* Xem báo cáo tổng hợp chi phí công việc: Nhấn Generate Job Cost Summary.

### Điều chỉnh và xóa
* Cập nhật chi phí trên đơn vị: Nhấn Update Cost/Unit.
* Xem đơn hàng bán: Nhấn Sale Order khi không có Has Sale Order.
* Xóa dòng chi phí công việc: Nhấn unlink_job_cost_line theo điều kiện trên màn hình. Hệ thống yêu cầu xác nhận Are you sure you want to delete this line? trước khi thực hiện.

> **Lưu ý:** Các chức năng như **Previous Revision** và **Next Revision** hiện chưa xác định [?] hành vi cụ thể do điều kiện hiển thị không khớp với trạng thái hiện tại.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo phiên bản dự toán mới
Kịch bản này mô tả quy trình tạo phiên bản mới cho Dự toán chi phí - PAKD khi cần cập nhật thông tin từ trạng thái Draft.

1. Người dùng tạo Dự toán chi phí - PAKD mới ở trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
4. Người dùng nhấn nút Create Revision để tạo phiên bản mới.
   - Hệ thống xác định số lượng phiên bản hiện có của dự toán chi phí gốc.
   - Hệ thống tính toán số phiên bản mới bằng cách cộng 1 vào số lượng hiện tại.
   - Hệ thống sao chép bản ghi hiện tại để tạo phiên bản mới với các thông tin: Liên kết với dự toán chi phí gốc, Số phiên bản mới, Liên kết với phiên bản trước đó.
   - Hệ thống tạo số mới cho phiên bản mới theo định dạng: [Số của dự toán gốc]-REV[Số phiên bản mới].
   - Hệ thống cập nhật ID phiên bản tiếp theo vào bản ghi hiện tại.
   - Hệ thống mở bản ghi phiên bản mới trên giao diện ở trạng thái Draft.
   - Hệ thống tự động cập nhật Số phiên bản mới dựa trên số lượng bản ghi hiện có của dự toán chi phí gốc.
   - Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.
5. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
6. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
7. Người dùng nhấn nút Done để hoàn tất dự toán.
   - Hệ thống cập nhật trạng thái thành Hoàn tất (tất toán).
   - Hệ thống tự động cập nhật Ngày hoàn tất là ngày hiện tại.
   - Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

### Kịch bản hủy dự toán và đưa về bản nháp
Kịch bản này mô tả quy trình hủy một dự toán đã được phê duyệt và đưa trở lại trạng thái Draft để chỉnh sửa.

1. Người dùng tạo Dự toán chi phí - PAKD ở trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
4. Người dùng nhấn nút Cancel để chuyển trạng thái sang Canceled.
5. Người dùng nhấn nút Reset to Draft để đưa dự toán trở lại trạng thái Draft.
   - Hệ thống chuyển trạng thái của Dự toán chi phí - PAKD về Draft.
   - Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.
6. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
7. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
8. Người dùng nhấn nút Done để hoàn tất dự toán.
   - Hệ thống cập nhật trạng thái thành Hoàn tất (tất toán).
   - Hệ thống tự động cập nhật Ngày hoàn tất là ngày hiện tại.
   - Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Các bước thực hiện nút Create Revision, Reset to Draft và Done đều không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (83 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Number | Number | - | Tùy chỉnh Xboss |
| Name | Name | - | Tùy chỉnh Xboss |
| Job Cost Details | Job Cost Details | - | Tùy chỉnh Xboss |
| Created By | Created By | - | Tùy chỉnh Xboss |
| Mô tả | Description | - | Tùy chỉnh Xboss |
| Currency | Currency | - | Tùy chỉnh Xboss |
| Company | Company | - | Tùy chỉnh Xboss |
| Dự án | Project | - | Tùy chỉnh Xboss |
| Analytic Account | Analytic Account | - | Tùy chỉnh Xboss |
| Contract Date | Contract Date | - | Tùy chỉnh Xboss |
| Create Date | Create Date | - | Tùy chỉnh Xboss |
| Closed Date | Closed Date | - | Tùy chỉnh Xboss |
| Total Material Cost | Total Material Cost | - | Tùy chỉnh Xboss |
| Total Labour Cost | Total Labour Cost | - | Tùy chỉnh Xboss |
| Total Overhead Cost | Total Overhead Cost | - | Tùy chỉnh Xboss |
| Total Cost | Total Cost | - | Tùy chỉnh Xboss |
| Direct Materials | Direct Materials | - | Tùy chỉnh Xboss |
| Direct Labours | Direct Labours | - | Tùy chỉnh Xboss |
| Direct Overheads | Direct Overheads | - | Tùy chỉnh Xboss |
| Khách hàng | Customer | - | Tùy chỉnh Xboss |
| State | State | - | Tùy chỉnh Xboss |
| Job Order | Job Order | - | Tùy chỉnh Xboss |
| Sale Reference | Sale Reference | - | Tùy chỉnh Xboss |
| Purchase Order Line Count | Purchase Order Line Count | - | Tùy chỉnh Xboss |
| Job Costsheet Line Count | Job Costsheet Line Count | - | Tùy chỉnh Xboss |
| Purchase Order Line Ids | Purchase Order Line Ids | - | Tùy chỉnh Xboss |
| Timesheet Line Count | Timesheet Line Count | - | Tùy chỉnh Xboss |
| Timesheet Line Ids | Timesheet Line Ids | - | Tùy chỉnh Xboss |
| Account Invoice Line Count | Account Invoice Line Count | - | Tùy chỉnh Xboss |
| Account Invoice Line Ids | Account Invoice Line Ids | - | Tùy chỉnh Xboss |
| Number of documents attached | Number of documents attached | - | Tùy chỉnh Xboss |
| count | count | - | Tùy chỉnh Xboss |
| Material Purchase Requisition | Material Purchase Requisition | - | Tùy chỉnh Xboss |
| Labour Qty Option | Labour Qty Option | - | Tùy chỉnh Xboss |
| Invoice Ids | Invoice Ids | - | Tùy chỉnh Xboss |
| Invoice Count | Invoice Count | - | Tùy chỉnh Xboss |
| Customer Invoice Billable Method | Customer Invoice Billable Method | - | Tùy chỉnh Xboss |
| Original Job Cost Sheet | Original Job Cost Sheet | - | Tùy chỉnh Xboss |
| Revision Number | Revision Number | - | Tùy chỉnh Xboss |
| Next Revision | Next Revision | - | Tùy chỉnh Xboss |
| Previous Revision | Previous Revision | Chọn phiên bản dự toán chi phí trước đó. | Tùy chỉnh Xboss |
| Event Count | Event Count | Số lần thay đổi hoặc sự kiện liên quan. | Tùy chỉnh Xboss |
| Project for Budget | Project for Budget | - | Tùy chỉnh Xboss |
| Budgets | Budgets | Danh sách các ngân sách liên quan. | Tùy chỉnh Xboss |
| Analytic Plan | Analytic Plan | Chọn kế hoạch phân tích. | Tùy chỉnh Xboss |
| Estimations | Estimations | - | Tùy chỉnh Xboss |
| Project Team | Project Team | Chọn nhóm dự án. | Tùy chỉnh Xboss |
| Tags | Tags | - | Tùy chỉnh Xboss |
| Allow Validation Percentage | Allow Validation Percentage | - | Tùy chỉnh Xboss |
| Sale Order | Sale Order | Liên kết với đơn bán hàng. | Tùy chỉnh Xboss |
| Has Sale Order | Has Sale Order | Xác nhận đơn bán hàng có tồn tại. | Tùy chỉnh Xboss |
| Job Order | Job Order | - | Tùy chỉnh Xboss |
| All Job Cost Lines | All Job Cost Lines | - | Tùy chỉnh Xboss |
| Total Planned Revenue | Total Planned Revenue | Tổng doanh thu dự kiến. | Tùy chỉnh Xboss |
| Total Actual Revenue | Total Actual Revenue | Tổng doanh thu thực tế. | Tùy chỉnh Xboss |
| Planned P&L (%) | Planned P&L (%) | Tỷ lệ phần trăm lợi nhuận dự kiến. | Tùy chỉnh Xboss |
| Planned P&L Amount | Planned P&L Amount | Số tiền lợi nhuận dự kiến. | Tùy chỉnh Xboss |
| Actual P&L (%) | Actual P&L (%) | Tỷ lệ phần trăm lợi nhuận thực tế. | Tùy chỉnh Xboss |
| Actual P&L Amount | Actual P&L Amount | Số tiền lợi nhuận thực tế. | Tùy chỉnh Xboss |
| Total Actual Cost | Total Actual Cost | - | Tùy chỉnh Xboss |
| Sections | Sections | Danh sách các phần chi phí. | Tùy chỉnh Xboss |
| Sections | Sections | Danh sách các phần nhân công. | Tùy chỉnh Xboss |
| Sections | Sections | Danh sách các phần chi phí chung. | Tùy chỉnh Xboss |
| Job Cost Summaries | Job Cost Summaries | Danh sách các bản tóm tắt chi phí. | Tùy chỉnh Xboss |
| Job Cost Summary Sections | Job Cost Summary Sections | Danh sách các phần tóm tắt chi phí. | Tùy chỉnh Xboss |
| Loại hình dịch vụ | Business Type | Chọn loại hình dịch vụ. | Tùy chỉnh Xboss |
| Ghi chú tổng dư nợ | Notes on Total Receivable Debt | Ghi chú tổng dư nợ. | Tùy chỉnh Xboss |
| Ghi chú nợ quá hạn | Notes on Overdue Debt | Ghi chú nợ quá hạn. | Tùy chỉnh Xboss |
| Ghi chú nợ trong hạn | Notes on Current Debt | Ghi chú nợ trong hạn. | Tùy chỉnh Xboss |
| Ghi chú hạn mức công nợ | Notes on Credit Limit | Ghi chú hạn mức công nợ. | Tùy chỉnh Xboss |
| Tổng dư nợ | Total Receivable Debt | Tổng số tiền nợ phải thu. | Tùy chỉnh Xboss |
| Nợ quá hạn | Overdue Debt | Số tiền nợ quá hạn. | Tùy chỉnh Xboss |
| Nợ trong hạn | Current Debt | Số tiền nợ trong hạn. | Tùy chỉnh Xboss |
| Hạn mức công nợ | Credit Limit | Số tiền hạn mức công nợ. | Tùy chỉnh Xboss |
| Mẫu bản in PAKD | Template Report for Job Costing | Chọn mẫu bản in PAKD. | Tùy chỉnh Xboss |
| Main Attachment | Main Attachment | Chọn tệp đính kèm chính. | Tùy chỉnh Xboss |
| Log Workflow Trans Ids | Log Workflow Trans Ids | - | Tùy chỉnh Xboss |
| Display Manufacturer | Display Manufacturer | Hiển thị nhà sản xuất. | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị đo lường phụ. | Tùy chỉnh Xboss |
| Department Id | Department Id | Chọn phòng ban. | Tùy chỉnh Xboss |
| Số hóa đơn | Account Invoice Count | Số lượng hóa đơn đã phát hành. | Tùy chỉnh Xboss |
| Số đơn hàng | Purchase Order Count | Số lượng đơn hàng mua vào. | Tùy chỉnh Xboss |
| Số hợp đồng nhà thầu | Subcontractor Contract Count | Số lượng hợp đồng nhà thầu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Number | Hệ thống điền | mặc định New; gán thêm khi lưu mới | - | Không sửa tay |
| Name | Người dùng nhập | mặc định New | Luôn bắt buộc | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Job Cost Details | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Created By | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Mô tả | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Currency | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Company | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Dự án | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Analytic Account | Người dùng nhập | - | - | Luôn sửa được |
| Contract Date | Người dùng nhập | - | - | Luôn sửa được |
| Create Date | Hệ thống điền | mặc định fields.Date.today | - | Không sửa tay |
| Closed Date | Hệ thống điền | - | - | Không sửa tay |
| Total Material Cost | Tự tính | tự tính từ Direct Materials (có lưu) | - | Luôn sửa được |
| Total Labour Cost | Tự tính | tự tính từ Direct Labours, Direct Labours, Labour Qty Option (có lưu) | - | Luôn sửa được |
| Total Overhead Cost | Tự tính | tự tính từ Direct Overheads (có lưu) | - | Luôn sửa được |
| Total Cost | Tự tính | tự tính từ Total Material Cost, Total Labour Cost, Total Overhead Cost (có lưu) | - | Luôn sửa được |
| Direct Materials | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi State là Canceled hoặc State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Direct Labours | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi State là Canceled hoặc State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Direct Overheads | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi State là Canceled hoặc State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Khách hàng | Người dùng nhập | điền khi đổi Dự án | Luôn bắt buộc | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| State | Người dùng nhập | mặc định Draft | - | Luôn sửa được |
| Job Order | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Sale Reference | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Purchase Order Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Job Costsheet Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Purchase Order Line Ids | Người dùng nhập | - | - | Luôn sửa được |
| Timesheet Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Timesheet Line Ids | Người dùng nhập | - | - | Luôn sửa được |
| Account Invoice Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Account Invoice Line Ids | Người dùng nhập | - | - | Luôn sửa được |
| Number of documents attached | Tự tính | tự tính | - | Luôn sửa được |
| count | Tự tính | tự tính từ Material Purchase Requisition (có lưu) | - | Luôn sửa được |
| Material Purchase Requisition | Người dùng nhập | - | - | Luôn sửa được |
| Labour Qty Option | Người dùng nhập | mặc định Generic | - | Khóa khi State khác Draft |
| Invoice Ids | Người dùng nhập | - | - | Luôn sửa được |
| Invoice Count | Tự tính | tự tính | - | Luôn sửa được |
| Customer Invoice Billable Method | Người dùng nhập | mặc định Based On Actual Vendor Bill Qty | Luôn bắt buộc | Khóa khi State thuộc (Approved, Hoàn tất (tất toán), Canceled) |
| Original Job Cost Sheet | Người dùng nhập | - | - | Luôn sửa được |
| Revision Number | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Next Revision | Hệ thống điền | - | - | Không sửa tay |
| Previous Revision | Hệ thống điền | - | - | Không sửa tay |
| Event Count | Tự tính | mặc định 0; tự tính | - | Luôn sửa được |
| Project for Budget | Hệ thống điền | mặc định Based on Cost Sheet | - | Không sửa tay |
| Budgets | Hệ thống điền | - | - | Không sửa tay |
| Analytic Plan | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Estimations | Người dùng nhập | - | - | Luôn sửa được |
| Project Team | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Tags | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Allow Validation Percentage | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Sale Order | Người dùng nhập | - | - | Luôn sửa được |
| Has Sale Order | Tự tính | tự tính từ Name | - | Luôn sửa được |
| Job Order | Người dùng nhập | - | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| All Job Cost Lines | Người dùng nhập | - | - | Luôn sửa được |
| Total Planned Revenue | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Total Actual Revenue | Tự tính | tự tính từ All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Planned P&L (%) | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Planned P&L Amount | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Actual P&L (%) | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Actual P&L Amount | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Total Actual Cost | Tự tính | tự tính từ All Job Cost Lines, Total Cost, Total Actual Revenue, All Job Cost Lines (có lưu) | - | Luôn sửa được |
| Sections | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Sections | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Sections | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Job Cost Summaries | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Job Cost Summary Sections | Tự tính | tự tính từ Job Cost Summaries, Loại hình dịch vụ | - | Khóa khi luôn khóa trên một số màn hình |
| Loại hình dịch vụ | Người dùng nhập | mặc định Xây lắp | - | Khóa khi State thuộc [Approved, Hoàn tất (tất toán), Canceled] |
| Ghi chú tổng dư nợ | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú nợ quá hạn | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú nợ trong hạn | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú hạn mức công nợ | Người dùng nhập | - | - | Luôn sửa được |
| Tổng dư nợ | Người dùng nhập | - | - | Luôn sửa được |
| Nợ quá hạn | Người dùng nhập | - | - | Luôn sửa được |
| Nợ trong hạn | Người dùng nhập | - | - | Luôn sửa được |
| Hạn mức công nợ | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu bản in PAKD | Người dùng nhập | mặc định PAKD Vật tư khác | Khi Loại hình dịch vụ là Thương mại và State là Draft | Khóa khi State khác Draft |
| Main Attachment | Người dùng nhập | - | - | Luôn sửa được |
| Log Workflow Trans Ids | Tự tính | tự tính | - | Luôn sửa được |
| Display Manufacturer | Tự tính | tự tính từ Direct Materials | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Direct Materials | - | Luôn sửa được |
| Department Id | Người dùng nhập | - | - | Luôn sửa được |
| Số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Số đơn hàng | Tự tính | tự tính | - | Luôn sửa được |
| Số hợp đồng nhà thầu | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Nháp |
| Đã xác nhận | Đã xác nhận |
| Approved | Đã phê duyệt |
| Hoàn tất (tất toán) | Hoàn tất (tất toán) |
| Canceled | Đã hủy |

Giá trị của Labour Qty Option:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hourly Based | Dựa trên giờ làm việc |
| Generic | Chung |

Giá trị của Customer Invoice Billable Method:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based On Actual Purchase Qty | Dựa trên số lượng mua thực tế |
| Based On Actual Vendor Bill Qty | Dửa trên số lượng hóa đơn nhà cung cấp |
| Based On Manual Invoice | Dựa trên hóa đơn thủ công |

Giá trị của Project for Budget:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based on Cost Sheet | Dựa trên bảng giá |
| Based on Cost Lines | Dựa trên dòng chi phí |

Giá trị của Loại hình dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thương mại | Thương mại |
| Xây lắp | Xây lắp |
| Văn phòng | Văn phòng |

Giá trị của Mẫu bản in PAKD:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| PAKD Vật tư khác | PAKD Vật tư khác |
| PAKD Vật tư thép | PAKD Vật tư thép |

## Giá trị tự động điền

Lúc tạo mới:
- Number: mặc định New; gán thêm khi lưu mới
- Name: mặc định New
- Created By: mặc định tính lúc tạo mới [Code]
- Currency: mặc định tính lúc tạo mới [Code]
- Company: mặc định tính lúc tạo mới [Code]
- Create Date: mặc định fields.Date.today
- State: mặc định Draft
- Labour Qty Option: mặc định Generic
- Customer Invoice Billable Method: mặc định Based On Actual Vendor Bill Qty
- Revision Number: mặc định 0
- Event Count: mặc định 0; tự tính
- Project for Budget: mặc định Based on Cost Sheet
- Analytic Plan: mặc định tính lúc tạo mới [Code]
- Allow Validation Percentage: mặc định 0.0
- Loại hình dịch vụ: mặc định Xây lắp
- Mẫu bản in PAKD: mặc định PAKD Vật tư khác
- Dự án: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Dự án: hệ thống điền Khách hàng, Job Order

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Number (gán thêm khi lưu mới), Total Material Cost, Total Labour Cost, Total Overhead Cost, Total Cost, count, Total Planned Revenue, Total Actual Revenue, Planned P&L (%), Planned P&L Amount, Actual P&L (%), Actual P&L Amount, Total Actual Cost

Khi bấm nút:
- Reset to Draft: ghi State
- Confirm: ghi State
- Approve: ghi State
- Done: ghi Closed Date, State
- Cancel: ghi State
- Create Revision: ghi Next Revision, Number

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Reset to Draft | ẩn khi State không thuộc (Canceled) | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi State không thuộc (Draft) | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi State không thuộc (Đã xác nhận) | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi State không thuộc (Approved) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi State không thuộc (draft,confirm,approve) | - | Tùy chỉnh Xboss | có |
| action_view_purchase_order_line | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_hr_timesheet_line | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_vendor_bill_line | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_jobcost_sheet_lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Budget Lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| attachment_tree_view | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Inspection | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| show_requisition | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Invoice | ẩn khi State không thuộc (Đã xác nhận, Approved, Hoàn tất (tất toán)) | Administrator | - | có |
| action_view_invoice | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Revision | ẩn khi Next Revision | - | Tùy chỉnh Xboss | có |
| Previous Revision | ẩn khi Previous Revision là sai | - | Tùy chỉnh Xboss | chưa lập |
| Next Revision | ẩn khi Next Revision là sai | - | Tùy chỉnh Xboss | chưa lập |
| show_jobcost_event | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Budget Lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Budget | ẩn khi Budgets | Administrator | - | có |
| Budgets | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Estimation | luôn hiện | - | - | có |
| Job Estimations | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Issues | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Request Informations | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Job Order | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create PR | ẩn khi State khác Draft | purchase requisition user | Tùy chỉnh Xboss | có |
| Update Quotation | ẩn khi State khác Approved | - | Tùy chỉnh Xboss | chưa lập |
| Update Cost/Unit | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Sale Order | ẩn khi không Has Sale Order | - | Tùy chỉnh Xboss | chưa lập |
| unlink_job_cost_line | ẩn khi theo điều kiện trên màn hình | job costing deletion | - | có |
| Generate Job Cost Summary | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Purchase Requisition | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_purchase_orders | ẩn khi Số đơn hàng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_subcontractor_contracts | ẩn khi Số hợp đồng nhà thầu là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_invoices | ẩn khi Số hóa đơn là 0 | - | Tùy chỉnh Xboss | chưa lập |

#### Create Revision
- Kích hoạt: nút Create Revision trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định số lượng phiên bản hiện có của dự toán chi phí gốc.
  2. Hệ thống tính toán số phiên bản mới bằng cách cộng 1 vào số lượng hiện tại.
  3. Hệ thống sao chép bản ghi hiện tại để tạo phiên bản mới với các thông tin:
     - Liên kết với dự toán chi phí gốc.
     - Số phiên bản mới.
     - Liên kết với phiên bản trước đó.
  4. Hệ thống tạo số mới cho phiên bản mới theo định dạng: [Số của dự toán gốc]-REV[Số phiên bản mới].
  5. Hệ thống cập nhật ID phiên bản tiếp theo vào bản ghi hiện tại.
  6. Hệ thống mở bản ghi phiên bản mới trên giao diện.
- Dữ liệu tự lấy: Số phiên bản mới lấy từ số lượng bản ghi hiện có của dự toán chi phí gốc
- Kết quả: Số phiên bản tiếp theo và Số mới được cập nhật; sinh bản ghi mới ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Canceled).
- Các bước xử lý:
  1. Hệ thống chuyển trạng thái của Dự toán chi phí - PAKD về Draft.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Draft; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Approved)
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Hoàn tất (tất toán)
  2. Hệ thống cập nhật Ngày hoàn tất là ngày hiện tại
- Dữ liệu tự lấy: Ngày hoàn tất lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi thành Hoàn tất (tất toán); bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create PR
- Kích hoạt: nút Create PR trên Dự toán chi phí - PAKD
- Ai được chạy: purchase requisition user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Dự thảo. Nếu không thỏa mãn, hệ thống báo "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased:
- %s
Please select an alternative Material."
- Các bước xử lý:
  1. Hệ thống kiểm tra các dòng chi phí công việc có sản phẩm nào chưa được đánh dấu là Có thể mua hay không [Code]
  2. Nếu có sản phẩm không hợp lệ, hệ thống dừng xử lý và hiển thị thông báo lỗi
  3. Hệ thống mở cửa sổ yêu cầu mua hàng với dữ liệu mặc định liên kết với Dự toán chi phí hiện tại
- Dữ liệu tự lấy: ID Dự toán chi phí lấy từ bản ghi hiện tại
- Kết quả: mở cửa sổ yêu cầu mua hàng; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Draft).
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Đã xác nhận.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị thành Đã xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Draft, Đã xác nhận, Approved)
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Canceled
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Đã xác nhận)
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Approved
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị thành Approved; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị yêu cầu vật tư trên Dự toán chi phí - PAKD
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các dòng yêu cầu vật tư dựa trên danh sách ID yêu cầu vật tư tùy chỉnh đã chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Budget Lines, Budgets, Generate Job Cost Summary, Inspection, Issues, Job Estimations, Job Order, Next Revision, Previous Revision, Purchase Requisition, Request Informations, Sale Order, Update Cost/Unit, Update Quotation, action_open_invoices, action_view_hr_timesheet_line, action_view_invoice, action_view_jobcost_sheet_lines, action_view_purchase_order_line, action_view_purchase_orders, action_view_subcontractor_contracts, action_view_vendor_bill_line, attachment_tree_view, show_jobcost_event.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete a Job Costing that has related Employee Advances." | [?] |
| Lưu | "You cannot delete a Job Costing that has related Expenses." | [?] |
| Bấm nút Create PR | "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Quy định về khả năng chỉnh sửa các trường thông tin trên Dự toán chi phí - PAKD dựa trên trạng thái của chứng từ:

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Number | Tất cả | Không sửa tay |
| Name | Draft | Cho phép sửa |
| Name | Đã xác nhận | Khóa |
| Name | Approved | Khóa |
| Name | Hoàn tất (tất toán) | Khóa |
| Name | Canceled | Khóa |
| Job Cost Details | Draft | Cho phép sửa |
| Job Cost Details | Đã xác nhận | Khóa |
| Job Cost Details | Approved | Khóa |
| Job Cost Details | Hoàn tất (tất toán) | Khóa |
| Job Cost Details | Canceled | Khóa |
| Created By | Tất cả | Không sửa tay |
| Mô tả | Draft | Cho phép sửa |
| Mô tả | Đã xác nhận | Khóa |
| Mô tả | Approved | Khóa |
| Mô tả | Hoàn tất (tất toán) | Khóa |
| Mô tả | Canceled | Khóa |
| Currency | Tất cả | Không sửa tay |
| Company | Tất cả | Không sửa tay |
| Dự án | Draft | Cho phép sửa |
| Dự án | Đã xác nhận | Khóa |
| Dự án | Approved | Khóa |
| Dự án | Hoàn tất (tất toán) | Khóa |
| Dự án | Canceled | Khóa |
| Create Date | Tất cả | Không sửa tay |
| Closed Date | Tất cả | Không sửa tay |
| Direct Materials | Draft | Cho phép sửa |
| Direct Materials | Đã xác nhận | Khóa |
| Direct Materials | Approved | Khóa |
| Direct Materials | Hoàn tất (tất toán) | Khóa |
| Direct Materials | Canceled | Khóa |
| Direct Labours | Draft | Cho phép sửa |
| Direct Labours | Đã xác nhận | Khóa |
| Direct Labours | Approved | Khóa |
| Direct Labours | Hoàn tất (tất toán) | Khóa |
| Direct Labours | Canceled | Khóa |
| Direct Overheads | Draft | Cho phép sửa |
| Direct Overheads | Đã xác nhận | Khóa |
| Direct Overheads | Approved | Khóa |
| Direct Overheads | Hoàn tất (tất toán) | Khóa |
| Direct Overheads | Canceled | Khóa |
| Khách hàng | Draft | Cho phép sửa |
| Khách hàng | Đã xác nhận | Khóa |
| Khách hàng | Approved | Khóa |
| Khách hàng | Hoàn tất (tất toán) | Khóa |
| Khách hàng | Canceled | Khóa |
| Job Order | Draft | Cho phép sửa |
| Job Order | Đã xác nhận | Khóa |
| Job Order | Approved | Khóa |
| Job Order | Hoàn tất (tất toán) | Khóa |
| Job Order | Canceled | Khóa |
| Sale Reference | Draft | Cho phép sửa |
| Sale Reference | Đã xác nhận | Khóa |
| Sale Reference | Approved | Khóa |
| Sale Reference | Hoàn tất (tất toán) | Khóa |
| Sale Reference | Canceled | Khóa |
| Labour Qty Option | Draft | Cho phép sửa |
| Labour Qty Option | Đã xác nhận | Khóa |
| Labour Qty Option | Approved | Khóa |
| Labour Qty Option | Hoàn tất (tất toán) | Khóa |
| Labour Qty Option | Canceled | Khóa |
| Customer Invoice Billable Method | Draft | Cho phép sửa |
| Customer Invoice Billable Method | Đã xác nhận | Khóa |
| Customer Invoice Billable Method | Approved | Khóa |
| Customer Invoice Billable Method | Hoàn tất (tất toán) | Khóa |
| Customer Invoice Billable Method | Canceled | Khóa |
| Next Revision | Tất cả | Không sửa tay |
| Previous Revision | Tất cả | Không sửa tay |
| Project for Budget | Tất cả | Không sửa tay |
| Budgets | Tất cả | Không sửa tay |
| Analytic Plan | Tất cả | Không sửa tay |
| Project Team | Draft | Cho phép sửa |
| Project Team | Đã xác nhận | Khóa |
| Project Team | Approved | Khóa |
| Project Team | Hoàn tất (tất toán) | Khóa |
| Project Team | Canceled | Khóa |
| Tags | Draft | Cho phép sửa |
| Tags | Đã xác nhận | Khóa |
| Tags | Approved | Khóa |
| Tags | Hoàn tất (tất toán) | Khóa |
| Tags | Canceled | Khóa |
| Job Order | Draft | Cho phép sửa |
| Job Order | Đã xác nhận | Khóa |
| Job Order | Approved | Khóa |
| Job Order | Hoàn tất (tất toán) | Khóa |
| Job Order | Canceled | Khóa |
| Sections | Chưa xác định [?] | Chưa xác định [?] |
| Sections | Chưa xác định [?] | Chưa xác định [?] |
| Sections | Chưa xác định [?] | Chưa xác định [?] |
| Job Cost Summaries | Chưa xác định [?] | Chưa xác định [?] |
| Job Cost Summary Sections | Chưa xác định [?] | Chưa xác định [?] |
| Loại hình dịch vụ | Draft | Cho phép sửa |
| Loại hình dịch vụ | Đã xác nhận | Khóa |
| Loại hình dịch vụ | Approved | Khóa |
| Loại hình dịch vụ | Hoàn tất (tất toán) | Khóa |
| Loại hình dịch vụ | Canceled | Khóa |
| Mẫu bản in PAKD | Draft | Cho phép sửa |
| Mẫu bản in PAKD | Đã xác nhận | Khóa |
| Mẫu bản in PAKD | Approved | Khóa |
| Mẫu bản in PAKD | Hoàn tất (tất toán) | Khóa |
| Mẫu bản in PAKD | Canceled | Khóa |

Quy định thêm và xóa:
*   Cho phép thêm mới khi chứng từ ở trạng thái Draft.
*   Cho phép xóa chứng từ khi chứng từ ở trạng thái Draft hoặc Canceled.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Job Costing
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Landscape (ngang).
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Steel Materials JCS (TRADING - XLSX)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: Excel (XLSX).
* Khổ giấy: Không có.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Steel Materials JCS (TRADING - PDF)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Không có.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Other Materials JCS (TRADING - XLSX)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: Excel (XLSX).
* Khổ giấy: Không có.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Other Materials JCS (TRADING - PDF)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Không có.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| user | có | - | - | - |

Mức tin cậy: [Code]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu tính toán chi phí công việc. Người dùng cơ bản chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống hỗ trợ đa công ty vì model có trường công ty và quy tắc lọc theo công ty.

Các quyền truy cập được gộp từ quyền model và quyền nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm Quản lý dự án có quyền thực hiện các tác vụ: Tạo hóa đơn, Tạo ngân sách, Tạo yêu cầu mua hàng. Các trường và nút chức năng được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống có các chức năng chạy vượt phân quyền để xử lý nghiệp vụ đặc thù như xem ước tính công việc, cập nhật dự án, tính toán lịch sử quy trình và lấy dữ liệu ký duyệt quy trình.

Vai trò Quản trị viên hệ thống có quyền thực hiện mọi thao tác [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Direct Materials | Danh sách dòng con của chứng từ | Mục chi phí |
| Direct Labours | Danh sách dòng con của chứng từ | Mục chi phí |
| Direct Overheads | Danh sách dòng con của chứng từ | Mục chi phí |
| Purchase Order Line Ids | Danh sách dòng con của chứng từ | - |
| Timesheet Line Ids | Danh sách dòng con của chứng từ | - |
| Account Invoice Line Ids | Danh sách dòng con của chứng từ | dòng bút toán |
| Material Purchase Requisition | Danh sách dòng con của chứng từ | Chi tiết yêu cầu mua hàng |
| Invoice Ids | Danh sách dòng con của chứng từ | bút toán hoặc hóa đơn |
| Budgets | Danh sách dòng con của chứng từ | - |
| Job Order | Danh sách dòng con của chứng từ | Nhiệm vụ |
| All Job Cost Lines | Danh sách dòng con của chứng từ | Mục chi phí |
| Sections | Danh sách dòng con của chứng từ | Mục chi phí |
| Sections | Danh sách dòng con của chứng từ | Mục chi phí |
| Sections | Danh sách dòng con của chứng từ | Mục chi phí |
| Job Cost Summaries | Danh sách dòng con của chứng từ | - |
| Job Cost Summary Sections | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/job_costing.md](../../_tech/du_an_thi_cong/job_costing.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
