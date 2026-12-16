# Scenario kiểm thử v5: Dashboard hồ sơ thanh toán (task 14941)

- Tài liệu nguồn: "Luồng nghiệp vụ Dashboard hồ sơ thanh toán.md" (BA, đối chiếu 09/12/2026) và kiểm chứng trên hotfix.cc1.vn ngày 09/12/2026 (đọc màn hình và RPC chỉ đọc, không sửa dữ liệu).
- Dữ liệu nguồn của dashboard: `approval.request.union` (id > 0 = `hr.expense.sheet`, id < 0 = `employee.advance`). Nhóm bước: `payment.dossier.step.group`.
- File test: tests/payment_dossier_dashboard/test_payment_dossier_dashboard.py (đã viết, chưa chạy live)
- Đặc tả công thức: tests/payment_dossier_dashboard/dac_ta_logic.md (gọi tắt ĐT)
- Trạng thái: **Nháp v5**, chờ BA chốt các vấn đề ở mục 5. Công thức và bất biến từng phần nằm ở ĐT; ký hiệu `S`, `rem(h)`, `od(h)` theo ĐT mục 1.
- v5 (đối chiếu lại với ĐT): Còn lại, Quá hạn viết theo `rem(h)`, `od(h)` ở mục 1, quy ước chung, TC-02; TC-08 thêm I7 và lọc bằng cột "Quá hạn" của biểu đồ (ĐT mục 2); TC-09 thêm Σ dòng theo nhóm = biểu đồ theo nhóm dự án và Nhóm của dòng = `project_category_id` (ĐT mục 8, "test được phép"); TC-10 ghi nhận Σ dòng theo nhóm thụ hưởng; TC-12 thêm I4 đủ 4 cột tiền và đối chiếu từng dòng (Đề nghị, Duyệt, Đã TT, Còn lại, Hạn TT, Bước duyệt) theo ĐT mục 10; hồ sơ chưa có node tạm tính như `open` (ĐT mục 12).
- v4 thay v3: (1) cho v3 khớp với kết luận mới của ĐT (TC-08 assert từng cột tuần, TC-12 assert nhãn ngày quá hạn, Tiền quá hạn, nhãn ưu tiên, I4; hàng closed/excluded ở biểu đồ bước duyệt hiện "—"; hôm nay lấy từ dòng Ngày báo cáo; bỏ đối chiếu số hồ sơ dự án với Danh sách; tìm kiếm trong 2 bảng chỉ assert dòng đã chọn); (2) TC-18 chỉ chặn bộ test khi vi phạm CF-01; kỳ vọng chỉ tính từ union, không từ service của dashboard; (3) bổ sung chip ×, nút Mặc định, ô tìm, Bỏ chọn hết của ô Bước duyệt, Ưu tiên Khẩn cấp, TC-03 chạy thêm với bộ lọc, I4 ở TC-05, biểu đồ theo trạng thái ở TC-10, case mới TC-19 (quy tắc BA trên hồ sơ cụ thể); (4) thêm V18 (bộ lọc công ty), V19 (DOM chưa xác minh).

Cách đọc:
- Mỗi case có **trạng thái auto test**: `SẴN SÀNG` (viết test được ngay), `MỘT PHẦN` (chỉ viết phần đã nêu), `CHỜ` (chưa viết, đang chờ điều kiện ở mục 5).
- Trong mỗi case, **Assert** = sai thì fail; **Ghi nhận** = ghi vào kết quả, không fail; **Chờ BA** = chưa đưa vào test.
- "Đã thử tay" = đã chạy đúng bước đó trên hotfix ngày 09/12/2026 và thấy kết quả như mô tả.

## 1. Kết quả kiểm chứng (đã điền)

| Hạng mục | Thực tế trên hotfix |
|---|---|
| Menu mở dashboard | **Phê duyệt > Dashboard** (menu 2386, con của menu gốc 193). Action 4704 "Payment Dossier Dashboard", loại `ir.actions.client`. Menu giới hạn nhóm "Payment Dossier Dashboard / User" (id 483) |
| Locator | Bảng tổng hợp và danh sách dùng class `o_payment_dossier_table` (trong `o_payment_dossier_scroll`) |
| Tiêu đề | Hiển thị chữ hoa "BẢNG TỔNG HỢP TÌNH TRẠNG HỒ SƠ THANH TOÁN"; so sánh không phân biệt hoa thường |
| Tên tab | Tổng quan / Theo dự án / Theo đối tượng thụ hưởng / Danh sách chi tiết hồ sơ |
| Trường union | Đủ 15 trường BA liệt kê. `total_amount`, `approved_amount` float; `paid_amount`, `residual_amount` monetary; `project_analytic_ids` many2many **không lưu** (nhãn "Business Plan"). Có thêm `date`, `sheet_id`, `advance_id`, `payment_state`, `x_workflow_state` |
| `priority` | low, medium, high, urgent. Giao diện: Bình thường = low + medium, Cao = high, Khẩn cấp = urgent |
| Nhóm bước | 9 nhóm theo `sequence`. Trường mặc định: `is_default_selected`; quan hệ `group_node_ids`; có thêm `is_selectable`, `scope`, `is_payment_step`. 6 nhóm mặc định id 2-7. Nhóm thanh toán: id 7 (`is_payment_step = True`). Đóng hồ sơ: id 8 (node 10) |
| Ô Bước duyệt mặc định | "Đã chọn 6"; Áp dụng mờ; dòng "Đang lọc: không, đang dùng các bước duyệt mặc định." |
| Định dạng số | Thẻ: 2 số lẻ, "." ngăn nghìn, "," thập phân, hậu tố " tỷ" (5.978,14). Giá trị 0 = "—". Danh sách: VND số nguyên (1.028.779.802); USD 2 số lẻ + mã tiền tệ (357.916,00 USD) |
| Tiền quá hạn | = Σ `rem(h)` của hồ sơ `od(h)`: Hạn TT < hôm nay **và** nhóm scope `draft`/`open` (ĐT mục 1). Mặc định: VND 2.810,88 + USD 9,29 = 2.820,17 tỷ, khớp thẻ |
| Tỷ giá | `res.currency.rate` USD: 05/11/2025 = 25.950, 01/07/2026 = 26.500 (giá trị này nằm ở `inverse_company_rate`). Dashboard quy hồ sơ USD 102APR26100814 theo 25.950. Chưa xác định nguồn tỷ giá (mục 5, V5) |
| Bộ lọc | Phải bấm Áp dụng (Bước duyệt, Tạm hoãn đã xác nhận). Chip "Đang lọc" dạng `<Bộ lọc>: <giá trị>` có nút ×; nhiều giá trị nối bằng dấu phẩy. Ô nhiều giá trị: có ô tìm, Chọn tất cả, Bỏ chọn; hiện "Đã chọn N" |
| Thông báo phân quyền | Chưa kiểm |

Số liệu quan sát ngày 09/12/2026, bộ lọc mặc định (chỉ minh họa, không dùng làm kỳ vọng): 748 hồ sơ; Tổng 5.978,14; Duyệt 5.971,53; Đã TT 2.533,57; Còn lại 3.425,71; HS tại bước KT thanh toán 459 hồ sơ, 2.692,73; Quá hạn 527 hồ sơ, 2.820,17 (tỷ). Có 1 hồ sơ USD (357.916 USD), 1 hồ sơ tạm hoãn, 4 hồ sơ chưa có hạn, 13 hồ sơ hạn đúng hôm nay, 6 hồ sơ không có đối tượng.

## 2. Master data

Các case chỉ đọc, không tạo hồ sơ mới trong đợt 1. Bản ghi dùng làm dữ liệu lọc được dò lúc chạy (fixture `scope="session"`, hàm `find_*` trong `testing/master_data.py`), ghim được bằng biến `ODOO_TEST_*` trong `common.env`. Không tìm được thì raise `MasterDataError` nêu điều kiện đã lọc. "Tập mặc định" định nghĩa ở mục 4.

| Biến ghim | Model | Điều kiện chọn lúc chạy | Dùng ở | Ghi chú |
|---|---|---|---|---|
| `ODOO_TEST_DOSSIER_DEPARTMENT` | `hr.department` | Có ≥ 2 hồ sơ trong tập mặc định; gõ nguyên tên vào ô tìm của bộ lọc ra đúng 1 dòng | TC-04, TC-05 | Ví dụ ngày 09/12: PHÒNG CHỌN THẦU (99 hồ sơ). Lưu ý có phòng "PHÒNG CUNG ỨNG VÀ CHỌN THẦU", không gõ chung "CHỌN THẦU" |
| `ODOO_TEST_DOSSIER_PARTNER` | `res.partner` | Có ≥ 2 hồ sơ trong tập mặc định; tên gõ vào ô tìm ra đúng 1 dòng | TC-04, TC-10 | |
| `ODOO_TEST_DOSSIER_HOLD` | union | `is_payment_hold = True` và **nằm trong tập mặc định** | TC-11 | Ví dụ: 102APR26011064 (hiện là hồ sơ duy nhất) |
| `ODOO_TEST_DOSSIER_CLOSED` | union | Thuộc nhóm bước Đóng hồ sơ và **Đã TT < Duyệt** (để thử việc ép Còn lại về 0) | TC-07 | Ví dụ: 102APR26110523 (Duyệt 510.000.000, Đã TT 340.000.000). Nhóm này có hàng nghìn hồ sơ |
| `ODOO_TEST_DOSSIER_USD` | union | `currency_id` = USD và **nằm trong tập mặc định** | TC-04, TC-12, TC-14 | Ví dụ: 102APR26100814, ưu tiên Cao: TC-04 dùng hồ sơ này để thử phần ngoại tệ khi lọc Ưu tiên = Cao; TC-12 thử hiển thị nguyên tệ; TC-14 thử tỷ giá. Điều kiện "đã có bút toán công nợ" chưa kiểm tra được (V5) |
| `ODOO_TEST_DOSSIER_PROJECT` | analytic / dự án | **Chưa dùng được**: dashboard lấy dự án từ nguồn khác union (V2) | TC-04, TC-09 | Chờ BA |
| `ODOO_TEST_DOSSIER_MULTI_PROJECT` | union | **Chưa dùng được** (V2, V3) | TC-09 | Chờ BA |

Dò lúc chạy, không cần ghim: hồ sơ không có đối tượng, hồ sơ chưa có hạn thanh toán, hồ sơ hạn đúng hôm nay (nếu có thì kiểm, không có thì bỏ qua phần đó).

Kỳ vọng số liệu luôn tính lại bằng RPC ngay trước khi đọc màn hình (dữ liệu thay đổi hằng ngày). Các số ở mục 1 chỉ là ví dụ.

## 2A. Quy tắc cấu hình nhóm bước (menu Phê duyệt > Cấu hình > Nhóm bước của Dashboard)

Nguồn: màn hình cấu hình (model `payment.dossier.step.group`, 9 dòng), mô tả trường do hệ thống hiển thị, RPC chỉ đọc và thử trên dashboard ngày 09/12/2026. Mục đích: nêu cấu hình thế nào là đúng quy trình và logic, và dashboard phải hiển thị gì với từng loại cấu hình. Không sửa cấu hình để thử.

### A. Ý nghĩa các trường cấu hình

| Trường (nhãn giao diện) | Mô tả của hệ thống |
|---|---|
| Scope | Draft: status table only / Open: counted in every KPI / Closed: not counted in Remaining / Excluded from every total |
| Payment Step | Hồ sơ của nhóm này đi vào KPI "HS tại bước Kế toán thanh toán" |
| Selectable (Cho phép chọn) | Người dùng chọn được nhóm này ở ô Bước duyệt và ở bảng trạng thái. Hồ sơ của nhóm không cho chọn chỉ hiện ở bảng trạng thái |
| Selected by Default (Chọn mặc định) | Ô Bước duyệt tick sẵn nhóm này khi mở dashboard |
| Workflow Group Nodes | Các node `workflow.group.node` thuộc nhóm. Hồ sơ thuộc nhóm theo `group_node_id` |
| Sequence | Thứ tự hiển thị ở ô Bước duyệt và biểu đồ theo bước duyệt |

### B. Cấu hình hiện tại (đọc ngày 09/12/2026, công ty CC1)

| Id | Nhóm | Scope | Payment | Selectable | Mặc định | Số node | Số hồ sơ |
|---|---|---|---|---|---|---|---|
| 1 | Lập hồ sơ | draft | Không | Có | Không | 1 | 329 |
| 2 | CV/TP QLDA | open | Không | Có | Có | 17 | 106 |
| 3 | KSCP | open | Không | Có | Có | 1 | 7 |
| 4 | CV Kế toán | open | Không | Có | Có | 1 | 119 |
| 5 | Kế toán trưởng | open | Không | Có | Có | 1 | 52 |
| 6 | P.Tổng TC / Ban TGĐ | open | Không | Có | Có | 3 | 5 |
| 7 | KT Thanh toán | open | **Có** | Có | Có | 1 | 459 |
| 8 | Đóng hồ sơ | closed | Không | Có | Không | 1 | 7.253 |
| 9 | Lưu trữ | excluded | Không | Có | Không | 1 | 944 |

Tổng 27 node, 9.274 hồ sơ active. Sequence node: Lập hồ sơ 0; các node duyệt 1-24 (KT Thanh Toán = 24); Đóng hồ sơ 25; Lưu trữ 26. DB chỉ có khóa ngoại, không có ràng buộc duy nhất hay kiểm tra nào khác trên model này (chưa biết có ràng buộc Python hay không).

### C. Quy tắc cấu hình

"Bắt buộc" = sai thì kỳ vọng của mọi case không còn đúng, TC-18 fail và chặn cả bộ test. "Khuyến nghị" = chỉ ghi nhận.

| Mã | Quy tắc | Vì sao | Hiện trạng | Loại |
|---|---|---|---|---|
| CF-01 | Mỗi node thuộc đúng 1 nhóm bước | Node không thuộc nhóm nào thì hồ sơ ở node đó không hiện ở lựa chọn nào của ô Bước duyệt. Node thuộc 2 nhóm thì có thể đếm 2 lần ở biểu đồ theo bước duyệt (suy luận, chưa thử) | 27 node, 0 mồ côi, 0 trùng | Bắt buộc |
| CF-02 | Mọi hồ sơ active có `group_node_id` thuộc một nhóm; Σ số hồ sơ các nhóm = số hồ sơ union active của công ty | Bước Chọn tất cả phải ra đủ hồ sơ | 9.274 = 9.274, 0 hồ sơ ngoài nhóm | Bắt buộc |
| CF-03 | Giai đoạn theo thứ tự node: nhóm `draft` chứa node có sequence nhỏ nhất (Lập hồ sơ), nhóm `open` chứa các node duyệt, nhóm `closed` chứa node Đóng hồ sơ, nhóm `excluded` chứa node Lưu trữ. Không trộn node khác giai đoạn trong cùng nhóm: sequence của mọi node draft < open < closed < excluded | Hồ sơ đã đóng bắt buộc Còn lại = 0 và không quá hạn (BA). Đặt node Đóng hồ sơ vào nhóm `open` thì Còn lại của hồ sơ đã đóng bị cộng vào KPI (ngày 09/12 union còn 347 hồ sơ đóng có Còn lại > 0, Σ 1.000,44 tỷ VND) | draft 0; open 1-24; closed 25; excluded 26 | Bắt buộc |
| CF-04 | Có ít nhất 1 nhóm `is_payment_step`; mọi nhóm payment có scope `open`; nhóm payment chứa node thanh toán (KT Thanh Toán). Khuyến nghị đúng 1 nhóm payment | Thẻ "HS tại bước Kế toán thanh toán" = Σ Còn lại của hồ sơ thuộc nhóm payment. Không có nhóm payment, hoặc nhóm payment thuộc `closed`/`excluded` thì thẻ luôn "—". Nhiều nhóm payment thì thẻ cộng gộp (suy luận, chưa thử) | 1 nhóm (id 7, open), 459 hồ sơ = thẻ 459 hồ sơ | Bắt buộc |
| CF-05 | `is_default_selected` chỉ bật cho nhóm `is_selectable`; có ít nhất 1 nhóm mặc định | Mặc định mà không cho chọn thì người dùng không bỏ được | 6 nhóm mặc định đều selectable | Bắt buộc |
| CF-06 | Thứ tự `sequence` của nhóm theo scope: draft < open < closed < excluded | Ô Bước duyệt và biểu đồ xếp theo sequence phải theo thứ tự quy trình | 10, 20, ..., 90 | Bắt buộc |
| CF-07 | Nhóm mặc định chính là các nhóm scope `open`; không tick mặc định nhóm draft, closed, excluded | Dashboard mở ra phải cho KPI "đang xử lý". Nhóm closed và excluded luôn ra Còn lại, Quá hạn "—"; nhóm draft làm thẻ Quá hạn khác biểu đồ hạn thanh toán (V15) | 6/6 nhóm open là mặc định; 3 nhóm còn lại không | Khuyến nghị |
| CF-08 | Mỗi nhóm có ít nhất 1 node | Nhóm rỗng vẫn hiện ở ô Bước duyệt nhưng luôn không có hồ sơ | Đủ | Khuyến nghị |
| CF-09 | Trong các nhóm `open`, node có sequence nhỏ hơn thì nhóm có `sequence` nhỏ hơn | Thứ tự hiển thị đúng thứ tự duyệt | **Lệch**: KSCP (node 20) có sequence nhóm 30, đứng trước CV Kế toán (node 18, nhóm 40) và Kế toán trưởng (node 19, nhóm 50) (V17) | Khuyến nghị |
| CF-10 | Nhóm không `is_selectable` chỉ hiện ở bảng trạng thái, không có trong ô Bước duyệt | Mô tả trường Selectable | Chưa có dữ liệu thử (cả 9 nhóm đều selectable); chưa kiểm | Chưa kiểm |

### D. Hành vi dashboard theo scope

"Tính" = hồ sơ của nhóm đó được cộng vào chỉ tiêu khi nhóm được chọn ở ô Bước duyệt. Cột "Quan sát" là kết quả thử trên dashboard ngày 09/12/2026.

| Chỉ tiêu | open | draft | closed | excluded |
|---|---|---|---|---|
| Số hồ sơ, Tổng, Duyệt | Tính | Tính (quan sát) | Tính | Tính (quan sát) |
| Đã TT | Tính | Tính (union còn −5.554.320 VND, hiện "—") | Tính | Tính (union = 0) |
| Còn lại | Tính | Tính (quan sát) | 0, hiện "—" | 0, hiện "—" |
| Quá hạn (thẻ) | Tính | Tính (quan sát) | 0 | 0 |
| HS tại bước KT thanh toán | Chỉ nhóm payment | "—", 0 hồ sơ | "—", 0 hồ sơ | "—", 0 hồ sơ |
| Biểu đồ theo hạn thanh toán | Tính | **Không** (quan sát) | Không | Không |
| Biểu đồ theo bước duyệt, nhóm dự án, nhóm thụ hưởng (Còn lại) | Tính | Tính | "—" | "—" |
| Khớp với nhãn Scope | Có | **Không**: nhãn "status table only" (V13) | Có | **Không**: nhãn "Excluded from every total" (V14) |

Số liệu đã thử:
- Lập hồ sơ riêng: 329 hồ sơ; Tổng 1.104,29; Duyệt 1.104,29; Đã TT "—"; Còn lại 1.102,32; HS KT thanh toán "—", 0 hồ sơ; Quá hạn 882,56 tỷ, 277 hồ sơ; biểu đồ hạn thanh toán "—", 0 hồ sơ.
- Lưu trữ riêng: 944 hồ sơ; Tổng 927,11; Duyệt 927,11; Đã TT, Còn lại, HS KT thanh toán, Quá hạn đều "—"; mọi biểu đồ "—".
- Chọn tất cả (9 bước): 9.274 hồ sơ (= 748 + 329 + 7.253 + 944); Tổng 27.099,22; Duyệt 27.082,99; Đã TT 20.460,89; Còn lại 4.528,03 (= 3.425,71 + 1.102,32); HS KT thanh toán 2.692,73, 459 hồ sơ; Quá hạn 3.702,72, 804 hồ sơ (= 527 + 277); biểu đồ hạn thanh toán vẫn 2.820,17 (527 hồ sơ) + 605,33 (217) + 0,21 (4).

Quy tắc kỳ vọng rút ra (dùng ở `expected()`): mọi quy tắc đọc `scope`, `is_payment_step` của nhóm lúc chạy, không cứng id hay tên nhóm.

## 3. Danh sách test case và độ sẵn sàng

> **Đánh số**: mã case đổi từ PD-xx sang TC-xx. TC-01 đến TC-14 giữ số cũ; PD-15 (phân quyền) đã bỏ; PD-20 (hồ sơ ngoại tệ không công nợ) thành TC-15; PD-16 đến PD-19 thành TC-16 đến TC-19.

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên | Auto test | Đã thử tay | Lý do / phần chờ |
|---|---|---|---|---|---|---|---|
| TC-01 | `test_dashboard_default_layout` | Bố cục và bộ lọc mặc định | Luồng chính | Cao | SẴN SÀNG | Có | Số lựa chọn Nhóm dự án (7) và Nhóm thụ hưởng (8) lấy theo BA, chưa mở dropdown để kiểm: ghi nhận trước |
| TC-02 | `test_kpi_cards_match_union` | Thẻ KPI khớp union, bộ lọc mặc định | Công thức | Cao | SẴN SÀNG | Có (RPC) | Phần ngoại tệ so theo cận tỷ giá (V5) |
| TC-03 | `test_kpi_equal_summary_totals` | Thẻ KPI = dòng Tổng cộng 2 tab; Σ dòng = Tổng cộng | Công thức | Cao | SẴN SÀNG | Có | Chạy 2 lượt: mặc định và lọc Phòng ban |
| TC-04 | `test_single_filters_match_union` | Lọc từng bộ lọc một giá trị | Bộ lọc | Cao | MỘT PHẦN | Phòng ban, Ưu tiên | Chỉ Phòng ban, Đối tượng thụ hưởng, Ưu tiên (Cao, Khẩn cấp). Dự án, Nhóm dự án, Nhóm thụ hưởng chờ V2, V7. Đối tượng thụ hưởng, Khẩn cấp chưa thử tay |
| TC-05 | `test_combined_filters_and_reset` | AND giữa bộ lọc, OR trong bộ lọc, Đặt lại | Bộ lọc | Cao | SẴN SÀNG | Có | Quy tắc đã xác nhận; thêm chip × và bộ đếm Danh sách (I4) |
| TC-06 | `test_payment_step_only` | Chỉ chọn bước KT Thanh toán | Bộ lọc | TB | SẴN SÀNG | Một phần | Bước 3 đã thử tay; bước 1 chưa |
| TC-07 | `test_closed_step_has_no_residual` | Bước Đóng hồ sơ | Trạng thái | TB | SẴN SÀNG | Có | Assert theo thực tế; BA cần xác nhận quy tắc Quá hạn (V4) |
| TC-08 | `test_overdue_and_deadline_buckets` | Thẻ Quá hạn, biểu đồ hạn thanh toán | Công thức | Cao | SẴN SÀNG | Có | Assert từng cột theo ĐT 6.3 (V12 đã rõ) |
| TC-09 | `test_project_tab_rows` | Tab Theo dự án | Công thức | TB | MỘT PHẦN | Đọc bảng | Chỉ cấu trúc bảng, dòng đặc biệt, Σ dòng, biểu đồ. Dòng từng dự án chờ V2, V3 |
| TC-10 | `test_beneficiary_tab_rows` | Tab Theo đối tượng thụ hưởng | Công thức | TB | SẴN SÀNG | Đọc bảng | Cột Nhóm thụ hưởng không assert (V7); thêm biểu đồ theo trạng thái |
| TC-11 | `test_payment_hold_filter` | Lọc Tạm hoãn Có / Không / Tất cả | Bộ lọc | TB | SẴN SÀNG | Có, Tất cả | "Không" chưa thử tay |
| TC-12 | `test_detail_list_search_paging_sort` | Danh sách chi tiết | Luồng chính | TB | SẴN SÀNG | Có | Assert nhãn 1-30 / ≥ 33 ngày, Tiền quá hạn, nhãn ưu tiên, I4; 31-32 ngày ghi nhận (V6) |
| TC-13 | `test_detail_list_export_excel` | Xuất Excel | Luồng phụ | Thấp | SẴN SÀNG | Có (RPC) | Tải file .xlsx và đọc bằng openpyxl; lưu vào `results/export/` |
| TC-14 | `test_foreign_currency_with_debt` | Hồ sơ ngoại tệ CÓ công nợ (bút toán posted) | Công thức | TB | SẴN SÀNG | Có (RPC) | Chưa có hóa đơn posted loại nhập tay / hệ thống để phủ |
| TC-15 | `test_foreign_currency_without_debt`, `test_foreign_advance_kpi_cards` | Hồ sơ ngoại tệ KHÔNG công nợ (tạm ứng, không hóa đơn, hóa đơn Nháp) và thẻ KPI tạm ứng USD | Công thức | TB | SẴN SÀNG | Có (RPC) | Thẻ / cột Đã thanh toán của tạm ứng USD đang lệch (lỗi dashboard, test đỏ) |
| TC-16 | `test_overview_charts_sum_to_residual` | Biểu đồ tab Tổng quan cộng ra Còn lại | Công thức | TB | SẴN SÀNG | Có | Biểu đồ hạn thanh toán chỉ cộng nhóm open (V15); phần Quá hạn (cam) ghi nhận đến khi đọc được trên DOM |
| TC-17 | `test_step_scope_behavior` | Chọn bước theo scope: Lập hồ sơ, Lưu trữ, Chọn tất cả | Bộ lọc | Cao | MỘT PHẦN | Có | Assert tính cộng dồn và phần không tranh cãi; số của nhóm draft, excluded chỉ ghi nhận (V13, V14, V15); thêm nút Mặc định, ô tìm, Bỏ chọn hết |
| TC-18 | `test_step_group_config_rules` | Cấu hình nhóm bước đúng quy tắc CF-01 đến CF-09 | Cấu hình | Cao | SẴN SÀNG | Có (RPC) | Chạy đầu tiên. Chỉ CF-01 (hoặc không đọc được cấu hình) mới chặn các case khác |
| TC-19 | `test_business_rule_dossiers_in_list` | Quy tắc BA kiểm trên hồ sơ cụ thể | Công thức | TB | SẴN SÀNG | Không | Case mới: hồ sơ đã TT đủ chưa đóng, hồ sơ Còn lại ≤ 0 đã quá hạn, hồ sơ tạm ứng |

Ngoài phạm vi (cần tạo hoặc sửa dữ liệu thật, xem V8): hồ sơ USD chưa có công nợ trước/sau 01/07/2026, hồ sơ USD thanh toán một phần, bật/tắt tạm hoãn rồi tải lại.

## 4. Chi tiết từng case

### Quy ước chung

- **Mở dashboard**: `open_menu(ui, "Phê duyệt", "Dashboard")`. Đợi đến khi dòng "Cập nhật" có giờ và 6 thẻ có số.
- **Đợi tải**: sau khi mở tab Danh sách chi tiết, danh sách có thể hiện "Không tìm thấy hồ sơ." trong 1-3 giây trước khi có dữ liệu. Không kết luận danh sách trống cho tới khi bộ đếm ("1-80 / N") xuất hiện hoặc đã chờ hết thời gian. Sau Áp dụng, đợi dòng "Cập nhật" đổi (khoảng 3-4 giây).
- **Đổi bộ lọc**: chọn giá trị, bấm Áp dụng. Với bộ lọc nhiều giá trị, bấm ra ngoài để đóng dropdown. Cuối mỗi case bấm Đặt lại.
- **Tập mặc định** = union có `active = True`, `company_id` = công ty đang chọn, và (`group_node_id` thuộc `group_node_ids` của các nhóm bước có `is_default_selected = True` (đọc lúc chạy) **hoặc hồ sơ chưa có node**: dashboard gửi thêm bước "none" khi dùng mặc định; hiện 0 hồ sơ như vậy). Công thức đầy đủ từng phần: ĐT. Hồ sơ chưa có node: ĐT mục 12 chưa rõ `scope`, test tạm tính như `open` (hiện 0 hồ sơ).
- **Hôm nay** = ngày ở dòng "Ngày báo cáo" trên màn hình (dashboard tính theo múi giờ người dùng, UTC+7), không tự tính lúc chạy: tránh lệch ngày khi chạy qua nửa đêm. Khác ngày theo `ODOO_TIMEZONE` thì ghi nhận.
- **Hàm kỳ vọng** `expected(S)`: đọc union của `S` (`search_read`), trả về `|S|` và `Σ VND(total_amount)`, `Σ VND(approved_amount)`, `Σ VND(paid_amount)`, `Σ rem(h)` (Còn lại), `Σ rem(h)` và số hồ sơ với `od(h)` (Quá hạn), phần nhóm `is_payment_step`, phần nhóm `open` theo từng cột hạn thanh toán (ĐT mục 4, 5, 6.3).
  - Số hồ sơ: so chính xác.
  - Phần VND: so chính xác theo cùng số chữ số, sai số ±0,01 tỷ.
  - Phần ngoại tệ (Đề nghị, Duyệt, Còn lại, Quá hạn): giá trị dashboard trừ phần VND phải nằm giữa `Σ nguyên tệ × min(inverse_company_rate)` và `× max(...)` của `res.currency.rate`. Riêng **Đã TT** ngoại tệ theo bút toán thanh toán nên không áp cận, chỉ assert ≥ 0. Không có hồ sơ ngoại tệ thì so chính xác.
  - Ghi nhận thêm tỷ giá hiệu dụng = phần ngoại tệ dashboard / Σ nguyên tệ (để BA đối chiếu V5).
- **Nguồn kỳ vọng**: chỉ tính từ `approval.request.union` và cấu hình nhóm bước (`search_read`, `read_group` qua phiên đăng nhập). Không dùng `get_board_data`, `get_detail_rows` của `payment.dossier.dashboard.service` làm kỳ vọng: đó chính là thứ đang được kiểm.
- **Đọc số trên màn hình**: "—" đọc là 0. Số âm nhỏ (ví dụ Đã TT −5.554.320 đ của nhóm Lập hồ sơ) cũng hiện "—"; dung sai ±0,01 tỷ chấp nhận trường hợp này.
- **Tỷ lệ %** dòng phụ: sai số ±0,1 điểm %.
- **Kỳ vọng theo scope** (đọc `scope` và `is_payment_step` của từng nhóm lúc chạy, không cứng id hay tên nhóm; bảng ở mục 2A.D):
  - Số hồ sơ, Tổng, Duyệt, Đã TT = Σ hồ sơ của mọi nhóm đang chọn.
  - **Còn lại và Quá hạn chỉ cộng hồ sơ của nhóm scope `open` (và `draft`, xem V13).** Hồ sơ nhóm `closed` (Đóng hồ sơ) và `excluded` (Lưu trữ) coi Còn lại = 0 và **không tính quá hạn**, bất kể `residual_amount` và `payment_deadline` trong union (ngày 09/12: 347 hồ sơ đóng còn `residual_amount > 0`, 7.176 hồ sơ đóng và 924 hồ sơ lưu trữ có Hạn TT đã qua).
  - HS tại bước KT thanh toán: chỉ hồ sơ thuộc nhóm đang chọn có `is_payment_step`; không chọn nhóm payment thì "—", 0 hồ sơ.
  - Biểu đồ theo hạn thanh toán: chỉ nhóm scope `open` (V15).
  - Với tập mặc định (chỉ nhóm `open`) các quy tắc trên trùng với công thức TC-02.
- **Đọc RPC trước và sau**: gọi `expected()` trước khi đọc màn hình và gọi lại ngay sau khi đọc xong. Nếu hai lần khác nhau (dữ liệu thật đổi giữa chừng), bấm Áp dụng lại, đọc màn hình đúng 1 lần nữa và dùng cặp RPC mới. Vẫn khác thì ghi nhận "dữ liệu đang thay đổi" và đánh dấu skip, không fail.
- **Gom lỗi (soft assert)**: case lặp nhiều bộ lọc hoặc nhiều bước (TC-02, TC-04, TC-05, TC-11, TC-17) ghi mọi sai lệch vào một danh sách (bộ lọc, giá trị, kỳ vọng, thực tế), chạy hết vòng lặp rồi mới fail một lần. Một lần lặp sai không được che các lần sau; UI kẹt thì bấm Đặt lại rồi đi tiếp.
- **Cổng cấu hình**: fixture `board` (scope module) đọc cấu hình nhóm bước một lần. Chỉ skip các case khác khi không đọc được cấu hình hoặc vi phạm CF-01 (node thuộc ≥ 2 nhóm: scope của hồ sơ không xác định). CF-02 đến CF-06 sai thì chỉ TC-18 fail: `expected()` đọc `scope`, `is_payment_step` lúc chạy nên kỳ vọng vẫn đúng; CF-03, CF-06 là quy tắc tester rút ra, BA chưa chốt.

### TC-01 - Bố cục và bộ lọc mặc định (`test_dashboard_default_layout`) - SẴN SÀNG

- Nguồn: F1; BA 3.2, 3.3, 3.4. Tiền điều kiện: tài khoản test có quyền dashboard.
- Các bước:
  1. Mở dashboard bằng menu
  2. Đọc tiêu đề, thanh bộ lọc, thẻ, tab (không thao tác)
  3. Bấm ô Bước duyệt, đọc danh sách, bấm ra ngoài để đóng
  4. Bấm lần lượt Ưu tiên, Tạm hoãn thanh toán, đọc lựa chọn, đóng
- **Assert**:
  - Tiêu đề "Bảng tổng hợp tình trạng hồ sơ thanh toán" (không phân biệt hoa thường). Dòng "Ngày báo cáo dd/mm/yyyy · Cập nhật dd/mm/yyyy hh:mm:ss · Đơn vị: tỷ, ₫"; Ngày báo cáo = hôm nay.
  - 8 bộ lọc có nhãn: Phòng ban, Nhóm dự án, Dự án, Bước duyệt, Nhóm thụ hưởng, Đối tượng thụ hưởng, Ưu tiên, Tạm hoãn thanh toán. Bước duyệt hiện "Đã chọn 6", 7 ô còn lại hiện "Tất cả".
  - Dòng "Đang lọc: không, đang dùng các bước duyệt mặc định." Đặt lại bật, Áp dụng mờ.
  - 6 thẻ: Tổng số tiền, Số tiền được duyệt, Số tiền đã thanh toán, Số tiền còn lại, HS tại bước Kế toán thanh toán, Quá hạn.
  - 4 tab: Tổng quan, Theo dự án, Theo đối tượng thụ hưởng, Danh sách chi tiết hồ sơ.
  - Dropdown Bước duyệt: 9 mục (Lập hồ sơ, CV/TP QLDA, KSCP, CV Kế toán, Kế toán trưởng, P.Tổng TC / Ban TGĐ, KT Thanh toán, Đóng hồ sơ, Lưu trữ); chỉ liệt kê nhóm `is_selectable` (hiện cả 9); tick đúng 6 mục `is_default_selected`; có ô "Tìm kiếm...", "Chọn tất cả", "Bỏ chọn", "Mặc định".
  - Ưu tiên: 3 mục (Khẩn cấp, Cao, Bình thường) có ô tìm, Chọn tất cả, Bỏ chọn. Tạm hoãn: 3 mục (Tất cả, Có, Không), mặc định Tất cả.
- **Ghi nhận**: số lựa chọn và tên của Nhóm dự án (BA: 7) và Nhóm thụ hưởng (BA: 8); thứ tự bộ lọc.

### TC-02 - Thẻ KPI khớp union, bộ lọc mặc định (`test_kpi_cards_match_union`) - SẴN SÀNG

- Nguồn: F2; BA 3.1, 3.4, 3.5. Tiền điều kiện: tập mặc định có dữ liệu.
- Các bước: mở dashboard; đọc 6 thẻ và dòng phụ; tính `expected(tập mặc định)`.
- **Assert** (so theo quy ước chung):
  - Tổng = Σ `total_amount`; dòng phụ = số hồ sơ.
  - Được duyệt = Σ `approved_amount`; dòng phụ "% đề nghị" = Duyệt / Tổng.
  - Đã thanh toán = Σ `paid_amount`; dòng phụ "% được duyệt" = Đã TT / Duyệt.
  - Còn lại = Σ `rem(h)` (tập mặc định chỉ có nhóm open nên = Σ `residual_amount`); dòng phụ "% được duyệt" = Còn lại / Duyệt. Không so với Duyệt − Đã TT (hai giá trị khác nhau, ví dụ 3.437,96 so với 3.425,71).
  - HS tại bước KT thanh toán: số hồ sơ và Σ `rem(h)` của hồ sơ thuộc nhóm bước `is_payment_step`.
  - Quá hạn: số hồ sơ `od(h)` (Hạn TT < hôm nay, kể cả Còn lại ≤ 0; hạn đúng hôm nay và không có hạn không đếm); tiền = Σ `rem(h)` của các hồ sơ đó.
- **Ghi nhận**: tỷ giá hiệu dụng của phần ngoại tệ.

### TC-03 - Thẻ KPI = Tổng cộng 2 tab; Σ dòng = Tổng cộng (`test_kpi_equal_summary_totals`) - SẴN SÀNG

- Nguồn: BA 3.4 ghi chú, 3.7. Case chỉ so màn hình với màn hình, không cần RPC.
- Các bước: đọc 6 thẻ; mở tab Theo dự án, đọc mọi dòng và dòng Tổng cộng; mở tab Theo đối tượng thụ hưởng, đọc tương tự. Lặp lại toàn bộ sau khi lọc Phòng ban = `ODOO_TEST_DOSSIER_DEPARTMENT` (bất biến đúng với mọi bộ lọc, ĐT mục 7).
- **Assert**:
  - Ở cả 2 tab: Tổng cộng Số hồ sơ = dòng phụ thẻ Tổng; Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn = các thẻ tương ứng (±0,01).
  - Σ Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn của các dòng = Tổng cộng, sai số ≤ 0,005 × số dòng (đã quan sát lệch 0,01 đến 0,02 trên 138 dòng).
  - Tab Theo đối tượng: Σ Số hồ sơ các dòng = Tổng cộng (mỗi hồ sơ một đối tượng).
  - Tab Theo dự án: Σ Số hồ sơ các dòng ≥ Tổng cộng (hồ sơ nhiều dự án đếm ở nhiều dòng; ngày 09/12: 864 so với 748).

### TC-04 - Lọc từng bộ lọc một giá trị (`test_single_filters_match_union`) - MỘT PHẦN

- Nguồn: F3; BA 3.3. Dữ liệu: `ODOO_TEST_DOSSIER_DEPARTMENT`, `ODOO_TEST_DOSSIER_PARTNER`; Ưu tiên = Cao; Ưu tiên = Khẩn cấp.
- Các bước (lặp từng bộ lọc trong một hàm, sau mỗi lần bấm Đặt lại): chọn một giá trị; bấm Áp dụng; đọc 6 thẻ và chip "Đang lọc".
- **Gom lỗi**: mỗi bộ lọc sai ghi vào danh sách `errors` (bộ lọc, giá trị, kỳ vọng, thực tế); chạy hết 4 lượt rồi mới fail một lần, liệt kê từng bộ lọc sai. Bộ lọc đầu sai không được che kết quả bộ lọc sau.
- **Assert**:
  - Số hồ sơ = `search_count` tập mặc định thêm điều kiện: Phòng ban `department_id`; Đối tượng thụ hưởng `partner_id`; Ưu tiên Cao `priority = 'high'`; Khẩn cấp `priority = 'urgent'` (không có hồ sơ nào thì kỳ vọng 0 hồ sơ, các thẻ "—").
  - Các thẻ tiền khớp `expected(...)` theo quy ước chung. Hồ sơ USD 102APR26100814 có ưu tiên Cao nên phép so Ưu tiên = Cao phải dùng cận tỷ giá.
  - Chip hiện `<Bộ lọc>: <tên giá trị>` (ví dụ "Ưu tiên: Cao") và có nút ×. Bộ lọc vừa chọn hiện tên giá trị (một giá trị) hoặc "Đã chọn N" (nhiều giá trị).
  - Số liệu biểu đồ thuộc TC-16.
- **Chờ BA**: bộ lọc Dự án và Nhóm dự án (V2), Nhóm thụ hưởng (V7). Không dùng domain `project_analytic_ids` làm kỳ vọng.
- **Ghi nhận**: bộ lọc Phòng ban và Ưu tiên khi thử tay đã bấm Áp dụng ngay, chưa kiểm có tự áp dụng không.

### TC-05 - Kết hợp bộ lọc và Đặt lại (`test_combined_filters_and_reset`) - SẴN SÀNG

- Nguồn: F3; BA 3.3. Dữ liệu: `ODOO_TEST_DOSSIER_DEPARTMENT`.
- Các bước:
  1. Ưu tiên = Bình thường, Áp dụng
  2. Thêm Ưu tiên = Cao, Áp dụng
  3. Thêm Phòng ban, Áp dụng; mở tab Danh sách chi tiết hồ sơ đọc bộ đếm, quay lại Tổng quan
  4. Bấm × trên chip Phòng ban
  5. Bấm Đặt lại
- **Assert** (đã thử tay ngày 09/12: 383, 468, 86 hồ sơ, khớp RPC):
  - Bước 1: số hồ sơ = union `priority in (low, medium)`.
  - Bước 2: số hồ sơ = union `priority in (low, medium, high)`; chip "Ưu tiên: Cao, Bình thường"; ô Ưu tiên hiện "Đã chọn 2".
  - Bước 3: số hồ sơ = bước 2 AND `department_id`; có 2 chip (Phòng ban và Ưu tiên); thẻ tiền khớp `expected`; bộ đếm Danh sách "1-80 / N" có N = số hồ sơ (I4).
  - Bước 4: chip Phòng ban mất, chip Ưu tiên còn; số hồ sơ và các thẻ bằng bước 2.
  - Bước 5: về trạng thái TC-01 (Bước duyệt "Đã chọn 6", 7 ô còn lại "Tất cả", Áp dụng mờ, dòng "Đang lọc: không, đang dùng các bước duyệt mặc định.", các thẻ bằng lần đọc đầu).
- **Ghi nhận**: Đặt lại giữ nguyên tab đang mở.

### TC-06 - Chỉ chọn bước KT Thanh toán (`test_payment_step_only`) - SẴN SÀNG

- Nguồn: BA 3.2, 3.4.
- Các bước:
  1. Mở ô Bước duyệt, Bỏ chọn, tick KT Thanh toán, Áp dụng
  2. Đọc thẻ Tổng, Còn lại, HS tại bước Kế toán thanh toán
  3. Mở lại, Bỏ chọn, tick KSCP, Áp dụng; đọc các thẻ
- **Assert**:
  - Bước 2: số hồ sơ thẻ Tổng = số hồ sơ thẻ HS tại bước KT thanh toán; Còn lại = số tiền thẻ đó. Chip "Bước duyệt: KT Thanh toán".
  - Bước 3 (đã thử tay): thẻ HS tại bước Kế toán thanh toán hiện "—" và "0 hồ sơ"; Tổng và số hồ sơ khớp `expected` của nhóm KSCP; thẻ Đã TT "—" nếu Σ Đã TT = 0.

### TC-07 - Bước Đóng hồ sơ (`test_closed_step_has_no_residual`) - SẴN SÀNG

- Nguồn: F4; BA mục 1 "Đóng hồ sơ: Còn lại bắt buộc bằng 0". Dữ liệu: `ODOO_TEST_DOSSIER_CLOSED` (Đã TT < Duyệt).
- Các bước:
  1. Bước duyệt: Bỏ chọn, tick Đóng hồ sơ, Áp dụng; đọc 6 thẻ
  2. Tab Danh sách chi tiết, tìm mã hồ sơ đóng
- **Assert** (đã thử tay ngày 09/12):
  - Số hồ sơ, Tổng, Duyệt, Đã TT = `expected` của nhóm bước Đóng hồ sơ.
  - Thẻ Còn lại "—", dòng phụ "0,0% được duyệt". Thẻ HS tại bước KT thanh toán "—", 0 hồ sơ. Thẻ Quá hạn "—", 0 hồ sơ.
  - Dòng hồ sơ đã chọn: Bước duyệt "Đóng hồ sơ"; Còn lại "—"; Ngày quá hạn "—"; Tiền quá hạn "—"; Hạn TT vẫn hiển thị ngày.
  - Kỳ vọng Còn lại và Quá hạn của bước này là 0, **không** lấy từ union: ngày 09/12 có 347 hồ sơ đóng mà union còn `residual_amount > 0`, và 7.176/7.253 hồ sơ đóng có Hạn TT đã qua.
- **Chờ BA**: V4 (xác nhận hồ sơ Đóng hồ sơ không tính quá hạn). Quy tắc theo scope closed: mục 2A.D và quy ước chung.

### TC-08 - Thẻ Quá hạn và biểu đồ theo hạn thanh toán (`test_overdue_and_deadline_buckets`) - SẴN SÀNG

- Nguồn: F6; BA 3.6, 3.7. Tab Tổng quan, bộ lọc mặc định.
- Các bước: đọc thẻ Quá hạn; đọc 3 dòng tóm tắt và các cột của "Biểu đồ theo hạn thanh toán (tuần)"; bấm cột "Quá hạn" của biểu đồ, đọc thẻ và chip "Đang lọc"; Đặt lại.
- **Assert**:
  - Thẻ Quá hạn như TC-02. Hồ sơ Còn lại ≤ 0 vẫn đếm; hồ sơ hạn đúng hôm nay không đếm.
  - Dòng tóm tắt: "Quá hạn <tiền> tỷ · N hồ sơ" (N = Hạn TT < hôm nay), "Chưa đến hạn <tiền> tỷ · N hồ sơ" (N = Hạn TT ≥ hôm nay, gồm hạn đúng hôm nay), "Chưa có hạn <tiền> tỷ · N hồ sơ" (N = Hạn TT trống).
  - Tổng 3 số hồ sơ = số hồ sơ thẻ Tổng. Tổng 3 khoản tiền = thẻ Còn lại (±0,02).
  - Cột đầu "Quá hạn", cột cuối "Chưa có hạn" (nếu có hồ sơ chưa có hạn); giữa là các cột tuần ISO có cột tuần hiện tại (in đậm) đứng ngay sau "Quá hạn", và cột "Sau W<n>". Tổng giá trị các cột = thẻ Còn lại (±0,02).
- **Assert I7** (mặc định chỉ có nhóm open): thẻ Quá hạn = dòng tóm tắt "Quá hạn" (tiền ±0,01, số hồ sơ chính xác).
- **Assert lọc theo cột** (ĐT mục 2, đã kiểm bằng RPC: lọc `due` ra đúng 527 hồ sơ): sau khi bấm cột "Quá hạn", số hồ sơ thẻ Tổng = số hồ sơ dòng tóm tắt "Quá hạn" trước khi bấm; thẻ Quá hạn có cùng số hồ sơ và thẻ Còn lại = thẻ Quá hạn (mọi hồ sơ còn lại đều quá hạn). **Ghi nhận** nếu bấm cột không đổi số liệu (chưa xác minh cột bấm được trên giao diện, V19) và nội dung chip.
- **Assert từng cột** (ĐT 6.3): nhãn cột = "Quá hạn", W<N> đến W<N+3> (tuần ISO của hôm nay + 7k ngày), "Sau W<N+3>", "Chưa có hạn" (nếu có hồ sơ chưa có hạn); tiền mỗi cột = Σ `rem` của hồ sơ open thuộc cột (±0,01).
- Phạm vi: case này chỉ chạy với bộ lọc mặc định (chỉ nhóm open). Khi chọn thêm nhóm Lập hồ sơ thì thẻ Quá hạn cộng thêm hồ sơ draft còn biểu đồ hạn thanh toán thì không (V15); phần đó thuộc TC-17.

### TC-09 - Tab Theo dự án (`test_project_tab_rows`) - MỘT PHẦN

- Nguồn: F7; BA 3.7, 3.9.
- Các bước: mở tab Theo dự án; đọc biểu đồ, bảng "Tổng hợp theo dự án" (đủ N dòng); lấy mã `[mã]` trong cột Tên của dòng dự án đầu tiên (không phải dòng đặc biệt); gõ mã đó vào ô tìm kiếm của bảng; đọc bảng; xóa ô tìm; đọc bảng.
- **Assert**:
  - Cột bảng: Nhóm dự án, Tên, Số hồ sơ, Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn; dòng Tổng cộng ở cuối (Σ dòng xem TC-03).
  - Tên dự án có dạng `[mã] tên`.
  - Biểu đồ "Biểu đồ theo dự án" ghi "Top 20/N theo số còn lại. Bảng bên cạnh có đầy đủ." với N = số dòng của bảng (kể cả dòng đặc biệt; ngày 09/12: 138).
  - "Biểu đồ theo trạng thái" có giá trị bằng "Biểu đồ theo bước duyệt" tab Tổng quan.
  - Dòng "Nhiều dự án (chưa có tỷ lệ)" và "Chưa xác định" (nếu có) có Nhóm dự án "Chưa xác định" hoặc nhóm ghi trên dòng; ghi nhận số hồ sơ của chúng.
  - Σ Còn lại các dòng có cùng Nhóm dự án = hàng của nhóm đó ở "Biểu đồ theo nhóm dự án" tab Tổng quan (ĐT 8 "test được phép"; sai số ≤ 0,005 × số dòng của nhóm + 0,01).
  - Nhóm dự án của dòng dự án đầu tiên = `project_category_id` của `project.project` gắn analytic có `code` = mã của dòng (ĐT 8 [K]). Không tìm được đúng 1 dự án cho mã đó thì ghi nhận.
- **Assert tìm kiếm**: sau khi gõ mã, dòng của dự án đã chọn vẫn còn, giữ nguyên Số hồ sơ và các số tiền; số dòng không tăng. Sau khi xóa ô tìm, bảng trở lại đủ N dòng.
- **Ghi nhận** (ĐT 8: cách tìm [?]): mọi dòng còn lại có chứa mã vừa gõ hay không.
- **Ghi nhận**: dòng Tổng cộng khi đang tìm (giữ nguyên hay tính lại theo dòng còn lại); thứ tự các cột của biểu đồ theo dự án (đã thấy không xếp giảm dần theo Còn lại); số hồ sơ, tiền của một dự án cụ thể.
- **Chờ BA** (V2, V3): dòng từng dự án = Σ union; dòng của hồ sơ nhiều dự án.
- Bỏ đề xuất đối chiếu bộ đếm Danh sách với Số hồ sơ của dòng dự án: ĐT mục 8 cho thấy 21/135 dòng lệch số hồ sơ so với union.

### TC-10 - Tab Theo đối tượng thụ hưởng (`test_beneficiary_tab_rows`) - SẴN SÀNG

- Nguồn: F8; BA 3.7. Dữ liệu: `ODOO_TEST_DOSSIER_PARTNER`.
- Các bước: mở tab; đọc cả bảng (dòng "Chưa xác định", Σ dòng) và 2 biểu đồ; gõ tên đối tượng vào ô tìm của bảng; đọc dòng đó.
- **Assert**:
  - Cột: Tên, Nhóm thụ hưởng, Số hồ sơ, Đề nghị, Duyệt, Đã TT, Còn lại, Quá hạn.
  - Dòng đối tượng: Số hồ sơ và tiền = `expected(tập mặc định AND partner_id = đối tượng)`.
  - Nếu có hồ sơ không đối tượng: có dòng "Chưa xác định" (Nhóm "Chưa xác định") với Số hồ sơ = `search_count(partner_id = False)`.
  - Σ Số hồ sơ các dòng = Tổng cộng (xem TC-03).
  - Biểu đồ "Top 10/N theo số còn lại", đúng 10 dòng xếp giảm dần theo Còn lại.
- **Assert tìm kiếm**: sau khi gõ tên đối tượng, có dòng của `ODOO_TEST_DOSSIER_PARTNER`. **Ghi nhận**: mọi dòng còn lại có chứa chuỗi vừa gõ hay không.
- **Assert biểu đồ theo trạng thái**: giá trị bằng "Biểu đồ theo bước duyệt" ở tab Tổng quan (như TC-09).
- **Ghi nhận**: giá trị Nhóm thụ hưởng của từng đối tượng (V7); N có bằng số đối tượng khác nhau cộng dòng "Chưa xác định" không; Σ Còn lại các dòng cùng Nhóm thụ hưởng so với hàng tương ứng ở "Biểu đồ theo nhóm thụ hưởng" (suy ra từ I1, chưa kiểm, quy tắc nhóm chưa rõ V7).

### TC-11 - Lọc Tạm hoãn thanh toán (`test_payment_hold_filter`) - SẴN SÀNG

- Nguồn: F9; BA 3.3. Dữ liệu: `ODOO_TEST_DOSSIER_HOLD` **không bắt buộc**: chỉ cần số liệu dashboard khớp `approval.request.union` (kể cả khi chưa có hồ sơ tạm hoãn, Có = 0 hồ sơ). Có hồ sơ tạm hoãn thì kiểm thêm việc tìm mã ở Danh sách chi tiết.
- Các bước: chọn Có, Áp dụng, đọc thẻ, tìm mã hồ sơ ở Danh sách chi tiết; chọn Không, Áp dụng; chọn Tất cả, Áp dụng.
- **Assert** (Có đã thử tay: 1 hồ sơ 102APR26011064):
  - Có: số hồ sơ = union `is_payment_hold = True`; chip "Tạm hoãn thanh toán: Có"; hồ sơ tạm hoãn có trong danh sách; thẻ tiền khớp `expected`.
  - Không: số hồ sơ = union `is_payment_hold = False`; tìm mã hồ sơ tạm hoãn ra "Không tìm thấy hồ sơ.".
  - Tất cả: số hồ sơ = Có + Không = tập mặc định; không có chip lọc tạm hoãn.
- Ngoài phạm vi: bỏ tạm hoãn rồi tải lại (sửa dữ liệu thật).

### TC-12 - Danh sách chi tiết (`test_detail_list_search_paging_sort`) - SẴN SÀNG

- Nguồn: F10; BA 3.8. Dữ liệu: `ODOO_TEST_DOSSIER_USD`.
- Các bước: mở tab; đọc bộ đếm, cột, 80 dòng trang 1; sang lần lượt các trang tới trang cuối (cho I4); gõ mã hồ sơ USD vào ô tìm (Enter); gõ lại bằng chữ thường; gõ một đoạn Tên HSTT (30 ký tự đầu) thì dòng của hồ sơ đó có trong kết quả.
- **Assert** (đã thử tay):
  - Bộ đếm "1-80 / N", N = số hồ sơ tập mặc định; trang 1 có 80 dòng khi N > 80.
  - Cột đúng 13 cột: Mã HSTT (kèm ưu tiên), Tên HSTT (= display_name bỏ tiền tố `[mã]`, không rỗng), Bước duyệt, Dự án, Phòng ban, Đối tượng thụ hưởng, Đề nghị, Duyệt, Đã TT, Còn lại, Hạn TT, Ngày quá hạn, Tiền quá hạn.
  - Ngày quá hạn giảm dần (không tăng) trên trang 1 và trang 2; trang 2 hiện "81-160 / N" và giá trị đầu ≤ giá trị cuối trang 1.
  - Ngày quá hạn = hôm nay − Hạn TT (số ngày), ví dụ Hạn TT 03/12/2026 vào ngày 09/12/2026 là 6.
  - Tìm theo mã: bộ đếm "1-1 / 1", đúng 1 dòng; gõ chữ thường vẫn ra đúng hồ sơ đó (không phân biệt hoa thường).
  - Hồ sơ USD hiển thị nguyên tệ: Đề nghị, Duyệt, Còn lại, Tiền quá hạn dạng `357.916,00 USD`, Đã TT "—" nếu bằng 0. Hồ sơ VND hiển thị số nguyên.
  - Mỗi dòng: quá hạn (`od(h)`) thì Tiền quá hạn = Còn lại; không quá hạn (kể cả hạn đúng hôm nay) thì Ngày quá hạn và Tiền quá hạn "—".
  - Mỗi dòng VND (ĐT 10): Đề nghị, Duyệt, Đã TT, Còn lại = `total_amount`, `approved_amount`, `paid_amount`, `rem(h)` của hồ sơ (số nguyên, ±1 đ; giá trị ≤ 0 được phép hiện "—"); Hạn TT = `payment_deadline`; Bước duyệt = tên nhóm chứa hồ sơ.
  - Nhãn dưới Ngày quá hạn (ĐT 10): 1-30 ngày "Cần thanh toán"; từ 33 ngày "Cảnh báo".
  - Nhãn ưu tiên ở cột Mã HSTT khớp `priority` (low, medium: Bình thường; high: Cao; urgent: Khẩn cấp).
  - I4 (đọc hết các trang, cộng số trên màn hình): số dòng có Ngày quá hạn = số hồ sơ thẻ Quá hạn; Σ Đề nghị, Duyệt, Đã TT, Còn lại = các thẻ tương ứng; Σ Tiền quá hạn = thẻ Quá hạn. Dòng ngoại tệ (hiện nguyên tệ) quy đổi theo cận tỷ giá; Đã TT ngoại tệ chỉ biết ≥ 0 (ĐT mục 3).
- **Ghi nhận**: nhãn ở 31 và 32 ngày (V6); cột Dự án của hồ sơ nhiều dự án; nội dung ô tìm theo tên, đối tượng, phòng ban, dự án.

### TC-13 - Xuất Excel (`test_detail_list_export_excel`) - SẴN SÀNG

- Nguồn: F10; BA 3.8. Nút "Xuất Excel" ở tab Danh sách chi tiết; file `Bao_Cao_Ho_So_TT_<ngày>.xlsx`, sheet "CHI TIẾT HỒ SƠ TT", đọc bằng openpyxl; file lưu ở `results/export/`.
- Cột trong file (13): MÃ HSTT, TÊN HSTT, BƯỚC DUYỆT, DỰ ÁN, ĐỐI TƯỢNG THỤ HƯỞNG, TIỀN TỆ, ĐỀ NGHỊ, DUYỆT, ĐÃ TT, CÒN LẠI, HẠN TT, NGÀY QUÁ HẠN, TIỀN QUÁ HẠN. Không có cột Phòng ban và Ưu tiên. Tiền đã quy ra VND (cột TIỀN TỆ luôn VND).
- **Assert, xuất toàn bộ tập mặc định** (không tìm kiếm): tải được file; tiêu đề đúng 13 cột; số dòng = bộ đếm danh sách = số hồ sơ union; tập mã hồ sơ = union, không trùng; Σ ĐỀ NGHỊ, DUYỆT, ĐÃ TT, CÒN LẠI, TIỀN QUÁ HẠN = các thẻ (theo cận tỷ giá); số dòng có NGÀY QUÁ HẠN > 0 = số hồ sơ thẻ Quá hạn.
- **Assert, tìm một hồ sơ ngoại tệ rồi xuất**: file đúng 1 dòng; Mã, Tên HSTT, Bước duyệt, Hạn TT, Ngày quá hạn khớp dòng trên màn hình; ĐỀ NGHỊ, DUYỆT, CÒN LẠI khớp union quy đổi VND.

### TC-14 và TC-15 - Hồ sơ ngoại tệ theo tỷ giá: TC-14 CÓ công nợ (`test_foreign_currency_with_debt`), TC-15 KHÔNG công nợ (`test_foreign_currency_without_debt`, `test_foreign_advance_kpi_cards`) - SẴN SÀNG

- **Tách hai nhóm**: TC-14 chỉ kiểm hồ sơ có công nợ (manual, system, entries); TC-15 chỉ kiểm hồ sơ không công nợ (request: tạm ứng, hồ sơ không hóa đơn, hóa đơn Nháp) và thẻ KPI của tạm ứng USD 102APR26120203. Đã TT dùng chung một quy tắc cho cả hai nhóm (xem bên dưới).
- **Ảnh chụp từng bước** có khung đỏ quanh phần tử thao tác / đọc, số bước trên khung, thanh chú thích tên bước và cách làm ở đầu ảnh, và hộp "Kết quả" cuối ảnh liệt kê từng phép so (✔ đạt kèm số liệu, ✘ sai lệch kèm mong đợi / thực tế).

- Nguồn: F5; BA 3.5 quy tắc 1 và 3. Quy tắc BA (người dùng xác nhận): có công nợ thì lấy tỷ giá nhập tay (Apply Manual Exchange + Rate > 0) hoặc tỷ giá hệ thống; chưa có công nợ (tạm ứng, hồ sơ không hóa đơn) thì lấy tỷ giá hệ thống tại ngày đề nghị.
- **Công nợ = bút toán đã posted** (hệ thống quy định). Hóa đơn còn Nháp chưa là công nợ: vẫn lấy tỷ giá hệ thống theo ngày đề nghị, kể cả khi đã nhập tay Rate.
- Test tự dò trên DB mọi hồ sơ ngoại tệ có tiền (`approval.request.union`, tiền tệ ≠ VND) và phân loại:
  - **manual**: có vendor bill đã posted (`account.move`, `in_invoice`, liên kết `all_sheet_ids`) bật `manual_currency_rate_active` và `manual_currency_rate` > 0: kỳ vọng = tỷ giá nhập tay.
  - **system**: có vendor bill không nhập tay: kỳ vọng = tỷ giá hệ thống (`res.currency.rate.inverse_company_rate`) tại ngày hóa đơn.
  - **request**: `hr.expense.sheet.has_invoice` = False, là tạm ứng, hoặc công nợ mới là hóa đơn Nháp: kỳ vọng = tỷ giá hệ thống tại ngày đề nghị (`date` của union).
  - **entries**: có công nợ ghi bằng bút toán nhiều dòng, mỗi dòng một tỷ giá: tỷ giá trung bình = Σ VND quy đổi của các dòng công nợ đã chọn / Σ nguyên tệ. Cụ thể, mỗi dòng chi phí `hr.expense` của hồ sơ trỏ tới dòng công nợ (`move_line_id`); VND của dòng = nguyên tệ dòng chi phí × |số dư VND / nguyên tệ| của dòng công nợ. Đã kiểm: khớp dashboard đến từng đồng với 102APR26070783 (26.290,93) và 102APR26070786 (26.325,29).
- Mỗi loại thử tối đa 3 hồ sơ (ưu tiên hồ sơ còn mở). Chọn tất cả các bước, tìm mã, xuất Excel; **Assert**: ĐỀ NGHỊ và DUYỆT trong file = nguyên tệ × tỷ giá kỳ vọng (sai số 1 đ), TIỀN TỆ = VND; ĐÃ TT = quy tắc Đã thanh toán bên dưới.
- **Quy tắc thẻ / cột Đã thanh toán (người dùng xác nhận)**: luôn lấy theo giá trị VND của bút toán / phiếu chi đã posted liên kết với hồ sơ (`account.payment.amount_company_currency_signed` của phiếu chi posted trong `allocation_line_ids` của tạm ứng hoặc phiếu chi phí; `payment_ids` của phiếu chi phí không đáng tin vì dữ liệu có phiếu chi gắn nhầm hồ sơ), **không phân biệt có công nợ hay không** và không quy đổi lại theo tỷ giá hệ thống. Các thẻ Đề nghị, Duyệt vẫn theo các loại tỷ giá ở trên.
- **Test `test_foreign_advance_kpi_cards`** (hồ sơ 102APR26120203, tạm ứng 5.000 USD): lọc Đối tượng thụ hưởng CAO TRỌNG TÚ (chỉ có đúng hồ sơ này) và chọn mọi bước nên 6 thẻ chỉ là của hồ sơ. **Assert** (sai số 0,005 tỷ vì thẻ chỉ hiện 2 số lẻ): Tổng, Duyệt = nguyên tệ × tỷ giá hệ thống ngày đề nghị (25.950 → 0,13 tỷ); Còn lại = 4.000 USD × 25.950 (0,10 tỷ); Quá hạn và HS tại bước KT thanh toán = 0 (hồ sơ ở bước Kế toán trưởng, hạn 11/12/2026 chưa quá); **Đã thanh toán = VND của phiếu chi 102NBI261205939 = 40.000.000 đ (0,04 tỷ)**. Kết quả hiện tại: dashboard hiện 0,03 tỷ (đang quy theo tỷ giá hệ thống 25.950), test **fail**, ghi nhận là lỗi dashboard. **Còn lại** (người dùng xác nhận) = nguyên tệ còn lại × tỷ giá, cùng cách quy đổi với Đề nghị và Duyệt (không trừ lại Đã TT bằng VND): 4.000 USD × 25.950 = 0,10 tỷ. Test cũng kiểm Σ nguyên tệ các phiếu chi liên kết = Đã TT nguyên tệ của hồ sơ (đã đúng với cả 13 hồ sơ ngoại tệ trên DB).
- Dữ liệu hiện có (11/12/2026): manual 0, system 0 (102APR26010767 và 102APR26030149 chỉ có hóa đơn Nháp nên xếp vào request, dashboard quy 25.950 đúng quy tắc), entries 9, request 3. Còn thiếu: hóa đơn posted nhập tay Rate > 0, hóa đơn posted dùng tỷ giá hệ thống, tạm ứng USD.

### TC-16 - Biểu đồ tab Tổng quan cộng ra Còn lại (`test_overview_charts_sum_to_residual`) - SẴN SÀNG (case mới)

- Nguồn: BA 3.7 ("Mọi biểu đồ, bảng và thẻ dùng chung một bộ lọc"; biểu đồ theo bước duyệt "Tổng = Còn lại").
- Các bước: mở tab Tổng quan; đọc thẻ Còn lại và giá trị của 4 biểu đồ; lặp lại sau khi lọc Ưu tiên = Cao, sau khi Chọn tất cả và khi chỉ chọn Lập hồ sơ.
- **Assert** (sai số ≤ 0,005 × số cột):
  - Σ biểu đồ theo bước duyệt, theo nhóm dự án, theo nhóm thụ hưởng = thẻ Còn lại, với mọi lựa chọn bước (kể cả Chọn tất cả và Lập hồ sơ riêng).
  - Σ biểu đồ theo hạn thanh toán = Còn lại của các nhóm scope `open` đang chọn (với bộ lọc mặc định bằng thẻ Còn lại).
  - Biểu đồ theo bước duyệt chỉ có các bước đang chọn, xếp theo `sequence`; hàng KT Thanh toán = thẻ HS tại bước Kế toán thanh toán; hàng Đóng hồ sơ và Lưu trữ "—".
  - Phần Quá hạn (cam) của biểu đồ theo bước duyệt, nhóm dự án, nhóm thụ hưởng cộng lại = thẻ Quá hạn (I1). **Tạm ghi nhận**: chưa biết phần cam có in số trên DOM hay chỉ ở tooltip (V19).
- Đã thử tay: bộ lọc mặc định 3.425,71 (bước duyệt) / 3.425,71 (nhóm dự án) / 3.425,70 (nhóm thụ hưởng) / 3.425,71 (hạn thanh toán). Chọn tất cả: bước duyệt và nhóm dự án đều 4.528,03 (bằng thẻ Còn lại), hạn thanh toán 3.425,71. Lập hồ sơ riêng: bước duyệt 1.102,32, nhóm dự án 1.102,33.

### TC-17 - Chọn bước theo scope (`test_step_scope_behavior`) - MỘT PHẦN

- Nguồn: mô tả trường Scope trên màn hình cấu hình; quan sát ngày 09/12/2026 (mục 2A.D). Đọc `scope` của từng nhóm lúc chạy bằng RPC, không cứng tên nhóm.
- Các bước (mỗi lượt: Đặt lại, mở ô Bước duyệt, chọn như dưới, Áp dụng, đọc 6 thẻ và 3 biểu đồ tab Tổng quan, đọc chip "Đang lọc"):
  1. Chỉ nhóm scope `draft` (Lập hồ sơ)
  2. Chỉ nhóm scope `closed` (Đóng hồ sơ) (trùng TC-07, chỉ kiểm lại bằng `expected()` theo scope)
  3. Chỉ nhóm scope `excluded` (Lưu trữ)
  4. Nút "Chọn tất cả" (chọn mọi nhóm selectable)
  5. Mặc định + thêm Lập hồ sơ
  6. Mở ô Bước duyệt: gõ tên một nhóm vào ô tìm; bấm Bỏ chọn rồi đọc nút Áp dụng; bấm Mặc định, Áp dụng
- **Assert** (không phụ thuộc cách hiểu nhãn Scope):
  - Số hồ sơ, Tổng, Duyệt, Đã TT = `expected()` của tập nhóm đang chọn. Với "Chọn tất cả": số hồ sơ = Σ số hồ sơ 9 nhóm = số hồ sơ union active của công ty (CF-02).
  - Tổng và Duyệt của "Chọn tất cả" = Tổng, Duyệt của tập mặc định (các nhóm open, đọc sau Đặt lại) + của từng lượt draft, closed, excluded (cộng dồn, sai số ≤ 0,01 × số lượt).
  - Nhóm `closed` và `excluded`: Còn lại "—", Quá hạn "—" và 0 hồ sơ, HS tại bước KT thanh toán "—" và 0 hồ sơ; hàng của nhóm ở biểu đồ theo bước duyệt hiện "—" (ĐT 6.1). Biểu đồ nhóm dự án, nhóm thụ hưởng: ghi nhận.
  - Chọn tất cả: Còn lại = Còn lại của nhóm `open` + Còn lại của nhóm `draft` (V13); HS tại bước KT thanh toán = số liệu của nhóm payment, không đổi so với mặc định.
  - Chip "Đang lọc" liệt kê đúng các nhóm đã chọn. **Ghi nhận**: khi tự tick đúng các nhóm mặc định thì dòng "Đang lọc" hiện gì (lúc đó dashboard có thể không gửi kèm bước "none").
  - Σ biểu đồ như TC-16.
  - Bước 6: ô tìm chỉ còn nhóm có tên chứa chuỗi gõ; nút Mặc định đưa ô về "Đã chọn <số nhóm mặc định>", sau Áp dụng các thẻ bằng lần đọc mặc định. **Ghi nhận**: Bỏ chọn hết thì Áp dụng mờ hay bấm được.
- **Ghi nhận** (chờ BA chốt V13, V14, V15, không fail): với nhóm `draft` riêng, số của thẻ Quá hạn so với biểu đồ hạn thanh toán; với nhóm `excluded` riêng, thẻ số hồ sơ, Tổng, Duyệt có khác 0 hay không.
- Đã thử tay ngày 09/12: Lập hồ sơ riêng (thẻ Quá hạn 277 hồ sơ, biểu đồ hạn thanh toán "—"); Lưu trữ riêng (944 hồ sơ, Tổng 927,11, Còn lại "—"); Chọn tất cả (9.274 hồ sơ, Còn lại 4.528,03, Quá hạn 804 hồ sơ, biểu đồ hạn thanh toán vẫn 527 + 217 + 4 hồ sơ).

### TC-18 - Cấu hình nhóm bước đúng quy tắc (`test_step_group_config_rules`) - SẴN SÀNG

- Nguồn: mục 2A.C. Chỉ đọc bằng RPC (`payment.dossier.step.group`, `workflow.group.node`, `approval.request.union` read_group theo `group_node_id`); không mở màn hình, không sửa cấu hình.
- Các bước:
  1. Đọc mọi nhóm (name, sequence, scope, is_payment_step, is_selectable, is_default_selected, group_node_ids) và mọi node (id, name, sequence)
  2. Đọc số hồ sơ union active của công ty theo `group_node_id`
  3. Kiểm từng quy tắc CF-01 đến CF-09, gom mọi vi phạm vào danh sách rồi báo một lần
- **Assert** (sai thì TC-18 fail; chỉ CF-01 chặn các case khác, xem Quy ước chung):
  - CF-01: không node nào ở 0 hoặc ≥ 2 nhóm.
  - CF-02: không hồ sơ active nào có `group_node_id` ngoài các nhóm; Σ số hồ sơ theo nhóm = số hồ sơ union active.
  - CF-03: max sequence node của nhóm draft < min của nhóm open; max của open < min của closed; max của closed < min của excluded.
  - CF-04: có ≥ 1 nhóm `is_payment_step`; mọi nhóm đó có scope `open`.
  - CF-05: nhóm `is_default_selected` đều `is_selectable`; có ≥ 1 nhóm mặc định.
  - CF-06: sequence nhóm tăng theo thứ tự scope draft < open < closed < excluded.
- **Ghi nhận** (không fail): CF-07 (nhóm mặc định có ngoài scope `open` không), CF-08 (nhóm rỗng), CF-09 (thứ tự nhóm `open` lệch thứ tự node, hiện KSCP, V17). CF-10 chưa kiểm vì chưa có nhóm không selectable.
- Cấu hình hiện tại đạt CF-01 đến CF-06 và CF-08; CF-07 đạt; CF-09 lệch (V17).

### TC-19 - Quy tắc BA trên hồ sơ cụ thể (`test_business_rule_dossiers_in_list`) - SẴN SÀNG (case mới)

- Nguồn: BA mục 1 ("Hồ sơ đã thanh toán đủ nhưng chưa đóng vẫn tính", "Hồ sơ Còn lại ≤ 0 vẫn tính quá hạn"), BA 3.1 (cả chi phí và tạm ứng). Các quy tắc này ở TC-02 chỉ đúng gián tiếp qua tổng số.
- Dữ liệu (dò lúc chạy trong tập mặc định, không ghim): (a) hồ sơ nhóm open có `residual_amount` ≤ 0 và `paid_amount` > 0; (b) hồ sơ có `residual_amount` ≤ 0 và Hạn TT < hôm nay; (c) một hồ sơ tạm ứng (id < 0). Thiếu loại nào thì ghi nhận và bỏ qua phần đó.
- Các bước: mở tab Danh sách chi tiết hồ sơ; lần lượt gõ mã từng hồ sơ vào ô tìm; đọc dòng.
- **Assert**: (a), (b), (c) đều có trong danh sách (bộ đếm "1-1 / 1"); (b) có Ngày quá hạn = hôm nay − Hạn TT; (a) có Bước duyệt = tên nhóm chứa hồ sơ.

## 5. Vấn đề cần làm rõ

Mỗi vấn đề ghi bằng chứng, case bị ảnh hưởng và cách test xử lý trong lúc chờ. "Chặn" = case đó chưa viết được phần liên quan.

| # | Vấn đề | Bằng chứng ngày 09/12/2026 | Ảnh hưởng | Cách xử lý tạm | Ai chốt |
|---|---|---|---|---|---|
| V1 | Tài liệu BA ghi trường dự án là `analytic_project_ids` | Trường này không có ở union, `hr.expense.sheet`, `employee.advance`; chỉ có `project_analytic_ids` | Tài liệu | Sửa tài liệu | BA |
| V2 | **Dashboard lấy dự án từ đâu?** Không phải union `project_analytic_ids` | Hồ sơ tạm ứng 102APR26010605: `project_analytic_ids` rỗng nhưng danh sách hiện dự án [GVD3.XL3]. Dòng "Chưa xác định" của tab Theo dự án có 8 hồ sơ, union có 13 hồ sơ rỗng. Domain `project_analytic_ids != False` trả 738, đọc ra 735 | **Chặn** TC-04 (Dự án, Nhóm dự án), TC-09 (dòng dự án), master data PROJECT, MULTI_PROJECT | Chỉ so màn hình với màn hình (TC-03, TC-09 phần cấu trúc) | BA, dev |
| V3 | Quy tắc dòng "Nhiều dự án (chưa có tỷ lệ)" | Bảng Theo dự án có dòng này: 1 hồ sơ ở Nhóm V - Khác, 7 hồ sơ ở Chưa xác định. Σ dòng Đề nghị 5.978,12 so với Tổng cộng 5.978,14. Hồ sơ 102APR26080404 (135 analytic) chưa rõ nằm ở dòng nào | **Chặn** TC-09 phần hồ sơ nhiều dự án | Chỉ ghi nhận số hồ sơ của dòng này | BA |
| V4 | Hồ sơ Đóng hồ sơ có tính quá hạn không | BA nói Còn lại ≤ 0 vẫn tính quá hạn; thực tế chọn Đóng hồ sơ thì Quá hạn "—", 0 hồ sơ dù 7.176/7.253 hồ sơ đóng có Hạn TT đã qua. Union còn 347 hồ sơ đóng có Còn lại > 0, dashboard ép về "—" | TC-02, TC-07, TC-08 | Assert theo thực tế đã quan sát | BA xác nhận và ghi vào tài liệu |
| V5 | Quy tắc tỷ giá hồ sơ ngoại tệ | Đã chốt: công nợ = bút toán posted; có công nợ thì tỷ giá nhập tay hoặc hệ thống, nhiều bút toán thì tỷ giá trung bình theo giá trị quy đổi VND; chưa công nợ hoặc hóa đơn Nháp thì tỷ giá hệ thống theo ngày đề nghị | Không | | |
| V6 | Ngưỡng nhãn dưới Ngày quá hạn | Trên 748 hồ sơ: "Cần thanh toán" từ 1 đến 30 ngày; "Cảnh báo" từ 33 đến 335 ngày; chưa có hồ sơ 31 và 32 ngày nên chưa biết ngưỡng là 31 hay 33 | TC-12 | Assert 1-30 và ≥ 33; ghi nhận 31-32 | BA |
| V7 | Quy tắc chia nhóm thụ hưởng (thẻ "3. Bên ngoài" và các thẻ khác) | BA chỉ quan sát 2 cặp | TC-04 (Nhóm thụ hưởng), TC-10 (cột Nhóm thụ hưởng) | Không assert | BA |
| V8 | Dữ liệu cho phần ngoài phạm vi | Chưa có: 2 hồ sơ USD chưa công nợ (trước/sau 01/07/2026), 1 hồ sơ USD thanh toán một phần, quyền bật/tắt tạm hoãn trên hotfix | Quy tắc 2, F9 phần cuối | Ngoài phạm vi đợt 1 | BA, ai tạo dữ liệu |
| V9 | Xuất Excel | Đã giải quyết: bấm được, tải file về, đọc được cột và dữ liệu (TC-13) | Không | | |
| V10 | Phân quyền | Đã loại khỏi phạm vi: chỉ kiểm chức năng, không kiểm phân quyền user khác (case phân quyền đã bỏ) | Không | | |
| V11 | Biểu đồ theo dự án không xếp giảm dần theo Còn lại (biểu đồ theo đối tượng thì có) | Tab Theo dự án ghi "Top 20/138 theo số còn lại" | TC-09 | Không assert thứ tự | BA xác nhận có chủ ý không |
| V12 | Quy tắc các cột tuần của biểu đồ hạn thanh toán | **Đã rõ từ dữ liệu**: cột = Quá hạn (hạn < hôm nay), tuần ISO hiện tại, 3 tuần sau, "Sau W<n+3>", "Chưa có hạn"; đối chiếu 7 cột với 748 hồ sơ không lệch (đặc tả mục 6.3) | TC-08 | Assert từng cột theo quy tắc này; BA xác nhận có chủ ý | BA xác nhận |
| V13 | Scope `draft` ghi "status table only" nhưng nhóm Lập hồ sơ vẫn vào các thẻ KPI khi được chọn | Lập hồ sơ riêng: 329 hồ sơ, Tổng 1.104,29, Còn lại 1.102,32, Quá hạn 277 hồ sơ; không vào thẻ HS tại bước KT thanh toán và biểu đồ hạn thanh toán | TC-02, TC-17, TC-18 (CF-07) | Chỉ ghi nhận số của nhóm draft; assert phần cộng dồn | BA chốt: nhãn sai hay hành vi sai |
| V14 | Scope `excluded` ghi "Excluded from every total" nhưng nhóm Lưu trữ vẫn vào số hồ sơ, Tổng, Duyệt | Lưu trữ riêng: 944 hồ sơ, Tổng 927,11, Duyệt 927,11; Còn lại, Đã TT, Quá hạn "—" | TC-17 | Chỉ ghi nhận | BA chốt |
| V15 | Thẻ Quá hạn và biểu đồ hạn thanh toán không cùng phạm vi khi chọn thêm nhóm draft | Chọn tất cả: thẻ Quá hạn 804 hồ sơ (= 527 open + 277 draft), biểu đồ hạn thanh toán chỉ 527 + 217 + 4 hồ sơ, Σ 3.425,71 trong khi Còn lại 4.528,03 | TC-08, TC-16, TC-17 | Assert biểu đồ theo nhóm open; ghi nhận chênh lệch | BA, dev |
| V16 | Cấu hình nhóm bước không có ràng buộc ở DB (chỉ có khóa ngoại) | DB chỉ có khóa ngoại, không thấy ràng buộc duy nhất cho node-nhóm hay kiểm scope theo node. Chưa biết có ràng buộc ở tầng Python không; chưa thử lưu cấu hình sai (cần môi trường thử) | TC-18 | TC-18 kiểm lúc chạy | Dev: nên thêm ràng buộc cho CF-01, CF-04, CF-05 |
| V17 | Thứ tự nhóm `open` lệch thứ tự duyệt của node | Node: CV Kế toán 18, Kế toán trưởng 19, KSCP 20. Sequence nhóm: KSCP 30, CV Kế toán 40, Kế toán trưởng 50, nên ô Bước duyệt và biểu đồ xếp KSCP trước | TC-18 (CF-09), TC-16 | Chỉ ghi nhận; chưa assert thứ tự biểu đồ theo bước duyệt tuyệt đối | BA chốt thứ tự đúng quy trình |
| V18 | Bộ lọc công ty (BA 3.1, `cids`) chưa có case | Chưa biết tài khoản test có nhiều công ty không | Không có case | Tập S lấy công ty hiện tại của phiên | Người dùng |
| V19 | DOM của dashboard chưa xác minh | Test viết khi chưa xem DOM: đọc theo chữ hiển thị (nhãn thẻ, bộ lọc, tab, tiêu đề biểu đồ), chỉ bảng dùng class `o_payment_dossier_table`. Chưa biết cách đọc giá trị từng cột biểu đồ, phần Quá hạn (cam), nút chuyển trang | Mọi case có màn hình | Lần chạy live đầu chỉnh mục "Đọc màn hình" trong file test | Tester |

Chưa kiểm trên màn hình (không phải vấn đề của BA, cần chạy thử): mở dropdown Nhóm dự án, Dự án, Nhóm thụ hưởng, Đối tượng thụ hưởng; tìm kiếm trong 2 bảng tổng hợp (TC-09, TC-10); lọc Tạm hoãn = Không; ô Bước duyệt khi có nhóm không selectable (CF-10); lưu cấu hình sai để xem hệ thống có chặn không (V16, cần môi trường thử).

## 6. Thứ tự làm tiếp

1. Đã viết test cho mọi case (case phân quyền bỏ khỏi phạm vi theo yêu cầu); TC-11, TC-13, TC-14 đã chạy live trên hotfix.
2. BA trả lời V2, V3 để mở khóa TC-04 (Dự án), TC-09; V5 để TC-14 phủ nốt hồ sơ công nợ bút toán nhiều dòng và loại tỷ giá nhập tay.
4. BA chốt V13, V14, V15, V17 để chuyển phần Ghi nhận của TC-17 và CF-09 thành Assert; dev xem V16.
