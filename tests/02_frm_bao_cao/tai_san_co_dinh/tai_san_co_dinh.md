# Scenario kiểm thử: Nhóm Tài sản cố định (account.report)

- Phạm vi: 3 báo cáo trong menu **Kế toán > Báo cáo > Tài sản cố định** (theo `tests/02_frm_bao_cao/README.md`):
  1. Sổ tài sản cố định (S21-DN) — action 3176, report_id 33
  2. Thẻ Tài sản cố định (S23-DN) — action 3177, report_id 34
  3. Bảng tính phân bổ khấu hao tài sản cố định — action 3658, report_id 73
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/tai_san_co_dinh/test_tai_san_co_dinh.py`
- Trạng thái: Nháp — đã chạy đủ 3 case: 2 đạt, 1 không đạt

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
| Sổ tài sản cố định (S21-DN) | 3176 | 2.38 | 7.52 | 3.23 |
| Thẻ Tài sản cố định (S23-DN) | 3177 | 4.19 | ⚠️ lỗi | ⚠️ lỗi |
| Bảng tính phân bổ khấu hao tài sản cố định | 3658 | 3.22 | 8.47 | 3.81 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tài sản cố định (S21-DN) | 2.38 | 2.81 | 3.12 | 3.47 |
| Thẻ Tài sản cố định (S23-DN) | 4.19 | 4.36 | 4.24 | 4.08 |
| Bảng tính phân bổ khấu hao tài sản cố định | 3.22 | 3.83 | 3.34 | 4.25 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tài sản cố định (S21-DN) | 7.52 | 8.73 | 8.19 | 8.53 |
| Thẻ Tài sản cố định (S23-DN) | ⚠️ lỗi | — | — | — |
| Bảng tính phân bổ khấu hao tài sản cố định | 8.47 | 8.76 | 9.53 | 9.47 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ tài sản cố định (S21-DN) | 3.23 | 3.38 | 3.53 | 3.81 |
| Thẻ Tài sản cố định (S23-DN) | ⚠️ lỗi | — | — | — |
| Bảng tính phân bổ khấu hao tài sản cố định | 3.81 | 4.14 | 4.89 | 4.64 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_so_tscd | Sổ tài sản cố định (S21-DN) | 1 phút 30 giây | 13/12 11:22 |
| test_the_tscd | Thẻ Tài sản cố định (S23-DN) | 1 phút 55 giây | 13/12 11:24 |
| test_phan_bo_khau_hao | Bảng tính phân bổ khấu hao tài sản cố định | 1 phút 44 giây | 13/12 11:26 |

Cộng 3 case chạy trọn: khoảng 5 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Tài sản cố định; tài liệu menu: Báo cáo → Báo cáo TSCĐ và CCDC | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Sổ tài sản cố định (S21-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: sổ_tài_sản_cố_định_(s21-dn).pdf, sổ_tài_sản_cố_định_(s21-dn).xlsx. Dung lượng file theo kỳ: .pdf 118 → 138 KB; .xlsx 22 → 31 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Thẻ Tài sản cố định (S23-DN) | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: không tải được file nào | tiêu đề màn hình, không so số giữa các kỳ |
| Bảng tính phân bổ khấu hao tài sản cố định | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_tính_phân_bổ_khấu_hao_tài_sản_cố_định.pdf, bảng_tính_phân_bổ_khấu_hao_tài_sản_cố_định.xlsx. Dung lượng file theo kỳ: .pdf 109 → 122 KB; .xlsx 28 → 35 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |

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
| TSCD-01 | test_so_tscd | Sổ tài sản cố định (S21-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Sổ tài sản cố định - biểu mẫu (đạt 29, chưa đạt 5), 10010 |
| TSCD-02 | test_the_tscd | ⚠️ Thẻ Tài sản cố định (S23-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 7254 (đạt 16, chưa đạt 8) |
| TSCD-03 | test_phan_bo_khau_hao | Bảng tính phân bổ khấu hao tài sản cố định | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 11660 (chưa ghi kết quả) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (TSCD-01 → TSCD-03)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### TSCD-02 — Thẻ Tài sản cố định (S23-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "PDF": Hệ thống báo lỗi: ValueError: time data '2026-01-01T00:00:00.000+07:00' does not match format '%Y-%m-%d %H:%M:%S'
- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "XLSX": Hệ thống báo lỗi: ValueError: time data '2026-01-01T00:00:00.000+07:00' does not match format '%Y-%m-%d %H:%M:%S'

Chạy lúc 11:22 13/12, ghi nhận một lần.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Thẻ TSCĐ (S23-DN): cả "PDF" và "XLSX" lỗi server vì sai định dạng ngày. Nhờ chuyển dev.
- Thẻ TSCĐ hiển thị giá trị không phụ thuộc kỳ lọc, test không đối chiếu số giữa các kỳ. Nhờ BA xác nhận đúng nghiệp vụ.
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
