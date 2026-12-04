---
title: Quy trình tổng thể Thương mại (Trading) và Thi công (Construction)
linh_vuc: Bán hàng – Mua hàng – Kho – Dự án & Thi công – Kế toán & Tài chính
loai: quy_trinh
model: crossovered.budget, sale.order, job.costing, material.purchase.requisition, purchase.requisition, purchase.order, stock.picking, account.move, account.payment, hr.expense.sheet, employee.advance, project.project, project.task, construction.change.order, sale.amendment, purchase.amendment, project.progress.report, construction.ipc
do_tin_cay: Code
cap_nhat: 2026-11-29
---
# Quy trình tổng thể Thương mại và Thi công

Tài liệu này ghép hai luồng chính của công ty theo sơ đồ swimlane:
- **TRADING / Inter-company**: bán vật tư, mua theo đơn bán, kể cả mua bán giữa các công ty trong nhóm.
- **CONSTRUCTION**: thi công theo hợp đồng chủ đầu tư (HĐ AB) và hợp đồng nhà thầu phụ (HĐ BB').

Với mỗi bước trên sơ đồ, tài liệu chỉ ra bốn điểm: chứng từ nào trên Xboss đảm nhận, chứng từ nối với nhau ra sao, luồng chuẩn (happy case) đã chạy được đến đâu, và các tình huống ngoại lệ (abnormal case) nào hệ thống chưa xử lý.

Chi tiết từng đoạn nằm ở ba tài liệu con:
- [Mua hàng từ RFQ đến thanh toán](./mua_hang_rfq_den_thanh_toan.md)
- [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md)
- [Thi công và thanh toán nhà thầu phụ](./thi_cong_nha_thau_phu.md)

Bằng chứng kỹ thuật cho từng dòng nằm ở [hồ sơ kỹ thuật](../_tech/quy_trinh/quy_trinh_tong_the.md).

> **Lưu ý:** Mức tin cậy chung là `[Code]`: suy ra từ mã nguồn, chưa thử trên giao diện thật. Workflow duyệt cấu hình trong cơ sở dữ liệu, module liên công ty và các bản vá nóng có đang được cài hay không đều chưa xác định, và được ghi `[?]` tại chỗ.

### Thẻ tra cứu nhanh
- Hai luồng đi qua những chứng từ nào: [mục 2](#2-bản-đồ-tổng-thể)
- Chứng từ nối với nhau bằng trường nào: [mục 3](#3-mối-liên-hệ-giữa-các-chứng-từ)
- Đối chiếu từng ô trên sơ đồ: [mục 4](#4-đối-chiếu-từng-bước-trên-sơ-đồ)
- Phần đã chạy được: [mục 5](#5-đánh-giá-happy-case)
- Phần chưa đáp ứng: [mục 6](#6-đánh-giá-abnormal-case)
- Bộ hồ sơ demo dự án T3: [mục 7](#7-bộ-hồ-sơ-demo-dự-án-t3)

## 1. Mục đích, phạm vi, vai trò

**Mục đích:** có một bản đồ chung cho BA, kế toán, mua hàng, ban chỉ huy công trường. Bản đồ dùng để:
- biết mỗi ô trên sơ đồ nghiệp vụ là chứng từ nào trên hệ thống;
- biết ô "HT kiểm tra ..." đang thật sự chặn chứng từ, chỉ cảnh báo, hay chưa có;
- lập danh sách việc cần làm thêm.

**Phạm vi:** toàn bộ hai luồng trên sơ đồ, từ ngân sách năm đến khi tiền về hoặc tiền chi ra. Bút toán chi tiết, giá vốn và báo cáo tài chính nằm ngoài phạm vi.

| Lane trên sơ đồ | Bộ phận (theo sơ đồ) | Chứng từ trên Xboss |
|---|---|---|
| Budget / Ngân sách | Kế toán quản trị | Ngân sách |
| Sale Orders / Sales Contracts | Kinh doanh | Đơn bán hàng; Hợp đồng chủ đầu tư (đơn bán có đánh dấu hợp đồng khách hàng) |
| PAKD vật tư / Job Cost Sheets | Kinh doanh, Quản lý dự án | Phương án kinh doanh (PAKD), dòng PAKD |
| Projects, Job Orders | Quản lý dự án | Dự án; Lệnh thi công (công việc dự án có đánh dấu lệnh thi công) |
| Subcontractor Jobs, Subcontractor Contracts | Quản lý dự án, Mua hàng | Gói thầu phụ (công việc dự án); Hợp đồng nhà thầu phụ (đơn mua có đánh dấu hợp đồng nhà thầu) |
| Purchase Requisition | Mua hàng, Công trường | Yêu cầu vật tư (YC mua hàng); Hợp đồng khung |
| Purchase Orders | Mua hàng | Đơn mua hàng |
| Inventory / Kho | Thủ kho | Phiếu nhập, phiếu xuất, phiếu điều chuyển ra công trường |
| Báo cáo sản lượng | NTP, Kỹ sư công trường | Báo cáo sản lượng |
| IPC AB / IPC BB' | Quản lý dự án, Kế toán | Phiếu giá IPC chủ đầu tư / Phiếu giá IPC nhà thầu |
| Invoice / Bill, Sales Invoices / Vendor Bills | Kế toán | Hóa đơn bán ra, hóa đơn mua vào |
| Outgoing / Incoming Payments | Kế toán, người đề nghị | Đề nghị tạm ứng / thanh toán; Thanh toán |
| Tạm ứng BĐH | Ban điều hành công trường | Tạm ứng nhân viên lập từ yêu cầu vật tư |

Ai được bấm nút nào xem mục Phân quyền ở từng tài liệu con. Vai trò thực tế của từng nhóm quyền chưa xác định `[?]`.

## 2. Bản đồ tổng thể

Quy ước trong hai sơ đồ dưới:
- Mũi tên liền: hệ thống có nút sinh chứng từ kế tiếp.
- Mũi tên chấm: người dùng tự tạo, hoặc hệ thống chưa nối.
- Nhãn kiểm soát trong ô "HT kiểm tra":
  - **[CHẶN]**: hệ thống báo lỗi, không cho đi tiếp.
  - **[CẢNH BÁO]**: chỉ tô màu hoặc tạo việc cần làm.
  - **[KHÔNG]**: chưa có kiểm tra nào.

### 2.1 Luồng Thương mại (Trading)

```mermaid
flowchart TD
    B0["Ngân sách năm<br/>(Nháp → Xác nhận → Duyệt)"]
    S1["Đơn bán hàng<br/>tiếp nhận yêu cầu"] -->|"nút Tạo PAKD<br/>(1 PAKD / đơn bán)"| P2["PAKD vật tư<br/>phân tích, chọn sơ bộ NCC"]
    P2 -->|"nút Cập nhật báo giá"| S1
    P2 -->|"nút Tạo PR<br/>(chỉ khi PAKD Nháp)"| R3["Yêu cầu mua hàng<br/>(+ Hợp đồng khung nếu có)"]
    S1 -.->|"KH xác nhận<br/>không ràng với PAKD/PR/PO"| S4["Đơn bán đã xác nhận"]
    R3 -->|"Duyệt → nút Tạo PO<br/>1 PO / NCC, giá HĐ khung"| PO5["Đơn mua / HĐ mua bán<br/>đàm phán"]
    PO5 --- K6{{"HT kiểm tra dự toán chi phí<br/>[CẢNH BÁO]"}}
    PO5 --- K9{{"HT kiểm tra ngân sách<br/>[CẢNH BÁO]"}}
    B0 -.->|"so theo tài khoản phân tích"| K9
    PO5 -->|"Phê duyệt / ký HĐ"| PO7["Đơn mua đã duyệt"]
    PO7 -->|"nút Đề nghị tạm ứng<br/>[CHẶN] vượt giá trị PO"| A8["Đề nghị TƯ NCC → Thanh toán"]
    PO7 -->|"tự sinh hoặc nút Nhận hàng"| W10["Phiếu nhập kho"]
    W10 -->|"báo lệch số lượng về đơn bán"| S4
    S4 -->|"tự sinh"| W11["Phiếu giao hàng<br/>chỉ lấy lô nhập từ PO cùng chuỗi"]
    W10 -->|"nút Tạo hóa đơn<br/>[CHẶN] vượt SL nhận"| BL12["Hóa đơn NCC"]
    BL12 -->|"đề nghị thanh toán"| PY13["Thanh toán NCC<br/>cấn trừ tạm ứng"]
    W11 -->|"nút Tạo hóa đơn"| IV14["Hóa đơn bán ra"]
    P2 -.->|"đường thứ 2: xuất hóa đơn từ PAKD"| IV14
    IV14 --> RC15["Ghi nhận thanh toán KH<br/>tự cấn trừ tạm ứng nếu bật"]
    PO7 -.->|"liên công ty: PO ↔ SO tự sinh [?]"| IC["Đơn bán / mua ở công ty đối ứng"]
```

### 2.2 Luồng Thi công (Construction)

```mermaid
flowchart TD
    PJ["Dự án / công trình"] -.->|"nút chỉ mở form trống"| JO["Lệnh thi công"]
    PJ -.-> AB["HĐ AB với chủ đầu tư<br/>(đơn bán, hợp đồng KH)"]
    AB -->|"nút Tạo PAKD"| JCS["PAKD / Dự toán chi phí<br/>Nháp → Xác nhận → Duyệt; phiên bản REV"]
    AB -.->|"PLHĐ: điều chỉnh HĐ hoặc change order<br/>không cập nhật PAKD"| AB
    AB -->|"tạm ứng CĐT"| ADV_AB["Hóa đơn tạm ứng CĐT"]
    JCS -->|"nút Tạo ngân sách"| BG["Ngân sách theo khoản mục chi phí<br/>tự cập nhật khi sửa PAKD"]
    JO -->|"phân chia gói thầu"| SJ["Gói thầu phụ<br/>lấy dòng PAKD"]
    SJ -->|"nút Tạo HĐ NTP"| BB["HĐ BB' nhà thầu phụ<br/>+ phụ lục / điều chỉnh"]
    BB --- KBB{{"HT kiểm tra PAKD<br/>[CẢNH BÁO]"}}
    BB -->|"đề nghị tạm ứng"| ADV_BB["Tạm ứng NTP"]
    JCS -->|"nút Tạo PR"| MR["Yêu cầu vật tư thi công<br/>[CHẶN] vượt định mức kế hoạch"]
    JO -->|"nút Tạo PR"| MR
    MR -->|"nút Tạm ứng"| EA["Tạm ứng BĐH<br/>[CẢNH BÁO] vượt dòng PAKD"]
    MR -->|"nút Tạo PO"| PO["Đơn mua vật tư"]
    PO --- KPO{{"HT kiểm tra ngân sách và dự toán<br/>[CẢNH BÁO]"}}
    PO --> WH["Nhập kho dự án"]
    MR -->|"nút Điều chuyển"| OUT["Xuất cho công trình<br/>không vào chi phí thực tế PAKD"]
    WH --> OUT
    AB -->|"nút Báo cáo sản lượng"| PR_AB["Báo cáo sản lượng HĐ AB"]
    BB -->|"nút Báo cáo sản lượng"| PR_BB["Báo cáo sản lượng NTP"]
    PR_AB -->|"Duyệt → cập nhật KL hoàn thành"| IPC_AB["IPC AB nghiệm thu CĐT"]
    PR_BB -->|"Duyệt → cập nhật KL hoàn thành"| IPC_BB["IPC BB' nghiệm thu NTP<br/>khấu trừ, thu hồi TƯ, giữ lại"]
    IPC_AB -->|"Duyệt → nút Tạo hóa đơn"| SI["Hóa đơn bán CĐT"]
    SI --> RCV["CĐT thanh toán"]
    IPC_BB -->|"Duyệt → nút Tạo hóa đơn<br/>[KHÔNG] chặn thu hồi vượt tạm ứng"| VB["Hóa đơn NTP"]
    VB -->|"nút Đề nghị thanh toán"| PAY["Thanh toán NTP"]
```

## 3. Mối liên hệ giữa các chứng từ

### 3.1 Sơ đồ quan hệ

```mermaid
erDiagram
    DU_AN ||--o{ HD_AB : "có"
    DU_AN ||--o{ LENH_THI_CONG : "có"
    DU_AN ||--o{ HD_NTP : "có"
    HD_AB ||--o| PAKD : "sinh tối đa 1"
    HD_AB ||--o{ PLHD_CHANGE_ORDER : "điều chỉnh"
    PAKD ||--|{ DONG_PAKD : "gồm"
    PAKD ||--o{ PAKD : "phiên bản REV"
    PAKD ||--o{ NGAN_SACH : "sinh"
    NGAN_SACH ||--|{ DONG_NGAN_SACH : "gồm"
    DONG_PAKD ||--o| DONG_NGAN_SACH : "đồng bộ dự toán"
    DONG_PAKD }o--|| DONG_DON_BAN : "theo dòng đơn bán"
    LENH_THI_CONG ||--o{ GOI_THAU_PHU : "chia"
    GOI_THAU_PHU ||--o{ HD_NTP : "sinh"
    DONG_PAKD ||--o{ DONG_YC_VAT_TU : "yêu cầu"
    YC_VAT_TU ||--|{ DONG_YC_VAT_TU : "gồm"
    YC_VAT_TU ||--o{ DON_MUA : "sinh theo NCC"
    YC_VAT_TU ||--o{ PHIEU_DIEU_CHUYEN : "xuất công trình"
    YC_VAT_TU ||--o{ TAM_UNG_NV : "tạm ứng BĐH"
    DONG_PAKD ||--o{ DONG_DON_MUA : "dự toán"
    DON_MUA ||--o{ PHIEU_NHAP : "nhận hàng"
    DON_MUA ||--o{ DE_NGHI_TAM_UNG : "tạm ứng NCC/NTP"
    HD_NTP ||--o{ BAO_CAO_SAN_LUONG : "báo cáo kỳ"
    HD_AB ||--o{ BAO_CAO_SAN_LUONG : "báo cáo kỳ"
    HD_AB ||--o{ IPC : "IPC AB"
    HD_NTP ||--o{ IPC : "IPC BB'"
    IPC ||--o{ HOA_DON : "sinh"
    HOA_DON ||--o{ DE_NGHI_THANH_TOAN : "đề nghị"
    DE_NGHI_THANH_TOAN ||--o{ THANH_TOAN : "chi"
```

Trong luồng Trading, HĐ AB là đơn bán thường và HĐ NTP là đơn mua thường. Các quan hệ PAKD, YC vật tư, đơn mua, phiếu kho, hóa đơn giữ nguyên như trên.

### 3.2 Bảng điểm nối

| Từ chứng từ | Sang chứng từ | Tạo bằng | Liên kết (nhãn nghiệp vụ) | Số lượng |
|---|---|---|---|---|
| Đơn bán / HĐ AB | PAKD | Nút Tạo PAKD trên đơn bán | Đơn bán trên PAKD; Dòng đơn bán trên dòng PAKD | 1 đơn bán : tối đa 1 PAKD (tính cả PAKD đã hủy) |
| PAKD | Đơn bán | Nút Cập nhật báo giá | Ghi đơn giá bán của PAKD lên dòng đơn bán | - |
| PAKD | Ngân sách | Nút Tạo ngân sách (wizard) | PAKD nguồn trên ngân sách; Dòng ngân sách trên dòng PAKD | 1 : nhiều (có phiên bản) |
| PAKD | PAKD phiên bản mới | Nút Tạo phiên bản | Phiên bản trước / sau; hậu tố REVn | chuỗi |
| PAKD / Lệnh thi công | Yêu cầu vật tư | Nút Tạo PR | PAKD và Dòng PAKD trên dòng yêu cầu; Kế hoạch vật tư (lệnh thi công) | 1 : nhiều |
| Yêu cầu vật tư | Đơn mua | Nút Tạo PO (wizard) | Yêu cầu nguồn trên đơn mua; Dòng PAKD chuyển xuống dòng đơn mua | 1 : nhiều (mỗi NCC 1 đơn) |
| Hợp đồng khung | Đơn mua | Khi tạo PO từ yêu cầu | Hợp đồng khung trên đơn mua; đơn giá lấy theo hợp đồng khung | 1 : nhiều |
| Yêu cầu vật tư | Phiếu điều chuyển | Nút Điều chuyển | Yêu cầu nguồn, tài khoản phân tích trên dòng phiếu | 1 : nhiều |
| Yêu cầu vật tư | Tạm ứng nhân viên (BĐH) | Nút Tạm ứng | Dòng PAKD trên dòng tạm ứng | 1 : nhiều |
| Lệnh thi công | Gói thầu phụ | Wizard Giao thầu phụ | Công việc cha; nhà thầu; dòng PAKD | 1 : nhiều |
| Gói thầu phụ / Đơn mua | HĐ NTP | Nút Tạo hợp đồng NTP | Dự án hợp đồng; NTP; Dòng PAKD trên dòng hợp đồng | 1 : nhiều |
| HĐ NTP | Phụ lục HĐ NTP | Nút Tạo phụ lục / Điều chỉnh | Hợp đồng chính | 1 : nhiều |
| Đơn mua / HĐ NTP | Đề nghị tạm ứng | Nút Đề nghị tạm ứng | Đơn mua trên chi phí đề nghị; thanh toán ghi đơn mua | 1 : nhiều |
| Đơn mua | Phiếu nhập | Tự sinh khi duyệt, hoặc nút Nhận hàng nếu loại hợp đồng nhận tay | Dòng đơn mua trên dòng phiếu | 1 : nhiều (có backorder) |
| Đơn bán | Phiếu giao | Tự sinh khi xác nhận | Dòng đơn bán trên dòng phiếu; lô phải từ PO cùng chuỗi PAKD | 1 : nhiều |
| HĐ AB / HĐ NTP | Báo cáo sản lượng | Nút Báo cáo sản lượng | Hợp đồng và dòng hợp đồng | 1 : nhiều |
| Báo cáo sản lượng | IPC | Gián tiếp: duyệt báo cáo cập nhật Khối lượng hoàn thành trên dòng hợp đồng, IPC lấy phần chưa nghiệm thu | Dòng hợp đồng trên dòng BOQ của IPC | nhiều : nhiều |
| HĐ AB / HĐ NTP | IPC | Nút Tạo IPC (wizard) | Hợp đồng trên IPC; lũy kế giữ lại, khấu trừ, thu hồi chuyển từ IPC trước | 1 : nhiều |
| IPC | Hóa đơn | Nút Tạo hóa đơn (wizard) | IPC trên hóa đơn | 1 : nhiều (theo thuế, điều chỉnh) |
| IPC / Hóa đơn | Đề nghị thanh toán | Nút Đề nghị thanh toán | Chứng từ nguồn; số tiền điền sẵn | 1 : nhiều |
| Đề nghị thanh toán | Thanh toán | Duyệt, ghi sổ, thanh toán | Dòng công nợ được đối trừ | 1 : nhiều |
| Đơn bán (công ty A) | Đơn mua (công ty B) | Tự sinh khi xác nhận hoặc gửi email đơn bán `[?]` | Đơn đối ứng liên công ty | 1 : 1 |

## 4. Đối chiếu từng bước trên sơ đồ

Mức đánh giá:
- **Đáp ứng**: chứng từ và điểm nối đều có.
- **Một phần**: có chứng từ nhưng thiếu nối hoặc thiếu kiểm soát mà sơ đồ yêu cầu.
- **Chưa**: không có.

### 4.1 Trading

| # | Bước trên sơ đồ | Chứng từ | Thao tác | Hệ thống tự làm | Kiểm soát | Đánh giá |
|---|---|---|---|---|---|---|
| T0 | Lập ngân sách năm | Ngân sách | Nhập tay hoặc tạo từ PAKD; Xác nhận, Duyệt, Điều chỉnh | Tính số đã cam kết (PO đã xác nhận chưa xuất hóa đơn), số thực hiện | - | Đáp ứng |
| T1 | Tiếp nhận yêu cầu | Đơn bán | Tạo đơn bán, bấm Tạo PAKD | Sinh PAKD và dòng PAKD theo dòng đơn bán; đơn thép kiểm dòng trước | Chặn tạo PAKD thứ hai | Đáp ứng |
| T2 | Phân tích, chọn NCC, lập PAKD | PAKD | Nhập giá vốn, NCC sơ bộ; Xác nhận, Duyệt | - | Không có kiểm tra biên lợi nhuận hay điều kiện duyệt | Một phần |
| T3 | Gửi báo giá cho KH | PAKD → Đơn bán | Cập nhật báo giá | Ghi đơn giá PAKD lên dòng đơn bán | Không kiểm trạng thái đơn bán (HT-QT-05) | Một phần |
| T4 | YC mua hàng / HĐ khung | Yêu cầu vật tư; Hợp đồng khung | Tạo PR (chỉ khi PAKD Nháp), Xác nhận, Duyệt bộ phận, Duyệt | - | Vượt PAKD chỉ tô màu | Một phần (HT-QT-03) |
| T5 | KH xác nhận | Đơn bán | Xác nhận | Sinh phiếu giao | Không ràng buộc mua hàng | Một phần |
| T6 | Đàm phán HĐMB | Đơn mua (RFQ) | Tạo PO từ yêu cầu | 1 PO / NCC; đơn giá theo hợp đồng khung | Tạo việc cần làm trên đơn bán khi sản phẩm/số lượng lệch | Đáp ứng |
| T7 | HT kiểm tra dự toán chi phí | Dòng đơn mua | - | Tô đỏ khi thành tiền > dự toán dòng PAKD, tô cam khi vượt ngưỡng cho phép | Cảnh báo | Một phần (HT-QT-01) |
| T8 | Phê duyệt, ký HĐ | Đơn mua | Xác nhận, Duyệt | Sinh phiếu nhập (trừ loại HĐ nhận tay); việc cần làm trên đơn bán | Duyệt 2 cấp chuẩn; workflow cấu hình `[?]` | Đáp ứng |
| T9 | Đề nghị TƯ NCC | Đề nghị tạm ứng | Nút Đề nghị tạm ứng trên đơn mua | Điền NCC, số tiền | Chặn tạm ứng vượt giá trị đơn mua (trừ khi workflow cho phép) | Đáp ứng |
| T10 | HT kiểm tra ngân sách | Dòng đơn mua | - | Nút Ngân sách và dòng tô đỏ/cam | Cảnh báo | Một phần (HT-QT-01) |
| T11 | Thực hiện nhập kho | Phiếu nhập | Xác nhận phiếu | Báo thiếu/thừa về đơn bán bằng việc cần làm | - | Đáp ứng |
| T12 | Giao hàng | Phiếu giao | Xác nhận phiếu | Chỉ giữ lô đã nhập từ đơn mua cùng chuỗi PAKD | Chặn lấy lô ngoài chuỗi | Đáp ứng |
| T13 | Nhập hóa đơn NCC | Hóa đơn mua vào | Tạo hóa đơn từ đơn mua / phiếu nhập | Ghi chênh lệch giá vào giá trị tồn kho, tạo việc cần làm Xem xét chênh lệch | Chặn vượt SL nhận; không chặn lệch giá | Đáp ứng |
| T14 | TT NCC | Đề nghị thanh toán → Thanh toán | Trình, duyệt, ghi sổ, thanh toán | Cấn trừ tạm ứng khi bật | Chặn duyệt khi hóa đơn còn nháp | Đáp ứng |
| T15 | Xuất hóa đơn KH | Hóa đơn bán ra | Từ đơn bán / phiếu giao, hoặc từ PAKD | - | Không chặn xuất trùng giữa 2 đường (HT-QT-08) | Một phần |
| T16 | Ghi nhận TT | Thanh toán | Ghi nhận thanh toán | Tự cấn trừ tạm ứng KH khi bật | - | Đáp ứng |
| T17 | Liên công ty | Đơn bán ↔ Đơn mua đối ứng | Xác nhận đơn | Tự sinh đơn đối ứng, tự xác nhận nếu cấu hình | Xem HT-QT-10 | Một phần `[?]` |

### 4.2 Construction

| # | Bước trên sơ đồ | Chứng từ | Thao tác | Hệ thống tự làm | Kiểm soát | Đánh giá |
|---|---|---|---|---|---|---|
| C1 | Khởi tạo dự án | Dự án | Tạo dự án; nút PAKD / Lệnh thi công | Chỉ mở form trống có sẵn dự án | - | Một phần |
| C2 | Hợp đồng AB | Đơn bán (hợp đồng KH) | Tạo, Xác nhận | - | - | Đáp ứng |
| C3 | PLHĐ phát sinh AB | Điều chỉnh hợp đồng; Change order | Lập, xác nhận | Điều chỉnh: sửa dòng hợp đồng. Change order: sinh báo giá mới riêng | Chặn giảm SL dưới đã giao/đã xuất hóa đơn | Một phần (HT-QT-11) |
| C4 | Hồ sơ TƯ, ghi nhận TƯ / TT CĐT | Hóa đơn tạm ứng; Thanh toán | Tạo tạm ứng theo % hợp đồng | Lũy kế thu hồi từ IPC đã duyệt | - | Đáp ứng |
| C5 | Khởi tạo lệnh thi công | Lệnh thi công | Tạo tay từ dự án | - | - | Một phần |
| C6 | Lập dự toán / PAKD | PAKD | Tạo từ HĐ AB; Xác nhận, Duyệt; tạo phiên bản | Lưu bản cũ, tăng REVn | - | Đáp ứng |
| C7 | Bảng tổng hợp PAKD theo khoản mục, trình duyệt ngân sách | Ngân sách | Tạo ngân sách từ PAKD; Xác nhận, Duyệt | Sửa dòng PAKD tự ghi lại dự toán dòng ngân sách, kể cả ngân sách đã duyệt | - | Một phần (HT-QT-18) |
| C8 | Chọn thầu, phân chia gói thầu | Gói thầu phụ | Giao thầu phụ, lấy dòng PAKD | - | Vượt dòng PAKD chỉ tô đỏ | Đáp ứng |
| C9 | Khởi tạo HĐ BB', PLHĐ NTP | HĐ NTP; Phụ lục | Tạo từ gói thầu phụ; Xác nhận | Chép liên kết dòng PAKD | - | Đáp ứng |
| C10 | HT kiểm tra PAKD (HĐ NTP) | Dòng HĐ NTP | - | Tô màu đơn giá, SL, thành tiền vượt | Cảnh báo | Một phần (HT-QT-01) |
| C11 | Tạm ứng NTP | Đề nghị tạm ứng | Nút trên HĐ NTP | Theo dõi tạm ứng đã chi | Chặn vượt giá trị hợp đồng | Đáp ứng |
| C12 | Yêu cầu vật tư thi công | Yêu cầu vật tư | Tạo từ PAKD hoặc lệnh thi công; Duyệt | - | Chặn vượt định mức kế hoạch vật tư (gồm hao hụt) | Đáp ứng |
| C13 | Tạm ứng BĐH | Tạm ứng nhân viên | Nút Tạm ứng trên yêu cầu | Cộng vào chi phí thực tế PAKD khi duyệt | Cờ vượt dòng PAKD, không chặn | Một phần |
| C14 | Mua hàng; HT kiểm tra ngân sách và dự toán | Đơn mua | Tạo PO từ yêu cầu | - | Cảnh báo | Một phần (HT-QT-01) |
| C15 | Nhập kho | Phiếu nhập dự án | Xác nhận | Dùng loại nhập của dự án | - | Đáp ứng |
| C16 | Xuất cho công trình | Phiếu điều chuyển | Nút Điều chuyển trên yêu cầu | Ghi tài khoản phân tích lên dòng phiếu | Không vào chi phí thực tế PAKD | Một phần (HT-QT-16) |
| C17 | Báo cáo sản lượng định kỳ, HT tự động cập nhật | Báo cáo sản lượng | Lập, Gửi, Duyệt / Từ chối | Duyệt cập nhật Khối lượng hoàn thành trên dòng hợp đồng | Không chặn vượt BOQ (HT-QT-12) | Đáp ứng |
| C18 | Nghiệm thu IPC AB | IPC chủ đầu tư | Tạo từ HĐ AB; tính; duyệt | Lấy KL hoàn thành trừ phần đã nghiệm thu | - | Đáp ứng |
| C19 | Hóa đơn CĐT, CĐT thanh toán | Hóa đơn bán; Thanh toán | Tạo hóa đơn từ IPC | Tách hóa đơn theo thuế nếu cấu hình | Giai đoạn "Đã thanh toán" của IPC gán tay | Một phần (HT-QT-23) |
| C20 | Nghiệm thu IPC BB', HT kiểm tra ngân sách | IPC nhà thầu | Tạo từ HĐ NTP; nhập khấu trừ, thu hồi, giữ lại; duyệt | Chuyển lũy kế từ IPC trước; tạo bút toán giữ lại và thu hồi | Không kiểm ngân sách; không chặn thu hồi vượt tạm ứng | Một phần (HT-QT-02) |
| C21 | Hóa đơn NTP, thanh toán NTP | Hóa đơn mua; Đề nghị thanh toán | Tạo hóa đơn từ IPC; Đề nghị thanh toán | Điền sẵn số tiền thanh toán kỳ này | Chặn duyệt khi hóa đơn nháp | Đáp ứng |

## 5. Đánh giá happy case

Các đoạn sau chạy liền mạch theo mã nguồn: có nút sinh chứng từ kế tiếp, có trường nối, số liệu chuyển tự động.

**Trading**
1. Từ đơn bán tạo PAKD một lần, có liên kết từng dòng đơn bán và dòng PAKD.
2. Từ PAKD tạo yêu cầu mua, rồi từ yêu cầu tạo đơn mua tách theo NCC. Đơn giá lấy từ hợp đồng khung nếu có. Dòng PAKD đi theo xuống dòng đơn mua.
3. Đơn mua sinh đề nghị tạm ứng NCC. Tạm ứng bị chặn khi vượt giá trị đơn mua, và được cấn trừ khi ghi sổ hóa đơn (tự động hoặc qua wizard Gán vào hóa đơn).
4. Phiếu nhập báo thiếu/thừa về đơn bán. Phiếu giao chỉ lấy lô đã nhập từ đơn mua cùng chuỗi PAKD, đảm bảo đúng hàng mua cho đúng khách.
5. Hóa đơn NCC bị giới hạn theo số lượng đã nhận. Lệch giá được ghi nhận và có báo cáo chênh lệch giá.
6. Điều chỉnh đơn mua và đơn bán (amendment) có kiểm tra: không giảm dưới số đã nhận/giao, không sửa dòng đã xuất hóa đơn.
7. Liên công ty: xác nhận đơn bán ở công ty A sinh đơn mua đối ứng ở công ty B, và ngược lại `[?]` (module có được cài hay không chưa xác định).

**Construction**
1. Hợp đồng NTP sinh từ gói thầu phụ, mang theo dòng PAKD.
2. Yêu cầu vật tư bị chặn khi vượt kế hoạch vật tư của lệnh thi công (đã tính hao hụt cho phép).
3. Báo cáo sản lượng duyệt xong sẽ cập nhật Khối lượng hoàn thành trên dòng hợp đồng AB / BB'. IPC tự lấy phần chưa nghiệm thu. Đây là ô "HT tự động cập nhật" trên sơ đồ.
4. IPC mang lũy kế giữ lại, khấu trừ, thu hồi tạm ứng từ kỳ trước. Bút toán giữ lại và thu hồi được đối trừ khi ghi sổ hóa đơn.
5. IPC sinh hóa đơn (tách theo thuế nếu cấu hình), có hóa đơn điều chỉnh tăng/giảm. IPC sinh đề nghị thanh toán có số tiền điền sẵn.
6. PAKD có phiên bản. Ngân sách tạo từ PAKD, và dự toán dòng ngân sách tự cập nhật khi sửa dòng PAKD.
7. Trả hàng NCC có thể gắn vào IPC nhà thầu để khấu trừ.

> **Ví dụ (số liệu minh họa):** HĐ NTP giá trị 1.000.000.000 đ, tạm ứng 20% = 200.000.000 đ.
> - Kỳ 1: báo cáo sản lượng duyệt 30% khối lượng. IPC kỳ 1 lấy giá trị 300.000.000 đ, người dùng nhập thu hồi tạm ứng 60.000.000 đ, giữ lại 5% = 15.000.000 đ. Thanh toán kỳ này = 300.000.000 - 60.000.000 - 15.000.000 = 225.000.000 đ.
> - Kỳ 2: IPC tự mang lũy kế đã thu hồi 60.000.000 đ và đã giữ lại 15.000.000 đ.

## 6. Đánh giá abnormal case

Mức:
- **Cao**: sai số liệu công nợ / chi phí, hoặc vượt kiểm soát tiền.
- **TB**: thiếu kiểm soát quy trình nhưng xử lý tay được.
- **Thấp**: ảnh hưởng nhỏ.

Đề xuất xét theo thứ tự: chức năng chuẩn Odoo 17, cấu hình, module OCA, rồi mới tùy chỉnh. Đây là phương án để Delivery Manager quyết định, chưa phải kết luận.

| Mã | Tình huống | Hiện trạng | Ảnh hưởng | Mức | Tin cậy | Đề xuất |
|---|---|---|---|---|---|---|
| HT-QT-01 | PR, PO, HĐ NTP, tạm ứng BĐH vượt dự toán PAKD hoặc vượt ngân sách | Chỉ tô màu hoặc đặt cờ, không chặn, không có bước duyệt vượt. Các ô "HT kiểm tra dự toán chi phí" và "HT kiểm tra ngân sách" trên sơ đồ chưa có hiệu lực kiểm soát | Mua vượt dự toán mà không ai phải duyệt | Cao | Code | Thêm điều kiện vượt vào workflow duyệt đơn mua (cấu hình tầng duyệt theo điều kiện), hoặc chặn khi xác nhận kèm quyền duyệt vượt. Tham khảo cơ chế duyệt theo ngưỡng của Odoo 17 và các module kiểm soát ngân sách OCA |
| HT-QT-02 | Thu hồi tạm ứng NTP vượt số đã tạm ứng | Kiểm tra "tổng khấu trừ vượt số tạm ứng" của module gốc bị bỏ qua, vì bản tùy chỉnh thay hẳn chức năng tạo hóa đơn từ IPC. Trạng thái "đã thu hồi xong" chỉ hiển thị | Thu hồi âm hoặc vượt, công nợ NTP sai | Cao | Code (đã đọc lại) | Sửa bản tùy chỉnh để giữ kiểm tra gốc; thêm chặn khi duyệt IPC |
| HT-QT-03 | Mua trước khi PAKD được duyệt | Nút Tạo PR chỉ hiện khi PAKD còn Nháp. Sau khi duyệt không tạo PR từ PAKD được nữa. KH xác nhận đơn bán không phải điều kiện để mua | Ngược với sơ đồ (Duyệt PAKD → KH xác nhận → mua) | TB | Code (đã đọc lại) | Cần hỏi khách thứ tự đúng; đổi điều kiện hiện nút sang Đã duyệt |
| HT-QT-04 | So PO với PAKD bị vòng tròn | Chức năng Cập nhật giá vốn chép giá đơn mua vào PAKD, nên sau khi cập nhật thì PO không bao giờ vượt PAKD | Mất đối chiếu dự toán gốc | TB | Code | Giữ dự toán gốc ở trường riêng, hoặc buộc cập nhật giá vốn phải tạo phiên bản PAKD |
| HT-QT-05 | Cập nhật báo giá khi đơn bán đã xác nhận hoặc đã xuất hóa đơn | Vẫn ghi đơn giá lên dòng đơn bán | Giá bán thay đổi sau khi khách đã chốt | TB | Code | Chặn khi đơn bán đã xác nhận; dùng điều chỉnh hợp đồng thay thế |
| HT-QT-06 | Hủy đơn bán / HĐ AB khi đã có PAKD, PR, PO | Không hủy dây chuyền, không cảnh báo. PAKD đã hủy vẫn chặn tạo PAKD mới cho cùng đơn bán | Mua hàng cho đơn đã hủy; không tạo lại được PAKD | TB | Code | Cảnh báo khi hủy, liệt kê chứng từ đang mở; bỏ PAKD đã hủy khỏi điều kiện đếm |
| HT-QT-07 | KH từ chối nhận, hàng đã mua tồn kho | Lô vẫn bị gắn theo chuỗi PAKD cũ, bán cho đơn khác phải xử lý lô tay | Tồn kho khó xuất | TB | `[?]` | Thêm thao tác giải phóng lô khi đơn bán hủy |
| HT-QT-08 | Xuất hóa đơn KH trùng | Hai đường xuất hóa đơn (từ đơn bán/phiếu giao và từ PAKD) không kiểm lẫn nhau | Doanh thu và công nợ ghi hai lần | Cao | Code | Chọn một đường; đường còn lại kiểm số đã xuất hóa đơn |
| HT-QT-09 | Hóa đơn NCC lệch giá đơn mua | Ghi chênh lệch và tạo việc cần làm, không chặn | Chấp nhận được nếu có người xử lý việc cần làm | Thấp | Code | Giữ nguyên; thêm ngưỡng chặn nếu khách yêu cầu |
| HT-QT-10 | Liên công ty: hủy, xuất hóa đơn đơn tự sinh | Hủy chỉ nhắn sang công ty kia. Chặn xuất hóa đơn cho đơn bán tự sinh nằm trong chức năng mà Odoo 17 không còn gọi tới, nên không có hiệu lực. Điều kiện xác nhận đơn đối ứng bị tắt một phần | Đơn đối ứng lệch trạng thái; hóa đơn trùng giữa hai công ty | Cao | Code `[?]` module có cài | Kiểm tra lại trên Odoo 17; dùng cơ chế liên công ty chuẩn của Odoo 17 (quy tắc liên công ty) nếu đủ |
| HT-QT-11 | PLHĐ phát sinh (AB và BB') | Điều chỉnh hợp đồng sửa dòng hợp đồng nhưng không cập nhật PAKD hay ngân sách. Change order sinh một báo giá mới tách rời hợp đồng | PAKD và ngân sách không phản ánh phát sinh | TB | Code | Sau khi duyệt PLHĐ thì tạo phiên bản PAKD và ngân sách mới; nối change order vào hợp đồng gốc |
| HT-QT-12 | Báo cáo sản lượng hoặc IPC vượt khối lượng BOQ | Khối lượng còn lại có thể âm, không chặn (chỉ tô đỏ ở gói thầu phụ) | Nghiệm thu, thanh toán vượt hợp đồng | Cao | Code | Chặn khi gửi/duyệt báo cáo, hoặc bắt buộc PLHĐ trước |
| HT-QT-13 | Hủy IPC đã duyệt | Giai đoạn hủy chỉ ẩn nút, không đảo hóa đơn và bút toán đã ghi. Có chức năng IPC điều chỉnh giá trị | Số liệu IPC và kế toán lệch nhau | TB | Code | Chặn hủy khi đã có hóa đơn ghi sổ; hướng dẫn dùng IPC điều chỉnh |
| HT-QT-14 | Hoàn trả tiền giữ lại sau bảo hành | Chỉ theo dõi số đã trả, không có chứng từ, nút hay ngày đến hạn hoàn trả | Quên hoàn trả hoặc hoàn trả sai | TB | Code | Thêm chứng từ hoàn trả giữ lại có ngày đến hạn và nhắc việc |
| HT-QT-15 | Chấm dứt HĐ NTP | Hủy / Hoàn tất chuẩn, không kiểm IPC đang mở, tạm ứng chưa thu hồi, tiền giữ lại | Đóng hợp đồng khi còn công nợ | TB | Code | Kiểm tra trước khi đóng, hiện số còn lại |
| HT-QT-16 | Xuất vật tư cho công trình | Chi phí thực tế PAKD chỉ lấy từ đơn mua đã xác nhận, hóa đơn đã ghi sổ và chấm công. Xuất kho chỉ mang tài khoản phân tích | Chi phí công trình lệch giữa PAKD và ngân sách | TB | Code | Chọn một nguồn chi phí thực tế (theo xuất kho hoặc theo mua) và thống nhất cho cả PAKD và ngân sách |
| HT-QT-17 | Hoàn trả vật tư từ công trường về kho | Phiếu trả hàng thường, không ảnh hưởng PAKD | Chi phí thực tế không giảm | Thấp | Code | Đi cùng HT-QT-16 |
| HT-QT-18 | Tạo phiên bản PAKD | Không tự làm lại ngân sách, không kiểm lại đơn mua đã có. PAKD về Nháp nên nút Tạo PR hiện lại | Dự toán mới không áp vào đơn mua cũ | TB | Code | Sau phiên bản mới, bắt buộc chạy lại ngân sách; báo cáo đơn mua vượt dự toán mới |
| HT-QT-19 | Tạo đơn mua từ yêu cầu khi có bản vá nóng | Bản vá định nghĩa lại chức năng tạo PO thiếu tham số hợp đồng khung, có thể gây lỗi khi bấm Tạo PO | Không tạo được PO | Cao | `[?]` bản vá có cài | Kiểm tra bản vá có được cài; nếu có thì sửa |
| HT-QT-20 | Kỳ IPC cuối chưa thu hồi hết tạm ứng | Không nhắc, không chặn | Tạm ứng treo | TB | Code | Cảnh báo ở IPC cuối hoặc khi đóng hợp đồng (đi cùng HT-QT-15) |
| HT-QT-21 | Tự cấn trừ tạm ứng khi ghi sổ hóa đơn | Chỉ dựa vào dòng đầu tiên của hóa đơn. Dòng đầu không gắn đơn bán thì có thể báo lỗi | Không ghi sổ được hóa đơn | TB | Code | Tìm đơn nguồn trên mọi dòng |
| HT-QT-22 | Thanh toán NCC so với giao hàng / thu tiền KH | Không có liên kết | Không theo dõi được dòng tiền theo đơn hàng | Thấp | Code | Báo cáo dòng tiền theo PAKD |
| HT-QT-23 | CĐT thanh toán một phần / quá hạn | Theo dõi công nợ chuẩn và nhắc nợ. Giai đoạn "Đã thanh toán" của IPC gán tay, không theo tình trạng thanh toán hóa đơn | IPC báo sai trạng thái | Thấp | Code | Tự chuyển giai đoạn IPC theo tình trạng thanh toán hóa đơn |

Tóm tắt: 23 phát hiện, gồm **6 Cao** (HT-QT-01, 02, 08, 10, 12, 19; riêng HT-QT-10 và HT-QT-19 còn phụ thuộc module/bản vá có được cài không), **13 TB**, **4 Thấp**.

## 7. Bộ hồ sơ demo dự án T3

Bảng này đối chiếu hồ sơ trong khung "DEMO DỰ ÁN T3" của sơ đồ với chỗ lưu trên hệ thống:
- **Chứng từ**: nhập trực tiếp vào hệ thống.
- **Đính kèm**: lưu tệp trên chứng từ.
- **Chưa có**: chưa xác định được chỗ lưu.

| # | Hồ sơ | Nơi trên Xboss | Cách lưu |
|---|---|---|---|
| 1 | Hợp đồng AB | Hợp đồng chủ đầu tư (đơn bán) | Chứng từ + đính kèm |
| 2 | Chứng thư bảo lãnh tạm ứng / thanh toán | Hợp đồng chủ đầu tư | Đính kèm; chưa có danh mục bảo lãnh `[?]` |
| 3 | Chứng thư bảo lãnh bảo hành | Hợp đồng chủ đầu tư | Đính kèm `[?]` |
| 4 | Phụ lục HĐ AB | Điều chỉnh hợp đồng / Change order | Chứng từ |
| 5 | Tạm ứng | Hóa đơn tạm ứng CĐT, Thanh toán | Chứng từ |
| 6 | Chứng từ thanh toán từng đợt | IPC chủ đầu tư, Hóa đơn bán, Thanh toán | Chứng từ |
| 7 | PAKD | PAKD | Chứng từ |
| 8 | Hồ sơ vay | Khoản vay (phân hệ Vay) | Chứng từ `[?]` |
| 9 | File theo dõi khoản vay liên quan dự án | Khoản vay | Chưa có liên kết khoản vay ↔ dự án `[?]` |
| 10 | Hợp đồng BB' | Hợp đồng NTP | Chứng từ + đính kèm |
| 11 | Chứng từ thanh toán từng đợt NTP | IPC nhà thầu, Hóa đơn NTP, Đề nghị thanh toán | Chứng từ |
| 12 | File theo dõi phải trả NTP | Báo cáo công nợ phải trả | Báo cáo |
| 13 | Phiếu xem xét hợp đồng | Đơn mua / Hợp đồng NCC | Đính kèm `[?]` |
| 14 | Chứng thư bảo lãnh (NCC) | Đơn mua | Đính kèm `[?]` |
| 15 | Báo giá | Đơn mua ở trạng thái RFQ | Chứng từ |
| 16 | Hợp đồng mua bán | Đơn mua đã duyệt | Chứng từ |
| 17 | Phụ lục hợp đồng | Điều chỉnh đơn mua | Chứng từ |
| 18 | Phiếu đề nghị thanh toán | Đề nghị thanh toán | Chứng từ |
| 19 | Bộ hồ sơ thanh toán | Hóa đơn NCC + đính kèm | Đính kèm |
| 20 | Bút toán liên quan phải trả, thực trả | Bút toán, Thanh toán | Chứng từ |
| 21 | File theo dõi sổ chi tiết NCC | Sổ chi tiết công nợ phải trả | Báo cáo |
| 22 | Phiếu đề nghị tạm ứng (BĐH) | Tạm ứng nhân viên | Chứng từ |
| 23 | Phiếu đề nghị thanh toán (BĐH) | Quyết toán tạm ứng / Đề nghị thanh toán | Chứng từ `[?]` |
| 24 | File theo dõi sổ chi tiết tạm ứng | Sổ chi tiết tạm ứng nhân viên | Báo cáo `[?]` |

## 8. Bổ sung cho các tài liệu con

Các điểm còn mở trong tài liệu con, nay trả lời được từ mã nguồn (chưa sửa tài liệu con):

| Tài liệu | Mã | Trả lời |
|---|---|---|
| [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md) | C1 | Nút Tạo PR chỉ hiện khi PAKD ở trạng thái Nháp (HT-QT-03) |
| [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md) | C2 | Mỗi đơn bán tối đa một PAKD; PAKD đã hủy vẫn được tính (HT-QT-06) |
| [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md) | C11 | Hủy đơn bán không hủy PAKD, PR, PO (HT-QT-06) |
| [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md) | C12 | Không có liên kết giữa thanh toán NCC và giao hàng / hóa đơn KH (HT-QT-22) |
| [Thi công nhà thầu phụ](./thi_cong_nha_thau_phu.md) | N1 | HĐ NTP còn tạo được trực tiếp từ gói thầu phụ, không chỉ từ đơn mua |
| [Thi công nhà thầu phụ](./thi_cong_nha_thau_phu.md) | N7 | Báo cáo sản lượng nối sang IPC qua Khối lượng hoàn thành trên dòng hợp đồng |
| [Thi công nhà thầu phụ](./thi_cong_nha_thau_phu.md) | N10, N12 | Giữ lại và thu hồi tạm ứng được ghi bằng bút toán riêng, đối trừ khi ghi sổ hóa đơn |
| [Thi công nhà thầu phụ](./thi_cong_nha_thau_phu.md) | N15 | Không chặn khối lượng vượt (HT-QT-12) |

## 9. Xem thêm
- Tài liệu quy trình con:
  - [Mua hàng từ RFQ đến thanh toán](./mua_hang_rfq_den_thanh_toan.md)
  - [Cung ứng cho bán hàng](./cung_ung_cho_ban_hang.md)
  - [Thi công nhà thầu phụ](./thi_cong_nha_thau_phu.md)
- Tài liệu chứng từ:
  - [PAKD](../du_an_thi_cong/models/job_costing.md)
  - [Ngân sách theo PAKD](../du_an_thi_cong/models/budget_job_costing.md)
  - [Phiếu giá IPC](../du_an_thi_cong/models/construction_ipc.md)
  - [Báo cáo sản lượng](../du_an_thi_cong/models/progress_report.md)
  - [Change order](../du_an_thi_cong/models/construction_change_order.md)
  - [Yêu cầu vật tư](../mua_hang/models/material_purchase_requisition.md)
  - [Đơn mua](../mua_hang/models/purchase_order.md)
  - [Điều chỉnh đơn mua](../mua_hang/models/purchase_amendment.md)
  - [Đơn bán](../ban_hang/models/sale_order.md)
  - [Điều chỉnh đơn bán](../ban_hang/models/sale_amendment.md)
  - [Phiếu kho](../kho_san_xuat/models/stock_picking.md)
- Đánh giá hiện trạng theo lĩnh vực:
  - [Dự án thi công](../assessment/du_an_thi_cong.md)
  - [Bán hàng](../assessment/ban_hang.md)
  - [SCM](../assessment/SCM.md)
- Hồ sơ kỹ thuật: [quy_trinh_tong_the](../_tech/quy_trinh/quy_trinh_tong_the.md)
- Tài liệu Odoo 17.0: [Mua hàng](https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/purchase.html), [Kế toán phân tích và ngân sách](https://www.odoo.com/documentation/17.0/applications/finance/accounting/reporting/budget.html), [Liên công ty](https://www.odoo.com/documentation/17.0/applications/general/companies/multi_company.html)
