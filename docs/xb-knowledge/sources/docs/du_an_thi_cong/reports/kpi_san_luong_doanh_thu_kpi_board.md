---
title: KPI Sản lượng & Doanh thu (KPI Board)
linh_vuc: Dự án & Thi công
loai: bao_cao
loai_bao_cao: web_page
bao_cao: -
report_id: xb_website_cons_kpi_dashboard:route.kpi-board
do_tin_cay: Code (source 17.0.2.0.0, hệ thống 17.0.3.1.2)
cap_nhat: 2026-11-30
nguon: claude
---
# KPI Sản lượng & Doanh thu (KPI Board)


> **Lưu ý:** Tài liệu viết từ source 17.0.2.0.0 (nhánh main và IMP-SCM ngày 2026-11-18). Hệ thống đang cài bản 17.0.3.1.2, chưa có source để đối chiếu. Các bản vá số 04 đến 07 của bảng KPI (chưa cài theo danh sách module) cho thấy bản mới có thể đã: thêm chỉ tiêu Chi phí và Lợi nhuận gộp (5 dòng mỗi đối tượng, trang đổi tên "SL, DT & Lợi nhuận gộp"), sửa dự báo trên biểu đồ cho khớp đường đua, đổi biểu đồ Dòng tiền. Cần lấy source 17.0.3.1.2 rồi rà lại trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → KPI Board → KPI Sản lượng & Doanh thu. Trang mở trên website nội bộ, có nút chuyển sang [KPI Dòng tiền thu & chi](kpi_dong_tien_thu_chi_kpi_board_cashflow.md).
- Ai mở được: nhóm KPI Board / User trở lên. Chỉ thấy dự án mình có quyền đọc.
- Lấy số từ: kế hoạch sản lượng và doanh thu của hợp đồng khách hàng đã xác nhận; doanh thu thực tế từ bút toán đã vào sổ trên TK 511/711; sản lượng thực tế từ báo cáo tiến độ đã duyệt; số đầu kỳ từ bảng Opening KPI.
- Cách xem: trang web (4 mục) và nút "↓ Excel" (4 sheet, mọi dự án của kỳ).
- Điểm dễ nhầm:
  - Trên trang có 4 loại trạng thái, mỗi loại tính theo một chỉ số khác nhau ([mục 8.2](#82-logic-cảnh-báo-và-trạng-thái)).
  - Đường dự báo trên biểu đồ và số "Dự báo" ở bảng dùng hai công thức khác nhau (HT-DA-072).
  - File Excel bỏ qua mọi bộ lọc trên trang ([mục 3](#3-các-cách-xem-và-khác-biệt)).

## 1. Báo cáo dùng để làm gì
Bảng điều hành KPI cho dự án xây dựng: so sánh kế hoạch với thực hiện của Sản lượng (SL) và Doanh thu (DT), từ số đầu kỳ (Opening) cộng dồn qua từng tháng của kỳ xem. Bảng tính nhịp thực hiện, dự báo cuối kỳ và gắn trạng thái cảnh báo. Ban lãnh đạo và BLĐ phụ trách dùng bảng để xem theo 4 cấp: Tổng công ty, Nhóm dự án, BLĐ phụ trách, từng Dự án. Mỗi cấp lọc thêm được theo lĩnh vực (khối).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Menu Jobs → KPI Board → KPI Sản lượng & Doanh thu (mở trang web) | KPI Board / User |
| Gõ thẳng địa chỉ trang `/kpi-board` | KPI Board / User. Người không thuộc nhóm nhận lỗi "Forbidden" |
| Nút "↓ Excel" trên trang | KPI Board / User |
| Nút "Dòng tiền thu & chi" | Chuyển sang bảng Dòng tiền, cùng nhóm quyền |

- Trang chỉ báo cáo dự án mà người xem đọc được (theo quy tắc phân quyền dự án) của công ty đang chọn, và chỉ dự án đã có dòng Opening KPI. Dự án đã lưu trữ vẫn hiện nếu có Opening.
- KPI Board / Manager không thấy thêm gì trên trang này (khác bảng Dòng tiền, xem [mục 11](#11-phân-quyền)).

[Code]

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
|---|---|---|---|
| Trang web | Menu hoặc nút "Áp dụng" | Kỳ không hợp lệ thì tự quay về quý hiện tại. Kỳ bắt đầu trước hoặc đúng tháng Opening thì tự dời sang tháng sau mốc Opening. Kỳ dài hơn 12 tháng thì cắt còn 12 tháng cuối. Có dòng báo "Kỳ xem được điều chỉnh thành …" | Lọc được theo Nhóm, BLĐ phụ trách, Dự án và lĩnh vực của từng mục. Mục 4 hiện 20 dự án mỗi trang trên đường đua; bảng bên dưới có đủ dự án |
| Excel | "↓ Excel" | Như trang, chỉ nhận kỳ (từ tháng/năm, đến tháng/năm) | Tên file "KPI - Sản lượng & Doanh thu.xlsx". 4 sheet: Tổng công ty, Theo Nhóm, Theo BLĐ phụ trách, Theo Dự án. **Không áp** Nhóm, BLĐ, Dự án, lĩnh vực: luôn ra mọi dự án của kỳ. Không có biểu đồ, đường đua, đồng hồ. Cột Trạng thái kèm SPI |

Số tiền hiển thị theo đơn vị cài trên công ty (mục "KPI Board Amount Unit": triệu đồng hoặc tỷ đồng, mặc định tỷ đồng), làm tròn 1 chữ số thập phân; dấu chấm phân cách hàng nghìn, dấu phẩy thập phân. Ô "—" là chưa có số. [Code]

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Xem từ (tháng/năm) – đến (tháng/năm) | Quý hiện tại | Chọn các tháng của kỳ. Tự dời và cắt như mục 3 | Đổi số đầu kỳ (Opening cộng phát sinh từ mốc Opening đến trước kỳ), các cột tháng, lũy kế, dự báo, trạng thái |
| Nhóm | Tất cả nhóm | Giữ dự án thuộc nhóm dự án đã chọn. Có lựa chọn "Chưa xác định" cho dự án chưa gán nhóm. Thứ tự lựa chọn theo danh mục Nhóm dự án ở backend | Áp cho cả 4 mục; danh sách BLĐ và Dự án thu hẹp theo nhóm |
| BLĐ phụ trách | Tất cả BLĐ phụ trách | Giữ dự án có "BLĐ phụ trách" là người đã chọn | Áp cho cả 4 mục; danh sách Dự án thu hẹp theo |
| Dự án | Tất cả dự án | Giữ đúng một dự án | Áp cho cả 4 mục |
| Lĩnh vực (nút chip ở từng mục 1–4) | Tất cả | Giữ dự án thuộc khối (Đơn vị kinh doanh) đã bấm. Mỗi mục có chip riêng, không ảnh hưởng mục khác | Chỉ đổi số của mục đó. Mục 4 về trang 1 khi đổi chip |

Lựa chọn không còn hợp lệ sau khi đổi nhóm (ví dụ BLĐ không có dự án trong nhóm mới) tự quay về "Tất cả". [Code]

### 4.1 Tổ hợp bộ lọc dễ nhầm
- Tháng chốt số liệu không đổi theo bộ lọc. Tháng "hiện tại" là tháng cuối cùng có chứng từ thực tế của bất kỳ dự án nào trong công ty. Lọc một dự án chưa có chứng từ tháng đó thì tháng đó vẫn tính là đã qua, với thực tế bằng 0.
- Excel và trang khác nhau khi đang lọc. Đang lọc một nhóm mà bấm "↓ Excel" thì file vẫn ra toàn công ty.
- Chọn kỳ trước mốc Opening. Kỳ bị dời sang sau mốc, có thể chỉ còn 1 tháng. Đọc dòng báo điều chỉnh ở đầu trang.

## 5. Dữ liệu nào được đưa vào (nơi tập hợp dữ liệu)
| Số liệu | Lấy từ chứng từ | Điều kiện | Quy vào tháng theo | Quy về dự án theo |
|---|---|---|---|---|
| Kế hoạch Sản lượng (SL KH) | Dòng kế hoạch của Kế hoạch giá trị & thanh toán (deliverable payment plan) | Kế hoạch loại Hợp đồng khách hàng, trạng thái Xác nhận, dự án thuộc công ty đang chọn | Ngày bắt đầu của dòng kế hoạch | Dự án của kế hoạch |
| Kế hoạch Doanh thu (DT KH) | Cùng dòng kế hoạch, giá trị kế hoạch nghiệm thu (IPC) | Như trên | Như trên | Như trên |
| Doanh thu thực tế (DT TH) | Dòng bút toán trên TK đầu 511 và 711 | Bút toán đã vào sổ, cùng công ty. Lấy theo tiền công ty, đảo dấu (hóa đơn dương, hoàn tiền âm). Bỏ dòng kết chuyển sang TK 911 cuối kỳ | Ngày hóa đơn; không có thì ngày hạch toán | Tài khoản phân tích của dòng trùng tài khoản phân tích của dự án |
| Sản lượng thực tế (SL TH) | Dòng hạng mục của Báo cáo tiến độ (progress report) | Báo cáo đã duyệt, gắn hợp đồng bán; dòng hạng mục đã duyệt, không phải dòng tiêu đề | Ngày kết thúc tuần của báo cáo tiến độ | Dự án hợp đồng của đơn bán |
| Giá trị một dòng SL TH | Khối lượng hoàn thành × (Thành tiền trước thuế ÷ Số lượng) của dòng hợp đồng bán | Dòng hợp đồng có số lượng và thành tiền khác 0 | - | - |
| Đầu kỳ (Opening) | Bảng Opening KPI của dự án (KH/TH Sản lượng, KH/TH Doanh thu) | Dòng Opening mới nhất **trước** tháng đầu kỳ, mọi trạng thái (cả Nháp) | Opening tháng M là số dư cuối tháng M | Dự án của dòng Opening |
| Phát sinh từ Opening đến trước kỳ | Các nguồn KH, TH ở trên | Các tháng sau dòng Opening của dự án đến hết tháng trước kỳ | - | - |

- Chỉ dự án có ít nhất một dòng Opening của công ty mới lên bảng. Dự án có Opening nhưng không phát sinh trong kỳ vẫn hiện (chỉ có số đầu kỳ).
- Doanh thu thực tế lấy thẳng từ sổ cái theo tài khoản phân tích, không xét người xem có quyền kế toán hay không.

[Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
1. Đầu trang: chọn kỳ, nút Áp dụng, "↓ Excel", nhãn kỳ (ví dụ T10–T12/2026), ba ô lọc Nhóm / BLĐ phụ trách / Dự án, dòng báo điều chỉnh kỳ, thanh điều hướng 1–4. Chú thích màu: SL, DT; Biểu đồ KH/TH/DB; Đường đua TH/DB/Mốc KH; đơn vị.
2. Mục 1. Sản lượng & Doanh thu Tổng công ty:
   - Thẻ thời gian: tháng chốt (T<n>/năm), số ngày còn lại của kỳ, số dự án, số lĩnh vực, ngày cập nhật dữ liệu (hôm nay), thanh ngày đã qua / tổng ngày.
   - Hai đường đua lớn (SL, DT): vị trí TH lũy kế, DB lũy kế, mốc KH đến hiện tại, kèm KH cả kỳ, TH, Thiếu, SPI, DB.
   - Hai biểu đồ đường lũy kế (KH, TH, DB nét đứt) với pill "Cảnh báo dự báo cuối kỳ".
   - Hai thẻ đồng hồ SPI kèm pill trạng thái trong kỳ và 9 chỉ số (bảng 7.2).
   - Bảng chỉ tiêu 3 dòng: Sản lượng, Doanh thu, Dở dang.
3. Mục 2. Theo Nhóm dự án, Mục 3. Theo BLĐ phụ trách (kèm chức vụ), Mục 4. Theo Dự án: mỗi mục có chip lĩnh vực, hai đường đua xếp hạng (SL, DT) và bảng chi tiết.

Thứ tự:
- Mục 2 và 3: theo % TH lũy kế trung bình của SL và DT giảm dần, rồi theo tên. Đường đua của từng chỉ tiêu xếp theo % TH lũy kế của chính chỉ tiêu đó.
- Mục 4: theo Nhóm, rồi Lĩnh vực (tên; "Chưa xác định" xuống cuối), rồi % TH lũy kế trung bình giảm dần, rồi tên dự án. Đường đua mục 4 phân trang 20 dự án.

[Code]

## 7. Các cột
### 7.1 Bảng chỉ tiêu (mục 1–4 và mọi sheet Excel)
Mỗi đối tượng (Tổng công ty, nhóm, BLĐ, dự án) có 3 dòng chỉ tiêu: Sản lượng, Doanh thu, Dở dang. Nhãn chỉ có tiếng Việt (viết cứng), nên cột "Nhãn tiếng Anh" ghi "-".

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | - | thứ tự dòng | Hạng | Thứ tự sau khi sắp xếp (mục 6) | - | [Code] |
| Nhóm / Quản lý dự án / BLĐ phụ trách / Dự án | - | `label`, `sub` | Tên đối tượng | Nhóm: tên nhóm dự án. BLĐ: tên người, dòng phụ là chức vụ. Dự án: tên, dòng phụ "Mã dự án · Nhóm" | Nhóm dự án (`project.project.project_category_id`), BLĐ phụ trách (`responsible_management_id`), chức vụ (`hr.employee.public.job_id` của công ty đang chọn) | [Code] |
| Nhận xét | - | `comment` | Câu nhận xét tự sinh | Xem mục 8.2 | Tính từ SPI và dự báo | [Code] |
| Số DA | - | `count` | Số dự án trong nhóm / của BLĐ | Đếm dự án | - | [Code] |
| Nhóm, Lĩnh vực, GĐDA/CHT (chỉ mục 4) | - | `extra` | Nhóm dự án, khối, Giám đốc dự án | GĐDA/CHT là Quản lý dự án của dự án, không phải BLĐ phụ trách | `project_category_id`, `business_unit_id`, `user_id` | [Code] |
| Chỉ tiêu | - | - | Sản lượng / Doanh thu / Dở dang | - | - | [Code] |
| Đầu kỳ KH | - | `opening_plan` | Kế hoạch lũy kế tới trước kỳ | Opening KH + KH các tháng từ mốc Opening đến trước kỳ | Opening KPI, dòng kế hoạch | [Code] |
| Đầu kỳ TH | - | `opening_actual` | Thực hiện lũy kế tới trước kỳ | Opening TH + TH các tháng từ mốc Opening đến trước kỳ | Opening KPI, sổ cái, báo cáo tiến độ | [Code] |
| T<m>/<năm> KH | - | `monthly.plan` | Kế hoạch tháng | Tổng dòng kế hoạch có ngày bắt đầu trong tháng; không có thì 0 | Dòng kế hoạch | [Code] |
| T<m>/<năm> TH | - | `monthly.actual` | Thực hiện tháng | Tổng thực tế của tháng; tháng sau tháng chốt hiện "—" | Sổ cái (DT), báo cáo tiến độ (SL) | [Code] |
| T<m>/<năm> % | - | `monthly.pct` | Tỷ lệ tháng | TH tháng ÷ KH tháng; KH = 0 hoặc chưa có TH thì "—" | - | [Code] |
| LK Cuối kỳ KH | - | `run_plan` | Kế hoạch lũy kế đến **cuối kỳ** | Đầu kỳ KH + KH mọi tháng của kỳ | - | [Code] |
| LK Cuối kỳ TH | - | `run_actual` | Thực hiện lũy kế đến tháng chốt | Đầu kỳ TH + TH các tháng đến tháng chốt | - | [Code] |
| LK Cuối kỳ % | - | `run_pct` | Mức hoàn thành kế hoạch cả kỳ | LK TH ÷ LK KH | - | [Code] |
| Nhịp KH/tháng | - | `pace_plan` | Kế hoạch bình quân tháng | Tổng KH trong kỳ ÷ số tháng của kỳ (không gồm đầu kỳ) | - | [Code] |
| Nhịp TH/tháng | - | `pace_actual` | Thực hiện bình quân tháng | Tổng TH trong kỳ đến tháng chốt ÷ số tháng đã qua tính tới tháng chốt | - | [Code] |
| Dự báo | - | `run_forecast`, `run_forecast_pct` | Thực hiện lũy kế dự kiến cuối kỳ và % so với LK KH | Đầu kỳ TH + dự báo trong kỳ (mục 8.1) | - | [Code] |
| Trạng thái | - | `status_run` kèm `run_spi` | Mức cảnh báo lũy kế | Thang SPI (mục 8.2) trên SPI lũy kế | - | [Code] |
| Dòng Dở dang | - | `wip` | Sản lượng đã làm nhưng chưa ghi doanh thu | Ở các cột TH: (Đầu kỳ SL TH + SL TH cộng dồn đến tháng) − (Đầu kỳ DT TH + DT TH cộng dồn đến tháng). Giữ số âm. Tháng sau tháng chốt "—" | - | [Code] |

### 7.2 Thẻ chỉ số mục 1 (mỗi chỉ tiêu SL, DT)
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Thực hiện <kỳ> đến T<chốt> | - | `actual_q` / `plan_q` | TH trong kỳ trên KH cả kỳ | Không gồm đầu kỳ | - | [Code] |
| KH <kỳ> | - | `plan_q` | KH các tháng của kỳ | - | - | [Code] |
| KH đến kỳ T<chốt> | - | `plan_todate` | KH từ đầu kỳ đến hết tháng chốt | Gồm **cả tháng chốt** | - | [Code] |
| TH đến kỳ T<chốt> | - | `actual_q` | TH từ đầu kỳ đến tháng chốt | - | - | [Code] |
| Nhịp lý thuyết /tháng | - | `pace_plan` | Như cột Nhịp KH/tháng | - | - | [Code] |
| Nhịp thực tế /tháng | - | `pace_actual` | Như cột Nhịp TH/tháng | - | - | [Code] |
| SPI tháng gần nhất | - | `latest_spi` | SPI của tháng cuối cùng có TH và KH | TH tháng ÷ KH tháng | - | [Code] |
| Dự báo cuối <kỳ> | - | `forecast_q`, `forecast_pct` | Dự báo trong kỳ (không gồm đầu kỳ) | Mục 8.1 | - | [Code] |
| Chênh dự báo vs KH | - | `forecast_q − plan_q` | Thiếu (âm) hoặc vượt (dương) cuối kỳ | - | - | [Code] |
| % KH hiện tại | - | `pct` | TH trong kỳ ÷ KH cả kỳ | - | - | [Code] |
| Đồng hồ SPI | - | `latest_spi` | Kim chỉ SPI tháng gần nhất, thang 0–2 | 5 vùng màu theo thang mục 8.2 | - | [Code] |
| Đường đua: KH, TH, Thiếu, SPI, DB | - | `run_plan`, `run_actual`, `missing`, `run_spi`, `run_forecast` | Tóm tắt lũy kế | Thiếu = LK KH − LK TH; vạch cuối đường đua là 120% KH | - | [Code] |

## 8. Dòng tổng, dự báo, cảnh báo
### 8.1 Công thức chính
- Tháng chốt: tháng cuối cùng trong kỳ có ít nhất một chứng từ thực tế (DT hoặc SL) của bất kỳ dự án nào. Chưa có thì là tháng trước kỳ.
- SPI trong kỳ = TH đến tháng chốt ÷ KH đến hết tháng chốt (không gồm đầu kỳ).
- SPI lũy kế = (Đầu kỳ TH + TH đến tháng chốt) ÷ (Đầu kỳ KH + KH đến hết tháng chốt).
- Dự báo trong kỳ (mỗi dự án): thực tế các tháng đã đóng + với mỗi tháng còn lại: lấy giá trị lớn hơn giữa thực tế đã có và SPI tham chiếu × KH tháng. Tháng đóng là tháng đã qua ngày cuối tháng.
  - SPI tham chiếu lấy theo thứ tự: tháng đóng gần nhất (hoặc tháng ngay trước kỳ, chỉ khi kỳ đang chạy), rồi tỷ lệ đầu kỳ, rồi tháng đang chạy; lấy tỷ lệ đầu tiên có KH > 0 và TH khác 0.
  - Không có SPI tham chiếu thì dự báo = thực tế đã có. Mọi tháng đã đóng thì dự báo = thực tế.
- Dự báo cấp nhóm, BLĐ, Tổng công ty = tổng dự báo các dự án (không tính lại).
- Dòng tổng của nhóm/BLĐ/Tổng công ty: cộng KH, TH, đầu kỳ của các dự án theo tháng, rồi tính lại tỷ lệ (không lấy trung bình tỷ lệ).

### 8.2 Logic cảnh báo và trạng thái
Thang SPI dùng chung:

| SPI | Trạng thái | Màu |
|---|---|---|
| ≥ 1,05 | Vượt tiến độ kế hoạch | xanh đậm |
| 0,95 – < 1,05 | Đáp ứng tiến độ kế hoạch | xanh |
| 0,85 – < 0,95 | Chậm nhẹ so với kế hoạch | vàng |
| 0,70 – < 0,85 | Chậm tiến độ | cam |
| < 0,70 (gồm âm do hoàn tiền) | Chậm nghiêm trọng / Nguy cơ không đạt kế hoạch | đỏ |
| Không tính được | Chưa phát sinh thực hiện / Chưa đủ dữ liệu đánh giá | xám |

Chỗ dùng thang trên trang:

| Vị trí | Áp thang lên |
|---|---|
| Cột Trạng thái của bảng, sheet Excel | SPI lũy kế |
| Màu dòng (đối tượng) | SPI lũy kế thấp hơn trong hai chỉ tiêu SL và DT |
| Pill trên thẻ mục 1 | SPI trong kỳ |
| Đồng hồ mục 1 | SPI tháng gần nhất |
| Pill "Cảnh báo dự báo cuối kỳ" dưới biểu đồ, chấm dự báo trên biểu đồ | Đường dự báo của biểu đồ ÷ KH lũy kế, trong đó đường dự báo = LK TH + Nhịp TH/tháng × số tháng còn lại (khác với cột Dự báo, xem HT-DA-072) |

Nhận xét (cột Nhận xét, mục 1): "Tháng T<chốt>: SL x% · DT y% KH." (x, y là SPI trong kỳ), rồi "Lũy kế & dự báo:" với một trong bốn câu:
- cả hai SPI lũy kế ≥ 0,95: "đang bám kế hoạch; SL a% · DT b% KH đến T<cuối kỳ>";
- chỉ SL đạt: "sản lượng tốt hơn doanh thu; DT dự báo b% KH…";
- chỉ DT đạt: "doanh thu tốt hơn sản lượng; SL dự báo a% KH…";
- cả hai dưới: "cả SL và DT dưới nhịp; dự báo SL a% · DT b% KH…".

a, b là % dự báo lũy kế. Chưa có thực tế lũy kế thì ghi "Chưa có dữ liệu thực tế lũy kế."

Không có số dư cuối kỳ riêng; "LK Cuối kỳ" là lũy kế. [Code]

## 9. Ví dụ
### 9.1 Bộ dữ liệu và kết quả
Số liệu minh họa, đơn vị tỷ đồng. Kỳ T10–T12/2026, ngày xem 15/11/2026 (tháng 10 đã đóng). Một dự án, Opening SL KH 50 / TH 48, DT KH 40 / TH 36. Tháng 9 (tháng trước kỳ) SL KH 11 / TH 10. Tháng 11 có báo cáo tiến độ nhưng chưa có hóa đơn, nên tháng chốt là T11.

| Chỉ tiêu | Đầu kỳ KH/TH | T10 KH/TH | T11 KH/TH | T12 KH/TH | LK KH | LK TH | LK % | Nhịp KH | Nhịp TH | Dự báo | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sản lượng | 50 / 48 | 10 / 9 | 12 / 6 | 14 / — | 86 | 63 | 73,3% | 12 | 7,5 | 80,4 · 93% | Chậm nhẹ (SPI 0,88) |
| Doanh thu | 40 / 36 | 8 / 8,4 | 10 / — | 12 / — | 70 | 44,4 | 63,4% | 10 | 4,2 | 67,5 · 96% | Chậm tiến độ (SPI 0,77) |
| Dở dang | - / 12 | - / 12,6 | - / 18,6 | - / — | | 18,6 | | | | | |

Kiểm tra:
- SL: SPI lũy kế = (48 + 9 + 6) ÷ (50 + 10 + 12) = 63 ÷ 72 = 0,875. SPI tham chiếu = T10: 9 ÷ 10 = 0,9. Dự báo trong kỳ = 9 + max(6; 0,9 × 12) + max(0; 0,9 × 14) = 9 + 10,8 + 12,6 = 32,4. Dự báo lũy kế = 48 + 32,4 = 80,4; 80,4 ÷ 86 = 93%.
- DT: DT tháng 11 chưa có hóa đơn nên tính 0. SPI lũy kế = 44,4 ÷ (40 + 8 + 10) = 0,766. SPI tham chiếu = 8,4 ÷ 8 = 1,05. Dự báo = 8,4 + 10,5 + 12,6 = 31,5; lũy kế 36 + 31,5 = 67,5.
- Dở dang T11 = (48 + 9 + 6) − (36 + 8,4) = 18,6.
- Màu dòng: lấy SPI thấp hơn là 0,766, nên dòng có màu Chậm tiến độ.
- Thẻ mục 1: pill SL theo SPI trong kỳ = 15 ÷ 22 = 0,68, nên báo "Chậm nghiêm trọng"; đồng hồ SL theo SPI tháng gần nhất T11 = 6 ÷ 12 = 0,50.
- Biểu đồ: đường dự báo SL = 63 + 7,5 = 70,5 (82%), nên pill "Cảnh báo dự báo cuối kỳ" báo "Chậm tiến độ". Đường dự báo DT = 44,4 + 4,2 = 48,6 (69%), nên pill báo "Chậm nghiêm trọng", trong khi cột Dự báo DT là 96%.
- Nhận xét: "Tháng T11: SL 68% · DT 47% KH. Lũy kế & dự báo: cả SL và DT dưới nhịp; dự báo SL 93% · DT 96% KH đến T12."

### 9.2 Đổi dữ liệu trên cùng ví dụ
| Thay đổi | Kết quả |
|---|---|
| Hóa đơn 9 tỷ của tháng 11 được vào sổ | DT T11 TH = 9; SPI lũy kế DT = 53,4 ÷ 58 = 0,92, nên trạng thái DT thành "Chậm nhẹ". Dở dang T11 = 9,6 |
| Ngày xem sang 01/12/2026 (tháng 11 đã đóng) | SPI tham chiếu SL thành T11: 6 ÷ 12 = 0,5; dự báo SL = 9 + 6 + 7 = 22, lũy kế 70 (81%) |
| Chọn kỳ T9–T12/2026 khi mốc Opening là T9/2026 | Kỳ dời thành T10–T12/2026, đầu trang hiện "Kỳ xem được điều chỉnh thành T10–T12/2026 (bắt đầu sau mốc đầu kỳ 09/2026)" |
| Lọc Nhóm khác, dự án mẫu không thuộc nhóm | Dự án biến mất khỏi cả 4 mục; Excel vẫn có |

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
- Nút "Dòng tiền thu & chi" mở [bảng Dòng tiền](kpi_dong_tien_thu_chi_kpi_board_cashflow.md).
- Không mở được chứng từ gốc từ dòng báo cáo.

## 11. Phân quyền
| Việc | Nhóm quyền |
|---|---|
| Mở trang, xuất Excel | KPI Board / User (kiểm cả ở đường dẫn trang và ở hàm tính số) |
| Dự án được báo cáo | Dự án người xem đọc được, của công ty đang chọn, có Opening |
| Đọc Opening KPI | Người xem phải đọc được Opening KPI của công ty. Riêng mốc Opening (để dời kỳ) đọc bỏ qua quyền |
| Doanh thu, sản lượng thực tế | Đọc thẳng từ sổ cái và báo cáo tiến độ theo dự án, không xét quyền kế toán của người xem |

## 12. Hỏi đáp
#### Số "T11 TH" của Doanh thu lấy từ đâu?
Tổng các dòng bút toán đã vào sổ trên TK 511, 711 có tài khoản phân tích của dự án, ngày hóa đơn (hoặc ngày hạch toán) trong tháng 11, trừ dòng kết chuyển sang 911. Hóa đơn hoàn tiền làm giảm số.

#### Số "TH" của Sản lượng lấy từ đâu?
Các báo cáo tiến độ đã duyệt có ngày kết thúc tuần trong tháng. Mỗi dòng hạng mục đã duyệt lấy khối lượng hoàn thành × đơn giá trước thuế của dòng hợp đồng bán.

#### Vì sao tháng hiện tại là T11 dù dự án của tôi chưa có số tháng 11?
Tháng chốt tính cho cả công ty: chỉ cần một dự án có chứng từ tháng 11 là tháng 11 được coi là đã có số.

#### Vì sao trạng thái ở thẻ mục 1 khác cột Trạng thái của bảng?
Thẻ dùng SPI trong kỳ, bảng dùng SPI lũy kế có cả đầu kỳ. Xem bảng chỗ dùng ở mục 8.2.

#### Vì sao biểu đồ báo "Chậm nghiêm trọng" nhưng cột Dự báo vẫn 96%?
Biểu đồ dự báo theo nhịp thực tế bình quân, cột Dự báo theo SPI tháng gần nhất. Đây là phát hiện HT-DA-072.

#### "Nhận xét" ghi "Tháng T11: DT 47%" nhưng tháng 11 có hóa đơn gì đâu?
47% là SPI từ đầu kỳ đến tháng 11, không phải riêng tháng 11 (HT-DA-073).

#### Dở dang âm nghĩa là gì?
Doanh thu đã ghi nhận lũy kế lớn hơn sản lượng thực hiện lũy kế (xuất hóa đơn trước sản lượng).

#### Vì sao dự án mới không có trên bảng?
Dự án chưa có dòng Opening KPI của công ty, hoặc bạn không có quyền đọc dự án.

#### Vì sao không xem được kỳ 18 tháng?
Bảng giới hạn 12 tháng; kỳ dài hơn bị cắt còn 12 tháng cuối.

#### File Excel có đúng như đang lọc trên trang không?
Không. File luôn gồm mọi dự án của kỳ; lọc lại trong Excel.

#### "Thiếu" trên đường đua là gì?
LK KH cả kỳ − LK TH đến tháng chốt: phần kế hoạch còn phải làm.

#### Đổi đơn vị tỷ đồng sang triệu đồng ở đâu?
Trên thông tin công ty, mục "KPI Board Amount Unit". Chỉ đổi cách hiển thị, không đổi dữ liệu.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-DA-072 | Đường dự báo trên biểu đồ và pill "Cảnh báo dự báo cuối kỳ" tính theo nhịp thực tế bình quân, còn cột Dự báo, đường đua và Nhận xét tính theo SPI tham chiếu | Cùng một chỉ tiêu có hai cảnh báo trái nhau (ví dụ 9.1: DT 69% đỏ so với 96%). Bản vá số 04 đã sửa; cần xác nhận bản 17.0.3.1.2 đã gộp | Cao | [Code] |
| HT-DA-073 | Nhận xét ghi "Tháng T<chốt>" nhưng in SPI từ đầu kỳ đến tháng chốt | Người đọc hiểu sai kết quả tháng | Trung bình | [Code] |
| HT-DA-074 | Dòng Opening KPI ở trạng thái Nháp vẫn được tính (chọn dự án, số đầu kỳ, mốc dời kỳ) | Số đầu kỳ chưa duyệt lên bảng điều hành; dự án đang nhập dở cũng hiện | Trung bình | [Code] |
| HT-DA-075 | KH đến tháng chốt cộng đủ KH của tháng chốt dù tháng đó mới có một phần thực tế | SPI giữa tháng thấp giả, trạng thái đỏ hơn thực tế | Trung bình | [Code] |
| HT-DA-076 | Giá trị sản lượng thực tế lấy theo đơn giá hiện tại của dòng hợp đồng bán | Sửa giá hợp đồng làm đổi sản lượng của các tháng đã qua | Trung bình | [Code] |
| HT-DA-077 | Ghi chú trên trang "DB = Lũy kế TH + SPI tháng gần nhất × Tổng KH số tháng còn lại" không khớp cách tính (SPI tháng đã đóng gần nhất, có thứ tự dự phòng, tháng đang chạy giữ số lớn hơn) | Người dùng tự tính lại không ra số trên bảng | Thấp | [Code] |
| HT-DA-078 | Doanh thu thực tế đọc thẳng từ sổ cái theo dự án, không xét quyền kế toán của người xem | Người có KPI Board / User xem được doanh thu kế toán của dự án mình đọc được | [?] cần BA xác nhận | [Code] |

Vấn đề kỹ thuật đã biết của module (đọc Opening bỏ qua quyền ở một số chỗ, chuỗi tiếng Việt viết cứng, JS chưa theo chuẩn) ghi ở hồ sơ kỹ thuật.

## 14. Xem thêm
- [KPI Dòng tiền thu & chi](kpi_dong_tien_thu_chi_kpi_board_cashflow.md)
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
