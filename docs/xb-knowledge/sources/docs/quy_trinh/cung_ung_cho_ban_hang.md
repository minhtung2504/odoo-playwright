---
title: Quy trình cung ứng cho bán hàng (từ báo giá đến xuất hóa đơn bán, kèm nhánh thanh toán nhà cung cấp)
linh_vuc: Bán hàng – Dự án & Thi công – Mua hàng – Kho – Kế toán & Tài chính
loai: quy_trinh
model: sale.order, job.costing, material.purchase.requisition, purchase.order, stock.picking, account.move, hr.expense.sheet, account.payment
do_tin_cay: Nháp tổng hợp từ các file model (chưa BA duyệt)
cap_nhat: 2026-11-27
---
# Quy trình cung ứng cho bán hàng

> **Lưu ý quan trọng:** Tài liệu này tổng hợp **chỉ** từ các file model trong `docs/` (bản nháp do Ollama sinh, chưa BA duyệt), chưa đối chiếu trên giao diện thật. Chỗ nào các file nguồn mâu thuẫn, thiếu, hoặc nguồn ghi `[?]` thì tài liệu đánh dấu **[?]** và đưa vào mục 9, không đoán. Số liệu ở mục 4 là **số giả định để minh họa**, không lấy từ dữ liệu thật.
>
> **Phần RFQ → PO → nhập kho → Vendor Bill → đề nghị thanh toán không chép lại ở đây.** Tài liệu này dùng lại [mua_hang_rfq_den_thanh_toan.md](mua_hang_rfq_den_thanh_toan.md) (gọi tắt là "tài liệu mẫu mua hàng") và chỉ nêu chỗ nối vào, chỗ ra khỏi nó.

## 1. Mục đích, phạm vi, người tham gia

**Mục đích:** hướng dẫn nhân viên theo dõi một đơn bán cần mua hàng về để giao: từ báo giá cho khách, lập phương án kinh doanh (PAKD) để chốt giá vốn, lập yêu cầu mua hàng, mua của nhà cung cấp, nhập kho, rồi xuất kho giao khách và xuất hóa đơn bán. Song song, bộ phận cung ứng làm đề nghị thanh toán cho nhà cung cấp.

**Phạm vi:** hàng hóa thương mại lưu kho, mua về để bán lại. **Ngoài phạm vi** (chỉ nhắc ở mục 6): hợp đồng khách hàng/IPC, hợp đồng thầu phụ, nhập khẩu và thông quan, mua liên công ty, đơn thuê bao, hợp đồng khung, đơn bán dạng dịch vụ không qua kho.

**Ai tham gia** (tên nhóm quyền lấy đúng theo file nguồn; vai trò cụ thể ghi **[?]** vì các file nguồn đều ghi "vai trò từng nhóm chưa xác định"):

| Vai trò nghiệp vụ | Nhóm quyền trong nguồn | Làm gì trong quy trình |
|---|---|---|
| Nhân viên kinh doanh | `User: Own Documents Only`, `User` (đơn bán) | Soạn và gửi báo giá, xác nhận đơn bán |
| Người lập PAKD | `job costing user`, `project manager` (nút Create Job Cost Sheet) | Tạo PAKD từ báo giá, xác nhận, duyệt |
| Người đề nghị mua hàng | `purchase requisition user` (nút Create PR), `user` (nút Confirm yêu cầu mua hàng) | Tạo và gửi yêu cầu mua hàng |
| Quản lý bộ phận | `Material Purchase Requistion Department Manager` (đúng chính tả trong nguồn) | Duyệt bước bộ phận |
| Người duyệt yêu cầu mua hàng, tạo PO | `Material Purchase Requisition User` | Duyệt bước 2, bấm Create Picking and PO |
| Nhân viên / quản lý mua hàng | `purchase user`, `purchase manager` | RFQ, xác nhận PO (chi tiết xem tài liệu mẫu mua hàng, mục 1) |
| Thủ kho | `User` nhóm kho | Xác nhận phiếu nhập kho và phiếu giao hàng (Validate) |
| Kế toán | `Billing`, `account invoice`, "Hiển thị đầy đủ tính năng kế toán" | Vào sổ hóa đơn mua và hóa đơn bán, thanh toán |
| Người đề nghị / người duyệt đề nghị thanh toán | `user`, `Team Approver` | Nhánh thanh toán nhà cung cấp (xem tài liệu mẫu mua hàng) |

## 2. Sơ đồ luồng

```mermaid
flowchart TD
    subgraph A["Nhánh A - Chuỗi cung ứng và bán hàng (luồng chính)"]
        A1["1. Quotation - Báo giá bán<br/>sale.order: Draft"] -->|Send by Email| A1b["Báo giá đã gửi - Sent"]
        A1 -->|"Create Job Cost Sheet<br/>(mỗi đơn chỉ 1 lần)"| A2["2. PAKD<br/>job.costing: Draft"]
        A1b -->|Create Job Cost Sheet| A2
        A2 -->|Confirm| A3["PAKD Đã xác nhận"]
        A3 -->|Approve| A4["PAKD Approved"]
        A2 -.->|"Create PR [?] chỉ Draft<br/>hay khác Draft (C1)"| A5
        A4 -.->|"Create PR [?] (C1)"| A5
        A5["3. Yêu cầu mua hàng<br/>material.purchase.requisition: New"] -->|Confirm| A6["Waiting Department Approval"]
        A6 -->|Department Approve| A7["Waiting IR Approval"]
        A7 -->|Approve| A8["Approved"]
        A8 -->|Create Picking and PO| A9["Picking / Purchase Created"]
        A9 -->|"sinh PO (dòng loại purchase)"| A10["4. RFQ - purchase.order<br/>(trạng thái khi sinh: [?] C5)"]
        A10 -->|"Send by Email / Confirm Order / Approve Order"| A11["5. Đơn mua hàng đã duyệt"]
        A11 -->|"tự sinh phiếu nhập"| A12["6. Nhập kho<br/>stock.picking: Validate"]
        A12 --> A13["7. Vendor Bill<br/>account.move: Nháp -> Đã vào sổ"]
        A12 -->|"hàng đã vào kho"| A15
        A1b -->|"Confirm - thời điểm [?] (C6)"| A14["Đơn bán đã xác nhận - sale"]
        A1 -.->|"Confirm - thời điểm [?] (C6)"| A14
        A14 -->|"tự sinh lệnh giao hàng"| A15["8. Xuất kho giao hàng<br/>stock.picking outgoing: Validate"]
        A15 --> A16["9. Hóa đơn bán<br/>Create Invoice from Deliveries -> Post"]
    end
    subgraph B["Nhánh B - Đề nghị thanh toán nhà cung cấp (song song)"]
        B1["B1. Đề nghị thanh toán<br/>hr.expense.sheet: Để Trình"] -->|Submit to Manager| B2["Đã Trình"]
        B2 -->|Approve| B3["Đã phê duyệt"]
        B2 -->|Refuse| BX["Bị từ chối"]
        B3 -->|Post Journal Entries| B4["Đã vào sổ"]
        B4 -->|Register Payment| B5["B2. Thanh toán<br/>account.payment"]
    end
    A13 ==>|"BẮT ĐẦU NHÁNH B: Vendor Bill đã vào sổ"| B1
    A11 -.->|"tùy chọn: tạm ứng trước (M6 trong tài liệu mẫu)"| B1
    A8 -.->|"tùy chọn: Request Employee Advance"| B1
    A13 -.->|"không có ràng buộc ngược lại với bước 8, 9 (C12)"| A15
```

Ghi chú sơ đồ: mũi tên liền là luồng chính, mũi tên chấm là đường chưa chắc hoặc tùy chọn, mũi tên đậm là điểm nối sang nhánh B. Hai việc **Confirm đơn bán** (nút nằm trên báo giá) và **nhập kho** là hai điều kiện độc lập, cùng phải xong thì mới giao hàng được; nguồn không nêu thứ tự giữa Confirm đơn bán với PAKD/yêu cầu mua hàng (C6).

**Nhánh B bắt đầu từ đâu và nối thế nào:** bắt đầu **sau bước 7** (Vendor Bill của nhà cung cấp đã vào sổ), cùng lúc với việc bước 8 (giao hàng) và bước 9 (hóa đơn bán) diễn ra. Nhánh B nối vào nhánh A **chỉ qua Vendor Bill** (đề nghị thanh toán lấy hóa đơn nhà cung cấp làm căn cứ; cách đưa bill vào đề nghị còn **[?]**, xem M6 trong tài liệu mẫu mua hàng). Nhánh B còn có hai điểm vào sớm hơn, dành cho **tạm ứng trước khi nhận hàng**: nút **Request Employee Advance** trên yêu cầu mua hàng (hiện khi Approved) và nút **Request Advance Payments** trên đơn mua (nguồn mô tả sơ lược, xem mục 5.3 tài liệu mẫu). Nguồn không có ràng buộc nào bắt giao hàng hay xuất hóa đơn bán phải chờ thanh toán nhà cung cấp, cũng không có ràng buộc ngược lại (C12).

## 3. Bảng từng bước

Menu ghi theo nhãn trong file menu nguồn; nhãn tiếng Anh nghĩa là bản dịch chưa có. Với các bước 4 đến 7 (RFQ → nhập kho → Vendor Bill) chỉ nêu tóm tắt, **chi tiết nút, lỗi, quyền xem tài liệu mẫu mua hàng, mục 3, dòng 1b đến 3b**.

| Bước | Người làm | Menu | Thao tác / nút bấm | Trạng thái trước → sau | Chứng từ sinh ra | Lỗi hay gặp (nguyên văn trong nguồn) |
|---|---|---|---|---|---|---|
| **1a. Soạn báo giá** | Nhân viên kinh doanh | Sales → Orders → Quotations (nhãn Anh) | Tạo mới; chọn Khách hàng, Địa chỉ lập hóa đơn và giao hàng, Kho hàng, Bảng giá, Điều khoản thanh toán, Mẫu báo giá, dòng sản phẩm; **Preview** để xem trước | (mới) → **Draft** (báo giá) | Báo giá (`sale.order`) | "Your quotation contains products from company … whereas your quotation belongs to company …"; "Subcontract products cannot be used on commercial sales orders."; "The customer must be equal to the blanket order lines customer" |
| **1b. Gửi báo giá** | Nhân viên kinh doanh | Trên form báo giá | **Send by Email** (hộp thoại soạn mail). Điều kiện hiện nút ghi mâu thuẫn (C7) | Draft → **Sent** (**[?]**, nguồn không ghi rõ chuyển trạng thái) | Email báo giá | – |
| **2. Lập PAKD từ báo giá** | Người lập PAKD (`job costing user`, `project manager`) | Trên form báo giá: nút **Create Job Cost Sheet**; xem lại ở Jobs → Job Costs → Job Cost Sheets | Bấm nút. Hệ thống sinh PAKD từ các dòng sản phẩm (trừ dòng ghi chú, dòng phân đoạn), lấy Tên, Số thứ tự, Đối tác, Đơn bán, Dự án, Loại hình kinh doanh; chọn mẫu in theo loại đơn (thép hoặc vật liệu khác). **Mỗi đơn bán chỉ tạo được một lần** (C2) | Báo giá (không đổi) → PAKD **Draft** (nguồn ghi "chưa xác định [?]", mặc định của PAKD là Draft) | PAKD (`job.costing`), tiền tố số `COST-SHEET/` | "Job Cost Sheet already created for this Sale Order."; "Steel orders require Barem and Manufacturer on every order line before creating the Job Cost Sheet. Please fill in the following lines: …" |
| **3a. Hoàn thiện và xác nhận PAKD** | Người lập PAKD | Jobs → Job Costs → Job Cost Sheets | Nhập các trường bắt buộc: Tên, Khách hàng, Customer Invoice Billable Method (mặc định "Dựa trên số lượng hóa đơn nhà cung cấp"); chỉnh Direct Materials, Direct Labours, Direct Overheads; **Confirm** | Draft → **Đã xác nhận**. Từ lúc này khóa sửa tên, khách hàng, các dòng chi phí trực tiếp | – | Nguồn không nêu lỗi riêng cho nút Confirm |
| **3b. Duyệt PAKD** | Người duyệt PAKD (nhóm: nguồn ghi "chưa xác định [?]") | Trên form PAKD | **Approve** | Đã xác nhận → **Approved** | – | – |
| **4. Lập yêu cầu mua hàng từ PAKD** | Người đề nghị mua hàng (`purchase requisition user`) | Trên form PAKD: nút **Create PR**; xem lại ở Requisitions → Purchase Requisition → Purchase Requisitions hoặc Jobs → Materials / BOQ → Material Requisitions/ BOQ | Bấm **Create PR**; hệ thống mở cửa sổ yêu cầu mua hàng với dữ liệu mặc định liên kết PAKD. Trạng thái PAKD được phép bấm: mâu thuẫn (C1). Bấm xong có tự điền dòng vật tư và có phải Lưu không: **[?]** | PAKD (không đổi) → yêu cầu mua hàng **New** | Yêu cầu mua hàng (`material.purchase.requisition`), tiền tố số `EPR` | "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased: - %s Please select an alternative Material." |
| **5a. Gửi yêu cầu mua hàng** | Người đề nghị (`user`) | Trên form yêu cầu mua hàng | **Confirm**: kiểm tra số lượng so với kế hoạch vật tư, ghi Người xác nhận, Ngày xác nhận, Ngày gửi | New → **Waiting Department Approval** | – | Lỗi khi vượt kế hoạch vật tư: nguồn không ghi nguyên văn (**[?]**) |
| **5b. Duyệt bộ phận** | Quản lý bộ phận | Trên form | **Department Approve** | Waiting Department Approval → **Waiting IR Approval** | – | – |
| **5c. Duyệt mua hàng** | `Material Purchase Requisition User` | Trên form | **Approve**: ghi Ngày phê duyệt, Người phê duyệt, cập nhật số lượng trên kế hoạch vật tư | Waiting IR Approval → **Approved** | – | – |
| **5d. Từ chối / hủy** | Như từng bước | Trên form | **Reject** (khi chờ duyệt bộ phận, chờ duyệt, đã duyệt); **Cancel** (khi New); **Reset to Draft** | Xem mục 5.3 | – | – |
| **6. Sinh đơn mua hàng** | `Material Purchase Requisition User` | Trên form yêu cầu mua hàng | **Create Picking and PO** (hoặc tách hai nút **Create Picking**, **Create PO**; nút **Compare** để so sánh nhà cung cấp). Dòng loại *internal* sinh phiếu xuất kho nội bộ, dòng loại *purchase* sinh đơn mua; đơn mua nhận loại hình kinh doanh từ yêu cầu. Mỗi dòng mua phải có nhà cung cấp | Approved → **Picking / Purchase Created** | Đơn mua hàng (`purchase.order`), phiếu nội bộ nếu có dòng internal. Trạng thái đơn mua khi mới sinh: **[?]** (C5) | "Please create some requisition lines."; "Please enter atleast one vendor on Requisition Lines for Requisition Action Purchase"; "Select Source location under the picking details."; "Select Picking Type under the picking details."; "Select Destination location under the picking details." |
| **7a. Gửi RFQ, xác nhận, duyệt PO** | Nhân viên mua hàng; người duyệt đơn | Purchase → Orders → Requests for Quotation (nhãn Anh) | Như tài liệu mẫu mua hàng, dòng **1b, 1c, 1d**: Send by Email, Confirm Order, Approve Order | RFQ → RFQ đã gửi → To Approve (**[?]**, M2 trong tài liệu mẫu) → **Đơn mua hàng** | Phiếu nhập kho (tự sinh khi duyệt) | Xem tài liệu mẫu |
| **7b. Nhập kho** | Thủ kho | Kho → Hoạt động → Lệnh chuyển hàng (đường dẫn **[?]**) | Như tài liệu mẫu, dòng **2**: điền số lượng thực nhận, **Validate**; có thể phải bấm **Fill Actual Movement Date** trước | Phiếu: → **Hoàn tất**; PO: Chưa nhận → Đã nhận một phần → Đã nhận hết | Lệnh chuyển hàng nhập kho; tồn kho tăng | "Please fill 'Actual Movement Date' before validating…"; "No quantity available in stock with Lots/Serial Numbers '%s'!" |
| **7c. Nhập Vendor Bill** | Kế toán (`Billing`) hoặc nhân viên mua hàng | Trên đơn mua: **Create Bill from Receipts** (hàng lưu kho) | Như tài liệu mẫu, dòng **3a, 3b**: tạo bill nháp, kiểm tra, **Post** | Bill: Nháp → **Đã vào sổ** | Hóa đơn nhà cung cấp (`account.move`) | "There is no invoiceable line…"; "The accounting date must be after the receipt date…" |
| **7d. Yêu cầu mua hàng nhận hàng** | **[?]** | Trên form yêu cầu mua hàng | Nút **Received** (hiện khi Picking / Purchase Created). Ai bấm và khi nào: nguồn ghi "[?]" (C10) | Picking / Purchase Created → nhãn **"Đã giải ngân"** (giá trị kỹ thuật `receive`, nhãn lạ, **[?]**) | – | – |
| **8a. Xác nhận đơn bán** | Nhân viên kinh doanh | Trên form đơn bán | **Confirm**. Thời điểm so với các bước 2 đến 7: **[?]** (C6) | Draft hoặc Sent → **sale** (đơn bán hàng); hệ thống kích hoạt quy tắc tồn kho cho dòng không phải chi phí, sinh lệnh giao hàng | Lệnh giao hàng (`stock.picking`, loại giao đi); ngày xác nhận | "Cannot confirm order %s as one of the lines refers to a blanket order that has no remaining quantity."; "The following orders are not in a state requiring confirmation: %s"; "A confirmed sales order requires a confirmation date." |
| **8b. Xuất kho giao hàng** | Thủ kho (`User` nhóm kho) | Xem từ đơn bán: nút **Xem lệnh giao hàng** (`action_view_delivery`); menu Kho → Hoạt động → Lệnh chuyển hàng (**[?]**) | **Check Availability** (kiểm tra khả năng đáp ứng), điền số lượng giao, **Fill Actual Movement Date**, **Validate**; in phiếu giao bằng **Print** | Nháp/Đang chờ/Sẵn sàng → **Hoàn tất**; tồn kho giảm | Lệnh chuyển hàng giao đi hoàn tất | "Please fill 'Actual Movement Date' before validating. Use the 'Fill Actual Movement Date' button to set the delivery date."; "No quantity available in stock with Lots/Serial Numbers '%s'!"; "The product '%(product)s' of the transfer '%(picking)s' must be configured in automated valuation method!"; "Please enable Product Traceability on %s product!" |
| **9. Xuất hóa đơn bán** | Kế toán (`Billing`) hoặc nhân viên kinh doanh | Trên đơn bán: **Create Invoice from Deliveries** (hoặc **Create Invoices from Deliveries**) | Mở hộp thoại tạo hóa đơn từ các lệnh giao hàng đã xong, chọn phiếu giao, tạo hóa đơn nháp; sau đó **Post** (hoặc **Confirm**) trên hóa đơn. Nút **Create Invoice** chuẩn của Odoo có thể báo phải dùng nút "from Deliveries" khi hàng lưu kho | Hóa đơn: Nháp → **Đã vào sổ**; đơn bán: trạng thái hóa đơn → đã xuất (nhãn **[?]**) | Hóa đơn bán (`account.move`, loại khách hàng); liên kết phiếu giao qua trường "Receipts / Deliveries" | "Invoices can only be created from confirmed sales orders."; "Storable and consumable products are invoiced from their deliveries: use 'Create Invoice from Deliveries'."; "%(move)s: transfers %(pickings)s belong to another partner than %(partner)s."; "%(move)s: the invoice date %(date)s is before the done date of transfers %(pickings)s." |
| **B1. Lập, trình, duyệt, vào sổ đề nghị thanh toán** | Người đề nghị; quản lý trực tiếp/`Team Approver`; kế toán | Kế toán → Tạm ứng & Thanh toán & Hoàn ứng → Đề nghị thanh toán | **Bắt đầu sau bước 7c.** Như tài liệu mẫu mua hàng, dòng **4a đến 4d**: tạo đề nghị, Submit to Manager, Approve, Post Journal Entries | Để Trình → Đã Trình → Đã phê duyệt → Đã vào sổ | `hr.expense.sheet` | Xem tài liệu mẫu, dòng 4a đến 4d |
| **B2. Thanh toán nhà cung cấp** | Kế toán | Trên form đề nghị | Như tài liệu mẫu, dòng **5**: Register Payment / Create Payment, Confirm | Đã vào sổ → Hoàn tất (điều kiện **[?]**, M12 trong tài liệu mẫu) | Phiếu thanh toán (`account.payment`) | Xem tài liệu mẫu, dòng 5 |

## 4. Kịch bản ví dụ xuyên suốt

> **Toàn bộ số liệu dưới đây là giả định minh họa**, không lấy từ dữ liệu thật. Thuế suất, nhóm quyền cụ thể, thứ tự bấm Confirm đơn bán cần BA xác nhận. Nhà cung cấp và mặt hàng dùng lại kịch bản của tài liệu mẫu mua hàng để hai tài liệu khớp số.

**Tình huống:** Công ty TNHH Xây dựng Bình Minh (khách hàng) mua **100 bao xi măng**, giá bán **110.000 đ/bao**, thuế GTGT 10% (giả định). Công ty mua hàng của **Công ty TNHH Vật liệu An Phát** với giá **90.000 đ/bao**.

| Bước | Diễn biến | Số liệu | Trạng thái sau |
|---|---|---|---|
| 1 | Nhân viên kinh doanh lập báo giá cho Bình Minh, bấm **Send by Email** | 100 × 110.000 = 11.000.000 trước thuế; thuế 1.100.000; **tổng 12.100.000** | Báo giá **Draft → Sent** (**[?]**) |
| 2 | Người lập PAKD bấm **Create Job Cost Sheet** trên báo giá. Hệ thống tạo PAKD, báo giá không tạo thêm được PAKD lần nữa | Dòng chi phí vật tư: 100 bao × 90.000 = **9.000.000** | PAKD **Draft** |
| 3 | Bổ sung chi phí khác nếu có (giả định không có), bấm **Confirm** rồi **Approve** | Giá vốn 9.000.000; chênh lệch dự kiến 11.000.000 − 9.000.000 = 2.000.000 (giả định, chưa tính chi phí vận chuyển) | PAKD **Đã xác nhận → Approved** |
| 4 | Người đề nghị bấm **Create PR** trên PAKD (trạng thái cho phép bấm: **[?]**, C1); mở yêu cầu mua hàng | 100 bao xi măng, nhà cung cấp An Phát | Yêu cầu mua hàng **New** |
| 5 | **Confirm**; quản lý bộ phận **Department Approve**; người duyệt **Approve** | Số lượng 100 nằm trong kế hoạch vật tư (giả định) | **Waiting Department Approval → Waiting IR Approval → Approved** |
| 6 | Bấm **Create Picking and PO** | 1 đơn mua 100 bao × 90.000 = 9.000.000 trước thuế; thuế 900.000; **tổng 9.900.000** (trùng tài liệu mẫu mua hàng) | Yêu cầu: **Picking / Purchase Created**; đơn mua mới sinh (trạng thái **[?]**) |
| 7 | Nhân viên mua hàng gửi RFQ, **Confirm Order**; người duyệt **Approve Order** | 9.900.000 trong hạn mức (giả định) | Đơn mua hàng đã duyệt, sinh phiếu nhập kho |
| 8 | Kho nhận đợt 1: 60 bao, **Validate**; đợt 2: 40 bao, **Validate** | 60 + 40 = 100/100 | PO **Đã nhận một phần → Đã nhận hết**; tồn kho 100 bao |
| 9 | Kế toán **Create Bill from Receipts**, kiểm tra, **Post** | Vendor Bill 9.900.000 | Bill **Đã vào sổ**. **Từ đây nhánh B bắt đầu** |
| 10 | Khách đồng ý, nhân viên kinh doanh bấm **Confirm** đơn bán (thứ tự giả định đặt ở đây, xem C6) | Tổng 12.100.000 | Báo giá → **sale**; sinh lệnh giao hàng |
| 11 | Thủ kho **Check Availability**, điền ngày di chuyển thực tế, **Validate** phiếu giao: giao đủ 100 bao | Tồn kho 100 → 0 | Phiếu giao **Hoàn tất** |
| 12 | Kế toán bấm **Create Invoice from Deliveries**, chọn phiếu giao, tạo hóa đơn, **Post** | Hóa đơn bán 12.100.000 (11.000.000 + thuế 1.100.000); ngày hóa đơn không trước ngày hoàn tất phiếu giao | Hóa đơn bán **Đã vào sổ** |
| B | Song song từ bước 9: người đề nghị lập **Đề nghị thanh toán** cho bill An Phát 9.900.000, trình, duyệt, vào sổ, rồi kế toán **Register Payment** | Chi 9.900.000 cho An Phát (chi tiết bước và lỗi: tài liệu mẫu mua hàng, mục 4, bước 7 đến 9) | Phiếu thanh toán sinh ra; không ảnh hưởng bước 11, 12 |

Bút toán Nợ/Có từng bước: nguồn chỉ ghi "ghi nhận theo trường cấu hình", **không nêu tài khoản cụ thể**, nên tài liệu không liệt kê (C14).

## 5. Điểm kiểm soát

### 5.1 Phân quyền
- **Đơn bán:** `User: Own Documents Only` xem, sửa, tạo; `User` xem, sửa; `Billing` xem, sửa; Portal chỉ xem; `Administrator` toàn quyền. Dữ liệu lọc theo công ty đang chọn. Lock/Unlock thuộc quản lý bán hàng (`sales_team.group_sale_manager`; trong bản doc nghiệp vụ ghi `Administrator`, lệch nhau, C13).
- **Create Job Cost Sheet:** `job costing user` hoặc `project manager` (bản kỹ thuật); bản doc nghiệp vụ ghi `job costing user, Administrator` (C13).
- **PAKD:** nhiều nút Confirm, Approve, Done, Cancel, Reset to Draft **không ghi nhóm quyền** trong nguồn, nghĩa là có thể ai cũng bấm được (**[?]**, C8). **Create PR** thuộc `purchase requisition user`. **Create Invoice** trên PAKD thuộc `Administrator` (doc nghiệp vụ) hoặc `project manager` (bản kỹ thuật).
- **Yêu cầu mua hàng:** Confirm và Cancel: `user`; Department Approve: nhóm quản lý bộ phận; Approve, Create Picking and PO, Create PO, Create Picking, Compare: `Material Purchase Requisition User`; Reject: quản lý bộ phận, người duyệt hoặc `purchase requisition manager`. Nút **Reset to Draft không có nhóm quyền** (nguồn gắn cờ HT-PUR-01, cần hỏi khách). Dữ liệu: người dùng thường chỉ thấy bản ghi của mình, nhóm mua hàng thấy tất cả.
- **Mua hàng, nhập kho, Vendor Bill, đề nghị thanh toán:** xem tài liệu mẫu mua hàng, mục 5.1.
- **Phiếu giao hàng:** `User`, `Administrator` toàn quyền; `User: Own Documents Only` không xóa; `material delivery user` và Portal chỉ xem. Validate thuộc `User`.
- **Hóa đơn bán:** `Billing` thực hiện Post, Confirm, Cancel, Reset to Draft.

### 5.2 Chặn và khóa chỉnh sửa
- **PAKD:** chỉ sửa tên, mô tả, khách hàng, dự án, các dòng chi phí trực tiếp khi **Draft**; từ Đã xác nhận trở đi khóa hết. Xóa được khi Draft hoặc Canceled. Không xóa PAKD đang có tạm ứng nhân viên hoặc chi phí liên quan: "You cannot delete a Job Costing that has related Employee Advances." / "...related Expenses."
- **PAKD ràng buộc sản phẩm:** chỉ sản phẩm đã đánh dấu "Có thể mua" mới đi tiếp sang yêu cầu mua hàng.
- **Mỗi đơn bán một PAKD:** nút Create Job Cost Sheet ẩn khi số PAKD > 0 (C2).
- **Đơn bán thép:** bắt buộc đủ Barem và Nhà sản xuất trên mọi dòng trước khi tạo PAKD.
- **Yêu cầu mua hàng:** "You can not delete Purchase Requisition which is not in draft or cancelled or rejected state."; khóa sửa nhà cung cấp trên dòng ngoài các trạng thái New, Approved, Picking / Purchase Created; Reset to Draft chặn ở Đã hủy, Rejected, Đã giải ngân (theo nút ghi trong nguồn, xem C9).
- **Đơn bán:** "You can not delete a sent quotation or a confirmed sales order. You must first cancel it."; "You cannot cancel a locked order. Please unlock it first."; khóa Điều khoản và điều kiện, Ngày hết hạn, Chữ ký online khi đơn đã sale, done hoặc cancel; khóa Sổ nhật ký hóa đơn khi đã có hóa đơn.
- **Hóa đơn bán:** không cho ngày hóa đơn trước ngày hoàn tất phiếu giao; phiếu giao phải cùng đối tác với hóa đơn.
- Khóa chỉnh sửa ở đơn mua, phiếu nhập, Vendor Bill, đề nghị thanh toán: xem tài liệu mẫu mua hàng, mục 5.2.

### 5.3 Ngoại lệ

| Tình huống | Cách xử lý theo nguồn | Còn thiếu / cần kiểm tra |
|---|---|---|
| **Hủy PAKD** | **Cancel** khi Draft, Đã xác nhận hoặc Approved → Đã hủy; **Reset to Draft** đưa về Draft. Cả hai không hoàn tác được | Hủy PAKD có kéo hủy yêu cầu mua hàng, đơn mua đã sinh không: **[?]** (C11). Sau khi hủy, đơn bán có tạo lại được PAKD không (số PAKD tính cả bản đã hủy?): **[?]** (C2) |
| **Sửa PAKD đã duyệt** | **Create Revision** tạo phiên bản mới đánh số `[số gốc]-REV[n]`, bản mới ở Draft; **Update Quotation** (hiện khi Approved) hỏi "Update Sale Price?" rồi cập nhật giá bán trên báo giá | Update Quotation cập nhật chiều nào, ghi đè giá nào: **[?]** (C4) |
| **Hủy yêu cầu mua hàng** | **Cancel** chỉ khi New; **Reject** khi Waiting Department Approval, Waiting IR Approval hoặc Approved; **Reset to Draft** đưa về New (ví dụ sau Reject) | Hủy khi đã sinh đơn mua (trạng thái Picking / Purchase Created): nguồn không có nút nào, **[?]** (C11) |
| **Hủy đơn mua** | Theo tài liệu mẫu mua hàng, mục 5.3 (chặn khi đã có bill đã vào sổ hoặc đã nhận hàng) | – |
| **Mua thiếu** (nhận ít hơn đặt) | Theo tài liệu mẫu mua hàng, mục 5.3; bill lập theo số lượng đã nhận. Số lượng "đã đặt" và "còn lại cần đặt" trên dòng yêu cầu mua hàng tự tính từ các dòng đơn mua không bị hủy, nên có thể tạo thêm đơn cho phần thiếu | Có tạo thêm đơn mua cho phần thiếu hay đợi backorder, ai quyết: **[?]** (C3) |
| **Mua thừa** | Không có thông tin trong nguồn | Có cho nhận vượt, hàng thừa vào kho rồi bán tiếp hay trả lại: **[?]** (C3) |
| **Giao thiếu khách** (kho chưa đủ hoặc giao từng đợt) | Phiếu giao có **Check Availability** (kiểm tra khả năng đáp ứng), **Unreserve**; điền số lượng thực giao rồi **Validate**. Hóa đơn bán lập từ các phiếu giao đã xong nên chỉ tính phần đã giao | Phần còn lại tự thành phiếu chờ (backorder) hay phải tạo tay: **[?]** (C3). Nút **Create Transfer** có trên phiếu nhưng nguồn không giải thích |
| **Hàng chưa về kho nhưng khách cần giao** | Không có nút cho phép giao khi chưa nhập; lỗi "No quantity available in stock with Lots/Serial Numbers '%s'!" khi theo dõi theo lô/số series | Với hàng không theo lô, cho giao âm kho hay không: **[?]** |
| **Khách trả hàng** | Phiếu giao có nút **Return** (bảng nút: ẩn khi trạng thái khác Hoàn tất, tức chỉ hiện khi đã Hoàn tất; phần hướng dẫn ghi ngược lại, C9) và **Xem trả hàng**; hóa đơn bán đã vào sổ có thể **Cancel**, **Reset to Draft**, **Reverse Entry** (bản chất là hóa đơn điều chỉnh/ghi giảm) | Quy trình trả hàng khách và ghi giảm hóa đơn bán không có trong nguồn (C9) |
| **Trả hàng nhà cung cấp** | Theo tài liệu mẫu mua hàng, mục 5.3 và M9 | – |
| **Hủy báo giá / đơn bán** | **Cancel** (điều kiện hiện nút ghi "theo điều kiện trên màn hình"); **Set to Quotation** đưa về báo giá; **Lock/Unlock** | Hủy đơn bán đã giao hàng hoặc đã có hóa đơn: nguồn không nêu (C11) |
| **Sửa đơn bán đã xác nhận** | **Create Amendment** (chỉ khi sale hoặc done): sinh chứng từ sửa đổi, số phiên bản tăng 1 | Sửa đổi có đồng bộ lại PAKD, yêu cầu mua hàng không: **[?]** (C11) |
| **Giá bán sai hoặc đổi giá** | **Update Prices** (khi bảng giá đổi) và **Update Taxes** trên đơn bán | – |

## 6. Nhánh phụ không nằm trong luồng chính (chỉ nhắc)
- **Hóa đơn bán từ PAKD:** PAKD có nút **Create Invoice** (hiện khi Đã xác nhận, Approved hoặc Hoàn tất; thuộc module tiến độ thanh toán của PAKD) và trường *Customer Invoice Billable Method* với ba giá trị: theo số lượng mua thực tế, theo số lượng hóa đơn nhà cung cấp (mặc định), hoặc hóa đơn thủ công. Đây có thể là một đường xuất hóa đơn bán khác với "Create Invoice from Deliveries" (C4).
- **Tạm ứng:** nút Advance Payment, Register Payment trên đơn bán (tạm ứng của khách); Request Employee Advance trên yêu cầu mua hàng; Request Advance Payments trên đơn mua.
- **Hợp đồng khách hàng, IPC, khoản giữ lại, hợp đồng liên danh, đơn thuê bao:** các nút Create Customer IPC, Task Deliverable, Renew, Upsell, Close và liên quan.
- **Hóa đơn điện tử đầu ra:** có model `einvoice_vn` (hóa đơn đầu vào); hóa đơn điện tử bán ra không có trong nguồn đã đọc.
- **Hợp đồng thầu phụ, nhập khẩu và thông quan, phí về kho, mua liên công ty:** xem mục 6 tài liệu mẫu mua hàng.

## 7. Link các file model liên quan

| Bước | File tài liệu nghiệp vụ | Hồ sơ kỹ thuật |
|---|---|---|
| 1. Báo giá, xác nhận đơn bán, tạo PAKD, hóa đơn bán từ phiếu giao | [sale_order.md](../ban_hang/models/sale_order.md) (nhãn tiêu đề trong file ghi nhầm là "Đơn mua hàng", C13), [sale_order_line.md](../ban_hang/models/sale_order_line.md), [sale_amendment.md](../ban_hang/models/sale_amendment.md), menu [ban_hang.md](../ban_hang/menus/ban_hang.md) | [_tech/ban_hang/sale_order.md](../_tech/ban_hang/sale_order.md), [_tech/SCM/sale_order_line.md](../_tech/SCM/sale_order_line.md) |
| 2, 3. PAKD | [job_costing.md](../du_an_thi_cong/models/job_costing.md), [job_costing_standard.md](../du_an_thi_cong/models/job_costing_standard.md), [budget_job_costing.md](../du_an_thi_cong/models/budget_job_costing.md), menu [du_an_thi_cong.md](../du_an_thi_cong/menus/du_an_thi_cong.md) | [_tech/du_an_thi_cong/job_costing.md](../_tech/du_an_thi_cong/job_costing.md) |
| 4, 5. Yêu cầu mua hàng | [material_purchase_requisition.md](../mua_hang/models/material_purchase_requisition.md), [purchase_requisition_line.md](../mua_hang/models/purchase_requisition_line.md), [material_requisition.md](../mua_hang/models/material_requisition.md) | [_tech/PMS/material_purchase_requisition.md](../_tech/PMS/material_purchase_requisition.md) |
| 6, 7. RFQ, đơn mua, nhập kho, Vendor Bill | Xem [tài liệu mẫu mua hàng](mua_hang_rfq_den_thanh_toan.md), mục 7: [purchase_order.md](../mua_hang/models/purchase_order.md), [nen_purchase_order.md](../mua_hang/models/nen_purchase_order.md), [stock_picking.md](../kho_san_xuat/models/stock_picking.md), [nen_account_move.md](../ke_toan_tai_chinh/models/nen_account_move.md) | [_tech/SCM/purchase_order.md](../_tech/SCM/purchase_order.md), [_tech/SCM/stock_picking.md](../_tech/SCM/stock_picking.md), [_tech/ke_toan_tai_chinh/account_move.md](../_tech/ke_toan_tai_chinh/account_move.md) |
| 8. Xuất kho giao hàng | [stock_picking.md](../kho_san_xuat/models/stock_picking.md), [stock_picking_type.md](../kho_san_xuat/models/stock_picking_type.md), menu [kho_san_xuat.md](../kho_san_xuat/menus/kho_san_xuat.md) | [_tech/SCM/stock_picking.md](../_tech/SCM/stock_picking.md) |
| 9. Hóa đơn bán | [nen_account_move.md](../ke_toan_tai_chinh/models/nen_account_move.md), [sale_order.md](../ban_hang/models/sale_order.md) (nút Create Invoice from Deliveries) | [_tech/ke_toan_tai_chinh/account_move.md](../_tech/ke_toan_tai_chinh/account_move.md) |
| Nhánh B. Đề nghị thanh toán, thanh toán | [expense_request.md](../ke_toan_tai_chinh/models/expense_request.md), [expense_request_mo_rong.md](../ke_toan_tai_chinh/models/expense_request_mo_rong.md), [nen_account_payment.md](../ke_toan_tai_chinh/models/nen_account_payment.md), [account_payment.md](../ke_toan_tai_chinh/models/account_payment.md) | [_tech/ke_toan_tai_chinh/hr_expense_sheet.md](../_tech/ke_toan_tai_chinh/hr_expense_sheet.md), [_tech/ke_toan_tai_chinh/account_payment.md](../_tech/ke_toan_tai_chinh/account_payment.md) |

## 8. Cảnh báo chất lượng nguồn
- `sale_order.md` (sinh ngày 2026-11-24) mang tiêu đề **"Đơn mua hàng"** dù model là `sale.order`, và ghi "chứng từ không có trường trạng thái" trong khi các nút lại dùng các giá trị draft, sent, sale, done, cancel. Mục "Hướng dẫn thao tác" và "Kịch bản" của file này rất sơ sài.
- `job_costing.md` (2026-11-26) có hai câu về nút Create PR mâu thuẫn nhau và phần "Điều kiện trước" của nhiều nút bị đảo nghĩa ("Trạng thái không thuộc ..." thay vì "thuộc ..."), nên khi đọc phải đối chiếu với cột "Hiện khi" và hồ sơ kỹ thuật.
- `material_purchase_requisition.md` (2026-11-23) lẫn nhiều đoạn của file khác (đoạn "Yêu cầu mua hàng là chứng từ xác nhận hàng đã nhận…", đoạn giải thích Reset to Draft lặp), nhãn trạng thái `receive` ghi "Đã giải ngân" nghe không đúng nghĩa. Mục "Đánh giá hiện trạng" còn ghi nhiều hàm ghi đè không gọi `super()` (HT-P-001 đến HT-P-004): hành vi thật của các nút Create PO, Create Picking, Compare cần kiểm tra trên giao diện.
- Phần RFQ đến thanh toán: xem mục 8 tài liệu mẫu mua hàng.

## 9. Các chỗ cần BA xác nhận (mã C, tách với mã M của tài liệu mẫu mua hàng)

| Mã | Nội dung cần xác nhận | Nguồn mâu thuẫn hoặc thiếu |
|---|---|---|
| **C1** | **Nút Create PR trên PAKD hiện ở trạng thái nào.** Chỉ Draft hay chỉ khác Draft. Nếu chỉ Draft thì người ta phải tạo yêu cầu mua hàng **trước khi** Confirm/Approve PAKD; nếu khác Draft thì tạo **sau** khi PAKD đã xác nhận hoặc duyệt. Quy trình chuẩn của công ty muốn cái nào | Bảng nút ghi "ẩn khi State khác Draft" và bản kỹ thuật ghi `invisible = state != 'draft'` (tức chỉ hiện khi Draft); nhưng mục "Tạo yêu cầu mua hàng" ghi "Chọn chứng từ ở trạng thái khác Dự thảo" và mục "Create PR" ghi "Điều kiện trước: Trạng thái khác Dự thảo" (đi kèm câu báo lỗi không liên quan trạng thái). Nút "Update Quotation" và "Create Invoice" cũng bị đảo nghĩa kiểu tương tự. Sơ đồ mục 2 vẽ hai đường chấm vì chưa chốt |
| **C2** | **Mối nối Quotation → PAKD (Create Job Cost Sheet).** (a) Nút ẩn khi số PAKD của đơn > 0, tức mỗi đơn chỉ tạo một lần; nhưng mục "Điều kiện trước" ghi "Số lượng > 0, thiếu thì báo 'Job Cost Sheet already created…'" (đảo nghĩa). Xác nhận đúng là "đã có thì chặn". (b) Nút hiện với **mọi trạng thái** đơn (kể cả Draft, Sent, Cancel)? (c) PAKD vừa tạo ở trạng thái gì (nguồn ghi "chưa xác định [?]"). (d) PAKD đã Cancel thì đơn có tạo lại được không. (e) Dòng đơn bán nào chui vào nhóm chi phí nào (Direct Materials, Labours, Overheads) | `sale_order.md` (mục Create Job Cost Sheet, Quy tắc chặn), `_tech/ban_hang/sale_order.md`, `job_costing.md` |
| **C3** | **Mua thiếu, mua thừa, giao thiếu:** có tạo backorder tự động không, phần còn lại của yêu cầu mua hàng/đơn bán xử lý thế nào, dung sai nhận vượt, có giao khi chưa nhập đủ hay chặn | Không có quy tắc trong nguồn (xem thêm M7 tài liệu mẫu) |
| **C4** | **Update Quotation** (PAKD → báo giá) và **Create Invoice** trên PAKD: cập nhật giá bán theo hướng nào; hóa đơn bán lập từ PAKD với Billable Method "theo số lượng hóa đơn nhà cung cấp" có thay thế hay chạy song song với "Create Invoice from Deliveries" của đơn bán; có nguy cơ xuất hóa đơn bán hai lần cho cùng hàng không | Hai nút ghi `chưa lập phiếu` trong `job_costing.md`; nhóm quyền ghi lệch (Administrator hay project manager) |
| **C5** | Đơn mua sinh từ **Create Picking and PO** ở trạng thái nào (RFQ nháp hay đã xác nhận); có tự gom theo nhà cung cấp không; liên kết PO ↔ yêu cầu mua hàng ↔ PAKD hiển thị ở đâu (số đơn trên PAKD, nút Purchase Order trên yêu cầu); nút **Compare** và **Create PO** khác **Create Picking and PO** thế nào | `_tech` ghi "tạo ?"; ba nút Create Picking, Create PO, Compare cùng gọi một hàm `action_request_lines_to_requisition` bị ghi đè không `super()` |
| **C6** | **Thời điểm Confirm đơn bán** so với PAKD, yêu cầu mua hàng, PO, nhập kho. Nguồn chỉ cho biết Confirm sinh lệnh giao hàng. Có phải bắt buộc đơn bán đã Confirm trước khi tạo PAKD hoặc yêu cầu mua hàng không | Không có trong nguồn. Sơ đồ và kịch bản đặt Confirm cạnh bước giao hàng chỉ để minh họa |
| **C7** | Điều kiện hiện các nút **Send by Email**, **Confirm** (hai dòng ghi `state != 'draft'` và `state != 'sent'`, tức mâu thuẫn), **Send PRO-FORMA Invoice** trên đơn bán; báo giá gửi xong chuyển trạng thái nào | Hai dòng Send by Email và Confirm trùng, điều kiện ngược nhau |
| **C8** | Nhóm quyền của các nút PAKD **Confirm, Approve, Done, Cancel, Reset to Draft** (nguồn để trống: ai cũng bấm được?) và nút **Reset to Draft** của yêu cầu mua hàng (HT-PUR-01). Ai là người duyệt PAKD | `job_costing.md`, `material_purchase_requisition.md` |
| **C9** | Nhãn trạng thái **"Đã giải ngân"** của yêu cầu mua hàng (giá trị `receive`) thực chất là "Đã nhận"? Nút **Received** do ai bấm, khi nào, có tự chuyển khi PO nhận đủ không. Điều kiện hiện nút **Return** trên phiếu giao: bảng nút ghi chỉ hiện khi Hoàn tất, phần hướng dẫn ghi "khi trạng thái khác Hoàn tất"; quy trình khách trả hàng và ghi giảm hóa đơn bán | `material_purchase_requisition.md`, `stock_picking.md` |
| **C10** | Nút **Received** ở yêu cầu mua hàng và nút **Receive Products** ở đơn mua có cùng ý nghĩa với phiếu nhập kho không; đã nhập kho xong mà yêu cầu mua hàng chưa bấm Received thì có chặn gì | Nguồn ghi "[?]" cho điều kiện chuyển |
| **C11** | **Hủy dây chuyền:** hủy PAKD, hủy yêu cầu mua hàng đã sinh đơn, hủy đơn bán đã có phiếu giao hoặc hóa đơn, sửa đơn bán bằng Create Amendment: có đồng bộ sang các chứng từ khác không; người dùng phải hủy theo thứ tự nào | Không có trong nguồn; chỉ có chặn "hủy đơn mua khi đã có bill/đã nhận hàng" (tài liệu mẫu) |
| **C12** | **Nhánh B độc lập với bước giao hàng và hóa đơn bán:** có quy định nội bộ nào bắt thanh toán nhà cung cấp phải chờ khách thanh toán (hoặc ngược lại) không; đề nghị thanh toán có gắn được với PAKD/đơn bán để theo dõi chi phí thực tế không; Vendor Bill gắn PAKD để cập nhật chi phí thực tế thế nào (đường tính "Based On Actual Vendor Bill Qty") | Không có ràng buộc trong nguồn; mối liên hệ chỉ thể hiện qua trường Billable Method |
| **C13** | Nhóm quyền ghi lệch giữa doc nghiệp vụ và hồ sơ kỹ thuật: Create Job Cost Sheet (`Administrator` hay `project manager`), Lock/Unlock đơn bán; tiêu đề `sale_order.md` ghi nhầm "Đơn mua hàng" | Hai file nguồn lệch nhau |
| **C14** | **Bút toán Nợ/Có** từng bước: xuất kho giao hàng (giá vốn), hóa đơn bán, nhập kho, Vendor Bill; phương pháp định giá tồn kho cần cấu hình ("must be configured in automated valuation method") | Nguồn chỉ ghi "theo trường cấu hình" |
| **C15** | Nhãn menu tiếng Anh chưa có bản dịch (Sales → Orders → Quotations, Jobs → Job Costs → Job Cost Sheets, Requisitions → Purchase Requisition, Kho → Hoạt động → Lệnh chuyển hàng cho phiếu giao) và đường dẫn menu chính xác cho phiếu giao hàng đi | `ban_hang.md`, `du_an_thi_cong.md`, `mua_hang.md`, `kho_san_xuat.md` |
| **C16** | Hóa đơn bán: nút **Create Invoice** chuẩn của Odoo bị chặn khi hàng lưu kho (phải dùng "from Deliveries"); trạng thái hóa đơn trên đơn bán sau khi xuất (nhãn); hóa đơn điện tử đầu ra có nằm trong quy trình này không | `_tech/ban_hang/sale_order.md` (lỗi "Storable and consumable products are invoiced from their deliveries…"); không có file hóa đơn điện tử đầu ra |

Các mã M1 đến M15 của tài liệu mẫu mua hàng (RFQ, duyệt đơn, nhận hàng, Vendor Bill, đề nghị thanh toán) vẫn áp dụng cho bước 6, 7 và nhánh B, xem [mua_hang_rfq_den_thanh_toan.md](mua_hang_rfq_den_thanh_toan.md), mục 9.
