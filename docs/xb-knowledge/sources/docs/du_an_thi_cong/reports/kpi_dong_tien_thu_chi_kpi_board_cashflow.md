---
title: KPI Dòng tiền thu & chi (KPI Board)
linh_vuc: Dự án & Thi công
loai: bao_cao
loai_bao_cao: web_page
bao_cao: -
report_id: xb_website_cons_kpi_dashboard:route.kpi-board.cashflow
do_tin_cay: Code (source 17.0.2.0.0, hệ thống 17.0.3.1.2)
cap_nhat: 2026-11-30
nguon: claude
---
# KPI Dòng tiền thu & chi (KPI Board)


> **Lưu ý:** Tài liệu viết từ source 17.0.2.0.0 (nhánh main và IMP-SCM ngày 2026-11-18). Hệ thống đang cài bản 17.0.3.1.2, chưa có source để đối chiếu. Các bản vá số 04 đến 07 của bảng KPI (chưa cài theo danh sách module) cho thấy bản mới có thể đã: thêm chỉ tiêu Chi phí và Lợi nhuận gộp (5 dòng mỗi đối tượng, trang đổi tên "SL, DT & Lợi nhuận gộp"), sửa dự báo trên biểu đồ cho khớp đường đua, đổi biểu đồ Dòng tiền. Cần lấy source 17.0.3.1.2 rồi rà lại trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → KPI Board → KPI Dòng tiền thu & chi (trang web nội bộ).
- Ai mở được: nhóm KPI Board / User trở lên, chỉ thấy dự án mình đọc được.
- Lấy số từ: kế hoạch thu/chi tiền của Kế hoạch giá trị & thanh toán đã xác nhận; thực thu/thực chi từ bút toán đã vào sổ trên TK tiền mặt 111 và tiền gửi 112; số đầu kỳ từ Opening KPI.
- Cách xem: trang web (4 mục) và nút "↓ Excel" (4 sheet, mọi dự án của kỳ).
- Điểm dễ nhầm:
  - Chi thấp hơn kế hoạch không bị coi là xấu; chi vượt trên 105% mới báo đỏ ([mục 8.2](#82-logic-cảnh-báo-và-trạng-thái)).
  - Chấm và pill "Dự báo cuối kỳ" trên biểu đồ lấy trạng thái đến ngày chốt, không phải trạng thái của số dự báo (HT-DA-079).
  - Kỳ đã qua không có dự báo (cột Dự báo "—").

## 1. Báo cáo dùng để làm gì
Bảng điều hành dòng tiền dự án: so kế hoạch với thực tế Dòng tiền thu, Dòng tiền chi và Cân đối thu − chi, cộng dồn từ số đầu kỳ (Opening) đến ngày chốt. Bảng gắn cảnh báo thu thiếu / chi vượt và dự báo đến cuối kỳ. Ban lãnh đạo xem theo 4 cấp: Tổng công ty, Nhóm dự án, BLĐ phụ trách, từng Dự án, lọc theo lĩnh vực (khối).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Menu Jobs → KPI Board → KPI Dòng tiền thu & chi | KPI Board / User |
| Địa chỉ trang `/kpi-board/cashflow`, hoặc nút "Dòng tiền thu & chi" trên bảng Sản lượng & Doanh thu | KPI Board / User. Người ngoài nhóm nhận lỗi "Forbidden" |
| Nút "↓ Excel" | KPI Board / User |

Phạm vi dự án: dự án người xem đọc được, thuộc công ty đang chọn (hoặc không gán công ty), và có dòng Opening KPI của công ty. [Code]

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
|---|---|---|---|
| Trang web | Menu hoặc "Áp dụng" | Kỳ phải bắt đầu ngày 1, kết thúc ngày cuối tháng, tối đa 12 tháng; sai thì hiện thông báo lỗi và quay về quý hiện tại. Kỳ bắt đầu trước hoặc đúng tháng Opening thì dời sang tháng sau mốc Opening, giữ tối đa 12 tháng, có dòng "Kỳ xem được điều chỉnh thành …" | Lọc Nhóm, BLĐ phụ trách, Dự án; chip lĩnh vực chọn được nhiều khối cùng lúc ở mỗi mục. Mục 4 phân trang 20 dự án trên đường đua |
| Excel | "↓ Excel" | Chỉ gửi kỳ | Tên file "KPI - Dòng tiền thu & chi.xlsx". 4 sheet: Tổng công ty, Theo Nhóm, Theo BLĐ phụ trách, Theo Dự án. Không áp bộ lọc của trang. Dòng Cân đối có dấu + / − |

Đơn vị hiển thị theo cài đặt công ty (triệu đồng hoặc tỷ đồng). "—" là chưa có dữ liệu; 0 là nguồn xác nhận bằng 0. [Code]

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Xem từ – đến (tháng/năm) | Quý hiện tại | Như mục 3. **Ngày chốt** = hôm nay nếu hôm nay nằm trong kỳ; = ngày cuối kỳ nếu kỳ đã qua; kỳ chưa tới thì không có thực tế | Đổi đầu kỳ, các cột tháng, lũy kế đến ngày chốt, dự báo |
| Nhóm | Tất cả nhóm | Theo nhóm dự án; có lựa chọn "Unassigned" (chưa gán) | Áp cho cả 4 mục; thu hẹp danh sách BLĐ, Dự án |
| BLĐ phụ trách | Tất cả BLĐ phụ trách | Theo người BLĐ phụ trách của dự án | Áp cho cả 4 mục; thu hẹp danh sách Dự án |
| Dự án | Tất cả dự án | Đúng một dự án | Áp cho cả 4 mục |
| Chip lĩnh vực (mỗi mục 1–4) | Tất cả | Bấm để bật/tắt từng khối, chọn nhiều khối được | Chỉ đổi số của mục đó |

Lựa chọn không còn trong danh sách sau khi đổi kỳ hoặc đổi nhóm sẽ tự bỏ. [Code]

### 4.1 Tổ hợp bộ lọc dễ nhầm
- Xem kỳ đã qua: ngày chốt là cuối kỳ, không có dự báo; cột Dự báo và chấm dự báo trống.
- Xem kỳ tương lai: không có thực tế; trạng thái "Chưa đủ dữ liệu đánh giá".
- Excel khi đang lọc: file vẫn gồm mọi dự án.

## 5. Dữ liệu nào được đưa vào (nơi tập hợp dữ liệu)
| Số liệu | Lấy từ chứng từ | Điều kiện | Quy vào tháng theo | Quy về dự án theo |
|---|---|---|---|---|
| Kế hoạch thu (KH thu) | "Plan Cash In Amount" trên dòng Kế hoạch giá trị & thanh toán | Kế hoạch đã Xác nhận, cùng tiền tệ công ty, mọi loại hợp đồng (khách hàng và thầu phụ); dòng có khoảng ngày giao với kỳ | Ngày bắt đầu của dòng | Dự án của kế hoạch |
| Kế hoạch chi (KH chi) | "Plan Cash Out Amount" trên cùng dòng | Như trên | Như trên | Như trên |
| KH đến ngày chốt | Hai cột trên | Chỉ dòng có ngày bắt đầu ≤ ngày chốt | Như trên | Như trên |
| Thực thu | Bên Nợ của dòng bút toán trên TK 111, 112 loại tiền mặt / ngân hàng | Bút toán đã vào sổ, cùng công ty, ngày hạch toán từ đầu kỳ đến ngày chốt. Bỏ: chuyển tiền nội bộ giữa 111/112/113, bút toán của sổ chênh lệch tỷ giá, TK 112x không phải loại ngân hàng (1125, 1126, 1127…) | Ngày hạch toán | Tài khoản phân tích của dòng. Nhiều dự án chung một tài khoản phân tích thì quy cho dự án có Opening, nếu vẫn trùng thì dự án tạo trước |
| Thực chi | Bên Có của cùng các dòng trên | Như trên | Như trên | Như trên |
| Đầu kỳ | Opening KPI (KH/TH thu, KH/TH chi) | Dòng Opening mới nhất trước tháng đầu kỳ, mọi trạng thái, cộng phát sinh từ mốc Opening đến trước kỳ | Opening tháng M là số dư cuối tháng M | Dự án của dòng Opening |

- Kế hoạch bằng ngoại tệ và dòng tiền không có tài khoản phân tích của dự án không lên bảng. Hệ thống có đếm hai loại này cho KPI Board / Manager để đối soát, nhưng trang và file Excel không hiển thị (HT-DA-081).
- Chuyển tiền nội bộ được nhận diện theo tài khoản đối ứng của dòng; dòng chưa có đối ứng thì xét nhóm dòng trong cùng bút toán có tiền vào và ra cùng lúc.

[Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
1. Đầu trang: chọn kỳ, Áp dụng, "↓ Excel", ô lọc Nhóm / BLĐ phụ trách / Dự án, dòng báo điều chỉnh kỳ, điều hướng 1–4.
2. Mục 1. Tổng công ty: thẻ thời gian (ngày chốt, số ngày còn lại, số dự án, số lĩnh vực); hai đường đua (thu, chi); hai biểu đồ lũy kế KH / TH / DB; hai thẻ đồng hồ có 8 chỉ số (bảng 7.2); bảng 3 dòng: Dòng tiền thu, Dòng tiền chi, Cân đối thu − chi.
3. Mục 2. Theo Nhóm, Mục 3. Theo BLĐ phụ trách, Mục 4. Theo Dự án: chip lĩnh vực, hai đường đua (thu, chi) xếp theo TH/KH cả kỳ, bảng chi tiết.

Thứ tự:
- Mục 2 và 3: theo trung bình của (TH thu ÷ KH thu cả kỳ) và (TH chi ÷ KH chi cả kỳ) giảm dần, rồi tên. Ba dòng đầu có hạng 1–3.
- Mục 4: theo Nhóm, Lĩnh vực ("chưa gán" xuống cuối), cùng chỉ số trung bình trên giảm dần, rồi tên.

[Code]

## 7. Các cột
### 7.1 Bảng chỉ tiêu (mục 1–4 và Excel)
Mỗi đối tượng có 3 dòng: Dòng tiền thu, Dòng tiền chi, Cân đối thu − chi. Cột định danh (#, tên, Nhận xét, Số DA; mục 4 thêm Nhóm, Lĩnh vực, GĐDA/CHT) giống [bảng Sản lượng & Doanh thu](kpi_san_luong_doanh_thu_kpi_board.md#71-bảng-chỉ-tiêu-mục-14-và-mọi-sheet-excel).

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đầu kỳ KH / TH | - | `opening_plan`, `opening_actual` | Lũy kế trước kỳ | Opening + phát sinh từ mốc Opening đến trước kỳ | Opening KPI (`xb.cons.kpi.opening.opening_plan_cash_in` …) | [Code] |
| T<m> KH | - | `plan_by_month` | KH tháng | Tổng KH thu (hoặc chi) của dòng kế hoạch bắt đầu trong tháng; không có thì "—" | `deliverable.payment.plan.line.plan_cash_in_amount` / `plan_cash_out_amount` | [Code] |
| T<m> TH | - | `actual_by_month` | Thực thu / thực chi tháng | Tổng Nợ (thu) hoặc Có (chi) của dòng tiền. Tháng đã đóng không có phát sinh thì 0; tháng chưa tới ngày chốt thì "—" | `account.move.line.debit` / `credit` trên TK 111, 112 | [Code] |
| T<m> % | - | `ratio_by_month` | TH tháng ÷ KH tháng | KH ≤ 0 thì "—" | - | [Code] |
| LK Cuối kỳ KH | - | `plan_to_cutoff` | KH lũy kế **đến ngày chốt** | Đầu kỳ KH + KH các dòng bắt đầu ≤ ngày chốt | - | [Code] |
| LK Cuối kỳ TH | - | `actual_to_cutoff` | TH lũy kế đến ngày chốt | Đầu kỳ TH + TH trong kỳ | - | [Code] |
| LK Cuối kỳ % | - | `ratio_to_cutoff` | SPI dòng tiền | LK TH ÷ LK KH đến ngày chốt | - | [Code] |
| Nhịp KH/tháng | - | `pace_plan` | KH bình quân tháng | Tổng KH trong kỳ ÷ số tháng | - | [Code] |
| Nhịp TH/tháng | - | `pace_actual` | TH bình quân | Tổng TH ÷ số tháng đã có số TH | - | [Code] |
| Dự báo | - | `forecast`, `ratio_forecast` | Lũy kế dự kiến cuối kỳ và % so với KH cả kỳ | Mục 8.1. Chỉ có khi kỳ chứa ngày hôm nay | - | [Code] |
| Trạng thái | - | `status` | Cảnh báo | Mục 8.2, áp lên LK Cuối kỳ % | - | [Code] |
| Dòng Cân đối thu − chi | - | `balance` | Thu − Chi | Từng ô = ô thu − ô chi cùng vị trí, có dấu + / −; một bên trống thì trống. Không có cột % | - | [Code] |

### 7.2 Thẻ chỉ số mục 1 (mỗi dòng tiền)
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TH đầu kỳ | - | `opening_actual` | Lũy kế trước kỳ | - | - | [Code] |
| KH cả kỳ | - | `plan_period` | Đầu kỳ KH + KH mọi tháng của kỳ | - | - | [Code] |
| KH đến ngày chốt | - | `plan_to_cutoff` | Như cột LK KH | - | - | [Code] |
| TH đến ngày chốt | - | `actual_to_cutoff` | Như cột LK TH | - | - | [Code] |
| SPI đến ngày chốt | - | `ratio_to_cutoff` | Như cột LK % | - | - | [Code] |
| TH/KH cả kỳ | - | `ratio_period` | Mức hoàn thành cả kỳ | TH đến ngày chốt ÷ KH cả kỳ | - | [Code] |
| Dự báo cuối kỳ | - | `forecast`, `ratio_forecast` | - | - | - | [Code] |
| Chênh dự báo vs KH | - | `forecast − plan_period` | Âm là thiếu, dương là vượt | - | - | [Code] |
| Đồng hồ | - | `ratio_to_cutoff` | Kim SPI đến ngày chốt, thang 0–200% | Vùng màu theo mục 8.2 | - | [Code] |
| Đường đua: KH, TH, Thiếu, SPI, DB | - | lane | Vị trí TH và DB so với KH cả kỳ | Thiếu = KH cả kỳ − TH đến ngày chốt | - | [Code] |

## 8. Dòng tổng, dự báo, cảnh báo
### 8.1 Công thức chính
- Tháng đóng: tháng có ngày cuối tháng ≤ ngày chốt.
- Dự báo trong kỳ (mỗi dự án, mỗi dòng tiền): thực tế các tháng đóng + với mỗi tháng còn mở: giá trị lớn hơn giữa thực tế đã có và SPI tham chiếu × KH tháng. SPI tham chiếu lấy theo thứ tự: tháng đóng gần nhất (chưa có thì tháng ngay trước kỳ), rồi tỷ lệ đầu kỳ, rồi tháng đang mở; lấy tỷ lệ đầu tiên khác 0 có KH > 0. Không có thì dự báo = thực tế đã có.
- Dự báo lũy kế = Đầu kỳ TH + dự báo trong kỳ. Nhóm, BLĐ, Tổng công ty = tổng dự báo của các dự án.
- Dự báo chỉ tính khi kỳ chứa ngày hôm nay.
- Dòng tổng: cộng KH, TH, đầu kỳ theo tháng rồi tính lại tỷ lệ; không lấy trung bình tỷ lệ.

### 8.2 Logic cảnh báo và trạng thái
Dòng tiền thu, áp lên LK % (TH ÷ KH đến ngày chốt):

| Tỷ lệ | Trạng thái | Màu |
|---|---|---|
| ≥ 105% | Thu vượt kế hoạch | xanh đậm |
| 95% – < 105% | Thu đạt kế hoạch | xanh |
| 85% – < 95% | Thu thấp hơn nhẹ so với kế hoạch | vàng |
| 70% – < 85% | Thu thấp hơn kế hoạch | cam |
| < 70% | Thu thấp hơn nhiều so với kế hoạch | đỏ |

Dòng tiền chi:

| Tỷ lệ | Trạng thái | Màu |
|---|---|---|
| > 105% | Chi vượt kế hoạch | đỏ |
| 95% – 105% | Chi sát kế hoạch | xanh |
| < 95% | Chi thấp hơn kế hoạch | xám (không cảnh báo) |

Cân đối, áp lên Thu − Chi lũy kế đến ngày chốt: dương "Thu > Chi" (xanh), âm "Chi > Thu" (đỏ), bằng 0 "Thu = Chi" (xám).

Không tính được tỷ lệ (KH ≤ 0 hoặc thiếu số) thì báo "Chưa đủ dữ liệu đánh giá".

Chỗ dùng:
- Cột Trạng thái, đồng hồ, pill thẻ mục 1, và cả chấm, pill "Dự báo cuối kỳ" trên biểu đồ đều dùng trạng thái đến ngày chốt.
- Màu dòng theo trạng thái Cân đối.
- Nhận xét: hai dòng "Dòng tiền thu: <trạng thái> (x% KH đến ngày chốt)" và "Dòng tiền chi: <trạng thái> (y% KH đến ngày chốt)".

[Code]

## 9. Ví dụ
### 9.1 Bộ dữ liệu và kết quả
Số liệu minh họa, tỷ đồng. Kỳ T10–T12/2026, ngày xem 15/11/2026, nên ngày chốt là 15/11 (đã qua 46/92 ngày). Một dự án. Opening thu KH 30 / TH 27; chi KH 25 / TH 26. KH thu mỗi tháng 10, KH chi mỗi tháng 8, dòng kế hoạch bắt đầu ngày 1 hằng tháng.

| Chỉ tiêu | Đầu kỳ KH/TH | T10 KH/TH | T11 KH/TH | T12 KH/TH | LK KH đến chốt | LK TH | LK % | Dự báo | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| Dòng tiền thu | 30 / 27 | 10 / 9 | 10 / 4 | 10 / — | 50 | 40 | 80% | 54 · 90% | Thu thấp hơn kế hoạch |
| Dòng tiền chi | 25 / 26 | 8 / 9 | 8 / 5 | 8 / — | 41 | 40 | 98% | 53 · 108% | Chi sát kế hoạch |
| Cân đối thu − chi | +5 / +1 | +2 / 0 | +2 / −1 | +2 / — | +9 | 0 | | +1 | Thu = Chi |

Kiểm tra:
- Thu: LK % = (27 + 9 + 4) ÷ (30 + 10 + 10) = 40 ÷ 50 = 80%. SPI tham chiếu = T10: 9 ÷ 10 = 0,9. Dự báo = 9 + max(4; 9) + max(0; 9) = 27, lũy kế 27 + 27 = 54; 54 ÷ 60 = 90%.
- Chi: LK % = 40 ÷ 41 = 97,6%. SPI tham chiếu 9 ÷ 8 = 1,125. Dự báo = 9 + 9 + 9 = 27, lũy kế 26 + 27 = 53; 53 ÷ 49 = 108%.
- Dự báo chi 108% đã vượt ngưỡng 105%, nhưng trạng thái và chấm "Dự báo cuối kỳ" trên biểu đồ vẫn là "Chi sát kế hoạch", vì cả hai dùng tỷ lệ đến ngày chốt.
- Cân đối LK TH = 40 − 40 = 0, nên trạng thái là "Thu = Chi".
- Thu tháng 11 mới có nửa tháng thực tế (4) nhưng KH đến ngày chốt đã cộng đủ 10 của tháng 11 (HT-DA-075).

### 9.2 Đổi dữ liệu trên cùng ví dụ
| Thay đổi | Kết quả |
|---|---|
| Ngày xem 01/12/2026 | Tháng 11 đóng; SPI tham chiếu thu = 4 ÷ 10 = 0,4; dự báo thu = 9 + 4 + 4 + 27 = 44 (73%) |
| Chuyển 2 tỷ từ TK 1121 sang TK 1111 trong cùng bút toán, có tài khoản phân tích dự án | Là chuyển tiền nội bộ, không tính vào thu hay chi |
| Phiếu thu 3 tỷ không gắn tài khoản phân tích | Không vào dự án nào; trang không hiển thị khoản này |
| Kế hoạch thu bằng USD | Không lên bảng |

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Mở từ [KPI Sản lượng & Doanh thu](kpi_san_luong_doanh_thu_kpi_board.md) qua nút "Dòng tiền thu & chi". Không mở được chứng từ gốc từ dòng báo cáo.

## 11. Phân quyền
| Việc | Nhóm quyền |
|---|---|
| Mở trang, xuất Excel | KPI Board / User |
| Số đối soát (dòng tiền chưa gán dự án, kế hoạch ngoại tệ) | KPI Board / Manager. Hệ thống có tính nhưng chưa hiển thị |
| Dự án được báo cáo | Dự án người xem đọc được, có Opening KPI của công ty. Danh sách dự án có Opening đọc bỏ qua quyền |
| Thực thu, thực chi | Đọc thẳng sổ cái theo dự án, không xét quyền kế toán của người xem |

## 12. Hỏi đáp
#### Thực thu lấy từ đâu?
Bên Nợ các dòng bút toán đã vào sổ trên TK 111, 112 (loại tiền mặt, ngân hàng) có tài khoản phân tích của dự án, ngày hạch toán từ đầu kỳ đến ngày chốt, trừ chuyển tiền nội bộ và bút toán chênh lệch tỷ giá.

#### Vì sao chi thấp hơn kế hoạch nhiều mà không báo đỏ?
Với dòng chi, chỉ chi vượt trên 105% mới là cảnh báo; dưới 95% là "Chi thấp hơn kế hoạch", màu xám.

#### Vì sao giữa tháng tỷ lệ thu tụt?
KH đến ngày chốt tính đủ KH của tháng đang chạy, còn thực tế mới có một phần tháng.

#### Vì sao xem quý trước thì cột Dự báo trống?
Dự báo chỉ tính cho kỳ đang chạy.

#### Biểu đồ ghi "Dự báo cuối kỳ: Chi sát kế hoạch" dù dự báo 108%?
Chấm dự báo dùng trạng thái đến ngày chốt (HT-DA-079).

#### Cột "LK Cuối kỳ KH" ở bảng này có giống bảng Sản lượng & Doanh thu không?
Không. Ở đây là KH đến ngày chốt; ở bảng Sản lượng & Doanh thu là KH cả kỳ (HT-DA-080).

#### Khoản thu không gắn dự án đi đâu?
Không vào dự án nào và không hiện trên trang (HT-DA-081).

#### Hai dự án dùng chung một tài khoản phân tích thì sao?
Toàn bộ dòng tiền của tài khoản đó quy cho dự án có Opening; nếu cả hai cùng có (hoặc cùng không có) Opening thì quy cho dự án tạo trước.

#### Excel có theo bộ lọc không?
Không, file luôn gồm mọi dự án của kỳ.

#### Kỳ tối đa bao lâu?
12 tháng; kỳ dài hơn báo lỗi và quay về quý hiện tại.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-DA-079 | Chấm và pill "Dự báo cuối kỳ" trên biểu đồ dùng trạng thái đến ngày chốt, không dùng tỷ lệ dự báo | Dự báo chi vượt kế hoạch vẫn hiện "Chi sát kế hoạch" | Trung bình | [Code] |
| HT-DA-080 | Cột "LK Cuối kỳ KH" ở bảng Dòng tiền là KH đến ngày chốt, ở bảng Sản lượng & Doanh thu là KH cả kỳ | Cùng tên cột, khác nghĩa giữa hai bảng | Thấp | [Code] |
| HT-DA-081 | Dòng tiền không gắn dự án và kế hoạch ngoại tệ được tính cho KPI Board / Manager nhưng không hiển thị ở trang hay Excel | Không đối soát được phần tiền bị loại khỏi bảng | Thấp | [Code] |
| HT-DA-074 | Opening KPI Nháp vẫn được tính | Như bảng Sản lượng & Doanh thu | Trung bình | [Code] |
| HT-DA-075 | KH đến ngày chốt tính đủ KH tháng đang chạy | Tỷ lệ giữa tháng thấp giả | Trung bình | [Code] |
| HT-DA-078 | Thực thu, thực chi đọc thẳng sổ cái, không xét quyền kế toán | Như bảng Sản lượng & Doanh thu | [?] cần BA xác nhận | [Code] |

## 14. Xem thêm
- [KPI Sản lượng & Doanh thu](kpi_san_luong_doanh_thu_kpi_board.md)
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
