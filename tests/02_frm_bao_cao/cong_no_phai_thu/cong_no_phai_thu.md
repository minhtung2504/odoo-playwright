# Scenario kiểm thử: Nhóm Công nợ phải thu (account.report, wizard)

- Phạm vi: 11 báo cáo trong menu **Kế toán > Báo cáo > Công nợ phải thu** (theo `tests/02_frm_bao_cao/README.md`):
  1. Sổ chi tiết bán hàng (S35-DN) — action 3169, report_id 27
  2. Sổ chi tiết công nợ của 1 khách hàng — action 3630, `account.partner.ledger.wizard`
  3. Bảng cân đối phát sinh công nợ 1 tài khoản — action 3469, `l10n_vn_cc1.partner_ledger_by_account.wizard`
  4. Bảng tổng hợp công nợ nhiều tài khoản — action 3622, report_id 64
  5. Bảng cân đối phát sinh theo vụ việc — action 3623, report_id 65
  6. Bảng cân đối phát sinh công nợ công trình — action 3642, `project.balance.report.wizard`
  7. Tuổi nợ phải thu — action 2330, report_id 12
  8. Sổ chi tiết hợp đồng (S35-DN) - CC1 — action 3641, `contract.detail.report.wizard`
  9. Sổ chi tiết công nợ theo đối tượng — action 2329, report_id 11
  10. Sổ chi tiết công nợ theo đối tượng và công trình — action 3640, report_id 70
  11. Bảng kê chi tiết thu tiền của hóa đơn — action 3507, report_id 45
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/cong_no_phai_thu/test_cong_no_phai_thu.py`
- Trạng thái: Nháp — đã chạy đủ 11 case: 10 đạt, 1 không đạt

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
| Sổ chi tiết bán hàng (S35-DN) | 3169 | 36.50 | 36.86 | 28.92 |
| Sổ chi tiết công nợ của 1 khách hàng | 3630 | 96.41 | 94.17 | 90.00 |
| Bảng cân đối phát sinh công nợ 1 tài khoản | 3469 | 4.26 | 6.33 | 1.80 |
| Bảng tổng hợp công nợ nhiều tài khoản | 3622 | 13.39 | 32.47 | 9.09 |
| Bảng cân đối phát sinh theo vụ việc | 3623 | 3.80 | 6.36 | 1.16 |
| Bảng cân đối phát sinh công nợ công trình | 3642 | 1.75 | 5.49 | 0.70 |
| Tuổi nợ phải thu (tại cuối mỗi mốc) | 2330 | 5.86 | 15.38 | 4.08 |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | 3641 | 3.51 | 21.30 | 3.41 |
| Sổ chi tiết công nợ theo đối tượng | 2329 | 8.97 | 26.53 | 6.64 |
| Sổ chi tiết công nợ theo đối tượng và công trình | 3640 | 38.75 | 64.16 | 13.84 |
| Bảng kê chi tiết thu tiền của hóa đơn | 3507 | 5.41 | 22.67 | 16.05 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ chi tiết bán hàng (S35-DN) | 36.50 | 78.61 | ⚠️ > 120 | — |
| Sổ chi tiết công nợ của 1 khách hàng | 96.41 | 85.39 | 88.97 | 86.20 |
| Bảng cân đối phát sinh công nợ 1 tài khoản | 4.26 | 4.59 | 6.76 | 7.34 |
| Bảng tổng hợp công nợ nhiều tài khoản | 13.39 | 14.17 | 16.61 | 16.94 |
| Bảng cân đối phát sinh theo vụ việc | 3.80 | 2.64 | 3.69 | 3.76 |
| Bảng cân đối phát sinh công nợ công trình | 1.75 | 1.69 | 2.28 | 2.31 |
| Tuổi nợ phải thu (tại cuối mỗi mốc) | 5.86 | 5.78 | 6.28 | 6.66 |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | 3.51 | 5.99 | 7.86 | 9.61 |
| Sổ chi tiết công nợ theo đối tượng | 8.97 | 10.09 | 9.58 | 11.30 |
| Sổ chi tiết công nợ theo đối tượng và công trình | 38.75 | 44.84 | 50.98 | 54.42 |
| Bảng kê chi tiết thu tiền của hóa đơn | 5.41 | 12.33 | 17.12 | 25.42 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ chi tiết bán hàng (S35-DN) | 36.86 | 63.83 | — | — |
| Sổ chi tiết công nợ của 1 khách hàng | 94.17 | 92.81 | 93.02 | 93.41 |
| Bảng cân đối phát sinh công nợ 1 tài khoản | 6.33 | 6.97 | 7.41 | 6.69 |
| Bảng tổng hợp công nợ nhiều tài khoản | 32.47 | 43.67 | 51.94 | 51.08 |
| Bảng cân đối phát sinh theo vụ việc | 6.36 | 6.62 | 6.74 | 7.67 |
| Bảng cân đối phát sinh công nợ công trình | 5.49 | 5.48 | 8.58 | 9.08 |
| Tuổi nợ phải thu (tại cuối mỗi mốc) | 15.38 | 15.66 | 16.72 | 17.08 |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | 21.30 | 41.26 | 62.99 | 84.20 |
| Sổ chi tiết công nợ theo đối tượng | 26.53 | 30.48 | 31.38 | 30.64 |
| Sổ chi tiết công nợ theo đối tượng và công trình | 64.16 | 69.45 | 83.19 | 94.75 |
| Bảng kê chi tiết thu tiền của hóa đơn | 22.67 | 42.26 | 62.97 | 77.70 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ chi tiết bán hàng (S35-DN) | 28.92 | 56.89 | — | — |
| Sổ chi tiết công nợ của 1 khách hàng | 90.00 | 88.39 | 89.81 | 85.09 |
| Bảng cân đối phát sinh công nợ 1 tài khoản | 1.80 | 2.06 | 3.03 | 3.16 |
| Bảng tổng hợp công nợ nhiều tài khoản | 9.09 | 12.20 | 13.76 | 17.44 |
| Bảng cân đối phát sinh theo vụ việc | 1.16 | 1.25 | 1.28 | 1.92 |
| Bảng cân đối phát sinh công nợ công trình | 0.70 | 0.75 | 1.64 | 1.77 |
| Tuổi nợ phải thu (tại cuối mỗi mốc) | 4.08 | 4.12 | 4.02 | 4.36 |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | 3.41 | 6.49 | 9.38 | 10.36 |
| Sổ chi tiết công nợ theo đối tượng | 6.64 | 6.39 | 6.83 | 9.08 |
| Sổ chi tiết công nợ theo đối tượng và công trình | 13.84 | 15.47 | 17.20 | 19.78 |
| Bảng kê chi tiết thu tiền của hóa đơn | 16.05 | 31.88 | 49.42 | 62.17 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_so_ban_hang | Sổ chi tiết bán hàng (S35-DN) | 8 phút 31 giây | 13/12 09:46 |
| test_cong_no_khach_hang | Sổ chi tiết công nợ của 1 khách hàng | 18 phút 56 giây | 13/12 10:05 |
| test_cdps_cong_no_1tk | Bảng cân đối phát sinh công nợ 1 tài khoản | 1 phút 50 giây | 13/12 10:07 |
| test_tong_hop_cong_no | Bảng tổng hợp công nợ nhiều tài khoản | 8 phút 02 giây | 13/12 10:15 |
| test_cdps_vu_viec | Bảng cân đối phát sinh theo vụ việc | 1 phút 27 giây | 13/12 10:17 |
| test_cdps_cong_no_cong_trinh | Bảng cân đối phát sinh công nợ công trình | 1 phút 34 giây | 13/12 10:18 |
| test_tuoi_no_phai_thu | Tuổi nợ phải thu | 2 phút 59 giây | 13/12 10:21 |
| test_so_hop_dong_cc1 | Sổ chi tiết hợp đồng (S35-DN) - CC1 | 5 phút 57 giây | 13/12 10:27 |
| test_cong_no_doi_tuong | Sổ chi tiết công nợ theo đối tượng | 4 phút 36 giây | 13/12 08:28 |
| test_cong_no_doi_tuong_cong_trinh | Sổ chi tiết công nợ theo đối tượng và công trình | 12 phút 40 giây | 13/12 10:40 |
| test_bang_ke_thu_tien | Bảng kê chi tiết thu tiền của hóa đơn | 8 phút 55 giây | 13/12 10:49 |

Cộng 11 case chạy trọn: khoảng 76 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Công nợ phải thu; tài liệu menu: Báo cáo → Báo cáo bán hàng; Báo cáo → Báo cáo đối tác; Báo cáo → Báo cáo tài chính; Báo cáo → Báo cáo tổng hợp | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Sổ chi tiết bán hàng (S35-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_chi_tiết_bán_hàng_(s35-dn).pdf, sổ_chi_tiết_bán_hàng_(s35-dn).xlsx. Dung lượng file theo kỳ: .pdf 384 → 633 KB; .xlsx 167 → 306 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ chi tiết công nợ của 1 khách hàng | wizard (`account.partner.ledger.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 131103002; partner_ids = BÁN HÀNG CHO NGƯỜI TIÊU DÙNG. File: báo_cáo_sổ_chi_tiết_công_nợ_của_1_khách_hàng.pdf, báo_cáo_sổ_chi_tiết_công_nợ_của_1_khách_hàng.xlsx. SỐ DƯ CUỐI KỲ: Quý 1 101.112.920 → cả năm 115.505.920 | tiêu đề màn hình, tên file, số ở dòng "SỐ DƯ CUỐI KỲ" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng cân đối phát sinh công nợ 1 tài khoản | wizard (`l10n_vn_cc1.partner_ledger_by_account.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_id = 131103002. File: sổ_chi_tiết_đối_tác_theo_tài_khoản.pdf, sổ_chi_tiết_đối_tác_theo_tài_khoản.xlsx. Tổng cộng — phát sinh Nợ: Quý 1 41.203.068.737 → cả năm 168.423.547.554 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng — phát sinh Nợ" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng tổng hợp công nợ nhiều tài khoản | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_tổng_hợp_công_nợ_nhiều_tài_khoản.pdf, bảng_tổng_hợp_công_nợ_nhiều_tài_khoản.xlsx. Tổng cộng — phát sinh Nợ: Quý 1 9.524.517.690.266 → cả năm 48.118.289.158.458 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng — phát sinh Nợ" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng cân đối phát sinh theo vụ việc | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_cân_đối_phát_sinh_theo_vụ_việc.pdf, bảng_cân_đối_phát_sinh_theo_vụ_việc.xlsx. Tổng cộng — phát sinh Nợ: Quý 1 31.485.357.854.582 → cả năm 135.957.479.478.820 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng — phát sinh Nợ" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng cân đối phát sinh công nợ công trình | wizard (`project.balance.report.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 131103002. File: bảng_cân_đối_phát_sinh_công_nợ_công_trình.pdf, bảng_cân_đối_phát_sinh_công_nợ_công_trình.xlsx. Dung lượng file theo kỳ: .pdf 83 → 179 KB; .xlsx 17 → 36 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Tuổi nợ phải thu | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: tuổi_nợ_phải_thu.pdf, tuổi_nợ_phải_thu.xlsx. Tổng: cuối Quý 1 -1.425.158.029.256 → cuối năm -3.731.223.349.734 | tiêu đề màn hình, tên file, số ở dòng "Tổng" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | wizard (`contract.detail.report.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 131103002. File: sổ_chi_tiết_hợp_đồng_s35-dn_(theo_mẫu_cc1).pdf, sổ_chi_tiết_hợp_đồng_s35-dn_(theo_mẫu_cc1).xlsx. PHÁT SINH TRONG KỲ: Quý 1 41.203.068.737 → cả năm 168.423.547.554 | tiêu đề màn hình, tên file, số ở dòng "PHÁT SINH TRONG KỲ" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ chi tiết công nợ theo đối tượng | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_cái_đối_tác.pdf, sổ_cái_đối_tác.xlsx. Tổng: Quý 1 30.839.520.851.922 → cả năm 98.629.391.489.263 | tiêu đề màn hình, tên file, số ở dòng "Tổng" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ chi tiết công nợ theo đối tượng và công trình | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_cái_đối_tác_theo_dự_án.pdf, sổ_cái_đối_tác_theo_dự_án.xlsx. Tổng cộng: Quý 1 30.839.520.851.922 → cả năm 98.629.391.489.263 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê chi tiết thu tiền của hóa đơn | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_kê_chi_tiết_thu_tiền_của_hóa_đơn.pdf, bảng_kê_chi_tiết_thu_tiền_của_hóa_đơn.xlsx. Tổng cộng: Quý 1 2.497.435.891.107 → cả năm 17.236.800.136.684 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng" khác nhau giữa kỳ đầu và kỳ cuối |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Tài khoản — nhiều phát sinh nhất | account.account | 131103002, dùng cho CNPT-02, CNPT-03, CNPT-06, CNPT-08 | Có sẵn, chọn lúc chạy |
| Đối tác — nhiều phát sinh nhất | res.partner | BÁN HÀNG CHO NGƯỜI TIÊU DÙNG, dùng cho CNPT-02 | Có sẵn, chọn lúc chạy |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| CNPT-01 | test_so_ban_hang | ⚠️ Sổ chi tiết bán hàng (S35-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 7255 (đạt 33, chưa đạt 6) |
| CNPT-02 | test_cong_no_khach_hang | Sổ chi tiết công nợ của 1 khách hàng | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 9837 (đạt 36), 12322 (chưa ghi kết quả) |
| CNPT-03 | test_cdps_cong_no_1tk | Bảng cân đối phát sinh công nợ 1 tài khoản | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 9706 (đạt 23/23); theo tên màn hình: 14009 (đạt 23) |
| CNPT-04 | test_tong_hop_cong_no | Bảng tổng hợp công nợ nhiều tài khoản | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Mẫu bảng CĐPS tổng hợp công nợ nhiều tài khoản (đạt 34), 9842, mẫu bảng tổng hợp công nợ tạm ứng (đạt 51/51), 13999 |
| CNPT-05 | test_cdps_vu_viec | Bảng cân đối phát sinh theo vụ việc | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Mẫu S51-DN (đạt 60) |
| CNPT-06 | test_cdps_cong_no_cong_trinh | Bảng cân đối phát sinh công nợ công trình | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 12446 (đạt 67), mẫu báo cáo (đạt 61, chưa đạt 6) |
| CNPT-07 | test_tuoi_no_phai_thu | Tuổi nợ phải thu | cuối Quý 1, cuối Quý 2, cuối Quý 3, cuối năm | Cao | 14227 (đạt 37) |
| CNPT-08 | test_so_hop_dong_cc1 | Sổ chi tiết hợp đồng (S35-DN) - CC1 | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 9814 (đạt 32) |
| CNPT-09 | test_cong_no_doi_tuong | Sổ chi tiết công nợ theo đối tượng | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| CNPT-10 | test_cong_no_doi_tuong_cong_trinh | Sổ chi tiết công nợ theo đối tượng và công trình | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| CNPT-11 | test_bang_ke_thu_tien | Bảng kê chi tiết thu tiền của hóa đơn | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 9840 (đạt 39), 9841 (đạt 31, chưa đạt 10) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (CNPT-01 → CNPT-11)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### CNPT-01 — Sổ chi tiết bán hàng (S35-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- lũy kế 3 quý (Từ 01/01/2026 đến 30/09/2026), nút "Áp dụng": Chờ quá 2 phút vẫn chưa có kết quả — không đạt

Chạy lúc 09:38 13/12, ghi nhận một lần.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Tuổi nợ phải thu có số tổng âm ở cả 4 mốc. Nhờ BA xác nhận số âm là đúng nghiệp vụ (khách trả trước) hay báo cáo tính sai dấu.
- Sổ chi tiết công nợ theo đối tượng và bản theo công trình không tìm thấy test case QC.
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
