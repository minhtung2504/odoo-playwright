---
title: XBOSS SCM End-to-End Knowledge Base
version: 1.0
as_of: 2026-12-04
language: vi-VN
platform: Odoo 17 Community + XBOSS customizations
purpose: Business knowledge, user training, BA analysis, Playwright E2E testing
status: AS-IS user-reported workflow + draft internal documentation; UAT verification required
---

# 1. Chỉ dẫn cho Claude

Đây là nguồn kiến thức độc lập về luồng cung ứng phục vụ kinh doanh thương mại vật tư xây dựng trên Odoo 17 tùy chỉnh XBOSS. Không cần ngữ cảnh ChatGPT để đọc file. Không coi file là bằng chứng hệ thống đã được kiểm thử. Không tự thay thế luồng XBOSS bằng Odoo chuẩn.

Quy ước độ tin cậy:
- **[AS-IS]**: Người vận hành mô tả trực tiếp ngày 04/12/2026; xác nhận trình tự nghiệp vụ và vai trò ở mức tổng quát, không xác nhận tên nút hoặc code.
- **[DOC]**: Tài liệu nội bộ `cung_ung_cho_ban_hang.md` ngày 27/11/2026, bản nháp tổng hợp từ model, chưa BA duyệt và chưa đối chiếu UI thật.
- **[REF]**: Kiến thức Odoo hoặc hướng dẫn tham chiếu, chưa xác minh riêng XBOSS.
- **[EXAMPLE]**: Dữ liệu giả lập, không phải dữ liệu sản xuất.
- **[VERIFY]**: Chưa xác minh hoặc có mâu thuẫn; không hardcode vào automation như một business rule đã chốt.
- **[PROPOSED]**: Kiểm soát, test case hoặc chiến lược triển khai đề xuất; không khẳng định hiện trạng.

Khi trả lời, giữ nguyên thuật ngữ BO, SO, PAKD, YCMH, PO, Receipt, Delivery, Vendor Bill, Customer Invoice. Nếu thiếu menu, field, selector, quyền hoặc trạng thái thì ghi [VERIFY]. Không bịa URL action/menu ID, XML ID, tên field tùy chỉnh, tài khoản đăng nhập hoặc dữ liệu thật. Nếu có quyền truy cập UAT, kiểm tra UI, metadata hoặc code được cấp quyền trước khi triển khai. Không tự truy cập production hay phát hành hóa đơn thật. Không coi các bước Confirm, Approve là có thể bỏ qua chỉ vì tài khoản admin thực hiện được.

# 2. Nguồn và phạm vi

## 2.1. Nguồn hiện trạng trực tiếp [AS-IS]

Nội dung trao đổi ngày 04/12/2026 (chép lại phần nghiệp vụ từ ảnh người dùng cung cấp):

> Cụ thể ở case bình thường a làm sẽ là 1 bạn kinh doanh tạo BO theo hợp đồng trước. Sau đó bạn kinh doanh đó tạo SO và PAKD + YCMH theo hóa đơn từng ngày
> tiếp theo là bạn cung ứng sẽ làm PO và nhập hóa đơn đầu vào để nhập kho
> sau đó kinh doanh sẽ làm xuất kho và tạo hóa đơn nháp đầu ra
> full quy trình sẽ là v

Diễn giải: BO tạo trước theo hợp đồng; giao dịch hàng ngày do Kinh doanh xử lý SO, PAKD và YCMH; Cung ứng tiếp nhận để mua và nhập hàng; Kinh doanh xuất hàng và lập hóa đơn nháp. Chưa xác định 'theo hóa đơn từng ngày' là hóa đơn NCC, dữ liệu giao dịch hay bộ hồ sơ khác; không mặc định một ngày chỉ có một SO, hoặc một hóa đơn ứng với đúng một SO.

## 2.2. Nguồn nội bộ [DOC]

- Nguồn đã đọc: [Quy trình cung ứng cho bán hàng](https://docs.google.com/document/d/1eW0dOsBmGonLQTVmrXf_BRU4i-sRr4NH/edit), `docs/quy_trinh/cung_ung_cho_ban_hang.md`, cập nhật 27/11/2026. Nguồn tổng hợp từ tài liệu model do Ollama sinh, chưa BA duyệt. Không bao gồm hợp đồng khung trong luồng chính; có cảnh báo mâu thuẫn C1–C16.
- Các nguồn đã xác định vị trí nhưng chưa đọc toàn văn trong lần phân tích này: [Quy trình mua hàng đến thanh toán](https://docs.google.com/document/d/14tSPmfZwzwz8a84kMv5vJ3JLjFPwFhVw/edit), [Sale Blanket Order](https://docs.google.com/document/d/1CP1X8UreJi5HWQEPsw0JH_BWsjlByQL7/edit), [Sale Order](https://docs.google.com/document/d/1ksdUaeZ6ZPrRZ1MkcfBF6y8W6UVnKByn/edit).
- Thư mục: [Mua hàng](https://drive.google.com/drive/folders/1xzzFNA3ZcNbiAiaPvv0Thjz47Xar3Xad), [Bán hàng](https://drive.google.com/drive/folders/1YTqvaNA88aMKd_1EvqMQbqyKHST78oAX), [Kho](https://drive.google.com/drive/folders/1dhOxZjtinD2LHLzZoM0laa43IA5VcWkb), [docs](https://drive.google.com/drive/folders/1Gg5t8dEd1C9kwLGwfd_1emVcH6d6yt5R).

## 2.3. Phạm vi

Luồng chính: hàng hóa thương mại lưu kho, mua để bán theo nhu cầu. Không đồng nghĩa với Odoo MTO route tự động. Điểm kết thúc AS-IS là hóa đơn bán nháp. Ghi sổ, phát hành HĐĐT, thanh toán NCC, thu tiền KH là phạm vi mở rộng, không phải điều kiện mặc định để đạt AS-IS. Không áp dụng trực tiếp cho IPC, thầu phụ, nhập khẩu, sản xuất, dropship, mua liên công ty hoặc bê tông điều phối.

# 3. Sơ đồ nghiệp vụ

```mermaid
flowchart TD
  A[Hợp đồng bán hàng] --> B[BO - Kinh doanh]
  B --> C[SO - Kinh doanh]
  C --> D[PAKD - Create Job Cost Sheet]
  D --> E[YCMH - Create PR]
  E --> F[Duyệt YCMH]
  F --> G[PO - Cung ứng]
  G --> H[Hóa đơn đầu vào và nhập kho]
  H --> I[Delivery - Kinh doanh]
  C --> I
  I --> J[Customer Invoice Draft]
  J -. Mở rộng .-> K[Kế toán kiểm tra / Post / HĐĐT]
  H -. Mở rộng .-> L[Đề nghị thanh toán NCC]
```

Thứ tự hóa đơn mua và nhập kho trong khối H chưa chốt. AS-IS nói nhập hóa đơn đầu vào để nhập kho; DOC mô tả Validate Receipt rồi Create Bill from Receipts. Không ép hai nguồn thành một trình tự duy nhất. Thời điểm Confirm SO và Confirm/Approve PAKD cũng chưa chốt.

# 4. Vai trò và phân quyền

| Vai trò | Trách nhiệm AS-IS | Nhóm quyền được DOC nhắc tới |
|---|---|---|
| Kinh doanh | BO, SO, PAKD, YCMH, xuất kho, hóa đơn bán nháp | Sales User / User: Own Documents Only; job costing user; purchase requisition user; quyền kho và tạo invoice cần xác minh |
| Quản lý bộ phận | Duyệt YCMH cấp bộ phận | Material Purchase Requistion Department Manager (chính tả theo nguồn) |
| Người duyệt YCMH | Duyệt cấp tiếp theo, sinh PO/picking | Material Purchase Requisition User |
| Cung ứng | PO, ghi nhận hóa đơn mua và nhập kho | purchase user / purchase manager; quyền kho User; quyền Billing tùy cấu hình |
| Kế toán | Kiểm tra và ghi sổ hóa đơn, thu chi (mở rộng) | Billing, account invoice |
| Người duyệt PAKD | Confirm/Approve theo cấu hình | [VERIFY] nhóm cụ thể |

Không suy ra vai trò nghiệp vụ trùng tuyệt đối với security group. DOC gọi người Validate là thủ kho, nhưng AS-IS phân công Cung ứng nhập và Kinh doanh xuất. Cần test tài khoản thực tế được cấp quyền kho, tạo invoice và phạm vi công ty. Không dùng admin cho mọi bước rồi kết luận phân quyền đúng.

# 5. Dữ liệu chuẩn bị

[REF/PROPOSED] Chọn công ty UAT, kho và location, khách hàng, NCC, hàng hóa có thể mua/bán, UoM nhất quán, bảng giá, thuế theo dữ liệu UAT, điều khoản thanh toán, quyền người dùng, workflow duyệt, phương pháp định giá. Với thép kiểm tra Barem và Manufacturer [DOC]. Không đoán cách tính Barem, quy đổi kg/tấn hoặc trường giá vốn tùy chỉnh.

[EXAMPLE] Một hợp đồng bán 1.000 tấn thép D22 CB400, giá 15.000.000 VND/tấn; giao dịch hôm nay 60 tấn; mua 60 tấn giá 14.000.000 VND/tấn. Kho ban đầu 0, không có giao dịch khác, bỏ qua thuế, không tính chi phí phát sinh trong ví dụ cơ bản. Khách hàng A, NCC B, kho UAT. Tên và mã chứng từ là giả lập.

# 6. Hướng dẫn thao tác chi tiết

## 6.1. BO – Blanket Order

[AS-IS] Kinh doanh tạo BO theo hợp đồng trước các SO hàng ngày.

[REF/VERIFY] Mở chức năng hợp đồng khung bán, New, chọn khách hàng, thông tin hợp đồng, thời hạn, sản phẩm, số lượng, đơn giá; lưu và xác nhận/duyệt nếu cấu hình yêu cầu. Chưa xác minh đường dẫn menu, nút xác nhận, state, model kỹ thuật BO. `sale.blanket.order` chỉ là tên tham chiếu từ phân tích trước, cần kiểm tra metadata (có thể khác). Kiểm tra wizard tạo SO từ BO hoặc SO tạo rồi liên kết dòng BO. Không khẳng định cơ chế nào là bắt buộc.

[EXAMPLE] BO 1.000 tấn, tổng 15 tỷ VND trước thuế. SO hôm nay 60 tấn. Nếu chỉ có SO này và hệ thống trừ theo số lượng đã cam kết, còn 940 tấn. Đây là kỳ vọng số học có điều kiện, không khẳng định BO trừ tại thời điểm tạo hoặc Confirm SO.

[DOC] SO có kiểm tra khách hàng trùng khách hàng dòng BO và khi Confirm có kiểm tra dòng BO không còn số lượng. Dung sai, hạn hợp đồng, cơ chế tính remaining, trường hợp amendment/return/cancel: [VERIFY].

## 6.2. SO – Sales Order (`sale.order`)

[DOC] Menu Sales → Orders → Quotations. New; Customer, Invoice Address, Delivery Address, Warehouse, Pricelist, Payment Terms, dòng sản phẩm; Preview/Send by Email nếu cần. Liên kết BO/dòng BO [VERIFY]. Với thép điền Barem và Manufacturer đầy đủ trước tạo PAKD. Lưu và kiểm tra 60 tấn × 15 triệu = 900 triệu trước thuế [EXAMPLE].

Nút Confirm chuyển Draft/Sent → sale, kích hoạt quy tắc tồn kho cho dòng không phải chi phí, sinh Delivery theo DOC. Thời điểm Confirm SO so với PAKD/PR/PO chưa xác định (C6). Không đồng nghĩa SO xác nhận là hàng đã xuất.

## 6.3. PAKD – Phương án kinh doanh (`job.costing`)

[DOC] Trên SO nhấn **Create Job Cost Sheet**. Hệ thống lấy các dòng sản phẩm, bỏ qua section/note; lấy tên, số thứ tự, đối tác, SO, dự án, loại hình kinh doanh; chọn mẫu in theo loại đơn thép/vật liệu khác. Mã tiền tố COST-SHEET/. Menu tra cứu Jobs → Job Costs → Job Cost Sheets.

Điền/kiểm tra Name, Customer, Customer Invoice Billable Method (nguồn ghi mặc định theo số lượng hóa đơn NCC), Direct Materials, Direct Labours, Direct Overheads. Confirm: Draft → Đã xác nhận; Approve: → Approved. Sau xác nhận nhiều trường chi phí bị khóa. Create Revision cho sửa phương án, bản mới Draft, hậu tố -REV[n]. Update Quotation có thể cập nhật giá bán; hướng đồng bộ chưa rõ.

[DOC] Tạo PAKD trực tiếp một lần/SO theo chặn và số PAKD; bản bị hủy hoặc revision có được tính không [VERIFY]. Bắt buộc Barem/Manufacturer với đơn thép. Quan trọng: **Create PR** có mâu thuẫn điều kiện Draft / khác Draft. Bảng kỹ thuật được trích ghi `invisible = state != 'draft'` nhưng phần hướng dẫn ghi khác Draft. Do đó hãy kiểm tra nút ở từng trạng thái, không mặc định duyệt trước rồi mới tạo PR.

[EXAMPLE] Doanh thu 900 triệu; chi phí vật tư dự kiến 840 triệu; vận chuyển giả định 15 triệu; khác 5 triệu; tổng 860 triệu; chênh lệch 40 triệu (4,44%). Nếu bỏ chi phí bổ sung như fixture cơ bản thì 60 triệu (6,67%). Đây là công thức minh họa, không phải công thức field chính thức.

## 6.4. YCMH – Yêu cầu mua hàng (`material.purchase.requisition`)

[DOC] Từ PAKD nhấn **Create PR** ở trạng thái hợp lệ [VERIFY]; mở yêu cầu liên kết PAKD. Menu Requisitions → Purchase Requisition → Purchase Requisitions; cũng được nhắc Jobs → Materials / BOQ → Material Requisitions/ BOQ. Mã EPR. Kiểm tra dòng vật tư, số lượng, ngày cần hàng, NCC, loại xử lý và thông tin kho; mức tự điền chưa rõ.

- purchase: mua mới từ NCC; internal: sinh phiếu kho nội bộ. Ví dụ 60 tấn purchase.
- Confirm: New → Waiting Department Approval; kiểm tra kế hoạch vật tư, ghi người/ngày xác nhận, ngày gửi.
- Department Approve: → Waiting IR Approval.
- Approve: → Approved; cập nhật số lượng trên kế hoạch vật tư và người/ngày duyệt.
- Reject, Cancel, Reset to Draft: kiểm tra điều kiện trạng thái và quyền. Không xóa ngoài draft/cancelled/rejected theo nguồn.
- Create Picking and PO: từ Approved → Picking / Purchase Created; dòng purchase sinh PO, internal sinh picking. Create PO / Create Picking / Compare cũng được ghi nhận; khác biệt cụ thể chưa rõ.
- Received: nguồn nhắc trạng thái kỹ thuật `receive` nhưng nhãn 'Đã giải ngân'; ai bấm, khi nào, có tự cập nhật không: [VERIFY].

[DOC] Chặn vật tư không Can be Purchased, thiếu dòng yêu cầu, dòng purchase thiếu NCC, thiếu source location/picking type/destination location khi xử lý kho. Không tự tạo PO độc lập nếu mục tiêu test là kiểm tra liên kết PR → PO; nếu hiện trạng thực tế tạo thủ công, phải làm rõ cơ chế liên kết.

## 6.5. PO – Purchase Order (`purchase.order`)

[DOC] Cung ứng mở PR Approved, kiểm tra NCC, nhấn Create Picking and PO hoặc Create PO theo luồng thực tế. Menu Purchase → Orders → Requests for Quotation; tìm PO/RFQ sinh ra. Trạng thái ban đầu, gom theo NCC và số PO/PR chưa xác minh. Kiểm tra Vendor, Product, Quantity, UoM, Unit Price, Deliver To, ngày giao, loại hình kinh doanh. Send by Email nếu cần, Confirm Order; Approve Order nếu chờ duyệt. PO xác nhận hợp lệ sinh phiếu nhập theo DOC. PO không tự làm tăng tồn vật lý.

[EXAMPLE] 60 tấn × 14 triệu = 840 triệu trước thuế.

## 6.6. Vendor Bill + Receipt – Hóa đơn đầu vào và nhập kho

[AS-IS] Cung ứng 'làm PO và nhập hóa đơn đầu vào để nhập kho'.
[DOC] PO → phiếu Receipt → Fill Actual Movement Date → Validate → Create Bill from Receipts → bill Draft → Post.

Hai trình tự không thống nhất; cần khám phá UI để biết có wizard nhập thông tin hóa đơn trước Receipt hay không; phân biệt nhập metadata hóa đơn, tạo bill Draft, Post bill, và Validate phiếu kho. Không suy ra Vendor Bill tự động tạo Receipt hoặc Post hóa đơn trước nhập là hợp lệ. Nếu test không có bằng chứng, đánh dấu BLOCKED thay vì ép trình tự.

[DOC] Mở Receipt từ PO (smart button/đường dẫn chính xác kiểm tra), nhập SL thực nhận, số lô/serial nếu yêu cầu, vị trí; Fill Actual Movement Date; Validate. Phiếu → Done, tồn tăng, PO Received cập nhật. Create Bill from Receipts trên PO chọn phiếu đủ điều kiện, kiểm tra NCC, số hóa đơn, ngày hóa đơn, ngày kế toán, số lượng, đơn giá, thuế. Post chỉ bằng quyền hợp lệ và môi trường test. Nguồn ghi lỗi ngày kế toán phải sau ngày nhận, điều kiện ngày chính xác kể cả bằng ngày nhận [VERIFY].

[EXAMPLE] Nhập 60 tấn, tồn từ 0 lên 60. Bill trước thuế 840 triệu. Thời điểm định giá và bút toán không xác định bởi riêng số lượng nhập; cần kiểm tra cấu hình và code. Không mặc định nhập kho sinh JE hay bill Post cập nhật giá vốn theo một quy tắc duy nhất.

## 6.7. Delivery – Xuất kho (`stock.picking`)

[AS-IS] Kinh doanh thực hiện xuất sau khi Cung ứng nhập hàng.
[DOC] SO phải xác nhận để có lệnh giao. Mở SO → xem lệnh giao hàng (`action_view_delivery` theo tài liệu; nhãn smart button Delivery cần UI xác minh). Check Availability nếu cần; kiểm tra location nguồn/đích, lô, số lượng thực giao; Fill Actual Movement Date; Validate. Trạng thái Done. Có thể gặp chặn thiếu tồn lô/serial, định giá tự động hoặc traceability. Hàng không quản lý lô có được xuất âm không [VERIFY].

[EXAMPLE] Xuất 60 tấn, tồn về 0, SO Delivered 60. Nếu giao 40 thì tồn 20, Delivered 40; cơ chế backorder cần kiểm chứng. Không ghi nhận xuất kho chỉ vì giữ hàng hoặc Check Availability.

## 6.8. Customer Invoice – Hóa đơn nháp đầu ra (`account.move`)

[AS-IS] Kinh doanh tạo hóa đơn nháp, kết thúc luồng chính.
[DOC] Từ SO đã Confirm, nhấn **Create Invoice from Deliveries** (cũng có nhãn số nhiều Create Invoices from Deliveries), chọn phiếu giao Done đủ điều kiện, tạo hóa đơn Draft. Không thay bằng nút Create Invoice chuẩn cho hàng lưu kho/tiêu hao vì nguồn ghi có chặn. Kiểm tra liên kết Receipts / Deliveries, đối tác, số lượng thực giao, đơn giá, thuế, ngày hóa đơn không trước ngày Done của phiếu giao. Cần xác minh wizard, các dòng đã lập hóa đơn và logic chống trùng.

[EXAMPLE] Invoice Draft 60 tấn × 15 triệu = 900 triệu trước thuế. Chưa ghi nhận doanh thu kế toán chỉ vì tạo nháp. Dừng tại Draft trong AS-IS E2E.

## 6.9. Nhánh tài chính mở rộng

[DOC/PROPOSED] Hóa đơn bán: kế toán kiểm tra → Post/Confirm. Phát hành HĐĐT là quy trình mở rộng, tên nút và tích hợp chưa xác minh trong nguồn. Không phát hành hóa đơn thật khi automation UAT. Thu tiền KH, đối soát công nợ theo cấu hình.

Nhánh thanh toán NCC theo DOC: Vendor Bill đã Post → Đề nghị thanh toán (`hr.expense.sheet`), menu Kế toán → Tạm ứng & Thanh toán & Hoàn ứng → Đề nghị thanh toán → Submit to Manager → Approve → Post Journal Entries → Register Payment / Create Payment (`account.payment`). Refuse nếu từ chối. Cách liên kết bill và điều kiện chuyển Hoàn tất chưa rõ. Có nhánh tạm ứng Request Employee Advance trên PR, Request Advance Payments trên PO. Không có bằng chứng giao hàng phải đợi thanh toán NCC hoặc ngược lại; xác minh quy định công ty.

# 7. Data model và truy vết

| Chứng từ | Model/định danh | Độ tin cậy |
|---|---|---|
| BO | sale.blanket.order (tham chiếu, chưa xác minh) | VERIFY |
| SO | sale.order; sale.order.line | DOC |
| PAKD | job.costing | DOC |
| YCMH | material.purchase.requisition; model dòng cần kiểm tra | DOC/VERIFY |
| PO | purchase.order; purchase.order.line | DOC/REF |
| Receipt/Delivery | stock.picking | DOC |
| Dịch chuyển | stock.move; stock.move.line | REF |
| Tồn kho | stock.quant | REF |
| Hóa đơn mua/bán | account.move; account.move.line | DOC/REF |
| Đề nghị thanh toán | hr.expense.sheet | DOC |
| Thanh toán | account.payment | DOC |
| Đối tác | res.partner | REF |
| Sản phẩm | product.template / product.product | REF |

Chuỗi truy vết nghiệp vụ: BO → SO → PAKD → PR → PO → Receipt/Bill; SO → Delivery → Customer Invoice. Receipt và Delivery không nhất thiết liên kết khóa ngoại trực tiếp; truy vết qua SO/PO, dòng sản phẩm, lô và stock move. Không đoán tên field quan hệ. SO/PO có thể có nhiều picking và invoice; PR có thể sinh nhiều PO; BO có nhiều SO. Cardinality thực tế cần xác minh (ngoại trừ chặn tạo PAKD trực tiếp lần hai theo DOC). Dùng record ID hoặc mã chứng từ thu được tại runtime để mở đúng bản ghi; không tìm theo tên sản phẩm đơn lẻ.

# 8. Business rules và thông báo lỗi theo DOC

| ID | Rule hoặc thông báo | Hành động kiểm thử |
|---|---|---|
| BR01 | Khách hàng SO phải trùng khách hàng dòng BO | Thử khách khác; xác minh thông báo |
| BR02 | Không Confirm nếu dòng BO hết remaining | Thử hợp đồng hết hạn mức; thời điểm trừ cần xác minh |
| BR03 | Đơn thép yêu cầu Barem và Manufacturer trước Create Job Cost Sheet | Bỏ lần lượt mỗi trường |
| BR04 | Job Cost Sheet already created for this Sale Order. | Tạo lần hai; nút ẩn/chặn |
| BR05 | Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased | Chọn vật tư không mua được |
| BR06 | Please create some requisition lines. | PR không có dòng |
| BR07 | Please enter atleast one vendor on Requisition Lines for Requisition Action Purchase | Dòng purchase thiếu NCC |
| BR08 | Select Source location under the picking details. / Select Picking Type under the picking details. / Select Destination location under the picking details. | Thiếu dữ liệu kho (nhánh internal) |
| BR09 | Please fill 'Actual Movement Date' before validating | Validate không ngày thực tế |
| BR10 | No quantity available in stock with Lots/Serial Numbers '%s'! | Xuất lô không có tồn |
| BR11 | must be configured in automated valuation method! / Please enable Product Traceability | Kiểm tra cấu hình sản phẩm |
| BR12 | There is no invoiceable line | Tạo bill khi không có dòng đủ điều kiện |
| BR13 | Invoices can only be created from confirmed sales orders. | Lập invoice khi SO nháp |
| BR14 | Storable and consumable products are invoiced from their deliveries: use 'Create Invoice from Deliveries'. | Thử nút Create Invoice chuẩn nếu hiện |
| BR15 | transfers belong to another partner / invoice date is before the done date of transfers | Chọn sai đối tác/ngày hóa đơn trước giao |
| BR16 | Không xóa SO đã gửi hoặc xác nhận nếu chưa hủy; không hủy SO bị khóa | Test quyền và trạng thái trên dữ liệu riêng |

Thông báo rút gọn ở một số dòng; không dùng làm exact string locator trước khi xác minh bản dịch UAT. Tất cả rule trên lấy từ DOC, không phải kết quả test trực tiếp.

# 9. Đối soát số lượng và giá trị

Fixture cơ bản: tồn đầu 0, mua/nhập/bán/xuất 60 tấn; giá mua 14 triệu, bán 15 triệu; không thuế/phí. Expected: PO 840 triệu; Receipt Done 60; tồn sau nhập 60; Delivery Done 60; tồn cuối 0; Invoice Draft 900 triệu; chênh lệch thương mại dự kiến 60 triệu. Không gọi là doanh thu/giá vốn đã ghi sổ khi invoice Draft hoặc chưa có bằng chứng JE.

Công thức kiểm soát đề xuất: tồn cuối = tồn đầu + nhập hoàn tất - xuất hoàn tất + các điều chỉnh ròng (theo phạm vi location). Số lượng dự kiến khác số lượng đã thực hiện; reserved khác done. Đối chiếu theo công ty, kho, location, product variant, UoM, lot và ngày. Không cộng kg và tấn trực tiếp. Kiểm tra PO Ordered/Received/Billed; SO Ordered/Delivered/Invoiced; BO remaining; PR requested/ordered/remaining; PAKD planned/actual nếu field tồn tại. Với invoice Draft cần phân biệt số đã lập chứng từ với số đã Post. Không giả định tất cả chỉ tiêu bằng nhau trong giao từng phần, trả hàng hoặc giao dịch lệch kỳ.

# 10. Các điểm bắt buộc xác minh trước automation

| ID | Vấn đề | Evidence cần thu |
|---|---|---|
| V01 | BO menu, model, nút xác nhận và wizard tạo SO | UI, URL action, metadata, state |
| V02 | SO Confirm trước/sau PAKD và PR | Workflow UI, nút hiện theo từng state |
| V03 | Create PR khi Draft hay Approved | Điều kiện view/code và thực hành hai trạng thái |
| V04 | Quyền Confirm/Approve PAKD | Nhóm quyền, tài khoản thực tế |
| V05 | PO tạo từ PR hay nhập tay; trạng thái PO mới sinh và gom NCC | Chứng từ liên kết, wizard |
| V06 | Hóa đơn đầu vào trước hay sau Receipt | Tách nhập metadata, Draft, Post, Validate; tên nút |
| V07 | Mỗi giao dịch theo ngày dùng hóa đơn nào làm căn cứ | Người vận hành, ví dụ hồ sơ đã ẩn dữ liệu nhạy cảm |
| V08 | YCMH Received và nhãn receive | State, ai bấm, tự động hay thủ công |
| V09 | Mua thiếu/thừa, giao thiếu, backorder, tồn âm | Kịch bản UAT và dung sai |
| V10 | Hủy/sửa PO/SO/PAKD/PR, amendment và đồng bộ dây chuyền | Test riêng từng nhánh, code nếu có |
| V11 | Create Invoice trên PAKD vs Create Invoice from Deliveries | Billable Method, chống lập trùng |
| V12 | Giá vốn, ngày chứng từ và JE theo phương pháp định giá | Cấu hình sản phẩm, bút toán, stock valuation |
| V13 | Quyền Kinh doanh xuất kho/tạo bill nháp; Cung ứng nhập kho/ghi bill | Login từng role, record rules, multi-company |
| V14 | Quy trình thu chi và phát hành HĐĐT | Tài liệu FRM, môi trường sandbox |
| V15 | Barem, Manufacturer và UoM tính tiền | Field metadata, công thức, ví dụ đối chiếu |
| V16 | Menu kho, label tiếng Việt và selector | UI thực tế, DOM, ảnh chụp |

# 11. Test catalog (PROPOSED)

| Test ID | Scenario | Expected / yêu cầu kiểm chứng |
|---|---|---|
| SCM-E2E-001 | Happy path 60 tấn mua đủ bán đủ | Truy vết toàn chuỗi; invoice bán Draft; tồn cuối 0 |
| SCM-002 | Nhiều SO từ BO | Không vượt hạn mức theo rule thực tế |
| SCM-003 | SO khách khác BO | Chặn theo BR01 |
| SCM-004 | BO hết lượng | Chặn Confirm theo BR02 |
| SCM-005 | Thiếu Barem / Manufacturer | Chặn PAKD theo BR03 |
| SCM-006 | Tạo PAKD lần hai | Ẩn nút hoặc báo lỗi BR04 |
| SCM-007 | Create PR theo từng trạng thái PAKD | Discovery V03, không hardcode trước |
| SCM-008 | PR thiếu NCC/không có dòng | BR06/07 |
| SCM-009 | PR có cả internal và purchase | Sinh đúng loại chứng từ, liên kết đúng |
| SCM-010 | PR nhiều NCC | Kiểm tra gom/tách PO theo thực tế |
| SCM-011 | Nhập 40/60 tấn | Receipt Done 40; phần thiếu và backorder xác minh |
| SCM-012 | Nhập vượt 60 | Dung sai/approval hoặc chặn theo cấu hình |
| SCM-013 | Xuất 40/60 tấn | Delivery Done 40; invoice theo phiếu đã giao |
| SCM-014 | Một SO nhiều phiếu xuất | Chọn đúng phiếu, kiểm soát invoice trùng |
| SCM-015 | Validate không Actual Movement Date | BR09 |
| SCM-016 | Xuất sai lô/thiếu tồn | BR10, hàng không lô là discovery |
| SCM-017 | Invoice trước ngày giao | BR15 |
| SCM-018 | Invoice khác đối tác | BR15 |
| SCM-019 | Giá mua thực tế khác PAKD | Đối chiếu planned/actual nếu có field, không khẳng định sync |
| SCM-020 | Hủy/amend SO đã có PO hoặc giao hàng | Discovery tác động downstream |
| SCM-021 | Trả NCC/khách hàng | Phiếu return, ảnh hưởng tồn/bill/invoice; xác minh rule |
| SCM-022 | Quyền sai vai trò | Chặn hoặc không hiện nút theo ACL/record rule thực tế |
| SCM-023 | Đổi công ty | Không truy cập sai phạm vi; tránh lẫn chứng từ |
| SCM-024 | Thanh toán và Post invoice | Suite FRM mở rộng, không bắt buộc happy path Draft |

# 12. Hướng dẫn Claude xây dựng Playwright

## 12.1. Nguyên tắc

Đây là thiết kế đề xuất, không phải code đã chạy. Dùng repo hiện có, đọc package/config, fixtures và conventions trước khi thêm test. Nếu chưa có framework, thiết kế Page Object theo chứng từ và reusable workflow. Không bịa selectors. Khám phá qua getByRole/getByLabel và DOM thực; selector có scope trên form/modal, testid ổn định nếu có. Không mặc định tiếng Anh vì UI có thể là tiếng Việt; kiểm tra locale. Tránh sleep cứng, XPath tuyệt đối, nth tùy tiện, forced clicks, thao tác trực tiếp DB để bỏ qua business rule. Chỉ dùng RPC/API chuẩn bị fixture hoặc đối soát nếu được cấp quyền và phù hợp quy định test.

Tách tài khoản Kinh doanh, Cung ứng, người duyệt, kế toán; dùng storageState riêng nếu repo hỗ trợ. Credentials qua environment/secret store; không commit mật khẩu, cookie, token. Kiểm tra BASE_URL thuộc UAT, công ty, kho, ngày nghiệp vụ trước chạy. Không gửi email thật, không thực hiện ngân hàng hoặc HĐĐT thật. Test dữ liệu có run ID riêng, không dùng chứng từ vận hành. Cleanup theo nghiệp vụ hợp lệ hoặc reset DB test được phép; không xóa chứng từ Done/Post tùy tiện.

## 12.2. Cấu trúc tham chiếu (không bắt buộc thay repo)

```text
knowledge/XBOSS_SCM_E2E_KNOWLEDGE.md
fixtures/scm-data.ts
pages/scm/blanket-order.page.ts
pages/scm/sale-order.page.ts
pages/scm/job-costing.page.ts
pages/scm/purchase-requisition.page.ts
pages/scm/purchase-order.page.ts
pages/scm/stock-picking.page.ts
pages/scm/invoice.page.ts
workflows/scm-e2e.workflow.ts
tests/scm/scm-happy-path.spec.ts
tests/scm/scm-exceptions.spec.ts
tests/scm/scm-access.spec.ts
```

## 12.3. Pseudocode điều phối

```text
preflight(UAT, company, warehouse, roles, masterData, runId)
BO = sales.createBlanketOrder(fixture)             # discover exact route and approval
SO = sales.createOrLinkSO(BO, fixture)             # verify BO relationship
PAKD = sales.createJobCostSheet(SO)
resolveVerifiedPAKDStateAndPRCreationOrder()       # V02, V03 required
PR = sales.createPR(PAKD)
approvers.confirmAndApprovePR(PR)
PO = procurement.createLinkedPO(PR)
procurement.confirmAndApprovePO(PO)
resolveVerifiedReceiptBillSequence()              # V06 required
receipt, bill = procurement.processInbound(PO)
assertReceiptDoneAndQty(receipt, 60)
assertInventoryDelta(+60)
ensureSOConfirmedAtVerifiedStage(SO)
delivery = sales.openDelivery(SO)
sales.fillActualMovementDateAndValidate(delivery)
assertDeliveryDoneAndQty(delivery, 60)
assertInventoryDelta(-60)
invoice = sales.createInvoiceFromDeliveries(SO, delivery)
assertInvoiceDraft(invoice)
assertInvoiceLinesAndTraceability(invoice, delivery, 60, 15000000)
assertNetInventoryDelta(0)
recordEvidence(BO, SO, PAKD, PR, PO, receipt, bill, delivery, invoice)
```

Nếu chưa resolve được V02/V03/V06, chỉ triển khai discovery tests, báo BLOCKED cho happy path. Không dùng pseudocode như thứ tự state đã được xác minh.

## 12.4. Assertion và evidence

Sau mỗi bước kiểm tra mã chứng từ, trạng thái, công ty, dữ liệu đầu vào, liên kết upstream/downstream, số lượng và lỗi UI. Đợi tín hiệu nghiệp vụ (state, smart button, wizard đóng, danh sách reload), không chỉ đợi page load. Lưu screenshot/trace khi fail, ghi step, role, record ID, URL đã xác minh, expected/actual; che PII và secrets. Nếu nút không hiện, kiểm tra state, quyền, công ty, loại sản phẩm, feature flag trước khi kết luận bug. Test báo PASS khi assertion thực chạy; FAIL khi sai kỳ vọng đã xác minh; BLOCKED khi thiếu quyền/dữ liệu/rule; NOT RUN khi chưa chạy. Không tuyên bố đã kiểm thử nếu chỉ sinh code.

# 13. Checklist bàn giao

- [ ] Xác minh BO menu, nút, model và cách tạo SO.
- [ ] Chốt thứ tự Confirm SO, PAKD và Create PR.
- [ ] Chốt cấp duyệt PR và quyền người duyệt.
- [ ] Chốt cách tạo PO từ PR và trạng thái PO ban đầu.
- [ ] Chốt luồng hóa đơn mua trước/sau nhập kho.
- [ ] Thực hành Receipt/Delivery với Actual Movement Date.
- [ ] Xác minh invoice từ Delivery và chống trùng.
- [ ] Đối soát số lượng, giá trị, dữ liệu liên kết và quyền.
- [ ] Thu evidence UAT; cập nhật lại các [VERIFY] kèm nguồn.
- [ ] Chỉ sau khi đủ evidence, chuẩn hóa happy path thành regression suite.

# 14. Giới hạn

File là bản tổng hợp kiến thức nghiệp vụ, không chứa code nguồn XBOSS, selector Playwright đã xác minh, dữ liệu production, hoặc test results. Phần BO, thứ tự PAKD/PR, inbound bill/receipt, thời điểm Confirm SO, quy tắc giá vốn và phân quyền cụ thể còn thiếu dữ liệu. Các test case là đề xuất, không phải kết quả đã chạy. Các nguồn nội bộ ngoài tài liệu quy trình cung ứng cho bán hàng mới được xác định vị trí, chưa đọc toàn văn. Không truy cập Intranet để suy đoán. Ưu tiên xác minh trên môi trường UAT và cập nhật file khi có bằng chứng mới.
