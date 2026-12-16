# Scenario kiểm thử: Đối soát công nợ phải thu, phải trả (account.ar.ap.reconciliation)

- Tài liệu nguồn: `TASK_14715_AR_AP_REVIEW_V1_1.md` (task 14715, bản review v1.1 ngày 11/12/2026)
- Kiểm chứng trên: https://integration.cc1.vn, database `integration_cc1_261207`, ngày 2026-12-11 (chỉ đọc: DOM, XML-RPC `search_read`/`read`)
- File test: `tests/ar_ap_reconciliation/test_ar_ap_reconciliation.py`
- Menu: `menus/accounting.json` (Kế Toán > Đối Soát Công Nợ; ir.actions.client 4702, menu 2384)
- Trạng thái: **Nháp** — chờ BA/QA Lead duyệt. AR-01..AR-36 là **bộ chỉ đọc** (không bấm "Đối soát", không tạo/sửa dữ liệu). AR-37..AR-44 là **nhóm ghi**, tắt mặc định (mục 6).

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo | Dùng trong test |
|---|---|---|---|
| Ngôn ngữ nhãn | Tiếng Anh (Receivable, Payable, All partners, Reconcile…) | Tiếng Việt: Phải thu, Phải trả, Tất cả đối tượng, Đối soát, Bỏ chọn, Xóa lọc | Nhãn tiếng Việt |
| Tên menu | "AR - AP Reconciliation" | Menu 2384 `Accounting/AR - AP Reconciliation`, không gắn nhóm. Ctrl+K của DB này không tìm ra app Kế Toán nên test mở bằng `path` `/web#action=ar_ap_reconciliation` | `menus/accounting.json` (có `path`) |
| Locator | `.o_ar_ap_reco`, `.o_ar_ap_row`, `button.o_select_menu_toggler`, `.btn-group[aria-label="Reconciliation mode"]` | Đúng như tài liệu; panel Nợ có `.o_ar_ap_pane_head_debit`; panel Có là `.card.h-100` có `.card-header` còn lại | Dùng đúng các class này |
| Dòng ↔ AML id | Không có thuộc tính | Dòng chỉ có class; có số bút toán (`<strong>`) và số "Còn lại chưa cấn trừ" | Nhận dòng theo (số bút toán, số tiền), đã đối chiếu RPC; mơ hồ thì không click |
| Account mặc định | 131101001 | `131101001 · Phải thu ngắn hạn KH : HĐ Xây Lắp - KL thực hiện (VND)` (id 8873, công ty 1); không có "Tất cả" | `ODOO_TEST_AR_ACCOUNT`, `ODOO_TEST_AP_ACCOUNT` (common.env) |
| Bên Nợ / Có của dòng | Nợ dương, Có âm theo residual | **Theo trường `debit`**: dòng có `debit ≠ 0` ở bên Nợ, còn lại bên Có. 10 dòng có `debit=0, credit<0, residual>0` (Storno) bị đặt ở bên Có. Khớp KPI: Nợ 560 dòng / 8.846.816.971.172, Có 893 dòng / 7.080.065.194.886 | Oracle KPI tính theo quy tắc này |
| Bộ lọc Đối tác | Giới hạn 200 đối tượng (L01) | Dropdown có đúng 200 đối tượng + "Tất cả đối tượng", xếp theo tên | Chọn đối tượng đứng đầu bảng chữ cái; không có trong dropdown → `MasterDataError`-style skip nêu L01 |
| Thông báo khi chọn thiếu bên | "Select debit and credit lines of the same partner." | `Chọn các dòng Nợ và Có của cùng một đối tượng.` (chưa chọn); `Chọn ít nhất một dòng bên Có.` (chỉ chọn Nợ) | Đọc và in ra; assert theo số, không assert chữ chưa xác minh |
| Server | `get_lines`, `get_kpis`, `get_summary`, `get_history`, `get_filter_options`, `reconcile(payload={mode, debit_lines:[{id,amount}], credit_lines:[...]})` (đọc từ JS của màn hình); `PAGE_SIZE` = 80 | Đúng; Lịch sử cắt ở 200 dòng (`truncated`), id `PR-n` = `account.partial.reconcile.id` | Oracle vẫn tính từ `account.move.line`; chỉ dùng `reconcile` ở nhóm ghi |
| Quyền | 1 menu dưới Accounting (đã chốt) + nhóm quyền | 1 menu dưới Accounting; ACL `ar_ap_reconciliation_manager` **không gắn nhóm** và cho đọc/ghi/tạo/xóa mọi người dùng | AR-31..33 |
| Offset / write-off | Đã bỏ 17/11 | Có ô "Giữ phần còn lại trên dòng (đối soát một phần)" | Không test (OUT-PENDING TC39–41) |
| Thời gian tải | 5–35 s | ~15 s lần đầu | Chờ ổn định, tối đa 90 s |

## 2. Master data

Không tự tạo bản ghi (bộ nền chỉ đọc). Đối tượng thật dò qua XML-RPC (`resolve_reconciliation_data` trong `master_data.py`): đã vào sổ, chưa đối soát, VND, tên đủ duy nhất (`ilike` ≤ 7), số nguyên ≥ 1.000, khóa (số bút toán, số tiền) không trùng.

| Hằng số | Model | Giá trị | Có sẵn / tự tạo |
|---|---|---|---|
| Tài khoản Phải thu | account.account | `ODOO_TEST_AR_ACCOUNT` = 131101001 | Có sẵn (common.env) |
| Tài khoản Phải trả | account.account | `ODOO_TEST_AP_ACCOUNT` = 331101001 | Có sẵn (common.env) |
| Đối tượng 1–1, 1–n, n–1, n–n | res.partner | Dò lúc chạy theo từng dạng | Có sẵn |

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên | TC trong task |
|---|---|---|---|---|---|
| AR-01 | test_open_from_menu | Mở màn hình từ menu Kế Toán | Luồng chính | Cao | TC01 |
| AR-02 | test_default_screen_receivable | Màn hình mặc định: Phải thu, 1 tài khoản | Trạng thái | Cao | TC02 |
| AR-03 | test_switch_to_payable | Đổi sang Phải trả | Luồng chính | Cao | TC03 |
| AR-04 | test_kpi_receivable_matches_aml | KPI Phải thu khớp account.move.line | Số liệu | Cao | TC13, TC16 |
| AR-05 | test_kpi_payable_matches_aml | KPI Phải trả khớp account.move.line | Số liệu | Cao | TC14, TC16 |
| AR-06 | test_filter_partner | Lọc theo đối tượng | Luồng chính | TB | TC04 |
| AR-07 | test_select_one_debit_one_credit | Chọn 1 Nợ – 1 Có (1–1) | Luồng chính | Cao | TC18 |
| AR-08 | test_select_one_debit_many_credits | Chọn 1 Nợ – nhiều Có (1–n) | Luồng chính | Cao | TC19 |
| AR-09 | test_select_many_debits_one_credit | Chọn nhiều Nợ – 1 Có (n–1), Phải trả | Luồng chính | Cao | TC20 |
| AR-10 | test_block_many_to_many | Chặn n–n | Âm | TB | TC21 |
| AR-11 | test_block_different_partners | Chặn khác đối tượng | Âm | TB | TC22 |
| AR-12 | test_clear_selection | Bỏ chọn | Trạng thái | TB | TC27 |

| AR-13 | test_filter_cascade | Bộ lọc phụ thuộc; đổi lọc bỏ dòng đang tick | Trạng thái | TB | TC06 |
| AR-14 | test_contract_by_mode | Hợp đồng / đơn hàng theo chế độ | Luồng chính | TB | TC07 |
| AR-15 | test_filter_ipc | Lọc đợt nghiệm thu IPC | Luồng chính | Thấp | TC08 |
| AR-16 | test_account_filter | Đổi tài khoản; danh sách tài khoản | Số liệu | TB | TC09 |
| AR-17 | test_search | Tìm theo số bút toán | Luồng chính | TB | TC10 |
| AR-18 | test_show_fully_reconciled | Hiện cả dòng đã đối soát hết | Trạng thái | Thấp | TC11 |
| AR-19 | test_clear_filters | Xóa lọc | Trạng thái | Thấp | TC12 |
| AR-20 | test_line_card | Thẻ dòng khớp account.move.line | Số liệu | TB | TC15 |
| AR-21 | test_scope_matches_aml | Tập dòng của đối tượng khớp sổ cái | Số liệu | Cao | TC16 |
| AR-22 | test_load_more | Tải thêm đến hết | Luồng chính | Thấp | TC17 |
| AR-23 | test_amount_input | Sửa ô số tiền cấn trừ (nhỏ hơn, vượt trần, 0, rỗng, âm, chữ, lẻ) | Âm | TB | TC24 |
| AR-24 | test_storno_observation | Dòng Storno (ghi nhận) | Ghi nhận | Thấp | TC25 |
| AR-25 | test_select_all | Ô tick đầu khối | Luồng chính | Thấp | TC26 |
| AR-26 | test_partner_beyond_200 | Đối tượng ngoài 200 đối tượng đầu | Lỗi đã biết L01 | TB | TC05 |
| AR-27 | test_summary_tree | Tổng hợp: cấu trúc cây | Trạng thái | Thấp | TC35 |
| AR-28 | test_summary_totals | Tổng hợp: Tổng cộng khớp sổ cái | Số liệu | TB | TC36 |
| AR-29 | test_summary_drilldown | Tổng hợp: Đối soát theo cấp | Luồng chính | TB | TC37 |
| AR-30 | test_history | Lịch sử khớp account.partial.reconcile | Số liệu | TB | TC38 |
| AR-31 | test_menus | Màn hình chỉ có một menu dưới Accounting | Cấu hình | Cao | TC42 |
| AR-32 | test_roles | Quyền Project / Purchase / Sales User | GAP-AC | Cao | TC43 |
| AR-33 | test_unauthorized | Quyền truy cập model (ACL không gắn nhóm) | Bảo mật | Cao | TC44 (phần ACL) |
| AR-34 | test_volume | Dữ liệu lớn Phải trả: tải hết, khớp KPI | Số liệu | Thấp | TC48 |
| AR-35 | test_mixed_currency_by_amount | Khác tiền tệ gốc: cấn trừ theo số tiền Nợ/Có đã quy đổi VNĐ (UI, không bấm Đối soát) | Luồng chính | TB | TC50 (phần UI) |
| AR-46 | test_every_account_kpi | KPI khớp sổ cái ở mọi tài khoản trong ô Tài khoản (Phải thu và Phải trả, tối đa 40 mỗi chế độ) | Số liệu | Cao | TC52 |
| AR-47 | test_journal_items_cross_check | Đối chiếu số dòng và tổng Nợ, Có với menu Journal Items (lọc Đã vào sổ + Chưa đối chiếu) | Số liệu | Cao | TC53 |
| AR-48 | test_journal_items_by_partner | Đối chiếu theo vài đối tượng mẫu: màn hình đối soát, Journal Items, sổ cái | Số liệu | TB | TC54 |
| AR-49 | test_partnerless_lines | Dòng không có đối tác: Journal Items nhóm theo Đối tác khớp sổ cái | Số liệu | TB | TC55 |
| AR-45 | test_search_keeps_selection | Tìm hóa đơn không làm mất các dòng đã tick (bug đang có: test đỏ) | Lỗi đã biết | Cao | TC51 |
| AR-36 | test_closed_period_observation | Kỳ khóa sổ (ghi nhận, bỏ qua kèm số liệu) | Ghi nhận | Thấp | TC49 |
| AR-37 | test_write_one_one | Đối soát 1–1 (GHI) | Luồng chính | Cao | TC28 |
| AR-38 | test_write_partial | Đối soát một phần (GHI) | Luồng chính | Cao | TC29 |
| AR-39 | test_write_one_many | Đối soát 1–n (GHI) | Luồng chính | Cao | TC30 |
| AR-40 | test_write_many_one | Đối soát n–1 (GHI, lỗi L14) | Luồng chính | Cao | TC30 |
| AR-41 | test_write_repeat | Cấn trừ nhiều lần một dòng (GHI) | Luồng chính | TB | TC31 |
| AR-42 | test_write_payable | Đối soát Phải trả 1–1, 1–n, n–1 (GHI) | Luồng chính | Cao | TC32 |
| AR-43 | test_server_rules | Server từ chối payload sai (GHI) | Âm | Cao | TC33 |
| AR-44 | test_concurrency | Hai phiên cùng cấn trừ (GHI) | Âm | Cao | TC34 |

Không viết: TC39–41 (OUT-PENDING), TC45–47 (GAP-OPEN, chưa có kỳ vọng), TC44 phần đăng nhập user ngoài nhóm (cần tài khoản riêng), TC49–50 phần ghi (chính sách chưa chốt).

## 4. Chi tiết từng test case

Mọi case: mở menu, chờ hết tải (KPI và danh sách không đổi trong hai lần đọc liên tiếp). Số kỳ vọng tính lúc chạy từ `account.move.line`, không ghi cứng.

### AR-01 — Mở màn hình từ menu Kế Toán (`test_open_from_menu`)
- Bước: Mở menu Kế Toán > Đối Soát Công Nợ; chờ tải xong.
- Kết quả: có tiêu đề "Đối soát công nợ", 2 nút chế độ (Phải thu, Phải trả), 5 bộ lọc (Đối tác, Dự án, Hợp đồng / đơn hàng, Đợt nghiệm thu IPC, Tài khoản), 3 tab (Đối soát, Tổng hợp theo dõi công nợ, Lịch sử).

### AR-02 — Màn hình mặc định (`test_default_screen_receivable`)
- Kết quả: "Phải thu" đang chọn (btn-primary); Tài khoản bắt đầu bằng mã Phải thu; Đối tác "Tất cả đối tượng"; chưa chọn dòng nào (Nợ/Có đã chọn = 0 dòng); nút "Đối soát" tắt; 4 thẻ KPI.

### AR-03 — Đổi sang Phải trả (`test_switch_to_payable`)
- Bước: bấm "Phải trả".
- Kết quả: "Phải trả" đang chọn; Tài khoản đổi sang mã Phải trả; KPI đổi theo (Còn phải trả); chưa chọn dòng.

### AR-04, AR-05 — KPI khớp AML (`test_kpi_receivable_matches_aml`, `test_kpi_payable_matches_aml`)
- Oracle: dòng đã vào sổ, chưa đối soát hết, đúng tài khoản/công ty; bên Nợ = dòng có `debit ≠ 0`, tổng = Σ residual; bên Có = các dòng còn lại, tổng = −Σ residual; Còn phải thu/trả = Nợ − Có.
- Kết quả: thẻ "Bên Nợ chưa đối soát", "Bên Có chưa đối soát" (số tiền và số dòng), "Còn phải thu/trả" khớp oracle; tiêu đề panel "BÊN NỢ · n dòng" / "BÊN CÓ · n dòng" khớp số dòng.
- Lưu ý: số liệu thật có thể đổi nếu người khác đối soát trong lúc chạy; lệch thì chạy lại (tài liệu: BLOCKED_DATA_CHANGED).

### AR-06 — Lọc theo đối tượng (`test_filter_partner`)
- Dữ liệu: đối tượng dạng 1–n (đầu danh sách), có trong dropdown.
- Kết quả: ô Đối tác hiện đúng tên; KPI Nợ/Có bằng số dòng và số tiền của đối tượng đó theo oracle; mọi dòng hiển thị là của đối tượng đó.

### AR-07 — 1 Nợ – 1 Có (`test_select_one_debit_one_credit`)
- Dữ liệu: đối tượng dạng 1–1. Bước: lọc đối tượng, tick dòng Nợ rồi dòng Có (nhận dòng theo số bút toán + số tiền).
- Kết quả: "Bên Nợ đã chọn (1 dòng)" = residual Nợ; "Bên Có đã chọn (1 dòng)" = |residual Có|; "Chênh lệch" = Nợ − Có; "Cấn trừ lần này" = min(Nợ, Có); nút "Đối soát" bật; mỗi dòng có ô số tiền = Cấn trừ lần này. **Không bấm Đối soát.**

### AR-08 — 1 Nợ – nhiều Có (`test_select_one_debit_many_credits`)
- Dữ liệu: đối tượng dạng 1–n. Tick Nợ rồi toàn bộ dòng Có.
- Kết quả: tổng đã chọn đúng; Cấn trừ lần này = min(Nợ, ΣCó); tổng ô số tiền bên Có = tổng ô số tiền bên Nợ = Cấn trừ lần này; từng ô ≤ residual của dòng.

### AR-09 — Nhiều Nợ – 1 Có, Phải trả (`test_select_many_debits_one_credit`)
- Như AR-08 trên chế độ Phải trả, dạng n–1. (Lỗi L14 chỉ lộ khi bấm Đối soát: thuộc bộ ghi, chưa chạy.)

### AR-10 — Chặn n–n (`test_block_many_to_many`)
- Dữ liệu: đối tượng dạng n–n. Tick 1 dòng Nợ và 1 dòng Có, rồi tick thêm dòng Nợ thứ hai.
- Kết quả: sau 1 Nợ + 1 Có hợp lệ; sau khi thêm Nợ thứ hai, các dòng bên Có còn lại không chọn thêm được hoặc "Cấn trừ lần này" = 0 / nút "Đối soát" tắt khi thành n–n (quy tắc: chỉ cho 1–1, 1–n, n–1). <xác minh> hành vi chính xác (khóa checkbox hay báo lỗi): case in ra quan sát, assert nút "Đối soát" tắt khi có ≥ 2 Nợ và ≥ 2 Có.

### AR-11 — Chặn khác đối tượng (`test_block_different_partners`)
- Dữ liệu: danh sách mặc định (Tất cả đối tượng); chọn dòng Nợ và dòng Có thuộc hai đối tượng khác nhau đang hiện.
- Kết quả: "Cấn trừ lần này" = 0 và nút "Đối soát" tắt; có thông báo (chữ chưa xác minh, chỉ in ra).

### AR-12 — Bỏ chọn (`test_clear_selection`)
- Bước: chọn 1 Nợ + 1 Có (dạng 1–1), bấm "Bỏ chọn".
- Kết quả: Nợ/Có đã chọn = 0 dòng; Cấn trừ lần này 0; ô số tiền biến mất; nút "Đối soát" tắt.

### AR-13..AR-36 — nhóm chỉ đọc bổ sung

| Case | Bước | Kết quả mong đợi |
|---|---|---|
| AR-13 | Tick dòng Nợ đầu, rồi chọn một đối tượng | Số dòng đã chọn về 0; Dự án / Hợp đồng / IPC về "Tất cả…"; lựa chọn các ô này sau khi lọc là tập con của trước khi lọc |
| AR-14 | Đọc danh sách hợp đồng ở Phải thu, lọc lần lượt vài hợp đồng đến khi có dòng; đổi sang Phải trả đọc lại | Mọi dòng mang tên hợp đồng đã lọc; KPI ≤ ban đầu; hai danh sách khác nhau và không rỗng |
| AR-15 | Như AR-14 với đợt IPC | Mọi dòng mang tên đợt IPC đã lọc |
| AR-16 | Mở ô Tài khoản; chọn tài khoản VND thứ hai | Có tài khoản mặc định; KPI khớp sổ cái của tài khoản vừa chọn. Ghi nhận danh sách có cả tài khoản không phải công nợ (L10) |
| AR-17 | Gõ số bút toán của một dòng; rồi xóa | Dòng sổ cái có số đó đều hiện, mọi dòng hiện chứa từ khóa; xóa ô thì KPI như đầu |
| AR-18 | Tick "Hiện cả dòng đã đối soát hết"; bỏ tick | KPI không đổi; số dòng không giảm, hiện dòng `o_ar_ap_row_done` nếu sổ cái có dòng đã đối soát hết; bỏ tick thì số dòng về như đầu |
| AR-19 | Lọc đối tượng, gõ ô tìm, bấm Xóa lọc | Đối tác, Dự án, Hợp đồng, IPC, ô tìm về mặc định; Tài khoản về mặc định; KPI như đầu |
| AR-20 | Lọc đối tượng 1–1, đọc thẻ dòng Nợ và Có | Thẻ chứa số bút toán, ngày dd/mm/yyyy, "TK <mã>", tên đối tượng và diễn giải của `account.move.line` |
| AR-21 | Lọc đối tượng, đọc hai bên | Tập (số bút toán, số tiền) mỗi bên bằng tập sổ cái của đối tượng |
| AR-22 | Bấm Tải thêm đến hết ở bên Nợ rồi bên Có | Số dòng mỗi bên bằng số dòng trên KPI; KPI không đổi |
| AR-23 | Tick 1 Nợ + 1 Có, nhập vào ô số tiền: nhỏ hơn trần, vượt trần, 0, rỗng, -5, "abc", số lẻ | Cấn trừ lần này luôn trong [0, trần]: nhỏ hơn = đúng số nhập; vượt trần = trần; 0 / rỗng / âm / chữ = 0 và nút Đối soát tắt; số lẻ làm tròn theo tiền tệ (VND không có lẻ) |
| AR-24 | Tìm một dòng Storno (`debit=0`, `credit<0`, residual>0) | Dòng hiện ở một bên; ghi nhận bên và số tiền (chính sách L09 chưa chốt nên không assert bên) |
| AR-25 | Lọc đối tượng n–1 ở Phải trả, tick đầu khối bên Nợ, bỏ tick | Số dòng Nợ đã chọn = số dòng Nợ của đối tượng, tổng khớp; bỏ tick về 0 |
| AR-26 | Lấy đối tượng có dòng chưa đối soát nhưng không có trong 200 tên đầu, tìm trong ô Đối tác | **Chọn được** (kỳ vọng). Hiện không chọn được: lỗi L01, test đỏ cho tới khi sửa |
| AR-27 | Mở tab Tổng hợp | Tiêu đề cây, 6 cột, cấp 0–4 không nhảy cấp, mỗi cấp một mức thụt lề tăng dần (L05), có dòng "Tổng cộng theo bộ lọc" |
| AR-28 | Đọc dòng Tổng cộng | Còn lại chưa cấn trừ = Nợ sổ cái; Tiền thu / ứng chưa cấn trừ = Có sổ cái; Còn phải thu = Nợ − Có; mỗi cột bằng tổng các dòng cấp 0 |
| AR-29 | Bấm Đối soát ở dòng cấp 0 đầu tiên | Sang tab Đối soát; KPI khớp sổ cái của đối tượng đó (ghi nhận ô Đối tác, vì L01) |
| AR-30 | Mở tab Lịch sử | 8 cột đúng tên; số dòng = số trên tab (tối đa 200); 8 dòng đầu: Thành tiền = `account.partial.reconcile.amount`, Trạng thái "Đã đối soát hết" khi cả hai dòng Nợ và Có đã `reconciled`, ngược lại "Đối soát một phần" |
| AR-31 | Đọc menu của client action 4702 | Đúng một menu, nằm dưới Accounting (đã chốt, không có menu ở Purchase / Construction / Sales) |
| AR-32 | Đọc ACL | Mỗi nhóm User của Project, Purchase, Sales có ACL đọc riêng. **Hiện không có** (chỉ được đọc nhờ ACL không gắn nhóm): test đỏ (GAP-AC) |
| AR-33 | Đọc ACL | Không có ACL không gắn nhóm cấp quyền đọc/ghi/tạo/xóa. **Hiện có** `ar_ap_reconciliation_manager`: test đỏ (FAIL-GATE) |
| AR-34 | Phải trả, Tất cả đối tượng, tải hết hai bên | Số dòng khớp KPI; ghi thời gian tải (chưa có SLA) |
| AR-35 | Tìm đối tượng có dòng Nợ và dòng Có khác tiền tệ; tick hai dòng | Số liệu đã quy đổi về VNĐ nên không chặn: Nợ/Có đã chọn, Chênh lệch, Cấn trừ lần này khớp số tiền ghi nhận Nợ/Có; nút Đối soát bật; bỏ qua nếu không có dữ liệu hoặc L01 |
| AR-46 | Ở mỗi chế độ, mở ô Tài khoản, chọn lần lượt từng tài khoản | Số dòng và số tiền Nợ, Có, Còn lại khớp `account.move.line` của từng tài khoản (dòng đã vào sổ, chưa đối soát, số còn lại khác 0) |
| AR-47 | Đọc KPI tài khoản mặc định; mở Journal Items, lọc tài khoản + Đã vào sổ + Chưa đối chiếu; hiện hết dòng; đọc bộ đếm trang và chân danh sách | Số dòng Journal Items = sổ cái = Nợ + Có trên màn hình đối soát; tổng Nợ, Có ở chân danh sách = Σ debit, Σ credit của sổ cái (tổng gốc của dòng, khác số còn lại trên màn hình khi có đối soát một phần). Dòng `reconciled=False` nhưng còn lại 0 không tính (ghi nhận số dòng) |
| AR-48 | Với 2 đối tượng mẫu mỗi chế độ (tên duy nhất, có trong bộ lọc Đối tác): đọc KPI màn hình; mở Journal Items lọc thêm đối tác | KPI màn hình = sổ cái theo đối tượng; số dòng và tổng Nợ, Có của Journal Items = sổ cái; số dòng Journal Items = Nợ + Có của màn hình |
| AR-49 | Mở Journal Items nhóm theo Đối tác (lật hết trang nhóm) | Số dòng từng nhóm = sổ cái; nhóm "Không có" = số dòng không có đối tác (hiện 11 mỗi tài khoản); tổng các nhóm = tổng sổ cái = KPI màn hình. Hai đối tác trùng tên là hai nhóm, được cộng chung |
| AR-45 | Lọc đối tượng một Nợ một Có; tick dòng Nợ; gõ số bút toán dòng Có vào ô tìm; tick dòng Có; xóa ô tìm | Sau khi tìm vẫn còn 1 dòng Nợ đã chọn; chọn xong có 1 Nợ + 1 Có, nút Đối soát bật; xóa ô tìm thì hai dòng vẫn tick. **Hiện ô tìm làm mất các dòng đã tick**: test đỏ cho tới khi sửa |
| AR-36 | Đọc `*_lock_date` của công ty | Bỏ qua kèm số liệu: chính sách kỳ khóa sổ chưa chốt (điểm mở #7) |

## 5. Điểm cần BA xác nhận

- Quy tắc Nợ/Có theo trường `debit` (10 dòng Storno ở bên Có) cần BA xác nhận là đúng thiết kế (L09/L11).
- Bộ lọc Đối tác chỉ liệt kê 200 đối tượng (L01). Các test chọn đối tượng đều dò đối tượng nằm trong 200 tên đầu; AR-26 kiểm riêng lỗi này và đỏ cho tới khi sửa.
- AR-32..33 (phân quyền) được bỏ qua theo yêu cầu (`pytest.mark.skip`).
- Offset, write-off, tự phân bổ lại, account "Tất cả" (TC39–41) = OUT-PENDING, không viết.
- TC49 (kỳ khóa sổ) và phần ghi của TC50 (ngoại tệ): chờ chính sách.

## 6. Nhóm ghi (AR-37..AR-44)

Không bao giờ chạy trên dòng thật. Chỉ chạy khi **cả bốn** biến trong `common.env` / `.env` được điền; thiếu thì skip `BLOCKED_APPROVAL`:

| Biến | Ý nghĩa |
|---|---|
| `ODOO_TEST_AR_AP_WRITE_DB` | Tên DB QA đã duyệt; phải trùng `ODOO_DB` đang dùng |
| `ODOO_TEST_AR_AP_QA_PARTNER` | Tên đối tượng QA (chứa `QA14715`, đúng 1 bản ghi, có trong dropdown Đối tác) |
| `ODOO_TEST_AR_AP_QA_JOURNAL` | Mã sổ nhật ký chung do kế toán chỉ định |
| `ODOO_TEST_AR_AP_QA_COUNTER_ACCOUNT` | Mã tài khoản đối ứng trung gian do kế toán chỉ định |

Mỗi case tạo bút toán VND với diễn giải `QA14715-<MMDDHHMMSS>-<case>-<D|C><n>`, ngày giảm dần để dòng cũ đứng trước, post qua XML-RPC, chọn dòng trên màn hình theo (số bút toán, số tiền), bấm Đối soát rồi đọc lại `amount_residual` và `account.partial.reconcile`. Số liệu theo bảng 3.2 của task (1.000.000 / 600.000...). Bộ test **không dọn**: dòng đã đối soát không xóa được an toàn, cần restore snapshot DB QA sau mỗi lượt (mục 3.3 của task). Mã chưa chạy thử trên DB QA nào.
