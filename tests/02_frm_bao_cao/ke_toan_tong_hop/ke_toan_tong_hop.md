# Scenario kiểm thử: Nhóm Kế toán tổng hợp (wizard, account.report)

- Phạm vi: 11 báo cáo trong menu **Kế toán > Báo cáo > Kế toán tổng hợp** (theo `tests/02_frm_bao_cao/README.md`):
  1. Sổ nhật ký chung (S03a-DN) — action 2339, `l10n_vn.s03adn`
  2. Sổ cái tài khoản (S03b-DN) — action 2340, `l10n_vn.s03bdn`
  3. Sổ cái — action 2327, report_id 9
  4. Sổ chi tiết tài khoản (S38-DN) — action 2338, `l10n_vn.s38dn`
  5. Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 — action 3513, `l10n_vn_cc1.s38dn.wizard`
  6. Bảng kê chứng từ (S42a-DN) — action 3618, report_id 61
  7. Bảng kê chứng từ theo tài khoản đối ứng — action 3629, `account.counterpart.report.wizard`
  8. Sổ tổng hợp chữ T của một tài khoản — action 3616, `t.account.summary.wizard`
  9. Bảng kê chứng từ theo hợp đồng — action 3627, report_id 67
  10. Chứng từ ghi sổ (S02a-DN) — action 3167, report_id 25
  11. Nhật ký – Chứng từ, Bảng kê (S05-DN) — action 3171, `l10n_vn.s05dn`
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/ke_toan_tong_hop/test_ke_toan_tong_hop.py`
- Trạng thái: Nháp — đã chạy đủ 11 case: 7 đạt, 4 không đạt

## 0. Quy tắc hiệu năng (áp dụng cho mọi test case ở mục 3, 4)

Tính giờ bắt đầu đúng từ lúc **bấm**. Không tính thời gian mở menu, mở hộp thoại hay nhập điều
kiện. Báo cáo mở thẳng ra màn hình (không qua hộp thoại) thì **lần mở báo cáo cũng tính giờ**,
cùng ngưỡng 2 phút, vì lúc đó hệ thống đã tải số liệu. Ngoài ra tính ở 2 thao tác sau:

1. **Bấm "Xem báo cáo"** — báo cáo `account.report` là lúc bấm "Áp dụng" sau khi chọn kỳ; wizard là lúc bấm nút xem. Đo tới khi báo cáo hiện xong đúng kỳ vừa chọn.
2. **Bấm "In"** — lúc bấm nút xuất file, tách riêng PDF và Excel. Đo tới khi trình duyệt bắt đầu tải file.

Ngưỡng: **120 giây** cho mỗi lần bấm. Mỗi kỳ đo một lần. Quá ngưỡng thì case **không đạt**.

<!-- BANG_THOI_GIAN -->

### Số liệu baseline (kỳ đầu tiên, giây)

| Báo cáo | Action | Xem báo cáo | In PDF | In Excel |
|---|---|---|---|---|
| Sổ nhật ký chung (S03a-DN) | 2339 | ⚠️ lỗi | ⚠️ > 120 | 58.05 |
| Sổ cái tài khoản (S03b-DN) | 2340 | 1.78 | 9.06 | 1.22 |
| Sổ cái | 2327 | 2.39 | 7.28 | 1.05 |
| Sổ chi tiết tài khoản (S38-DN) | 2338 | 5.67 | 27.24 | 2.89 |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | 3513 | 1.34 | 3.31 | 0.61 |
| Bảng kê chứng từ (S42a-DN) | 3618 | 1.05 | 3.51 | 0.66 |
| Bảng kê chứng từ theo tài khoản đối ứng | 3629 | 44.25 | 3.33 | 0.47 |
| Sổ tổng hợp chữ T của một tài khoản | 3616 | 38.06 | 3.44 | 0.55 |
| Bảng kê chứng từ theo hợp đồng | 3627 | ⚠️ > 120 | — | — |
| Chứng từ ghi sổ (S02a-DN) | 3167 | 24.55 | ⚠️ 136.84 | 102.95 |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | 3171 | 0.80 | 5.28 | 0.69 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ nhật ký chung (S03a-DN) | ⚠️ lỗi | — | — | — |
| Sổ cái tài khoản (S03b-DN) | 1.78 | 1.88 | 2.08 | 2.30 |
| Sổ cái | 2.39 | 3.08 | 3.05 | 2.94 |
| Sổ chi tiết tài khoản (S38-DN) | 5.67 | 8.50 | 10.76 | 15.11 |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | 1.34 | 1.36 | 1.34 | 1.47 |
| Bảng kê chứng từ (S42a-DN) | 1.05 | 1.09 | 1.03 | 1.11 |
| Bảng kê chứng từ theo tài khoản đối ứng | 44.25 | 39.73 | 41.17 | 40.61 |
| Sổ tổng hợp chữ T của một tài khoản | 38.06 | 37.33 | 39.16 | 37.78 |
| Bảng kê chứng từ theo hợp đồng | ⚠️ > 120 | — | — | — |
| Chứng từ ghi sổ (S02a-DN) | 24.55 | 64.77 | 82.44 | ⚠️ > 120 |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | 0.80 | 0.88 | 1.20 | 0.84 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ nhật ký chung (S03a-DN) | ⚠️ > 120 | — | — | — |
| Sổ cái tài khoản (S03b-DN) | 9.06 | 10.78 | 11.48 | 12.00 |
| Sổ cái | 7.28 | 6.06 | 6.34 | 6.12 |
| Sổ chi tiết tài khoản (S38-DN) | 27.24 | — | — | — |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | 3.31 | 3.78 | 3.80 | 4.14 |
| Bảng kê chứng từ (S42a-DN) | 3.51 | 3.81 | 4.33 | 4.12 |
| Bảng kê chứng từ theo tài khoản đối ứng | 3.33 | 3.70 | 3.89 | 4.11 |
| Sổ tổng hợp chữ T của một tài khoản | 3.44 | 3.58 | 3.73 | 3.72 |
| Bảng kê chứng từ theo hợp đồng | — | — | — | — |
| Chứng từ ghi sổ (S02a-DN) | ⚠️ 136.84 | — | — | — |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | 5.28 | 4.80 | 5.26 | 4.67 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ nhật ký chung (S03a-DN) | 58.05 | ⚠️ 177.20 | — | — |
| Sổ cái tài khoản (S03b-DN) | 1.22 | 1.16 | 1.64 | 1.75 |
| Sổ cái | 1.05 | 1.12 | 1.36 | 1.47 |
| Sổ chi tiết tài khoản (S38-DN) | 2.89 | 4.28 | 6.01 | 7.09 |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | 0.61 | 0.66 | 0.69 | 0.61 |
| Bảng kê chứng từ (S42a-DN) | 0.66 | 0.67 | 0.66 | 0.67 |
| Bảng kê chứng từ theo tài khoản đối ứng | 0.47 | 0.72 | 0.64 | 0.62 |
| Sổ tổng hợp chữ T của một tài khoản | 0.55 | 0.66 | 0.62 | 0.59 |
| Bảng kê chứng từ theo hợp đồng | — | — | — | — |
| Chứng từ ghi sổ (S02a-DN) | 102.95 | ⚠️ lỗi | — | — |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | 0.69 | 0.53 | 0.59 | 0.61 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_s03adn | Sổ nhật ký chung (S03a-DN) | 10 phút 37 giây | 13/12 08:43 |
| test_s03bdn | Sổ cái tài khoản (S03b-DN) | 2 phút 17 giây | 13/12 08:19 |
| test_so_cai | Sổ cái | 1 phút 19 giây | 13/12 08:22 |
| test_s38dn | Sổ chi tiết tài khoản (S38-DN) | 3 phút 22 giây | 13/12 08:46 |
| test_s38dn_cc1 | Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | 1 phút 09 giây | 13/12 08:21 |
| test_bang_ke_chung_tu | Bảng kê chứng từ (S42a-DN) | 0 phút 59 giây | 13/12 08:23 |
| test_bang_ke_doi_ung | Bảng kê chứng từ theo tài khoản đối ứng | 3 phút 58 giây | 13/12 08:50 |
| test_so_chu_t | Sổ tổng hợp chữ T của một tài khoản | 3 phút 32 giây | 13/12 08:54 |
| test_bang_ke_hop_dong | Bảng kê chứng từ theo hợp đồng | 3 phút 04 giây | 13/12 08:57 |
| test_chung_tu_ghi_so | Chứng từ ghi sổ (S02a-DN) | 16 phút 02 giây | 13/12 13:13 |
| test_s05dn | Nhật ký – Chứng từ, Bảng kê (S05-DN) | 1 phút 13 giây | 13/12 09:19 |

Cộng 11 case chạy trọn: khoảng 48 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Kế toán tổng hợp; tài liệu menu: Báo cáo → Báo cáo kế toán Việt Nam; Báo cáo → Báo cáo kiểm toán; Báo cáo → Báo cáo tổng hợp; Báo cáo → Báo cáo tài chính | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Sổ nhật ký chung (S03a-DN) | wizard (`l10n_vn.s03adn`) | Nút đã bấm: "Xem báo cáo", "In Pdf", "In Excel". File: So_nhat_ky_chung_S03a-DN.xlsx | tên file |
| Sổ cái tài khoản (S03b-DN) | wizard (`l10n_vn.s03bdn`) | Nút đã bấm: "Xem báo cáo", "In", "Xuất Excel". Chọn: account_ids = 111101. File: l10n_vn_xb_account_reports.pdf, Sổ cái S03b-DN.xlsx, Sổ cái (S03b-DN).pdf. Số dư cuối kỳ: Quý 1 1.544.316.855 → cả năm 1.462.500.212 | tiêu đề màn hình, tên file, số ở dòng "Số dư cuối kỳ" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ cái | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_cái.pdf, sổ_cái.xlsx. Dung lượng file theo kỳ: .pdf 155 → 184 KB; .xlsx 28 → 33 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ chi tiết tài khoản (S38-DN) | wizard (`l10n_vn.s38dn`) | Nút đã bấm: "Xem báo cáo trực tiếp", "In", "Xuất Excel". Chọn: account_ids = 131103002. File: l10n_vn_xb_account_reports.pdf, Sổ Chi Tiết Tài Khoản.xlsx. Số dư cuối kỳ: Quý 1 1.387.222.449 → cả năm 25.735.369.458 | tiêu đề màn hình, tên file, số ở dòng "Số dư cuối kỳ" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | wizard (`l10n_vn_cc1.s38dn.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_id = 111101. File: sổ_chi_tiết_tài_khoản_(s38-dn)_-_cc1.pdf, sổ_chi_tiết_tài_khoản_(s38-dn)_-_cc1.xlsx. Số dư nợ cuối kỳ: Quý 1 1.544.316.855 → cả năm 1.462.500.212 | tiêu đề màn hình, tên file, số ở dòng "Số dư nợ cuối kỳ" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê chứng từ (S42a-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". Chọn: bộ lọc Tài khoản = 111101. File: bảng_kê_chứng_từ.pdf, bảng_kê_chứng_từ.xlsx. Dung lượng file theo kỳ: .pdf 47 → 78 KB; .xlsx 9 → 15 KB | tiêu đề màn hình, tên file không phải tên kỹ thuật, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê chứng từ theo tài khoản đối ứng | wizard (`account.counterpart.report.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 111101. File: bảng_kê_chứng_từ_theo_tài_khoản_đối_ứng.pdf, bảng_kê_chứng_từ_theo_tài_khoản_đối_ứng.xlsx. TỔNG CỘNG: Quý 1 8.466.530.024 → cả năm 9.408.190.192 | tiêu đề màn hình, tên file, số ở dòng "TỔNG CỘNG" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ tổng hợp chữ T của một tài khoản | wizard (`t.account.summary.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_id = 131103002. File: sổ_tổng_hợp_chữ_t_của_một_tài_khoản.pdf, sổ_tổng_hợp_chữ_t_của_một_tài_khoản.xlsx. TỔNG PHÁT SINH NỢ: Quý 1 41.204.999.609 → cả năm 168.446.563.182 | tiêu đề màn hình, tên file, số ở dòng "TỔNG PHÁT SINH NỢ:" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê chứng từ theo hợp đồng | account.report | Nút đã bấm: "Áp dụng". File: không tải được file nào | đuôi file |
| Chứng từ ghi sổ (S02a-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: chứng_từ_ghi_sổ_(s02a-dn).xlsx | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | wizard (`l10n_vn.s05dn`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 111101. File: sổ_cái_(dùng_cho_hình_thức_nhật_ký_-_chứng_từ)_(s05-dn).pdf, sổ_cái_(dùng_cho_hình_thức_nhật_ký_-_chứng_từ)_(s05-dn).xlsx. Cộng số phát sinh Nợ: Quý 1 8.466.530.024 → cả năm 9.408.190.192 | tiêu đề màn hình, tên file, số ở dòng "Cộng số phát sinh Nợ" khác nhau giữa kỳ đầu và kỳ cuối |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Tài khoản — nhiều phát sinh nhất | account.account | 111101, dùng cho KTTH-02, KTTH-05, KTTH-06, KTTH-07, KTTH-11 | Có sẵn, chọn lúc chạy |
| Tài khoản — nhiều phát sinh nhất | account.account | 131103002, dùng cho KTTH-04, KTTH-08 | Có sẵn, chọn lúc chạy |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| KTTH-01 | test_s03adn | ⚠️ Sổ nhật ký chung (S03a-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14008 (36 TC, đạt 33), 10140 (đạt 16/16), 12423 (chưa ghi kết quả) |
| KTTH-02 | test_s03bdn | Sổ cái tài khoản (S03b-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| KTTH-03 | test_so_cai | Sổ cái | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| KTTH-04 | test_s38dn | ⚠️ Sổ chi tiết tài khoản (S38-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 8550 (đạt 13/16), 10019 (đạt 18/18), 10944 (đạt 12/20), 14001 |
| KTTH-05 | test_s38dn_cc1 | Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14019 (đạt 26/26), 11499, 15058, 9745 (mẫu S44-DN) |
| KTTH-06 | test_bang_ke_chung_tu | Bảng kê chứng từ (S42a-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 1.4 Bảng kê chứng từ (105 TC, đạt 83) |
| KTTH-07 | test_bang_ke_doi_ung | Bảng kê chứng từ theo tài khoản đối ứng | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Mẫu CC1 S31-DN (đạt 86); bản S31-DN (đạt 3, chưa đạt 9) |
| KTTH-08 | test_so_chu_t | Sổ tổng hợp chữ T của một tài khoản | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 12128 (đạt 42), mẫu S45-DN |
| KTTH-09 | test_bang_ke_hop_dong | ⚠️ Bảng kê chứng từ theo hợp đồng | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 9811 (đạt 15), mẫu CC1 |
| KTTH-10 | test_chung_tu_ghi_so | ⚠️ Chứng từ ghi sổ (S02a-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Chứng từ ghi sổ - biểu mẫu báo cáo (đạt 28) |
| KTTH-11 | test_s05dn | Nhật ký – Chứng từ, Bảng kê (S05-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Sổ cái Nhật ký - Chứng từ (đạt 15, chưa đạt 3), bản biểu mẫu (đạt 10) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (KTTH-01 → KTTH-11)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### KTTH-01 — Sổ nhật ký chung (S03a-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "Xem báo cáo": Báo cáo không hiện ra, trang quay về màn hình cũ. Thông báo trên trang: Kết nối bị mất. Đang cố gắng kết nối lại... / Đã khôi phục kết nối. Bạn đã trực tuyến trở lại.
- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In Pdf": Chờ quá 2 phút vẫn chưa có kết quả — không đạt
- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "In Excel": Mất 177s mới có file, quá 2 phút — không đạt

Chạy lúc 08:32 13/12, ghi nhận một lần.

### KTTH-02 — Sổ cái tài khoản (S03b-DN): lưu ý

Word ghi "Đạt" nhưng PDF Quý 1, lũy kế 3 quý và cả năm có tên kỹ thuật `l10n_vn_xb_account_reports.pdf`: case này chạy trước khi test bắt đầu soát tên kỹ thuật, và không chạy lại (quyết định ngày 13/12/2026).

### KTTH-04 — Sổ chi tiết tài khoản (S38-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In": Tên file "l10n_vn_xb_account_reports.pdf" không đúng báo cáo (cần chứa "Sổ chi tiết tài khoản")

Chạy lúc 08:43 13/12, ghi nhận một lần.

Lượt này còn theo quy tắc cũ (sai tên thì dừng nút đó), nên In PDF của lũy kế 2 quý, 3 quý và cả năm không có số đo. Không chạy lại (quyết định ngày 13/12/2026).

### KTTH-06 — Bảng kê chứng từ (S42a-DN): lưu ý

Phải chọn bộ lọc "Tài khoản" (111101) rồi mới bấm "Áp dụng". Không chọn gì thì quá 4 phút không ra (khảo sát 13/12/2026).

### KTTH-09 — Bảng kê chứng từ theo hợp đồng: ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "Áp dụng": Chờ quá 2 phút vẫn chưa có kết quả — không đạt

Chạy lúc 08:54 13/12, ghi nhận một lần.

### KTTH-10 — Chứng từ ghi sổ (S02a-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "PDF": Mất 125s mới có file, quá 2 phút — không đạt
- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "XLSX": Hệ thống báo lỗi: 413 Request Entity Too Large
- cả năm (Từ 01/01/2026 đến 31/12/2026), nút "Áp dụng": Chờ quá 2 phút vẫn chưa có kết quả — không đạt

Chạy lúc 12:57 13/12, ghi nhận một lần.

Số đo dao động giữa các lần chạy ngày 13/12/2026: in PDF Quý 1 mất 117 đến 137 giây (lần đầu đạt, ba lần sau quá ngưỡng); xem lũy kế 3 quý lúc 146 giây, lúc 82 giây. Số 136,84 giây ở mục 0 gồm cả lúc chờ trang cho bấm nút; thông báo lỗi 125 giây tính từ lúc bấm.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Tài liệu menu (sinh từ mã nguồn) đặt các sổ này ở nhiều menu khác nhau, còn README (lấy từ intranet) gom vào "Kế toán tổng hợp". Nhờ BA xác nhận đường menu dùng trong tài liệu hướng dẫn.
- S03b-DN và S38-DN in PDF: trong các lượt chạy ngày 13/12/2026, có lần ra tên file kỹ thuật `l10n_vn_xb_account_reports.pdf`, có lần ra tên đúng báo cáo. Nhờ dev xác nhận đây là lỗi.
- S42a-DN: bấm "Áp dụng" khi chưa chọn bộ lọc "Tài khoản" thì quá 4 phút không ra (khảo sát 13/12/2026). Chọn tài khoản thì ra trong vài giây. Test hiện chọn 111101. Có bắt buộc người dùng chọn tài khoản không, hay phải ra được khi để trống?
- File QC task 12423 (S03a-DN) lẫn các test case về mẫu UNC ngân hàng. Nhờ kiểm tra lại.
- Sổ cái và Sổ cái tài khoản (S03b-DN) không tìm thấy test case QC riêng.
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
