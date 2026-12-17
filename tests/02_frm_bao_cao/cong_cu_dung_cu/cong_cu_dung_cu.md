# Scenario kiểm thử: Nhóm Công cụ dụng cụ (danh sách, account.report)

- Phạm vi: 2 báo cáo trong menu **Kế toán > Báo cáo > Công cụ dụng cụ** (theo `tests/02_frm_bao_cao/README.md`):
  1. Sổ theo dõi công cụ dụng cụ — action 4884, `account.asset.asset`
  2. Bảng phân bổ CCDC/ PB chi phí trả trước — action 3351, report_id 40
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/cong_cu_dung_cu/test_cong_cu_dung_cu.py`
- Trạng thái: Nháp — đã chạy đủ 2 case: 2 đạt, 0 không đạt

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
| Sổ theo dõi công cụ dụng cụ (không có kỳ) | 4884 | 3.00 | — | 2.06 |
| Bảng phân bổ CCDC/ PB chi phí trả trước | 3351 | 8.64 | 31.80 | 25.06 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ theo dõi công cụ dụng cụ (không có kỳ) | 3.00 | — | — | — |
| Bảng phân bổ CCDC/ PB chi phí trả trước | 8.64 | 9.50 | 9.26 | 9.16 |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ theo dõi công cụ dụng cụ (không có kỳ) | — | — | — | — |
| Bảng phân bổ CCDC/ PB chi phí trả trước | 31.80 | 35.67 | 34.47 | 34.67 |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Sổ theo dõi công cụ dụng cụ (không có kỳ) | 2.06 | — | — | — |
| Bảng phân bổ CCDC/ PB chi phí trả trước | 25.06 | 29.95 | 27.77 | 29.20 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_so_ccdc | Sổ theo dõi công cụ dụng cụ | 0 phút 20 giây | 13/12 08:30 |
| test_phan_bo_ccdc | Bảng phân bổ CCDC/ PB chi phí trả trước | 6 phút 17 giây | 13/12 11:32 |

Cộng 2 case chạy trọn: khoảng 7 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Công cụ dụng cụ; tài liệu menu: Báo cáo → Báo cáo TSCĐ và CCDC | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Sổ theo dõi công cụ dụng cụ | danh sách (`account.asset.asset`) | Bánh răng > "Xuất toàn bộ". File: Tài sản (account.asset.asset).xlsx | tên file |
| Bảng phân bổ CCDC/ PB chi phí trả trước | account.report | Nút đã bấm: "Áp dụng", "PDF", "XLSX". File: bảng_phân_bổ_ccdc__pb_chi_phí_trả_trước.pdf, bảng_phân_bổ_ccdc__pb_chi_phí_trả_trước.xlsx. Dung lượng file theo kỳ: .pdf 458 → 506 KB; .xlsx 159 → 180 KB | tiêu đề màn hình, tên file, số tiền trên màn hình khác nhau giữa kỳ đầu và kỳ cuối |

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
| CCDC-01 | test_so_ccdc | Sổ theo dõi công cụ dụng cụ | không có kỳ | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| CCDC-02 | test_phan_bo_ccdc | Bảng phân bổ CCDC/ PB chi phí trả trước | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 10009 (đạt 8/8), 9710 (đạt 10, chưa đạt 12) |

Cả nhóm đạt ở lượt chạy 13/12/2026.

## 4. Chi tiết test case

### Các bước chung (CCDC-01 → CCDC-02)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: 1. Xem báo cáo (nếu báo cáo có màn hình xem)  2. In PDF  3. In Excel (nút nào không có thì bỏ).
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- "Sổ theo dõi công cụ dụng cụ" là màn hình danh sách tài sản, file xuất tên "Tài sản (account.asset.asset).xlsx". Tên này có chấp nhận được không?
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
