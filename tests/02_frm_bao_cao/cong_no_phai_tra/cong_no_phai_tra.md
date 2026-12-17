# Scenario kiểm thử: Nhóm Công nợ phải trả (account.report, wizard)

- Phạm vi: 3 báo cáo trong menu **Kế toán > Báo cáo > Công nợ phải trả** (theo `tests/02_frm_bao_cao/README.md`):
  1. Bảng tổng hợp công nợ nhiều tài khoản — action 3622, report_id 64
  2. Bảng cân đối phát sinh công nợ công trình — action 3642, `project.balance.report.wizard`
  3. Tuổi nợ phải trả — action 2331, report_id 13
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/cong_no_phai_tra/test_cong_no_phai_tra.py`
- Trạng thái: Nháp — đã chạy đủ 3 case: 3 đạt, 0 không đạt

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
| Bảng tổng hợp công nợ nhiều tài khoản | 3622 | 13.55 | 32.56 | 8.41 |
| Bảng cân đối phát sinh công nợ công trình | 3642 | 2.47 | 10.41 | 1.78 |
| Tuổi nợ phải trả (tại cuối mỗi mốc) | 2331 | 4.69 | 12.95 | 3.11 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng tổng hợp công nợ nhiều tài khoản | 13.55 | 14.58 | 16.86 | 18.38 |
| Bảng cân đối phát sinh công nợ công trình | 2.47 | 3.14 | 3.33 | 3.58 |
| Tuổi nợ phải trả (tại cuối mỗi mốc) | 4.69 | 5.58 | 6.20 | 7.34 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng tổng hợp công nợ nhiều tài khoản | 32.56 | 54.76 | 49.75 | 53.78 |
| Bảng cân đối phát sinh công nợ công trình | 10.41 | 10.53 | 12.39 | 11.78 |
| Tuổi nợ phải trả (tại cuối mỗi mốc) | 12.95 | 13.86 | 13.75 | 15.24 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Bảng tổng hợp công nợ nhiều tài khoản | 8.41 | 13.58 | 13.42 | 14.47 |
| Bảng cân đối phát sinh công nợ công trình | 1.78 | 3.28 | 2.00 | 2.34 |
| Tuổi nợ phải trả (tại cuối mỗi mốc) | 3.11 | 3.00 | 3.48 | 4.27 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_tong_hop_cong_no | Bảng tổng hợp công nợ nhiều tài khoản | 8 phút 03 giây | 13/12 10:57 |
| test_cdps_cong_no_cong_trinh | Bảng cân đối phát sinh công nợ công trình | 2 phút 00 giây | 13/12 10:59 |
| test_tuoi_no_phai_tra | Tuổi nợ phải trả | 2 phút 34 giây | 13/12 11:02 |

Cộng 3 case chạy trọn: khoảng 13 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Công nợ phải trả; tài liệu menu: Báo cáo → Báo cáo tài chính; Báo cáo → Báo cáo đối tác | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Bảng tổng hợp công nợ nhiều tài khoản | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_tổng_hợp_công_nợ_nhiều_tài_khoản.pdf, bảng_tổng_hợp_công_nợ_nhiều_tài_khoản.xlsx. Tổng cộng — phát sinh Có: Quý 1 11.132.388.656.656 → cả năm 48.754.779.298.336 | tiêu đề màn hình, tên file, số ở dòng "Tổng cộng — phát sinh Có" khác nhau giữa kỳ đầu và kỳ cuối |
| Bảng cân đối phát sinh công nợ công trình | wizard (`project.balance.report.wizard`) | Nút đã bấm: "Xem báo cáo", "PDF", "XLSX". Chọn: account_ids = 331102001. File: bảng_cân_đối_phát_sinh_công_nợ_công_trình.pdf, bảng_cân_đối_phát_sinh_công_nợ_công_trình.xlsx. Dung lượng file theo kỳ: .pdf 233 → 332 KB; .xlsx 40 → 54 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |
| Tuổi nợ phải trả | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: tuổi_nợ_phải_trả.pdf, tuổi_nợ_phải_trả.xlsx. Tổng: cuối Quý 1 -4.321.862.089.289 → cuối năm -6.547.121.697.772 | tiêu đề màn hình, tên file, số ở dòng "Tổng" khác nhau giữa kỳ đầu và kỳ cuối |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Tài khoản — nhiều phát sinh nhất | account.account | 331102001, dùng cho CNTR-02 | Có sẵn, chọn lúc chạy |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| CNTR-01 | test_tong_hop_cong_no | Bảng tổng hợp công nợ nhiều tài khoản | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Dùng chung báo cáo với công nợ phải thu: 9842, 13999 |
| CNTR-02 | test_cdps_cong_no_cong_trinh | Bảng cân đối phát sinh công nợ công trình | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Dùng chung báo cáo với công nợ phải thu: 12446 (đạt 67) |
| CNTR-03 | test_tuoi_no_phai_tra | Tuổi nợ phải trả | cuối Quý 1, cuối Quý 2, cuối Quý 3, cuối năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |

Cả nhóm đạt ở lượt chạy 13/12/2026.

## 4. Chi tiết test case

### Các bước chung (CNTR-01 → CNTR-03)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Tuổi nợ phải trả có số tổng âm ở cả 4 mốc. Nhờ BA xác nhận dấu của số liệu.
- Hai bảng công nợ dùng chung màn hình với công nợ phải thu, chỉ khác tài khoản hoặc dòng đối chiếu. BA có cần tách test case QC riêng cho phía phải trả không?
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
