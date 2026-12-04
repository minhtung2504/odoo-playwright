---
title: Quy trình thi công và thanh toán nhà thầu phụ (PAKD → hợp đồng NTP → sản lượng → IPC → hóa đơn → đề nghị thanh toán)
linh_vuc: Dự án & Thi công – Mua hàng – Kế toán & Tài chính
loai: quy_trinh
model: job.costing, purchase.order (hợp đồng nhà thầu), project.progress.report, construction.ipc, account.move, đề nghị thanh toán (workflow request / hr.expense.sheet), account.payment
do_tin_cay: Nháp tổng hợp từ các file model (chưa BA duyệt)
cap_nhat: 2026-11-27
---
# Quy trình thi công và thanh toán nhà thầu phụ

> **Lưu ý quan trọng:** Tài liệu này tổng hợp **chỉ** từ các file model trong `docs/` (bản nháp do Ollama sinh, chưa BA duyệt). Chưa đối chiếu trên giao diện thật. Chỗ nào các file nguồn mâu thuẫn, thiếu, hoặc nguồn ghi `[?]` thì tài liệu đánh dấu **[?]** thay vì đoán, và gom về mục 9 (mã **N1, N2, …**). Số liệu ở mục 4 là **số giả định để minh họa**, không lấy từ dữ liệu thật. Phần PAKD, Vendor Bill và đề nghị thanh toán **không chép lại** mà link sang hai tài liệu quy trình đã có: [cung_ung_cho_ban_hang.md](./cung_ung_cho_ban_hang.md) và [mua_hang_rfq_den_thanh_toan.md](./mua_hang_rfq_den_thanh_toan.md).

## 1. Mục đích, phạm vi, người tham gia

**Mục đích:** hướng dẫn nhân viên theo dõi một hợp đồng nhà thầu phụ (NTP) từ lúc có phương án kinh doanh đến lúc trả tiền: ký hợp đồng NTP, NTP báo cáo sản lượng theo kỳ, tập hợp sản lượng để lập **Phiếu giá IPC** (Interim Payment Certificate, model `construction.ipc`), duyệt IPC, lập hóa đơn nhà cung cấp từ IPC, đề nghị thanh toán và thanh toán.

**Phạm vi:** IPC **phía nhà thầu** (menu "Phiếu giá nhà thầu chính", số chứng từ `VENDOR/IPC/…`). Cùng model `construction.ipc` còn có IPC **phía chủ đầu tư** (menu "Phiếu giá chủ đầu tư", số `CUST/IPC/…`); phần này nằm **ngoài phạm vi** và chỉ nhắc ở mục 6.

**Ai tham gia** (tên nhóm quyền lấy đúng theo file nguồn; chức danh cụ thể **[?]** vì các file nguồn đều ghi "vai trò từng nhóm chưa xác định", xem N14):

| Vai trò nghiệp vụ | Nhóm quyền / trường trong nguồn | Làm gì trong quy trình |
|---|---|---|
| Người lập PAKD | `job costing user`, `project manager` | Lập, xác nhận, duyệt PAKD (xem tài liệu cung ứng) |
| Nhân viên mua hàng / phụ trách hợp đồng | `purchase user`, `purchase manager` (đơn mua); nút Create Subcontractor Contract không ghi nhóm | Lập đơn mua, tạo và xác nhận hợp đồng NTP, đóng hợp đồng |
| Nhà thầu phụ | Nhóm Cổng thông tin (Portal) có quyền đọc, ghi, tạo trên báo cáo sản lượng; chỉ xem trên IPC | Lập báo cáo sản lượng trên cổng thông tin (**[?]** N6) |
| Kỹ sư công trường | Trường "Kỹ sư công trường" trên IPC | Kiểm khối lượng nghiệm thu (**[?]**, nguồn chỉ có tên trường) |
| Người duyệt báo cáo sản lượng | Trường "Progress Report Approver", lấy từ hợp đồng NTP | Bấm Approve / Reject báo cáo sản lượng (nhóm quyền nút: **[?]**) |
| Quản lý dự án | Trường "Quản lý dự án" trên IPC; nhóm `project manager` | Lập và theo dõi IPC |
| Người phê duyệt IPC | Trường "Người phê duyệt" trên IPC; giai đoạn IPC cấu hình riêng | Duyệt IPC (cách duyệt: **[?]** N8) |
| Kế toán | Nhóm `Billing`, `User` (toàn quyền IPC); `account invoice` | Lập, vào sổ Vendor Bill; tạo bút toán giữ lại; thanh toán |
| Người đề nghị thanh toán / người duyệt | Theo [tài liệu mua hàng](./mua_hang_rfq_den_thanh_toan.md#5-điểm-kiểm-soát) | Lập, trình, duyệt đề nghị thanh toán |

## 2. Sơ đồ luồng

```mermaid
flowchart TD
    A["1. PAKD (job.costing)<br/>Draft → Đã xác nhận → Approved<br/>xem tài liệu cung ứng"] --> B["2a. Đơn mua / RFQ<br/>purchase.order: Đơn mua hàng"]
    B -->|"Create Subcontractor Contract<br/>(chỉ khi đơn ở trạng thái Đơn mua hàng)"| C["2b. Hợp đồng NTP<br/>purchase.order, Là hợp đồng nhà thầu = đúng<br/>sinh ra ở trạng thái RFQ"]
    C -->|"Confirm / Approve Order<br/>Contract Status: Draft → In Progress"| D["Hợp đồng NTP đang thực hiện"]
    D -.->|"Request Advance Payments<br/>(tùy chọn)"| D1["Đề nghị tạm ứng NTP<br/>xem N11"]
    D --> E["3. NTP báo cáo sản lượng<br/>project.progress.report<br/>Nháp → Đã gửi → Đã duyệt / Đã từ chối"]
    E -->|"Approve"| F["Báo cáo sản lượng Đã duyệt"]
    F -.->|"mối nối sang IPC chưa rõ - N7"| G
    D -->|"Create Vendor IPC<br/>(Contract Status = In Progress)"| G["4. Phiếu giá IPC nhà thầu<br/>construction.ipc, loại Tiến độ thanh toán"]
    G -->|"Add Lines from BOQ + Compute<br/>nhập khấu trừ / thu hồi / giữ lại"| H["IPC đã tính<br/>Giá trị thanh toán đợt này"]
    H -->|"5. Chuyển giai đoạn IPC<br/>Người phê duyệt - N8"| I["IPC Is Approved"]
    I -->|"Create Vendor Bill<br/>(cần Sản phẩm giữ lại + Sản phẩm thu hồi tạm ứng)"| J["6. Vendor Bill Nháp<br/>account.move, liên kết IPC"]
    J -->|"Post - xem tài liệu mua hàng"| K["Vendor Bill Đã vào sổ"]
    I -->|"Create Manual Entries<br/>(nếu giai đoạn cho phép) - N10"| K2["Bút toán giữ lại"]
    K -->|"Payment Request trên IPC<br/>hoặc Request Payments trên bill"| L["7. Đề nghị thanh toán"]
    L -->|"Duyệt, vào sổ, thanh toán<br/>xem tài liệu mua hàng"| M["Phiếu thanh toán<br/>account.payment"]
    D -->|"Close Contract"| N["Hợp đồng Completed"]
    C -.->|"Cancel / Set To Draft"| X["Đã hủy"]
    I -.->|"Create IPC điều chỉnh giá trị<br/>(chỉ IPC Approved / Paid)"| G2["IPC điều chỉnh"]
```

Ghi chú sơ đồ: mũi tên liền là luồng chính; mũi tên chấm là nhánh tùy chọn, ngoại lệ hoặc **chỗ nguồn chưa nối rõ** (N7, N8, N10, N11). Các giai đoạn IPC do cấu hình ("Giai đoạn IPC") nên tên giai đoạn cụ thể không có trong nguồn.

## 3. Bảng từng bước

Menu ghi theo nhãn trong file menu nguồn ([du_an_thi_cong.md](../du_an_thi_cong/menus/du_an_thi_cong.md), [mua_hang.md](../mua_hang/menus/mua_hang.md)). "Trạng thái" của IPC là giai đoạn cấu hình được, nên cột này ghi theo cờ (Is Approved, Is Paid…) khi nguồn không nêu tên.

| Bước | Người làm | Menu | Thao tác / nút bấm | Trạng thái trước → sau | Chứng từ sinh ra | Lỗi hay gặp (nguyên văn trong nguồn) |
|---|---|---|---|---|---|---|
| **1. Lập và duyệt PAKD** | Người lập PAKD | Jobs → Job Costs → Job Cost Sheets | Làm đúng theo [cung_ung_cho_ban_hang.md, bước 2–3](./cung_ung_cho_ban_hang.md): Create Job Cost Sheet từ báo giá, **Confirm**, **Approve**. Trên PAKD có ô đếm "Số hợp đồng nhà thầu" và nút xem hợp đồng nhà thầu (`action_view_subcontractor_contracts`) | PAKD Draft → Đã xác nhận → **Approved** | PAKD `job.costing` (`COST-SHEET/…`) | Xem tài liệu cung ứng (C1, C2). Nguồn **không nêu nút nào trên PAKD tạo thẳng hợp đồng NTP** (N1) |
| **2a. Lập đơn mua cho gói thầu NTP** | Nhân viên mua hàng | Purchase → Orders → Requests for Quotation / Purchase Orders (nhãn Anh theo nguồn) | Lập RFQ, **Confirm Order**, **Approve Order** như đơn mua thường; dòng đơn có "mã chi phí công việc / dòng chi phí công việc" (job cost line) nối về PAKD | RFQ → To Approve → **Đơn mua hàng** (xem N2) | Đơn mua `purchase.order` | "Subcontract products cannot be used on commercial purchase orders." (khi đơn thường chứa sản phẩm thầu phụ). Chi tiết RFQ/duyệt: [mua_hang_rfq_den_thanh_toan.md, bước 1](./mua_hang_rfq_den_thanh_toan.md) |
| **2b. Tạo hợp đồng NTP** | Nhân viên mua hàng / phụ trách hợp đồng | Trên đơn mua; xem lại ở Purchase → Orders → Subcontractor Contract (menu "Hợp đồng nhà thầu") và Quản lý hợp đồng → Các Gói thầu NTP | Bấm **Create Subcontractor Contract** (hiện khi đơn **chưa** là hợp đồng nhà thầu **và** ở trạng thái Đơn mua hàng). Hệ thống sao chép đối tác, nhà thầu, dự án hợp đồng, các dòng (sản phẩm, tên, số lượng, đơn vị, đơn giá, mã và dòng chi phí công việc, thuế) sang một đơn mua mới, gán "Là hợp đồng nhà thầu", nguồn gốc = tên đơn gốc, đơn mua gốc = ID đơn gốc, rồi mở form hợp đồng nhà thầu | Đơn gốc không đổi → đơn mới **RFQ**, Contract Status **Draft** | Hợp đồng NTP (đơn mua có `Là hợp đồng nhà thầu`) | Điều kiện trước ghi mâu thuẫn: mục thủ tục liệt kê mọi trạng thái, bảng nút chỉ cho trạng thái Đơn mua hàng (N3). "You cannot delete Subcontractor Contracts that are not in Draft state." |
| **2c. Hoàn thiện và xác nhận hợp đồng NTP** | Nhân viên mua hàng; người duyệt đơn | Menu "Hợp đồng nhà thầu" | Nhập: Số tham chiếu hợp đồng, Ngày hợp đồng, Ngày bắt đầu/kết thúc, Gói thầu (Construction Package), Loại hình dịch vụ, **Tỷ lệ tạm ứng**, **Điều khoản thu hồi tạm ứng**, **Tỷ lệ thu hồi tạm ứng**, **Các khoản giữ lại**, **Chi tiết hợp đồng**, **Người duyệt báo cáo sản lượng**. Bấm **Confirm** (hiện khi Contract Status = Draft), sau đó Approve Order nếu cần | Contract Status **Draft → In Progress** (suy từ trạng thái đơn, xem N2) | – | Nguồn không nêu lỗi riêng cho Confirm. Nhóm quyền các nút này: **[?]** |
| **2d. Tạm ứng cho NTP (tùy chọn)** | Nhân viên mua hàng, kế toán | Trên hợp đồng NTP | **Request Advance Payments** (hiện khi hợp đồng In Progress và chưa lập hóa đơn hết). Tạo đề nghị tạm ứng; số tiền tạm ứng tự tính từ các phiếu thanh toán tạm ứng đã liên kết | – | Đề nghị tạm ứng (loại chứng từ: **[?]**, N11), phiếu thanh toán tạm ứng | Nguồn không nêu câu báo lỗi |
| **3. NTP báo cáo sản lượng** | NTP (qua cổng thông tin, **[?]** N6) hoặc người dùng dự án | Báo Cáo Sản Lượng → Báo Cáo Sản Lượng AB / BB' (cái nào dành cho NTP: **[?]** N5); Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | Tạo báo cáo: chọn **Loại = Nhà thầu**, **Hợp đồng nhà thầu phụ**, **Ngày bắt đầu / kết thúc báo cáo**; hệ thống tự điền các dòng sản lượng (task deliverable) khi đổi hợp đồng hoặc ngày; nhập sản lượng thực hiện đợt này; bấm **Submit** | Báo cáo **Nháp → Đã gửi** | Báo cáo sản lượng `project.progress.report` | "Week start date must be before week end date."; "You cannot delete Project Progress Reports that are not in Draft state."; "You cannot duplicate a progress report." |
| **3b. Duyệt báo cáo sản lượng** | Người duyệt báo cáo sản lượng (lấy từ hợp đồng) | Trên form báo cáo | **Approve** hoặc **Reject**; báo cáo bị từ chối đưa về Nháp bằng **Draft** | Đã gửi → **Đã duyệt**; hoặc → **Đã từ chối** → Nháp | – | Điều kiện hiện nút trong nguồn bị đảo nghĩa (N4) |
| **4a. Tạo IPC từ hợp đồng** | Quản lý dự án / người lập IPC | Trên hợp đồng NTP; xem lại ở Phiếu giá IPC → Phiếu giá nhà thầu chính | Bấm **Create Vendor IPC** (hiện khi Contract Status = In Progress). Cửa sổ tạo IPC nhận sẵn dự án, hợp đồng, nhà thầu. Chọn **Loại thanh toán** (mặc định **Tiến độ thanh toán**), nhập Ngày nghiệm thu, Số biên bản nghiệm thu, Ngày bắt đầu/kết thúc đợt nghiệm thu | (mới) → IPC ở giai đoạn mặc định (`_default_stage`, tên giai đoạn **[?]**) | Phiếu giá IPC `construction.ipc`, số `VENDOR/IPC/…` | "Advance percentage is required."; "The advance percentage must be between 0 and 100." (khi Loại thanh toán thuộc nhóm tạm ứng/phần trăm). Điều kiện hiện nút Create Vendor IPC cũng ghi mâu thuẫn (N3) |
| **4b. Tập hợp sản lượng vào IPC** | Quản lý dự án | Trên form IPC | Thêm dòng BOQ (cửa sổ chọn chi tiết BOQ, nút **Add Lines from BOQ**), nhập số lượng nghiệm thu từng dòng, bấm **Compute** (chỉ khi IPC chưa Approved, chưa chỉ-đọc). Compute ghi giá trị hợp đồng và phụ lục (trước thuế, thuế, tổng) và các bảng **Giá trị thực hiện (Trước VAT / VAT / Sau VAT)** với kỳ trước, đợt này, lũy kế | Không đổi giai đoạn | Các dòng `executed.value.before.vat`, `executed.value.after.vat`… | Nguồn không nêu lỗi riêng cho Compute. Cách IPC lấy số từ báo cáo sản lượng đã duyệt: **không có** (N7) |
| **4c. Nhập khấu trừ, thu hồi tạm ứng, giữ lại** | Quản lý dự án, kế toán | Trên form IPC (các tab con) | Nhập dòng ở **Các khoản khấu trừ**, **Các khoản thu hồi**, **Các khoản giữ lại**; chọn **Sản phẩm giữ lại** và **Sản phẩm thu hồi tạm ứng**; đặt Tỷ lệ giữ lại (%), Điều khoản thu hồi tạm ứng; ghi **Giá trị khoản phạt** và lý do nếu có. Hệ thống tính **Giá trị thanh toán đợt này** (mục 5.4) | – | – | "You cannot delete this deduction/recovery/retention because it has been inherited by another record."; "Journal must be unique per deduction / per recovery"; "Product must be unique per retention" |
| **5. Phê duyệt IPC** | Người phê duyệt IPC | Trên form IPC | Chuyển giai đoạn IPC (cách bấm và tên nút: **[?]** N8). Giai đoạn có cờ **Is Approved** khóa Compute, Update Tax, Update Analytic. Có thể **Send by Email** gửi IPC cho nhà thầu. Có luồng yêu cầu duyệt (workflow request, ô đếm "Request Count") | IPC → giai đoạn **Is Approved** | Email "Interim Payment Certificate IPC (…)"; yêu cầu quy trình nếu bật | Thông báo "Hồ sơ … bị trả về kiểm tra lại" khi IPC bị trả về Nháp (gửi người tạo) |
| **6. Lập hóa đơn từ IPC** | Kế toán | Trên form IPC; xem lại bằng nút xem Hóa đơn nhà cung cấp | Điền **Lựa chọn = Tạo Hóa đơn NCC**, bấm **Create Vendor Bill**. Hóa đơn nhận: Đối tác = Nhà thầu, Ngày hóa đơn = ngày IPC, Số tham chiếu = tên IPC, mỗi dòng BOQ thành một dòng hóa đơn, thêm dòng cho Sản phẩm giữ lại (nếu Số tiền giữ lại > 0) và Sản phẩm thu hồi tạm ứng (nếu Số tiền thu hồi > 0). Hoặc **Select Existed Vendor Bill** để gắn hóa đơn đã có. Sau đó vào sổ theo tài liệu mua hàng | Bill **Nháp**; sau **Post** → **Đã vào sổ** (xem [bước 3b](./mua_hang_rfq_den_thanh_toan.md)). IPC: Trạng thái hóa đơn Không có hóa đơn → To Invoice → Đã đầy đủ hóa đơn (điều kiện chuyển: **[?]**) | Vendor Bill `account.move` liên kết IPC | "Please select a Retention product before proceeding."; "Please select a Advance Recovery Product before proceeding." Lỗi vào sổ: xem tài liệu mua hàng bước 3b |
| **6b. Bút toán giữ lại (nếu dùng)** | Kế toán | Trên form IPC | **Create Manual Entries** (hiện khi giai đoạn bật "Tạo khoản giữ lại" và chưa tạo) | Is Created Entries: chưa → đã | Bút toán (tài khoản: **[?]**) | Nguồn không nêu lỗi (N10) |
| **7. Đề nghị thanh toán** | Kế toán / người đề nghị | Trên form IPC hoặc trên Vendor Bill | **Payment Request** trên IPC (hiện khi giai đoạn IPC bật "Cho phép yêu cầu thanh toán"): tìm Vendor Bill của IPC (cùng nhà thầu, không hủy, cùng tiền tệ và công ty), mở đề nghị thanh toán với **Số tiền thanh toán hiện tại = Giá trị thanh toán đợt này** của IPC. Hoặc nút **Request Payments** trên Vendor Bill. Duyệt, vào sổ, thanh toán: [bước 4–5 tài liệu mua hàng](./mua_hang_rfq_den_thanh_toan.md) | Đề nghị: (mới) → … theo tài liệu mua hàng | Đề nghị thanh toán (workflow request, nối `hr.expense.sheet` hay không: **[?]** N11); phiếu thanh toán | "No vendor bills found for %(ipc_name)s." |
| **8. Điều chỉnh / thu hồi IPC (nhánh)** | Quản lý dự án | Trên IPC | Tạo IPC thu hồi thanh toán tạm tính, IPC điều chỉnh giá trị (**chỉ cho IPC Tiến độ đã Approved hoặc Paid**) | – | IPC liên kết (Variation / Interim / Interim Recovery) | "Only an Approved or Paid Progress Payment IPC can be adjusted."; "This IPC is not an interim payment." (nút Update Prices) |
| **9. Đóng hợp đồng NTP** | Nhân viên mua hàng | Trên hợp đồng NTP | **Close Contract** (hiện khi In Progress); mở lại bằng **Reopen** (nhóm `Administrator`, hiện khi Completed) | In Progress → **Completed** | – | Nguồn không nêu điều kiện kiểm tra IPC còn dở (N13) |

## 4. Kịch bản ví dụ xuyên suốt

> **Toàn bộ số liệu dưới đây là giả định minh họa**, không lấy từ dữ liệu thật. Tỷ lệ, cơ sở tính và thuế suất cần BA xác nhận (N9). Công thức "Giá trị thanh toán đợt này" lấy từ file nguồn `construction_ipc.md`.

**Tình huống:** Công ty xây dựng X thuê **Công ty TNHH Xây lắp Hòa Bình** (NTP) thi công hạng mục ốp lát công trình A. Giá vốn hạng mục trong PAKD đã duyệt là 1,8 tỷ đồng. Hợp đồng NTP **2.000.000.000 đ chưa VAT**, VAT 10% (giả định). Điều khoản: tạm ứng 20% (= 400.000.000), thu hồi tạm ứng **dần theo %** trên mỗi lần thanh toán, giữ lại bảo hành **5%**.

| Bước | Diễn biến | Số liệu | Trạng thái sau |
|---|---|---|---|
| 1 | Người lập PAKD xác nhận và duyệt PAKD của công trình A (xem tài liệu cung ứng) | Giá vốn dự kiến ốp lát 1.800.000.000 | PAKD **Approved** |
| 2 | Mua hàng lập đơn mua cho Hòa Bình, duyệt thành Đơn mua hàng, bấm **Create Subcontractor Contract** | Đơn mới số `HĐNTP-001` (số giả định) | Hợp đồng NTP **RFQ**, Contract Status **Draft** |
| 3 | Nhập tỷ lệ tạm ứng 20%, điều khoản thu hồi dần theo %, giữ lại 5%, người duyệt báo cáo sản lượng, bấm **Confirm** | Giá trị hợp đồng 2.000.000.000 + VAT 200.000.000 = 2.200.000.000 | Contract Status **In Progress** |
| 4 | Bấm **Request Advance Payments**, chi tạm ứng | 400.000.000 (cơ sở tính 20% là trước hay sau VAT: N9) | Có phiếu thanh toán tạm ứng; "Tạm ứng nhà thầu" trên IPC = 400.000.000 |
| 5 | **Kỳ 1:** Hòa Bình lập báo cáo sản lượng cho kỳ 1, **Submit**; người duyệt bấm **Approve** | Sản lượng kỳ 1: 500.000.000 chưa VAT | Báo cáo **Đã duyệt** |
| 6 | Quản lý dự án bấm **Create Vendor IPC**, thêm dòng BOQ theo sản lượng đã duyệt, bấm **Compute** | Thực hiện trước VAT 500.000.000; VAT 50.000.000; **sau VAT 550.000.000** | IPC số 1, loại Tiến độ thanh toán |
| 7 | Nhập thu hồi tạm ứng 20% × 500.000.000, giữ lại 5% × 500.000.000, khấu trừ 10.000.000 (giả định: chi phí vật tư công ty cấp) | Thu hồi 100.000.000; giữ lại 25.000.000; khấu trừ 10.000.000 | – |
| 8 | Hệ thống tính **Giá trị thanh toán đợt này** | 550.000.000 − (100.000.000 + 10.000.000 + 25.000.000) = **415.000.000** | IPC kỳ 1 đã tính |
| 9 | Duyệt IPC, kế toán bấm **Create Vendor Bill**, kiểm tra, **Post** | Bill gồm các dòng BOQ + dòng giữ lại + dòng thu hồi tạm ứng (dấu của hai dòng này trên bill: N12) | Bill **Đã vào sổ** |
| 10 | Bấm **Payment Request** trên IPC, duyệt đề nghị, thanh toán | Số tiền đề nghị mặc định 415.000.000 | Phiếu thanh toán sinh ra |
| 11 | **Kỳ 2:** sản lượng đợt này 700.000.000 chưa VAT (lũy kế 1.200.000.000); báo cáo sản lượng, IPC số 2, **Compute** | Trước VAT 700.000.000; VAT 70.000.000; sau VAT 770.000.000 | IPC số 2 |
| 12 | Thu hồi 20% × 700.000.000 = 140.000.000 (lũy kế 240.000.000 ≤ 400.000.000); giữ lại 5% × 700.000.000 = 35.000.000 (lũy kế 60.000.000); không khấu trừ | – | "Đã hoàn tất thu hồi tạm ứng" = **Sai** vì 240.000.000 < 400.000.000 |
| 13 | **Giá trị thanh toán đợt này** | 770.000.000 − (140.000.000 + 0 + 35.000.000) = **595.000.000**; thanh toán lũy kế sau hai kỳ = 415.000.000 + 595.000.000 = 1.010.000.000 | Bill, đề nghị, thanh toán như kỳ 1 |

Ghi chú tính toán: ví dụ giả định thu hồi và giữ lại tính trên giá trị **trước VAT** nhưng trừ vào giá trị **sau VAT**, đúng theo công thức nguồn; nguồn không nêu cơ sở tính của thu hồi và giữ lại nên đây có thể không đúng thực tế (N9). Bút toán Nợ/Có: nguồn chỉ ghi "theo trường cấu hình", **không nêu tài khoản cụ thể**.

## 5. Điểm kiểm soát

### 5.1 Phân quyền
- **IPC (`construction.ipc`):** nhóm `Billing` và `User` được xem, sửa, tạo, xóa; Portal chỉ xem; dữ liệu lọc theo công ty đang chọn, Portal chỉ thấy bản ghi thuộc quyền của mình. Các nút Create Vendor IPC, Create Vendor Bill, Payment Request, Compute… **không ghi nhóm quyền** trong nguồn (chỉ `update_analytic_distribution` đòi quyền kế toán phân tích), nên có thể ai có quyền sửa IPC cũng bấm được (N14).
- **Khoản khấu trừ, thu hồi, giữ lại trên IPC:** nhóm "Quản lý dự án" (khấu trừ), "Người dùng nội bộ" (thu hồi và giữ lại) có đủ quyền đọc, ghi, tạo, xóa.
- **Báo cáo sản lượng:** nhóm Người dùng dự án đọc, ghi, tạo, xóa; Cổng thông tin đọc, ghi, tạo (không xóa). Nhóm quyền các nút Submit, Approve, Reject, Draft: **[?]**.
- **Hợp đồng NTP:** theo nhóm của đơn mua (`purchase user`, `purchase manager`). **Reopen** chỉ `Administrator`.
- **Kế hoạch sản lượng thanh toán:** nút Generate Sample và unlink lines ghi nhóm `no one` (chỉ chạy bằng quyền hệ thống).

### 5.2 Chặn và khóa chỉnh sửa
- **Hợp đồng NTP:** chỉ xóa được khi ở trạng thái Draft. Hủy: đơn bị khóa sửa nhiều trường ở trạng thái Đã hủy (xem [purchase_order.md](../mua_hang/models/purchase_order.md)).
- **IPC:** giai đoạn **Chỉ đọc** khóa Dự án, Nhà thầu, Loại IPC, Dòng BOQ, Ngày nghiệm thu, các khoản khấu trừ/thu hồi/giữ lại và nhiều trường khác. Giai đoạn **Is Approved / Is Paid / Có thể hủy bỏ** ẩn Compute, Update Tax, Update Analytic. Giá trị thực hiện, thuế, loại thanh toán luôn khóa trên một số màn hình.
- **Xóa IPC đang hoạt động bị chặn:** "You cannot delete an active IPC record. Please archive it instead." (lưu trữ thay vì xóa).
- **Chặn khi tạo bill hoặc đơn từ IPC:** phải chọn Sản phẩm giữ lại và Sản phẩm thu hồi tạm ứng.
- **Phần trăm tạm ứng** phải có giá trị trong khoảng 0–100.
- **Nút Update Prices** chỉ dùng cho IPC "Khoản thanh toán tạm thời" (interim).
- **Báo cáo sản lượng:** sửa được khi Nháp hoặc Đã gửi; khóa Ngày bắt đầu/kết thúc khi Đã duyệt hoặc Đã từ chối; xóa chỉ khi Nháp; không nhân bản.
- **Tránh trùng đề nghị thanh toán và trùng Bill Reference:** xem [tài liệu mua hàng mục 5.2](./mua_hang_rfq_den_thanh_toan.md).

### 5.3 Ngoại lệ

| Tình huống | Cách xử lý theo nguồn | Còn thiếu / cần kiểm tra |
|---|---|---|
| **Sản lượng báo cáo vượt giá trị hợp đồng / vượt khối lượng BOQ** | **Không có quy tắc chặn hay cảnh báo** trong nguồn. Hệ thống chỉ tính "Giá trị còn lại", "Giá trị thanh toán theo tiến độ còn lại" | N15: có cho vượt không; ai chặn |
| **Phát sinh khối lượng / giá trị** | Tạo IPC điều chỉnh giá trị (chỉ khi IPC Tiến độ đã Approved hoặc Paid); loại thanh toán "Thanh toán biến đổi khối lượng" và "Điều chỉnh giá trị tiến độ". Sửa hợp đồng đã xác nhận: **Create Amendment** (xem [purchase_amendment.md](../mua_hang/models/purchase_amendment.md)) | Phụ lục hợp đồng: đơn mua có Appendix Reference Number, Ngày phụ lục, Ngày bắt đầu/kết thúc, Appendix Status (Active/Inactive). Quan hệ giữa Create Amendment và phụ lục, và việc IPC lấy "Giá trị Hợp đồng & Phụ lục" từ đâu: N16 |
| **Báo cáo sản lượng bị từ chối** | **Reject** → **Draft** để NTP sửa, rồi Submit lại | Điều kiện hiện nút đảo nghĩa (N4) |
| **IPC bị trả về** | Có email "Hồ sơ … bị trả về kiểm tra lại" khi IPC trả về Nháp | Cách trả về và ai có quyền: N8 |
| **Hủy IPC** | Giai đoạn có cờ **Có thể hủy bỏ không** (Is Cancel); xóa bị chặn, phải lưu trữ | IPC đã có Vendor Bill thì xử lý ra sao: N13 |
| **Hủy hợp đồng NTP** | Đơn mua: **Cancel** / **Set To Draft** theo [tài liệu mua hàng mục 5.3](./mua_hang_rfq_den_thanh_toan.md); hủy khi đã có IPC chưa rõ | N13 |
| **Thu hồi tạm ứng chưa xong ở IPC cuối** | Trường "Đã hoàn tất thu hồi tạm ứng" = thu hồi ≥ tạm ứng nhà thầu; điều khoản "Khấu trừ vào lần thanh toán cuối cùng" | Nếu thu hồi vượt hoặc thiếu ở kỳ cuối: N9 |
| **Giải phóng tiền giữ lại (thanh toán bảo hành)** | Đơn mua có bảng **Các khoản giữ lại** theo dõi giá trị giữ thực tế và giá trị đã thanh toán | Quy trình trả tiền giữ lại không có trong nguồn (N10) |

### 5.4 Công thức và quan hệ số liệu trên IPC (theo file nguồn)

- **Giá trị thanh toán đợt này** = Giá trị thực hiện (Sau VAT) − Tổng (Số tiền thu hồi + Số tiền khấu trừ + Số tiền giữ lại).
- **Giá trị nghiệm thu lũy kế** = Giá trị đã nghiệm thu trước đó + Giá trị IPC cuối cùng. "Đã nghiệm thu trước đó" tính theo cùng dự án và cùng nhà thầu (các IPC trước).
- **Giá trị thực hiện lũy kế** = Giá trị thực hiện đến kỳ trước + Giá trị thực hiện đợt này (cho từng bảng Trước VAT / Sau VAT).
- **Giá trị khấu trừ / thu hồi / giữ lại lũy kế** = giá trị kỳ trước + giá trị đợt này (ba model con làm giống nhau; riêng giữ lại cộng "Planned amount").
- **Giá trị thanh toán lũy kế** = Giá trị thanh toán kỳ trước + Giá trị thanh toán đợt này.
- **Đã hoàn tất thu hồi tạm ứng** = Số tiền thu hồi tạm ứng ≥ Tạm ứng nhà thầu (đối với IPC nhà thầu); "Tạm ứng nhà thầu" lấy từ Số tiền tạm ứng trên hợp đồng NTP.
- **Giá trị hợp đồng** trên IPC nhà thầu = Tổng tiền của đơn mua liên kết.
- **Tổng tiền** = Tổng giá trị điều chỉnh + Tổng thuế + Số tiền điều chỉnh IPC (nguồn ghi vậy, nhưng đồng thời một công thức khác trong hồ sơ kỹ thuật lại tính "Giá trị phải thanh toán ròng" từ giá trị trước thuế, giữ lại, thu hồi, khấu trừ: hai cách tính cùng tồn tại, N9).

## 6. Nhánh phụ không nằm trong luồng chính (chỉ nhắc)

IPC chủ đầu tư (`CUST/IPC/…`, hóa đơn bán, thu hồi tạm ứng của khách), hợp đồng khách hàng và lệnh thay đổi (`construction.change.order`, nút Create Customer Contract), thanh toán ngoại thương (Recognize Acceptance Value, Request Payment, hóa đơn CDI: chỉ hiện khi bật cờ Foreign Trade; file nguồn IPC dịch cờ này nhầm thành "Giao dịch ngoại tệ"), kế hoạch sản lượng thanh toán `deliverable.payment.plan` (xem N5), phiếu kho thầu phụ (nút xem phiếu nhập kho từ IPC), báo cáo IPC (IPC Report, Construction Value Sheet, Payment Summary).

## 7. Link các file model liên quan

| Bước | File tài liệu nghiệp vụ | Hồ sơ kỹ thuật |
|---|---|---|
| 1. PAKD | [job_costing.md](../du_an_thi_cong/models/job_costing.md), [cung_ung_cho_ban_hang.md](./cung_ung_cho_ban_hang.md) | [_tech/du_an_thi_cong/job_costing.md](../_tech/du_an_thi_cong/job_costing.md) |
| 2. Hợp đồng NTP | [purchase_order.md](../mua_hang/models/purchase_order.md), [purchase_amendment.md](../mua_hang/models/purchase_amendment.md), [contract_detail.md](../du_an_thi_cong/models/contract_detail.md), [purchase_order_advance_line.md](../du_an_thi_cong/models/purchase_order_advance_line.md), [purchase_order_retention.md](../du_an_thi_cong/models/purchase_order_retention.md), [purchase_order_wizard.md](../du_an_thi_cong/models/purchase_order_wizard.md), [project_task.md](../du_an_thi_cong/models/project_task.md) (nút Create Subcontractor Job), menu [mua_hang.md](../mua_hang/menus/mua_hang.md) | [_tech/SCM/purchase_order.md](../_tech/SCM/purchase_order.md), [_tech/du_an_thi_cong/contract_detail.md](../_tech/du_an_thi_cong/contract_detail.md), [_tech/du_an_thi_cong/purchase_order_retention.md](../_tech/du_an_thi_cong/purchase_order_retention.md) |
| 3. Báo cáo sản lượng, kế hoạch sản lượng | [progress_report.md](../du_an_thi_cong/models/progress_report.md), [deliverable_payment_plan.md](../du_an_thi_cong/models/deliverable_payment_plan.md), [deliverable_payment_plan_line.md](../du_an_thi_cong/models/deliverable_payment_plan_line.md), [payment_plan_scurve.md](../du_an_thi_cong/models/payment_plan_scurve.md) | [_tech/du_an_thi_cong/project_progress_report.md](../_tech/du_an_thi_cong/project_progress_report.md), [_tech/du_an_thi_cong/deliverable_payment_plan.md](../_tech/du_an_thi_cong/deliverable_payment_plan.md) |
| 4–5. IPC | [construction_ipc.md](../du_an_thi_cong/models/construction_ipc.md), [ipc_type.md](../du_an_thi_cong/models/ipc_type.md), [ipc_boq_select_wizard.md](../du_an_thi_cong/models/ipc_boq_select_wizard.md), [ipc_invoice_line_wizard.md](../du_an_thi_cong/models/ipc_invoice_line_wizard.md), [executed_value_before_vat.md](../du_an_thi_cong/models/executed_value_before_vat.md), [executed_value_after_vat.md](../du_an_thi_cong/models/executed_value_after_vat.md), menu [du_an_thi_cong.md](../du_an_thi_cong/menus/du_an_thi_cong.md) | [_tech/du_an_thi_cong/construction_ipc.md](../_tech/du_an_thi_cong/construction_ipc.md), [_tech/du_an_thi_cong/ipc_type.md](../_tech/du_an_thi_cong/ipc_type.md) |
| 4c. Khấu trừ, thu hồi, giữ lại | [construction_ipc_deduction.md](../du_an_thi_cong/models/construction_ipc_deduction.md), [construction_ipc_recovery.md](../du_an_thi_cong/models/construction_ipc_recovery.md), [construction_ipc_retention.md](../du_an_thi_cong/models/construction_ipc_retention.md), [retention_mixin.md](../du_an_thi_cong/models/retention_mixin.md) | [_tech/du_an_thi_cong/construction_ipc_deduction.md](../_tech/du_an_thi_cong/construction_ipc_deduction.md), [construction_ipc_recovery.md](../_tech/du_an_thi_cong/construction_ipc_recovery.md), [construction_ipc_retention.md](../_tech/du_an_thi_cong/construction_ipc_retention.md) |
| 6–7. Vendor Bill, đề nghị thanh toán, thanh toán | Xem bảng link của [mua_hang_rfq_den_thanh_toan.md, mục 7](./mua_hang_rfq_den_thanh_toan.md) | [_tech/ke_toan_tai_chinh/account_move.md](../_tech/ke_toan_tai_chinh/account_move.md), [_tech/ke_toan_tai_chinh/account_payment.md](../_tech/ke_toan_tai_chinh/account_payment.md) |

## 8. Cảnh báo chất lượng nguồn

- `construction_ipc.md` (nháp 2026-11-24) có nhiều ô "Điều kiện trước" bị **đảo nghĩa hoặc lẫn nhãn** (ví dụ nút Create Purchase Order / Create Vendor Bill, nút Payment Request, "giao dịch ngoại tệ" thay cho "Foreign Trade"), và mục "Hướng dẫn thao tác" chỉ liệt kê nút kèm điều kiện hiện chứ không mô tả từng bước. Khi mâu thuẫn tài liệu này ưu tiên cột "Hiện khi" và hồ sơ kỹ thuật `_tech/…`.
- Ba file `construction_ipc_deduction/recovery/retention.md`, `contract_detail.md`, `executed_value_*.md` chỉ có công thức cộng dồn và quyền; phần quy trình, nút, thao tác ghi "[?] chưa xác định". Ví dụ số trong các file này (100.000, 150.000.000…) là số minh họa của nguồn.
- Ví dụ trong `construction_ipc.md` mục "Kịch bản" trộn IPC khách hàng và IPC nhà thầu, nên không dùng lại nguyên văn.
- Hồ sơ kỹ thuật của IPC cho biết **trạng thái IPC là model cấu hình `ipc.stage` ("Giai đoạn IPC")** với các cờ Chỉ đọc, Is Approved, Is Paid, Có thể hủy bỏ, Cho phép yêu cầu thanh toán, Tạo khoản giữ lại; **không có file model nào mô tả giai đoạn này**, nên mọi chuyển giai đoạn đều **[?]**.
- Cửa sổ tạo IPC từ hợp đồng (action `purchase_subcontractor_contract_odoo.action_purchase_vendor_ipc_wizard`) và model dòng sản lượng `task.deliverable.custom` **không có file tài liệu riêng** trong `docs/`.

## 9. Các chỗ cần BA xác nhận

| Mã | Nội dung cần xác nhận | Nguồn mâu thuẫn hoặc thiếu |
|---|---|---|
| **N1** | **Mối nối PAKD → hợp đồng NTP:** có nút nào trên PAKD tạo thẳng hợp đồng NTP không, hay luôn đi qua đơn mua rồi Create Subcontractor Contract? Dòng chi phí PAKD (job cost line) có hạn mức chặn tổng giá trị hợp đồng NTP không? | PAKD chỉ có ô đếm "Số hợp đồng nhà thầu" và nút xem; đơn mua có "Số dòng chi phí công việc" nhưng không có quy tắc |
| **N2** | Hợp đồng NTP đi qua bước **To Approve / Approve Order** hay Confirm thẳng thành In Progress? Contract Status tính từ trạng thái đơn như thế nào (Draft/In Progress/Completed/Cancelled) | `purchase_order.md` ghi Confirm hiện khi Contract Status = Draft, trong khi RFQ → To Approve → Đơn mua hàng (cùng bất định M2 của tài liệu mua hàng) |
| **N3** | Điều kiện hiện nút **Create Subcontractor Contract** (chỉ khi đơn đã ở trạng thái Đơn mua hàng hay mọi trạng thái) và nút **Create Vendor IPC** (điều kiện "Là hợp đồng nhà thầu" hay "Contract Status = In Progress"; hai mô-đun khai báo hai điều kiện khác nhau) | Bảng nút và mục "Điều kiện trước" mâu thuẫn; hồ sơ kỹ thuật có hai dòng cho Create Vendor IPC |
| **N4** | Điều kiện hiện nút trên **báo cáo sản lượng**: nguồn ghi Reject chỉ hiện khi trạng thái là Đã từ chối, Approve ghi "Trạng thái khác Đã gửi", Draft ghi "khác Đã từ chối": có đảo nghĩa không (đúng quy trình là Reject/Approve ở Đã gửi, Draft ở Đã từ chối)? | `progress_report.md` mục Quy trình và mục nút |
| **N5** | Hai menu **Báo Cáo Sản Lượng AB** và **BB'** (AB là chủ đầu tư – nhà thầu chính, BB' là nhà thầu chính – NTP?) và menu **Đối tác → Kế hoạch sản lượng / Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu**: cái nào dùng cho NTP báo cáo? **Kế hoạch sản lượng thanh toán** (`deliverable.payment.plan`) có thuộc quy trình NTP hay chỉ là kế hoạch phía chủ đầu tư (có trường "kế hoạch nhà đầu tư")? | Menu chỉ có tên; file kế hoạch nói về đường cong S, hệ số 0,8 và biến số ngẫu nhiên của chức năng Generate Sample |
| **N6** | **NTP có tự nhập báo cáo sản lượng trên cổng thông tin không?** Nhóm Portal có quyền đọc, ghi, tạo trên báo cáo; có module `job_deliverable_portal` sửa trường nhà thầu nhưng không có mô tả giao diện. "Định kỳ" là theo tuần hay theo kỳ nào (nguồn đặt tên trường là Week Start/End Date, nhãn Việt là Ngày bắt đầu/kết thúc báo cáo) | Không có tài liệu cổng thông tin trong `docs/` |
| **N7** | **Báo cáo sản lượng đã duyệt có tự động chuyển số vào IPC không?** Trong nguồn, IPC lấy số từ BOQ và bảng "Giá trị thực hiện"; báo cáo sản lượng chỉ liên kết với hợp đồng NTP và dòng deliverable. Nguồn **không có** khóa, nút hay hàm nối hai bên. Mục "Liên kết phân hệ" của báo cáo sản lượng ghi "chưa xác định [?]". Quy trình hiện tại: kế toán/QLDA nhập tay hay nút **Add Lines from BOQ** lấy theo sản lượng đã duyệt? | `progress_report.md`, `construction_ipc.md` |
| **N8** | **Phê duyệt IPC:** tên các giai đoạn IPC, nút/cách chuyển giai đoạn, ai được chuyển, giai đoạn nào có cờ Is Approved, Is Paid, Cho phép yêu cầu thanh toán; có dùng luồng yêu cầu duyệt (workflow request) không; vai trò của trường "Người phê duyệt", "Kỹ sư công trường", "Progress Report Approver" | IPC "không có trường trạng thái" trong tài liệu nghiệp vụ, còn hồ sơ kỹ thuật cho thấy trạng thái là model cấu hình `ipc.stage` |
| **N9** | **Cách tính tiền trên IPC:** (a) cơ sở tính thu hồi tạm ứng và giữ lại (trước hay sau VAT; trên giá trị đợt này hay lũy kế; công thức tự tính "Planned amount" từ Tỷ lệ giữ lại); (b) hai cách tính cùng tồn tại ("Giá trị thanh toán đợt này" trừ từ giá trị sau VAT, "Giá trị phải thanh toán ròng" tính từ giá trị trước thuế): cái nào đúng, cái nào hiển thị; (c) cơ sở tính "Tỷ lệ tạm ứng" 20% (giá trị trước hay sau VAT); (d) "Tỷ lệ giữ lại (%)" lấy từ dự án (tự điền khi đổi dự án) hay từ hợp đồng NTP (Các khoản giữ lại: theo %, hoặc số tiền cố định); (e) kỳ cuối thu hồi vượt/thiếu thì xử lý ra sao | `construction_ipc.md` (hai công thức), hồ sơ kỹ thuật chỉ có danh sách phụ thuộc, không có thân công thức |
| **N10** | **Giữ lại:** nút **Create Manual Entries** tạo bút toán gì, tài khoản nào, khi nào dùng thay cho dòng giữ lại trên Vendor Bill; quy trình **trả tiền giữ lại** (bảo hành) và đối chiếu với bảng "Các khoản giữ lại" trên hợp đồng; tên "Sản phẩm giữ lại" / "Sản phẩm thu hồi tạm ứng" là sản phẩm dịch vụ nào, cấu hình ở đâu | Nguồn chỉ có tên nút và công thức "đã thanh toán" của `purchase.order.retention` |
| **N11** | **Đề nghị thanh toán và đề nghị tạm ứng của NTP:** nút Payment Request trên IPC và Request Payments trên Vendor Bill mở chứng từ gì (`workflow request`, hay cùng là `hr.expense.sheet` như tài liệu mua hàng M6)? Request Advance Payments tạo chứng từ gì và sau duyệt có tự sinh phiếu thanh toán tạm ứng không? | Nguồn chỉ có tên hàm `action_create_move_payment_request`, `action_create_purchase_advance_payment_request` |
| **N12** | Dấu của dòng **Sản phẩm giữ lại / thu hồi tạm ứng** trên Vendor Bill (trên đơn mua nguồn ghi đơn giá âm, trên bill chỉ ghi "tạo thêm dòng"); tổng bill có bằng "Giá trị thanh toán đợt này" của IPC không; "Lựa chọn" (Tạo Hóa đơn NCC / Tạo Đơn mua hàng / Hóa đơn khách hàng) dùng thế nào với IPC nhà thầu | `construction_ipc.md` mục Create Vendor Bill / Create Purchase Order |
| **N13** | **Hủy / đóng:** hủy IPC đã có Vendor Bill, hủy hợp đồng NTP đã có IPC, **Close Contract** có chặn khi còn IPC chưa thanh toán hoặc tiền giữ lại chưa trả không | Không có quy tắc trong nguồn |
| **N14** | Nhóm quyền cụ thể cho từng nút (Create Subcontractor Contract, Create Vendor IPC, Compute, Create Vendor Bill, Payment Request, Close Contract, các nút báo cáo sản lượng); nhóm "Quản lý dự án" của các model con và `Billing`/`User` của IPC tương ứng chức danh nào | Cột nhóm quyền đa số trống; "vai trò chưa xác định [?]" |
| **N15** | **Sản lượng vượt hợp đồng:** hệ thống có chặn/cảnh báo khi giá trị nghiệm thu lũy kế vượt giá trị hợp đồng (kể cả phụ lục), hoặc khối lượng BOQ vượt khối lượng hợp đồng không | Nguồn không nêu |
| **N16** | **Phụ lục và phát sinh:** quan hệ giữa **Create Amendment** (phiên bản đơn mua), các trường **Phụ lục hợp đồng** (số, ngày, trạng thái Active/Inactive), bảng **Chi tiết hợp đồng** (`contract.detail`: đơn mua, số tham chiếu, ngày hiệu lực, giá trị chưa thuế) và trường "Giá trị Hợp đồng & Phụ lục Hợp đồng" mà Compute tính trên IPC; phát sinh NTP đi qua phụ lục hay IPC điều chỉnh | `contract_detail.md` ghi "[?] chưa xác định"; `construction.change.order` chỉ có nút phía khách hàng |
| **N17** | Nhãn menu tiếng Anh (Purchase → Orders → Subcontractor Contract, Projects…) chưa có bản dịch; BA chốt nhãn Việt. Menu "Các Gói thầu NTP" (Quản lý hợp đồng) mở model nào, có phải lệnh giao việc thầu phụ `Subcontractor Job` (số `SUBCONTRACTOR/JOB/…`, tạo từ nút Create Subcontractor Job trên công việc) và nằm ở bước nào của quy trình | `du_an_thi_cong.md` mục menu; `project_task.md` |

Các mã **M** (RFQ, nhập kho, Vendor Bill, đề nghị thanh toán, thanh toán) và **C** (PAKD, yêu cầu mua hàng) vẫn áp dụng và nằm trong hai tài liệu liên quan.
