# Scenario kiểm thử: Nhóm Báo cáo thuế (wizard)

- Phạm vi: 4 báo cáo trong menu **Kế toán > Báo cáo > Báo cáo thuế** (theo `tests/02_frm_bao_cao/README.md`):
  1. Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) — action 2344, `l10n_vn.c119.02gtgt`
  2. Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) — action 2343, `l10n_vn.c119.01gtgt`
  3. Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) — action 4265, `l10n_vn.c119.gtgt.tt89`
  4. Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) — action 4469, `l10n_vn.c119.gtgt.tt89.sale`
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/bao_cao_thue/test_bao_cao_thue.py`
- Trạng thái: Nháp — đã chạy đủ 4 case: 1 đạt, 3 không đạt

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
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) (từng quý) | 2344 | 83.70 | 110.14 | 70.41 |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) (từng quý) | 2343 | 48.16 | 50.14 | 44.53 |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) (từng quý) | 4265 | — | — | ⚠️ > 120 |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) (từng quý) | 4469 | — | — | 62.28 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) (từng quý) | 83.70 | 113.30 | ⚠️ 129.92 | 74.31 |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) (từng quý) | 48.16 | 76.05 | 79.98 | 39.02 |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) (từng quý) | — | — | — | — |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) (từng quý) | — | — | — | — |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) (từng quý) | 110.14 | ⚠️ 169.39 | ⚠️ 194.83 | 108.66 |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) (từng quý) | 50.14 | 77.27 | 88.22 | 42.19 |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) (từng quý) | — | — | — | — |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) (từng quý) | — | — | — | — |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) (từng quý) | 70.41 | 104.92 | 115.55 | 63.84 |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) (từng quý) | 44.53 | 66.02 | 77.09 | 36.25 |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) (từng quý) | ⚠️ > 120 | 107.33 | ⚠️ > 120 | 76.73 |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) (từng quý) | 62.28 | ⚠️ 122.78 | ⚠️ 126.91 | 76.33 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_mua_vao_01_2 | Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) | 24 phút 43 giây | 13/12 11:57 |
| test_ban_ra_01_1 | Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) | 13 phút 42 giây | 13/12 12:11 |
| test_mua_vao_tt89 | Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | 11 phút 48 giây | 13/12 12:22 |
| test_ban_ra_tt89 | Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | 7 phút 00 giây | 13/12 12:30 |

Cộng 4 case chạy trọn: khoảng 57 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Báo cáo thuế; tài liệu menu: Báo cáo → Báo cáo thuế | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) | wizard (`l10n_vn.c119.02gtgt`) | Nút đã bấm: "Xem báo cáo", "In Pdf", "In Excel". File: Bảng kê hóa đơn mua vào.pdf, Bảng kê hóa đơn mua vào.xlsx. Tổng số thuế GTGT của hàng hóa, dịch vụ mua vào: Quý 1 228.915.540.748 → Quý 4 260.529.522.968 | tiêu đề màn hình, tên file, số ở dòng "Tổng số thuế GTGT của hàng hóa, dịch vụ mua vào" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) | wizard (`l10n_vn.c119.01gtgt`) | Nút đã bấm: "Xem báo cáo", "In Pdf", "In Excel". File: Bảng kê hóa đơn bán ra.pdf, Bảng kê hóa đơn bán ra.xlsx. Tổng số thuế GTGT của hàng hóa, dịch vụ bán ra: Quý 1 204.062.748.620 → Quý 4 332.039.540.997 | tiêu đề màn hình, tên file, số ở dòng "Tổng số thuế GTGT của hàng hóa, dịch vụ bán ra" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | wizard (`l10n_vn.c119.gtgt.tt89`) | Nút đã bấm: "In Excel". File: Bảng kê hóa đơn, chứng từ mua vào 01_GTGT-TT89_2026.xlsx. Dung lượng file theo kỳ: .xlsx 1082 → 1541 KB | tên file |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | wizard (`l10n_vn.c119.gtgt.tt89.sale`) | Nút đã bấm: "In Excel". File: Bảng kê chứng từ bán ra 01_GTGT-TT89_2026.xlsx. Dung lượng file theo kỳ: .xlsx 173 → 206 KB | tên file |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| THUE-01 | test_mua_vao_01_2 | ⚠️ Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) | Quý 1, Quý 2, Quý 3, Quý 4 | Cao | 9772 (đạt 41), 12870, 8594 (đạt 7/7), 14003, 9980 |
| THUE-02 | test_ban_ra_01_1 | Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) | Quý 1, Quý 2, Quý 3, Quý 4 | Cao | Bảng kê bán ra 01-1/GTGT (đạt 27, chưa đạt 1), 9770, 12871 |
| THUE-03 | test_mua_vao_tt89 | ⚠️ Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Quý 1, Quý 2, Quý 3, Quý 4 | Cao | 12949 (đạt 41, chưa đạt 1), 14262 (đạt 9/9), 14782 (đạt 20/20) |
| THUE-04 | test_ban_ra_tt89 | ⚠️ Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | Quý 1, Quý 2, Quý 3, Quý 4 | Cao | 13630 (đạt 54), 14782 (đạt 20/20) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (THUE-01 → THUE-04)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### THUE-01 — Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 2 (Từ 01/04/2026 đến 30/06/2026), nút "In Pdf": Mất 169s mới có file, quá 2 phút — không đạt
- Quý 3 (Từ 01/07/2026 đến 30/09/2026), nút "Xem báo cáo": Mất 129.9s, quá 2 phút — không đạt
- Quý 3 (Từ 01/07/2026 đến 30/09/2026), nút "In Pdf": Mất 195s mới có file, quá 2 phút — không đạt

Chạy lúc 11:32 13/12, ghi nhận một lần.

### THUE-03 — Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In Excel": Chờ quá 2 phút vẫn chưa có kết quả — không đạt
- Quý 3 (Từ 01/07/2026 đến 30/09/2026), nút "In Excel": Chờ quá 2 phút vẫn chưa có kết quả — không đạt

Chạy lúc 12:11 13/12, ghi nhận một lần.

### THUE-04 — Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 2 (Từ 01/04/2026 đến 30/06/2026), nút "In Excel": Mất 123s mới có file, quá 2 phút — không đạt
- Quý 3 (Từ 01/07/2026 đến 30/09/2026), nút "In Excel": Mất 127s mới có file, quá 2 phút — không đạt

Chạy lúc 12:23 13/12, ghi nhận một lần.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Bảng kê mua vào xem và in quá 2 phút ở Quý 2, Quý 3; hai bảng TT89 xuất Excel quá hoặc sát 2 phút. Ngưỡng 2 phút có áp dụng cho tờ khai cả quý của CC1 không?
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
