---
title: Quy trình mua hàng từ RFQ đến đề nghị thanh toán
linh_vuc: Mua hàng – Kho – Kế toán & Tài chính
loai: quy_trinh
model: purchase.order, stock.picking, account.move, hr.expense.sheet, account.payment
do_tin_cay: Nháp tổng hợp từ các file model (chưa BA duyệt)
cap_nhat: 2026-11-27
---
# Quy trình mua hàng: từ RFQ đến đề nghị thanh toán

> **Lưu ý quan trọng:** Tài liệu này tổng hợp **chỉ** từ các file model trong `docs/` (bản nháp do Ollama sinh, chưa BA duyệt). Chưa đối chiếu trên giao diện thật. Chỗ nào các file nguồn mâu thuẫn, thiếu, hoặc nguồn ghi `[?]` thì tài liệu đánh dấu **[Cần kiểm tra]** thay vì đoán. Danh sách tổng hợp ở mục 9. Số liệu ở mục 4 là **số giả định để minh họa**, không lấy từ dữ liệu thật.

## 1. Mục đích, phạm vi, người tham gia

**Mục đích:** hướng dẫn nhân viên theo dõi một lần mua hàng trọn vẹn trên Xboss: hỏi giá nhà cung cấp, chốt đơn, nhận hàng vào kho, ghi nhận hóa đơn đầu vào của nhà cung cấp, lập đề nghị thanh toán và thanh toán.

**Phạm vi:** mua hàng hóa thông thường (sản phẩm lưu kho hoặc tiêu hao) theo chuỗi 6 bước. **Ngoài phạm vi** (chỉ nhắc ở mục 6): hợp đồng nhà thầu phụ, IPC, nhập khẩu và thông quan, phí về kho (landed cost), mua liên công ty, tạm ứng cho nhà cung cấp.

**Ai tham gia** (tên nhóm quyền lấy đúng theo file nguồn; vai trò cụ thể ghi **[Cần kiểm tra]** vì các file nguồn đều ghi "vai trò từng nhóm chưa xác định"):

| Vai trò nghiệp vụ | Nhóm quyền trong nguồn | Làm gì trong quy trình |
|---|---|---|
| Nhân viên mua hàng | `purchase user` (Người dùng mua hàng) | Lập RFQ, gửi nhà cung cấp, xác nhận đơn, tạo hóa đơn từ đơn |
| Quản lý mua hàng | `purchase manager` | Toàn quyền xem, sửa, tạo, xóa đơn mua |
| Người phê duyệt đơn | Nút Approve Order ghi nhóm `Administrator` | Duyệt đơn ở trạng thái To Approve |
| Thủ kho | `User` nhóm kho; `material delivery user` chỉ xem | Xác nhận phiếu nhập kho (Validate) |
| Kế toán | `Billing`, `account invoice`, "Hiển thị đầy đủ tính năng kế toán" | Vào sổ hóa đơn, đối soát hóa đơn đầu vào, vào sổ và thanh toán |
| Người đề nghị / người phê duyệt bộ phận | `user`, `Team Approver` | Lập, trình, duyệt đề nghị thanh toán |

## 2. Sơ đồ luồng

```mermaid
flowchart TD
    A[1. RFQ - Yêu cầu báo giá<br/>purchase.order: RFQ] -->|Send by Email / Gửi RFQ| B[RFQ đã gửi]
    B -->|Confirm Order| C[To Approve - Chờ phê duyệt]
    C -->|Approve Order| D[Đơn mua hàng<br/>có thể tự chuyển Đã khoá]
    D -->|tự sinh khi duyệt| E[2. Phiếu nhập kho<br/>stock.picking]
    E -->|Validate| F[Phiếu nhập kho Hoàn tất<br/>PO: Đã nhận hết / một phần]
    D -->|Create Bill / Create Bill from Receipts| G[3. Vendor Bill - account.move<br/>Nháp]
    F --> G
    G -->|Post / Confirm| H[Vendor Bill Đã vào sổ]
    H -->|Đối soát hóa đơn đầu vào| H2[Hóa đơn đầu vào vendor.inbound.bill<br/>matched / diff / not_found]
    H --> I[4. Đề nghị thanh toán<br/>hr.expense.sheet: Để Trình]
    I -->|Submit to Manager| J[Đã Trình]
    J -->|Approve| K[Đã phê duyệt]
    J -->|Refuse| X[Bị từ chối]
    K -->|Post Journal Entries| L[Đã vào sổ]
    L -->|Register Payment / Create Payment| M[5. Thanh toán<br/>account.payment]
    M --> N[Hoàn tất - điều kiện chuyển: chưa xác định]
    A -.->|Cancel / Set to Draft| Z[Đã hủy]
    D -.->|Cancel khi chưa có bill, chưa nhận hàng xong| Z
```

Ghi chú sơ đồ: mũi tên liền là luồng chính; mũi tên chấm là ngoại lệ. Điều kiện chuyển sang "Hoàn tất" của đề nghị thanh toán là **[Cần kiểm tra]**.

## 3. Bảng từng bước

Menu ghi theo nhãn trong file menu nguồn; nhãn tiếng Anh nghĩa là bản dịch chưa có.

| Bước | Người làm | Menu | Thao tác / nút bấm | Trạng thái trước → sau | Chứng từ sinh ra | Lỗi hay gặp (nguyên văn báo lỗi trong nguồn) |
|---|---|---|---|---|---|---|
| **1a. Lập RFQ** | Nhân viên mua hàng | Purchase → Orders → Requests for Quotation (nhãn Anh theo nguồn) | Tạo mới; chọn Nhà cung cấp, sản phẩm, số lượng, đơn giá, Hạn đặt hàng, Ngày hàng về dự kiến | (mới) → **RFQ** | Đơn mua hàng (`purchase.order`) | "Your quotation contains products from company … whereas your quotation belongs to company …" khi sản phẩm khác công ty; "Subcontract products cannot be used on commercial purchase orders." |
| **1b. Gửi RFQ cho nhà cung cấp** | Nhân viên mua hàng | Trên form đơn | **Send by Email** hoặc **Gửi RFQ**; có thể **Print RFQ** | RFQ → **RFQ đã gửi** | Email mẫu "Purchase: Request For Quotation" | Điều kiện hiện nút ghi mâu thuẫn, xem mục 9 (M1) |
| **1c. Xác nhận đơn** | Nhân viên mua hàng | Trên form đơn | **Confirm Order** | RFQ đã gửi → **To Approve** (xem M2) | – | Nguồn không nêu lỗi riêng cho nút này |
| **1d. Phê duyệt đơn** | Người phê duyệt (nhóm `Administrator`) | Trên form đơn | **Approve Order**. Hệ thống kiểm tra quyền duyệt theo số bước xác nhận và hạn mức của người dùng | To Approve → **Đơn mua hàng**; nếu công ty bật khóa đơn thì → **Đã khoá** | Phiếu nhập kho (tự sinh); ghi ngày phê duyệt; thêm nhà cung cấp vào sản phẩm | "In the request for quotation %s, landed cost product '%s' has no scheduled order date…" (khi có sản phẩm phí về kho chưa có ngày đặt hàng) |
| **2. Nhận hàng** | Thủ kho | Trên đơn: **Receive Products** / **Xem phiếu nhập kho**; menu Kho: Hoạt động → Lệnh chuyển hàng (đường dẫn menu nhập kho **[Cần kiểm tra]**) | Điền số lượng thực nhận, **Validate**; có thể cần **Điền ngày di chuyển thực tế** trước | Phiếu: Nháp/Đang chờ/Sẵn sàng → **Hoàn tất**. PO: Trạng thái phiếu nhập kho **Chưa nhận → Đã nhận một phần → Đã nhận hết** | Lệnh chuyển hàng (`stock.picking`), bút toán kho theo cấu hình định giá | "Please fill 'Actual Movement Date' before validating…"; "No quantity available in stock with Lots/Serial Numbers '%s'!"; "Please enable Product Traceability on %s product!"; "The Expected Date cannot be set before purchase date/stock input date!" |
| **3a. Tạo Vendor Bill** | Nhân viên mua hàng hoặc kế toán | Trên đơn: **Create Bill** / **Create Bills** / **Create Bill from Receipts**; hoặc Mua hàng → Control → Vendor Bills (chưa có bản dịch) | Chọn nút phù hợp (xem M4) | – → hóa đơn **Nháp**; PO: Trạng thái thanh toán **Waiting Bills** | Hóa đơn nhà cung cấp (`account.move`) | "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received."; "Storable and consumable products are billed from their receipts: use 'Create Bill from Receipts'."; "Bills can only be created from confirmed purchase orders." |
| **3b. Vào sổ hóa đơn** | Kế toán (`Billing`) | Mở hóa đơn từ đơn | **Post** (hoặc **Confirm**) | Nháp → **Đã vào sổ** | Bút toán hóa đơn | "The accounting date must be after the receipt date. Please review the receipt date before posting the vendor bill."; "%(move)s: the invoice date %(date)s is before the done date of transfers %(pickings)s."; "%(move)s: transfers %(pickings)s belong to another partner than %(partner)s."; "Bill Number must be a number." |
| **3c. Đối soát hóa đơn đầu vào (nếu dùng)** | Kế toán | Mua hàng → Control → Hóa đơn đầu vào / Đối soát hóa đơn đầu vào; Kế toán → Nhà cung cấp → Hóa đơn đầu vào / Đối soát hóa đơn đầu vào | Đối chiếu hóa đơn điện tử đầu vào với Vendor Bill. Có thể tải hóa đơn qua nút **Inbound Bill (OCR)** trên đơn | Trạng thái đối soát: **not_checked / matched / diff / not_found** | Bản ghi `vendor.inbound.bill`, yêu cầu OCR | "Purchase order must be confirmed before uploading vendor bills." Bước này có bắt buộc không: **[Cần kiểm tra]** |
| **4a. Lập đề nghị thanh toán** | Người đề nghị (nhân viên mua hàng/kế toán) | Kế toán → Tạm ứng & Thanh toán & Hoàn ứng → Đề nghị thanh toán (mở "Tất cả báo cáo") | Tạo mới đề nghị (loại *vendor* hoặc *payment_requisition*), đính kèm hóa đơn/đơn mua. Cách đưa Vendor Bill vào đề nghị: **[Cần kiểm tra]** (xem M6) | (mới) → **Để Trình** | Báo cáo chi phí / đề nghị (`hr.expense.sheet`) | "Expense report must have at least one expense"; "The total payment request amount must be greater than zero."; "You must select a partner before you can use 'Get Outstanding Bills'!" |
| **4b. Trình duyệt** | Người đề nghị | Trên form đề nghị | **Submit to Manager** | Để Trình → **Đã Trình** | – | "You entered a tax amount but did not select a tax…"; "You entered an amount but did not enter the unit price…"; "The Bill Reference must be unique within the current fiscal year. Please verify it before posting."; "The total advance amount (%) cannot be greater than the purchase amount…" |
| **4c. Duyệt** | Quản lý trực tiếp / `Team Approver` | Trên form đề nghị | **Approve** (hoặc **Refuse** / **Cancel**) | Đã Trình → **Đã phê duyệt** (hoặc **Bị từ chối**) | – | "The total approved amount must be greater than zero." |
| **4d. Vào sổ đề nghị** | Kế toán (`account invoice`) | Trên form đề nghị | **Post Journal Entries**; phải chọn sổ nhật ký | Đã phê duyệt → **Đã vào sổ** | Bút toán kế toán của đề nghị | "The journal must be set on posted expense"; dòng có hóa đơn phải có Ngày kế toán |
| **5. Thanh toán** | Kế toán | Trên form đề nghị; menu Thanh toán nhà cung cấp **[Cần kiểm tra]** | **Register Payment** hoặc **Create Payment**, rồi xác nhận (**Confirm**) phiếu thanh toán | Phiếu thanh toán: Chưa thanh toán → Thanh toán một phần / Đã thanh toán (nút chuyển chưa rõ). Đề nghị: Đã vào sổ → **Hoàn tất** (điều kiện **[Cần kiểm tra]**) | Phiếu thanh toán (`account.payment`) liên kết hóa đơn và đề nghị | "A payment requisition for this bill is already in process. Please refrain from creating a duplicate payment."; "The partner on payment '%s' and the purchase order should be the same."; "Please define a payment method line on your payment."; "Payment Amount … must be equal to the summary of its lines amount" |

## 4. Kịch bản ví dụ xuyên suốt

> **Toàn bộ số liệu dưới đây là giả định minh họa**, không lấy từ dữ liệu thật. Các thuế suất, tài khoản kế toán, tên nhóm quyền cụ thể cần BA xác nhận.

**Tình huống:** Công ty mua **100 bao xi măng** của **Công ty TNHH Vật liệu An Phát**. Đơn giá chào **90.000 đ/bao**, thuế GTGT 10% (giả định).

| Bước | Diễn biến | Số liệu | Trạng thái sau |
|---|---|---|---|
| 1 | Nhân viên mua hàng lập RFQ số RFQ-001 cho An Phát, bấm **Send by Email** | 100 bao × 90.000 = 9.000.000 trước thuế; thuế 900.000; **tổng 9.900.000** | RFQ → **RFQ đã gửi** |
| 2 | An Phát đồng ý. Nhân viên bấm **Confirm Order**. Người phê duyệt bấm **Approve Order** | Tổng 9.900.000 nằm trong hạn mức người duyệt (giả định) | **To Approve** → **Đơn mua hàng**; sinh phiếu nhập kho |
| 3 | Kho nhận đợt 1: 60 bao, thủ kho điền số lượng thực nhận và bấm **Validate** | Nhận 60/100 bao | Phiếu hoàn tất; PO: **Đã nhận một phần** |
| 4 | Kho nhận đợt 2: 40 bao còn lại, **Validate** (cách xử lý phần còn lại sau đợt 1 là phiếu mới hay backorder: **[Cần kiểm tra]**, M7) | Nhận đủ 100/100 | PO: **Đã nhận hết** |
| 5 | Kế toán bấm **Create Bill from Receipts** trên đơn, kiểm tra rồi bấm **Post** | Vendor Bill 9.900.000; ngày kế toán không được trước ngày nhận hàng | Bill **Nháp → Đã vào sổ**; PO: Trạng thái thanh toán **Waiting Bills** (nhãn xem M5) |
| 6 | (Nếu dùng) Đối soát hóa đơn điện tử đầu vào với Vendor Bill | Hóa đơn điện tử 9.900.000, chênh lệch 0 | Đối soát **matched** (nếu lệch: **diff**) |
| 7 | Người đề nghị lập **Đề nghị thanh toán** cho bill của An Phát, bấm **Submit to Manager** | Số tiền đề nghị 9.900.000 | Để Trình → **Đã Trình** |
| 8 | Quản lý bấm **Approve**; kế toán bấm **Post Journal Entries** | Số tiền duyệt 9.900.000 | **Đã phê duyệt** → **Đã vào sổ** |
| 9 | Kế toán bấm **Register Payment** / **Create Payment**, chọn sổ nhật ký và phương thức, **Confirm** | Chi 9.900.000 cho An Phát | Phiếu thanh toán sinh ra; bill được đối chiếu thanh toán (hiển thị trạng thái nào: **[Cần kiểm tra]**) |

Bút toán Nợ/Có từng bước: nguồn chỉ ghi "ghi nhận theo trường cấu hình", **không nêu tài khoản cụ thể**, nên tài liệu không liệt kê. Cần BA/kế toán bổ sung.

## 5. Điểm kiểm soát

### 5.1 Phân quyền
- **Đơn mua hàng:** `purchase user` và `purchase manager` có quyền xem, sửa, tạo, xóa; `Billing` xem, sửa; Portal và nhóm `User` khác chỉ xem. Dữ liệu lọc theo công ty đang chọn. Nút In RFQ, Approve Order, Confirm Receipt Date, Unlock, Receive Products, Create Receipt bị giới hạn theo nhóm quyền (nhóm cụ thể từng nút: **[Cần kiểm tra]**).
- **Approve Order:** nguồn ghi nhóm `Administrator`, nhưng cũng nói kiểm tra theo "số bước xác nhận và hạn mức của người dùng" (M3).
- **Phiếu nhập kho:** `User`, `Administrator` toàn quyền; `User: Own Documents Only` không xóa; `material delivery user` và Portal chỉ xem.
- **Vendor Bill / bút toán:** `Billing` thực hiện Post, Cancel, Reset to Draft, Force Cancel, Request Cancel; người dùng nhóm mua hàng được xem hóa đơn đầu vào.
- **Đề nghị thanh toán:** `user`, `Team Approver`, `Administrator` có đủ quyền; người dùng cơ bản chỉ thấy bản ghi của mình hoặc liên quan đối tác của mình; `Team Approver` thấy bản ghi của mình, bộ phận mình quản lý, cấp trên, hoặc mình là người quản lý chi phí. Nút Refuse thuộc `Team Approver`; Post Journal Entries thuộc `account invoice`. Menu "Đề nghị thanh toán" chỉ hiện cho "Hiển thị đầy đủ tính năng kế toán" và "Người phê duyệt của bộ phận".

### 5.2 Chặn và khóa chỉnh sửa
- Đơn mua ở **Đơn mua hàng / Đã khoá / Đã hủy**: khóa Nhà cung cấp, Tiền tệ, Công ty, Hạn đặt hàng, Địa chỉ dropship, Giao hàng đến; khóa sản phẩm khi To Approve, Đơn mua hàng, Đã khoá, Đã hủy; khóa dòng chi tiết khi Đã khoá hoặc Đã hủy.
- Khi Trạng thái thanh toán **Đã thanh toán hết** hoặc Đã khoá: khóa Vị trí tài chính và Điều khoản thanh toán.
- Các trường Số tiền trước thuế, Thuế, Tổng, Trạng thái thanh toán là tự tính, không sửa tay.
- Phải **hủy** đơn trước khi xóa: "In order to delete a purchase order, you must cancel it first."
- Không cho cùng lúc có hóa đơn và biên lai cho một đơn: "You may not have both invoices and receipts for the same purchase order" (M4).
- Không xóa báo cáo chi phí đã vào sổ hoặc đã thanh toán; không xóa khi đã sinh số chứng từ (chỉ lưu trữ).
- Không được trùng Bill Reference trong cùng năm tài chính (khi Submit đề nghị và khi Confirm thanh toán).

### 5.3 Ngoại lệ

| Tình huống | Cách xử lý theo nguồn | Còn thiếu / cần kiểm tra |
|---|---|---|
| **Hủy đơn khi chưa có bill, chưa nhận xong** | Bấm **Cancel**. Hệ thống hủy các lệnh di chuyển và phiếu nhập chưa hoàn tất, đặt trạng thái **Đã hủy**, lập hoạt động thông báo yêu cầu vật tư; hủy cả đơn bán liên công ty nếu có | Điều kiện hiện nút Cancel trong bảng quy trình mâu thuẫn với kịch bản (M8) |
| **Hủy đơn khi đã có bill** | Bị chặn: "Unable to cancel this purchase order. You must first cancel the related vendor bills." (chỉ cho phép khi bill ở trạng thái Đã hủy hoặc Nháp) | Cách xử lý với bill đã vào sổ: hủy bill bằng nút Cancel / Reset to Draft của bút toán rồi mới hủy đơn (suy luận từ hai file, **cần xác nhận**) |
| **Hủy đơn khi đã nhận hàng** | Bị chặn: "Unable to cancel purchase order %s as some receptions have already been done." | – |
| **Đưa đơn đã hủy về nháp** | **Set to Draft** → RFQ | – |
| **Khóa / mở khóa đơn** | **Lock** / **Unlock** (Unlock: nhóm `Administrator`) | – |
| **Trả hàng nhà cung cấp** | Phiếu nhập kho có nút **Trả hàng** và **Xem trả hàng**; có danh mục lý do trả hàng (`nen_product_return_reason`) | Quy trình trả hàng và hoàn tiền/ghi giảm bill chưa có trong nguồn; nút Trả hàng ghi "hiện khi trạng thái khác Hoàn tất" (có vẻ ngược) (M9) |
| **Mua thiếu** (nhận ít hơn đặt) | Phiếu nhập kho **Đã nhận một phần**; bill nên lập theo số lượng đã nhận ("Create Bill from Receipts") vì nếu sản phẩm kiểm soát theo số nhận thì chưa nhận sẽ báo "There is no invoiceable line…" | Có tạo backorder tự động hay không, ngưỡng dung sai: **chưa có trong nguồn** (M7) |
| **Mua thừa** (nhận nhiều hơn đặt) | **Không có thông tin trong nguồn** | Cần BA xác nhận có cho nhận vượt, có cảnh báo hay chặn (M7) |
| **Sửa đơn đã xác nhận** | **Create Amendment** (chỉ khi đơn ở trạng thái đã xác nhận hoặc hoàn tất): sinh chứng từ sửa đổi, số phiên bản tăng 1 | Chi tiết duyệt sửa đổi: ngoài phạm vi |
| **Đề nghị thanh toán bị từ chối / sai** | **Refuse** (khi Đã Trình hoặc Đã phê duyệt); **Reset to Draft**; **Cancel** (khi chưa vào sổ hoặc hoàn tất) | Hoàn tác khi đã Đã vào sổ: **Reset to Draft** cho nhóm `account readonly`/`account invoice` |
| **Tạm ứng cho nhà cung cấp trước khi nhận hàng** | Trên đơn có **Request Advance Payments** / **Advance Payment**; số tiền tạm ứng được đối chiếu khi lập bill | Ngoài phạm vi; xem file wizard bên dưới |

## 6. Nhánh phụ không nằm trong luồng chính (chỉ nhắc)
Hợp đồng thầu phụ và IPC, yêu cầu thông quan nhập khẩu, mua phí về kho, mua liên công ty (bill tự sinh khi hóa đơn nhà cung cấp được xác nhận), tạm ứng, hợp đồng khung. Nguồn có mô tả sơ lược trong `purchase_order.md` mục "Liên kết phân hệ khác".

## 7. Link các file model liên quan

| Bước | File tài liệu nghiệp vụ | Hồ sơ kỹ thuật |
|---|---|---|
| 1. RFQ, xác nhận, duyệt, hủy | [purchase_order.md](../mua_hang/models/purchase_order.md), [nen_purchase_order.md](../mua_hang/models/nen_purchase_order.md), [nen_purchase_order_line.md](../mua_hang/models/nen_purchase_order_line.md) | [_tech/SCM/purchase_order.md](../_tech/SCM/purchase_order.md), [_tech/SCM/purchase_order_line.md](../_tech/SCM/purchase_order_line.md) |
| 2. Nhập kho | [stock_picking.md](../kho_san_xuat/models/stock_picking.md), [stock_picking_type.md](../kho_san_xuat/models/stock_picking_type.md), [nen_product_return_reason.md](../mua_hang/models/nen_product_return_reason.md) | [_tech/SCM/stock_picking.md](../_tech/SCM/stock_picking.md) |
| 3. Vendor Bill, hóa đơn đầu vào | [nen_account_move.md](../ke_toan_tai_chinh/models/nen_account_move.md), [vendor_bill_ocr.md](../mua_hang/models/vendor_bill_ocr.md), [vendor_bill_ocr_request.md](../ke_toan_tai_chinh/models/vendor_bill_ocr_request.md) | [_tech/ke_toan_tai_chinh/account_move.md](../_tech/ke_toan_tai_chinh/account_move.md), [_tech/ke_toan_tai_chinh/vendor_inbound_bill.md](../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md) |
| 4. Đề nghị thanh toán | [expense_request.md](../ke_toan_tai_chinh/models/expense_request.md), [expense_request_mo_rong.md](../ke_toan_tai_chinh/models/expense_request_mo_rong.md) | [_tech/ke_toan_tai_chinh/hr_expense_sheet.md](../_tech/ke_toan_tai_chinh/hr_expense_sheet.md) |
| 5. Thanh toán | [nen_account_payment.md](../ke_toan_tai_chinh/models/nen_account_payment.md), [account_payment.md](../ke_toan_tai_chinh/models/account_payment.md), [purchase_requisition_payment_wizard.md](../ke_toan_tai_chinh/models/purchase_requisition_payment_wizard.md) (thanh toán tạm ứng từ đơn) | [_tech/ke_toan_tai_chinh/account_payment.md](../_tech/ke_toan_tai_chinh/account_payment.md) |
| Menu | [mua_hang/menus/mua_hang.md](../mua_hang/menus/mua_hang.md), [ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md](../ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md), [kho_san_xuat/menus/kho_san_xuat.md](../kho_san_xuat/menus/kho_san_xuat.md) | – |

## 8. Cảnh báo chất lượng nguồn
Hai bản nháp của đơn mua (`purchase_order.md` sinh ngày 2026-11-23, `nen_purchase_order.md` sinh ngày 2026-11-27) khác nhau ở vài chỗ, và mục "Hướng dẫn thao tác" của chúng khá sơ sài. Mục "Đánh giá hiện trạng" của `purchase_order.md` còn ghi nhiều điểm code ghi đè hàm Approve và hàm tạo hóa đơn mà không gọi `super()` (mã HT-S-007, HT-S-008), nên hành vi thực tế của hai nút này càng cần kiểm tra trên giao diện.

## 9. Các chỗ cần xác nhận với BA / trên giao diện

| Mã | Nội dung cần xác nhận | Nguồn mâu thuẫn hoặc thiếu |
|---|---|---|
| M1 | Điều kiện hiện các nút Send by Email, Re-Send, Print RFQ, Gửi RFQ có đúng ở trạng thái RFQ hay không | Bảng quy trình ghi "Trạng thái khác RFQ" cho nút gửi từ RFQ (có vẻ ngược) |
| M2 | **Confirm Order** chuyển sang trạng thái nào: **To Approve** hay thẳng **Đơn mua hàng**. Khi nào đơn tự bỏ qua bước duyệt (theo số bước xác nhận và hạn mức) | Bảng quy trình và kịch bản `nen_purchase_order.md` ghi → To Approve; Hướng dẫn thao tác và Hỏi đáp `purchase_order.md` ghi → Đơn mua hàng; Hỏi đáp còn nói Approve Order chuyển sang Đơn mua hàng "khi đơn ở trạng thái khác To Approve" |
| M3 | Ai thật sự được bấm **Approve Order**: chỉ nhóm `Administrator` hay người có hạn mức duyệt; hạn mức cấu hình ở đâu | Bảng ghi `Administrator`; kịch bản nói theo hạn mức; "vai trò từng nhóm chưa xác định" |
| M4 | Các báo lỗi "Receipts was created from this purchase order, You can't create Invoice" / "Invoice was created…, You can't create Receipt" và ràng buộc "không có cả invoices và receipts": **receipt ở đây là biên lai kế toán (in_receipt) hay phiếu nhập kho?** Nguồn gợi ý là biên lai kế toán (trường "Chỉ tổng biên lai" đếm hóa đơn loại biên lai) nên không cản chuỗi nhập kho rồi lập bill, nhưng chưa chắc. Ngoài ra khác biệt giữa Create Bill, Create Bills, Create Bill from Receipts (hàng lưu kho phải dùng nút "from Receipts") | Nguồn lặp lại cùng bộ lỗi cho cả nút Create Receipt và Create Bill, có vẻ do sinh tự động |
| M5 | Nhãn "Đã thanh toán hết" của Trạng thái thanh toán trên đơn là **đã lập hóa đơn đủ** hay **đã trả tiền đủ**; trạng thái này có cập nhật khi thanh toán xong không | Nguồn ghi Không có gì để lập hoá đơn / Waiting Bills / Đã thanh toán hết; tên trường "Billing Status" |
| M6 | **Cách đưa Vendor Bill vào Đề nghị thanh toán**: nút Outstanding Bills? Get Bills (chỉ hiện với loại reimbursement)? Tự điền từ đơn mua ("Tự động điền dữ liệu từ đơn mua hàng")? Loại *vendor* và *payment_requisition* khác nhau thế nào; điều kiện "Sẵn sàng đề nghị thanh toán" của bill (tự tính từ Số tiền phải trả, Loại, Trạng thái) | Nguồn chỉ liệt kê tên nút và trường; menu "Đề nghị thanh toán" mở "Tất cả báo cáo" của `hr.expense.sheet` có tên "Báo cáo chi phí"; đề nghị thanh toán và báo cáo chi phí có phải một chứng từ không cũng cần xác nhận |
| M7 | **Mua thiếu / mua thừa / backorder:** nhận thiếu thì tạo phiếu còn lại thế nào; có dung sai nhận vượt không; sản phẩm dịch vụ không qua kho thì bỏ bước 2 như thế nào | Không có quy tắc trong nguồn |
| M8 | Điều kiện hiện nút **Cancel** trên đơn: bảng ghi "Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng)" (nghĩa là ẩn ở đúng các trạng thái cần hủy), trong khi kịch bản hủy mô tả bấm Cancel ở RFQ và Đơn mua hàng. Ai có quyền bấm Cancel: nguồn ghi "chưa đủ dữ liệu" | Mâu thuẫn trong cùng file |
| M9 | **Trả hàng nhà cung cấp** (nút Trả hàng, lý do trả) và xử lý bill/tiền sau trả hàng; điều kiện hiện nút Trả hàng "khi trạng thái khác Hoàn tất" có vẻ ngược | Chỉ có tên nút |
| M10 | **Bước nhận hàng:** phiếu nhập kho sinh khi Approve ở trạng thái gì (nguồn ghi "dự thảo" trong khi luồng phiếu là Nháp → Đang chờ → Sẵn sàng → Hoàn tất); các chuyển trạng thái Đang chờ → Sẵn sàng → Hoàn tất ghi "[?]"; menu Kho để vào phiếu nhập; nút **Receive Products** trên đơn dẫn tới đâu | `stock_picking.md` ghi nhiều ô "Chưa xác định [?]" |
| M11 | **Đối soát hóa đơn đầu vào** (`vendor.inbound.bill`): bắt buộc hay tùy chọn trước khi lập đề nghị thanh toán; vị trí hai menu cùng tên ở Mua hàng và Kế toán; "Hóa đơn đầu vào" ở menu Kế toán có phải là `vendor.inbound.bill` hay hóa đơn `account.move` | File model nghiệp vụ cho `vendor.inbound.bill` chưa có trong `docs/`, chỉ có hồ sơ kỹ thuật |
| M12 | **Thanh toán:** menu thanh toán nhà cung cấp; trạng thái phiếu thanh toán (nguồn ghi "Chưa thanh toán → Thanh toán một phần / Đã thanh toán" nhưng các nút chuyển đều "[?]"); khi nào đề nghị sang **Hoàn tất**; sổ nhật ký và phương thức mặc định | Nguồn ghi "chưa xác định [?]" |
| M13 | Bút toán Nợ/Có của từng bước (hóa đơn, nhập kho, đề nghị, thanh toán) và tài khoản cụ thể | Nguồn chỉ ghi "theo trường cấu hình" |
| M14 | Kiểm tra lỗi "Bill Number must be a number" trên Vendor Bill: số hóa đơn nhà cung cấp có chứa chữ có được không (thực tế số hóa đơn thường có ký hiệu) | Câu báo lỗi trong nguồn |
| M15 | Nhãn menu tiếng Anh (Purchase → Orders → Requests for Quotation / Purchase Orders, Control → Vendor Bills) chưa có bản dịch; BA chốt nhãn Việt | `mua_hang/menus/mua_hang.md` mục 5 |
