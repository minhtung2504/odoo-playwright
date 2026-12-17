# Scenario kiểm thử: Nhóm Hàng tồn kho (wizard)

- Phạm vi: 5 báo cáo trong menu **Kế toán > Báo cáo > Hàng tồn kho** (theo `tests/02_frm_bao_cao/README.md`):
  1. Thẻ Kho (S12-DN) — action 2353, `wizard.l10n_vn.c200_s12dn`
  2. Sổ chi tiết vật liệu, dụng cụ (S10-DN) — action 2351, `wizard.l10n_vn.c200_s10dn`
  3. Bảng kê Xuất-Nhập-Tồn (S11-DN) — action 2352, `wizard.l10n_vn.c200_s11dn`
  4. Bảng kê phiếu nhập — action 4634, `stock.receipt.register.wizard`
  5. Bảng kê phiếu xuất — action 4635, `stock.receipt.register.wizard`
- Tài liệu nguồn: `tests/02_frm_bao_cao/README.md`, `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md`, quy định chung `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`. Không tìm thấy tài liệu riêng cho từng báo cáo.
- Test case QC đã đối chiếu (mới ghép theo tên task, chưa đọc từng TC): mã task ở cột QC của mục 3.
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 13/12/2026
- File test: `tests/02_frm_bao_cao/hang_ton_kho/test_hang_ton_kho.py`
- Trạng thái: Nháp — đã chạy đủ 5 case: 0 đạt, 5 không đạt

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
| Thẻ Kho (S12-DN) | 2353 | — | 109.83 | — |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | 2351 | — | 111.52 | — |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | 2352 | — | ⚠️ > 120 | ⚠️ > 120 |
| Bảng kê phiếu nhập | 4634 | — | ⚠️ lỗi | 6.89 |
| Bảng kê phiếu xuất | 4635 | — | ⚠️ lỗi | 4.11 |

"—" là không đo được (không có nút, hoặc bị bỏ vì một thao tác trước đã hỏng).

### Thời gian đo theo từng kỳ

**Xem báo cáo (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Thẻ Kho (S12-DN) | — | — | — | — |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | — | — | — | — |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | — | — | — | — |
| Bảng kê phiếu nhập | — | — | — | — |
| Bảng kê phiếu xuất | — | — | — | — |

**In PDF (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Thẻ Kho (S12-DN) | 109.83 | ⚠️ 141.12 | — | — |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | 111.52 | ⚠️ 152.44 | — | — |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | ⚠️ > 120 | — | — | — |
| Bảng kê phiếu nhập | ⚠️ lỗi | — | — | — |
| Bảng kê phiếu xuất | ⚠️ lỗi | — | — | — |

**In Excel (giây)**

| Báo cáo | Quý 1 / kỳ 1 | 2 quý / kỳ 2 | 3 quý / kỳ 3 | Cả năm / kỳ 4 |
|---|---|---|---|---|
| Thẻ Kho (S12-DN) | — | — | — | — |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | — | — | — | — |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | ⚠️ > 120 | — | — | — |
| Bảng kê phiếu nhập | 6.89 | 10.05 | 15.08 | 22.42 |
| Bảng kê phiếu xuất | 4.11 | 7.92 | 11.17 | 12.17 |

### Thời gian chạy cả test case

| Hàm test | Báo cáo | Thời gian chạy | Đo lúc |
|---|---|---|---|
| test_the_kho | Thẻ Kho (S12-DN) | 4 phút 36 giây | 13/12 12:34 |
| test_so_vat_lieu | Sổ chi tiết vật liệu, dụng cụ (S10-DN) | 4 phút 53 giây | 13/12 11:10 |
| test_nhap_xuat_ton | Bảng kê Xuất-Nhập-Tồn (S11-DN) | 8 phút 24 giây | 13/12 11:19 |
| test_phieu_nhap | Bảng kê phiếu nhập | 1 phút 39 giây | 13/12 08:29 |
| test_phieu_xuat | Bảng kê phiếu xuất | 1 phút 20 giây | 13/12 11:20 |

Cộng 5 case chạy trọn: khoảng 21 phút.

<!-- HET_BANG_THOI_GIAN -->

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 13/12/2026) | Dùng trong test |
|---|---|---|---|
| Đường menu | README: Kế toán > Báo cáo > Hàng tồn kho; tài liệu menu: Báo cáo → Báo cáo tồn kho | Test mở thẳng bằng action id, đường menu không được kiểm trong lượt chạy này | Mở bằng action id |
| Thẻ Kho (S12-DN) | wizard (`wizard.l10n_vn.c200_s12dn`) | Nút đã bấm: "In". Chọn: product_id = DVQLK000078. File: Thẻ kho.pdf | tên file không phải tên kỹ thuật |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | wizard (`wizard.l10n_vn.c200_s10dn`) | Nút đã bấm: "In". Chọn: product_id = DVQLK000078. File: l10n_vn_xb_stock_reports.pdf | tên file không phải tên kỹ thuật |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | wizard (`wizard.l10n_vn.c200_s11dn`) | Nút đã bấm: "In", "Xuất Excel". File: không tải được file nào | đuôi file |
| Bảng kê phiếu nhập | wizard (`stock.receipt.register.wizard`) | Nút đã bấm: "Xuất PDF", "Xuất Excel". File: Stock_Receipt_Register_<từ>_<đến>.xlsx. Dung lượng file theo kỳ: .xlsx 328 → 1117 KB | tên file |
| Bảng kê phiếu xuất | wizard (`stock.receipt.register.wizard`) | Nút đã bấm: "Xuất PDF", "Xuất Excel". File: Stock_Delivery_Register_<từ>_<đến>.xlsx. Dung lượng file theo kỳ: .xlsx 164 → 660 KB | tên file |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn |
|---|---|---|---|
| Công ty test | res.company | CC1, company_id = 1, ghim bằng cookie `cids` | Có sẵn |
| Năm test | — | `date.today().year` (lần đo: 2026) | Tính động |
| Sản phẩm — nhiều phát sinh nhất | product.product | DVQLK000078, dùng cho HTK-01, HTK-02 | Có sẵn, chọn lúc chạy |
| Dữ liệu phát sinh | các model nguồn của báo cáo | dữ liệu năm test của CC1 | Có sẵn, không tạo, không xóa |

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**: mở báo cáo, rồi làm lần lượt từng kỳ.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| HTK-01 | test_the_kho | ⚠️ Thẻ Kho (S12-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | Không tìm thấy (tra bằng qc_refs.py theo tên báo cáo) |
| HTK-02 | test_so_vat_lieu | ⚠️ Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 11732 (đạt 9/9), 14310 (chưa ghi kết quả) |
| HTK-03 | test_nhap_xuat_ton | ⚠️ Bảng kê Xuất-Nhập-Tồn (S11-DN) | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14280 (đạt 4/4), 9675 (đạt 26), 7451, 10383, 10407, 10736, 12599 |
| HTK-04 | test_phieu_nhap | ⚠️ Bảng kê phiếu nhập | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14211 (đạt 40) |
| HTK-05 | test_phieu_xuat | ⚠️ Bảng kê phiếu xuất | Quý 1, lũy kế 2 quý, lũy kế 3 quý, cả năm | Cao | 14216 (đạt 46), 14043 (đạt 36/36) |

⚠️ = không đạt ở lượt chạy 13/12/2026, xem mục 4.

## 4. Chi tiết test case

### Các bước chung (HTK-01 → HTK-05)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; CC1 có dữ liệu trong năm test.
- Dữ liệu: theo mục 2, kỳ theo cột "Kỳ" ở mục 3.
- Bước 1 — mở báo cáo (hoặc hộp thoại), nhập điều kiện của kỳ.
- Lặp cho từng kỳ: bấm từng nút in.
- Kết quả mong đợi: mỗi lần bấm dưới 120 giây; file đúng đuôi và đúng tên; các điều kiểm ở cột "Dùng trong test" của mục 1.
- Chưa xác minh / không assert: định dạng, header, footer bên trong file; độ đúng của số tiền so với sổ sách.
- Ghi chú automation: nút đã hỏng ở một kỳ lũy kế thì không bấm lại ở kỳ dài hơn, nút khác vẫn chạy; riêng sai tên file thì ghi lỗi và vẫn đo tiếp.

### HTK-01 — Thẻ Kho (S12-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "In": Mất 141s mới có file, quá 2 phút — không đạt

Chạy lúc 12:30 13/12, ghi nhận một lần.

### HTK-02 — Sổ chi tiết vật liệu, dụng cụ (S10-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In": Tên file "l10n_vn_xb_stock_reports.pdf" không cho biết đúng báo cáo
- lũy kế 2 quý (Từ 01/01/2026 đến 30/06/2026), nút "In": Mất 152s mới có file, quá 2 phút — không đạt

Chạy lúc 11:06 13/12, ghi nhận một lần.

### HTK-03 — Bảng kê Xuất-Nhập-Tồn (S11-DN): ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "In": Chờ quá 2 phút vẫn chưa có kết quả — không đạt
- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "Xuất Excel": Chờ quá 2 phút vẫn chưa có kết quả — không đạt

Chạy lúc 11:11 13/12, ghi nhận một lần.

### HTK-04 — Bảng kê phiếu nhập: ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "Xuất PDF": Hệ thống báo lỗi: zipfile.BadZipFile: File is not a zip file

Chạy lúc 08:28 13/12, ghi nhận một lần.

### HTK-05 — Bảng kê phiếu xuất: ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

- Quý 1 (Từ 01/01/2026 đến 31/03/2026), nút "Xuất PDF": Hệ thống báo lỗi: zipfile.BadZipFile: File is not a zip file

Chạy lúc 11:19 13/12, ghi nhận một lần.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Bảng kê phiếu nhập và phiếu xuất: "Xuất PDF" lỗi server `BadZipFile`, còn Excel vẫn ra. Nhờ chuyển dev.
- Sổ chi tiết vật liệu in PDF ra tên file kỹ thuật `l10n_vn_xb_stock_reports.pdf`.
- Cả 3 sổ S10, S11, S12 chỉ có nút in, không xem được trên màn hình.
- Độ ưu tiên "Cao" cho mọi case là đề xuất, nhờ BA điều chỉnh nếu cần.
