# Đặc tả logic và công thức: Dashboard hồ sơ thanh toán (task 14941)

Tài liệu này là gốc để viết test case: mỗi phần của dashboard có định nghĩa, công thức tính, cách tính độc lập từ dữ liệu, bất biến (các con số phải khớp nhau) và case kiểm. Kỳ vọng trong test là **công thức**, không phải con số cụ thể.

- Nguồn: đối chiếu trên hotfix.cc1.vn ngày 09/12/2026, công ty CC1. Dashboard chỉ có 2 hàm lấy dữ liệu, đã gọi thử bằng RPC chỉ đọc: `payment.dossier.dashboard.service.get_board_data(filters)` (thẻ, biểu đồ, 2 bảng) và `get_detail_rows(filters, sort, offset, limit, search)` (danh sách chi tiết). Không sửa dữ liệu.
- Mức chắc chắn của từng công thức:
  - **[K]** đã kiểm chứng: dashboard khớp công thức trên toàn bộ dữ liệu hiện có (748 hồ sơ mặc định, 9.274 khi chọn tất cả các bước).
  - **[BA]** theo tài liệu BA, chưa kiểm được.
  - **[?]** chưa rõ, chờ BA. Không đưa vào Assert, chỉ Ghi nhận.
- Bản này thay các công thức rải rác ở "Quy ước chung" của scenarios.md. Case TC-xx ở scenarios.md (v5), mục 11 nối công thức với case.

## 1. Ký hiệu

| Ký hiệu | Ý nghĩa |
|---|---|
| `U` | Bảng `approval.request.union` (id > 0 = `hr.expense.sheet`, id < 0 = `employee.advance`) |
| `S` | Tập hồ sơ đang xét = `U` thỏa mục 2 (sau các bộ lọc) |
| `scope(h)` | Scope của nhóm bước chứa hồ sơ h: `draft`, `open`, `closed`, `excluded` |
| `hôm nay` | `report_date` của dashboard, tính theo múi giờ người dùng (Asia/Bangkok). Dòng "Ngày báo cáo" trên màn hình |
| `VND(x)` | Giá trị x quy ra VND. VND giữ nguyên; USD nhân tỷ giá (mục 3) |
| `rem(h)` | Còn lại tính cho hồ sơ h = `residual_amount(h)` nếu `scope(h)` ∈ {`draft`, `open`}; bằng 0 nếu `closed` hoặc `excluded` |
| `od(h)` | Quá hạn = `payment_deadline(h)` < hôm nay **và** `scope(h)` ∈ {`draft`, `open`} |
| `\|X\|` | Số phần tử của tập X |

## 2. Tập hồ sơ S (bộ lọc)

**Công thức [K]**

`S = { h ∈ U | active ∧ company_id ∈ công ty đang chọn ∧ (nhóm node của h thuộc các nhóm bước đã chọn ∨ ("none" ∈ bước chọn ∧ h không có node)) ∧ thỏa các bộ lọc còn lại }`

- Trong **một** bộ lọc nhiều giá trị: OR. Giữa **các** bộ lọc: AND.
- Bước duyệt: ánh xạ qua `group_node_ids` của nhóm bước. Khi chưa chọn gì (dòng "đang dùng các bước duyệt mặc định") bước = nhóm `is_default_selected` **cộng thêm "none"** (hồ sơ chưa có node). Hiện không có hồ sơ nào thuộc "none" (chọn riêng "none" ra 0 hồ sơ) nên số liệu không đổi, nhưng **tập mặc định trong test phải gồm cả "none"**.
- Chọn tất cả 9 nhóm: 9.274 hồ sơ, bằng nhau dù có thêm "none" hay không.

| Bộ lọc | Điều kiện trên `U` | Mức |
|---|---|---|
| Phòng ban | `department_id` | [K] (TC-05) |
| Ưu tiên | Bình thường = `priority` ∈ {low, medium}; Cao = high; Khẩn cấp = urgent | [K] |
| Tạm hoãn thanh toán | Có = `is_payment_hold` true; Không = false (Tất cả = không lọc) | [K] (Có ra 1 hồ sơ) |
| Đối tượng thụ hưởng | `partner_id` | [K] (mục 9; TC-04 kiểm) |
| Nhóm thụ hưởng | `partner_id` thuộc loại đối tượng (8 loại + "Chưa xác định") | [?] (V7) |
| Dự án | Hồ sơ có analytic của dự án trong `project_analytic_ids` | [?] (V2) |
| Nhóm dự án | Dự án thuộc nhóm (`project.project.project_category_id`) | [?] (V2) |
| Hạn thanh toán (bấm cột biểu đồ) | Cột của mục 6.3 | [K] (lọc `due` ra đúng 527 hồ sơ cho "Quá hạn") |

## 3. Quy đổi tiền, làm tròn, hiển thị

- Dữ liệu dashboard trả về là VND thô (số thực). **Hiển thị trên thẻ và bảng = làm tròn 2 số lẻ của giá trị VND chia 10^9**, định dạng "." ngăn nghìn, "," thập phân, hậu tố " tỷ". Giá trị thô bằng 0 hiển thị "—". Dòng phụ % làm tròn 1 số lẻ. [K]
- Dung sai khi so màn hình với công thức: số hồ sơ so chính xác; tiền ±0,01 tỷ cho một con số; tổng các dòng so với Tổng cộng ≤ 0,005 × số dòng (mỗi dòng lệch tối đa 0,005 do làm tròn).
- Hồ sơ VND giữ nguyên. Hồ sơ USD: `VND = nguyên tệ × tỷ giá`. Hiện 1 hồ sơ USD (357.916 USD) quy ra 9.287.920.200 VND, tức tỷ giá hiệu dụng 25.950, là tỷ giá của dòng 05/11/2025. Bảng tỷ giá có thêm dòng 01/07/2026 = 26.500. Hồ sơ này có ngày hồ sơ 03/11/2026, tạo 27/10/2026, đều sau 01/07/2026 mà vẫn dùng 25.950, nên **không phải tỷ giá theo ngày hồ sơ, ngày tạo hay hôm nay**. [?] (V5)
  - Test: phần ngoại tệ của dashboard phải nằm giữa `Σ nguyên tệ × min(tỷ giá)` và `Σ nguyên tệ × max(tỷ giá)` của `res.currency.rate`. Chỉ ghi nhận tỷ giá hiệu dụng. Đã TT ngoại tệ không áp cận.
- Detail: mỗi dòng có `original` (nguyên tệ, hiển thị "357.916,00 USD") và các số đã quy VND.

## 4. Nhóm bước và scope

Mỗi hồ sơ thuộc đúng một nhóm bước qua node. Scope của nhóm quyết định hồ sơ được cộng vào chỉ tiêu nào khi nhóm đó được chọn:

| Chỉ tiêu | `open` | `draft` | `closed` | `excluded` | Mức |
|---|---|---|---|---|---|
| Số hồ sơ, Tổng, Duyệt, Đã TT | cộng | cộng | cộng | cộng | [K] |
| Còn lại | `residual_amount` | `residual_amount` | 0 | 0 | [K] |
| Quá hạn (thẻ, số hồ sơ và tiền) | cộng nếu `od` | cộng nếu `od` | 0 | 0 | [K] |
| Thẻ HS tại bước KT thanh toán | chỉ nhóm `is_payment_step` | không | không | không | [K] |
| Biểu đồ theo hạn thanh toán (mục 6.3) | cộng | **không** | không | không | [K] |
| Hàng ở biểu đồ theo bước duyệt | số liệu | số liệu | "—" | "—" | [K] |

Cấu hình đúng (CF-01 đến CF-10) xem scenarios.md mục 2A. Nhãn scope `draft` ("status table only") và `excluded` ("Excluded from every total") **không khớp hành vi**: draft vẫn vào thẻ, excluded vẫn vào số hồ sơ, Tổng, Duyệt (V13, V14). Test theo hành vi ở bảng trên và đánh dấu [?] cho hai ô này đến khi BA chốt.

## 5. Thẻ KPI (công thức trên S) [K]

| Thẻ | Số chính | Dòng phụ |
|---|---|---|
| Tổng số tiền | `Σ VND(total_amount)` | `\|S\|` hồ sơ |
| Số tiền được duyệt | `Σ VND(approved_amount)` | `Duyệt / Tổng × 100` "% đề nghị" |
| Số tiền đã thanh toán | `Σ VND(paid_amount)` | `Đã TT / Duyệt × 100` "% được duyệt" |
| Số tiền còn lại | `Σ rem(h)` | `Còn lại / Duyệt × 100` "% được duyệt" (Duyệt của **toàn S**, kể cả nhóm closed) |
| HS tại bước Kế toán thanh toán | `Σ rem(h)` với h ∈ nhóm `is_payment_step` | `\|{h ∈ S ∈ nhóm payment}\|` hồ sơ |
| Quá hạn | `Σ rem(h)` với h ∈ S, `od(h)` | `\|{h ∈ S : od(h)}\|` hồ sơ |

Biên và lưu ý:
- Còn lại **không bằng** Duyệt − Đã TT (mặc định ngày 09/12: 3.425,71 so với 3.437,96); luôn dùng `residual_amount`.
- Quá hạn **đếm cả hồ sơ có Còn lại = 0** (số tiền của hồ sơ đó bằng 0). Hồ sơ hạn đúng hôm nay không đếm. Hồ sơ không có Hạn TT không đếm.
- Mẫu số bằng 0: màn hình hiển thị thế nào chưa kiểm, ghi nhận khi gặp.
- Giá trị tiền thô bằng 0 → "—" (ví dụ Đã TT của nhóm Lập hồ sơ).
- Dòng "Cập nhật" = thời điểm tính (UTC) + 7 giờ.

Cách tính độc lập cho test: `read_group` trên `U` theo `currency_id` và `group_node_id` trong từng nhóm bước đã chọn, rồi áp bảng ở mục 4; ngày hôm nay lấy từ dòng "Ngày báo cáo" trên màn hình (tránh lệch khi chạy qua nửa đêm hoặc múi giờ máy chạy khác múi giờ người dùng).

## 6. Tab Tổng quan: 4 biểu đồ

Mỗi cột/hàng gồm 2 phần: **Quá hạn** (cam) = `Σ rem(h)` của hồ sơ `od(h)`; **Chưa đến hạn** (xanh) = `Còn lại − Quá hạn` của cột đó. Số ghi cuối hàng = Còn lại của hàng đó. [K]

### 6.1 Theo bước duyệt [K]
- Mỗi nhóm bước **đang chọn** một hàng, xếp theo `sequence` của nhóm. Hàng = `Σ rem(h)` của hồ sơ trong nhóm. Nhóm `closed`, `excluded` hiện "—".
- `Σ hàng = thẻ Còn lại`. Hàng của nhóm `is_payment_step` = thẻ HS tại bước Kế toán thanh toán.
- Thứ tự hàng ngày 09/12: KSCP đứng trước CV Kế toán và Kế toán trưởng dù node của KSCP có sequence 20 sau 18 và 19 (V17); không Assert thứ tự tuyệt đối.

### 6.2 Theo nhóm dự án [K bất biến, ? nguồn]
- Hàng = nhóm dự án (NHÓM I ... V, "Chưa xác định"). `Σ hàng = thẻ Còn lại` chính xác ở số thô.
- Nguồn dự án xem mục 8.

### 6.3 Theo hạn thanh toán [K]
Cho hồ sơ `open` có `rem`, `d = payment_deadline`, `k` = số tuần ISO (Thứ Hai đến Chủ Nhật) từ tuần của hôm nay đến tuần của `d`:

| Cột | Điều kiện | Nhãn |
|---|---|---|
| Quá hạn | `d` < hôm nay | "Quá hạn" |
| `week_0` | `d` ≥ hôm nay và `k` = 0 | "Tuần N (hiện tại)", cột W<N> |
| `week_1`, `week_2`, `week_3` | `k` = 1, 2, 3 | "Tuần N+k", cột W<N+k> |
| `later` | `k` ≥ 4 | "Sau tuần N+3", cột "Sau W<N+3>" |
| `none` | không có `d` | "Chưa có hạn" |

- Số cột tuần **cố định 4** (tuần hiện tại và 3 tuần sau), cộng "Sau W..." và hai cột đầu cuối. Ngày 09/12/2026 (thứ Tư, tuần 50): W50 đến W53; tuần 53 là 28/12/2026 đến 03/01/2027. Giải quyết V12.
- Mỗi cột = `Σ rem(h)`, số hồ sơ = `\|{h}\|`. Đã đối chiếu 7 cột với 748 dòng chi tiết, không lệch.
- Ba dòng tóm tắt: Quá hạn = cột "Quá hạn"; Chưa đến hạn = Σ `week_0..week_3` + `later`; Chưa có hạn = `none`. Σ 3 dòng = Còn lại **của nhóm open**.
- Chỉ nhóm `open`. Chọn thêm Lập hồ sơ thì biểu đồ này không đổi trong khi thẻ Quá hạn tăng (V15).

### 6.4 Theo nhóm thụ hưởng [K bất biến, ? quy tắc nhóm]
- Hàng = loại đối tượng (8 loại + "Chưa xác định"). `Σ hàng = thẻ Còn lại`; `Σ số hồ sơ = \|S\|`. Quy tắc phân loại đối tượng chưa rõ (V7).

## 7. Bất biến (đối chiếu màn hình với màn hình, đúng với mọi bộ lọc) [K]

| # | Bất biến |
|---|---|
| I1 | `Σ` Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn của các dòng bảng Theo dự án, Theo đối tượng, mọi biểu đồ (trừ hạn thanh toán, xem I3) **bằng thẻ tương ứng ở số thô**. Trên màn hình lệch tối đa 0,005 × số dòng |
| I2 | Số hồ sơ: `Σ` dòng của bảng Theo đối tượng, biểu đồ theo bước duyệt, theo nhóm thụ hưởng **= `\|S\|`**; bảng Theo dự án và biểu đồ theo nhóm dự án **≥ `\|S\|`** (hồ sơ nhiều dự án đếm nhiều dòng: 864 so với 748) |
| I3 | Biểu đồ hạn thanh toán: `Σ` cột = Còn lại của nhóm `open` trong S; `Σ` số hồ sơ = số hồ sơ nhóm `open` trong S. Với tập mặc định bằng thẻ |
| I4 | Danh sách chi tiết: số hồ sơ (bộ đếm "1-80 / N") = `\|S\|`; `Σ` Tổng, Duyệt, Đã TT, Còn lại = thẻ; `Σ` Tiền quá hạn = thẻ Quá hạn; số dòng `overdue_days` > 0 = số hồ sơ thẻ Quá hạn |
| I5 | Dòng Tổng cộng của hai bảng = các thẻ |
| I6 | Thẻ HS tại bước KT thanh toán = hàng nhóm payment ở biểu đồ theo bước duyệt |
| I7 | Mặc định (S chỉ gồm nhóm open): thẻ Quá hạn = dòng "Quá hạn" của biểu đồ hạn thanh toán |
| I8 | Các bảng khác (`department`, `line`) cũng khớp I1 và I2 nhưng chưa thấy hiển thị trên giao diện; chưa đưa vào test |
| I9 | Σ Còn lại các dòng bảng Theo dự án có cùng Nhóm dự án = hàng nhóm đó ở biểu đồ theo nhóm dự án (mục 8, test được phép). Tương tự bảng Theo đối tượng với biểu đồ theo nhóm thụ hưởng: suy ra từ I1, **chưa kiểm**, chỉ Ghi nhận |

## 8. Tab Theo dự án

Bảng `project`, mỗi dòng: Số hồ sơ, Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn; dòng Tổng cộng.

| Quy tắc | Mức |
|---|---|
| Khóa dòng = id `account.analytic.account`; tên dòng "[mã] tên" (mã = `code` của analytic). Dòng đặc biệt: "Nhiều dự án (chưa có tỷ lệ)" (khóa `multi`, theo từng nhóm) và "Chưa xác định" (khóa `none`) | [K] |
| Nhóm của dòng = `project_category_id` của `project.project` gắn analytic đó (ví dụ [DPMH.MD3] thuộc NHÓM I) | [K] (1 dự án) |
| Số hồ sơ của dòng = `\|{h ∈ S : analytic của dòng ∈ project_analytic_ids(h)}\|` | [K] với 3 dự án (4411: 3, 8730: 17, 7439: 3); **không đúng với 21/135 dòng** (xem dưới) |
| Tiền của dòng = tiền hồ sơ phân bổ cho dự án đó, **tổng mọi dòng (kể cả "nhiều dự án" và "chưa xác định") = thẻ chính xác** | [K] bất biến; [?] cách phân bổ |
| Dòng Tổng cộng = thẻ (I5) | [K] |

Dữ liệu chưa khớp công thức số hồ sơ:
- 21 trong 135 dòng lệch. Ví dụ [GVD4.TTN]: dashboard 18, union 17; [DA000042]: dashboard 2, union 4; dòng phòng ban như [1001110] Ban Tổng Giám Đốc: dashboard 1, union 0 (dashboard có dòng cho analytic không phải dự án).
- Hồ sơ 77,8 triệu có 135 dự án trong `project_analytic_ids`; dòng dự án 4411 của dashboard là 13.022.600.720, trong khi tổng tiền 3 hồ sơ chứa nó là 13.100.230.720 (chênh 77.630.000), nên hồ sơ nhiều dự án **được chia theo tỷ lệ ở mức dòng chi tiết** (không đọc được từ `analytic_distribution` của hồ sơ). Tỷ lệ này chưa xác định (V2, V3).
- **Test được phép**: I1, I2, I5; cấu trúc dòng/cột; Nhóm của dòng; Σ nhóm = hàng biểu đồ theo nhóm dự án. **Chờ BA**: số hồ sơ và tiền từng dòng, bộ lọc Dự án và Nhóm dự án.

Tìm kiếm trong bảng [?]: chưa kiểm cách tìm (tên, mã, không phân biệt hoa thường?).

## 9. Tab Theo đối tượng thụ hưởng

| Quy tắc | Mức |
|---|---|
| Dòng = đối tượng thụ hưởng (`partner_id`); hồ sơ không có đối tượng nằm ở "Chưa xác định" | [K] (6 hồ sơ ngày 09/12 ở loại "Chưa xác định") |
| Số hồ sơ dòng = `\|{h ∈ S : partner_id = dòng}\|`; `Σ` dòng = `\|S\|` | [K] (I2) |
| Tiền dòng = `Σ VND(...)` của hồ sơ đối tượng đó; Còn lại, Quá hạn theo mục 4 | [K] |
| Cột Nhóm thụ hưởng của dòng = loại đối tượng | [?] (V7) |

## 10. Danh sách chi tiết hồ sơ

Hàm `get_detail_rows(filters, sort, offset, limit, search)`; giao diện gọi `{field: "overdue_days", descending: true}`, trang 80 dòng. Máy chủ giới hạn **tối đa 500 dòng mỗi lần gọi** dù yêu cầu 1000. `total_count = |S|` [K].

| Cột | Công thức | Mức |
|---|---|---|
| Mã, Tên | `name`, mô tả của hồ sơ | [K] |
| Ưu tiên | `priority` low, medium → "Bình thường"; high → "Cao"; urgent → "Khẩn cấp" | [K] |
| Bước duyệt | tên nhóm bước chứa hồ sơ | [K] |
| Phòng ban, Đối tượng, Loại đối tượng, Dự án, Nhóm dự án | từ hồ sơ; Dự án hiện **một chuỗi** (hồ sơ nhiều dự án hiện thế nào chưa kiểm) | [K] cấu trúc; [?] nhiều dự án |
| Tổng, Duyệt, Đã TT | VND(giá trị hồ sơ); hồ sơ ngoại tệ hiện nguyên tệ + mã tiền tệ ("357.916,00 USD") | [K] |
| Còn lại | `rem(h)`; nhóm closed, excluded hiện "—" (giá trị cũ ở `closed_residual`) | [K] |
| Hạn TT | `payment_deadline`; hiển thị cả với hồ sơ đóng | [K] |
| Ngày quá hạn | `hôm nay − payment_deadline` (ngày) nếu `od(h)`; ngược lại "—" | [K] (748 dòng, 0 lệch) |
| Tiền quá hạn | `rem(h)` nếu `od(h)`, ngược lại 0 ("—") | [K] |
| Nhãn dưới Ngày quá hạn | `od` sai: không nhãn; 1 đến 30 ngày: "Cần thanh toán"; từ 33 ngày: "Cảnh báo"; **31 và 32 ngày chưa có dữ liệu** | [K] một phần, ngưỡng [?] (V6) |
| Tạm hoãn | `is_payment_hold` | [K] |

- Sắp xếp mặc định: Ngày quá hạn giảm dần. Chuyển trang: dòng đầu trang n+1 = dòng thứ `80n + 1` của thứ tự sắp xếp.
- Tìm kiếm (`search`): cột nào được tìm chưa kiểm [?].
- Xuất Excel: chưa kiểm (V9).

## 11. Công thức → case kiểm

Mỗi công thức có **hai tầng kiểm**: (a) **dữ liệu**: số trên màn hình bằng công thức tính từ `U` (RPC chỉ đọc); (b) **bất biến**: các số trên màn hình khớp nhau (mục 7), không cần RPC. Case dùng (b) trước, vì không phụ thuộc cách hiểu nghiệp vụ.

| Công thức | Tầng (a) | Tầng (b) | Case v3 |
|---|---|---|---|
| Mục 2 (bộ lọc) | số hồ sơ = `search_count` trên `U` | chip "Đang lọc" khớp giá trị chọn; lọc bằng cột "Quá hạn": Còn lại = Quá hạn | TC-01, TC-04, TC-05, TC-08, TC-11 |
| Mục 4 (scope) | `expected()` theo bảng scope | Còn lại/Quá hạn của closed, excluded = "—"; draft theo hành vi | TC-07, TC-17 |
| Mục 5 (6 thẻ) | `Σ` theo công thức | % dòng phụ = tỷ lệ các thẻ | TC-02, TC-06 |
| Mục 6.1 | `Σ rem` theo nhóm | Σ hàng = Còn lại; hàng payment = thẻ HS KT TT (I6) | TC-16, TC-17 |
| Mục 6.3 (hạn thanh toán) | bucket tính từ `payment_deadline` (bảng 6.3) | Σ cột = Còn lại open; Σ 3 dòng tóm tắt = cột; I7 | TC-08, TC-16 |
| Mục 6.2, 6.4, 8, 9 (bảng/biểu đồ nhóm) | số hồ sơ, tiền một dòng ở bảng Theo đối tượng; Nhóm của một dòng dự án | I1, I2, I5, I9 | TC-03, TC-09, TC-10, TC-16 |
| Mục 10 (chi tiết) | từng cột theo công thức (Đề nghị, Duyệt, Đã TT, Còn lại, Hạn TT, Bước duyệt, ưu tiên, Ngày quá hạn, Tiền quá hạn, nhãn) | I4; phân trang; sắp xếp | TC-07, TC-12, TC-19 |
| Mục 3 (ngoại tệ) | cận min/max tỷ giá | hiển thị nguyên tệ + mã | TC-14, TC-02, TC-12 |
| Cấu hình (scenarios.md 2A) | CF-01 đến CF-06 | không | TC-18 |
| Quy tắc BA trên hồ sơ cụ thể (đã TT đủ chưa đóng, Còn lại ≤ 0 quá hạn, tạm ứng) | hồ sơ dò từ `U` có trong danh sách | không | TC-19 |

Ví dụ minh họa tầng (a) cho thẻ Quá hạn (mặc định), pseudo-code:

```
today = report_date  # dòng "Ngày báo cáo" trên màn hình (múi giờ người dùng)
S = union[active, company, group_node_id in nodes(step_chọn) or (none in step and node rỗng)]
O = [h for h in S if scope(h) in ("open","draft") and h.payment_deadline and h.payment_deadline < today]
expected_overdue_count = len(O)
expected_overdue_amount = sum(VND(h.residual_amount) for h in O)   # USD: kiểm theo cận tỷ giá
```

## 12. Chưa rõ, không đưa vào Assert

| # | Điểm chưa rõ | Hiện xử lý |
|---|---|---|
| V2, V3 | Nguồn và tỷ lệ phân bổ dự án (mục 8): 21/135 dòng lệch số hồ sơ; hồ sơ nhiều dự án chia theo tỷ lệ chưa rõ | Chỉ kiểm bất biến |
| V5 | Quy tắc tỷ giá hồ sơ USD (mục 3) | Cận min/max |
| V6 | Ngưỡng "Cảnh báo": 31 hay 33 ngày | Ghi nhận; Assert 1 đến 30 ngày "Cần thanh toán", ≥ 33 ngày "Cảnh báo" |
| V7 | Quy tắc chia Nhóm thụ hưởng | Không Assert |
| V13, V14 | Nhãn scope draft và excluded khác hành vi | Assert theo hành vi, đánh dấu [?] |
| V15 | Thẻ Quá hạn có draft, biểu đồ hạn thanh toán không | Assert theo bảng mục 4, Ghi nhận chênh lệch |
| Mới | Hồ sơ không thuộc nhóm nào ("none"): chưa có dữ liệu để thử cách tính Còn lại/Quá hạn (`scope` không xác định) | Chỉ kiểm bằng TC-18 CF-02; `expected()` tạm tính như `open` |
| Mới | Mẫu số bằng 0 (Tổng, Duyệt = 0) ở dòng phụ %; số tiền nhỏ hơn 0,005 tỷ hiển thị "0,00" hay "—" | Ghi nhận khi gặp |
| Mới | Dashboard có thêm bảng `department` (117 dòng) và `line` (10 dòng, ví dụ "Đầu tư: Xây lắp") chưa thấy ở giao diện | Hỏi dev có dùng không |
