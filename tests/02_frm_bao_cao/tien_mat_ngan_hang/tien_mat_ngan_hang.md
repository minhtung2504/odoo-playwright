# Scenario kiểm thử: Nhóm Tiền mặt – Ngân hàng (wizard, account.report)

- Phạm vi: 5 báo cáo trong menu **Kế toán > Báo cáo > Tiền mặt – Ngân hàng** (theo `tests/02_frm_bao_cao/README.md`):
  1. Sổ tiền gửi ngân hàng (S08-DN) — action 2342, `l10n_vn.s08dn`
  2. Sổ quỹ tiền mặt (S07-DN) - CC1 — action 3509, report_id 47
  3. Sổ quỹ tiền mặt (S07-DN) — action 2341, `l10n_vn.s07dn`
  4. Sổ Nhật ký thu tiền (S03a1-DN) — action 3163, report_id 21
  5. Sổ Nhật ký chi tiền (S03a2-DN) — action 3164, report_id 22
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/tien_mat_ngan_hang/test_tien_mat_ngan_hang.py`
- Trạng thái: Nháp — đã chạy đủ 5 case: 3 đạt, 2 không đạt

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
| Sổ tiền gửi ngân hàng (S08-DN) | 2342 | 4.70 | 46.42 | 3.12 |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | 3509 | 88.44 | 6.41 | 1.75 |
| Sổ quỹ tiền mặt (S07-DN) | 2341 | — | 9.00 | 1.06 |
| Sổ Nhật ký thu tiền (S03a1-DN) | 3163 | 1.08 | 5.98 | 1.26 |
| Sổ Nhật ký chi tiền (S03a2-DN) | 3164 | 0.95 | 5.83 | 1.64 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tiền gửi ngân hàng (S08-DN) | 4.70 | 6.49 | 11.97 | 16.17 |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | 88.44 | 87.51 | 87.83 | 84.61 |
| Sổ quỹ tiền mặt (S07-DN) | — | — | — | — |
| Sổ Nhật ký thu tiền (S03a1-DN) | 1.08 | 1.11 | 1.67 | 1.62 |
| Sổ Nhật ký chi tiền (S03a2-DN) | 0.95 | 1.58 | 2.31 | 2.95 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tiền gửi ngân hàng (S08-DN) | 46.42 | 73.42 | ⚠️ 139.17 | — |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | 6.41 | 7.25 | 7.69 | 8.06 |
| Sổ quỹ tiền mặt (S07-DN) | 9.00 | 10.94 | 12.03 | 12.05 |
| Sổ Nhật ký thu tiền (S03a1-DN) | 5.98 | 6.41 | 7.44 | 7.64 |
| Sổ Nhật ký chi tiền (S03a2-DN) | 5.83 | 6.23 | 7.73 | 9.36 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tiền gửi ngân hàng (S08-DN) | 3.12 | 5.11 | 8.89 | 13.66 |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | 1.75 | 2.59 | 3.31 | 3.72 |
| Sổ quỹ tiền mặt (S07-DN) | 1.06 | 1.25 | 1.38 | 1.44 |
| Sổ Nhật ký thu tiền (S03a1-DN) | 1.26 | 2.01 | 3.25 | 2.92 |
| Sổ Nhật ký chi tiền (S03a2-DN) | 1.64 | 2.48 | 3.73 | 4.80 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_s08dn | Sổ tiền gửi ngân hàng (S08-DN) | 7 phút 02 giây | 13/12 09:26 |
| test_so_quy_cc1 | Sổ quỹ tiền mặt (S07-DN) - CC1 | 7 phút 30 giây | 13/12 09:33 |
| test_s07dn | Sổ quỹ tiền mặt (S07-DN) | 1 phút 49 giây | 13/12 09:35 |
| test_nhat_ky_thu | Sổ Nhật ký thu tiền (S03a1-DN) | 1 phút 08 giây | 13/12 09:36 |
| test_nhat_ky_chi | Sổ Nhật ký chi tiền (S03a2-DN) | 1 phút 16 giây | 13/12 09:38 |

Cộng 5 case chạy trọn: khoảng 19 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Tiền mặt – Ngân hàng; tài liệu menu: Báo cáo → Báo cáo kế toán Việt Nam; Báo cáo → Báo cáo ngân hàng & tiền mặt | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Sổ tiền gửi ngân hàng (S08-DN) | wizard (`l10n_vn.s08dn`) | Nút đã bấm: "Xem báo cáo", "In Pdf", "In Excel". Chọn: account_ids = 112102001. File: l10n_vn_xb_account_reports.pdf, Sổ tiền gửi Ngân hàng.xlsx. Số dư cuối kỳ: Quý 1 706.114.212 → cả năm 105.179.252.894 | tiêu đề màn hình, tên file, số ở dòng "Số dư cuối kỳ" khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: so_quy_tien_mat_(s07-dn)_-_cc1.pdf, so_quy_tien_mat_(s07-dn)_-_cc1.xlsx. Dung lượng file theo kỳ: .pdf 76 → 99 KB; .xlsx 11 → 21 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ quỹ tiền mặt (S07-DN) | wizard (`l10n_vn.s07dn`) | Nút đã bấm: "In Pdf", "In Excel". Chọn: account_ids = 111101. File: l10n_vn_xb_account_reports.pdf, Sổ Quỹ tiền mặt.xlsx. Dung lượng file theo kỳ: .pdf 78 → 136 KB; .xlsx 9 → 13 KB | tên file |
| Sổ Nhật ký thu tiền (S03a1-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_nhật_ký_thu_tiền_(s03a1-dn).pdf, sổ_nhật_ký_thu_tiền_(s03a1-dn).xlsx. Dung lượng file theo kỳ: .pdf 88 → 108 KB; .xlsx 11 → 19 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Sổ Nhật ký chi tiền (S03a2-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_nhật_ký_chi_tiền_(s03a2-dn).pdf, sổ_nhật_ký_chi_tiền_(s03a2-dn).xlsx. Dung lượng file theo kỳ: .pdf 95 → 139 KB; .xlsx 12 → 30 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Tài khoản — nhiều phát sinh nhất | account.account | 112102001, dùng cho TMNH-01 | Có sẵn, chọn lúc chạy |
| Tài khoản — nhiều phát sinh nhất | account.account | 111101, dùng cho TMNH-03 | Có sẵn, chọn lúc chạy |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| TMNH-01 | test_s08dn | ⚠️ Sổ tiền gửi ngân hàng (S08-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 12420 (đạt 2, chưa đạt 3), 12869 (chưa ghi kết quả) |
| TMNH-02 | test_so_quy_cc1 | Sổ quỹ tiền mặt (S07-DN) - CC1 | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Sổ quỹ tiền mặt S07-DN theo mẫu CC1 (đạt 63) |
| TMNH-03 | test_s07dn | ⚠️ Sổ quỹ tiền mặt (S07-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14204 (đạt 22/22), 9754 (đạt 22, chưa đạt 1); liên quan theo tên: 13302, 15075, 10945, 12419 |
| TMNH-04 | test_nhat_ky_thu | Sổ Nhật ký thu tiền (S03a1-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 7249 (đạt 27, chưa đạt 2) |
| TMNH-05 | test_nhat_ky_chi | Sổ Nhật ký chi tiền (S03a2-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Sổ nhật ký chi tiền S03a2-DN - biểu mẫu (đạt 28, chưa đạt 2) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (TMNH-01 → TMNH-05)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### TMNH-01 — Sổ tiền gửi ngân hàng (S08-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ tiền gửi")
- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ tiền gửi")
- lũy kế 3 quý (Từ 01/01/2026 đến 30/09/2026), nút "In Pdf": Mất 139s mới có file, quá 2 phút — không đạt

Chạy lúc 09:19 13/12, ghi nhận một lần.

### TMNH-03 — Sổ quỹ tiền mặt (S07-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ quỹ tiền mặt")
- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ quỹ tiền mặt")
- lũy kế 3 quý (Từ 01/01/2026 đến 30/09/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ quỹ tiền mặt")
- cả năm (Từ 01/01/2026 đến 31/12/2026), nút "In Pdf": Tên file "l10n_vn_xb_account_reports.pdf" không cho biết đúng báo cáo (cần chứa "Sổ quỹ tiền mặt")

Chạy lúc 09:33 13/12, ghi nhận một lần.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- S07-DN và S08-DN in PDF ra tên file kỹ thuật `l10n_vn_xb_account_reports.pdf`, người dùng không biết là báo cáo nào. Nhờ dev xác nhận đây là lỗi.
- S07-DN chỉ có nút in, không xem được trên màn hình, trong khi bản CC1 xem được. Có đúng thiết kế không?
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
