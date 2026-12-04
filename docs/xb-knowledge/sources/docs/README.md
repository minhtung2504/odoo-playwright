# Tài liệu nghiệp vụ hệ thống — XB-KNOWLEDGE

Tài liệu mô tả hệ thống theo **chứng từ, quy trình và báo cáo** của từng lĩnh vực, dùng cho ba mục đích: đào tạo người dùng, hướng dẫn thao tác, và trả lời câu hỏi về tình trạng hiện tại của hệ thống.

Written for: người dùng nghiệp vụ và BA. Thuật ngữ theo đúng lĩnh vực (xem `_registry/glossary.md`).

## Cách đọc
- Tài liệu chia theo **phòng ban/phân hệ nghiệp vụ**, mỗi phòng ban một thư mục con (ví dụ `ke_toan_tai_chinh/`). Trong mỗi thư mục phòng ban có các thư mục con theo loại tài liệu: `models/` (chứng từ), `menus/` (menu), `reports/` (báo cáo), `security/` (phân quyền) — chỉ có khi phòng ban đó có tài liệu loại đó.

- Mỗi chứng từ có: để làm gì, vị trí menu, quy trình, hướng dẫn thao tác, ý nghĩa từng trường, công thức có ví dụ, quy tắc hệ thống chặn, báo cáo liên quan, và các điểm cần BA xác nhận.
- Phần "Tham chiếu kỹ thuật" ở cuối mỗi file dành cho BA/dev đối chiếu.
- Tài liệu không ghi tên module. Thông tin module nào, phiên bản nào nằm ở `_registry/`.

## Mục lục chứng từ (theo phòng ban)

## Kế toán & Tài chính (`ke_toan_tai_chinh/`)

### Kế toán – Báo cáo, Dự án
- [Phiếu chi phí công trình – Bảng kê vật tư (Job Cost Sheet, JCS)](ke_toan_tai_chinh/models/job_cost_sheet.md)

### Kế toán – Chi phí và thanh toán nhân viên
- [Tạm ứng nhân viên (Employee Advance)](ke_toan_tai_chinh/models/employee_advance.md)
- [Đề nghị thanh toán chi phí (Expense Request)](ke_toan_tai_chinh/models/expense_request.md)

### Kế toán – Công nợ
- [Đối ứng công nợ trên hóa đơn, bút toán và thanh toán](ke_toan_tai_chinh/models/account_counterpart.md)
- [Gộp hóa đơn (Merge Invoices)](ke_toan_tai_chinh/models/invoice_merge.md)

### Kế toán – Hóa đơn điện tử
- [Hóa đơn điện tử Việt Nam (E-Invoice)](ke_toan_tai_chinh/models/einvoice_vn.md)

### Kế toán – Ngân hàng
- [Sao kê ngân hàng: nhập file và nhận giao dịch tự động](ke_toan_tai_chinh/models/bank_statement_import.md)

### Kế toán – Phân bổ chi phí/doanh thu
- [Bảng phân bổ chi phí và doanh thu (Spread Costs/Revenues)](ke_toan_tai_chinh/models/account_spread.md)

### Kế toán – Quản trị ngân sách
- [Ngân sách (Budget)](ke_toan_tai_chinh/models/budget.md)

### Kế toán – Tài chính
- [Bù trừ công nợ (Business Offset)](ke_toan_tai_chinh/models/account_business_offset.md)
- [Kết chuyển tự động theo kỳ (Automatic Transfer)](ke_toan_tai_chinh/models/account_auto_transfer_model.md)
- [Thanh toán (Payment)](ke_toan_tai_chinh/models/account_payment.md)
- [Tài sản cố định và công cụ dụng cụ](ke_toan_tai_chinh/models/account_asset_asset.md)

### Kế toán – Vay và thanh toán
- [Liên kết giải ngân vay với đề nghị thanh toán](ke_toan_tai_chinh/models/loan_disbursement_bridge.md)

### Tài chính – Vay & cho vay
- [Hợp đồng cho vay (Lending)](ke_toan_tai_chinh/models/loan_lending_order.md)
- [Hợp đồng vay / cho vay — quy tắc dùng chung](ke_toan_tai_chinh/models/abstract_loan_order.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Bút toán và hóa đơn](ke_toan_tai_chinh/models/nen_account_move.md)
- [Mở rộng: Cột báo cáo](ke_toan_tai_chinh/models/nen_account_report_column.md)
- [Mở rộng: Dòng bút toán](ke_toan_tai_chinh/models/nen_account_move_line.md)
- [Mở rộng: Dòng sao kê ngân hàng](ke_toan_tai_chinh/models/nen_account_bank_statement_line.md)
- [Mở rộng: Khế ước nhận nợ](ke_toan_tai_chinh/models/nen_re_loan_note.md)
- [Mở rộng: Kế hoạch phân tích](ke_toan_tai_chinh/models/nen_account_analytic_plan.md)
- [Mở rộng: Mô hình phân bổ phân tích](ke_toan_tai_chinh/models/nen_account_analytic_distribution_model.md)
- [Mở rộng: Mẫu báo cáo tài chính](ke_toan_tai_chinh/models/nen_account_report.md)
- [Mở rộng: Mẫu hệ thống tài khoản](ke_toan_tai_chinh/models/nen_account_chart_template.md)
- [Mở rộng: Nhật ký (sổ)](ke_toan_tai_chinh/models/nen_account_journal.md)
- [Mở rộng: Sao kê ngân hàng](ke_toan_tai_chinh/models/nen_account_bank_statement.md)
- [Mở rộng: Thanh toán](ke_toan_tai_chinh/models/nen_account_payment.md)
- [Mở rộng: Thuế](ke_toan_tai_chinh/models/nen_account_tax.md)
- [Mở rộng: Tài khoản kế toán](ke_toan_tai_chinh/models/nen_account_account.md)
- [Mở rộng: Tài khoản phân tích](ke_toan_tai_chinh/models/nen_account_analytic_account.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Kế toán và tài chính](ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md)
- Báo cáo: [Báo cáo: Vay và cho vay](ke_toan_tai_chinh/reports/accounting_loan.md)
- Báo cáo: [Báo cáo: Bảng phân bổ chi phí và doanh thu](ke_toan_tai_chinh/reports/accounting_spread.md)
- Báo cáo: [Sổ chi tiết tài khoản (S38-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_tai_khoan_s38dn.md)
- Phân quyền: [Phân quyền: Vay và cho vay](ke_toan_tai_chinh/security/accounting_loan.md)
- Phân quyền: [Phân quyền: Bảng phân bổ chi phí và doanh thu](ke_toan_tai_chinh/security/accounting_spread.md)
- Báo cáo: [BÁO CÁO KẾT QUẢ HOẠT ĐỘNG SẢN XUẤT KINH DOANH](ke_toan_tai_chinh/reports/bao_cao_ket_qua_hoat_dong_san_xuat_kinh_doanh.md)
- Báo cáo: [Báo cáo kết quả hoạt động kinh doanh](ke_toan_tai_chinh/reports/bao_cao_ket_qua_hoat_dong_kinh_doanh.md)
- Báo cáo: [Bảng cân đối kế toán](ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_l10n_vn_cc1_account_reports.md)
- Báo cáo: [Báo cáo lưu chuyển tiền tệ (B03-DN)](ke_toan_tai_chinh/reports/bao_cao_luu_chuyen_tien_te_b03_dn.md)
- Báo cáo: [Báo cáo lưu chuyển tiền tệ (B03-DNN)](ke_toan_tai_chinh/reports/bao_cao_luu_chuyen_tien_te_b03_dnn.md)
- Báo cáo: [Bảng cân đối kế toán (B01-DN)](ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_b01_dn.md)
- Báo cáo: [Bảng cân đối kế toán (B01a-DNN)](ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_b01a_dnn.md)
- Báo cáo: [Bảng cân đối kế toán (B01b-DNN)](ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_b01b_dnn.md)
- Báo cáo: [Kết quả hoạt động kinh doanh (B02-DN)](ke_toan_tai_chinh/reports/ket_qua_hoat_dong_kinh_doanh_b02_dn.md)
- Báo cáo: [Kết quả hoạt động kinh doanh (B02-DNN)](ke_toan_tai_chinh/reports/ket_qua_hoat_dong_kinh_doanh_b02_dnn.md)
- Báo cáo: [Báo cáo lưu chuyển tiền tệ](ke_toan_tai_chinh/reports/bao_cao_luu_chuyen_tien_te.md)
- Báo cáo: [Bảng cân đối kế toán](ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_xb_account_reports.md)
- Báo cáo: [Bảng tóm tắt Hoạt động](ke_toan_tai_chinh/reports/bang_tom_tat_hoat_dong.md)
- Báo cáo: [Lãi và lỗ](ke_toan_tai_chinh/reports/lai_va_lo.md)
- Báo cáo: [Báo cáo theo dõi nợ quá hạn (S10-DN)](ke_toan_tai_chinh/reports/bao_cao_theo_doi_no_qua_han_s10_dn.md)
- Báo cáo: [Bảng cân đối phát sinh](ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh.md)
- Báo cáo: [Bảng cân đối phát sinh công nợ 1 tài khoản](ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_cong_no_1_tai_khoan.md)
- Báo cáo: [Bảng kê chi tiết thu tiền của hóa đơn](ke_toan_tai_chinh/reports/bang_ke_chi_tiet_thu_tien_cua_hoa_don.md)
- Báo cáo: [Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá](ke_toan_tai_chinh/reports/bang_ke_chi_tiet_thu_tien_theo_hoa_don_co_chenh_lech_ty_gia.md)
- Báo cáo: [Bảng phân bổ CCDC theo năm](ke_toan_tai_chinh/reports/bang_phan_bo_ccdc_theo_nam.md)
- Báo cáo: [Bảng phân bổ CCDC theo tháng](ke_toan_tai_chinh/reports/bang_phan_bo_ccdc_theo_thang.md)
- Báo cáo: [Bảng tổng hợp công nợ tạm ứng](ke_toan_tai_chinh/reports/bang_tong_hop_cong_no_tam_ung.md)
- Báo cáo: [Sổ Chi Tiết Tài Khoản (S38-DN) - CC1](ke_toan_tai_chinh/reports/so_chi_tiet_tai_khoan_s38_dn_cc1.md)
- Báo cáo: [Sổ quỹ của tài khoản 1111](ke_toan_tai_chinh/reports/so_quy_cua_tai_khoan_1111.md)
- Báo cáo: [Bảng phân bổ CCDC/ PB chi phí trả trước](ke_toan_tai_chinh/reports/bang_phan_bo_ccdc_pb_chi_phi_tra_truoc.md)
- Báo cáo: [Bảng tính phân bổ khấu hao tài sản cố định](ke_toan_tai_chinh/reports/bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.md)
- Báo cáo: [Chứng từ ghi sổ (S02a-DN)](ke_toan_tai_chinh/reports/chung_tu_ghi_so_s02a_dn.md)
- Báo cáo: [Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN)](ke_toan_tai_chinh/reports/so_cai_dung_cho_hinh_thuc_chung_tu_ghi_so_s02c1_dn.md)
- Báo cáo: [Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)](ke_toan_tai_chinh/reports/so_cai_dung_cho_hinh_thuc_nhat_ky_chung_tu_s05_dn.md)
- Báo cáo: [Sổ Nhật ký bán hàng (S03a4-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_ban_hang_s03a4_dn.md)
- Báo cáo: [Sổ Nhật ký chi tiền (S03a2-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_chi_tien_s03a2_dn.md)
- Báo cáo: [Sổ Nhật ký thu tiền (S03a1-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_thu_tien_s03a1_dn.md)
- Báo cáo: [Sổ chi tiết bán hàng (S35-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_ban_hang_s35_dn.md)
- Báo cáo: [Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te_s32_dn.md)
- Báo cáo: [Sổ chi tiết thuế GTGT được hoàn lại (S62-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_thue_gtgt_duoc_hoan_lai_s62_dn.md)
- Báo cáo: [Sổ chi tiết thuế GTGT được miễn giảm (S63-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_thue_gtgt_duoc_mien_giam_s63_dn.md)
- Báo cáo: [Sổ chi tiết tiền vay (S34-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_tien_vay_s34_dn.md)
- Báo cáo: [Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)](ke_toan_tai_chinh/reports/so_ke_toan_chi_tiet_quy_tien_mat_s07a_dn.md)
- Báo cáo: [Sổ nhật ký mua hàng (S03a3-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_mua_hang_s03a3_dn_l10n_vn_xb_account_reports_tt200.md)
- Báo cáo: [Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)](ke_toan_tai_chinh/reports/so_theo_doi_chi_tiet_nguon_von_kinh_doanh_s51_dn.md)
- Báo cáo: [Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)](ke_toan_tai_chinh/reports/so_theo_doi_thanh_toan_bang_ngoai_te_s33_dn.md)
- Báo cáo: [Sổ theo dõi thuế giá trị gia tăng (S61-DN)](ke_toan_tai_chinh/reports/so_theo_doi_thue_gia_tri_gia_tang_s61_dn.md)
- Báo cáo: [Sổ tài sản cố định (S21-DN)](ke_toan_tai_chinh/reports/so_tai_san_co_dinh_s21_dn.md)
- Báo cáo: [Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)](ke_toan_tai_chinh/reports/so_dang_ky_chung_tu_ghi_so_s02b_dn.md)
- Báo cáo: [Thẻ Tài sản cố định (S23-DN)](ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_reports_tt200.md)
- Báo cáo: [Bao gồm phân bổ theo vụ việc?](ke_toan_tai_chinh/reports/bao_gom_phan_bo_theo_vu_viec.md)
- Báo cáo: [Sổ cái](ke_toan_tai_chinh/reports/so_cai.md)
- Báo cáo: [Sổ cái đối tác](ke_toan_tai_chinh/reports/so_cai_doi_tac.md)
- Báo cáo: [Tuổi nợ phải thu](ke_toan_tai_chinh/reports/tuoi_no_phai_thu.md)
- Báo cáo: [Tuổi nợ phải trả](ke_toan_tai_chinh/reports/tuoi_no_phai_tra.md)
- Báo cáo: [Bảng cân đối phát sinh công nợ công trình](ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_cong_no_cong_trinh.md)
- Báo cáo: [Bảng cân đối phát sinh theo vụ việc](ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_theo_vu_viec.md)
- Báo cáo: [Bảng kê chứng từ](ke_toan_tai_chinh/reports/bang_ke_chung_tu.md)
- Báo cáo: [Bảng kê chứng từ theo hợp đồng](ke_toan_tai_chinh/reports/bang_ke_chung_tu_theo_hop_dong.md)
- Báo cáo: [Bảng kê chứng từ theo tài khoản đối ứng](ke_toan_tai_chinh/reports/bang_ke_chung_tu_theo_tai_khoan_doi_ung_xb_account_reports_custom.md)
- Báo cáo: [Bảng tổng hợp công nợ nhiều tài khoản](ke_toan_tai_chinh/reports/bang_tong_hop_cong_no_nhieu_tai_khoan.md)
- Báo cáo: [Sổ chi tiết công nợ của 1 khách hàng](ke_toan_tai_chinh/reports/so_chi_tiet_cong_no_cua_1_khach_hang_xb_account_reports_custom.md)
- Báo cáo: [Sổ chi tiết hợp đồng (S35-DN) - CC1](ke_toan_tai_chinh/reports/so_chi_tiet_hop_dong_s35_dn_cc1.md)
- Báo cáo: [Tổng hợp số phát sinh theo tài khoản đối ứng](ke_toan_tai_chinh/reports/tong_hop_so_phat_sinh_theo_tai_khoan_doi_ung.md)
- Báo cáo: [Print Maintenance Request](ke_toan_tai_chinh/reports/print_maintenance_request.md)
- Báo cáo: [Phiếu kế toán tổng hợp](ke_toan_tai_chinh/reports/phieu_ke_toan_tong_hop.md)
- Báo cáo: [Xuất/Nhập bút toán](ke_toan_tai_chinh/reports/xuat_nhap_but_toan.md)
- Báo cáo: [Xuất/Nhập hóa đơn khách hàng](ke_toan_tai_chinh/reports/xuat_nhap_hoa_don_khach_hang.md)
- Báo cáo: [Xuất/Nhập hóa đơn nhà cung cấp](ke_toan_tai_chinh/reports/xuat_nhap_hoa_don_nha_cung_cap.md)
- Báo cáo: [Xuất/Nhập hạng mục bút toán](ke_toan_tai_chinh/reports/xuat_nhap_hang_muc_but_toan.md)
- Báo cáo: [BM.01TT - Báo cáo đề nghị tạm ứng](ke_toan_tai_chinh/reports/bm_01tt_bao_cao_de_nghi_tam_ung.md)
- Báo cáo: [Chứng từ hạch toán](ke_toan_tai_chinh/reports/chung_tu_hach_toan.md)
- Báo cáo: [Chứng từ hạch toán công nợ](ke_toan_tai_chinh/reports/chung_tu_hach_toan_cong_no.md)
- Báo cáo: [Chứng từ kế toán_mẫu mới (PDF)](ke_toan_tai_chinh/reports/chung_tu_ke_toan_mau_moi_pdf.md)
- Báo cáo: [Chứng từ kế toán_mẫu mới (XLSX)](ke_toan_tai_chinh/reports/chung_tu_ke_toan_mau_moi_xlsx.md)
- Báo cáo: [Phiếu Chi](ke_toan_tai_chinh/reports/phieu_chi.md)
- Báo cáo: [Phiếu Nhập Mua (PDF)](ke_toan_tai_chinh/reports/phieu_nhap_mua_pdf.md)
- Báo cáo: [Phiếu Nhập Mua (XLSX)](ke_toan_tai_chinh/reports/phieu_nhap_mua_xlsx.md)
- Báo cáo: [Phiếu Thu](ke_toan_tai_chinh/reports/phieu_thu.md)
- Báo cáo: [Phiếu Thu/Chi (Mẫu 01-TT/02-TT)](ke_toan_tai_chinh/reports/phieu_thu_chi_mau_01_tt_02_tt_l10n_vn_xb.md)
- Báo cáo: [Phiếu Thu/Chi (Mẫu 01-TT/02-TT)](ke_toan_tai_chinh/reports/phieu_thu_chi_mau_01_tt_02_tt_l10n_vn_xb.ollama.md)
- Báo cáo: [Phiếu kế toán](ke_toan_tai_chinh/reports/phieu_ke_toan.md)
- Báo cáo: [Xem trước Mẫu Báo cáo Kế toán Việt Nam Tiêu chuẩn](ke_toan_tai_chinh/reports/xem_truoc_mau_bao_cao_ke_toan_viet_nam_tieu_chuan.md)
- Báo cáo: [Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn](ke_toan_tai_chinh/reports/xem_truoc_mau_bao_cao_thong_tu_ke_toan_viet_nam_tieu_chuan.md)
- Báo cáo: [Thẻ tài sản cố định (S23-DN)](ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_asset.md)
- Báo cáo: [Bảng kê Xuất-Nhập-Tồn](ke_toan_tai_chinh/reports/bang_ke_xuat_nhap_ton.md)
- Báo cáo: [Progress Billing](ke_toan_tai_chinh/reports/progress_billing.md)
- Báo cáo: [Bù trừ công nợ](ke_toan_tai_chinh/reports/bu_tru_cong_no.md)
- Báo cáo: [Giấy Đề Nghị Giải Ngân (BIDV)](ke_toan_tai_chinh/reports/giay_de_nghi_giai_ngan_bidv.md)
- Báo cáo: [Bút toán](ke_toan_tai_chinh/reports/but_toan.md)
- Báo cáo: [UNC - Agribank (A4)](ke_toan_tai_chinh/reports/unc_agribank_a4.md)
- Báo cáo: [UNC - BIDV (A5)](ke_toan_tai_chinh/reports/unc_bidv_a5.md)
- Báo cáo: [UNC - BVBank (A5)](ke_toan_tai_chinh/reports/unc_bvbank_a5.md)
- Báo cáo: [UNC - Indovina (A4)](ke_toan_tai_chinh/reports/unc_indovina_a4.md)
- Báo cáo: [UNC - MB Bank (A5)](ke_toan_tai_chinh/reports/unc_mb_bank_a5.md)
- Báo cáo: [UNC - MBV (A5)](ke_toan_tai_chinh/reports/unc_mbv_a5.md)
- Báo cáo: [UNC - NCB (A5)](ke_toan_tai_chinh/reports/unc_ncb_a5.md)
- Báo cáo: [UNC - Nam A Bank (A4)](ke_toan_tai_chinh/reports/unc_nam_a_bank_a4.md)
- Báo cáo: [UNC - OCB (A5)](ke_toan_tai_chinh/reports/unc_ocb_a5.md)
- Báo cáo: [UNC - PGBank (A5)](ke_toan_tai_chinh/reports/unc_pgbank_a5.md)
- Báo cáo: [UNC - SHB (A5)](ke_toan_tai_chinh/reports/unc_shb_a5.md)
- Báo cáo: [UNC - Sacombank (A4)](ke_toan_tai_chinh/reports/unc_sacombank_a4.md)
- Báo cáo: [UNC - TPBank (A5)](ke_toan_tai_chinh/reports/unc_tpbank_a5.md)
- Báo cáo: [UNC - Techcombank (A5)](ke_toan_tai_chinh/reports/unc_techcombank_a5.md)
- Báo cáo: [UNC - VIB (A4)](ke_toan_tai_chinh/reports/unc_vib_a4.md)
- Báo cáo: [UNC - VPBank (A5)](ke_toan_tai_chinh/reports/unc_vpbank_a5.md)
- Báo cáo: [UNC - Vietcombank (A5)](ke_toan_tai_chinh/reports/unc_vietcombank_a5.md)
- Báo cáo: [UNC - Vietinbank (A5)](ke_toan_tai_chinh/reports/unc_vietinbank_a5.md)
- Báo cáo: [UNC chung (BIDV, SHB, VCB, VTB) (A5)](ke_toan_tai_chinh/reports/unc_chung_bidv_shb_vcb_vtb_a5.md)
- Báo cáo: [Bảng kê chứng từ theo tài khoản đối ứng](ke_toan_tai_chinh/reports/bang_ke_chung_tu_theo_tai_khoan_doi_ung_xb_account_reports_custom.ollama.md)
- Báo cáo: [Tóm tắt phê duyệt](ke_toan_tai_chinh/reports/tom_tat_phe_duyet.md)
- Báo cáo: [Nhật ký hoạt động](ke_toan_tai_chinh/reports/nhat_ky_hoat_dong.md)
- Báo cáo: [Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử](ke_toan_tai_chinh/reports/tiet_kiem_sinh_thai_bang_cach_su_dung_chu_ky_dien_tu.md)
- Báo cáo: [Dòng bút toán đối ứng](ke_toan_tai_chinh/reports/dong_but_toan_doi_ung.md)
- Báo cáo: [Phân tích tài sản](ke_toan_tai_chinh/reports/phan_tich_tai_san.md)
- Báo cáo: [Budget Report](ke_toan_tai_chinh/reports/budget_report.md)
- Báo cáo: [Report Template Union](ke_toan_tai_chinh/reports/report_template_union.md)
- Báo cáo: [Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)](ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_ban_ra_01_1_gtgt.md)
- Báo cáo: [Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)](ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_mua_vao_01_2_gtgt.md)
- Báo cáo: [Sổ cái (S03b-DN)](ke_toan_tai_chinh/reports/so_cai_s03b_dn.md)
- Báo cáo: [Sổ nhật ký chung (S03a-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_chung_s03a_dn.md)
- Báo cáo: [Sổ quỹ tiền mặt (S07-DN)](ke_toan_tai_chinh/reports/so_quy_tien_mat_s07_dn.md)
- Báo cáo: [Sổ tiền gửi ngân hàng (S08-DN)](ke_toan_tai_chinh/reports/so_tien_gui_ngan_hang_s08_dn.md)
- Báo cáo: [Sổ nhật ký mua hàng (S03a3-DN)](ke_toan_tai_chinh/reports/so_nhat_ky_mua_hang_s03a3_dn_l10n_vn_xb_account_reports_tt200.ollama.md)
- Báo cáo: [Thẻ Tài sản cố định (S23-DN)](ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_reports_tt200.ollama.md)
- Báo cáo: [Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)](ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_ban_ra_01_gtgt_tt89_2026.md)
- Báo cáo: [Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)](ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_mua_vao_01_gtgt_tt89_2026_l10n_vn_xb_account_reports_tt89.md)
- Báo cáo: [Bảng kê Xuất-Nhập-Tồn (S11-DN)](ke_toan_tai_chinh/reports/bang_ke_xuat_nhap_ton_s11_dn.md)
- Báo cáo: [Bảng kê nhập kho hàng hóa](ke_toan_tai_chinh/reports/bang_ke_nhap_kho_hang_hoa.md)
- Báo cáo: [Sổ chi tiết vật liệu, dụng cụ (S10-DN)](ke_toan_tai_chinh/reports/so_chi_tiet_vat_lieu_dung_cu_s10_dn.md)
- Báo cáo: [Thẻ Kho (S12-DN)](ke_toan_tai_chinh/reports/the_kho_s12_dn.md)
- Báo cáo: [Bảng cân đối phát sinh công nợ](ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_cong_no.md)
- Báo cáo: [Sổ chi tiết công nợ của 1 khách hàng](ke_toan_tai_chinh/reports/so_chi_tiet_cong_no_cua_1_khach_hang_xb_account_reports_custom.ollama.md)
- Báo cáo: [Sổ tổng hợp chữ T của một tài khoản](ke_toan_tai_chinh/reports/so_tong_hop_chu_t_cua_mot_tai_khoan.md)
- Báo cáo: [Overview](ke_toan_tai_chinh/reports/overview.md)
- Báo cáo: [Tổng quan báo cáo](ke_toan_tai_chinh/reports/tong_quan_bao_cao.md)

## Nhân sự & Tiền lương (`nhan_su_luong/`)

### Nhân sự & Lương
- [Bảng công và phiếu công theo kỳ](nhan_su_luong/models/work_entry_log.md)
- [Cấu hình tính lương: cấu trúc, quy tắc, chu kỳ, lương nhập ngoài và thuế TNCN](nhan_su_luong/models/hr_salary_structure.md)
- [Phiếu lương và Bảng lương](nhan_su_luong/models/hr_payslip.md)
- [Phúc lợi của nhân viên: mẫu, theo vị trí và trên hợp đồng](nhan_su_luong/models/hr_advantage_template.md)
- [Đăng ký đóng góp từ lương (bảo hiểm và các khoản đóng theo lương)](nhan_su_luong/models/hr_contribution_register.md)

### Nhân sự – Chấm công
- [Chấm công thủ công](nhan_su_luong/models/manual_attendance.md)
- [Máy chấm công (kết nối thiết bị vân tay, thẻ, khuôn mặt)](nhan_su_luong/models/attendance_device.md)

### Nhân sự – Công tác
- [Đề nghị đi công tác của nhân viên](nhan_su_luong/models/business_trip_request.md)

### Nhân sự – Hợp đồng
- [Hợp đồng lao động (phần mở rộng)](nhan_su_luong/models/hr_contract.md)

### Nhân sự – Khen thưởng
- [Khen thưởng nhân viên](nhan_su_luong/models/hr_award.md)

### Nhân sự – Kỷ luật
- [Kỷ luật nhân viên](nhan_su_luong/models/hr_discipline.md)

### Nhân sự – Lập kế hoạch ca làm
- [Lập kế hoạch ca làm (lịch phân ca)](nhan_su_luong/models/planning_slot.md)

### Nhân sự – Nghỉ phép
- [Cấp nghỉ phép theo kế hoạch tích lũy (cấp nghỉ phép năm)](nhan_su_luong/models/leave_accrual_plan.md)

### Nhân sự – Nghỉ việc
- [Nghỉ việc của nhân viên](nhan_su_luong/models/employee_resignation.md)

### Nhân sự – Phúc lợi
- [Bảo hiểm phúc lợi của nhân viên](nhan_su_luong/models/hr_welfare_insurance.md)

### Nhân sự – Quá trình công tác
- [Quá trình công tác của nhân viên (nhận việc, thuyên chuyển, nghỉ việc)](nhan_su_luong/models/hr_reclassify_employee.md)

### Nhân sự – Thi đua
- [Cuộc thi nội bộ (thi đua, sáng kiến, ảnh đẹp)](nhan_su_luong/models/hr_contest.md)

### Nhân sự – Tuyển dụng
- [Yêu cầu tuyển dụng nhân sự](nhan_su_luong/models/hr_recruitment_request.md)
- [Ứng viên tuyển dụng: hồ sơ, phỏng vấn, nhận việc và chuyển thành nhân viên](nhan_su_luong/models/hr_applicant.md)

### Nhân sự – Tăng ca
- [Kế hoạch làm thêm giờ (tăng ca)](nhan_su_luong/models/overtime_plan.md)

### Nhân sự – Đánh giá
- [Kết quả KPI trong kỳ đánh giá nhân viên](nhan_su_luong/models/kpi_result.md)
- [Đánh giá nhân viên (kỳ đánh giá)](nhan_su_luong/models/hr_appraisal.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Bảng kế hoạch](nhan_su_luong/models/nen_planning_sheet.md)
- [Mở rộng: Bệnh viện (thông tin nhân viên)](nhan_su_luong/models/nen_hr_hospital.md)
- [Mở rộng: Chi phí nhân viên](nhan_su_luong/models/nen_hr_expense.md)
- [Mở rộng: Chấm công vào ra](nhan_su_luong/models/nen_hr_attendance.md)
- [Mở rộng: Câu hỏi khảo sát](nhan_su_luong/models/nen_survey_question.md)
- [Mở rộng: Danh mục khảo sát](nhan_su_luong/models/nen_survey_category.md)
- [Mở rộng: Gói bài kiểm tra](nhan_su_luong/models/nen_jobtest_package.md)
- [Mở rộng: Hồ sơ nhân viên](nhan_su_luong/models/nen_employee_document.md)
- [Mở rộng: Khảo sát](nhan_su_luong/models/nen_survey_survey.md)
- [Mở rộng: Kỹ năng ứng viên](nhan_su_luong/models/nen_hr_applicant_skill.md)
- [Mở rộng: Lịch làm việc](nhan_su_luong/models/nen_resource_calendar.md)
- [Mở rộng: Mục công việc chấm công lương](nhan_su_luong/models/nen_hr_work_entry.md)
- [Mở rộng: Nghỉ phép](nhan_su_luong/models/nen_hr_leave.md)
- [Mở rộng: Ngày nghỉ theo lịch làm việc](nhan_su_luong/models/nen_resource_calendar_leaves.md)
- [Mở rộng: Nhân viên](nhan_su_luong/models/nen_hr_employee.md)
- [Mở rộng: Phòng ban](nhan_su_luong/models/nen_hr_department.md)
- [Mở rộng: Wizard nghỉ việc](nhan_su_luong/models/nen_hr_departure_wizard.md)
- [Mở rộng: Đợt lương](nhan_su_luong/models/nen_hr_payslip_run.md)

### Khác (bổ sung sau README gốc)
- [Kế hoạch định biên nhân sự (Staffing Plan)](nhan_su_luong/models/staffing_plan.md)
- [Quyết định khen thưởng và kỷ luật](nhan_su_luong/models/hr_decision.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Nhân sự và lương](nhan_su_luong/menus/nhan_su_luong.md)
- Báo cáo: [BM.01TT - Báo cáo đề nghị tạm ứng](nhan_su_luong/reports/bm_01tt_bao_cao_de_nghi_tam_ung.md)
- Báo cáo: [BM.02TT - Báo cáo đề nghị thanh toán](nhan_su_luong/reports/bm_02tt_bao_cao_de_nghi_thanh_toan.md)
- Báo cáo: [BM.03TT - Báo cáo thanh toán tạm ứng](nhan_su_luong/reports/bm_03tt_bao_cao_thanh_toan_tam_ung.md)
- Báo cáo: [DS hợp đồng hiện hành](nhan_su_luong/reports/ds_hop_dong_hien_hanh.md)
- Báo cáo: [Phiếu lương](nhan_su_luong/reports/phieu_luong_cc1_hcm_payslip_report.md)
- Báo cáo: [Quyết toán thôi việc](nhan_su_luong/reports/quyet_toan_thoi_viec.md)
- Báo cáo: [Bảng mô tả công việc](nhan_su_luong/reports/bang_mo_ta_cong_viec.md)
- Báo cáo: [Danh mục hồ sơ nhận việc](nhan_su_luong/reports/danh_muc_ho_so_nhan_viec.md)
- Báo cáo: [Mẫu mã QR cho Thông tin Ứng viên](nhan_su_luong/reports/mau_ma_qr_cho_thong_tin_ung_vien.md)
- Báo cáo: [Phiếu duyệt lương](nhan_su_luong/reports/phieu_duyet_luong.md)
- Báo cáo: [Phiếu thay đổi tình trạng nhân sự](nhan_su_luong/reports/phieu_thay_doi_tinh_trang_nhan_su.md)
- Báo cáo: [Phiếu ứng tuyển nội bộ](nhan_su_luong/reports/phieu_ung_tuyen_noi_bo.md)
- Báo cáo: [Thông tin ứng viên](nhan_su_luong/reports/thong_tin_ung_vien.md)
- Báo cáo: [Thư mời nhận việc](nhan_su_luong/reports/thu_moi_nhan_viec.md)
- Báo cáo: [Yêu cầu tuyển dụng](nhan_su_luong/reports/yeu_cau_tuyen_dung.md)
- Báo cáo: [PHIẾU ĐÁNH GIÁ PHỎNG VẤN](nhan_su_luong/reports/phieu_danh_gia_phong_van.md)
- Báo cáo: [In bảng tính chi phí làm thêm giờ](nhan_su_luong/reports/in_bang_tinh_chi_phi_lam_them_gio.md)
- Báo cáo: [14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC](nhan_su_luong/reports/14_form_qdtv_theo_don_nghi_viec.md)
- Báo cáo: [Báo cáo tiến độ đánh giá PA](nhan_su_luong/reports/bao_cao_tien_do_danh_gia_pa_cc1_pa.md)
- Báo cáo: [Bảng tổng hợp kết quả PA](nhan_su_luong/reports/bang_tong_hop_ket_qua_pa.md)
- Báo cáo: [Mã QR thiết bị chấm công](nhan_su_luong/reports/ma_qr_thiet_bi_cham_cong.md)
- Báo cáo: [In kết quả cuộc thi](nhan_su_luong/reports/in_ket_qua_cuoc_thi.md)
- Báo cáo: [QR Code](nhan_su_luong/reports/qr_code.md)
- Báo cáo: [Bảng lương (PDF)](nhan_su_luong/reports/bang_luong_pdf.md)
- Báo cáo: [Chi tiết phiếu lương](nhan_su_luong/reports/chi_tiet_phieu_luong.md)
- Báo cáo: [Chi tiết phiếu lương theo Đăng ký đóng góp](nhan_su_luong/reports/chi_tiet_phieu_luong_theo_dang_ky_dong_gop_xb_hr_payroll.md)
- Báo cáo: [Phiếu lương](nhan_su_luong/reports/phieu_luong_xb_hr_payroll.md)
- Báo cáo: [Thống kê đánh giá](nhan_su_luong/reports/thong_ke_danh_gia.md)
- Báo cáo: [Báo cáo kỹ năng đánh giá](nhan_su_luong/reports/bao_cao_ky_nang_danh_gia.md)
- Báo cáo: [Báo cáo phân tích Hợp đồng - Nhân viên](nhan_su_luong/reports/bao_cao_phan_tich_hop_dong_nhan_vien.md)
- Báo cáo: [Employee Advance Journal Items Union](nhan_su_luong/reports/employee_advance_journal_items_union.md)
- Báo cáo: [Chi tiết nghỉ](nhan_su_luong/reports/chi_tiet_nghi.md)
- Báo cáo: [Tăng ca Nhân viên](nhan_su_luong/reports/tang_ca_nhan_vien.md)
- Báo cáo: [Phân tích Lương](nhan_su_luong/reports/phan_tich_luong.md)
- Báo cáo: [Phân tích Thuế thu nhập cá nhân](nhan_su_luong/reports/phan_tich_thue_thu_nhap_ca_nhan.md)
- Báo cáo: [Phân tích Đóng góp từ Lương](nhan_su_luong/reports/phan_tich_dong_gop_tu_luong.md)
- Báo cáo: [Thâm niên nhân viên](nhan_su_luong/reports/tham_nien_nhan_vien.md)
- Báo cáo: [In bảng lương nhân viên](nhan_su_luong/reports/in_bang_luong_nhan_vien.md)
- Báo cáo: [Báo cáo tiến độ đánh giá PA](nhan_su_luong/reports/bao_cao_tien_do_danh_gia_pa_cc1_pa.ollama.md)
- Báo cáo: [Chi tiết phiếu lương theo Đăng ký đóng góp](nhan_su_luong/reports/chi_tiet_phieu_luong_theo_dang_ky_dong_gop_xb_hr_payroll.ollama.md)
- Báo cáo: [Appraisal Survey Results (/appraisal/<int:appraisal_id>/results)](nhan_su_luong/reports/appraisal_survey_results_appraisal_int_appraisal_id_results.md)

## Mua hàng (Cung ứng) (`mua_hang/`)

### Kho & Mua sắm nội bộ
- [Đăng ký văn phòng phẩm (đăng ký vật tư)](mua_hang/models/material_requisition.md)

### Mua hàng – Hóa đơn nhà cung cấp
- [Đọc hóa đơn mua bằng AI (OCR) và đối chiếu với đơn mua](mua_hang/models/vendor_bill_ocr.md)

### Mua hàng – Phụ lục hợp đồng
- [Phụ lục hợp đồng mua hàng (sửa số lượng, đơn giá đơn mua đã xác nhận)](mua_hang/models/purchase_amendment.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Dòng đơn mua hàng](mua_hang/models/nen_purchase_order_line.md)
- [Mở rộng: Lý do trả hàng](mua_hang/models/nen_product_return_reason.md)
- [Mở rộng: Thông tin nhà cung cấp của sản phẩm](mua_hang/models/nen_product_supplierinfo.md)
- [Đơn mua hàng: phần mở rộng của Xboss](mua_hang/models/nen_purchase_order.md)

### Khác (bổ sung sau README gốc)
- [Yêu cầu mua hàng của nhân viên (Material Purchase Requisition)](mua_hang/models/material_purchase_requisition.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Mua hàng](mua_hang/menus/mua_hang.md)
- Báo cáo: [Purchase Order (.pdf)](mua_hang/reports/purchase_order_pdf_cc1_purchase_report.md)
- Báo cáo: [Purchase Order (.xlsx)](mua_hang/reports/purchase_order_xlsx_cc1_purchase_report.md)
- Báo cáo: [Request for Quotation (.pdf)](mua_hang/reports/request_for_quotation_pdf.md)
- Báo cáo: [Bảng đánh giá & chấp thuận chọn NCC](mua_hang/reports/bang_danh_gia_chap_thuan_chon_ncc.md)
- Báo cáo: [Material Purchase Order](mua_hang/reports/material_purchase_order.md)
- Báo cáo: [Purchase Requisition PDF](mua_hang/reports/purchase_requisition_pdf.md)
- Báo cáo: [Purchase Requisition](mua_hang/reports/purchase_requisition.md)
- Báo cáo: [Purchase addendum](mua_hang/reports/purchase_addendum.md)
- Báo cáo: [Purchase Order & Blanket Order Union](mua_hang/reports/purchase_order_blanket_order_union.md)
- Báo cáo: [Chênh lệch giá ĐMH và hóa đơn NCC](mua_hang/reports/chenh_lech_gia_dmh_va_hoa_don_ncc.md)

## Bán hàng & Kinh doanh (CRM) (`ban_hang/`)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Cơ hội bán hàng](ban_hang/models/nen_crm_lead.md)
- [Mở rộng: Dòng đơn bán hàng](ban_hang/models/nen_sale_order_line.md)
- [Đơn bán hàng: phần mở rộng của Xboss](ban_hang/models/nen_sale_order.md)

### Khác (bổ sung sau README gốc)
- [Đơn hàng khung bán (Sale Blanket Order)](ban_hang/models/sale_blanket_order.md)
- [Phụ lục hợp đồng bán hàng (sale.amendment)](ban_hang/models/sale_amendment.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Bán hàng](ban_hang/menus/ban_hang.md)
- Báo cáo: [[CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF)](ban_hang/reports/cc1_kdvt_01_bm06_others_and_steel_material_quotation_trading_pdf.md)
- Báo cáo: [[CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading)](ban_hang/reports/cc1_kdvt_01_bm06_others_and_steel_material_quotation_trading.md)
- Báo cáo: [[CC1-KDVT-01-BM06] Steel Material Quotation](ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation.md)
- Báo cáo: [[CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF)](ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation_trading_pdf.md)
- Báo cáo: [[CC1-KDVT-01-BM06] Steel Material Quotation (Trading)](ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation_trading.md)
- Báo cáo: [[CC1-KDVT-01-BM08] Other Material Quotation](ban_hang/reports/cc1_kdvt_01_bm08_other_material_quotation.md)
- Báo cáo: [Blanket Order](ban_hang/reports/blanket_order.md)
- Báo cáo: [Contract Amendment](ban_hang/reports/contract_amendment.md)
- Báo cáo: [Phân tích MRR thuê bao](ban_hang/reports/phan_tich_mrr_thue_bao.md)
- Báo cáo: [Phân tích MRR tỷ lệ giữ chân/rời bỏ](ban_hang/reports/phan_tich_mrr_ty_le_giu_chan_roi_bo.md)

## Kho vận & Sản xuất (`kho_san_xuat/`)

### Kho & Kế toán giá vốn
- [Tính giá vốn bình quân theo kỳ (giá vốn xuất kho)](kho_san_xuat/models/compute_cost_price.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Báo cáo kho tóm tắt](kho_san_xuat/models/nen_stock_report_abstract.md)
- [Mở rộng: Chi phí nhập kho](kho_san_xuat/models/nen_stock_landed_cost.md)
- [Mở rộng: Cấu hình mã vạch](kho_san_xuat/models/nen_barcode_nomenclature.md)
- [Mở rộng: Dòng phân bổ chi phí nhập kho](kho_san_xuat/models/nen_stock_valuation_adjustment_lines.md)
- [Mở rộng: Dịch chuyển kho](kho_san_xuat/models/nen_stock_move.md)
- [Mở rộng: Giá vốn bình quân](kho_san_xuat/models/nen_stock_average_cost_price.md)
- [Mở rộng: Kho](kho_san_xuat/models/nen_stock_warehouse.md)
- [Mở rộng: Loại phiếu kho](kho_san_xuat/models/nen_stock_picking_type.md)
- [Mở rộng: Phiếu kho](kho_san_xuat/models/nen_stock_picking.md)
- [Mở rộng: Số lô, số serial](kho_san_xuat/models/nen_stock_lot.md)
- [Mở rộng: Tồn kho theo vị trí](kho_san_xuat/models/nen_stock_quant.md)
- [Mở rộng: Vị trí kho](kho_san_xuat/models/nen_stock_location.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Tồn kho và sản xuất](kho_san_xuat/menus/kho_san_xuat.md)
- Báo cáo: [[CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF](kho_san_xuat/reports/cc1_kdvt_bien_ban_giao_nhan_vat_tu_khac_pdf.md)
- Báo cáo: [[CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX](kho_san_xuat/reports/cc1_kdvt_bien_ban_giao_nhan_vat_tu_khac_xlsx.md)
- Báo cáo: [[CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF](kho_san_xuat/reports/cc1_kdvt_bien_ban_giao_nhan_vat_tu_thep_pdf.md)
- Báo cáo: [[CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX](kho_san_xuat/reports/cc1_kdvt_bien_ban_giao_nhan_vat_tu_thep_xlsx.md)
- Báo cáo: [Phiếu Xuất Kho (PDF)](kho_san_xuat/reports/phieu_xuat_kho_pdf.md)
- Báo cáo: [Phiếu Xuất Kho (XLSX)](kho_san_xuat/reports/phieu_xuat_kho_xlsx.md)
- Báo cáo: [CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA](kho_san_xuat/reports/cc1_kdvt_01_bm20_bien_ban_giao_nhan_hang_hoa.md)
- Báo cáo: [Bảng kê phiếu nhập](kho_san_xuat/reports/bang_ke_phieu_nhap.md)

## Dự án & Thi công (`du_an_thi_cong/`)

### Dự án
- [Công việc dự án: giao việc, chuyển giai đoạn, mã WBS và cảnh báo hạn](du_an_thi_cong/models/project_task.md)
- [Lịch tiến độ dự án dạng Gantt (lập lịch nhiệm vụ, phụ thuộc và đường cơ sở)](du_an_thi_cong/models/project_gantt.md)

### Dự án – Phân công vai trò
- [Vai trò và phân công trong dự án](du_an_thi_cong/models/project_role.md)

### Dự án – KPI công trình
- [Số dư đầu kỳ KPI công trình](du_an_thi_cong/models/kpi_opening.md)
- [Bảng Dòng tiền thi công: cách tính thu, chi, cân đối và trạng thái](du_an_thi_cong/models/xb_cons_kpi_cashflow.md)

### Dự án – Kiểm soát chất lượng và kiểm toán
- [Kiểm toán dự án (kế hoạch, kiểm toán, không phù hợp NCR và hành động khắc phục CAR)](du_an_thi_cong/models/project_audit.md)

### Dự án – Ngân sách và chi phí công trình
- [Ngân sách theo bảng chi phí công trình (Budget for Job Costing)](du_an_thi_cong/models/budget_job_costing.md)

### Dự án – Theo dõi vấn đề
- [Vấn đề phát sinh trong dự án (project issue)](du_an_thi_cong/models/project_issue.md)

### Dự án – Thi công và chi phí công trình
- [Bảng chi phí công trình (Job Costing)](du_an_thi_cong/models/job_costing.md)

### Dự án – Thầu phụ và nghiệm thu
- [Báo cáo tiến độ sản lượng (Progress Report)](du_an_thi_cong/models/progress_report.md)

### Dự án – Tiến độ và thanh toán
- [Kế hoạch thanh toán và đường cong S (Payment Plan)](du_an_thi_cong/models/payment_plan_scurve.md)
- [Phiếu giá IPC (Chứng nhận thanh toán thi công)](du_an_thi_cong/models/nen_construction_ipc.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Bảng điều khiển nhật ký công trình](du_an_thi_cong/models/nen_project_daily_log_dashboard.md)
- [Mở rộng: Công việc](du_an_thi_cong/models/nen_project_task.md)
- [Mở rộng: Dự án](du_an_thi_cong/models/nen_project_project.md)
- [Mở rộng: Nhật ký công trình](du_an_thi_cong/models/nen_project_daily_log.md)

### Khác (bổ sung sau README gốc)
- [Bảng chi phí công trình, bản chuẩn (Job Cost Sheet)](du_an_thi_cong/models/job_costing_standard.md)
- [Gói công việc gửi khách hàng (Work Package)](du_an_thi_cong/models/project_work_package.md)
- [Phát sinh hợp đồng thi công (Change Order)](du_an_thi_cong/models/construction_change_order.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Dự án và thi công](du_an_thi_cong/menus/du_an_thi_cong.md)
- Báo cáo: [Construction Value Sheet PDF](du_an_thi_cong/reports/construction_value_sheet_pdf.md)
- Báo cáo: [Construction Value Sheet](du_an_thi_cong/reports/construction_value_sheet.md)
- Báo cáo: [Sổ cái đối tác theo dự án](du_an_thi_cong/reports/so_cai_doi_tac_theo_du_an.md)
- Báo cáo: [Payment Summary](du_an_thi_cong/reports/payment_summary.md)
- Báo cáo: [Payment Summary PDF](du_an_thi_cong/reports/payment_summary_pdf.md)
- Báo cáo: [Other Materials JCS (TRADING - PDF)](du_an_thi_cong/reports/other_materials_jcs_trading_pdf.md)
- Báo cáo: [Other Materials JCS (TRADING - XLSX)](du_an_thi_cong/reports/other_materials_jcs_trading_xlsx.md)
- Báo cáo: [Steel Materials JCS (TRADING - PDF)](du_an_thi_cong/reports/steel_materials_jcs_trading_pdf.md)
- Báo cáo: [Steel Materials JCS (TRADING - XLSX)](du_an_thi_cong/reports/steel_materials_jcs_trading_xlsx.md)
- Báo cáo: [Business Trip Request](du_an_thi_cong/reports/business_trip_request.md)
- Báo cáo: [Print Change Order](du_an_thi_cong/reports/print_change_order.md)
- Báo cáo: [Báo cáo CAR](du_an_thi_cong/reports/bao_cao_car_hotfix_project_audit_report.md)
- Báo cáo: [Xuất Excel CAR](du_an_thi_cong/reports/xuat_excel_car_hotfix_project_audit_report.md)
- Báo cáo: [Báo cáo IPC](du_an_thi_cong/reports/bao_cao_ipc.md)
- Báo cáo: [Work Package](du_an_thi_cong/reports/work_package.md)
- Báo cáo: [Subcontracting Job Order](du_an_thi_cong/reports/subcontracting_job_order.md)
- Báo cáo: [Job Costing](du_an_thi_cong/reports/job_costing.md)
- Báo cáo: [Notes](du_an_thi_cong/reports/notes.md)
- Báo cáo: [Project Report](du_an_thi_cong/reports/project_report.md)
- Báo cáo: [Task Report](du_an_thi_cong/reports/task_report_odoo_job_costing_management.md)
- Báo cáo: [Báo cáo CAR](du_an_thi_cong/reports/bao_cao_car_xb_project_audit.md)
- Báo cáo: [Báo cáo NCR](du_an_thi_cong/reports/bao_cao_ncr.md)
- Báo cáo: [Kiểm toán dự án](du_an_thi_cong/reports/kiem_toan_du_an.md)
- Báo cáo: [Xuất Excel CAR](du_an_thi_cong/reports/xuat_excel_car_xb_project_audit.md)
- Báo cáo: [Xuất Excel NCR](du_an_thi_cong/reports/xuat_excel_ncr.md)
- Báo cáo: [Nhật ký thi công](du_an_thi_cong/reports/nhat_ky_thi_cong.md)
- Báo cáo: [F4 - Payment & Advance Summary (PDF)](du_an_thi_cong/reports/f4_payment_advance_summary_pdf.md)
- Báo cáo: [F4 - Payment & Advance Summary (XLSX)](du_an_thi_cong/reports/f4_payment_advance_summary_xlsx.md)
- Báo cáo: [Auditlog - Chi tiết nhật ký (trường đã cập nhật)](du_an_thi_cong/reports/auditlog_chi_tiet_nhat_ky_truong_da_cap_nhat.md)
- Báo cáo: [Thống kê vấn đề dự án](du_an_thi_cong/reports/thong_ke_van_de_du_an.md)
- Báo cáo: [Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư](du_an_thi_cong/reports/bao_cao_san_luong_ke_hoach_thuc_te_cua_chu_dau_tu.md)
- Báo cáo: [Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu](du_an_thi_cong/reports/bao_cao_san_luong_ke_hoach_thuc_te_cua_nha_thau.md)
- Báo cáo: [Production Progress Dashboard (/my/production_progress_report)](du_an_thi_cong/reports/production_progress_dashboard_my_production_progress_report.md)

## Hành chính & Quản trị (`hanh_chinh/`)

### Dịch vụ & Đặt lịch
- [Cuộc hẹn (đặt lịch gặp khách hàng hoặc đối tác)](hanh_chinh/models/appointment_appointment.md)

### Hành chính – Phê duyệt và ký số
- [Ký tài liệu điện tử (Sign Request)](hanh_chinh/models/sign_request.md)

### Hành chính – Quản lý tài sản và thiết bị
- [Thiết bị, mã thiết bị và mã QR (Equipment)](hanh_chinh/models/equipment_qr.md)

### Quản trị – Liên công ty
- [Cấu hình giao dịch liên công ty](hanh_chinh/models/inter_company_settings.md)

### Hỗ trợ khách hàng và nội bộ
- [Yêu cầu hỗ trợ (helpdesk) và cam kết thời gian xử lý (SLA)](hanh_chinh/models/helpdesk_ticket.md)

### Quản lý tài liệu & Lưu trữ
- [Phiếu điều chuyển tài liệu (bản cứng)](hanh_chinh/models/document_transfer.md)

### Quản trị – Cấu hình phê duyệt
- [Cấu hình phê duyệt cho bản ghi bất kỳ (đa đối tượng)](hanh_chinh/models/approval_multi_target.md)

### Quản trị – Kho tri thức
- [Bài viết kiến thức (kho tri thức nội bộ)](hanh_chinh/models/knowledge_article.md)

### Quản trị – Phê duyệt
- [Yêu cầu phê duyệt (luồng duyệt tài liệu và đề nghị)](hanh_chinh/models/approval_request.md)

### Quản trị – Phê duyệt đề nghị nội bộ
- [Đề nghị phê duyệt (quản lý trực tiếp, trưởng bộ phận, giám đốc)](hanh_chinh/models/approval_request_simple.md)

### Quản trị – Quản lý tài liệu
- [Yêu cầu mượn hoặc truy cập tài liệu (cc1 document)](hanh_chinh/models/document_access_request.md)

### Quản trị – Tài liệu
- [Quản lý tài liệu (không gian làm việc, tài liệu, quyền truy cập và chia sẻ)](hanh_chinh/models/document_base.md)

### Quản trị – Tài sản và thiết bị
- [Cấp phát thiết bị cho nhân viên hoặc phòng ban](hanh_chinh/models/equipment_allocation.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Nhóm ký](hanh_chinh/models/nen_sign_group.md)
- [Mở rộng: Phòng](hanh_chinh/models/nen_room_room.md)
- [Mở rộng: Phương tiện](hanh_chinh/models/nen_fleet_vehicle.md)
- [Mở rộng: Thiết bị bảo trì](hanh_chinh/models/nen_maintenance_equipment.md)
- [Mở rộng: Tài liệu](hanh_chinh/models/nen_document_document.md)
- [Mở rộng: Vai trò ký](hanh_chinh/models/nen_sign_item_role.md)
- [Mở rộng: Vùng ký](hanh_chinh/models/nen_mysign_area.md)
- [Mở rộng: Văn phòng](hanh_chinh/models/nen_room_office.md)
- [Mở rộng: Đặt phòng](hanh_chinh/models/nen_room_booking.md)

### Khác (bổ sung sau README gốc)
- [Sổ đăng ký rủi ro (Risk Register)](hanh_chinh/models/risk_register.md)

## Hệ thống & CNTT (`he_thong_cntt/`)

### Hệ thống – Báo cáo và in ấn
- [Mẫu in và xuất báo cáo (Report Template)](he_thong_cntt/models/report_template.md)

### Hệ thống – Tiện ích
- [Trích xuất nội dung tệp đính kèm (mixin dùng chung)](he_thong_cntt/models/extract_mixin.md)

### Hệ thống – Vận hành
- [Sao lưu cơ sở dữ liệu tự động (cấu hình sao lưu)](he_thong_cntt/models/db_backup_configure.md)

### Quản trị – Quy trình nghiệp vụ
- [Cấu hình quy trình (workflow) và chứng từ yêu cầu bắt buộc](he_thong_cntt/models/workflow_config.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Bước chuyển trong quy trình](he_thong_cntt/models/nen_workflow_trans.md)
- [Mở rộng: Danh sách gửi thư](he_thong_cntt/models/nen_mailing_list.md)
- [Mở rộng: Kênh thảo luận](he_thong_cntt/models/nen_discuss_channel.md)
- [Mở rộng: Lịch sử gộp bản ghi](he_thong_cntt/models/nen_merge_record_history.md)
- [Mở rộng: Lịch sử thông báo đẩy](he_thong_cntt/models/nen_push_notification_log_history.md)
- [Mở rộng: Mã truy cập người dùng](he_thong_cntt/models/nen_user_token.md)
- [Mở rộng: Mục bảng điều khiển](he_thong_cntt/models/nen_ks_dashboard_ninja_item.md)
- [Mở rộng: Nhập dữ liệu từ tệp](he_thong_cntt/models/nen_base_import_import.md)
- [Mở rộng: Nhật ký bước quy trình](he_thong_cntt/models/nen_log_workflow_trans.md)
- [Mở rộng: Nhắc việc nội bộ](he_thong_cntt/models/nen_internal_reminder.md)
- [Mở rộng: Quy trình (nền)](he_thong_cntt/models/nen_workflow_base.md)
- [Mở rộng: Tổng quan menu](he_thong_cntt/models/nen_menu_overview.md)
- [Mở rộng: Vai trò trong quy trình](he_thong_cntt/models/nen_workflow_role.md)
- [Mở rộng: Ứng dụng bên ngoài](he_thong_cntt/models/nen_external_application.md)

### Menu, báo cáo, phân quyền
- Menu: [Menu: Tiện ích, tài liệu và cấu hình chung](he_thong_cntt/menus/tien_ich_va_cau_hinh.md)
- Báo cáo: [Báo cáo danh sách công văn](he_thong_cntt/reports/bao_cao_danh_sach_cong_van.md)
- Báo cáo: [Báo cáo danh sách tài liệu đính kèm](he_thong_cntt/reports/bao_cao_danh_sach_tai_lieu_dinh_kem.md)
- Báo cáo: [In Phiếu Đề Xuất Công Tác](he_thong_cntt/reports/in_phieu_de_xuat_cong_tac.md)
- Báo cáo: [Bảng điều khiển của tôi](he_thong_cntt/reports/bang_dieu_khien_cua_toi.md)
- Báo cáo: [Báo cáo phân tích cuộc hẹn](he_thong_cntt/reports/bao_cao_phan_tich_cuoc_hen.md)
- Báo cáo: [Tất cả đề nghị tạm ứng/thanh toán](he_thong_cntt/reports/tat_ca_de_nghi_tam_ung_thanh_toan.md)
- Báo cáo: [Báo cáo SLA](he_thong_cntt/reports/bao_cao_sla.md)
- Báo cáo: [Báo cáo Yêu cầu hỗ trợ](he_thong_cntt/reports/bao_cao_yeu_cau_ho_tro.md)
- Báo cáo: [Báo cáo phân tích phân ca](he_thong_cntt/reports/bao_cao_phan_tich_phan_ca.md)

## Master Data (danh mục dùng chung) (`master_data/`)

### Danh mục nền – Đối tác
- [Đối tác (khách hàng, nhà cung cấp, cá nhân, ngân hàng)](master_data/models/res_partner.md)

### Mở rộng model nền (tổng hợp)
- [Mở rộng: Cấu hình thông tin công ty](master_data/models/nen_company_property.md)
- [Mở rộng: Nhóm sản phẩm](master_data/models/nen_product_category.md)
- [Mở rộng: Sản phẩm (biến thể)](master_data/models/nen_product_product.md)
- [Mở rộng: Sửa danh mục dùng chung](master_data/models/nen_basemodel_masterdata_modify_inherit.md)
- [Mở rộng: Trường bắt buộc của đối tác](master_data/models/nen_partner_field_required.md)
- [Mở rộng: Đơn vị hành chính](master_data/models/nen_administrative_region.md)

## Registry (theo dõi module và phiên bản)
- [Bảng module đã tài liệu hóa](_registry/modules.md) — module, phiên bản đã viết, phiên bản hiện tại, trạng thái.
- [Phụ thuộc giữa module](_registry/depends_graph.md)
- [Từ điển thuật ngữ](_registry/glossary.md)
- `_registry/modules.json`, `_registry/provenance.json`: dữ liệu máy đọc, dùng khi cập nhật theo phiên bản.

## Quy tắc cập nhật
Khi một module nâng phiên bản, chỉ cập nhật các file mà module đó ảnh hưởng (liệt kê trong `_registry/modules.md`). Các phần không liên quan giữ nguyên.

## Cấu trúc thư mục
```
docs/
  ke_toan_tai_chinh/
    models/
    menus/
    reports/
    security/
  nhan_su_luong/
    models/
    menus/
  mua_hang/
    models/
    menus/
  ban_hang/
    models/
    menus/
  kho_san_xuat/
    models/
    menus/
  du_an_thi_cong/
    models/
    menus/
  hanh_chinh/
    models/
  he_thong_cntt/
    models/
    menus/
  master_data/
    models/
  _plan/      (kế hoạch viết tài liệu, không thuộc phòng ban)
  _registry/  (theo dõi module, phiên bản, thuật ngữ)
```
