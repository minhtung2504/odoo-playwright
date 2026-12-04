---
title: Dự toán chi phí - PAKD
linh_vuc: Dự án & Thi công
loai: chung_tu
model: job.costing
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Dự toán chi phí - PAKD

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý dự toán chi phí công việc
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Draft -> Đã xác nhận -> Approved -> Hoàn tất (tất toán) / Canceled
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Approve, Done, Cancel, Reset to Draft, Create Invoice, Create PR, Update Quotation, Update Cost/Unit, unlink_job_cost_line, Create Revision, Reset to Draft, Done, Create PR
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dự toán chi phí - PAKD: Làm thế nào để hoàn tất (tất toán) dự toán?
Cách hỏi khác: Cách hoàn tất dự toán; Làm sao để đóng dự toán
Nhấn nút Done khi chọn chứng từ ở trạng thái Đã phê duyệt. Hệ thống cập nhật Ngày hoàn tất là ngày hiện tại và chuyển trạng thái sang Hoàn tất (tất toán).
Xem mục Done.

#### Dự toán chi phí - PAKD: Làm thế nào để tạo phiên bản mới cho dự toán?
Cách hỏi khác: Cách tạo revision; Tạo phiên bản mới
Nhấn nút Create Revision khi đang ở phiên bản kế tiếp. Hệ thống sẽ tìm số lượng phiên bản hiện tại, cộng thêm 1 để tạo phiên bản mới với các thông tin liên kết và cập nhật số mới (ví dụ: "ESTIMATE/00011-REV1").
Xem mục Create Revision.

#### Dự toán chi phí - PAKD: Tại sao không thể tạo yêu cầu mua hàng?
Cách hỏi khác: Lỗi tạo PR; Tại sao không tạo được PR
Hệ thống yêu cầu trạng thái chứng từ phải khác Dự thảo. Nếu không thỏa mãn, hệ thống báo lỗi "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchas...".
Xem mục Create PR.

#### Dự toán chi phí - PAKD: Làm thế nào để đưa dự toán đã hủy về trạng thái Dự thảo?
Cách hỏi khác: Cách reset dự toán; Đưa về Draft từ Canceled
Nhấn nút Reset to Draft khi chọn chứng từ ở trạng thái Đã hủy. Hệ thống sẽ chuyển trạng thái của Dự toán chi phí - PAKD về Draft.
Xem mục Reset to Draft.

#### Dự toán chi phí - PAKD: Làm thế nào để cập nhật báo giá?
Cách hỏi khác: Cập nhật báo giá; Update Quotation
Nhấn nút Update Quotation khi chọn chứng từ ở trạng thái khác Đã phê duyệt. Hệ thống sẽ yêu cầu xác nhận trước khi cập nhật giá bán.
Xem mục Cập nhật báo giá.

#### Dự toán chi phí - PAKD: Tại sao không thể xóa dự toán?
Cách hỏi khác: Lỗi xóa dự toán; Tại sao không xóa được
Hệ thống chỉ cho phép xóa chứng từ khi trạng thái là Draft hoặc Canceled. Hệ thống sẽ báo lỗi nếu người dùng cố gắng xóa chứng từ khi trạng thái không thuộc hai loại này.
Xem mục Sửa và xóa theo trạng thái.

#### Dự toán chi phí - PAKD: Các trường bắt buộc phải nhập khi tạo mới là gì?
Cách hỏi khác: Cần nhập những thông tin nào khi lập dự toán?; Những trường nào là bắt buộc?
Người dùng phải nhập Name, Khách hàng và Customer Invoice Billable Method.
Xem mục Cấu hình trước khi dùng.

#### Dự toán chi phí - PAKD: Hệ thống tự động lấy số thứ tự phiên bản từ đâu?
Cách hỏi khác: Số thứ tự phiên bản được lấy từ đâu?; Cơ chế lấy số phiên bản?
Hệ thống lấy số thứ tự phiên bản từ số lượng bản ghi hiện có của dự toán gốc.
Xem mục Nút bấm và chức năng > Create Revision.

#### Dự toán chi phí - PAKD: Ngày hoàn tất được lấy từ đâu khi nhấn nút Done?
Cách hỏi khác: Ngày hoàn tất tự động lấy từ đâu?; Hệ thống lấy ngày hoàn tất từ đâu?
Hệ thống lấy Ngày hoàn tất từ ngày hiện tại.
Xem mục Nút bấm và chức năng > Done.

#### Dự toán chi phí - PAKD: Ai có quyền thực hiện tạo yêu cầu mua hàng từ dự toán?
Cách hỏi khác: Ai được phép tạo PR?; Quyền tạo yêu cầu mua hàng thuộc về ai?
Chỉ purchase requisition user mới có quyền thực hiện.
Xem mục Nút bấm và chức năng > Create PR.

#### Dự toán chi phí - PAKD: Các báo cáo nào có thể in từ chứng từ này?
Cách hỏi khác: Có những báo cáo nào?; Xem các loại báo cáo liên quan.
Hệ thống hỗ trợ các báo cáo: Job Costing, Steel Materials JCS (TRADING - XLSX), Steel Materials JCS (TRADING - PDF), Other Materials JCS (TRADING - XLSX), và Other Materials JCS (TRADING - PDF).
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Jobs ‣ Job Costs ‣ Job Cost Sheets để quản lý chứng từ.

Các danh mục cần khai báo trước bao gồm:
- Created By
- Currency
- Company
- Dự án
- Analytic Account
- Khách hàng
- Job Order
- Original Job Cost Sheet
- Next Revision
- Previous Revision
- Analytic Plan
- Project Team
- Sale Order
- Main Attachment
- Department Id

Hệ thống tự động cấp số chứng từ theo quy tắc:
- Tiền tố: COST-SHEET/
- Độ dài số thứ tự: 5 ký tự
- Cách cấp số dựa trên: Custom

Các trường bắt buộc phải nhập khi tạo chứng từ:
- Name
- Khách hàng
- Customer Invoice Billable Method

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
2. Chọn tạo mới để bắt đầu lập dự toán.
3. Nhập các thông tin bắt buộc bao gồm Name, Khách hàng và Customer Invoice Billable Method.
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
3. Hệ thống tạo yêu cầu mua hàng.

### Cập nhật báo giá
1. Chọn chứng từ ở trạng thái khác Đã phê duyệt.
2. Nhấn Update Quotation.
3. Hệ thống yêu cầu xác nhận trước khi cập nhật giá bán.

### Xem các thông tin liên quan
* Xem đơn hàng: Nhấn View Purchase Orders khi số đơn hàng bằng 0.
* Xem hợp đồng nhà thầu: Nhấn View Subcontractor Contracts khi số hợp đồng nhà thầu bằng 0.
* Xem hóa đơn: Nhấn Open Invoices khi số hóa đơn bằng 0.
* Xem yêu cầu mua hàng: Nhấn Purchase Requisition.
* Xem đơn hàng: Nhấn Job Order.
* Xem thông tin yêu cầu: Nhấn Request Informations.
* Xem các vấn đề: Nhấn Issues.
* Xem ước tính công việc: Nhấn Job Estimations.
* Xem ngân sách: Nhấn Budgets.
* Xem dòng ngân sách: Nhấn Budget Lines.
* Xem dòng chi phí công việc: Nhấn View Job Cost Sheet Lines.
* Xem dòng hóa đơn nhà cung cấp: Nhấn View Vendor Bill Line.
* Xem dòng đơn hàng mua: Nhấn View Purchase Order Line.
* Xem dòng bảng chấm công: Nhấn View HR Timesheet Line.
* Xem sự kiện chi phí công việc: Nhấn show_jobcost_event.
* Xem báo cáo tổng hợp chi phí công việc: Nhấn Generate Job Cost Summary.
* Xem các tệp đính kèm: Nhấn attachment_tree_view.
* Xem kiểm tra: Nhấn Inspection.
* Xem yêu cầu: Nhấn show_requisition.
* Xem đơn hàng bán: Nhấn Sale Order khi không có đơn hàng bán.

### Cập nhật chi phí/đơn vị
1. Nhấn Update Cost/Unit để cập nhật thông tin.

### Xóa dòng
1. Chọn dòng cần xóa.
2. Nhấn unlink_job_cost_line.
3. Hệ thống yêu cầu xác nhận trước khi xóa.

### Quản lý phiên bản
* Tạo phiên bản mới: Nhấn Create Revision khi đang ở phiên bản kế tiếp. Hệ thống yêu cầu xác nhận trước khi tạo phiên bản mới và cập nhật số thứ tự.
* Xem phiên bản trước: Nhấn Previous Revision khi phiên bản hiện tại không đúng.
* Xem phiên bản kế tiếp: Nhấn Next Revision khi phiên bản hiện tại không đúng.

> **Lưu ý:** Các chức năng xem và cập nhật phụ thuộc vào trạng thái hiện tại của chứng từ hoặc điều kiện hiển thị trên màn hình.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản tạo phiên bản dự toán mới
Kịch bản này mô tả quy trình tạo một phiên bản dự toán mới từ bản ghi hiện tại khi cần thay đổi thông tin.

1. Người dùng tạo Dự toán chi phí - PAKD ở trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
4. Người dùng nhấn nút Create Revision trên Dự toán chi phí - PAKD.
5. Hệ thống thực hiện các bước sau:
   - Tìm số lượng phiên bản hiện tại của dự toán.
   - Xác định số thứ tự phiên bản mới bằng cách cộng 1 vào số lượng hiện tại.
   - Sao chép bản ghi hiện tại để tạo phiên bản mới với các thông tin: liên kết với dự toán gốc, số thứ tự phiên bản mới và liên kết với phiên bản trước đó.
   - Hệ thống tự động tạo Số mới cho phiên bản dựa trên số của dự toán gốc và số thứ tự phiên bản (ví dụ: "ESTIMATE/00011-REV1").
   - Hệ thống cập nhật ID phiên bản tiếp theo vào bản ghi hiện tại.
   - Hệ thống mở bản ghi phiên bản mới ở trạng thái Draft.
6. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Dự toán gốc có số: ESTIMATE/00011.
- Số thứ tự phiên bản hiện tại: 0.
- Sau khi nhấn Create Revision, hệ thống tạo phiên bản mới với số thứ tự là 1 và Số mới là ESTIMATE/00011-REV1.

### Kịch bản hoàn tất dự toán
Kịch bản này mô tả quy trình kết thúc và tất toán một dự toán đã được phê duyệt.

1. Người dùng tạo Dự toán chi phí - PAKD ở trạng thái Draft.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Người dùng nhấn nút Approve để chuyển trạng thái sang Approved.
4. Người dùng nhấn nút Done trên Dự toán chi phí - PAKD.
5. Hệ thống thực hiện các bước sau:
   - Cập nhật trạng thái thành Hoàn tất (tất toán).
   - Hệ thống tự động lấy Ngày hiện tại để cập nhật vào trường Ngày hoàn tất.
6. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Nút **Done** chỉ có thể thực hiện khi trạng thái hiện tại của dự toán không phải là **Approved**.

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
| Previous Revision | Previous Revision | Liên kết với phiên bản dự toán chi phí trước đó. | Tùy chỉnh Xboss |
| Event Count | Event Count | Lưu trữ số lượng sự kiện liên quan. | Tùy chỉnh Xboss |
| Project for Budget | Project for Budget | Chọn dự án cho ngân sách. | Tùy chỉnh Xboss |
| Budgets | Budgets | Danh sách các ngân sách. | Tùy chỉnh Xboss |
| Analytic Plan | Analytic Plan | Liên kết với kế hoạch phân tích. | Tùy chỉnh Xboss |
| Estimations | Estimations | Danh sách các ước tính chi phí. | Tùy chỉnh Xboss |
| Project Team | Project Team | Chọn nhóm dự án. | Tùy chỉnh Xboss |
| Tags | Tags | Danh sách các thẻ. | Tùy chỉnh Xboss |
| Allow Validation Percentage | Allow Validation Percentage | Định mức phần trăm cho phép xác nhận. | Tùy chỉnh Xboss |
| Sale Order | Sale Order | Liên kết với đơn bán hàng. | Tùy chỉnh Xboss |
| Has Sale Order | Has Sale Order | Đánh dấu có đơn bán hàng hay không. | Tùy chỉnh Xboss |
| Job Order | Job Order | Danh sách các nhiệm vụ. | Tùy chỉnh Xboss |
| All Job Cost Lines | All Job Cost Lines | Danh sách tất cả các mục chi phí. | Tùy chỉnh Xboss |
| Total Planned Revenue | Total Planned Revenue | Tổng doanh thu dự kiến. | Tùy chỉnh Xboss |
| Total Actual Revenue | Total Actual Revenue | Tổng doanh thu thực tế. | Tùy chỉnh Xboss |
| Planned P&L (%) | Planned P&L (%) | Phần trăm lợi nhuận dự kiến. | Tùy chỉnh Xboss |
| Planned P&L Amount | Planned P&L Amount | Số tiền lợi nhuận dự kiến. | Tùy chỉnh Xboss |
| Actual P&L (%) | Actual P&L (%) | Phần trăm lợi nhuận thực tế. | Tùy chỉnh Xboss |
| Actual P&L Amount | Actual P&L Amount | Số tiền lợi nhuận thực tế. | Tùy chỉnh Xboss |
| Total Actual Cost | Total Actual Cost | Tổng chi phí thực tế. | Tùy chỉnh Xboss |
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
| Tổng dư nợ | Total Receivable Debt | Tổng dư nợ. | Tùy chỉnh Xboss |
| Nợ quá hạn | Overdue Debt | Số tiền nợ quá hạn. | Tùy chỉnh Xboss |
| Nợ trong hạn | Current Debt | Số tiền nợ trong hạn. | Tùy chỉnh Xboss |
| Hạn mức công nợ | Credit Limit | Số tiền hạn mức công nợ. | Tùy chỉnh Xboss |
| Mẫu bản in PAKD | Template Report for Job Costing | Chọn mẫu bản in PAKD. | Tùy chỉnh Xboss |
| Main Attachment | Main Attachment | Liên kết với tệp đính kèm chính. | Tùy chỉnh Xboss |
| Log Workflow Trans Ids | Log Workflow Trans Ids | Danh sách các bản ghi lịch sử luồng công việc. | Tùy chỉnh Xboss |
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
| Draft | Bản thảo |
| Đã xác nhận | Đã xác nhận |
| Approved | Đã phê duyệt |
| Hoàn tất (tất toán) | Đã hoàn tất |
| Canceled | Hủy bỏ |

Giá trị của Labour Qty Option:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hourly Based | - |
| Generic | - |

Giá trị của Customer Invoice Billable Method:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based On Actual Purchase Qty | - |
| Based On Actual Vendor Bill Qty | - |
| Based On Manual Invoice | - |

Giá trị của Project for Budget:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based on Cost Sheet | - |
| Based on Cost Lines | - |

Giá trị của Loại hình dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thương mại | - |
| Xây lắp | - |
| Văn phòng | - |

Giá trị của Mẫu bản in PAKD:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| PAKD Vật tư khác | - |
| PAKD Vật tư thép | - |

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
  1. Hệ thống tìm số lượng phiên bản đã tồn tại cho dự toán này.
  2. Hệ thống xác định số thứ tự phiên bản mới bằng cách cộng 1 vào số lượng hiện tại.
  3. Hệ thống sao chép bản ghi hiện tại để tạo phiên bản mới với các thông tin:
     - Liên kết với dự toán gốc.
     - Số thứ tự phiên bản mới.
     - Liên kết với phiên bản trước đó.
  4. Hệ thống tạo số mới cho phiên bản dựa trên số của dự toán gốc và số thứ tự phiên bản (ví dụ: "ESTIMATE/00011-REV1").
  5. Hệ thống cập nhật ID phiên bản tiếp theo vào bản ghi hiện tại.
  6. Hệ thống mở bản ghi phiên bản mới trong giao diện biểu mẫu.
- Dữ liệu tự lấy: Số thứ tự phiên bản lấy từ số lượng bản ghi hiện có của dự toán gốc
- Kết quả: Số thứ tự phiên bản và Số mới được cập nhật; sinh bản ghi mới ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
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
- Điều kiện trước: Trạng thái khác Dự thảo. Nếu không thỏa mãn hệ thống báo "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased:
- Các bước xử lý:
  1. Hệ thống kiểm tra các vật tư trong dòng chi phí công việc.
  2. Nếu vật tư nào không được đánh dấu là Có thể mua, hệ thống báo lỗi và dừng xử lý.
  3. Hệ thống mở cửa sổ yêu cầu mua hàng với dữ liệu mặc định liên kết với Dự toán chi phí hiện tại.
- Dữ liệu tự lấy: ID Dự toán chi phí lấy từ bản ghi hiện tại
- Kết quả: Không có thay đổi giá trị trường; sinh chứng từ mới ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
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
- Điều kiện trước: Trạng thái không thuộc (Draft, Đã xác nhận, Approved).
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Canceled.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị thành Canceled; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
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
  1. Hệ thống hiển thị danh sách các dòng yêu cầu vật tư dựa trên danh sách ID yêu cầu vật tư tùy chỉnh đã chọn trên Dự toán chi phí - PAKD.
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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Number | Tất cả | Không sửa tay |
| Name | Draft | Cho phép sửa |
| Name | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Job Cost Details | Draft | Cho phép sửa |
| Job Cost Details | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Created By | Tất cả | Không sửa tay |
| Mô tả | Draft | Cho phép sửa |
| Mô tả | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Currency | Tất cả | Không sửa tay |
| Company | Tất cả | Không sửa tay |
| Dự án | Draft | Cho phép sửa |
| Dự án | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Create Date | Tất cả | Không sửa tay |
| Closed Date | Tất cả | Không sửa tay |
| Direct Materials | Draft | Cho phép sửa |
| Direct Materials | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Direct Labours | Draft | Cho phép sửa |
| Direct Labours | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Direct Overheads | Draft | Cho phép sửa |
| Direct Overheads | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Khách hàng | Draft | Cho phép sửa |
| Khách hàng | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Job Order | Draft | Cho phép sửa |
| Job Order | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Sale Reference | Draft | Cho phép sửa |
| Sale Reference | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Labour Qty Option | Draft | Cho phép sửa |
| Labour Qty Option | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Customer Invoice Billable Method | Draft | Cho phép sửa |
| Customer Invoice Billable Method | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Next Revision | Tất cả | Không sửa tay |
| Previous Revision | Tất cả | Không sửa tay |
| Project for Budget | Tất cả | Không sửa tay |
| Budgets | Tất cả | Không sửa tay |
| Analytic Plan | Tất cả | Không sửa tay |
| Project Team | Draft | Cho phép sửa |
| Project Team | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Tags | Draft | Cho phép sửa |
| Tags | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Sections | Chưa xác định [?] | Chưa xác định [?] |
| Job Cost Summaries | Chưa xác định [?] | Chưa xác định [?] |
| Job Cost Summary Sections | Chưa xác định [?] | Chưa xác định [?] |
| Loại hình dịch vụ | Draft | Cho phép sửa |
| Loại hình dịch vụ | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |
| Mẫu bản in PAKD | Draft | Cho phép sửa |
| Mẫu bản in PAKD | Đã xác nhận, Approved, Hoàn tất (tất toán), Canceled | Khóa |

Thêm và xóa dữ liệu
*   Cho phép thêm dữ liệu khi trạng thái là Draft.
*   Cho phép xóa dữ liệu khi trạng thái là Draft hoặc Canceled.

Xóa chứng từ
*   Chỉ cho phép xóa chứng từ khi trạng thái là Draft hoặc Canceled.

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu người dùng cố gắng xóa chứng từ khi trạng thái không phải là Draft hoặc Canceled.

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
* Khổ giấy: Landscape.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Steel Materials JCS (TRADING - XLSX)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: Excel (XLSX).
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Steel Materials JCS (TRADING - PDF)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Other Materials JCS (TRADING - XLSX)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: Excel (XLSX).
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Other Materials JCS (TRADING - PDF)
* Vị trí mở: Nút in trong chứng từ Dự toán chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu tính toán chi phí công việc. Người dùng cơ bản chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, đảm bảo người dùng chỉ thấy dữ liệu thuộc công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu thông qua các nhóm quyền kế thừa. Các quy tắc lọc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.

Hệ thống hỗ trợ đa công ty với trường công ty trên mẫu dữ liệu và quy tắc lọc theo công ty. Các nút như Tạo hóa đơn, Tạo ngân sách và Tạo yêu cầu mua được giới hạn theo nhóm. Một số chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền như xem ước tính công việc, cập nhật dự án và lấy dữ liệu ký duyệt quy trình.

Vai trò Quản lý dự án có quyền thực hiện các tác vụ quản lý và chỉnh sửa dữ liệu [?]. Vai trò người dùng cơ bản có quyền xem dữ liệu [?].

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
